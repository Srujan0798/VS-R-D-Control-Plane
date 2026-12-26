# MEMORY RECONCILE — 17 December 2026 (evening)
**Worker:** VS-L2 memory worker (under L2). **Scope:** owner entries 9 Dec → today across `raw.md`, raw backups, source manifest. **Method:** L2 Master Execution Contract §4.3 (inventory → hash → separate counts → ID continuity → claim-vs-local table). **No raw file was rewritten, deleted, or appended to.** Per-entry message text was not re-derived; classification is range-level, anchored only to ranges explicitly cited in the binding sources.

---

## 1. Files measured on this Mac (byte size, sha256, separate ID counts)

| # | Path | Bytes | Lines | sha256 | Owner IDs | Agent IDs | Summary |
|---|---|---:|---:|---|---|---|---|
| 1 | `raw.md` (control plane) | 7,288,637 | 89,282 | `ad3ad188…a3546` | **1,040** (`O-0001..O-1040`, unique, 0 gaps) | 1,098 (`A-` heading count) | 18 |
| 2 | `raw_v1_backup_2026-12-10.md` | 1,837,562 | 28,508 | `4bc93ef6…11112` | **181** (`O-0001..O-0181`, contiguous, unique) | **606** (`A-0001..A-0606`, contiguous, unique) | 6 |
| 3 | `raw_refined.md` | 321,054 | 1,227 | `bb4c0815…5ec8` | refs span O-0001..O-1040 | n/a (synthesis) | — |
| 4 | `raw_refined_v1_backup_2026-12-10.md` | 61,407 | 249 | `9d6a2748…79b9` | n/a | n/a | — |
| 5 | `00_raw_collection/00_control_plane/raw.md` (lane copy) | 17,495 | 306 | not hashed in this pass | 5 refs | 0 | — |

Cross-check of file 1 headings: `grep -cE '^## O-'` = 1,040; `^## A-` = 1,098; `^## S-` = 18 → **total 2,156, verified locally**. Python ID-continuity on file 1: min O-0001, max O-1040, 1,040 unique, **zero missing in range**.

Second copies under `~/Desktop/Med Dataset/` (`raw_v1_backup_2026-12-10.md` 5,043,902 B, sha `466d5da8…`; `raw_refined_v1_backup_2026-12-10.md` 218,511 B, sha `5e263859…`) are **different files** (medical-lane backups), listed but not re-counted here; untouched.

## 2. R2-claimed files — claim vs local reality

| Name | R2 contract claim | Found on this Mac? | Local reality |
|---|---|---|---|
| `raw_source_archive_2026-12-10.md` | 568 O (O-0001..O-0568) + 1,098 A | **MISSING** (searched Desktop/Downloads, depth 4) | Cannot verify; claim stands unverified |
| `raw(2).md` | 1,031 O (O-0001..O-1031) + 1,098 A (= 2,129) | **MISSING** | Cannot verify; claim stands unverified |
| `raw_v1_backup_2026-12-10.md` | 181 O + 606 A, partial snapshot | **FOUND** (VS R&D CP) | **Matches exactly** (181/606, both ranges contiguous and unique) |
| `raw.md` | "267-line compact document" | **FOUND** | **Claim false for control-plane `raw.md`: it is 7.29 MB / 89,282 lines (multi-megabyte).** Nearest small local file: lane copy `00_raw_collection/00_control_plane/raw.md`, 306 lines (not 267) |
| `raw_refined(1).md` | 1,155-line expanded synthesis to 17 Dec 11:25 | **MISSING** as that name | Local `raw_refined.md` is 1,227 lines — same document family, count differs; cannot confirm equivalence |

**Control-plane `raw.md` is still multi-megabyte (7,288,637 bytes).** No raw file was modified.

## 3. Explaining 900 vs 1,500 vs 2,156 — by category and ID range

| Count | What it actually is (verified where possible) |
|---|---|
| **2,156** | **Verified locally.** Current control-plane `raw.md` total = 1,040 owner (`O-0001..O-1040`) + 1,098 agent/harness (`A-`) + 18 summary = 2,156. The three append manifests reproduce this exactly: 1,032 (14:03 "before") → +O-1033..1037 → 1,037 → +O-1038 → 1,038 → +O-1039, O-1040 → 1,040; agent 1,098 and summary 18 unchanged throughout |
| **~900** | **Unresolved.** No current local file or manifest field produces 900 of any class. Nearest arithmetic candidate: cumulative **owner-only** entries through 15 Dec = 568 + (15+3+64+119+52+36+61) = **918** (manifest `counts_by_date`). Likely an earlier snapshot or an IDE display filter (R2 §4.3 itself leaves the "~900 IDE display" unresolved). **Do not force a match; do not delete history** |
| **1,500+** | **Unresolved.** No local class equals 1,500. R2's own named-source totals are 1,666 (568+1,098) and 2,129 (1,031+1,098); local total is 2,156. The files that would settle it (`raw(2).md`, `raw_source_archive_2026-12-10.md`) are **MISSING here**. Likely a partial render or subset filter. Marked unverified |

Dec 9–17 owner additions, from the source manifest `RAW_OWNER_INPUTS_DEC9_TO_DEC17_MANIFEST.json` (463 entries, `O-0569..O-1031`): 9 Dec 15 · 10 Dec 3 · 11 Dec 64 · 12 Dec 119 · 13 Dec 52 · 14 Dec 36 · 15 Dec 61 · 16 Dec 102 · 17 Dec 11. Buckets: control_plane 351, p05 49, medical 28, rag-rl 15, mediacell 9, zee 8, vault-vision 3. Post-manifest appends of 17 Dec: O-1032 (**no provenance record on disk** — see §5), O-1033..O-1037 (OpenCode session, 5), O-1038 (Daily Protocol Rev3), O-1039 + O-1040 (status + exact duplicate, `O-1040.duplicate_of=O-1038`). **Window total: 472 owner entries, `O-0569..O-1040`.**

