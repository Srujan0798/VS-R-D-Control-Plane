#!/usr/bin/env python3
"""Read-only parser for raw.md owner entries. Extracts O-XXXX blocks and fields.

Does not modify raw.md. Writes parsed JSON to a staging path under the L2 draft dir.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

RAW = Path("/Users/srujansai/Desktop/VS R&D CP/raw.md")
OUT = Path("/Users/srujansai/Desktop/VS R&D CP/02_memory/knowledge/_l2_staging/parsed_owner_entries.json")

HEADER_RE = re.compile(r"^## ([OAS])-(\d{4})\s*$", re.M)

def parse_entries(text: str):
    matches = list(HEADER_RE.finditer(text))
    entries = []
    for i, m in enumerate(matches):
        kind, num = m.group(1), m.group(2)
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[start:end]
        if kind != "O":
            continue
        rec = {"owner_id": f"O-{num}", "line": text.count("\n", 0, m.start()) + 1}
        # timestamp line: either a per-turn time or the source anchor time
        tm = re.search(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} IST)\s*$", block, re.M)
        rec["timestamp"] = tm.group(1) if tm else None
        rec["timestamp_basis"] = "per_turn" if tm else None
        rec["timestamp_note"] = None
        if not tm:
            im = re.search(r"^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?[+-]\d{2}:\d{2})\s*$", block, re.M)
            if im:
                rec["timestamp"] = im.group(1)
                rec["timestamp_basis"] = "per_turn_iso"
        if not tm and not rec["timestamp"]:
            am = re.search(r"^(per-turn time unavailable; exported at (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} IST);.*)$", block, re.M)
            if am:
                rec["timestamp_note"] = am.group(1).strip()
                rec["timestamp"] = am.group(2)
                rec["timestamp_basis"] = "source_anchor_export"
        sm = re.search(r"^source: (.+)$", block, re.M)
        rec["source"] = sm.group(1).strip() if sm else None
        sfm = re.search(r"^source file: (.+)$", block, re.M)
        rec["source_file"] = sfm.group(1).strip() if sfm else None
        sfh = re.search(r"^source file sha256: `?([0-9a-f]{64})`?", block, re.M)
        rec["source_file_sha256"] = sfh.group(1) if sfh else None
        th = re.search(r"^text sha256 after any marked redaction: `?([0-9a-f]{64})`?", block, re.M)
        rec["stated_text_sha256"] = th.group(1) if th else None
        cm = re.search(r"^classification: (.+)$", block, re.M)
        rec["classification"] = cm.group(1).strip() if cm else None
        # text block
        tb = re.search(r"^~~~~text\n(.*?)\n?^~~~~\s*$", block, re.M | re.S)
        if tb:
            rec["text"] = tb.group(1)
        else:
            rec["text"] = None
        entries.append(rec)
    return entries

def main():
    text = RAW.read_text(encoding="utf-8")
    entries = parse_entries(text)
    ids = [e["owner_id"] for e in entries]
    print(f"parsed entries: {len(entries)}")
    print(f"unique ids: {len(set(ids))}")
    dups = sorted({i for i in ids if ids.count(i) > 1})
    print(f"duplicates: {dups[:10]} (count {len(dups)})")
    expected = {f"O-{n:04d}" for n in range(1, 1041)}
    missing = sorted(expected - set(ids))
    extra = sorted(set(ids) - expected)
    print(f"missing vs O-0001..O-1040: {missing[:20]} (count {len(missing)})")
    print(f"extra beyond O-1040: {extra[:20]} (count {len(extra)})")
    no_text = [e["owner_id"] for e in entries if e["text"] is None]
    print(f"entries without parsed text: {no_text[:10]} count={len(no_text)}")
    # hash validation: sha256 of exact text body, utf-8
    ok = bad = 0
    bad_ids = []
    for e in entries:
        if e["text"] is None or e["stated_text_sha256"] is None:
            continue
        h = hashlib.sha256(e["text"].encode("utf-8")).hexdigest()
        if h == e["stated_text_sha256"]:
            ok += 1
        else:
            bad += 1
            bad_ids.append(e["owner_id"])
    print(f"text hash match: {ok}; mismatch: {bad}; mismatched ids: {bad_ids[:20]}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"wrote {OUT}")

if __name__ == "__main__":
    main()
