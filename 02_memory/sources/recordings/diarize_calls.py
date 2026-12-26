#!/usr/bin/env python3
"""Speaker diarization v3 for Vault Stack call recordings (control-plane audio, NOT patient audio).

History
-------
v1: one embedding per ASR segment + average-linkage cosine clustering. REJECTED — produced a
    107-vs-6 split whose "minority speaker" was only short filler words. The 0.64 silhouette was
    measuring that artifact, not speakers.
v2: fixed 3.0 s windows + silence gate + KMeans. Acoustic separation became real and balanced
    (20 Dec: 148/207 windows, balance 0.715). But the NAME MAPPING was wrong: it assumed KMeans
    cluster ids were meaningful, so the cluster containing Vinay's monologue got labelled
    "Srujan". Cluster ids are arbitrary — mapping must be driven by content, not by id.
v3 (this file): mapping is content-driven and cross-validated, and REFUSES to name anyone when
    the anchors contradict each other.

Method
------
1. Decode audio to 16 kHz mono.
2. Fixed 3.0 s windows, 1.5 s hop, silence-gated (RMS < -45 dBFS).
3. Embed windows with microsoft/wavlm-base-plus-sv (ungated x-vector model).
4. KMeans(k=2) on window embeddings -> centroids.
5. RELIABILITY GATE: usable only if silhouette >= 0.15 AND smaller cluster >= 15% of windows.
6. Assign each ASR segment two ways — (a) overlap-weighted window vote, (b) nearest centroid using
   the segment's own embedding. If both are available and DISAGREE, the segment is MIXED.
7. NAME MAPPING (content-driven):
   a. `primary_range` = a span whose speaker is unambiguous from content (e.g. a long unbroken
      critique). Its dominant cluster is assigned that speaker's name, if consistency >= 0.80.
   b. `verify_anchors` = independent single segments whose speaker is unambiguous from content.
      Each must land in the cluster already named for that speaker.
   c. ANY contradiction, or zero verification anchors -> mapping REJECTED, labels stay
      SPEAKER_A / SPEAKER_B, and the reason is recorded.

Honesty rules
-------------
* Cluster separation is measured; cluster -> name is an INFERENCE, always labelled as such.
* A rejected mapping is written to the file, not silently dropped.
* Short turns by the minority speaker are systematically under-detected by 3 s windows; such
  segments are marked MIXED rather than force-assigned.
* Original transcripts are never modified. Output is always a new *_diarized.* file.
"""
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

MODEL_ID = "microsoft/wavlm-base-plus-sv"
# Window geometry is overridable so the method can be tuned and re-tested without editing code.
WIN_S = float(os.environ.get("DIAR_WIN_S", "1.0"))
HOP_S = float(os.environ.get("DIAR_HOP_S", "0.5"))
SILENCE_DB = -45.0
MAX_SILENT_FRAC = 0.60
MIN_SILHOUETTE = 0.15
MIN_BALANCE = 0.15
VOTE_THRESHOLD = 0.60
MIN_SEG_EMBED_S = float(os.environ.get("DIAR_MIN_SEG_S", "0.6"))
MARGIN_THRESHOLD = 0.06
PRIMARY_CONSISTENCY = 0.80


def load_audio_16k(path: Path) -> np.ndarray:
    import whisper
    return whisper.load_audio(str(path))


