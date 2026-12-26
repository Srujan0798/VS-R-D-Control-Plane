#!/usr/bin/env python3
"""PNG header and hash only. Does not print pixels or open text."""
import hashlib
import json
import os
import struct
import sys

ROOT = "/Users/srujansai/Desktop/Med Dataset/work/rx_real_from_reviews_2026-12-17"
OUT = "/Users/srujansai/Desktop/VS R&D CP/05_returns/hack7_loop/medical_png_headers.json"
FOLDERS = ("redacted", "masks")


def png_ihdr(path):
    with open(path, "rb") as handle:
        head = handle.getvalue() if False else handle.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return {"png": False}
    width, height = struct.unpack(">II", head[16:24])
    return {"png": True, "width": width, "height": height}


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    rows = []
    for folder in FOLDERS:
        base = os.path.join(ROOT, folder)
        if not os.path.isdir(base):
            rows.append({"folder": folder, "missing": True})
            continue
        names = sorted(n for n in os.listdir(base) if n.lower().endswith(".png"))
        for name in names:
            path = os.path.join(base, name)
            row = {"folder": folder, "name": name, "bytes": os.path.getsize(path)}
            row.update(png_ihdr(path))
            row["sha256"] = sha256(path)
            rows.append(row)
    payload = {"root": ROOT, "rows": rows, "count": len(rows)}
    with open(OUT, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2)
        handle.write("\n")
    print("WROTE %s rows=%d" % (OUT, len(rows)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
