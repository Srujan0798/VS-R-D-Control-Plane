#!/usr/bin/env python3
"""Extract readable text from Orca/antigravity conversation databases.

The Orca conversation stores are protobuf blobs inside sqlite. There is no
schema we can decode without the app, so this extracts every UTF-8 text run of
a usable length, in step order, and writes one markdown file per conversation.

Read-only with respect to the Orca app data: each DB is copied to a temp dir
before being opened, because the live files are locked by the running app.

Usage:
    python3 scripts/orca_conversation_export_2026-12-27.py [--out DIR]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sqlite3
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ORCA_AGY = Path("/Users/srujansai/Library/Application Support/orca/agy-sessions")
CP = Path("/Users/srujansai/Desktop/VS R&D CP")
DEFAULT_OUT = CP / "02_memory" / "orca_export_2026-12-27"

TEXT_RUN = re.compile(rb"[\x09\x0a\x0d\x20-\x7e\xc2-\xf4][\x80-\xbf\x09\x0a\x0d\x20-\x7e]{24,}")
MIN_RUN = 40
MAX_PER_STEP = 200_000


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_text(blob: bytes) -> list[str]:
    out: list[str] = []
    for match in TEXT_RUN.finditer(blob or b""):
        raw = match.group(0)
        if len(raw) < MIN_RUN:
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
        text = text.strip()
        if len(text) < MIN_RUN:
            continue
        if text in out[-1:] or (out and text in out[-1]):
            continue
        out.append(text)
    return out


def export_db(src: Path, dst_dir: Path, tmp: Path) -> dict:
    local = tmp / src.name
    shutil.copy2(src, local)
    for suffix in ("-wal", "-shm"):
        side = src.with_name(src.name + suffix)
        if side.exists():
            shutil.copy2(side, tmp / side.name)
    con = sqlite3.connect(local)
    con.row_factory = sqlite3.Row
    lines: list[str] = []
    try:
        steps = con.execute(
            "SELECT idx, step_type, status, metadata, step_payload, render_info, task_details "
            "FROM steps ORDER BY idx"
        ).fetchall()
    except sqlite3.Error as exc:
        return {"source": str(src), "error": str(exc)}

    for step in steps:
        chunks: list[str] = []
        for col in ("metadata", "step_payload", "render_info", "task_details"):
            value = step[col]
            if isinstance(value, (bytes, bytearray)):
                chunks.extend(extract_text(bytes(value)))
        if not chunks:
            continue
        lines.append(f"## step {step['idx']} (type={step['step_type']} status={step['status']})")
        body = "\n\n".join(chunks)[:MAX_PER_STEP]
        lines.append(body)
        lines.append("")

    for table in ("gen_metadata", "executor_metadata", "parent_references", "trajectory_metadata_blob"):
        try:
            rows = con.execute(f"SELECT * FROM {table}").fetchall()
        except sqlite3.Error:
            continue
        extra: list[str] = []
        for row in rows:
            for key in row.keys():
                value = row[key]
                if isinstance(value, (bytes, bytearray)):
                    extra.extend(extract_text(bytes(value)))
        if extra:
            lines.append(f"## {table}")
            lines.append("\n\n".join(extra)[:MAX_PER_STEP])
            lines.append("")

    con.close()
    name = src.stem + ".md"
    (dst_dir / name).write_text("\n".join(lines), encoding="utf-8")
    return {
        "source": str(src),
        "source_sha256": sha256_file(src),
        "source_bytes": src.stat().st_size,
        "output": name,
        "output_bytes": (dst_dir / name).stat().st_size,
        "steps": len(steps),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    started = datetime.now(timezone.utc).isoformat()
    results = []
    with tempfile.TemporaryDirectory(prefix="orca_conv_") as tmpdir:
        tmp = Path(tmpdir)
        for db in sorted(ORCA_AGY.glob("*/conversations/*.db")):
            results.append(export_db(db, out, tmp))

    index = {
        "exported_at_utc": started,
        "source_root": str(ORCA_AGY),
        "conversations": results,
        "method": "UTF-8 text-run extraction from protobuf blobs; ordering by step index. "
                  "Not a lossless protobuf decode — treat as a readable archive, not a record "
                  "of exact structure.",
    }
    (out / "INDEX.json").write_text(json.dumps(index, indent=2), encoding="utf-8")

    manifest = []
    for path in sorted(out.rglob("*")):
        if path.is_file() and path.name != "MANIFEST.sha256":
            manifest.append(f"{sha256_file(path)}  {path.relative_to(out)}")
    (out / "MANIFEST.sha256").write_text("\n".join(manifest) + "\n", encoding="utf-8")

    print(json.dumps({
        "out": str(out),
        "conversations": len(results),
        "total_output_bytes": sum(r.get("output_bytes", 0) for r in results),
        "errors": [r for r in results if "error" in r],
    }, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
