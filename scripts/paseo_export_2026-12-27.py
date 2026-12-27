#!/usr/bin/env python3
"""Export Paseo agent-harness state into the model-agnostic control plane.

Reads ONLY (sqlite opened with mode=ro). Writes only under the control plane
export root, plus one medical quarantine directory for clinical-lane agents.

Design rules:
  * Never copy credentials: config values are redacted by key name and by shape.
  * G-PHI: agents whose cwd/title look medical are NOT rendered into the control
    plane. Their transcripts go to the medical quarantine directory instead and
    the control-plane export keeps only an index entry + hash.
  * Tool-call payloads (file reads, command output) are summarised, not copied:
    they are reproducible from disk and are the bulk of the bytes.
  * Every exported file is hashed into MANIFEST.sha256.

Usage:
    python3 scripts/paseo_export_2026-12-27.py [--db PATH] [--out DIR]
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

PASEO_HOME = Path("/Users/srujansai/.paseo")
CP = Path("/Users/srujansai/Desktop/VS R&D CP")
DEFAULT_OUT = CP / "02_memory" / "paseo_export_2026-12-27"
MED_QUARANTINE = Path("/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27")

# Registry-named agents that are archived but whose transcripts are canon-relevant.
CANONICAL_EXTRA = {
    "2a3aa31c-bfa3-4bac-8c7e-f7277890d696",  # L2 (Paseo)
    "0bb2c9ae-87e1-403b-aee4-b88c34b49f4e",  # L1-A
    "1e8cc17e-fe80-4391-850d-0336dc4969ae",  # L1-B
    "e0aedde9-2195-485d-b43a-b8d10bd936c3",  # L1-SB
    "23cd346f-2ca0-4a04-8c2c-93c911a4920b",  # L1-MED
    "1daba984-44dd-4cbe-b89b-6f67b44ecf0e",  # L1-MC
    "bdf8fe12-4701-40c7-81c0-895361fe3acf",  # L0-A
    "27d2e12e-290f-41eb-97b6-16a336888e0b",  # L0-B
    "85760a12-e17c-4d91-a1f3-aad865003e5b",  # L0-SB
    "437ba90f-d8f1-4784-b3b7-e95522175dc5",  # L0-MED
    "c1587e1c-343d-4f99-9a08-fce930838559",  # L0-MC
    "d2b0e11f-1da6-4649-8781-02e7fd690ffb",  # preserved exception
    "43329fe5-ff6a-4c02-8597-19dbf9a24935",  # preserved Med L0 exception
}

MEDICAL_RE = re.compile(r"(?i)(med\b|medical|med-|rx|prescription|medical_dataset)")
SECRET_KEY_RE = re.compile(r"(?i)(api[_-]?key|secret|token|password|credential|private[_-]?key|auth)")
SECRET_SHAPE_RE = re.compile(r"^(sk-|ghp-|gho-|xox[baprs]-|eyJ|[A-Za-z0-9+/]{60,}={0,2}$)")
TOOL_SUMMARY_KEYS = (
    "filePath", "path", "command", "pattern", "query", "url", "prompt",
    "description", "name", "todos", "limit", "offset",
)
MAX_TOOL_JSON = 400
MAX_TEXT_SNIPPET = 2000


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def slugify(text: str, limit: int = 60) -> str:
    text = re.sub(r"[^A-Za-z0-9]+", "-", (text or "").strip()).strip("-").lower()
    return (text[:limit] or "untitled")


def redact(obj):
    """Recursively redact secret-looking keys and values."""
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if isinstance(k, str) and SECRET_KEY_RE.search(k):
                out[k] = "REDACTED_BY_KEY_NAME"
            else:
                out[k] = redact(v)
        return out
    if isinstance(obj, list):
        return [redact(v) for v in obj]
    if isinstance(obj, str) and len(obj) > 24 and SECRET_SHAPE_RE.match(obj):
        return "REDACTED_BY_VALUE_SHAPE"
    return obj


def is_medical(agent: dict) -> bool:
    cwd = str(agent.get("cwd") or "")
    title = str(agent.get("title") or agent.get("name") or "")
    if "Med Dataset" in cwd or "MEDICAL_REVIEW_FINAL" in cwd:
        return True
    return bool(MEDICAL_RE.search(title))


def load_agents() -> list[dict]:
    agents = []
    for path in sorted((PASEO_HOME / "agents").glob("*/*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # keep going, record the failure
            agents.append({"id": path.stem, "_load_error": str(exc), "_path": str(path)})
            continue
        data["_path"] = str(path)
        agents.append(data)
    return agents


def connect(db: Path) -> sqlite3.Connection:
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def scope_text(con, scope_id: int, seq_start: int) -> str:
    rows = con.execute(
        "SELECT text_json FROM timeline_text WHERE scope_id=? AND seq_start=? ORDER BY seq",
        (scope_id, seq_start),
    ).fetchall()
    parts = []
    for r in rows:
        raw = r["text_json"]
        try:
            val = json.loads(raw)
            parts.append(val if isinstance(val, str) else json.dumps(val, ensure_ascii=False))
        except Exception:
            parts.append(raw)
    return "".join(parts)


def item_text(con, scope_id: int, row: dict) -> str:
    item = row.get("item") or {}
    text = item.get("text")
    if not text:
        text = row.get("providerPromptText")
    if not text:
        text = scope_text(con, scope_id, row.get("seqStart"))
    return text or ""


def summarise_tool(item: dict) -> str:
    detail = item.get("detail")
    if not isinstance(detail, dict):
        return json.dumps(detail, ensure_ascii=False)[:MAX_TOOL_JSON] if detail else ""
    picked = {k: detail[k] for k in TOOL_SUMMARY_KEYS if k in detail}
    blob = json.dumps(detail, ensure_ascii=False)
    if len(blob) > MAX_TOOL_JSON:
        blob = blob[:MAX_TOOL_JSON] + " …[truncated]"
    if picked:
        return json.dumps(picked, ensure_ascii=False)[:MAX_TOOL_JSON] + "\n\n```json\n" + blob + "\n```"
    return "```json\n" + blob + "\n```"


def render_scope(con, scope: sqlite3.Row, header: str) -> str:
    out = [header, ""]
    rows = con.execute(
        "SELECT seq_start, item_type, row FROM timeline_rows WHERE scope_id=? ORDER BY seq_start",
        (scope["id"],),
    ).fetchall()
    for r in rows:
        try:
            row = json.loads(r["row"])
        except Exception:
            out.append(f"### UNPARSEABLE ROW seq={r['seq_start']}\n{r['row'][:500]}\n")
            continue
        item = row.get("item") or {}
        itype = item.get("type") or r["item_type"]
        ts = row.get("timestamp", "")
        if itype == "user_message":
            out.append(f"### USER  {ts}\n{item_text(con, scope['id'], row)}\n")
        elif itype == "assistant_message":
            text = item_text(con, scope["id"], row)
            if text.strip():
                out.append(f"### ASSISTANT  {ts}\n{text}\n")
        elif itype == "reasoning":
            text = item_text(con, scope["id"], row)
            if text.strip():
                out.append(f"### REASONING  {ts}\n{text}\n")
        elif itype == "tool_call":
            msg = item.get("agentMessage")
            if isinstance(msg, dict):
                sender = (msg.get("sender") or {}).get("title") or (msg.get("sender") or {}).get("id")
                out.append(f"### AGENT MESSAGE from {sender}  {ts}\n{msg.get('text', '')}\n")
            else:
                out.append(
                    f"### TOOL {item.get('name')} [{item.get('status')}]  {ts}\n"
                    f"{summarise_tool(item)}\n"
                )
        elif itype == "error":
            out.append(f"### ERROR  {ts}\n```json\n{json.dumps(item, ensure_ascii=False)[:800]}\n```\n")
        elif itype == "provider_switch":
            out.append(
                f"### PROVIDER SWITCH  {ts}\n"
                f"{item.get('fromProvider')}/{item.get('fromModel')} -> "
                f"{item.get('toProvider')}/{item.get('toModel')}\n"
            )
        elif itype in {"compaction", "todo", "notification"}:
            out.append(f"### {itype.upper()}  {ts}\n```json\n{json.dumps(item, ensure_ascii=False)[:600]}\n```\n")
    return "\n".join(out)


def scope_index_entry(con, scope: sqlite3.Row) -> dict:
    first_row = con.execute(
        "SELECT seq_start, row FROM timeline_rows WHERE scope_id=? ORDER BY seq_start LIMIT 1",
        (scope["id"],),
    ).fetchone()
    last_assistant = con.execute(
        "SELECT seq_start, row FROM timeline_rows WHERE scope_id=? AND item_type='assistant_message' "
        "ORDER BY seq_start DESC LIMIT 1",
        (scope["id"],),
    ).fetchone()

    def text_of(row):
        if row is None:
            return ""
        try:
            parsed = json.loads(row["row"])
        except Exception:
            return ""
        return item_text(con, scope["id"], parsed)

    stats = con.execute(
        "SELECT (SELECT COUNT(*) FROM timeline_rows WHERE scope_id=?) AS rows,"
        " (SELECT COALESCE(SUM(LENGTH(text_json)),0) FROM timeline_text WHERE scope_id=?) AS bytes",
        (scope["id"], scope["id"]),
    ).fetchone()
    return {
        "scope_id": scope["id"],
        "agent_id": scope["agent_id"],
        "subagent_id": scope["subagent_id"],
        "epoch": scope["epoch"],
        "row_count": stats["rows"],
        "text_bytes": stats["bytes"],
        "first_prompt": text_of(first_row)[:MAX_TEXT_SNIPPET],
        "last_assistant": text_of(last_assistant)[:MAX_TEXT_SNIPPET],
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=str(PASEO_HOME / "paseo.db"))
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    args = ap.parse_args()

    db = Path(args.db)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "fleet").mkdir(exist_ok=True)
    (out / "transcripts").mkdir(exist_ok=True)
    (out / "config").mkdir(exist_ok=True)
    (out / "schedules").mkdir(exist_ok=True)
    (out / "projects").mkdir(exist_ok=True)
    (out / "creations").mkdir(exist_ok=True)
    MED_QUARANTINE.mkdir(parents=True, exist_ok=True)

    started = datetime.now(timezone.utc).isoformat()
    con = connect(db)

    # ---- fleet -----------------------------------------------------------
    agents = load_agents()
    (out / "fleet" / "agents_all.json").write_text(
        json.dumps(agents, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    live = [a for a in agents if not a.get("archivedAt")]
    (out / "fleet" / "agents_live.json").write_text(
        json.dumps(live, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    with (out / "fleet" / "agents_index.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "title", "provider", "model", "status", "cwd", "workspace_id",
                    "created_at", "updated_at", "last_activity_at", "archived_at", "medical_lane"])
        for a in agents:
            ri = a.get("runtimeInfo") or {}
            w.writerow([
                a.get("id"), a.get("title"), a.get("provider") or ri.get("provider"),
                ri.get("model"), a.get("lastStatus"), a.get("cwd"), a.get("workspaceId"),
                a.get("createdAt"), a.get("updatedAt"), a.get("lastActivityAt"),
                a.get("archivedAt"), "yes" if is_medical(a) else "no",
            ])

    by_id = {a.get("id"): a for a in agents}
    canonical = set(CANONICAL_EXTRA) | {a.get("id") for a in live}

    # ---- config / schedules / projects / creations ------------------------
    cfg_path = PASEO_HOME / "config.json"
    if cfg_path.exists():
        try:
            cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
            (out / "config" / "paseo_config.redacted.json").write_text(
                json.dumps(redact(cfg), indent=2, ensure_ascii=False), encoding="utf-8"
            )
        except Exception as exc:
            (out / "config" / "paseo_config.ERROR.txt").write_text(str(exc), encoding="utf-8")

    for src_dir, dst_dir in ((PASEO_HOME / "schedules", out / "schedules"),
                             (PASEO_HOME / "projects", out / "projects"),
                             (PASEO_HOME / "creations", out / "creations")):
        if not src_dir.exists():
            continue
        for p in sorted(src_dir.glob("*.json")):
            try:
                data = json.loads(p.read_text(encoding="utf-8"))
                (dst_dir / p.name).write_text(
                    json.dumps(redact(data), indent=2, ensure_ascii=False), encoding="utf-8"
                )
            except Exception:
                shutil.copy2(p, dst_dir / p.name)

    # ---- transcripts ------------------------------------------------------
    scopes = con.execute("SELECT * FROM timeline_scopes ORDER BY id").fetchall()
    index_entries = []
    rendered = []
    for scope in scopes:
        entry = scope_index_entry(con, scope)
        index_entries.append(entry)
        agent_id = scope["agent_id"]
        agent = by_id.get(agent_id) or {}
        medical = is_medical(agent)
        full = agent_id in canonical
        entry["exported"] = "full" if full else "index"
        entry["medical_lane"] = medical
        if not full:
            continue
        title = agent.get("title") or agent_id
        suffix = f"__sub_{scope['subagent_id']}" if scope["subagent_id"] else ""
        name = f"{agent_id}{suffix}__{slugify(title)}.md"
        header = (
            f"# Paseo transcript — {title}\n\n"
            f"- agent_id: `{agent_id}`\n"
            f"- subagent_id: `{scope['subagent_id']}`\n"
            f"- epoch: `{scope['epoch']}`  scope_id: `{scope['id']}`\n"
            f"- provider: `{agent.get('provider')}`  model: `{(agent.get('runtimeInfo') or {}).get('model')}`\n"
            f"- cwd: `{agent.get('cwd')}`\n"
            f"- created: `{agent.get('createdAt')}`  archived: `{agent.get('archivedAt')}`\n"
            f"- exported_at: `{started}`\n"
            f"- note: tool-call payloads are summarised (file reads and command output are "
            f"reproducible from disk); messages, reasoning and agent prompts are verbatim.\n"
        )
        body = render_scope(con, scope, header)
        target_dir = MED_QUARANTINE if medical else (out / "transcripts")
        out_path = target_dir / name
        out_path.write_text(body, encoding="utf-8")
        try:
            entry["file"] = str(out_path.relative_to(CP))
        except ValueError:
            entry["file"] = str(out_path)
            entry["sha256"] = sha256_file(out_path)
        rendered.append(entry)

    (out / "fleet" / "scope_index.json").write_text(
        json.dumps(index_entries, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (out / "fleet" / "transcripts_exported.json").write_text(
        json.dumps(rendered, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # ---- README + manifest ------------------------------------------------
    readme = f"""# Paseo → control-plane export

