#!/usr/bin/env python3
"""Name-only census of Theme B modules. Does not run an eval."""
import os
import sys

ROOT = "/Users/srujansai/Desktop/ZEE"
OUT = "/Users/srujansai/Desktop/VS R&D CP/05_returns/hack7_loop/theme_b_module_census.txt"
NEEDLES = ("router", "fusion", "rerank", "whisper", "siglip", "qwen")
SKIP = {".git", "node_modules", "__pycache__", ".venv", "dist", "weights"}


def main():
    hits = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP and not d.startswith(".")]
        for name in filenames:
            if not name.endswith((".py", ".json", ".md", ".txt")):
                continue
            low = name.lower()
            matched = [n for n in NEEDLES if n in low]
            if not matched:
                continue
            path = os.path.join(dirpath, name)
            try:
                size = os.path.getsize(path)
            except OSError:
                continue
            hits.append("%s\t%d\t%s" % (",".join(matched), size, path))
    hits.sort()
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write("count=%d\n" % len(hits))
        for line in hits:
            handle.write(line + "\n")
    print("WROTE %s count=%d" % (OUT, len(hits)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
