#!/usr/bin/env python3
"""Cross-reference owner IDs in raw_refined.md (guide only, never proof of coverage).

Read-only over raw_refined.md. Emits O-ID -> [section titles] to the staging dir.
"""
import json
import re
from pathlib import Path

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP")
REFINED = ROOT / "raw_refined.md"
OUT = ROOT / "02_memory/knowledge/_l2_staging/refined_crossref.json"

ID_RE = re.compile(r"O-\d{4}")
HEAD_RE = re.compile(r"^## (.+)$")


def main() -> None:
    mapping: dict[str, list[str]] = {}
    section = "(preamble)"
    for line in REFINED.read_text(encoding="utf-8").splitlines():
        h = HEAD_RE.match(line)
        if h:
            section = h.group(1).strip()
        for oid in ID_RE.findall(line):
            mapping.setdefault(oid, [])
            if section not in mapping[oid]:
                mapping[oid].append(section)
    OUT.write_text(json.dumps(mapping, indent=1), encoding="utf-8")
    print(f"refined sections referenced: {len(set(s for v in mapping.values() for s in v))}")
    print(f"owner ids referenced by refined: {len(mapping)}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
