# Source File Map — 24 Dec 2026

Every file named in the owner's 24 Dec instruction, with size, short sha256 and role.

| Path | Bytes | sha256 (first 16) | Role | Status |
|---|---|---|---|---|
| `raw.md` | 7553796 | `b18a59d1f6e1f28b` | root input/pointer/protocol |  |
| `raw_refined.md` | 334535 | `a472d8c1dee790f2` | root input/pointer/protocol |  |
| `raw_call_transcripts.md` | 766 | `7e57b2a2b0ea9c8d` | root input/pointer/protocol |  |
| `raw_call_transcripts_refined.md` | 758 | `d601f5a1c7555b73` | root input/pointer/protocol |  |
| `00_START_HERE.md` | 2417 | `930fe9c60e3d7b0f` | root input/pointer/protocol |  |
| `README.md` | 5607 | `406d43f39144770e` | root input/pointer/protocol |  |
| `AGENTS.md` | 9548 | `f7f4149cfda1ca1d` | root input/pointer/protocol |  |
| `CLAUDE.md` | 8556 | `cae5d0ff58b46eb7` | root input/pointer/protocol |  |
| `02_memory/sources/whatsapp/2026-12-14/overnight_ingest/vinay_original.zip` | 4550267 | `2729360cc6ad9c5f` | chat export zip (20 files, 1,506-line chat) | ingested |
| `02_memory/sources/whatsapp/2026-12-14/overnight_ingest/nilesh_original.zip` | 3071 | `dab3c143efc7d5bb` | chat export zip (1 file, 106-line chat) | ingested |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` | 9062 | `269b90fe6f577edf` | active |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00_GOVERNING_FINAL_OPERATING_CONTRACT.md` | 8891 | `3d13ea9ad1824ef6` | active |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/01_SOURCE_INVENTORY_AND_TRANSCRIPT_TRUTH.md` | 5580 | `0c4502eb37a04d09` | active |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/02_L1_L0_WORKER_EXECUTION_AND_COMMUNICATION.md` | 3802 | `344484425b0c21b6` | active |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/03_PROTOCOL_UPDATE_AND_SOURCE_RECONCILIATION.md` | 3781 | `8b10382517202575` | active |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md` | 5456 | `5c73fc1c1ddc0300` | active |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` | 1443 | `efe595d1a4d5a474` | active |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/06_INSTALL_AND_CLEANUP_MANIFEST.md` | 2984 | `f61e7ee2174fdfb5` | active |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/07_CHANGELOG_AND_WORK_STATUS_2026-12-23.md` | 2302 | `38681c365f5d41b3` | history |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/08_CHANGELOG_AND_VERIFICATION_2026-12-23.md` | 1996 | `e289122fc28d5566` | history |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/09_TRANSCRIPT_SOURCE_CANONICAL_2026-12-24.md` | 2874 | `13dd47cfac258ad8` | active |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/10_OPERATIVE_PROTOCOL_SET_2026-12-24.md` | 4877 | `16be45d9ad20caf4` | active |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/RAW_CALL_TRANSCRIPTS.md` | 3077 | `fbedf178be303e60` | pointer |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/RAW_REFINED_CALL_TRANSCRIPTS.md` | 4299 | `38a4cfa10f7916a0` | pointer |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/SOURCE_RAW_CALL_TRANSCRIPTS_26_RECORDS.md` | 367839 | `4d1ef16cba60be7e` | active |  |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/SOURCE_RAW_REFINED_CALL_TRANSCRIPTS_26_RECORDS.md` | 139137 | `375388b752db4a95` | active |  |
| `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` | 367839 | `4d1ef16cba60be7e` | canonical transcript pair | verified 26/26 hashes |
| `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md` | 139181 | `bf6c604e0c6b501b` | canonical transcript pair | verified 26/26 hashes |

## Notes

- Root `raw_call_transcripts.md` and `raw_call_transcripts_refined.md` are MOVED pointers, not content.
- The two `SOURCE_..._26_RECORDS.md` files are the content behind those pointers; they are not in the manifest's eight active list.
- `07_` and `08_` are history, not active instruction. They are referenced by `01_portfolio/CURRENT_LIVE_STATE.md`, so they are not moved.
- Nothing in this map was edited, moved or deleted.