def rms_db(x: np.ndarray, sr: int, frame_s: float = 0.05) -> np.ndarray:
    n = int(frame_s * sr)
    if len(x) < n:
        return np.array([-120.0])
    frames = x[: len(x) // n * n].reshape(-1, n)
    return 20 * np.log10(np.sqrt((frames ** 2).mean(axis=1) + 1e-12) + 1e-12)


def build_windows(wav: np.ndarray, sr: int = 16000):
    db = rms_db(wav, sr)
    frame_s = 0.05
    wins, t, total = [], 0.0, len(wav) / sr
    while t + WIN_S <= total + 1e-6:
        a, b = int(t * sr), int((t + WIN_S) * sr)
        fa, fb = int(t / frame_s), int((t + WIN_S) / frame_s)
        seg_db = db[fa:fb]
        silent_frac = float((seg_db < SILENCE_DB).mean()) if len(seg_db) else 1.0
        if silent_frac <= MAX_SILENT_FRAC:
            wins.append((t, t + WIN_S, a, b))
        t += HOP_S
    return wins


def embed(wav, spans, model, extractor, sr=16000):
    import torch
    out = []
    for (a, b) in spans:
        inp = extractor(wav[a:b], sampling_rate=sr, return_tensors="pt")
        with torch.no_grad():
            v = model(**inp).embeddings[0].detach().cpu().numpy().astype(np.float64)
        out.append(v / (np.linalg.norm(v) + 1e-9))
    return np.array(out)


def cluster(X):
    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score
    km = KMeans(n_clusters=2, n_init=20, random_state=0).fit(X)
    labels = km.labels_
    sil = float(silhouette_score(X, labels, metric="cosine")) if len(set(labels)) > 1 else float("nan")
    cents = []
    for k in (0, 1):
        c = X[labels == k].mean(axis=0)
        cents.append(c / (np.linalg.norm(c) + 1e-9))
    n0, n1 = int((labels == 0).sum()), int((labels == 1).sum())
    balance = min(n0, n1) / max(n0, n1) if max(n0, n1) else 0.0
    return labels, cents, sil, balance, n0, n1


def diarize(audio_path, segments_path, out_prefix, primary_range, verify_anchors, meta):
    t0 = time.time()
    segs = json.load(open(segments_path))
    segs = segs["segments"] if isinstance(segs, dict) else segs
    wav = load_audio_16k(audio_path)
    sr = 16000

    import torch
    from transformers import AutoFeatureExtractor, WavLMForXVector
    extractor = AutoFeatureExtractor.from_pretrained(MODEL_ID)
    model = WavLMForXVector.from_pretrained(MODEL_ID).eval()

    wins = build_windows(wav, sr)
    X = embed(wav, [(a, b) for (_, _, a, b) in wins], model, extractor)
    labels, cents, sil, balance, n0, n1 = cluster(X)
    reliable = (sil >= MIN_SILHOUETTE) and (balance >= MIN_BALANCE)

    # per-segment own embeddings (for assignment b)
    seg_spans = [(int(float(s["start"]) * sr), int(float(s["end"]) * sr)) for s in segs]
    seg_emb = {}
    for i, (a, b) in enumerate(seg_spans):
        if (b - a) >= int(MIN_SEG_EMBED_S * sr):
            seg_emb[i] = embed(wav, [(a, b)], model, extractor)[0]

    def win_vote(s, e):
        v = {0: 0.0, 1: 0.0}
        for (ws, we, _, _), lab in zip(wins, labels):
            ov = min(e, we) - max(s, ws)
            if ov > 0:
                v[int(lab)] += ov
        tot = v[0] + v[1]
        if tot <= 0:
            return None, 0.0
        w = 0 if v[0] >= v[1] else 1
        return w, v[w] / tot

    def emb_vote(i):
        if i not in seg_emb:
            return None, 0.0
        d0 = 1 - float(np.dot(seg_emb[i], cents[0]))
        d1 = 1 - float(np.dot(seg_emb[i], cents[1]))
        w = 0 if d0 <= d1 else 1
        return w, abs(d0 - d1)

    def seg_cluster(i):
        """Conservative per-segment cluster: both signals must agree."""
        s, e = float(segs[i]["start"]), float(segs[i]["end"])
        wv, share = win_vote(s, e)
        ev, margin = emb_vote(i)
        if wv is None and ev is None:
            return None, "NO_COVERAGE", 0.0
        if wv is not None and ev is not None:
            if wv != ev:
                return None, "DISAGREE", 0.0
            return wv, "AGREE", min(share, 1.0 if margin >= MARGIN_THRESHOLD else 0.0)
        return (wv, "WINDOW_ONLY", share) if wv is not None else (ev, "EMBED_ONLY", margin)

    # ---------- content-driven name mapping ----------
    mapping = {"assigned": {}, "basis": [], "verification": [], "rejected_reason": None,
               "confidence": "none"}
    if not reliable:
        mapping["rejected_reason"] = "run failed the reliability gate"
    elif primary_range is None:
        mapping["rejected_reason"] = "no primary range supplied; relying on consensus anchors"
    else:
        lo, hi, pname, pwhy = primary_range
        votes = [seg_cluster(i)[0] for i in range(lo, hi + 1)]
        votes = [v for v in votes if v is not None]
        if not votes:
            mapping["rejected_reason"] = f"primary range {lo}-{hi} produced no usable votes"
        else:
            dom = max(set(votes), key=lambda c: votes.count(c))
            cons = votes.count(dom) / len(votes)
            mapping["basis"].append({
                "primary_range": [lo, hi], "assigned_name": pname, "why_unambiguous": pwhy,
                "dominant_cluster": int(dom), "consistency": round(cons, 3),
                "segments_checked": len(votes),
            })
            if cons < PRIMARY_CONSISTENCY:
                mapping["rejected_reason"] = (
                    f"primary range consistency {cons:.3f} below {PRIMARY_CONSISTENCY}")
            else:
                other = 1 - dom
                mapping["assigned"] = {str(dom): pname}
                contradictions = []
                for vname, vidx, vwhy in verify_anchors:
                    vc, how, _ = seg_cluster(vidx)
                    expected = dom if vname == pname else other
                    ok = (vc == expected)
                    mapping["verification"].append({
                        "name": vname, "segment": vidx, "why_unambiguous": vwhy,
                        "cluster": None if vc is None else int(vc),
                        "expected_cluster": int(expected), "signal": how, "consistent": bool(ok),
                        "text": segs[vidx]["text"][:140],
                    })
                    if not ok:
                        contradictions.append(f"{vname}@{vidx} landed in cluster {vc}, expected {expected}")
                if not verify_anchors:
                    mapping["rejected_reason"] = "no verification anchors supplied; refusing to name clusters"
                elif contradictions:
                    mapping["rejected_reason"] = "verification anchors contradict: " + "; ".join(contradictions)
                    mapping["assigned"] = {}
                else:
                    mapping["assigned"][str(other)] = "Srujan" if pname == "Vinay Gahlot" else "Vinay Gahlot"
                    mapping["confidence"] = meta.get("mapping_confidence", "medium")

    # ---------- fallback: consensus across independent content anchors ----------
    # Non-circular: anchors are chosen for CONTENT unambiguity, never because of their cluster.
    # Requires >=2 anchors per speaker, each speaker's anchors fully agreeing, and the two
    # speakers landing in different clusters.
    def try_consensus(anchors):
        by_name = {}
        for vname, vidx, vwhy in anchors:
            c, how, _ = seg_cluster(vidx)
            by_name.setdefault(vname, []).append((vidx, c, how, vwhy))
        if len(by_name) != 2:
            return None, f"need exactly two speakers among anchors, got {len(by_name)}"
        clusters = {}
        for nm, lst in by_name.items():
            if len(lst) < 2:
                return None, f"only {len(lst)} anchor(s) for {nm}; need >=2"
            cs = {c for _, c, _, _ in lst if c is not None}
            if len(cs) != 1:
                return None, f"anchors for {nm} disagree across clusters {sorted(str(c) for c in cs)}"
            clusters[nm] = cs.pop()
        names = list(clusters)
        if clusters[names[0]] == clusters[names[1]]:
            return None, f"both speakers' anchors landed in cluster {clusters[names[0]]}"
        detail = [{"name": nm, "segments": [v[0] for v in lst],
                   "cluster": int(clusters[nm]), "why": lst[0][3]} for nm, lst in by_name.items()]
        return {str(clusters[names[0]]): names[0], str(clusters[names[1]]): names[1]}, detail

    if not mapping["assigned"] and verify_anchors:
        assigned, detail = try_consensus(verify_anchors)
        if assigned:
            mapping["assigned"] = assigned
            mapping["confidence"] = "medium"
            mapping["basis"].append({
                "method": "consensus anchors (primary range unusable)",
                "anchors": detail,
                "note": "Each speaker's anchors were chosen for content unambiguity; all agreed.",
            })
            mapping["rejected_reason"] = None
        else:
            mapping["rejected_reason"] = (
                (mapping["rejected_reason"] + " | ") if mapping["rejected_reason"] else ""
            ) + f"consensus anchors also failed: {detail}"

    name_of = {}
    for cid in (0, 1):
        name_of[cid] = mapping["assigned"].get(str(cid), f"SPEAKER_{'A' if cid == 0 else 'B'}")

    out_segs, counts, mixed = [], {}, 0
    short_flagged = 0
    for i, s in enumerate(segs):
        c, how, strength = seg_cluster(i)
        dur = float(s["end"]) - float(s["start"])
        short_turn = dur < WIN_S
        if c is None:
            lab = "MIXED" if how == "DISAGREE" else "NO_COVERAGE"
            conf = "low"
            if lab == "MIXED":
                mixed += 1
        else:
            lab = name_of[c]
            conf = "high" if strength >= 0.85 else "medium"
            counts[lab] = counts.get(lab, 0) + 1
        # A turn shorter than one analysis window cannot be resolved by this method: the
        # overlapping windows are dominated by the neighbouring speaker. Never present such a
        # label as reliable, whatever the vote says.
        if short_turn:
            conf = "low"
            short_flagged += 1
        out_segs.append({"index": i, "start": s["start"], "end": s["end"], "text": s["text"],
                         "speaker": lab, "confidence": conf, "signal": how,
                         "short_turn_unreliable": short_turn, "duration_s": round(dur, 2)})

    result = {
        "audio": audio_path.name,
        "audio_sha256": meta.get("audio_sha256"),
        "source_segments": segments_path.name,
        "source_segments_sha256": meta.get("segments_sha256"),
        "method": {
            "version": "v3",
            "embedding_model": MODEL_ID, "window_s": WIN_S, "hop_s": HOP_S,
            "silence_db": SILENCE_DB, "max_silent_frac": MAX_SILENT_FRAC,
            "clustering": "KMeans(n_clusters=2, n_init=20, random_state=0)",
            "assignment": "window-vote AND segment-embedding must agree, else MIXED",
            "transcript_regenerated": False,
            "prior_versions_rejected": [
                "v1: average-linkage split short filler clips into a 107-vs-6 outlier cluster.",
                "v2: acoustic separation was correct but name mapping assumed cluster ids were "
                "meaningful, labelling the monologue cluster with the wrong name.",
            ],
        },
        "reliability": {
            "silhouette_cosine": round(sil, 4), "cluster_balance": round(balance, 4),
            "windows_clustered": int(len(wins)), "cluster_sizes": {"0": n0, "1": n1},
            "gates": {"min_silhouette": MIN_SILHOUETTE, "min_balance": MIN_BALANCE},
            "reliable": bool(reliable),
            "verdict": ("USABLE — clusters separated and balanced" if reliable else
                        "UNRELIABLE — labels must NOT be used as attribution evidence"),
        },
        "name_mapping": mapping,
        "speaker_segment_counts": counts,
        "mixed_segments": mixed,
        "short_turn_unreliable_segments": short_flagged,
        "known_limitation": "Turns shorter than one 3 s analysis window cannot be resolved: the "
                            "overlapping windows are dominated by the neighbouring speaker. Such "
                            "segments are flagged short_turn_unreliable=true and forced to "
                            "confidence=low. Observed example: in the 21 Dec call the 0.66 s "
                            "'Yes, sir.' and the short 'I haven't completed anything' are labelled "
                            "with the neighbouring speaker. Do NOT use short-turn labels as "
                            "attribution evidence.",
        "segments": out_segs,
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "runtime_s": round(time.time() - t0, 1),
    }
    suffix = os.environ.get("DIAR_SUFFIX", "")
    jf = Path(str(out_prefix) + f"_diarized{suffix}.json")
    jf.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    tf = Path(str(out_prefix) + f"_diarized{suffix}.txt")
    lines = [
        "# Call transcript — DIARIZED (v3)",
        f"# audio: {audio_path.name}",
        f"# source_segments: {segments_path.name}",
        f"# embedding_model: {MODEL_ID}",
        f"# silhouette={round(sil,4)} balance={round(balance,4)} windows={len(wins)} sizes={n0}/{n1}",
        f"# RELIABILITY: {result['reliability']['verdict']}",
        f"# NAME MAPPING: confidence={mapping['confidence']}"
        + (f" REJECTED — {mapping['rejected_reason']}" if mapping["rejected_reason"] else ""),
        "# NOTE: clusters are acoustically measured; cluster->name is a content-anchored inference.",
        "#       MIXED = window vote and segment embedding disagreed, or signals too weak.",
        f"#       SHORT TURNS (<{WIN_S}s) ARE UNRELIABLE: {short_flagged} segments flagged. They are",
        "#       dominated by the neighbouring speaker's window. Do not use them as attribution.",
        "#       Original transcript untouched.", "",
    ]
    for s in out_segs:
        lines.append(f"[{s['start']:07.2f} --> {s['end']:07.2f}] {s['speaker']:<14} "
                     f"({s['confidence']}, {s['signal']}): {s['text'].strip()}")
    tf.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"wrote {jf.name} | sil={round(sil,4)} bal={round(balance,4)} sizes={n0}/{n1} "
          f"reliable={reliable} | mapping={mapping['assigned']} conf={mapping['confidence']} "
          f"rejected={mapping['rejected_reason']} | counts={counts} mixed={mixed} | {result['runtime_s']}s")
    return result


