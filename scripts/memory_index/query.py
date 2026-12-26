#!/usr/bin/env python3
"""
Query the Vault Stack executable memory index.

The index stores pointers, never copied bodies. This tool resolves a pointer back
to the exact source bytes, so what an L1 reads is always canon, never a stale copy.

Examples:
  python3 scripts/memory_index/query.py --project zee_theme_a --owner-only
  python3 scripts/memory_index/query.py --search 'vinay.*(demo|host)' --body
  python3 scripts/memory_index/query.py --id O-1153 --body
  python3 scripts/memory_index/query.py --id R26 --body
  python3 scripts/memory_index/query.py --thread vinay --since 2026-12-18
  python3 scripts/memory_index/query.py --verify
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

CP = Path(__file__).resolve().parents[2]
IDX = CP / "02_memory" / "index"

RAW = CP / "raw.md"
TRANSCRIPTS = CP / "00_SOURCE_VAULT" / "02_RAW_CALL_TRANSCRIPTS.md"

LANES = [
    "zee_theme_a", "zee_theme_b", "p05_media_second_brain",
    "medical_dataset", "mediacell", "vault_vision", "rag_rl",
]


def load(name: str) -> list[dict]:
    p = IDX / name
    if not p.exists():
        sys.exit(f"index missing: {p}\nrun: python3 scripts/memory_index/build_index.py")
    return [json.loads(l) for l in p.open(encoding="utf-8")]


_cache: dict[str, bytes] = {}


def src_bytes(path: Path) -> bytes:
    if path not in _cache:
        _cache[path] = path.read_bytes()
    return _cache[path]


def body_bytes_of(row: dict) -> bytes:
    """Exact source bytes for a row, read via stored offsets. Never a copy."""
    f = row.get("file", "")
    if f == "raw.md":
        data = src_bytes(RAW)
    elif f.endswith("02_RAW_CALL_TRANSCRIPTS.md"):
        data = src_bytes(TRANSCRIPTS)
    else:
        return row.get("text", "").encode("utf-8", "replace")
    # raw.md rows use body_byte_start/end; call rows use byte_start/end.
    s = row.get("body_byte_start", row.get("byte_start"))
    e = row.get("body_byte_end", row.get("byte_end"))
    if s is None or e is None:
        return b""
    return data[s:e]


def body_of(row: dict) -> str:
    return body_bytes_of(row).decode("utf-8", "replace")


def chat_body(row: dict) -> str:
    return row.get("text", "")


def show(row: dict, kind: str, with_body: bool) -> None:
    if kind == "raw":
        head = (f"[{row['id']}] kind={row['kind']} date={row.get('date_ist') or '-'} "
                f"concern={row.get('concern_score', 0)} "
                f"lanes={','.join(row.get('projects') or []) or '-'} "
                f"ptr=raw.md:{row['line_start']}-{row['line_end']}")
    elif kind == "call":
        head = (f"[{row['id']}] date={row.get('date_ist')} who={row.get('counterparty')} "
                f"concern={row.get('concern_score', 0)} "
                f"lanes={','.join(row.get('projects') or []) or '-'} "
                f"ptr={row['file']}:{row['line_start']}")
    else:
        head = (f"[{row['thread']}] {row['date']} {row['time']} <{row['sender']}> "
                f"concern={row.get('concern_score', 0)} "
                f"lanes={','.join(row.get('projects') or []) or '-'} "
                f"ptr={row['file']}:{row['line']}")
    print(head)
    if with_body:
        text = body_of(row) if kind in ("raw", "call") else chat_body(row)
        print("    " + "\n    ".join(text.strip().splitlines()[:400]))
    else:
        print("    " + (row.get("gist") or "").replace("\n", " "))
    print()


def main() -> None:
    ap = argparse.ArgumentParser(description="Query the Vault Stack memory index")
    ap.add_argument("--project", choices=LANES)
    ap.add_argument("--search", help="regex, case-insensitive")
    ap.add_argument("--id", help="e.g. O-1153, A-0042, R26")
    ap.add_argument("--thread", help="substring of chat thread folder name")
    ap.add_argument("--owner-only", action="store_true",
                    help="only O- entries (Srujan's own words)")
    ap.add_argument("--since", help="YYYY-MM-DD")
    ap.add_argument("--until", help="YYYY-MM-DD")
    ap.add_argument("--min-concern", type=int, default=0)
    ap.add_argument("--limit", type=int, default=40)
    ap.add_argument("--body", action="store_true", help="print full source body")
    ap.add_argument("--verify", action="store_true", help="re-hash bodies vs index")
    a = ap.parse_args()

    raw_rows = load("raw_entries.jsonl")
    call_rows = load("transcript_records.jsonl")
    chat_rows = load("chat_messages.jsonl")

    if a.verify:
        bad = 0
        for r in raw_rows:
            if hashlib.sha256(body_bytes_of(r)).hexdigest() != r["body_sha256"]:
                bad += 1
                print(f"  MISMATCH raw {r['id']}")
        for r in call_rows:
            if hashlib.sha256(body_bytes_of(r)).hexdigest() != r["body_sha256"]:
                bad += 1
                print(f"  MISMATCH call {r['id']}")
        print(f"verify: raw={len(raw_rows)} calls={len(call_rows)} chat={len(chat_rows)} "
              f"mismatches={bad}")
        return

    def date_ok(d: str | None) -> bool:
        if not d:
            return not (a.since or a.until)
        iso = d[:10].replace("/", "-")
        if a.since and iso < a.since:
            return False
        if a.until and iso > a.until:
            return False
        return True

    def match(row: dict, kind: str) -> bool:
        if a.project and a.project not in (row.get("projects") or []):
            return False
        if a.owner_only and kind == "raw" and row.get("kind") != "O":
            return False
        if a.thread and kind == "chat" and a.thread not in row.get("thread", ""):
            return False
        if a.id:
            rid = row.get("id", "")
            if rid.upper() != a.id.upper():
                return False
        if row.get("concern_score", 0) < a.min_concern:
            return False
        if not date_ok(row.get("date_ist") or row.get("date")):
            return False
        if a.search:
            text = body_of(row) if kind in ("raw", "call") else chat_body(row)
            if not re.search(a.search, text, re.I):
                return False
        return True

    out: list[tuple[dict, str]] = []
    for r in raw_rows:
        if match(r, "raw"):
            out.append((r, "raw"))
    for r in call_rows:
        if match(r, "call"):
            out.append((r, "call"))
    for r in chat_rows:
        if match(r, "chat"):
            out.append((r, "chat"))

    out.sort(key=lambda t: (t[1] != "raw", t[0].get("kind") == "O"
                            if t[1] == "raw" else True,
                            -t[0].get("concern_score", 0)))

    print(f"{len(out)} matching records "
          f"(raw={sum(1 for _,k in out if k=='raw')}, "
          f"calls={sum(1 for _,k in out if k=='call')}, "
          f"chat={sum(1 for _,k in out if k=='chat')})\n")
    for row, kind in out[: a.limit]:
        show(row, kind, a.body)
    if len(out) > a.limit:
        print(f"... {len(out) - a.limit} more. Raise --limit or narrow the filter.")


if __name__ == "__main__":
    main()
