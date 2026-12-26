#!/usr/bin/env python3
"""W3.1 Step BLANK — blank the PII spans of one WAV (DEID_DESIGN section 2).

    blank.py <wav> <json> <outdir> [--pad-ms 150] [--fade-ms 5] [--fill silence|tone]

Writes into <outdir>:
  <stem>.blank.wav    the blanked audio: every span (plus --pad-ms on each side)
                      replaced by digital silence, a --fade-ms linear fade only at
                      the outer edges (and never over the span itself: a span
                      that starts at the first sample of the file has no
                      padding to fade into, so that edge is blanked outright),
                      every other sample bit-identical, the file
                      length and sample rate unchanged.  The padding never
                      cuts a word in half: when it reaches into a neighbouring
                      word, that whole word is blanked too.
  <stem>.redacted.txt the redacted transcript: every span replaced by its
                      [CATEGORY] tag, one token per line
  audit.jsonl         one JSON line per span: file, start_ms, end_ms, category,
                      source. Never the span text.

The tag convention and the audit fields follow DEID_DESIGN sections 1 and 2.
Metrics only on stdout: counts, never names, never text.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import wave

import numpy as np

SR_FALLBACK = 16000
TONE_HZ = 1000.0
TONE_AMP = 0.05


# ---------------------------------------------------------------- io helpers

def read_wav(path):
    """(int32 samples, sample rate, how it was read)."""
    try:
        with wave.open(path, "rb") as w:
            nch = w.getnchannels()
            sw = w.getsampwidth()
            sr = w.getframerate()
            n = w.getnframes()
            raw = w.readframes(n)
        if sw == 2 and nch == 1:
            a = np.frombuffer(raw, dtype="<i2").astype(np.int32)
            return a, sr, "pcm_s16le"
    except Exception:
        pass
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-f", "s16le",
           "-acodec", "pcm_s16le", "-ar", str(SR_FALLBACK), "-ac", "1", "-"]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode != 0:
        raise RuntimeError("cannot decode audio")
    a = np.frombuffer(proc.stdout, dtype="<i2").astype(np.int32)
    return a, SR_FALLBACK, "ffmpeg_s16le"


def write_wav(path, pcm, sr):
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.astype("<i2").tobytes())


# ----------------------------------------------------------------- geometry

def merge_regions(regions):
    """Sorted, merged (overlapping or touching) [start, end) regions."""
    if not regions:
        return []
    out = [list(regions[0])]
    for rs, re in regions[1:]:
        if rs <= out[-1][1]:
            out[-1][1] = max(out[-1][1], re)
        else:
            out.append([rs, re])
    return [(int(a), int(b)) for a, b in out]


def span_regions(spans, sr, n_samples, pad_ms, words=None, pad_mode="whole"):
    """Padded regions of every span, merged."""
    regions, _prot, pad = blank_plan(spans, sr, n_samples, pad_ms, words, pad_mode)
    return regions, pad


def protected_ranges(spans, sr, n_samples):
    """The sample ranges of the spans themselves: the part of the audio that
    must be EXACT zero (the QC clause of deid_pipeline.verify_blank).

    The bounds are the same floor/ceil of the span's milliseconds that the QC
    uses, so a protected range always covers the range the QC looks at."""
    out = []
    for sp in spans:
        s = max(0, int(math.floor(float(sp["start_ms"]) * sr / 1000.0)))
        e = min(n_samples, int(math.ceil(float(sp["end_ms"]) * sr / 1000.0)))
        if e > s:
            out.append((s, e))
    return out


def _neighbours(words, s_ms, e_ms):
    """The word immediately before [s_ms, e_ms) and the word immediately
    after it.  None when there is no such word."""
    prev = None
    nxt = None
    for w in words:
        ws = float(w["start_ms"])
        we = float(w["end_ms"])
        if we <= s_ms:
            prev = w
        elif ws >= e_ms and nxt is None:
            nxt = w
    return prev, nxt


def blank_plan(spans, sr, n_samples, pad_ms, words=None, pad_mode="whole"):
    """The blanking plan of one file.

    Returns (regions, protected, pad):
      regions   the merged padded regions that are blanked;
      protected for every region, the span ranges inside it that must be
                exact zero.  The fade is only ever allowed to eat into the
                PADDING around a span, never into the span itself: when the
                region is clipped by the start or the end of the file the
                padding has nowhere to go, so that edge is blanked without a
                fade instead of leaving audio of the span behind.

    pad_mode says what the padding may reach:
      whole  the shipping plan: when the padding reaches into a neighbouring
             word, that whole word is blanked as well.  No word is ever
             half blanked;
      clamp  the padding may only fill the gap between the span and the
             neighbouring word: the neighbouring word stays intact;
      cut    the historical plan: the padding may cut a neighbouring word
             in half.

    A word that is half blanked is read back as broken speech, so the
    recogniser renders it as noise and the detector can fire on that noise:
    a residual hit that never was a survivor.  whole and clamp remove that
    class of fault; whole also removes the neighbouring word, which is the
    safe side to err on when the neighbouring word may hold PII the
    detector did not claim.
    """
    pad = int(round(pad_ms * sr / 1000.0))
    raw = []
    for sp in spans:
        s_ms = float(sp["start_ms"])
        e_ms = float(sp["end_ms"])
        s0 = max(0, min(n_samples, int(round(s_ms * sr / 1000.0))))
        e0 = max(0, min(n_samples, int(round(e_ms * sr / 1000.0))))
        rs = max(0, s0 - pad)
        re = min(n_samples, e0 + pad)
        if words and pad_mode in ("clamp", "whole"):
            prev, nxt = _neighbours(words, s_ms, e_ms)
            if prev is not None:
                pe_ms = float(prev["end_ms"])
                ps_ms = float(prev["start_ms"])
                left_ms = rs * 1000.0 / sr
                if pad_mode == "clamp":
                    # never reach into the previous word: the padding stops
                    # at its end, and never past the start of the span
                    left_ms = min(max(left_ms, pe_ms), s_ms)
                elif left_ms < pe_ms:
                    # the padding reaches into the previous word: blank it
                    # whole, so no word is left half blanked
                    left_ms = ps_ms
                rs = max(0, min(n_samples, int(math.floor(left_ms * sr / 1000.0))))
            if nxt is not None:
                ns_ms = float(nxt["start_ms"])
                ne_ms = float(nxt["end_ms"])
                right_ms = re * 1000.0 / sr
                if pad_mode == "clamp":
                    right_ms = max(min(right_ms, ns_ms), e_ms)
                elif right_ms > ns_ms:
                    right_ms = ne_ms
                re = max(0, min(n_samples, int(math.ceil(right_ms * sr / 1000.0))))
        if re > rs:
            raw.append((rs, re))
    regions = merge_regions(raw)
    protected = [[] for _ in regions]
    for (ps, pe) in protected_ranges(spans, sr, n_samples):
        for i, (rs, re) in enumerate(regions):
            if ps < re and pe > rs:
                protected[i].append((max(ps, rs), min(pe, re)))
                break
    return regions, protected, pad


def fade_windows(regions, fade_n):
    """The [start, end) index ranges where the fade is applied."""
    wins = []
    for rs, re in regions:
        fn = min(fade_n, (re - rs) // 2)
        if fn > 0:
            wins.append((rs, rs + fn))
            wins.append((re - fn, re))
    return wins


# -------------------------------------------------------------------- audio

def apply_blank(a, regions, fade_n, fill, sr, protected=None):
    """Blank the regions; everything outside them is untouched.

    The fade sits on the outer edge of a region, but never over a protected
    span range: the protected range is zeroed completely, so a span that
    starts at the first sample of the file (where the padding is clipped
    away) is not left with a 5 ms tail of audio by the fade."""
    out = a.astype(np.int32).copy()
    tone = None
    if fill == "tone":
        # int16 units: the buffer is int32, so the fill must be scaled
        idx = np.arange(a.size, dtype=np.float64)
        tone = TONE_AMP * 32768.0 * np.sin(2.0 * np.pi * TONE_HZ * idx / sr)
    zeroed = 0
    faded = 0
    for k, (rs, re) in enumerate(regions):
        length = re - rs
        half = min(fade_n, length // 2)
        left = (rs, rs + half)
        right = (re - half, re)
        prot = protected[k] if (protected and k < len(protected)) else []
        if prot:
            # the fade may only use the padding: it must stop at the first
            # protected range (left edge) and start after the last one
            # (right edge)
            if prot[0][0] <= left[1]:
                left = (left[0], max(left[0], min(left[1], prot[0][0])))
            if prot[-1][1] >= right[0]:
                right = (min(right[1], max(right[0], prot[-1][1])), right[1])
        w = np.zeros(length, dtype=np.float64)
        l0, l1 = left[0] - rs, left[1] - rs
        r0, r1 = right[0] - rs, right[1] - rs
        if l1 > l0:
            m = l1 - l0
            w[l0:l1] = (m - np.arange(m, dtype=np.float64)) / m
            faded += m
        if r1 > r0:
            m = r1 - r0
            w[r0:r1] = (np.arange(m, dtype=np.float64) + 1.0) / m
            faded += m
        reg = out[rs:re].astype(np.float64)
        if fill == "tone":
            fillreg = tone[rs:re]
        else:
            fillreg = np.zeros(length, dtype=np.float64)
        out[rs:re] = np.rint(reg * w + fillreg * (1.0 - w)).astype(np.int32)
        zeroed += length - (l1 - l0) - (r1 - r0)
    return out, zeroed, faded


# --------------------------------------------------------------- transcript

def word_span_map(words, spans):
    """word index -> span index, for every word that overlaps a span."""
    mapping = {}
    for si, sp in enumerate(spans):
        s0 = float(sp["start_ms"])
        e0 = float(sp["end_ms"])
        for wi, w in enumerate(words):
            if float(w["start_ms"]) < e0 and float(w["end_ms"]) > s0:
                mapping[wi] = si
    return mapping


def redact(words, spans):
    """The transcript with every span replaced by its [CATEGORY] tag."""
    mapping = word_span_map(words, spans)
    lines = []
    seen = set()
    for wi, w in enumerate(words):
        si = mapping.get(wi)
        if si is None:
            lines.append(str(w["text"]))
            continue
        if si in seen:
            continue
        seen.add(si)
        lines.append("[%s]" % spans[si]["category"])
    return lines


# -------------------------------------------------------------------- main

def p_args(argv):
    ap = argparse.ArgumentParser(description="blank PII spans in one WAV")
    ap.add_argument("wav")
    ap.add_argument("json", metavar="json_path")
    ap.add_argument("outdir")
    ap.add_argument("--pad-ms", type=float, default=150.0)
    ap.add_argument("--fade-ms", type=float, default=5.0)
    ap.add_argument("--fill", choices=["silence", "tone"], default="silence")
    return ap.parse_args(argv)


def blank_wav(wav_path, json_path, outdir, pad_ms=150.0, fade_ms=5.0,
              fill="silence", pad_mode="whole"):
    with open(json_path, encoding="utf-8") as fh:
        doc = json.load(fh)
    words = doc.get("words", []) or []
    spans = doc.get("spans", []) or []

    a, sr, how = read_wav(wav_path)
    n = a.size
    regions, protected, pad = blank_plan(spans, sr, n, pad_ms, words, pad_mode)
    fade_n = int(round(fade_ms * sr / 1000.0))
    out, zeroed, faded = apply_blank(a, regions, fade_n, fill, sr, protected)

    os.makedirs(outdir, exist_ok=True)
    stem = os.path.splitext(os.path.basename(wav_path))[0]
    wav_out = os.path.join(outdir, stem + ".blank.wav")
    txt_out = os.path.join(outdir, stem + ".redacted.txt")
    write_wav(wav_out, out, sr)

    lines = redact(words, spans)
    with open(txt_out, "w", encoding="utf-8") as fh:
        for line in lines:
            fh.write(line + "\n")

    audit_path = os.path.join(outdir, "audit.jsonl")
    with open(audit_path, "a", encoding="utf-8") as fh:
        for sp in spans:
            fh.write(json.dumps({
                "file": os.path.basename(wav_path),
                "start_ms": int(sp["start_ms"]),
                "end_ms": int(sp["end_ms"]),
                "category": str(sp["category"]),
                "source": str(sp.get("source", "unknown")),
            }, ensure_ascii=True, sort_keys=False) + "\n")

    return {
        "spans": len(spans),
        "regions": len(regions),
        "words": len(words),
        "tags": sum(1 for x in lines if x.startswith("[")),
        "pad_samples": pad,
        "fade_samples": fade_n,
        "zeroed_samples": zeroed,
        "faded_samples": faded,
        "in_samples": n,
        "out_samples": out.size,
        "sr": sr,
        "read": how,
        "wav_out": wav_out,
        "txt_out": txt_out,
        "audit": audit_path,
    }


def main(argv=None):
    args = p_args(sys.argv[1:] if argv is None else argv)
    m = blank_wav(args.wav, args.json, args.outdir, args.pad_ms, args.fade_ms, args.fill)
    print("spans=%d regions=%d words=%d tags=%d sr=%d in_samples=%d out_samples=%d "
          "zeroed_samples=%d faded_samples=%d pad_samples=%d fade_samples=%d fill=%s"
          % (m["spans"], m["regions"], m["words"], m["tags"], m["sr"], m["in_samples"],
             m["out_samples"], m["zeroed_samples"], m["faded_samples"], m["pad_samples"],
             m["fade_samples"], args.fill))
    return 0


if __name__ == "__main__":
    sys.exit(main())
