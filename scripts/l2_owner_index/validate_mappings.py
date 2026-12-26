#!/usr/bin/env python3
"""Validate batch mapping files against the parsed owner entries (read-only)."""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP")
STAGE = ROOT / "02_memory/knowledge/_l2_staging"
PARSED = STAGE / "parsed_owner_entries.json"
MAPPINGS = STAGE / "mappings"

ALLOWED_STATUS = {"active", "completed", "superseded", "unresolved", "conflicting"}
ALLOWED_CONF = {"high", "medium", "low"}


def main() -> None:
    entries = json.loads(PARSED.read_text(encoding="utf-8"))
    groups = {}
    for e in entries:
        groups.setdefault(e["stated_text_sha256"], []).append(e["owner_id"])
    seen = {}
    problems = []
    for path in sorted(MAPPINGS.glob("mapping_*.jsonl")):
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                m = json.loads(line)
            except json.JSONDecodeError as exc:
                problems.append(f"{path.name}:{lineno}: invalid JSON ({exc})")
                continue
            h = m.get("text_sha256")
            if h in seen:
                problems.append(f"{path.name}:{lineno}: duplicate hash {h} (first {seen[h]})")
            seen[h] = f"{path.name}:{lineno}"
            if h not in groups:
                problems.append(f"{path.name}:{lineno}: hash not in raw.md {h}")
                continue
            if sorted(m.get("owner_ids", [])) != sorted(groups[h]):
                problems.append(f"{path.name}:{lineno}: owner_ids {m.get('owner_ids')} != {groups[h]}")
            if m.get("status") not in ALLOWED_STATUS:
                problems.append(f"{path.name}:{lineno}: bad status {m.get('status')}")
            if m.get("confidence") not in ALLOWED_CONF:
                problems.append(f"{path.name}:{lineno}: bad confidence {m.get('confidence')}")
            if m.get("confidence") == "low" and "L2 verify with owner" not in (m.get("next_unblocked_action") or ""):
                problems.append(f"{path.name}:{lineno}: low confidence without L2 verify action")
            if not (m.get("primary_concern") or "").strip():
                problems.append(f"{path.name}:{lineno}: empty primary_concern")
    missing = sorted(set(groups) - set(seen))
    if missing:
        problems.append(f"unmapped hashes: {len(missing)} (first {missing[:3]})")
    print(f"mapping rows: {len(seen)} / unique texts: {len(groups)}")
    conf = Counter()
    for path in MAPPINGS.glob("mapping_*.jsonl"):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                conf[json.loads(line).get("confidence")] += 1
    print(f"confidence: {dict(conf)}")
    if problems:
        print(f"PROBLEMS: {len(problems)}")
        for p in problems[:40]:
            print(" -", p)
        raise SystemExit(1)
    print("all mapping checks passed")


if __name__ == "__main__":
    main()