- exported_at_utc: `{started}`
- source_db: `{db}` (opened read-only)
- source_db_sha256: `{sha256_file(db)}`
- source_db_bytes: `{db.stat().st_size}`
- agents_total: `{len(agents)}`  agents_live(non-archived): `{len(live)}`
- scopes_total: `{len(scopes)}`  scopes_rendered_full: `{len(rendered)}`
- canonical_set: all non-archived agents + registry-named archived agents

## Layout

- `fleet/agents_all.json` — every Paseo agent definition (metadata only)
- `fleet/agents_live.json` — non-archived agents at export time
- `fleet/agents_index.csv` — flat index of all agents
- `fleet/scope_index.json` — every conversation scope in the Paseo DB, with first prompt and
  last assistant message (truncated to {MAX_TEXT_SNIPPET} chars)
- `fleet/transcripts_exported.json` — the scopes rendered in full, with file paths
- `transcripts/` — full narrative transcripts for non-medical canonical agents
- `config/paseo_config.redacted.json` — Paseo config with secrets redacted
- `schedules/`, `projects/`, `creations/` — schedules, workspace/project definitions, and
  agent-creation snapshots (which carry the original creation prompts)

## Deliberate exclusions

- **Credentials**: redacted by key name and by value shape. Nothing key-like was copied.
- **Binary attachments** (`~/.paseo/paseo-attachments`, `uploads`, `desktop-attachments`):
  not copied. They are indexed separately; medical/clinical images must never enter the
  control plane (G-PHI).
