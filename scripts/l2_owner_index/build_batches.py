#!/usr/bin/env python3
"""Build balanced unique-text batches for the L2 owner-concern index draft.

Reads the read-only parse of raw.md and groups entries by identical text hash so
each distinct text is semantically mapped once. Writes batch JSONL files plus a
manifest with exact counts and hashes. Never touches raw.md.
"""
import hashlib
import json
from pathlib import Path

STAGE = Path("/Users/srujansai/Desktop/VS R&D CP/02_memory/knowledge/_l2_staging")
PARSED = STAGE / "parsed_owner_entries.json"
BATCH_DIR = STAGE / "batches"
N_BATCHES = 8


def stable_key(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> None:
    entries = json.loads(PARSED.read_text(encoding="utf-8"))
    groups: dict[str, dict] = {}
    for e in entries:
        h = e["stated_text_sha256"]
        g = groups.setdefault(
            h,
            {
                "text_sha256": h,
                "owner_ids": [],
                "first_timestamp": e["timestamp"],
                "source_sample": e["source"],
                "classification_sample": e["classification"],
                "text": e["text"],
            },
        )
        g["owner_ids"].append(e["owner_id"])
        if e["timestamp"] and (g["first_timestamp"] is None or e["timestamp"] < g["first_timestamp"]):
            g["first_timestamp"] = e["timestamp"]

    uniques = sorted(groups.values(), key=lambda g: g["owner_ids"][0])
    for g in uniques:
        g["owner_ids"].sort()
        g["text_chars"] = len(g["text"])

    # greedy balance by text length onto N batches
    batches: list[list[dict]] = [[] for _ in range(N_BATCHES)]
    loads = [0] * N_BATCHES
    for g in sorted(uniques, key=lambda g: -g["text_chars"]):
        i = loads.index(min(loads))
        batches[i].append(g)
        loads[i] += g["text_chars"]

    BATCH_DIR.mkdir(parents=True, exist_ok=True)
    manifest = {"source": str(PARSED), "n_unique_texts": len(uniques), "batches": []}
    for i, batch in enumerate(batches, start=1):
        batch.sort(key=lambda g: g["owner_ids"][0])
        path = BATCH_DIR / f"batch_{i:02d}.jsonl"
        with path.open("w", encoding="utf-8") as f:
            for g in batch:
                f.write(json.dumps(g, ensure_ascii=False) + "\n")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        manifest["batches"].append(
            {
                "batch": i,
                "path": str(path),
                "unique_texts": len(batch),
                "owner_rows": sum(len(g["owner_ids"]) for g in batch),
                "chars": loads[i - 1],
                "sha256": digest,
            }
        )
        print(f"batch {i}: {len(batch):3d} unique texts, {sum(len(g['owner_ids']) for g in batch):4d} owner rows, {loads[i-1]:7d} chars -> {path}")
    (BATCH_DIR / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    print(f"total unique texts: {len(uniques)}; total owner rows: {sum(len(g['owner_ids']) for g in uniques)}")


if __name__ == "__main__":
    main()
