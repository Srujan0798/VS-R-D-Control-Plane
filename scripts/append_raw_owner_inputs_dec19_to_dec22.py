#!/usr/bin/env python3
"""Append missing 18 Dec UI-typed owner messages from the interactive L2 only to raw.md and per-lane 00_raw_collection/*/raw.md.

Idempotent and strictly append-only on the root raw.md (preserves all existing bytes).
Applies narrow secret & Indic/patient-content redaction per G-PHI CLOSED.
"""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP")
RAW_PATH = ROOT / "raw.md"
MANIFEST_OUT = ROOT / "02_memory" / "sources" / "RAW_OWNER_INPUTS_DEC18_EVENING_TO_DEC22_MANIFEST.json"
PASEO_DB = Path.home() / ".paseo" / "paseo.db"
IST = timezone(timedelta(hours=5, minutes=30))

ALLOWED_CWDS = {
    "/Users/srujansai/Desktop/VS R&D CP": "control_plane",
    "/Users/srujansai/Desktop/Med Dataset": "03_p02_medical_dataset",
    "/Users/srujansai/Desktop/mediaCell": "05_p04_mediacell",
    "/Users/srujansai/Desktop/ZEE": "06_zee",
    "/Users/srujansai/Desktop/Media Second Brain": "01_p05_media_second_brain",
    "/Users/srujansai/Desktop/RAGRL": "02_p01_rag_rl",
    "/Users/srujansai/Desktop/South": "04_p03_vault_vision",
}

LANE_FILES = {
    "01_p05_media_second_brain": ROOT / "00_raw_collection" / "01_p05_media_second_brain" / "raw.md",
    "02_p01_rag_rl": ROOT / "00_raw_collection" / "02_p01_rag_rl" / "raw.md",
    "03_p02_medical_dataset": ROOT / "00_raw_collection" / "03_p02_medical_dataset" / "raw.md",
    "04_p03_vault_vision": ROOT / "00_raw_collection" / "04_p03_vault_vision" / "raw.md",
    "05_p04_mediacell": ROOT / "00_raw_collection" / "05_p04_mediacell" / "raw.md",
    "06_zee": ROOT / "00_raw_collection" / "06_zee" / "raw.md",
}


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_text(text: str) -> str:
    return sha_bytes(text.encode("utf-8"))


