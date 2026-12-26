# Variant `.md` archive — executed 2026-12-22

**Scope:** clearly useless variant/duplicate `.md` files only, at the owner's explicit request ("archive/cleanup useless variant `.md` files if possible"). **Move-only, fully recoverable; nothing deleted, nothing overwritten.**

## Result

- **33 `.md` files archived**, total **1,620,093 bytes**.
- Every SHA-256 was computed before the move and verified after the move; every destination was new.
- Per-root archive folders contain `README.md` + `MANIFEST.json` with original path, archive path, size, SHA-256, reason and exact restore command:
  - `Media Second Brain/_archive_2026-12-22/` — 9 files, 172,119 bytes.
  - `Med Dataset/_archive_2026-12-22/` — 21 files, 1,413,104 bytes.
  - `mediaCell/_archive_2026-12-22/` — 3 files, 34,870 bytes.

## What was archived

### Media Second Brain — 9 exact duplicate `.md` copies in `meta/`

All 9 were byte-identical (SHA-256 verified) to the retained unnumbered base file:

- `Acceptance-Tests (1).md`
- `Demo-Script (1).md`
- `P05-DISCOVERY-AND-PROPOSAL-PACK (1).md`
- `P05-FINAL-DISCOVERY-PROPOSAL-COMPLETE (1).md`
- `P05-FINAL-DISCOVERY-PROPOSAL-COMPLETE (2).md`
- `P05-Session2-Variants-Convergence (1).md`
- `P05-Session3-Deep-Architecture (1).md`
- `P05-Session4-MVP-Experiments (1).md`
- `Rollback (1).md`

Non-identical `(2)` variants and retained base files were left in place.

### Med Dataset — 21 self-declared superseded `.md` returns

Filename self-declares `superseded`; current non-superseded returns were left in place:

- `05_returns/medical_dataset/MD-2026-12-11-035_return.superseded_prior_attempt.md` (1)
- `work/l2_1423/medical_cell/L1_RETURN_superseded_2026-12-18_2247IST.md` (1)
- `work/l2_1423/medical_cell_n4_scrub/L1_RETURN_superseded_2026-12-19_0056IST.md` and `…_0115IST.md` (2)
- `work/l2_1423/medical_rx/L1_RETURN_superseded_*.md` (17)

Paired superseded `.json`, `.txt`, `.py` files were not moved; only `.md` files were archived.

### mediaCell — 3 superseded L1 checkpoints

- `_autonomy/L1_CHECKPOINT_2026-12-15T1210.md`
- `_autonomy/L1_CHECKPOINT_2026-12-15T1310.md`
- `_autonomy/L1_CHECKPOINT_2026-12-16T0815_cba33eba.md`

Latest checkpoint `_autonomy/L1_CHECKPOINT_2026-12-16T1010_cba33eba.md` was retained in place.

## Deliberately NOT moved (still need owner decision or were not `.md` variants)

- Protected CP raw backups: `raw_v1_backup_2026-12-10.md`, `raw_refined_v1_backup_2026-12-10.md` — untouched.
- Canonical raw inputs and transcripts: `raw.md`, `raw_refined.md`, `raw_call_transcripts.md`, `raw_call_transcripts_refined.md` — untouched.
- CP governance protocol stack and CP report version drift — marked CONFIRM in the manifest; current index/AGENTS links them.
- Media Second Brain `05_returns/.../l1_verification/REVIEW_B_*_v2..v6.md` — iterative review audit trail, referenced by verification docs; left in place.
- Media Second Brain `04_variants/history/*_v1.md` — already segregated in `history/`.
- RAGRL 34 root raw backups — owner confirmation needed; referenced by `BACKUPS.json`.
- South root raw backups and `.md` files — South AGENTS/SOUTH_CANON forbid moving `.md` during audit.
- ZEE 69G `F9_DEPENDENCY_ADVERSARIAL.log`, South duplicate virtualenvs (4.4G), RAGRL `private/tmp` (495M), Med Dataset `SEND_TO_VINAY*` packages, mediaCell `SEND_TO_VINAY/`, `MEDICAL_REVIEW_FINAL` quarantine — owner confirmation required (not `.md` variants or sensitive).
- mediaCell duplicate `work/mc007/initial_rejected/COVER_NOTE.md` — left because `raw.md` and session logs reference that exact path.

## Restore

For any file, move it back from `_archive_2026-12-22/<original_relative_path>` to its original path, or run the `restore_command` in that root's `MANIFEST.json`. Original paths are also recorded in the manifest.
