#!/usr/bin/env python3
"""Print full source text alongside its mapping for manual spot checks (read-only)."""
import json
import sys
from pathlib import Path

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP")
STAGE = ROOT / "02_memory/knowledge/_l2_staging"
entries = json.loads((STAGE / "parsed_owner_entries.json").read_text(encoding="utf-8"))
mappings = {}
for path in sorted((STAGE / "mappings").glob("mapping_*.jsonl")):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            m = json.loads(line)
            mappings[m["text_sha256"]] = m

LIMIT = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
by_id = {e["owner_id"]: e for e in entries}
for oid in sys.argv[1].split(","):
    e = by_id[oid]
    m = mappings.get(e["stated_text_sha256"], {})
    print("=" * 30, oid, e["timestamp"], f"{len(e['text'])} chars")
    print("SOURCE:", e["source"])
    print("-" * 10, "TEXT (truncated)" if len(e["text"]) > LIMIT else "TEXT")
    print(e["text"][:LIMIT])
    print("-" * 10, "MAPPING")
    print(json.dumps(m, ensure_ascii=False, indent=1))
