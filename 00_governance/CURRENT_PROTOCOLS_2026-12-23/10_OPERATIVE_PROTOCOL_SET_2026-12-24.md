# Operative Protocol Set — 24 Dec 2026

**Scope:** which files in `00_governance/CURRENT_PROTOCOLS_2026-12-23/` are active instruction, and which two corrections are recorded against them.
**Authority:** `06_INSTALL_AND_CLEANUP_MANIFEST.md` (canonical active set) and `00_GOVERNING_FINAL_OPERATING_CONTRACT.md` §H/§I.

## Active instruction — exactly 8, plus one addendum

| # | File | Role |
|---|---|---|
| 1 | `00_GOVERNING_FINAL_OPERATING_CONTRACT.md` | Governing contract, 22 Dec, with 23 Dec addendum |
| 2 | `01_SOURCE_INVENTORY_AND_TRANSCRIPT_TRUTH.md` | Source inventory, transcript truth, chat coverage |
| 3 | `02_L1_L0_WORKER_EXECUTION_AND_COMMUNICATION.md` | Hierarchy, work cycle, worker visibility |
| 4 | `03_PROTOCOL_UPDATE_AND_SOURCE_RECONCILIATION.md` | Update, reconciliation, cleanup, retirement |
| 5 | `04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md` | Product acceptance and release evidence |
| 6 | `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` | L2 mandate and monitoring |
| 7 | `RAW_CALL_TRANSCRIPTS.md` | Append-only raw transcript deliverable |
| 8 | `RAW_REFINED_CALL_TRANSCRIPTS.md` | Paired clarity-refined deliverable |

**Addendum:** `00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` — governing update referenced by 00 §H and §I. It is not a ninth active item; it amends 1–6.

**History, not active:** `07_CHANGELOG_AND_WORK_STATUS_2026-12-23.md` and `08_CHANGELOG_AND_VERIFICATION_2026-12-23.md`.

**Recorded 24 Dec:** `09_TRANSCRIPT_SOURCE_CANONICAL_2026-12-24.md` (this pack), `10_OPERATIVE_PROTOCOL_SET_2026-12-24.md` (this file), `11_SOURCE_FILE_MAP_2026-12-24.md` (complete verified source map, WhatsApp zip counts, owner directives, and errata).

## Two corrections against the active set

**1. `01` describes an earlier state.** It says no verified full transcription set exists for 26+ calls, and that `raw.md` / `raw(2).md` hold 568 owner + 1,098 agent/harness + 18 metadata entries. That description matches an earlier `/mnt/data` inventory, not this root.

Verified against this root on 24 Dec:
- the canonical pair `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` and `03_RAW_REFINED_CALL_TRANSCRIPTS.md` carries 26 records, and all 26 record bodies hash to their source hashes;
- root `raw.md` contains 1,152 owner inputs (O-0001 to O-1152), not 568;
- `raw(2).md` is not present at the root.

So `01` is not wrong about the rules; its status paragraph and the `raw(2).md` reference are stale. The rules stay active.

**2. `03` names `/mnt/data` as the current workspace.** Its "Current accessible workspace finding" says `/mnt/data` is a deliverable inventory, not the actual user root. The actual root in use is `/Users/srujansai/Desktop/VS R&D CP`. The `/mnt/data` note is historical and must not be cited as the current inventory.

## Working file hierarchy (25 Dec 2026 — root names are the direct-use files again)

Owner orders `O-1151` / `O-1152` (`raw.md` lines 91164 and 91180) name four direct-use files at the control-plane root. On 23 Dec 21:00 the two transcript names were replaced by 12-line MOVED pointers. That hid the text. On 25 Dec those pointers were archived and the root names were filled with the vault bytes. Do not turn them back into pointers.

1. Root direct-use, byte-identical to the vault:
   - `raw_call_transcripts.md` = `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` (`4d1ef16c…`, 367,839 B, 4,090 lines, 26 records).
   - `raw_call_transcripts_refined.md` = `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md` (`bf6c604e…`, 139,181 B, 960 lines). This refined copy is the one whose record-14 path exists.
