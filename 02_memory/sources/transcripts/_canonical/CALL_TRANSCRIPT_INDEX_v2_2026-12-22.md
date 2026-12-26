# CALL TRANSCRIPT INDEX v2 — canonical map (2026-12-22)

**Supersedes** `CALL_TRANSCRIPT_INDEX.md` (generated 2026-12-14T10:48:55Z, "Total calls indexed: 17", stops at 14 Dec).
That file is preserved byte-for-byte as history. It was **stale**: it omitted the 15, 16, 17, 20 and 21 Dec calls entirely.

Generated 2026-12-22 by VS-L2-ORCHESTRATOR. Counts were produced by walking the filesystem, not recalled.

**Agent entry point:** `02_memory/knowledge/calls/00_CALLS_READ_FIRST.md` — read that first.
**Main findings for every call:** `02_memory/knowledge/calls/CALLS_MAIN_FINDINGS_2026-12-22.md`.

---

## 1. Where everything lives (the five layers)

| Layer | Path | What is there | Count |
|---|---|---|---|
| **1. Raw audio** | `02_memory/sources/recordings/<date>/` | Dec 08–21 recordings, immutable originals | 13 files |
| | `_originals_received_2026-12-03/Vinay/` | Nov 04–Dec 07 recordings, as first received | 11 files |
| | `02_memory/sources/recordings/_quarantine/` | byte-identical `(1)` duplicates only — **not** extra calls | 9 files |
| **2. Transcripts** | `02_memory/sources/transcripts/_canonical/` | canonical `.txt` — **now covers all 24 calls** | 24 |
| | `02_memory/sources/transcripts/_canonical/segments/` | timestamped segment JSON copies | 5 |
| | `02_memory/sources/transcripts/local_whisper/` | original whisper `.txt` + `.json` pairs | 30 |
| | `02_memory/sources/recordings/<date>/*_transcript.txt` | transcripts stored beside their audio | 8 |
| | `02_memory/sources/transcripts/provided/` | owner-supplied transcripts + 11 Dec meeting doc | 16 |
| **3. Structured per-call knowledge** | `02_memory/knowledge/calls/` | `call_*.json` + `.md` + `.checked.json` quote-verification | 33 files |
| | `.../CALL_REGISTER.md`, `CALLS_SYNTHESIS.md`, `CALLS_QUOTE_CHECK.json` | roll-up register, synthesis, quote check | 3 |
| | `02_memory/knowledge/inputs/transcripts/`, `inputs/calls_ts/` | plain + timestamped inputs | 23 |
| **4. Event log (canonical record)** | `02_memory/events/` | 186 event JSON files (192 files incl. `.md` notes) | 25 call-related |
| **5. Derived outputs** | `06_reports/` | per-call portfolio reports | see §4 |
| | `04_dispatch/outbox/` | call-derived task packets | 262 |
| | `07_training/` | call decode + training sheet | 1 |
| | `01_portfolio/` | live state, ledgers, owner register | 22 |

---

## 2. Every call recording (24 audio files, 24 transcripts — 100% coverage)

