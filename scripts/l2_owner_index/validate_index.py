#!/usr/bin/env python3
"""Independent validation of the final owner-concern index against raw.md.

Re-parses raw.md directly (read-only), recomputes every text hash, and checks the
deliverable JSONL row by row. Exits non-zero on any failure.
"""
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP")
sys.path.insert(0, str(ROOT / "scripts/l2_owner_index"))
from parse_raw import parse_entries  # noqa: E402

INDEX = ROOT / "02_memory/knowledge/OWNER_CONCERN_INDEX_2026-12-17.jsonl"
RAW = ROOT / "raw.md"
REQUIRED = ["owner_id", "timestamp", "text_sha256", "source_class", "provenance",
            "primary_concern", "secondary_concerns", "affected_projects", "status",
            "retrieval_path", "related_source_call_ids", "next_unblocked_action"]
STATUS = {"active", "completed", "superseded", "unresolved", "conflicting"}


def main() -> None:
    raw_text = RAW.read_text(encoding="utf-8")
    parsed = {e["owner_id"]: e for e in parse_entries(raw_text)}
    rows = [json.loads(line) for line in INDEX.read_text(encoding="utf-8").splitlines() if line.strip()]
    errors = []
    ids = [r["owner_id"] for r in rows]
    expected = [f"O-{n:04d}" for n in range(1, 1041)]
    if ids != expected:
        errors.append(f"owner id sequence mismatch: {len(ids)} rows, first diff {[(a,b) for a,b in zip(ids,expected) if a!=b][:3]}")
    if len(set(ids)) != len(ids):
        errors.append("duplicate owner ids")
    groups = defaultdict(list)
    for r in rows:
        groups[r["text_sha256"]].append(r["owner_id"])
    for r in rows:
        oid = r["owner_id"]
        for k in REQUIRED:
            if k not in r:
                errors.append(f"{oid}: missing {k}")
        for k in ("owner_id", "timestamp", "text_sha256", "primary_concern", "status",
                  "retrieval_path", "next_unblocked_action"):
            if r.get(k) in (None, ""):
                errors.append(f"{oid}: empty {k}")
        if not isinstance(r.get("secondary_concerns"), list):
            errors.append(f"{oid}: secondary_concerns is not a list")
        if not r.get("affected_projects"):
            errors.append(f"{oid}: empty affected_projects")
        if not isinstance(r.get("related_source_call_ids"), list):
            errors.append(f"{oid}: related_source_call_ids is not a list")
        if r.get("status") not in STATUS:
            errors.append(f"{oid}: bad status {r.get('status')}")
        e = parsed.get(oid)
        if e is None:
            errors.append(f"{oid}: not found in raw.md")
            continue
        h = hashlib.sha256(e["text"].encode("utf-8")).hexdigest()
        if h != r["text_sha256"] or h != e["stated_text_sha256"]:
            errors.append(f"{oid}: hash mismatch")
        if r["timestamp"] != e["timestamp"]:
            errors.append(f"{oid}: timestamp mismatch {r['timestamp']} != {e['timestamp']}")
        if f"@L{e['line']}" not in r["retrieval_path"]:
            errors.append(f"{oid}: retrieval path line mismatch")
        if r.get("confidence") == "low" and "L2 verify with owner" not in (r.get("next_unblocked_action") or ""):
            errors.append(f"{oid}: low confidence without L2 verify action")
        siblings = set(groups[r["text_sha256"]]) - {oid}
        if siblings and not siblings.issubset(set(r["related_source_call_ids"])):
            errors.append(f"{oid}: siblings missing from related ids")
        if oid in r["related_source_call_ids"]:
            errors.append(f"{oid}: self reference in related ids")
    print(f"rows: {len(rows)}; unique ids: {len(set(ids))}; unique texts: {len(groups)}")
    print(f"status: {dict(Counter(r['status'] for r in rows))}")
    print(f"confidence: {dict(Counter(r['confidence'] for r in rows))}")
    print(f"timestamp basis: {dict(Counter(r['provenance']['timestamp_basis'] for r in rows))}")
    if errors:
        print(f"FAIL: {len(errors)} errors")
        for e in errors[:40]:
            print(" -", e)
        raise SystemExit(1)
    print("PASS: 1040 rows, every text hash recomputed from raw.md and matched, all required fields present")


if __name__ == "__main__":
    main()
