#!/usr/bin/env python3
"""Read-only audit of the six Theme B TB-V2 gaps reported by L2.

Run from any directory with Python 3:
  python3 "/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/tb_v2_gap_audit_readonly.py"

SQLite is opened immutable/read-only. This script does not mutate project files.
Exit 0 means the reported gap conditions were observed; nonzero means the
workspace differs from the 2026-12-28 L2 report and needs review.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path

ROOT = Path("/Users/srujansai/Desktop/ZEE/video_finder")


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def ro_db(path: Path) -> sqlite3.Connection:
    return sqlite3.connect(f"file:{path}?mode=ro&immutable=1", uri=True)


def main() -> int:
    package = ROOT / "backend/tb_v2"
    expected = {"__init__.py", "migrate.py", "schema.py"}
    present = {p.name for p in package.iterdir() if p.is_file() and p.suffix == ".py"}
    absent_deliverables = {
        "D2 intent.py": not (package / "intent.py").exists(),
        "D3 filter_engine.py": not (package / "filter_engine.py").exists(),
        "D4 narrative.py": not (package / "narrative.py").exists(),
        "D5 synopsis.py": not (package / "synopsis.py").exists(),
        "D6 snapper.py": not (package / "snapper.py").exists(),
        "D7 eval_harness.py": not (package / "eval_harness.py").exists(),
    }

    test_path = ROOT / "tests/test_tb_v2_schema.py"
    test_text = test_path.read_text()
    schema_import = "tb_v2.schema" in test_text or "from backend.tb_v2 import schema" in test_text
    mutating_fixture = "UPDATE shots SET labels=NULL" in test_text and "UPDATE shots SET labels='[]'" in test_text
    staging = ROOT / "data/tb_v2_staging/video_index_v2.sqlite3"
    conn = ro_db(staging)
    try:
        counts = {
            table: conn.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]
            for table in ("assets", "shots", "frames", "transcripts")
        }
        shot = conn.execute("SELECT id, rights_flags FROM shots LIMIT 1").fetchone()
        frame_roots = [r[0] for r in conn.execute("SELECT DISTINCT frame_path FROM frames")]
    finally:
        conn.close()

    captions_db = ROOT / "data/tb_v2_staging/captions_local.sqlite3"
    cconn = ro_db(captions_db)
    try:
        caption_rows = cconn.execute("SELECT COUNT(*) FROM captions").fetchone()[0]
        caption_paths = {r[0] for r in cconn.execute("SELECT frame_path FROM captions")}
    finally:
        cconn.close()
    indexed_paths = set()
    conn = ro_db(staging)
    try:
        indexed_paths = {r[0] for r in conn.execute("SELECT frame_path FROM frames")}
    finally:
        conn.close()
    join_count = len(indexed_paths & caption_paths)

    dirs = [ROOT / "data/frames/rwx_dan_manges", ROOT / "data/frames/rwx-dan-manges"]
    files_by_dir = [{p.name for p in d.iterdir() if p.is_file()} for d in dirs]
    file_counts = [len(x) for x in files_by_dir]
    filename_overlap = len(files_by_dir[0] & files_by_dir[1])
    rights_null = shot is not None and shot[1] is None
    frame_files = [p for d in (ROOT / "data/frames").iterdir() if d.is_dir() for p in d.iterdir() if p.is_file()]
    captions_missing = len(frame_files) - caption_rows

    findings = {
        "item_1_D2_D7_absent": {"observed": absent_deliverables, "all_absent": all(absent_deliverables.values()), "package_python_files": sorted(present)},
        "item_2_D1_coverage_regression": {"schema_import_in_test": schema_import, "mutating_updates_without_restore_text_present": mutating_fixture, "test_sha256": digest(test_path)},
        "item_3_staging_fixture_not_migrated_corpus": {"counts": counts, "frame_roots": sorted(set(frame_roots)), "staging_sha256": digest(staging)},
        "item_4_caption_join_gap": {"caption_rows": caption_rows, "indexed_frame_paths": len(indexed_paths), "joinable_paths": join_count, "captions_db_sha256": digest(captions_db)},
        "item_5_identity_and_rights_gate": {"candidate_asset_dirs": [str(d) for d in dirs], "file_counts": file_counts, "filename_overlap": filename_overlap, "staging_shot_id": shot[0] if shot else None, "rights_flags_null": rights_null},
        "item_6_caption_coverage_gap": {"frame_files": len(frame_files), "caption_rows": caption_rows, "uncaptioned_by_count_difference": captions_missing},
    }
    checks = [
        all(absent_deliverables.values()),
        not schema_import and mutating_fixture,
        counts == {"assets": 1, "shots": 1, "frames": 14, "transcripts": 14},
        caption_rows == 561 and join_count == 0,
        file_counts == [62, 13] and filename_overlap == 0 and rights_null,
        len(frame_files) == 576 and captions_missing == 15,
    ]
    print(json.dumps({"workspace": str(ROOT), "read_only": True, "checks_passed": sum(checks), "checks_total": len(checks), "findings": findings}, indent=2, sort_keys=True))
    return 0 if all(checks) else 2


if __name__ == "__main__":
    raise SystemExit(main())
