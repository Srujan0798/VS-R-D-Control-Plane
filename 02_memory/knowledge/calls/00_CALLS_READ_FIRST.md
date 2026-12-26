# 00 — CALLS: READ THIS FIRST

**Purpose:** one entry point for every agent (L1 leads, L0s, workers) that needs the Vault Stack
call record. Read this file, then follow the pointers. Do not hunt through the tree.

Generated 2026-12-22 by VS-L2-ORCHESTRATOR.

---

## Read in this order

| # | File | What it gives you |
|---|---|---|
| 1 | `02_memory/knowledge/calls/CALLS_MAIN_FINDINGS_2026-12-22.md` | **Start here.** All 26 call records: what each call was about, main asks, decisions, commitments, open questions, file pointers. |
| 2 | `02_memory/sources/transcripts/_canonical/CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` | The full map: 24 recordings, 24 transcripts, every derived output, and the gap register. |
| 3 | `02_memory/events/` | The canonical event log. Call events are named `YYYY-MM-DD_call_<who>_<HHMM>.json`. |
| 4 | `02_memory/sources/transcripts/_canonical/` | Canonical transcript text for every call (24 `.txt`), plus `_canonical/segments/` for the 5 timestamped segment files. |
| 5 | `02_memory/knowledge/calls/*.checked.json` | QC'd quote records with timestamps — the best evidence layer for the Nov–Dec 09 calls. |

Raw audio: `02_memory/sources/recordings/<date>/` (Dec 08–21) and
`_originals_received_2026-12-03/Vinay/` (Nov 04–Dec 07).
`_quarantine/` holds byte-identical duplicates only — ignore it.

---

## Hard rules when you use this material

1. **Attribution is not measurement.** No machine transcript in this archive has speaker
   diarization except the 20 Dec and 21 Dec calls. Everywhere else, "Vinay said / Srujan said"
   is an analyst inference from turn logic and content. Quote it as such.

2. **The two diarized calls have their own limits.** For 20/21 Dec an acoustic diarization exists
   (`02_memory/sources/recordings/<date>/*_diarized.json`). Read its `reliability`,
   `name_mapping` and `known_limitation` blocks before using any label. Turns shorter than the
   analysis window are flagged `short_turn_unreliable: true` and must not be treated as
   attribution. `MIXED` means the two assignment signals disagreed.

3. **Never modify a source.** Audio, transcripts and segments are immutable. Derived work goes in
   a new file. Copy-only sync into `_canonical/` is allowed; moving originals is not.

4. **Call events must validate.** Schema: `03_call_ingestion/normalized_call_event.schema.json`
   (`additionalProperties: false`, fixed type/project/routing enums). Validate with `jsonschema`
   before writing. Reference implementation: `02_memory/events/2026-12-20_call_vinay_2004.json`.
   Known drift: `2026-12-09_meeting_vinay_006.json` predates the schema and does not validate —
   it is preserved as history, do not "fix" it by rewriting.

5. **No accuracy claims from calls.** Spoken percentages on calls (e.g. the 20 Dec "90 percent")
   have no corpus, denominator or metric and are never an accepted figure.

6. **No external sends.** Nothing in this archive may be sent to Vinay, Nilesh or Harshal by an
   agent. Owner-only.

---

## Adding a new call

Follow `03_call_ingestion/CALL_INGESTION_PROTOCOL.md`. Minimum set:

1. Preserve the audio under `02_memory/sources/recordings/<date>/` (never overwrite).
2. Transcribe with `02_memory/sources/recordings/transcribe_pending_calls.py` (local, offline).
3. Optionally diarize with `02_memory/sources/recordings/diarize_calls.py` — it refuses to name
   speakers when its anchors contradict, and always writes a new `*_diarized.*` file.
4. Write a schema-valid event in `02_memory/events/`.
5. Copy the transcript into `_canonical/` (copy-only).
6. Re-run `02_memory/knowledge/calls/build_main_findings.py` to refresh the findings file.

---

## Current state (2026-12-22)

- 24 recordings, 24 transcripts, 100% coverage. Newest recording: **2026-12-21 16:29**.
  There is no 22 Dec recording.
- 26 call/meeting records in the findings file (24 with audio, 2 transcript-only meetings).
- Gaps G1–G7 from the index: **G1, G2, G3, G4, G6, G7 closed. G5 partially closed** — acoustic
  diarization now exists for 20 and 21 Dec, with documented limits; the other 22 recordings still
  have no diarization.
