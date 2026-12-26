#!/usr/bin/env python3
"""Local Whisper transcription; HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1"""
import os, sys, json
os.environ['HF_HUB_OFFLINE'] = '1'
os.environ['TRANSFORMERS_OFFLINE'] = '1'
from pathlib import Path

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 transcribe_local_whisper.py <audio_file> [output_json]")
        return 1
    audio_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2]) if len(sys.argv) > 2 else audio_path.with_suffix('.json')
    try:
        import whisper
    except ImportError:
        print("whisper not available; install openai-whisper")
        return 1
    model = whisper.load_model("large-v3", device="cpu")
    result = model.transcribe(str(audio_path), fp16=False, language="en", task="transcribe")
    out_path.write_text(json.dumps({
        "text": result["text"],
        "segments": result["segments"],
        "language": result["language"]
    }, indent=2))
    print(f"Transcription written to {out_path}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
