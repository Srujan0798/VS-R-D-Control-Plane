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

**Recorded 24 Dec:** `09_TRANSCRIPT_SOURCE_CANONICAL_2026-12-24.md` (this pack), `10_OPERATIVE_PROTOCOL_SET_2026-12-24.md` (this file).

## Two corrections against the active set

**1. `01` describes an earlier state.** It says no verified full transcription set exists for 26+ calls, and that `raw.md` / `raw(2).md` hold 568 owner + 1,098 agent/harness + 18 metadata entries. That description matches an earlier `/mnt/data` inventory, not this root.

Verified against this root on 24 Dec:
- the canonical pair `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` and `03_RAW_REFINED_CALL_TRANSCRIPTS.md` carries 26 records, and all 26 record bodies hash to their source hashes;
- root `raw.md` contains 1,152 owner inputs (O-0001 to O-1152), not 568;
- `raw(2).md` is not present at the root.

So `01` is not wrong about the rules; its status paragraph and the `raw(2).md` reference are stale. The rules stay active.

**2. `03` names `/mnt/data` as the current workspace.** Its "Current accessible workspace finding" says `/mnt/data` is a deliverable inventory, not the actual user root. The actual root in use is `/Users/srujansai/Desktop/VS R&D CP`. The `/mnt/data` note is historical and must not be cited as the current inventory.

## Working file hierarchy (do not create a fourth copy)

1. Root pointers: `raw_call_transcripts.md`, `raw_call_transcripts_refined.md` — moved-aside pointers only.
2. Canonical: `00_SOURCE_VAULT/02_...` (verbatim) and `00_SOURCE_VAULT/03_...` (refined).
3. Governance copies: the two `SOURCE_..._26_RECORDS.md` files. Byte-identical except one record-14 source pointer, resolved in `09`.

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