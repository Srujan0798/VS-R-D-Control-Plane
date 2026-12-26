#!/usr/bin/env python3
"""Quarantine byte-identical audio duplicates created by the 2026-12-10-R2 merge.

The first merge run compared audio by filename, so package copies carrying a
" (1)" suffix were copied even though identical recordings already existed
under `_originals_received_2026-12-03/Vinay/`. This script:

  * re-compares every copied recording by content hash against all existing
    control-plane audio (any filename);
  * moves exact duplicates into a reversible quarantine folder (no deletion);
  * writes a provenance manifest and updates the merge inventory;
  * removes only the now-empty dated folders it created (no file is deleted).

Usage:  python3 scripts/quarantine_duplicate_audio_2026-12-10.py
"""
from __future__ import annotations

import hashlib
import json
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
CP = Path("/Users/srujansai/Desktop/VS R&D CP")
RECORDINGS = CP / "02_memory/sources/recordings"
QUARANTINE = RECORDINGS / "_quarantine/2026-12-10-R2-duplicates"
INVENTORY = CP / "02_memory/sources/UPDATE_PACK_2026-12-10-R2_INVENTORY.json"
MANIFEST = CP / "02_memory/sources/AUDIO_DUPLICATE_QUARANTINE_2026-12-10.json"
AUDIO_EXT = {".mp3", ".m4a", ".wav", ".ogg"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    inventory = json.loads(INVENTORY.read_text())
    copied = [f for f in inventory["files"] if f["kind"] == "audio" and f["action"] == "copied"]
    copied_paths = {Path(f["destination"]) for f in copied}

    # Content-hash index of every other audio file already in the control plane.
    index: dict[str, list[Path]] = {}
    for path in CP.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in AUDIO_EXT:
            continue
        if "/.git/" in path.as_posix() or path in copied_paths:
            continue
        if QUARANTINE in path.parents:
            continue
        try:
            index.setdefault(sha256(path), []).append(path)
        except OSError:
            continue

    QUARANTINE.mkdir(parents=True, exist_ok=True)
    now = datetime.now(IST).isoformat()
    entries: list[dict] = []

    for item in copied:
        src = Path(item["destination"])
        if not src.is_file():
            continue
        digest = sha256(src)
        canonical = index.get(digest)
        if not canonical:
            continue  # genuinely new recording: keep it where it is

        canonical_path = canonical[0]
        dest = QUARANTINE / src.name
        if dest.exists():
            dest = QUARANTINE / f"{src.stem}__dup{src.suffix}"

        shutil.move(str(src), str(dest))

        verified = sha256(dest) == sha256(canonical_path) and not src.exists()
        entries.append({
            "quarantined_at": now,
            "source": str(src),
            "quarantine": str(dest),
            "canonical_retained": str(canonical_path),
            "sha256": digest,
            "bytes": dest.stat().st_size,
            "classification": "AUDIO_EXACT_DUPLICATE_QUARANTINE",
            "action": "moved_to_quarantine",
            "reason": "package copy with a '(1)' filename suffix is byte-identical to the retained original recording",
            "verification": "quarantine and canonical hashes match after the move; original copy path is absent"
                            if verified else "VERIFICATION FAILED — inspect before relying on this entry",
        })

        item["action"] = "quarantined_duplicate_of_existing"
        item["canonical_retained"] = str(canonical_path)
        item["quarantine"] = str(dest)
        item.pop("destination", None)

    # Remove only the dated folders this merge created, and only when empty.
    removed_dirs = []
    for path in sorted(RECORDINGS.glob("2026-11-*")):
        if path.is_dir() and not any(path.iterdir()):
            path.rmdir()
            removed_dirs.append(str(path))

    counts: dict[str, int] = {}
    for item in inventory["files"]:
        counts[item["action"]] = counts.get(item["action"], 0) + 1
    inventory["counts"] = counts
    inventory["correction"] = {
        "applied_at": now,
        "reason": "first run compared audio by filename; content-hash recheck found exact duplicates",
        "quarantined": len(entries),
        "empty_dated_folders_removed": removed_dirs,
        "manifest": str(MANIFEST),
    }
    INVENTORY.write_text(json.dumps(inventory, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    MANIFEST.write_text(json.dumps({
        "created_at": now,
        "policy": "reversible quarantine only; no file deleted; canonical originals untouched",
        "trigger": "scripts/merge_update_pack_2026-12-10.py first run used filename matching for audio",
        "files": entries,
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(json.dumps({
        "quarantined": len(entries),
        "kept_new_audio": len(copied) - len(entries),
        "empty_dirs_removed": len(removed_dirs),
        "manifest": str(MANIFEST),
        "inventory": str(INVENTORY),
    }, indent=2))


if __name__ == "__main__":
    main()