def parse_iso(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def fmt_dt(dt: datetime | None) -> str:
    if dt is None:
        return "time not recorded"
    return dt.astimezone(IST).strftime("%Y-%m-%d %H:%M:%S IST")


def redact(text: str) -> tuple[str, list[str]]:
    """Narrow safety redaction preserving owner wording while protecting secrets and G-PHI."""
    hits: list[str] = []

    def sub(pattern: str, repl: str, value: str, kind: str, flags: int = 0) -> str:
        nonlocal hits
        new, n = re.subn(pattern, repl, value, flags=flags)
        if n:
            hits.append(f"{kind}x{n}")
        return new

    text = sub(
        r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----[\s\S]*?-----END (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
        "[PRIVATE_KEY_REDACTED]",
        text,
        "private_key",
    )
    text = sub(r"\bsk-[A-Za-z0-9_-]{12,}\b", "[API_KEY_REDACTED]", text, "api_key")
    text = sub(r"\bAKIA[0-9A-Z]{16}\b", "[AWS_KEY_REDACTED]", text, "aws_key")
    text = sub(r"\bhf_[A-Za-z0-9]{16,}\b", "[HF_TOKEN_REDACTED]", text, "hf_token")
    text = sub(r"otpauth://\S+", "[AUTHENTICATOR_URI_REDACTED]", text, "authenticator", re.I)
    text = sub(
        r"(?i)\b((?:api[_ -]?key|access[_ -]?token|secret[_ -]?key|password|passwd|authenticator(?: seed)?|verification code|otp)\s*(?:is|was|:|=)\s*)([^\s,;\]\}]+)",
        r"\1[SECRET_REDACTED]",
        text,
        "secret_assignment",
    )
    text = sub(
        r'(?i)(["\'](?:api[_ -]?key|access[_ -]?token|secret[_ -]?key|password)["\']\s*:\s*["\'])([^"\']+)(["\'])',
        r"\1[SECRET_REDACTED]\3",
        text,
        "secret_json",
    )
    out = []
    for line in text.split("\n"):
        if re.search(r"[\u0900-\u09ff]", line):
            hits.append("possible_patient_or_indic_script_line")
            out.append("[LOCAL_SCRIPT_CONTENT_REDACTED]")
        else:
            out.append(line)
    return "\n".join(out), hits


def load_agent_meta() -> dict[str, tuple[str, str]]:
    meta: dict[str, tuple[str, str]] = {}
    for p in Path.home().glob(".paseo/agents/*/*.json"):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            meta[d["id"]] = (d.get("title") or d.get("name") or d["id"], d.get("cwd") or "")
        except Exception:
            continue
    meta.setdefault("2a3aa31c-bfa3-4bac-8c7e-f7277890d696", ("VS-L2-ORCHESTRATOR", "/Users/srujansai/Desktop/VS R&D CP"))
    return meta


def infer_cp_lane(text: str) -> str | None:
    low = text.lower()
    if any(k in low for k in ("medical", "medgemma", "prescription", "rx-0", "rx_clean", "de-id", "audio", "lama")):
        return "03_p02_medical_dataset"
    if any(k in low for k in ("mediacell", "media cell", "117", "196", "outreach")):
        return "05_p04_mediacell"
    if any(k in low for k in ("zee", "nilesh", "contract ocr", "theme a", "theme b", "video finder")):
        return "06_zee"
    if any(k in low for k in ("second brain", "2nd brain", "p05")):
        return "01_p05_media_second_brain"
    if any(k in low for k in ("rag-rl", "rag rl", "bm25", "cross encoder", "issuer")):
        return "02_p01_rag_rl"
    if any(k in low for k in ("vault vision", "south", "vajrastra", "akshara", "indic ocr")):
        return "04_p03_vault_vision"
    return None


def main() -> None:
    before_bytes = RAW_PATH.read_bytes()
    before_sha = sha_bytes(before_bytes)
    raw_text = before_bytes.decode("utf-8", errors="replace")

    existing_pairs = {
        (int(m.group(1)), int(m.group(2)))
        for m in re.finditer(r"paseo-scope-(\d+);.*?user_message seq_start=(\d+)", raw_text)
    }
    o_nums = [int(m.group(1)) for m in re.finditer(r"^## O-(\d+)\b", raw_text, re.M)]
    next_o = (max(o_nums) if o_nums else 568) + 1

    agent_meta = load_agent_meta()
    paseo_sha = sha_bytes(PASEO_DB.read_bytes())

    con = sqlite3.connect(f"file:{PASEO_DB}?mode=ro", uri=True)
    cur = con.cursor()
    cur.execute(
        """
        SELECT s.id, s.agent_id, r.seq_start, r.client_message_id, r.row
        FROM timeline_rows r
        JOIN timeline_scopes s ON r.scope_id = s.id
        WHERE r.item_type='user_message'
          AND (r.client_message_id LIKE 'msg_%' OR r.client_message_id LIKE 'draft_msg_%')
        ORDER BY r.seq_start
        """
    )

    records = []
    for scope_id, agent_id, seq_start, cmid, raw_row in cur.fetchall():
        if (scope_id, seq_start) in existing_pairs:
            continue
        payload = json.loads(raw_row)
        ts = payload.get("timestamp") or ""
        if ts < "2026-12-18T12:00":
            continue
        title, cwd = agent_meta.get(agent_id, ("UNKNOWN", "UNKNOWN"))
        if cwd not in ALLOWED_CWDS:
            continue
        if agent_id != "2a3aa31c-bfa3-4bac-8c7e-f7277890d696":
            continue

        item = payload.get("item") or {}
        text = item.get("text") or ""
        if not text.strip():
            cur.execute(
                "SELECT text_json FROM timeline_text WHERE scope_id=? AND seq_start=? ORDER BY seq",
                (scope_id, seq_start),
            )
            parts = [r[0] for r in cur.fetchall()]
            if parts:
                extracted = []
                for p in parts:
                    try:
                        obj = json.loads(p)
                        extracted.append(obj.get("text", "") if isinstance(obj, dict) else str(obj))
                    except Exception:
                        extracted.append(str(p))
                text = "\n".join(extracted)

        text_clean = re.sub(r"<chat-history-summary>[\s\S]*?</chat-history-summary>", "", text).strip()
        if not text_clean:
            continue
        redacted_text, redactions = redact(text_clean.replace("\r\n", "\n").replace("\r", "\n"))
        dt = parse_iso(ts)
        records.append({
            "dt": dt,
            "ts_iso": ts,
            "ts_ist": fmt_dt(dt),
            "date": ts[:10],
            "scope_id": scope_id,
            "seq_start": seq_start,
            "cmid": cmid,
            "turn_id": payload.get("turnId"),
            "agent_id": agent_id,
            "agent_title": title,
            "cwd": cwd,
            "lane_bucket": ALLOWED_CWDS[cwd],
            "text": redacted_text,
            "text_sha256": sha_text(redacted_text),
            "redactions": redactions,
        })
    con.close()

    records.sort(key=lambda r: (r["dt"] or datetime.max.replace(tzinfo=timezone.utc), r["scope_id"], r["seq_start"]))

    by_date = Counter(r["date"] for r in records)
    by_lane = Counter(r["lane_bucket"] for r in records)

    # 1. Append to root raw.md
    blocks = []
    if records:
        blocks.append(
            "\n\n---\n\n"
            "# Part V — Chronological UI-Typed Owner Inputs Supplement (2026-12-18 evening to 2026-12-22)\n\n"
            f"Appended append-only on {fmt_dt(datetime.now(timezone.utc))} by VS-L2-ORCHESTRATOR from `~/.paseo/paseo.db` "
            f"(`client_message_id LIKE 'msg_%' OR 'draft_msg_%'`, pre-existing `{len(before_bytes)}` bytes preserved intact). "
            "Every entry below is verbatim Srujan-typed input after narrow secret/G-PHI redaction.\n"
        )
    lane_additions: dict[str, list[tuple[str, dict]]] = {k: [] for k in LANE_FILES}

    for rec in records:
        oid = f"O-{next_o:04d}"
        next_o += 1
        rec["entry_id"] = oid
        fence = "~~~~"
        while fence in rec["text"]:
            fence += "~"
        red_note = f"\nredactions: `{', '.join(rec['redactions'])}`" if rec["redactions"] else ""
        block = (
            f"\n---\n\n"
            f"## {oid}\n\n"
            f"{rec['ts_ist']}\n"
            f"typed owner input.\n"
            f"source: paseo_timeline; paseo-scope-{rec['scope_id']}; agent={rec['agent_title']} ({rec['agent_id']}); "
            f"cwd={rec['cwd']}; user_message seq_start={rec['seq_start']}; turnId={rec['turn_id']}; cmid={rec['cmid']}.\n"
            f"source file: `/Users/srujansai/.paseo/paseo.db`\n"
            f"source file sha256: `{paseo_sha}`\n"
            f"text sha256 after any marked redaction: `{rec['text_sha256']}`{red_note}\n"
            f"classification: owner_typed (`R1_UI_MSG`)\n\n"
            f"{fence}text\n{rec['text']}\n{fence}\n"
        )
        blocks.append(block)

        target_lane = rec["lane_bucket"] if rec["lane_bucket"] in LANE_FILES else infer_cp_lane(rec["text"])
        if target_lane in LANE_FILES:
            lane_additions[target_lane].append((block, rec))

    if blocks:
        with RAW_PATH.open("a", encoding="utf-8") as handle:
            handle.write("".join(blocks))

    after_bytes = RAW_PATH.read_bytes()
    assert after_bytes[:len(before_bytes)] == before_bytes, "Append-only invariant violated on raw.md!"
    after_sha = sha_bytes(after_bytes)

    # 2. Append genuine UI-typed owner entries to each 00_raw_collection/*/raw.md
    lane_stats = {}
    for lane_key, lane_path in LANE_FILES.items():
        if not lane_path.exists():
            continue
        lane_before = lane_path.read_bytes()
        lane_text = lane_before.decode("utf-8", errors="replace")
        lane_existing = {
            (int(m.group(1)), int(m.group(2)))
            for m in re.finditer(r"paseo-scope-(\d+);.*?user_message seq_start=(\d+)", lane_text)
        }
        to_append = [
            (blk, rec)
            for blk, rec in lane_additions.get(lane_key, [])
            if (rec["scope_id"], rec["seq_start"]) not in lane_existing
        ]
        if to_append:
            header = (
                f"\n\n---\n\n"
                f"## GENUINE OWNER-TYPED REMEDIATION SUPPLEMENT (2026-12-18 evening to 2026-12-22)\n\n"
                f"Note per `00_governance/RAW_COLLECTION_DEFECT_2026-12-13.md`: prior D1–D6 agent-voice lines above remain preserved "
                f"only as historical quarantine evidence and MUST NOT be treated as owner voice. "
                f"The {len(to_append)} entries below are verified UI-typed (`msg_`/`draft_msg_`) Srujan entries.\n"
            )
            with lane_path.open("a", encoding="utf-8") as handle:
                handle.write(header + "".join(blk for blk, _ in to_append))
        lane_after = lane_path.read_bytes()
        assert lane_after[:len(lane_before)] == lane_before, f"Append-only violated on {lane_path}"
        lane_stats[lane_key] = {
            "path": str(lane_path),
            "appended_entries": len(to_append),
            "sha256": sha_bytes(lane_after),
        }

    manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "paseo_db_sha256": paseo_sha,
        "raw_md_before_bytes": len(before_bytes),
        "raw_md_before_sha256": before_sha,
        "raw_md_after_bytes": len(after_bytes),
        "raw_md_after_sha256": after_sha,
        "appended_count": len(records),
        "first_new_entry_id": records[0]["entry_id"] if records else None,
        "last_new_entry_id": records[-1]["entry_id"] if records else None,
        "counts_by_date": dict(sorted(by_date.items())),
        "counts_by_cwd_bucket": dict(sorted(by_lane.items())),
        "lane_collections_updated": lane_stats,
    }
    MANIFEST_OUT.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST_OUT.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
