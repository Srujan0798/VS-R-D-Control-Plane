#!/usr/bin/env python3
"""L1-B baseline pin re-verification for Theme B.

Re-hashes every file listed in baseline/snapshot_sha256.txt against the
baseline/snapshot/ tree and reports drift. Read-only. Exit 0 = baseline intact.
"""
import hashlib
import os
import sys

D = sys.argv[1] if len(sys.argv) > 1 else "/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_b_hosting"
snap = os.path.join(D, "baseline", "snapshot")
pinfile = os.path.join(D, "baseline", "snapshot_sha256.txt")

total = 0
bad = []
for line in open(pinfile):
    line = line.strip()
    if not line:
        continue
    want, rel = line.split(None, 1)
    rel = rel.strip()
    path = os.path.join(snap, rel)
    total += 1
    if not os.path.isfile(path):
        bad.append(("MISSING", rel))
        continue
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    got = h.hexdigest()
    if got != want:
        bad.append(("MISMATCH", rel, want, got))

print("baseline pin re-verified: checked=%d mismatches=%d" % (total, len(bad)))
for b in bad[:20]:
    print("  ", b)
sys.exit(1 if bad else 0)