| # | Date (IST) | Counterparty | Audio | Transcript (canonical) | Event record |
|---|---|---|---|---|---|
| 1 | 2026-11-04 21:07 | Vinay | originals | `Vinay_Gahlot_00917976828201__20261104210731.txt` | `2026-11-04_call_vinay_2107.json` |
| 2 | 2026-11-04 22:08 | Vinay | originals | `…_20261104220816.txt` | `2026-11-04_call_vinay_2208.json` |
| 3 | 2026-11-11 23:06 | Vinay | originals | `Vinay_Gahlot_07976828201__20261111230655.txt` | `2026-11-11_call_vinay_2306.json` |
| 4 | 2026-11-13 16:15 | Vinay | originals | `…_20261113161500.txt` | `2026-11-13_call_vinay_1615.json` |
| 5 | 2026-11-14 18:47 | Vinay | originals | `…_20261114184726.txt` | `2026-11-14_call_vinay_1847.json` |
| 6 | 2026-11-17 07:26 | Vinay | originals (m4a) | `17-11-2026_07.26.txt` | `2026-11-17_call_vinay_0726.json` |
| 7 | 2026-11-17 07:43 | Vinay | originals (m4a) | `17-11-2026_07.43.txt` | `2026-11-17_call_vinay_0743.json` |
| 8 | 2026-11-28 23:05 | Vinay | originals | `Vinay_Gahlot_00917976828201__20261128230507.txt` | `2026-11-28_call_vinay_2305.json` |
| 9 | 2026-11-29 15:34 | Vinay | originals | `Vinay_Gahlot_07976828201__20261129153435.txt` | `2026-11-29_call_vinay_001.json` |
| 10 | 2026-12-04 13:47 | Vinay | originals | `Vinay_Gahlot_20261204134750.txt` | `2026-12-04_call_vinay_002.json` |
| 11 | 2026-12-07 12:25 | Vinay | originals | `Vinay_Gahlot_07976828201__20261207122532.txt` | `2026-12-07_call_vinay_003.json` |
| 12 | 2026-12-08 14:03 | Vinay | recordings | `Vinay_Gahlot_00917976828201__20261208140339.txt` | `2026-12-08_call_vinay_004.json` |
| 13 | 2026-12-09 14:07 | Vinay | recordings | `Vinay_Gahlot_07976828201__20261209140740.txt` | `2026-12-09_call_vinay_005.json` |
| 14 | 2026-12-10 16:55 | Vinay | recordings | `Vinay_Gahlot_00917976828201__20261210165507.txt` | `2026-12-10_call_vinay_007.json` |
| 15 | 2026-12-10 16:59 | Vinay | recordings | `Vinay_Gahlot_07976828201__20261210165932.txt` | `2026-12-10_call_vinay_007.json` (date-matched; per-file mapping unverified) |
| 16 | 2026-12-12 18:27 | Vinay | recordings | `Vinay_Gahlot_07976828201__20261212182753.txt` | `2026-12-12_owner_call_013_summary.md` |
| 17 | 2026-12-14 11:47 | Vinay | recordings | `Vinay_Gahlot_00917976828201__20261214114756.txt` | `2026-12-14_call_vinay_009.json` |
| 18 | 2026-12-14 12:52 | **Nilesh** | recordings | `Nilesh_08290290059__20261214125211.txt` | `2026-12-14_call_nilesh_001.json` |
| 19 | 2026-12-15 22:14 | Vinay | recordings | `Vinay_Gahlot_07976828201__20261215221425.txt` | `2026-12-15_call_vinay_010.json` |
| 20 | 2026-12-16 13:28 | Vinay | recordings | `Vinay_Gahlot_20261216_132842.txt` | `2026-12-16_call_vinay_011.json` |
| 21 | 2026-12-17 11:35 | Vinay | recordings | `Vinay_Gahlot_00917976828201__20261217113553.txt` | `2026-12-17_call_vinay_1135_and_10call_review.json` |
| 22 | 2026-12-17 17:53 | **Nilesh** | recordings | `Nilesh_00918290290059__20261217175322.txt` | `2026-12-17_nilesh_1753_call_…_001.json` |
| 23 | 2026-12-20 20:04 | Vinay | recordings | `Vinay_Gahlot_00917976828201__20261220200429.txt` | `2026-12-20_call_vinay_2004.json` |
| 24 | **2026-12-21 16:29** | Vinay | recordings | `Vinay_Gahlot_07976828201__20261221162900.txt` | `2026-12-21_call_vinay_1629.json` |

**Two transcript-only meetings (no local audio):** 9 Dec setup meeting (`2026-12-09_meeting_vinay_006.json`) and 11 Dec meeting (`2026-12-11_call_vinay_008.json`). Total records: **26**.

**Newest recording anywhere on this machine: 2026-12-21 16:29.** There is no 22 Dec recording. The two mp3s in `~/Downloads` are byte-identical to the stored copies:

- 21 Dec: `ddac5b0274b6d2ad353de490117a9f3fba1cd23717d459b92d0299c7de3ab0b8`
- 20 Dec: `4f6e8835de29811a3a29152b04dfb148425ae08065cf8b054adf25e90a209268`

Nothing in Downloads is unprocessed.

---

## 3. The 21 Dec 16:29 call (the one that matters most right now)

| Artefact | Path |
|---|---|
| Audio | `02_memory/sources/recordings/2026-12-21/Vinay Gahlot(07976828201)_20261221162900.mp3` |
| Full transcript | `…/vinay_20261221_1629_transcript.txt` (160 segments, 375.6 s, faster-whisper large-v3) |
| Timestamped segments | `…/vinay_20261221_1629_transcript_segments.json` |
| **Canonical event record** | `02_memory/events/2026-12-21_call_vinay_1629.json` (schema-valid, 16 items) |
| **Acoustic diarization** | `…/vinay_20261221_1629_diarized.json` + `.txt` |
| Decode + training | `07_training/2026-12-21_VINAY_CALL_DECODE_AND_TRAINING.md` |
| Requirement ledgers | `06_reports/2026-12-21_SOURCE_TO_REQUIREMENT_LEDGER.md`, `…_FINAL_SOURCE_COVERAGE_AND_REQUIREMENT_LEDGER.md` |
| Dispatch packets it drove | `04_dispatch/outbox/L2-THEME-A-2026-12-21-{CONTROL,FINAL}.json`, `L2-THEME-B-2026-12-21-{CONTROL,FINAL}.json` |

---

## 4. What each call produced (outputs, not just storage)

