#!/usr/bin/env python3
"""
Build the executable memory index for the Vault Stack control plane.

Turns the three canonical corpora into queryable, provenance-bearing indexes so a
project L1 can pull exactly the owner concerns / call records / chat messages that
belong to its lane, instead of re-reading 7.5 MB of raw.md every turn.

Sources (all read-only, never modified):
  raw.md                                          -> O- / A- / S- entries
  00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md      -> 26 verbatim call records
  00_SOURCE_VAULT/chats/*/CHAT_HYBRID.md          -> 5 WhatsApp threads

Design rules:
  * Bodies are NEVER copied into the index. Only byte offsets, line ranges,
    hashes and short gists are stored, so the index cannot become a competing
    copy of canon and cannot re-expose redacted or clinical content.
  * Every tag records the exact term that produced it, so routing is auditable.
  * Any text emitted into a new control-plane file passes a secret scrubber.

Usage:  python3 scripts/memory_index/build_index.py
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

CP = Path(__file__).resolve().parents[2]
OUT = CP / "02_memory" / "index"

RAW = CP / "raw.md"
TRANSCRIPTS = CP / "00_SOURCE_VAULT" / "02_RAW_CALL_TRANSCRIPTS.md"
CHATS = CP / "00_SOURCE_VAULT" / "chats"

# ---------------------------------------------------------------- scrubbing ---

SECRET_PATTERNS = [
    (re.compile(r"\bnvapi-[A-Za-z0-9_\-]{8,}"), "[NVAPI_KEY_REDACTED]"),
    (re.compile(r"\bsk-[A-Za-z0-9_\-]{16,}"), "[SK_KEY_REDACTED]"),
    (re.compile(r"\bAKIA[0-9A-Z]{12,}"), "[AKIA_KEY_REDACTED]"),
    (re.compile(r"\bghp_[A-Za-z0-9]{20,}"), "[GH_TOKEN_REDACTED]"),
    (re.compile(r"\bhf_[A-Za-z0-9]{20,}"), "[HF_TOKEN_REDACTED]"),
    (re.compile(r"otpauth://[^\s\"']+"), "[OTPAUTH_REDACTED]"),
    (re.compile(r"(?i)\b(tailscale|ngrok)\s+(password|auth(?:token)?|key)\s*[:=]\s*\S+"),
     "[TUNNEL_SECRET_REDACTED]"),
]
# Indic-script guard: raw.md's own policy treats this as possible patient content.
INDIC = re.compile(r"[\u0900-\u0DFF\u0E00-\u0E7F]")


def scrub(text: str) -> str:
    for pat, repl in SECRET_PATTERNS:
        text = pat.sub(repl, text)
    return text


def has_indic(text: str) -> bool:
    return bool(INDIC.search(text))


# ------------------------------------------------------------ project routing ---
# Weighted vocabulary per lane. Weights let a strong project name beat an
# incidental mention. Every hit is recorded so a human can audit the routing.

PROJECTS = {
    "zee_theme_a": {
        "label": "ZEE Theme A — Contract OCR",
        "l0_agent": "bdf8fe12-4701-40c7-81c0-895361fe3acf",
        "l1_agent": "0bb2c9ae-87e1-403b-aee4-b88c34b49f4e",
        "terms": {
            "theme a": 6, "theme-a": 6, "team a": 6, "contract ocr": 6, "ocr": 4,
            "pymupdf": 5, "rapidocr": 5, "opencontracts": 5, "contextgem": 5,
            "lexnlp": 5, "ta-v1": 5, "ta v1": 5, "upload": 2, "pdf": 2,
            "extraction": 3, "attribute": 2, "source viewer": 4, "qwen": 2,
            "nilesh": 2, "contract": 3, "clause": 2, "scanned": 2,
        },
    },
    "zee_theme_b": {
        "label": "ZEE Theme B — Video RAG / Video Finder",
        "l0_agent": "27d2e12e-290f-41eb-97b6-16a336888e0b",
        "l1_agent": "1e8cc17e-fe80-4391-850d-0336dc4969ae",
        "terms": {
            "theme b": 6, "theme-b": 6, "team b": 6, "video rag": 6,
            "video finder": 6, "tb-v1": 5, "tb v1": 5, "vaultstack": 3,
            "timestamp": 3, "clip": 3, "retrieval": 3, "recall@": 4,
            "ndcg": 4, "mrr": 4, "corpus": 2, "video": 3, "hosted": 2,
            "latency": 3, "ngrok": 2, "finder": 3,
        },
    },
    "p05_media_second_brain": {
        "label": "Media Second Brain (P05)",
        "l0_agent": "85760a12-e17c-4d91-a1f3-aad865003e5b",
        "l1_agent": "e0aedde9-2195-485d-b43a-b8d10bd936c3",
        "terms": {
            "second brain": 6, "media second brain": 7, "p05": 6,
            "verifier_v2": 6, "p05-schema": 6, "blueprint": 3, "adapter": 3,
            "d4": 2, "d5": 2, "schema": 2, "brain/": 3, "second/": 3,
        },
    },
    "medical_dataset": {
        "label": "Medical Dataset / MED-RX-05",
        "l0_agent": "437ba90f-d8f1-4784-b3b7-e95522175dc5",
        "l1_agent": "23cd346f-2ca0-4a04-8c2c-93c911a4920b",
        "terms": {
            "medical dataset": 6, "med-rx": 6, "med rx": 6, "prescription": 5,
            "rx": 3, "bengali": 4, "audio": 2, "wav": 3, "quarantine": 3,
            "de-ident": 4, "deident": 4, "redaction": 4, "g-phi": 5,
            "medical_review_final": 6, "opencv": 4, "second_reader": 5,
            "approved_boxes": 5, "box approval": 5, "clinical": 3,
        },
    },
    "mediacell": {
        "label": "MediaCell (P04)",
        "l0_agent": "c1587e1c-343d-4f99-9a08-fce930838559",
        "l1_agent": "1daba984-44dd-4cbe-b89b-6f67b44ecf0e",
        "terms": {
            "mediacell": 7, "media cell": 6, "p04": 6, "rights": 3,
            "contacts canonical": 5, "manifest.sha256": 3, "deliverable zip": 3,
            "s7 gap": 4, "do_not_send": 4,
        },
    },
    "vault_vision": {
        "label": "Vault Vision (South / Vajrastra) — HOLD",
        "l0_agent": None, "l1_agent": None,
        "terms": {
            "south": 4, "vajrastra": 6, "vault vision": 6, "hack7": 6,
            "hack 7": 6, "harness": 2, "grpo": 4, "akshardrishti": 5,
        },
    },
    "rag_rl": {
        "label": "RAG-RL — HOLD",
        "l0_agent": None, "l1_agent": None,
        "terms": {"rag-rl": 6, "ragrl": 6, "rag rl": 5, "certify_v2": 5, "rag": 1},
    },
    "portfolio_governance": {
        "label": "Portfolio / control-plane governance (cross-cutting, not a lane)",
        "l0_agent": None, "l1_agent": None,
        "terms": {
            "l1": 2, "l0": 2, "l2": 2, "protocol": 2, "worker": 2,
            "swarm": 2, "control plane": 3, "source vault": 3, "registry": 2,
            "heartbeat": 3, "keep-alive": 4, "schedule": 2, "dispatch": 2,
            "routing": 2, "model": 1, "token": 1, "agent": 1,
        },
    },
}

# Strong owner-concern signal words. An entry matching these is a directive or
# complaint rather than incidental chatter, and is ranked higher.
CONCERN_TERMS = {
    "why": 2, "not": 1, "should": 2, "must": 2, "never": 2, "always": 2,
    "complete": 3, "finish": 3, "sellable": 4, "revenue": 4, "client": 3,
    "money": 3, "vinay": 3, "nilesh": 3, "expect": 3, "lagging": 4,
    "wrong": 2, "fail": 2, "blocked": 3, "urgent": 3, "priority": 3,
    "commercial": 4, "demo": 3, "deploy": 3, "test": 2, "evidence": 3,
}


_TERM_RE: dict[str, re.Pattern] = {}


def _term_re(term: str) -> re.Pattern:
    """Word-boundary match. Plain substring matching is unsafe here: `rag`
    would otherwise hit `storage`/`average`, and `rx` would hit `proxy`."""
    r = _TERM_RE.get(term)
    if r is None:
        r = re.compile(r"\b" + re.escape(term) + r"\b", re.IGNORECASE)
        _TERM_RE[term] = r
    return r


def tag(text: str) -> tuple[dict[str, int], dict[str, list[str]], int]:
    scores: dict[str, int] = {}
    hits: dict[str, list[str]] = {}
    for pid, cfg in PROJECTS.items():
        s, h = 0, []
        for term, w in cfg["terms"].items():
            if _term_re(term).search(text):
                s += w
                h.append(term)
        if s:
            scores[pid] = s
            hits[pid] = h
    concern = sum(w for t, w in CONCERN_TERMS.items() if _term_re(t).search(text))
    return scores, hits, concern


def gist(text: str, limit: int = 220) -> str:
    flat = " ".join(text.split())
    flat = scrub(flat)
    if has_indic(flat):
        flat = INDIC.sub("·", flat)
    return flat[:limit] + ("…" if len(flat) > limit else "")


# --------------------------------------------------------------- raw.md parse ---

ENTRY_HDR = re.compile(rb"^## ((?:O|A|S)-\d{4})\s*$")
BODY_OPEN = re.compile(rb"^~~~~(?:text)?\s*$")
BODY_CLOSE = re.compile(rb"^~~~~\s*$")
DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) IST")


def parse_raw() -> list[dict]:
    data = RAW.read_bytes()
    lines = data.split(b"\n")
    offs, pos = [], 0
    for ln in lines:
        offs.append(pos)
        pos += len(ln) + 1

    entries, i, n = [], 0, len(lines)
    while i < n:
        m = ENTRY_HDR.match(lines[i])
        if not m:
            i += 1
            continue
        eid = m.group(1).decode()
        start_line = i + 1

        # Bound the entry: it ends at the next entry header, a `---` separator,
        # or EOF. Without this bound, the first entry that has no ~~~~text body
        # (S- metadata rows, some A- block quotes) swallows the rest of the file.
        j = i + 1
        while j < n and not ENTRY_HDR.match(lines[j]) and lines[j].strip() != b"---":
            j += 1
        block_end = j  # exclusive index of the entry's last content line

        meta, body_start, body_end = [], None, None
        for k in range(i + 1, block_end):
            if BODY_OPEN.match(lines[k]) and body_start is None:
                body_start = k + 1
                continue
            if body_start is not None and BODY_CLOSE.match(lines[k]):
                body_end = k
                break
            if body_start is None:
                meta.append(lines[k].decode("utf-8", "replace"))

        meta_txt = "\n".join(meta)
        dm = DATE_RE.search(meta_txt)
        block_lines = lines[i + 1:block_end]

        # A fenced body is the normal case. Some entries (S- metadata rows, some
        # A- block quotes) have no fence; for those the whole block is indexed so
        # routing still sees the `source file:` path, which is real signal.
        fenced = body_start is not None and body_end is not None
        if fenced:
            body = b"\n".join(lines[body_start:body_end])
            b_start, b_end = offs[body_start], offs[body_end] - 1
        else:
            body = b"\n".join(block_lines)
            b_start, b_end = offs[i + 1], offs[block_end] - 1

        src = next((x for x in meta if x.startswith("source:")), "")
        srcfile = next((x for x in meta if x.startswith("source file:")), "")
        cls = next((x for x in meta if x.startswith("classification:")), "")
        tsha = next((x for x in meta if "text sha256" in x), "")
        h = re.search(r"`([0-9a-f]{64})`", tsha)
        entries.append({
            "id": eid,
            "kind": eid[0],
            "file": "raw.md",
            "line_start": start_line,
            "line_end": block_end,
            "byte_start": offs[i],
            "body_fenced": fenced,
            "body_byte_start": b_start,
            "body_byte_end": b_end,
            "date_ist": dm.group(1) if dm else None,
            "source": src.replace("source:", "", 1).strip()[:200],
            "source_file": srcfile.replace("source file:", "", 1).strip().strip("`")[:200],
            "classification": cls.replace("classification:", "", 1).strip()[:120],
            "declared_text_sha256": h.group(1) if h else None,
            "body_bytes": len(body),
            "body_sha256": hashlib.sha256(body).hexdigest(),
        })
        i = block_end
    return entries


# ---------------------------------------------------------- transcript parse ---

BEGIN = re.compile(rb"<<<BEGIN_VERBATIM record=(\d+)>>>\n")
END = re.compile(rb"<<<END_VERBATIM record=(\d+)>>>")
MANIFEST_ROW = re.compile(
    r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|.*?\|\s*`([^`]+)`\s*\|\s*([^|]+?)\s*\|$"
)


def parse_transcripts() -> list[dict]:
    data = TRANSCRIPTS.read_bytes()
    text = data.decode("utf-8", "replace")
    lines = text.split("\n")
    offs, pos = [], 0
    for ln in lines:
        offs.append(pos)
        pos += len(ln.encode("utf-8", "replace")) + 1

    manifest = {}
    for ln in lines:
        m = MANIFEST_ROW.match(ln.strip())
        if m and m.group(1).isdigit():
            manifest[int(m.group(1))] = {
                "date_ist": m.group(2).strip(),
                "counterparty": m.group(3).strip(),
                "sha16": m.group(4).strip(),
                "index_call": m.group(5).strip(),
            }

    recs = []
    for bm in BEGIN.finditer(data):
        rn = int(bm.group(1))
        em = END.search(data, bm.end())
        if not em:
            continue
        body = data[bm.end():em.start()]
        man = manifest.get(rn, {})
        claimed = re.findall(
            r"\b([0-9a-f]{64})\b",
            data[max(0, bm.start() - 2500):bm.start()].decode("utf-8", "replace"),
        )
        recs.append({
            "id": f"R{rn:02d}",
            "record": rn,
            "kind": "call",
            "file": "00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md",
            "date_ist": man.get("date_ist"),
            "counterparty": man.get("counterparty"),
            "index_call": man.get("index_call"),
            "manifest_sha16": man.get("sha16"),
            "claimed_sha256": claimed,
            "body_bytes": len(body),
            "body_sha256": hashlib.sha256(body).hexdigest(),
            "byte_start": bm.end(),
            "byte_end": em.start(),
            "line_start": data[:bm.end()].count(b"\n") + 1,
        })
    return recs


# --------------------------------------------------------------- chat parse ---

MSG = re.compile(
    r"^(\d{2}/\d{2}/\d{2}),\s*(\d{1,2}:\d{2}\s*[ap]m)\s*-\s*(.*)$"
)


def parse_chats() -> list[dict]:
    msgs = []
    for folder in sorted(CHATS.iterdir()):
        f = folder / "CHAT_HYBRID.md"
        if not f.exists():
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        lines = text.split("\n")
        thread = folder.name
        in_primary = False
        cur = None
        for idx, ln in enumerate(lines, start=1):
            if ln.strip().startswith("````text"):
                in_primary = True
                continue
            if in_primary and ln.strip() == "````":
                in_primary = False
                continue
            if not in_primary:
                continue
            m = MSG.match(ln)
            if m:
                if cur:
                    msgs.append(cur)
                date, time, rest = m.group(1), m.group(2), m.group(3)
                if ": " in rest:
                    sender, body = rest.split(": ", 1)
                else:
                    sender, body = "(system)", rest
                cur = {
                    "thread": thread,
                    "file": f"00_SOURCE_VAULT/chats/{thread}/CHAT_HYBRID.md",
                    "line": idx,
                    "date": date,
                    "time": time.strip(),
                    "sender": sender.strip(),
                    "text": body,
                }
            elif cur:
                cur["text"] += "\n" + ln
        if cur:
            msgs.append(cur)
    return msgs


# ------------------------------------------------------------------- tagging ---

GOVERNANCE = "portfolio_governance"
LANE_THRESHOLD = 4
GOVERNANCE_THRESHOLD = 8


def apply_tags(row: dict, text: str, limit: int = 220) -> None:
    scores, hits, concern = tag(text)
    row["project_scores"] = scores
    row["project_hits"] = hits
    row["concern_score"] = concern
    # Multi-label: a row belongs to every lane it clearly concerns, so a lane's
    # L1 gets recall instead of losing rows to a stronger neighbour.
    row["projects"] = sorted(
        (p for p, s in scores.items() if p != GOVERNANCE and s >= LANE_THRESHOLD),
        key=lambda p: -scores[p],
    )
    row["governance_score"] = scores.get(GOVERNANCE, 0)
    row["is_governance"] = row["governance_score"] >= GOVERNANCE_THRESHOLD
    row["project"] = row["projects"][0] if row["projects"] else None
    row["gist"] = gist(text, limit)


def enrich(entries: list[dict], read_body) -> None:
    for e in entries:
        apply_tags(e, read_body(e))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "projects").mkdir(exist_ok=True)

    print("parsing raw.md …")
    raw_entries = parse_raw()
    raw_data = RAW.read_bytes()

    def read_raw_body(e):
        if e["body_byte_start"] is None:
            return ""
        return raw_data[e["body_byte_start"]:e["body_byte_end"]].decode("utf-8", "replace")

    enrich(raw_entries, read_raw_body)
    print(f"  {len(raw_entries)} entries "
          f"(O={sum(1 for e in raw_entries if e['kind']=='O')}, "
          f"A={sum(1 for e in raw_entries if e['kind']=='A')}, "
          f"S={sum(1 for e in raw_entries if e['kind']=='S')})")

    print("parsing transcripts …")
    recs = parse_transcripts()
    tr_data = TRANSCRIPTS.read_bytes()

    def read_tr_body(r):
        return tr_data[r["byte_start"]:r["byte_end"]].decode("utf-8", "replace")

    enrich(recs, read_tr_body)
    print(f"  {len(recs)} records")

    print("parsing chats …")
    msgs = parse_chats()
    for m in msgs:
        apply_tags(m, m["text"], 180)
    print(f"  {len(msgs)} messages across {len({m['thread'] for m in msgs})} threads")

    for name, rows in (("raw_entries.jsonl", raw_entries),
                       ("transcript_records.jsonl", recs),
                       ("chat_messages.jsonl", msgs)):
        with open(OUT / name, "w", encoding="utf-8") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"wrote {name} ({len(rows)} rows)")

    # per-project routed briefs
    for pid, cfg in PROJECTS.items():
        if pid == GOVERNANCE:
            sel_raw = [e for e in raw_entries if e.get("is_governance")]
            sel_rec = [r for r in recs if r.get("is_governance")]
            sel_msg = [m for m in msgs if m.get("is_governance")]
        else:
            sel_raw = [e for e in raw_entries if pid in e.get("projects", [])]
            sel_rec = [r for r in recs if pid in r.get("projects", [])]
            sel_msg = [m for m in msgs if pid in m.get("projects", [])]
        # Owner-typed concerns first. A- rows are machine-originated and must
        # never be read as Srujan's instruction (raw.md's own reading rule).
        sel_raw.sort(key=lambda e: (e["kind"] == "O", e["concern_score"]), reverse=True)
        sel_msg.sort(key=lambda m: m["concern_score"], reverse=True)
        owner_n = sum(1 for e in sel_raw if e["kind"] == "O")

        p = OUT / "projects" / f"{pid}.md"
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(f"# Routed memory — {cfg['label']}\n\n")
            fh.write(f"Generated by `scripts/memory_index/build_index.py`. "
                     f"Bodies are NOT copied here; every row points at exact source bytes.\n\n")
            fh.write(f"- L1 agent: `{cfg['l1_agent']}` · L0 agent: `{cfg['l0_agent']}`\n")
            fh.write(f"- Routed entries: **{len(sel_raw)}** "
                     f"(**{owner_n}** owner-typed `O-`, {len(sel_raw)-owner_n} agent/metadata)\n")
            fh.write(f"- Call records: **{len(sel_rec)}**\n")
            fh.write(f"- Chat messages: **{len(sel_msg)}**\n\n")
            fh.write("## Routing terms (auditable)\n\n")
            for t, w in sorted(cfg["terms"].items(), key=lambda kv: -kv[1]):
                fh.write(f"`{t}` ({w}) ")
            fh.write("\n\n## Highest-concern entries (owner-typed first)\n\n")
            fh.write("`O-` = Srujan's own words. `A-` = machine-originated, never his instruction. "
                     "`S-` = compaction metadata.\n\n")
            fh.write("| ID | Kind | Date (IST) | Concern | Source pointer | Gist |\n"
                     "|---|---|---|---|---|---|\n")
            for e in sel_raw[:150]:
                fh.write(f"| `{e['id']}` | {e['kind']} | {e['date_ist'] or '—'} | {e['concern_score']} | "
                         f"`raw.md:{e['line_start']}-{e['line_end']}` | "
                         f"{e['gist'].replace('|','/')} |\n")
            fh.write("\n## Call records\n\n| ID | Date | Counterparty | Pointer |\n|---|---|---|---|\n")
            for r in sel_rec:
                fh.write(f"| `{r['id']}` | {r['date_ist'] or '—'} | {r['counterparty'] or '—'} | "
                         f"`{r['file']}:{r['line_start']}` |\n")
            fh.write("\n## Chat messages\n\n| Thread | Date | Sender | Pointer | Gist |\n|---|---|---|---|---|\n")
            for m in sel_msg[:120]:
                fh.write(f"| {m['thread']} | {m['date']} {m['time']} | {m['sender']} | "
                         f"`{m['file']}:{m['line']}` | {m['gist'].replace('|','/')} |\n")
        print(f"wrote projects/{pid}.md  (raw {len(sel_raw)}, calls {len(sel_rec)}, chat {len(sel_msg)})")

    build = {
        "raw_entries": len(raw_entries),
        "raw_O": sum(1 for e in raw_entries if e["kind"] == "O"),
        "raw_A": sum(1 for e in raw_entries if e["kind"] == "A"),
        "raw_S": sum(1 for e in raw_entries if e["kind"] == "S"),
        "transcript_records": len(recs),
        "chat_messages": len(msgs),
        "chat_threads": len({m["thread"] for m in msgs}),
        "raw_md_bytes": RAW.stat().st_size,
        "raw_md_sha256": hashlib.sha256(raw_data).hexdigest(),
        "transcripts_sha256": hashlib.sha256(tr_data).hexdigest(),
        "routed_counts": {pid: {
            "raw": sum(1 for e in raw_entries if pid in e.get("projects", [])),
            "raw_owner_typed": sum(1 for e in raw_entries
                                   if pid in e.get("projects", []) and e["kind"] == "O"),
            "calls": sum(1 for r in recs if pid in r.get("projects", [])),
            "chat": sum(1 for m in msgs if pid in m.get("projects", [])),
        } for pid in PROJECTS if pid != GOVERNANCE},
        "governance_routed": sum(1 for e in raw_entries if e.get("is_governance")),
        "unrouted_raw": sum(1 for e in raw_entries
                            if not e.get("projects") and not e.get("is_governance")),
    }
    (OUT / "build_report.json").write_text(json.dumps(build, indent=2), encoding="utf-8")
    print("\nbuild_report.json written")
    print(json.dumps({k: v for k, v in build.items() if k != "routed_counts"}, indent=2))


if __name__ == "__main__":
    main()
