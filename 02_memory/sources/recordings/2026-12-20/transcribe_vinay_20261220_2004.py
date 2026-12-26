#!/usr/bin/env python3
"""Transcribe the 20 Dec 2026 Vinay call (control-plane audio, NOT patient audio).

Approved local path per transcribe_pending_calls.py: faster-whisper large-v3
int8 cpu via the Med Dataset venv. Falls back to mlx_whisper only if
faster-whisper is unavailable in this interpreter.
"""
import json
import os
import time
from pathlib import Path

AUDIO = Path("/Users/srujansai/Desktop/VS R&D CP/02_memory/sources/recordings/2026-12-20/Vinay Gahlot(00917976828201)_20261220200429.mp3")
OUT = AUDIO.parent / "vinay_20261220_2004_transcript.txt"
OUTJSON = AUDIO.parent / "vinay_20261220_2004_transcript_segments.json"

model_name = os.environ.get("WHISPER_MODEL", "large-v3")
t0 = time.time()

try:
    from faster_whisper import WhisperModel

    print(f"[init] faster-whisper {model_name} int8 cpu", flush=True)
    model = WhisperModel(model_name, device="cpu", compute_type="int8", cpu_threads=8)
    print("[init] model ready", flush=True)
    segments, info = model.transcribe(
        str(AUDIO),
        language="en",
        beam_size=5,
        vad_filter=True,
        condition_on_previous_text=False,
    )
    rows = [
        {"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()}
        for s in segments
    ]
    engine = f"faster-whisper {model_name} int8 cpu"
    language = info.language
    lang_p = info.language_probability
    duration = info.duration
except ImportError:
    import mlx_whisper

    print("[init] faster-whisper unavailable; falling back to mlx_whisper", flush=True)
    result = mlx_whisper.transcribe(
        str(AUDIO),
        path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
        language="en",
        condition_on_previous_text=False,
    )
    rows = [
        {"start": round(s["start"], 2), "end": round(s["end"], 2), "text": s["text"].strip()}
        for s in result.get("segments", [])
    ]
    engine = "mlx-whisper whisper-large-v3-turbo"
    language = "en"
    lang_p = 1.0
    duration = 591.192

body = " ".join(r["text"] for r in rows).strip()
header = (
    "# Call transcript\n"
    f"# audio: {AUDIO.name}\n"
    f"# audio_path: {AUDIO}\n"
    f"# audio_sha256: 4f6e8835de29811a3a29152b04dfb148425ae08065cf8b054adf25e90a209268\n"
    f"# model: {engine}\n"
    f"# language: {language} (p={lang_p:.3f})\n"
    f"# duration_s: {duration:.1f}\n"
    f"# transcribed_utc: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n"
    f"# NOTE: single-stream ASR, no speaker diarization. Speaker turns are not separated.\n"
    f"# timestamps: per-segment start/end seconds in vinay_20261220_2004_transcript_segments.json\n"
    "\n"
)
OUT.write_text(header + body + "\n", encoding="utf-8")
OUTJSON.write_text(
    json.dumps(
        {
            "audio": AUDIO.name,
            "audio_sha256": "4f6e8835de29811a3a29152b04dfb148425ae08065cf8b054adf25e90a209268",
            "engine": engine,
            "language": language,
            "duration_s": duration,
            "transcribed_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "segments": rows,
        },
        indent=1,
        ensure_ascii=False,
    )
    + "\n",
    encoding="utf-8",
)
print(f"[done] {OUT.name} chars={len(body)} segments={len(rows)} {time.time()-t0:.1f}s", flush=True)
print("[done] transcript written", flush=True)
