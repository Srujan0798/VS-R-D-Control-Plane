#!/usr/bin/env python3
"""Export Hermes memories, persona/rules, redacted config, and cron metadata.

Reads ONLY from ~/.hermes. Explicitly excludes .env*, auth.json, pairing,
log_hash_salt, caches, and binaries. Redacts credentials by key name and value
shape before writing. Produces MANIFEST.sha256 and a zero-secret self-check.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

HERMES_HOME = Path("/Users/srujansai/.hermes")
CP = Path("/Users/srujansai/Desktop/VS R&D CP")
OUT = CP / "02_memory" / "hermes_export_2026-12-27"

SECRET_KEY_RE = re.compile(
    r"(?i)(api[_-]?key|secret|token|password|passwd|credential|private[_-]?key|"
    r"auth|cookie|bearer|webhook|dsn|signing[_-]?key|totp|seed|salt)"
)
SECRET_VALUE_RE = re.compile(
    r"(sk-[A-Za-z0-9_-]{12,}|nvapi-[A-Za-z0-9_-]{12,}|ghp_[A-Za-z0-9]{16,}|"
    r"gho_[A-Za-z0-9]{16,}|hf_[A-Za-z0-9]{16,}|xox[baprs]-[A-Za-z0-9-]+|"
    r"freellmapi-[A-Za-z0-9_-]{10,}|eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}|"
    r"AIza[A-Za-z0-9_-]{20,}|pplx-[A-Za-z0-9_-]{12,}|[0-9a-f]{40,}|"
    r"[A-Za-z0-9+/]{52,}={0,2})"
)
SECRET_ASSIGN_LINE_RE = re.compile(
    r"^(\s*(?:export\s+)?['\"]?[A-Za-z0-9_.-]*"
    r"(?:api[_-]?key|secret|token|password|passwd|credential|private[_-]?key|"
    r"auth|cookie|bearer|totp|seed|salt)"
    r"[A-Za-z0-9_.-]*['\"]?\s*[:=]\s*)(.+?)(\s*)$",
    re.IGNORECASE,
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def redact_text(text: str) -> tuple[str, int]:
    redactions = 0
    out_lines = []
    for line in text.splitlines(keepends=True):
        nl = "\n" if line.endswith("\n") else ""
        body = line[:-1] if nl else line
        m = SECRET_ASSIGN_LINE_RE.match(body)
        if m:
            val = m.group(2).strip()
            if val and val not in {"null", "None", "''", '""', "true", "false", "[]", "{}"}:
                out_lines.append(f"{m.group(1)}\"[REDACTED_BY_KEY_NAME]\"{nl}")
                redactions += 1
                continue
        new_body, count = SECRET_VALUE_RE.subn("[REDACTED_BY_VALUE_SHAPE]", body)
        redactions += count
        out_lines.append(new_body + nl)
    return "".join(out_lines), redactions


def redact_obj(obj) -> tuple[object, int]:
    redactions = 0
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if isinstance(k, str) and SECRET_KEY_RE.search(k):
                out[k] = "[REDACTED_BY_KEY_NAME]"
                redactions += 1
            else:
                rv, rc = redact_obj(v)
                out[k] = rv
                redactions += rc
        return out, redactions
    if isinstance(obj, list):
        out_list = []
        for item in obj:
            ri, rc = redact_obj(item)
            out_list.append(ri)
            redactions += rc
        return out_list, redactions
    if isinstance(obj, str):
        nv, rc = SECRET_VALUE_RE.subn("[REDACTED_BY_VALUE_SHAPE]", obj)
        return nv, rc
    return obj, 0


def export_config(dst: Path) -> dict:
    src = HERMES_HOME / "config.yaml"
    if not src.exists():
        return {"status": "missing"}
    raw = src.read_text(encoding="utf-8", errors="replace")
    redacted_yaml, yaml_redactions = redact_text(raw)
    out_file = dst / "config.redacted.yaml"
    # Also attempt structured YAML redaction if PyYAML is installed.
    try:
        import yaml  # type: ignore

        parsed = yaml.safe_load(raw)
        red_obj, obj_redactions = redact_obj(parsed)
        out_file.write_text(yaml.safe_dump(red_obj, sort_keys=False, allow_unicode=True), encoding="utf-8")
        return {"status": "exported_yaml_structured", "redactions": obj_redactions, "file": out_file.name}
    except Exception:
        out_file.write_text(redacted_yaml, encoding="utf-8")
        return {"status": "exported_yaml_line_redacted", "redactions": yaml_redactions, "file": out_file.name}


def export_cron(dst: Path) -> dict:
    cron_dir = HERMES_HOME / "cron"
    summary: dict = {"dir_exists": cron_dir.exists(), "files": [], "executions_db": None}
    if not cron_dir.exists():
        return summary
    for p in sorted(cron_dir.iterdir()):
        summary["files"].append({"name": p.name, "size": p.stat().st_size if p.is_file() else None, "is_dir": p.is_dir()})
        if p.is_file() and p.name in {"ticker_heartbeat", "ticker_last_success"}:
            txt, _ = redact_text(p.read_text(encoding="utf-8", errors="replace").strip())
            summary[p.name] = txt
    db = cron_dir / "executions.db"
    if db.exists():
        try:
            con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
            con.row_factory = sqlite3.Row
            tables = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name").fetchall()]
            db_summary = {"tables": {}, "source_bytes": db.stat().st_size}
            for t in tables:
                cnt = con.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
                rows = [dict(r) for r in con.execute(f'SELECT * FROM "{t}" LIMIT 200').fetchall()]
                red_rows, _ = redact_obj(rows)
                db_summary["tables"][t] = {"row_count": cnt, "sample_rows": red_rows}
            con.close()
            summary["executions_db"] = db_summary
        except Exception as exc:
            summary["executions_db"] = {"error": str(exc)}
    (dst / "cron_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    return {"status": "exported", "tables": list((summary.get("executions_db") or {}).get("tables", {}).keys()) if isinstance(summary.get("executions_db"), dict) else []}


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    mem_out = OUT / "memories"
    persona_out = OUT / "persona"
    rules_out = OUT / "rules"
    config_out = OUT / "config"
    cron_out = OUT / "cron"
    for d in (mem_out, persona_out, rules_out, config_out, cron_out):
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True, exist_ok=True)

    started = datetime.now(timezone.utc).isoformat()
    exported_files = []
    total_redactions = 0

    for name in ("MEMORY.md", "USER.md"):
        src = HERMES_HOME / "memories" / name
        if src.exists():
            txt, rc = redact_text(src.read_text(encoding="utf-8", errors="replace"))
            total_redactions += rc
            (mem_out / name).write_text(txt, encoding="utf-8")
            exported_files.append(f"memories/{name}")

    for name in ("SOUL.md", "AGENTS.md", "README.md"):
        src = HERMES_HOME / name
        if src.exists():
            txt, rc = redact_text(src.read_text(encoding="utf-8", errors="replace"))
            total_redactions += rc
            (persona_out / name).write_text(txt, encoding="utf-8")
            exported_files.append(f"persona/{name}")

    rules_src = HERMES_HOME / "rules"
    rules_count = 0
    if rules_src.exists():
        for p in sorted(rules_src.rglob("*")):
            if p.is_file() and p.suffix.lower() in {".md", ".txt", ".json", ".yaml", ".yml"}:
                rel = p.relative_to(rules_src)
                target = rules_out / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                txt, rc = redact_text(p.read_text(encoding="utf-8", errors="replace"))
                total_redactions += rc
                target.write_text(txt, encoding="utf-8")
                rules_count += 1

    cfg_info = export_config(config_out)
    cron_info = export_cron(cron_out)

    # Also export safe metadata snapshot of gateway_state.json (redacted) if present.
    gw = HERMES_HOME / "gateway_state.json"
    if gw.exists():
        try:
            data = json.loads(gw.read_text(encoding="utf-8"))
            red, rc = redact_obj(data)
            total_redactions += rc
            (config_out / "gateway_state.redacted.json").write_text(
                json.dumps(red, indent=2, ensure_ascii=False), encoding="utf-8"
            )
            exported_files.append("config/gateway_state.redacted.json")
        except Exception as exc:
            (config_out / "gateway_state.ERROR.txt").write_text(str(exc), encoding="utf-8")

    # Self-scan exported tree for unredacted secret patterns.
    secret_hits = []
    for p in sorted(OUT.rglob("*")):
        if p.is_file() and p.name not in {"MANIFEST.sha256"}:
            txt = p.read_text(encoding="utf-8", errors="replace")
            for lineno, line in enumerate(txt.splitlines(), 1):
                if SECRET_VALUE_RE.search(line):
                    secret_hits.append({"file": str(p.relative_to(OUT)), "line": lineno})

    readme = f"""# Hermes → control-plane export (2026-12-27)