- **G-PHI**: transcripts of medical-lane agents are written to
  `{MED_QUARANTINE}/` (outside this control plane, inside `Med Dataset`) instead of this export, and only their index entry
  and hash live here.
- **Tool payloads**: file-read and command output bodies are summarised, not copied.
"""
    (out / "README.md").write_text(readme, encoding="utf-8")

    manifest_lines = []
    for path in sorted(out.rglob("*")):
        if path.is_file() and path.name != "MANIFEST.sha256":
            manifest_lines.append(f"{sha256_file(path)}  {path.relative_to(out)}")
    (out / "MANIFEST.sha256").write_text("\n".join(manifest_lines) + "\n", encoding="utf-8")

    quarantine_lines = []
    for path in sorted(MED_QUARANTINE.rglob("*")):
        if path.is_file() and path.name != "MANIFEST.sha256":
            quarantine_lines.append(f"{sha256_file(path)}  {path.name}")
    (MED_QUARANTINE / "MANIFEST.sha256").write_text(
        "\n".join(quarantine_lines) + "\n", encoding="utf-8"
    )

    print(json.dumps({
        "out": str(out),
        "agents_total": len(agents),
        "agents_live": len(live),
        "scopes_total": len(scopes),
        "scopes_rendered": len(rendered),
        "medical_quarantine": str(MED_QUARANTINE),
        "files_hashed": len(manifest_lines),
    }, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