2. Vault copies stay. They are the same bytes, not a second edition.
3. Governance `SOURCE_RAW_CALL_TRANSCRIPTS_26_RECORDS.md` matches the verbatim file. `SOURCE_RAW_REFINED_CALL_TRANSCRIPTS_26_RECORDS.md` (`375388b7…`, 139,137 B) still points record 14 at `meetings_vinay/dec9_meeting_transcript.md`, which is not on disk. Do not use that pack copy as the refined source. Resolution note: `09`.
4. `raw.md` and `raw_refined.md` stay the live owner-input pair. `raw_v1_backup_2026-12-10.md` is back at the root and in the archive, same bytes (`4bc93ef6…`), and is not edited. `raw_refined_v1_backup_2026-12-10.md` (61,407 B, `9d6a2748…`) is still absent. The 12-line pointers are in `_archive_2026-12-23/root_pointers_replaced_2026-12-25/`.

## Installed from Downloads — 25 Dec 2026 02:27 IST

The Downloads folder `VINAY_VAULT_PROTOCOLS_UPDATED_2026-12-23` gained four files that were not in this pack. They were copied here byte-for-byte. The older shared files in that folder were already identical and were not rewritten.

| File | Bytes | SHA-256 |
|---|---|---|
| `00B_OWNER_CONCERN_TO_EXECUTION_PROTOCOL_2026-12-24.md` | 13,716 | `7e1a01359b22ba7316070e9f3f0282245dcb3411bf70b11558c4809417492b99` |
| `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` | 2,949 | `52fbc209d8bc633650f4cb7dbd3ad2c624314da78c3922ad7555403a70404efb` |
| `09_UPDATE_2026-12-24_CHANGELOG_AND_LIMITS.md` | 1,910 | `05a46c1179878d955517d917d84f4e03dd653c8a6588e492b1cbd31776ebadf0` |
| `SOURCE_OWNER_RAW_CONCERN_2026-12-24.txt` | 13,413 | `ff931ed914b1fee749e5180e70046055bad7a6e8b6c7c7a34fbdf2de76144964` |

`00B` is the new governing addendum. Where it explicitly supersedes an older rule, it governs. The previous `05` (1,443 bytes, SHA-256 `efe595d1a4d5a474741865f343720a141762af1c00bec15e7f254a121ab2cbb2`) is in `_archive_2026-12-23/protocol_05_replaced_2026-12-25/`. The concern text is also at `00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-24.txt` and is `raw.md` entry `O-1153`. `raw.md` is now 7,568,092 bytes, SHA-256 `52deca68aab3a7ad2d3e101d9554aaeb790d0031592e1db7e029cdc95bbef86f`. The `O-1152` prefix is unchanged.

`09_UPDATE` removes the short `RAW_CALL_TRANSCRIPTS.md` and `RAW_REFINED_CALL_TRANSCRIPTS.md` names from the Downloads package because they are not the 26-record bodies. Those two short files are still in this folder as superseded indexes. They were not deleted. The root transcript names remain the direct-use bodies recorded above.

## Rules that bind execution now

- L0 routes workers and models; L1 does not; L2 does not (`00A` §2, `02` §Fixed hierarchy).
- Five workers per project is a planning target, not a running claim (`00A` §2, `00` addendum).
- A roster must come from runtime state or be reported `not observable` (`02` Worker visibility). Unverified counts are rejected.
- No fabricated completion, deployment, transcript or approval (`00` §E, `00A` §7).
- Preserve raw audio, chats, transcripts and project data; archive only with a manifest and hash check (`03`, `06`).

## Conflicts and gaps recorded 24 Dec

- `00A` is not in the manifest's canonical eight. Its authority is self-asserted on its own status line, not the manifest. It is treated as an addendum because `00` §I points to it.
- No `90_ARCHIVE` folder exists and no superseded-variant archive has been evidenced. The cleanup rules in `03`/`06` have not been executed as an audit.
- `07` orders transcription first; `00A` orders Medical Dataset and MediaCell closure first. `00A` governs as the 23 Dec update. The sequencing conflict is resolved in favour of closure-first, not by rewriting `07`.
- `08` calls the 26-record transcripts "verified in this workspace"; `00A` says they are current only after links, hashes, dates and coverage are verified. The 26/26 hash check was done on 24 Dec, so the stronger claim now holds for hash integrity, not for coverage of every audio source.
- The two `SOURCE_..._26_RECORDS.md` files are large and are not in the manifest's eight. They are the content behind `RAW_CALL_TRANSCRIPTS.md` and `RAW_REFINED_CALL_TRANSCRIPTS.md`, not duplicates of it.
- Project count and hold-item names are unverified. `00A` implies a larger registry than the four workstreams it names; do not infer names from protocol variants.