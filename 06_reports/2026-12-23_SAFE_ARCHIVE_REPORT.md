# Safe-to-archive execution — 2026-12-23 (owner-approved: "ok. goo as u reccomend")

- Executed: 2026-12-23T00:14:14+05:30
- Method: **move-only** into per-root `_archive_2026-12-23/` folders; nothing deleted, edited, or overwritten.
- Every move was SHA-256 verified before and after (`file` entries) or per-file pre/post (`dir` entries).
- Total: **27 entries / 39,130,883 bytes (~37.3 MiB)** across 7 roots.
- Per-root manifests: `_archive_2026-12-23/MANIFEST_2026-12-23.json` + `.sha256`.
- Global manifest: `06_reports/2026-12-23_SAFE_ARCHIVE_MANIFEST.json`; all 27 entries re-verified present in archive with originals absent and hashes matching.

## What was moved

| Root | Entry | Type | Bytes | SHA-256 / files |
|---|---|---|---:|---|
| VS R&D CP | `_staging_2026-12-07/VINAY_EMAIL_PACKAGE_2026-12-07.pre_md024.zip` | file | 33,128,555 | 839753bf6897f1f3… |
| VS R&D CP | `_staging_2026-12-07/internal_archive_pre_md024.zip` | file | 5,278,136 | 61ea1dae99d3f437… |
| VS R&D CP | `04_dispatch/delivery_log.jsonl.bak-2026-12-13-1145` | file | 7,376 | fb3aa224ef0d43d4… |
| VS R&D CP | `04_dispatch/delivery_log.jsonl.bak-2026-12-13-1235` | file | 12,831 | 31a921e839d606ab… |
| VS R&D CP | `00_governance/STANDING_ORDERS.md.bak-2026-12-13-1135` | file | 77,585 | c56388e4266e0f19… |
| VS R&D CP | `reports` | dir | 0 | 0 files verified |
| ZEE | `_inbox_from_L2/_superseded_protocols_2026-12-22` | dir | 527,545 | 22 files verified |
| Med Dataset | `CP_SAFE/W5_REVIEW_SUMMARY_attempt1.json` | file | 4,116 | b4c96cc01be74470… |
| Med Dataset | `CP_SAFE/W5_REVIEW_SUMMARY_attempt2.json` | file | 1,659 | 1ed8819c6e4f3154… |
| Med Dataset | `CHECKPOINTS/RX-W5_attempt1.json` | file | 1,166 | 7081d3b8d7d8b161… |
| Med Dataset | `work/l2_1423/medical_cell_n4_scrub/L1_RETURN_superseded_2026-12-19_0055IST.json` | file | 8,620 | 12b14e9143c6355f… |
| Med Dataset | `work/l2_1423/medical_cell_n4_scrub/L1_RETURN_superseded_2026-12-19_0114IST.json` | file | 15,278 | 298226a28ca85b34… |
| Med Dataset | `V2_OUTPUTS` | dir | 0 | 0 files verified |
| Med Dataset | `ocr` | dir | 0 | 0 files verified |
| Med Dataset | `05_returns/medical_dataset/VARIANT2_OUTPUTS` | dir | 0 | 0 files verified |
| Media Second Brain | `meta/Setup (1).sh` | file | 3,058 | a4d87dcc90da3feb… |
| Media Second Brain | `meta/P05-PHASE0-EVIDENCE-LEDGER (1).json` | file | 3,707 | eadaff1fc4317ba9… |
| Media Second Brain | `meta/P05+Phase+Dashboard (1).tar.gz` | file | 8,476 | 229967a00954fc95… |
| Media Second Brain | `meta/Task-Dag (1).json` | file | 5,840 | c0ce84fd0a79f906… |
| Media Second Brain | `meta/Init (1).sql` | file | 13,876 | 680521090ed12b54… |
| Media Second Brain | `meta/Docker-Compose (1).yml` | file | 1,723 | 89d520ed566a2c97… |
| Media Second Brain | `Second` | dir | 0 | 0 files verified |
| Media Second Brain | `Brain` | dir | 0 | 0 files verified |
| RAGRL | `engine/vocabulary.json.bak-20261204-222511` | file | 21,733 | 6f7095d31de1f725… |
| South | `sub/tmp.6c69tiNjDP` | dir | 0 | 0 files verified |
| mediaCell | `_inbox_from_L1/MC-2026-12-13-004.json.CANCELLED` | file | 5,786 | 17479cd21c8244bd… |
| mediaCell | `work/mc007/initial_rejected/COVER_NOTE.md` | file | 3,817 | 316b7804177eccc9… |

## Duplicate identity confirmed before move
- Media Second Brain `meta/`: `Setup (1).sh`≡`Setup.sh`, `P05-PHASE0-EVIDENCE-LEDGER (1).json`≡base, `P05+Phase+Dashboard (1).tar.gz`≡base, `Task-Dag (1).json`≡base, `Init (1).sql`≡base, `Docker-Compose (1).yml`≡base (all byte-identical by SHA-256).
- mediaCell `work/mc007/initial_rejected/COVER_NOTE.md`≡ root `COVER_NOTE.md`.

## Deliberately NOT moved (needs explicit per-item owner approval)
- ZEE 69 GB `video_finder/.../frozen_results_20261215T191913Z/F9_DEPENDENCY_ADVERSARIAL.log` (still on disk).
- South duplicate virtualenvs (~4.4 GB), `level2/level2` (has content, not empty), root raw backups.
- RAGRL `private/tmp` (~495 MB) and 34 root raw backups (`raw_v1_backup_2026-12-11*.md` etc., referenced in `BACKUPS.json`).
- RAGRL `engine/certify_v2.py` — **not moved**: imported by `RAGRL/experiment/tests_rr_l11_v2.py`.
- Med Dataset `SEND_TO_VINAY/`, `SEND_TO_VINAY_VARIANT2/`; mediaCell `SEND_TO_VINAY/`; CP governance protocol stack and CP raw backups.
- Media Second Brain `04_variants/history/*_v1.md` and `l1_verification/REVIEW_B_*_v2..v6.md` — referenced by `VERIFICATION_OFFICIAL_VINAY_SOURCES.md` as incident evidence.
- `MEDICAL_REVIEW_FINAL/` — owner-only G-PHI incident evidence, never touched.
