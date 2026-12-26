#!/usr/bin/env python3
"""Transcribe pending Vault Stack call recordings into stored data sources.

Run with the Med Dataset venv (has faster-whisper 1.2.1):
    "/Users/srujansai/Desktop/Med Dataset/.venv-med/bin/python" transcribe_pending_calls.py

These are control-plane call recordings (Vinay / Nilesh), NOT patient audio.
No patient data is touched by this script.
"""
import os
import sys
import json
import time
from pathlib import Path

from faster_whisper import WhisperModel

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP/02_memory/sources/recordings")

# (audio path, output transcript path)
JOBS = [
    (ROOT / "2026-12-08" / "Vinay Gahlot(00917976828201)_20261208140339.mp3",
     ROOT / "2026-12-08" / "vinay_20261208_1403_transcript.txt"),
    (ROOT / "2026-12-09" / "Vinay Gahlot(07976828201)_20261209140740.mp3",
     ROOT / "2026-12-09" / "vinay_20261209_1407_transcript.txt"),
    (ROOT / "2026-12-10" / "Vinay Gahlot(00917976828201)_20261210165507.mp3",
     ROOT / "2026-12-10" / "vinay_20261210_1655_transcript.txt"),
    (ROOT / "2026-12-10" / "Vinay Gahlot(07976828201)_20261210165932.mp3",
     ROOT / "2026-12-10" / "vinay_20261210_1659_transcript.txt"),
    (ROOT / "2026-12-12" / "call_2026-12-12_1827.mp3",
     ROOT / "2026-12-12" / "vinay_20261212_1827_transcript.txt"),
]


def main() -> int:
    model_name = os.environ.get("WHISPER_MODEL", "large-v3")
    print(f"[init] loading faster-whisper {model_name} (int8, cpu)", flush=True)
    model = WhisperModel(model_name, device="cpu", compute_type="int8", cpu_threads=8)
    print("[init] model ready", flush=True)

    failures = []
    for audio, out in JOBS:
        if out.exists() and out.stat().st_size > 0:
            print(f"[skip] {out.name} already exists", flush=True)
            continue
        if not audio.exists():
            print(f"[MISS] audio not found: {audio}", flush=True)
            failures.append(str(audio))
            continue

        print(f"[run ] {audio.name}", flush=True)
        t0 = time.time()
        try:
            segments, info = model.transcribe(
                str(audio),
                language="en",
                beam_size=5,
                vad_filter=True,
                condition_on_previous_text=False,
            )
            lines = []
            for seg in segments:
                lines.append(seg.text.strip())
            body = " ".join(lines).strip()
        except Exception as exc:  # noqa: BLE001
            print(f"[FAIL] {audio.name}: {exc}", flush=True)
            failures.append(str(audio))
            continue

        header = (
            f"# Call transcript\n"
            f"# audio: {audio.name}\n"
            f"# audio_path: {audio}\n"
            f"# model: faster-whisper {model_name} int8 cpu\n"
            f"# language: {info.language} (p={info.language_probability:.3f})\n"
            f"# duration_s: {info.duration:.1f}\n"
            f"# transcribed_utc: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n"
            f"# NOTE: single-stream ASR, no speaker diarization. Speaker turns are not separated.\n"
            f"\n"
        )
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(header + body + "\n", encoding="utf-8")
        print(f"[done] {out.name}  chars={len(body)}  {time.time()-t0:.1f}s", flush=True)

    if failures:
        print(f"[summary] FAILED: {len(failures)}", flush=True)
        for f in failures:
            print(f"   - {f}", flush=True)
        return 1
    print("[summary] all pending calls transcribed", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