- exported_at_utc: `{started}`
- source_dir: `{HERMES_HOME}` (read-only)
- exported_core_files: {', '.join(f'`{f}`' for f in exported_files)}
- exported_rules_files: `{rules_count}`
- config_export: `{json.dumps(cfg_info)}`
- cron_export: `{json.dumps(cron_info)}`
- total_redactions_applied: `{total_redactions}`
- secret_pattern_hits_after_export: `{len(secret_hits)}`

## Deliberately excluded
- `.env`, `.env.bak-*`, `auth.json`, `pairing/`, `log_hash_salt`, `mcp-configs/`, binary caches, and `hermes-agent/` runtime code.
- Credentials and token-shaped values are redacted by key name and value shape.

## Verification
Run `shasum -a 256 -c MANIFEST.sha256` inside this directory.
"""
    (OUT / "README.md").write_text(readme, encoding="utf-8")

    # Write MANIFEST.sha256
    manifest_lines = []
    for p in sorted(OUT.rglob("*")):
        if p.is_file() and p.name != "MANIFEST.sha256":
            manifest_lines.append(f"{sha256_file(p)}  {p.relative_to(OUT)}")
    (OUT / "MANIFEST.sha256").write_text("\n".join(manifest_lines) + "\n", encoding="utf-8")

    print(json.dumps({
        "out": str(OUT),
        "exported_core_files": exported_files,
        "rules_count": rules_count,
        "config": cfg_info,
        "cron": cron_info,
        "total_redactions": total_redactions,
        "secret_hits": secret_hits,
        "files_hashed": len(manifest_lines),
    }, indent=2))
    return 1 if secret_hits else 0


if __name__ == "__main__":
    sys.exit(main())
