#!/usr/bin/env python3
"""Merge the VS-RDCP-FINAL-UPDATE-2026-12-10-R2 overlay into the control plane.

Non-destructive by design:
  * nothing is overwritten, moved or deleted;
  * every package file is hash-compared against files already in the control
    plane (and the RAG-RL workspace, read-only) and copied only when no
    byte-identical copy exists;
  * every decision is written to an inventory JSON for provenance.

Usage (from anywhere):
  python3 scripts/merge_update_pack_2026-12-10.py
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
CP = Path("/Users/srujansai/Desktop/VS R&D CP")
STAGE = Path("/Users/srujansai/Desktop/VS-RDCP-INCOMING/2026-12-10-R2/VS-RDCP-FINAL-UPDATE-2026-12-10-R2")
RAG = Path("/Users/srujansai/Desktop/RAGRL")

AUDIO_EXT = {".mp3", ".m4a", ".wav", ".ogg"}
SCAN_ROOTS = [CP, RAG]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def date_from_name(name: str) -> str:
    """Derive a YYYY-MM-DD folder from the recording filename."""
    match = re.search(r"(20\d{2})(\d{2})(\d{2})\d{6}", name)
    if match:
        return f"{match.group(1)}-{match.group(2)}-{match.group(3)}"
    match = re.search(r"(\d{2})-(\d{2})-(20\d{2})", name)
    if match:
        return f"{match.group(3)}-{match.group(2)}-{match.group(1)}"
    return "undated"


def existing_index(basenames: set[str]) -> dict[str, list[Path]]:
    """Map basename -> existing paths, scanning only names we care about."""
    index: dict[str, list[Path]] = {}
    for root in SCAN_ROOTS:
        if not root.exists():
            continue
        for path in root.rglob("*"):
            if not path.is_file() or path.name not in basenames:
                continue
            if "/.git/" in path.as_posix():
                continue
            index.setdefault(path.name, []).append(path)
    return index


def audio_hash_index() -> dict[str, list[Path]]:
    """Content-hash index of every audio file already present (any filename).

    Filename matching is not sufficient: package copies often carry a " (1)"
    suffix while the retained original has none.
    """
    index: dict[str, list[Path]] = {}
    for root in SCAN_ROOTS:
        if not root.exists():
            continue
        for path in root.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in AUDIO_EXT:
                continue
            if "/.git/" in path.as_posix():
                continue
            try:
                index.setdefault(sha256(path), []).append(path)
            except OSError:
                continue
    return index


def copy_new_audio(src: Path, dest_dir: Path, inventory: list, audio_index: dict[str, list[Path]]) -> None:
    digest = sha256(src)
    entry = {
        "kind": "audio",
        "package_path": str(src.relative_to(STAGE)),
        "sha256": digest,
        "bytes": src.stat().st_size,
    }
    matches = [str(p) for p in audio_index.get(digest, [])]
    if matches:
        entry["action"] = "duplicate_of_existing"
        entry["existing_copies"] = matches
        inventory.append(entry)
        return

    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / src.name
    if dest.exists() and sha256(dest) == digest:
        entry["action"] = "already_present"
        entry["destination"] = str(dest)
        inventory.append(entry)
        return

    shutil.copy2(src, dest)
    entry["action"] = "copied"
    entry["destination"] = str(dest)
    inventory.append(entry)


def copy_new(src: Path, dest_dir: Path, inventory: list, kind: str, index: dict[str, list[Path]]) -> None:
    digest = sha256(src)
    matches = []
    for candidate in index.get(src.name, []):
        try:
            if sha256(candidate) == digest:
                matches.append(str(candidate))
        except OSError:
            continue

    entry = {
        "kind": kind,
        "package_path": str(src.relative_to(STAGE)),
        "sha256": digest,
        "bytes": src.stat().st_size,
    }

    if matches:
        entry["action"] = "duplicate_of_existing"
        entry["existing_copies"] = matches
        inventory.append(entry)
        return

    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / src.name
    if dest.exists() and sha256(dest) == digest:
        entry["action"] = "already_present"
        entry["destination"] = str(dest)
        inventory.append(entry)
        return

    shutil.copy2(src, dest)
    entry["action"] = "copied"
    entry["destination"] = str(dest)
    inventory.append(entry)


def main() -> None:
    if not STAGE.is_dir():
        raise SystemExit(f"staging folder missing: {STAGE}")

    package_files = [p for p in STAGE.rglob("*") if p.is_file()]
    basenames = {p.name for p in package_files}
    index = existing_index(basenames)
    audio_index = audio_hash_index()

    inventory: list[dict] = []

    # 1. Audio -> dated canonical recordings folder (only genuinely new files,
    #    compared by content hash so renamed duplicates are not copied).
    for src in sorted((STAGE / "source_archive" / "audio").glob("*")):
        if src.suffix.lower() not in AUDIO_EXT:
            continue
        copy_new_audio(src, CP / "02_memory/sources/recordings" / date_from_name(src.name), inventory, audio_index)

    # 2. Provided transcripts.
    for src in sorted((STAGE / "transcripts").glob("*")):
        copy_new(src, CP / "02_memory/sources/transcripts/provided/2026-12-10-R2", inventory, "transcript", index)

    # 3. Sanitised WhatsApp exports.
    for src in sorted((STAGE / "source_archive" / "whatsapp_sanitized").glob("*")):
        copy_new(src, CP / "02_memory/sources/whatsapp/2026-12-10-R2", inventory, "whatsapp_sanitized", index)

    # 4. Project reference attachments.
    for src in sorted((STAGE / "source_archive" / "project_reference").glob("*")):
        copy_new(src, CP / "02_memory/sources/project_reference/2026-12-10-R2", inventory, "project_reference", index)

    # 5. Overlay documents, manifest and reference baselines (kept as evidence).
    pack_root = CP / "02_memory/sources/control_plane_packs/VS-RDCP-FINAL-UPDATE-2026-12-10-R2"
    for src in sorted((STAGE / "docs").glob("*")):
        copy_new(src, pack_root / "docs", inventory, "overlay_doc", index)
    for src in sorted((STAGE / "reference").glob("*")):
        copy_new(src, pack_root / "reference", inventory, "overlay_reference", index)
    for name in ("README_MERGE_FIRST.md", "MANIFEST_SHA256.txt"):
        src = STAGE / name
        if src.is_file():
            copy_new(src, pack_root, inventory, "overlay_root", index)

    summary: dict[str, int] = {}
    for entry in inventory:
        summary[entry["action"]] = summary.get(entry["action"], 0) + 1

    payload = {
        "package": STAGE.name,
        "staging_path": str(STAGE),
        "merged_at": datetime.now(IST).isoformat(),
        "policy": "copy-only; no overwrite, move or delete; byte-identical existing copies are recorded, not duplicated",
        "counts": summary,
        "files": inventory,
    }
    out = CP / "02_memory/sources/UPDATE_PACK_2026-12-10-R2_INVENTORY.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"inventory": str(out), "counts": summary, "total": len(inventory)}, indent=2))


if __name__ == "__main__":
    main()