## 4. Classification of Dec 9–17 owner concerns (range-level, source-anchored)

| Class | ID range / anchor | Notes |
|---|---|---|
| STANDING_RULE | Ranges cited by binding `R15–R31` (e.g., O-0580..O-0582, O-0714..O-0764, O-0911..O-0916, O-0955, O-0966..O-1014, O-0989..O-1011, O-0998..O-1011, O-1023, O-1025..O-1026, O-1030..O-1031) | Codified in `OWNER_CONCERNS_AS_RULES_2026-12-13.md` R15–R31; ranges overlap, so a per-rule entry count is not re-derived here (would require reading all 472 — not done, not claimed) |
| CURRENT_PRIORITY | 17 Dec entries: manifest's 11 + O-1033..O-1040 (8) ≈ 19 | Nilesh-call-first, Theme B/A independent lanes, keep MED-RX-05 running without restart, MediaCell closure check, Daily Protocol Rev3 |
| PROJECT_REQUIREMENT | Ranges cited by R22/R23/R29/R30 (medical Rx redaction, ZEE Second Brain, Theme A/B gates, MediaCell MC-007) | Second Brain stays distinct from Theme A/B; MED-RX-05 ≠ ZEE contract OCR |
| ONE_TIME_TASK | e.g., O-0911..O-0916 (Downloads migration), package rebuilds, single-run sample scores | Leave the active queue when verified complete |
| DECISION_REQUIRED | Harshil role (Vinay 18:06 WhatsApp, §6); the ~900 / 1,500+ IDE-count referents | No invented facts for either |
| HISTORICAL | `O-0001..O-0568` (pre-9 Dec, in raw.md but outside this window); V5 NO-GO, prior protocol versions | Retained for context, not reactivated |
| SUPERSEDED | Morning closure-first sequence → superseded by evening Nilesh-first order; V6 count wording → superseded by R2 §15 | Links preserved, older text retained as history |

Repeated concerns (e.g., never fabricate owner statements, no unverified completion claims, raw-means-owner-words) are **preserved as distinct chronological entries**, per the append manifests' explicit no-dedup note.

## 5. Provenance gaps (reported, not filled, not invented)

1. **O-1032** exists in `raw.md` (ID continuity is gap-free) but **no append manifest on disk records its ingestion**; the 14:03 append JSON's "before" block confirms owner count was already 1,032. One unrecorded append step.
2. `raw_source_archive_2026-12-10.md`, `raw(2).md`, `raw_refined(1).md`: **MISSING on this Mac** — R2's counts for them remain claims, not local facts.
3. ~900 and 1,500+ referents: unresolved; recorded as DECISION_REQUIRED for L2/owner, not guessed.

## 6. Call transcripts — inventory (path, bytes); **no call marked BLOCKED_TRANSCRIPTION**

| Call | Transcript path | Bytes |
|---|---|---:|
| Nilesh 17 Dec 17:53 | `02_memory/sources/recordings/2026-12-17/nilesh_20261217_175322_transcript.txt` (+ `.json` 11,177) | 4,412 |
| Vinay 17 Dec 11:35 | `…/2026-12-17/vinay_20261217_1135_transcript.txt` (+ `.json` 9,153) | 4,362 |
| Vinay 16 Dec 13:28 | `…/2026-12-16/Vinay_Gahlot_20261216_132842_transcript.json` | 27,213 |
| Vinay 15 Dec 22:14 | `…/2026-12-15/vinay_20261215_2214_transcript.txt` | 13,632 |
| Nilesh 14 Dec 12:52 | `…/2026-12-14/nilesh_20261214_1252_transcript.txt` | 7,995 |
| Vinay 14 Dec 11:47 | `…/2026-12-14/vinay_20261214_1147_transcript.txt` | 9,599 |

Original audio for all six is preserved alongside (`…/recordings/<date>/*.mp3`); duplicates remain in `…/recordings/_quarantine/`. **The 17:53 Nilesh call IS transcribed** — the "not transcribed" sentence in the uploaded evening protocol describes the chat that wrote it, not this Mac (per `L2_ACTIVE_ORDER.md`).

## 7. Harshil line (draft only — no send, role unknown)

**Source:** `TODAY_EXECUTION_PROTOCOL_2026-12-17_EVENING_R2.md` line 73 — **"18:06 — Vinay: 'Harshil will reach out to you'."** Interpretation per line 77: register Harshil as an **expected technical contact for OCR and Video Finder**; his precise role, requested task and authority are **not established** in the export. Classification: **DECISION_REQUIRED / expected-contact watch item**. No draft is sent to anyone; when he contacts the owner, preserve the exact message/call and update the decision ledger.

## 8. Owner-ID range actually counted and gaps

- **Counted:** `O-0001..O-1040` in control-plane `raw.md` (1,040 unique, zero missing in range); `O-0001..O-0181` + `A-0001..A-0606` in `raw_v1_backup_2026-12-10.md`.
- **Dec 9–17 window counted:** `O-0569..O-1040` (472 entries).
- **Gaps:** zero ID gaps; one ingestion-record gap (O-1032); three R2-named files MISSING locally; ~900/1,500+ referents unresolved.

Counts JSON: `06_reports/2026-12-17_MEMORY_RECONCILE_COUNTS.json`.