if __name__ == "__main__":
    import hashlib

    def sha(p):
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                h.update(b)
        return h.hexdigest()

    REC = Path("/Users/srujansai/Desktop/VS R&D CP/02_memory/sources/recordings")

    JOBS = [
        {
            "audio": REC / "2026-12-21/Vinay Gahlot(07976828201)_20261221162900.mp3",
            "segments": REC / "2026-12-21/vinay_20261221_1629_transcript_segments.json",
            "prefix": REC / "2026-12-21/vinay_20261221_1629",
            "primary_range": None,
            "verify_anchors": [
                ("Vinay Gahlot", 69, "'build production level code how to structure the code' — "
                                      "part of the unbroken critique addressed to Srujan."),
                ("Vinay Gahlot", 71, "'focus on this part as well' — same critique."),
                ("Vinay Gahlot", 110, "'how to build production level code, how to structure it' — "
                                      "same critique."),
                ("Vinay Gahlot", 140, "'the video extraction part is the first one priority from my "
                                      "side' — Vinay stating his own priority order."),
                ("Srujan", 74, "'Yes, sir.' — Srujan's reply inside Vinay's critique."),
                ("Srujan", 79, "'I haven't completed anything' — Srujan answering Vinay's question "
                               "about completed work."),
                ("Srujan", 153, "'ok I will do it' — Srujan accepting the hosting request."),
            ],
            "mapping_confidence": "medium",
        },
        {
            "audio": REC / "2026-12-20/Vinay Gahlot(00917976828201)_20261220200429.mp3",
            "segments": REC / "2026-12-20/vinay_20261220_2004_transcript_segments.json",
            "prefix": REC / "2026-12-20/vinay_20261220_2004",
            "primary_range": (88, 96, "Vinay Gahlot",
                              "Vinay directing the OCR/video plan and offering to talk to Harshal — "
                              "a requester role, not the implementer."),
            "verify_anchors": [
                ("Srujan", 23, "'i'm trying some seven eight variants of methods i'm comparing' — "
                               "Srujan describing his own benchmark work."),
                ("Srujan", 82, "'it is normal now so we need to make it more clear' — Srujan reporting "
                               "the state of his own OCR extraction."),
                ("Srujan", 91, "'i have already saved the idea in which way the page is already fixed' — "
                               "Srujan describing his own method work."),
                ("Vinay Gahlot", 47, "'I need to demo it tomorrow evening' — Vinay is the one demoing."),
                ("Vinay Gahlot", 86, "'prescription thing now ... this is not the highest priority' — "
                                     "Vinay setting priority, matching the 20 Dec event record."),
                ("Vinay Gahlot", 103, "'so my expectation is ... I want to make a very structured output' — "
                                      "Vinay stating what he expects from the product."),
            ],
            "mapping_confidence": "medium",
        },
    ]

    only = sys.argv[1] if len(sys.argv) > 1 else None
    for job in JOBS:
        if only and only not in str(job["prefix"]):
            continue
        meta = {"audio_sha256": sha(job["audio"]), "segments_sha256": sha(job["segments"]),
                "mapping_confidence": job["mapping_confidence"]}
        print(f"\n=== {job['audio'].name} ===")
        diarize(job["audio"], job["segments"], job["prefix"],
                job["primary_range"], job["verify_anchors"], meta)
