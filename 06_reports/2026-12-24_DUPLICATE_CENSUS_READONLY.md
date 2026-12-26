# Duplicate census — read-only — 24 Dec 2026 16:15 IST

**Scope:** `02_memory` and `00_SOURCE_VAULT` only.
**Method:** SHA-256 of every file, 1 MB chunks. No deletion, no move, no rename. Read-only.
**Result:** 1,030 files, 446,586,383 bytes. 68 duplicate groups. 112,032,988 bytes sit inside those groups (25.1% of scanned bytes).

## What the duplicates are

The largest groups are Theme A contract PDFs mirrored between two designated source trees:

- `02_memory/sources/zee_contract_ocr/contract ocr/`
- `02_memory/sources/project_reference/2026-12-14/contract ocr/`

Each of the biggest five is 4 copies at ~8 MB / 8.6 MB / 7.9 MB / 6.0 MB. The 23 Dec consolidation record explicitly classifies this pair as Theme A project source owned by L1-A / L0-A, and says L2 must not touch it. Same pattern for the image/PDF ingest sets: `project_reference/2026-12-12`, `project_reference/2026-12-10-R2`, and `whatsapp/2026-12-14|15|23` carry the same files by ingest design.

One smaller pair is real scratch: `medical_snapshots/redact_text.pre_attempt_d9d7e99f.py` and `redact_text.candidate_d9d7e99f.py` are byte-identical (93,248 B). That is a pre-attempt vs candidate duplicate and is a good cleanup candidate for L1-MED, not for L2.

## Policy adopted

- L2 does not delete or move anything in these two trees. The owner asked for cleanup, but deletion of multi-scope source copies is a project decision with provenance risk.
- L1-A decides the Theme A canonical copy and quarantines the rest, with a hash manifest.
- L1-MED decides the `medical_snapshots` pair.
- L1-SB decides any P05 ingest mirrors.
- L2 will record the decision and the quarantine path; nothing is removed until the owner or the owning L1 says so in writing.

## Why not merge now

Merging by hash is safe only when one copy is canonical and the others are provably derived. Here the two trees are named as different source scopes in the 23 Dec record (`zee_contract_ocr` vs `project_reference`), so a hash match proves identity, not redundancy. The safe output is a manifest of canonical + duplicates, not a prune.

## Next

L1-A returns a one-page Theme A source manifest (canonical path, duplicate paths, hashes, quarantine folder). L2 records it and updates the index. No deletion before that return.