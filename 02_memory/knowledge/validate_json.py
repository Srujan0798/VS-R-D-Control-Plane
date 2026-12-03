"""Validate one JSON or JSONL file inside raw/ or calls/. Prints OK or the first error. No eval, no other side effects."""
import json, os, sys
p = os.path.normpath(sys.argv[1]) if len(sys.argv) == 2 else ""
if not p or p.startswith(("/", "..")) or not p.startswith(("raw/", "calls/")):
    sys.exit("refused: path must be inside raw/ or calls/")
with open(p, encoding="utf-8") as f:
    if p.endswith(".jsonl"):
        for i, line in enumerate(f, 1):
            if line.strip():
                try: json.loads(line)
                except Exception as e: sys.exit(f"line {i}: {e}")
    else:
        json.load(f)
print("OK", p)
