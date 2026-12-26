# PROTOCOL INSTALL VERIFICATION — unified final set (2026-12-22), verified 2026-12-23 00:19 IST

Required by `06_INSTALL_AND_CLEANUP_MANIFEST.md` §Verification record. All hashes re-measured live on 2026-12-23.

## Active set (single authoritative path)
`/Users/srujansai/Desktop/VS R&D CP/00_governance/CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/`

| Active file | Bytes | SHA-256 | Source mapping |
|---|---:|---|---|
| `04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md` | 4445 | `f2b14e007318fb36e2aeb0c007de3f202e9937c860a1ff537bad126846d2280a` | 04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md (byte-identical) |
| `GOVERNING_FINAL_OPERATING_CONTRACT.md` | 8332 | `76c2e1a4d582a05f022ad2d423f1cb3a387f109bf10f37ef619c487b1d729a70` | 00_GOVERNING_FINAL_OPERATING_CONTRACT.md (byte-identical) |
| `L1_L0_WORKER_EXECUTION_AND_COMMUNICATION.md` | 2660 | `21f9bc211bcb03c34978574a3c60c2ab0e45fa7296558815b485ef403ecfde6a` | 02_L1_L0_WORKER_EXECUTION_AND_COMMUNICATION.md (byte-identical) |
| `L2_OWNER_TRAINING_AND_L1_MONITORING.md` | 1443 | `efe595d1a4d5a474741865f343720a141762af1c00bec15e7f254a121ab2cbb2` | 05_L2_OWNER_TRAINING_AND_L1_MONITORING.md (byte-identical) |
| `PROTOCOL_UPDATE_SOURCE_RECONCILIATION_AND_CLEANUP.md` | 2040 | `511773b117a9512098eaf2105d47e125395814ba8a352b5a78fd62a5df3b991f` | 03_PROTOCOL_UPDATE_AND_SOURCE_RECONCILIATION.md (byte-identical) |
| `SOURCE_INVENTORY_AND_TRANSCRIPT_TRUTH.md` | 3396 | `9e8702b9cb669e5aea9d3b595f6faa46b7a19329e6d86b683e37b5db714406a8` | 01_SOURCE_INVENTORY_AND_TRANSCRIPT_TRUTH.md (byte-identical) |
| `THEME_A_CONTRACT_OCR_COMPLETE_PRODUCT_CONTRACT.md` | 2908 | `2773ce021e1126b6713b0b8bade229d1049895d5bc4dab7e505420dec98e9a55` | derived split of 04 per 06 manifest (Theme A section, byte-verified from 04 content) |
| `THEME_B_VIDEO_RAG_COMPLETE_PRODUCT_CONTRACT.md` | 2976 | `42e529205eb26cee09a9d5de6a7901c622a9df959e25c0da6705ba417f88a925` | derived split of 04 per 06 manifest (Theme B section) |

## Source vs installed check
- 6 of 7 files in `~/Downloads/VINAY_VAULT_UNIFIED_FINAL_PROTOCOLS_2026-12-22/` are **byte-identical** (SHA-256) to their installed active counterparts (renamed to the manifest's intended active names).
- The 7th file, `06_INSTALL_AND_CLEANUP_MANIFEST.md` (1,748 B, sha256 `ddcc20687eebdd272799967254b1dbf18f2f003bb3979b336bfd8b4303018459`), is the install instruction — preserved at `00_governance/ARCHIVE/PROTOCOLS_2026-12-22_SOURCE_BUNDLE/06_INSTALL_AND_CLEANUP_MANIFEST.md` (not an active instruction).
- `THEME_A_...` and `THEME_B_...` are the manifest-permitted derived splits of `04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md`; both contain the full Theme A / Theme B sections.
- Full bundle hash record: `00_governance/ARCHIVE/PROTOCOLS_2026-12-22_SOURCE_BUNDLE/SOURCE_BUNDLE_HASHES.json`.

## Retired / archived copies
- `00_governance/CURRENT_PROTOCOLS_2026-12-21` → moved move-only to `00_governance/ARCHIVE/PROTOCOLS_2026-12-21_RETIRED_2026-12-22/` (8 files, bytes preserved).
- `~/Downloads/VINAY_VAULT_NEW_CONTROL_PLANE_PROTOCOLS_2026-12-21/` (8 files) remains in Downloads as owner source; superseded, not active.
- Root legacy protocol `.md` files archived earlier under `00_governance/ARCHIVE/ROOT_LEGACY_2026-12-22/`.
- Scan of Desktop roots (`ZEE`, `Med Dataset`, `Media Second Brain`, `RAGRL`, `South`, `mediaCell`) found only dated project-level evaluation/inbox/protocol-history files (e.g. `ZEE/video_finder/next_stage/FINAL_EVALUATION_PROTOCOL.md`, `_inbox_from_L1/2026-12-18_1423/*`, `RAGRL/private/boss/protocols/*`). They are project evidence/history, not copies of the active control-plane protocol; only one `GOVERNING_FINAL_OPERATING_CONTRACT.md` exists on Desktop (the active path). Nothing else promoted as active.

## Active prompt references
- `04_dispatch/central/L1_STANDING_ORDER_UNIFIED_2026-12-22.md` §1 lists the authoritative set and the retired 21 Dec path.
- `04_dispatch/central/THEME_A_L1_LEDGER.md` and `04_dispatch/central/theme_b_L1/L1B_STATE_AND_ROADMAP.md` cite the unified set as authority.
- Old 15-minute status-spam rules are superseded in the standing order; reporting = completed version review, urgent decision, urgent blocker only.

## Agent context-loading test (live evidence, 2026-12-22 18:32–18:49 UTC = 2026-12-23 00:02–00:19 IST)
- L1-A r4 `abacd93a-7d77-4b77-a078-7bd0a78957ae` (antigravity/gemini-4-neon, full-access): activity log shows reads of the standing order, `GOVERNING_FINAL_OPERATING_CONTRACT.md`, Theme A ledger, `L1A-L0-TA-V1.3-VERSION-CONTRACT-2026-12-22.md`, `PROGRESS.md`; spawned exactly one L0-A r2.
- L1-B r4 `88047fab-d0ef-4c29-9da8-49c736d90006`: activity log shows reads of standing order, governing contract, `TB_V1.3_SCOPE_FREEZE.md`, `TB_V1.2` contract, `L1B_STATE_AND_ROADMAP.md`; spawned exactly one L0-B r4.
- L0-A r2 `09bc311b-b5b6-4953-b85b-b17efc30010f` and L0-B r4 `51464616-e5b6-46a2-b891-9a3a21afd230` are running inside `/Users/srujansai/Desktop/ZEE` workspace `wks_b6bb33db51071719` and have produced new on-disk artifacts (Theme A: W4 commit `4c3c6c9`, `PROGRESS.md` updated 00:15 IST; Theme B: `eval/LABELLING_RULE.md`, 108-query frozen set commit `2370760`).
- Watchdog `31f1c2d9` retargeted to antigravity/gemini-4-neon full-access with the current lane IDs.

## Cleanup note
- No old protocol text was deleted; retired copies were moved to archive. Raw calls, transcripts, chats, code and evidence were not touched by protocol cleanup.