- **Portfolio reports per call** — `06_reports/2026-12-07_call_003_portfolio_report.md`, `…_call_004…`, `…_call_005…`, `2026-12-09_meeting_006_portfolio_report.md`, `2026-12-17_CALL_REVIEW_AND_REVIEWER_INVENTORY{,_v2}.md` (+ JSON + L2 acceptance).
- **Cross-call review** — `06_reports/2026-12-17_CALL_REVIEW_AND_REVIEWER_INVENTORY_L2_ACCEPTANCE.json`, `research_notes/call_coverage/VOICE_TRANSCRIPT_COVERAGE_2026-12-11.json`.
- **Dispatch packets** — 262 files in `04_dispatch/outbox/`, including `L1-ZEE-THEME-A-2026-12-17-CALL-1135.md`, `L1-ZEE-THEME-B-2026-12-17-CALL-1135.md`, `L1-MEDICAL-2026-12-17-CALL-1135.md`, `L1-MEDIACELL-2026-12-17-CALL-1135.md`.
- **Live portfolio state** — `01_portfolio/L2_ACTIVE_ORDER.md`, `CURRENT_LIVE_STATE.md`, `VINAY_LEDGER.md`, `OWNER_INSTRUCTION_REGISTER.md`, `RELATIONSHIP_EXPECTATIONS.md`, `portfolio_state.yaml`.
- **Training** — `07_training/2026-12-21_VINAY_CALL_DECODE_AND_TRAINING.md`.

---

## 5. Gap register — status as of 2026-12-22 11:20 IST

| Gap | Status | Detail |
|---|---|---|
| **G1** — 21 Dec call had no event record | ✅ **CLOSED** | `2026-12-21_call_vinay_1629.json` created, then rewritten to be schema-valid (16 items, all segment-cited). |
| **G2** — v1 index stale (17 calls, stopped at 14 Dec) | ✅ **CLOSED** | This v2 file. v1 preserved with a SUPERSEDED notice appended. |
| **G3** — newest transcripts not in `_canonical/` | ✅ **CLOSED** | 7 `.txt` + 5 segment JSON copied in; every copy sha256-verified against its source. Copy-only, originals not moved. |
| **G4** — eight November calls had no individual events | ✅ **CLOSED** | 8 schema-valid events generated from their existing QC'd `.checked.json` records. |
| **G5** — no speaker diarization | 🟡 **PARTIAL** | Real acoustic diarization now exists for **20 Dec and 21 Dec only**. The other 22 recordings remain inference-attributed. |
| **G6** — "missing" 006 event | ✅ **FALSE GAP — my error** | `2026-12-09_meeting_vinay_006.json` exists (15,554 B). My search only matched filenames containing "call". No event was created. |
| **G7** — 16 Dec had JSON but no `.txt` | ✅ **CLOSED** | Rendered from the existing JSON (57 segments, 133.0 s). Source JSON untouched. |
| **G8** — schema drift (new, found today) | 🔴 **OPEN — owner decision** | 13 pre-existing call events do not validate against `03_call_ingestion/normalized_call_event.schema.json`. Not rewritten: they carry richer content than the schema allows, and rewriting would destroy information. |
| **G9** — 22 recordings still undiarized | 🔴 **OPEN** | Out of scope for this closure. |

**Integrity:** `02_memory/sources/SOURCES_SHA256.txt` re-verified with correct sha256sum parsing — **130 entries, 130 byte-identical, 0 mismatches, 0 missing.** No source file was modified by any of this work.

**Diarization limits (read before using labels):** turns shorter than the 1.0 s analysis window are flagged `short_turn_unreliable` and forced to `confidence: low`; `MIXED` means the window vote and segment embedding disagreed; cluster separation is measured but cluster-to-name is a content-anchored **inference**. See `02_memory/sources/recordings/diarize_calls.py`.

---

## 6. Change log

| Date | Change | Actor |
|---|---|---|
| 2026-12-14 | v1 index generated, 17 calls | VS-L2-ORCHESTRATOR |
| 2026-12-22 | v2 index written — 24 recordings, 24 transcripts, full output map | VS-L2-ORCHESTRATOR |
| 2026-12-22 | Missing 21 Dec call event created, then corrected to be schema-valid | VS-L2-ORCHESTRATOR |
| 2026-12-22 | G3 copy-only canonical sync (7 txt + 5 segments), hash-verified | VS-L2-ORCHESTRATOR |
| 2026-12-22 | G4: 8 November call events generated from QC'd records | VS-L2-ORCHESTRATOR |
| 2026-12-22 | G7: 16 Dec `.txt` rendered from existing JSON | VS-L2-ORCHESTRATOR |
| 2026-12-22 | G5: acoustic diarization for 20 + 21 Dec after three rejected attempts | VS-L2-ORCHESTRATOR |
| 2026-12-22 | `CALLS_MAIN_FINDINGS_2026-12-22.md` + `00_CALLS_READ_FIRST.md` created | VS-L2-ORCHESTRATOR |
| 2026-12-22 | G6 corrected — my "missing 006 event" claim was wrong | VS-L2-ORCHESTRATOR |
| 2026-12-22 | G8/G9 recorded as open; source integrity verified 130/130 | VS-L2-ORCHESTRATOR |
