# Transcript Source — Canonical Resolution (24 Dec 2026)

**Decision owner:** Srujan (principal R&D owner). **Recorded by:** L2.
**Scope:** the four `*.md` transcript files in `00_governance/CURRENT_PROTOCOLS_2026-12-23/`.

## What the four files actually are

They are not four equal sources. Two are the corpus; two are superseded status indexes.

| File | Size | Lines | Role | Status |
|---|---|---|---|---|
| `SOURCE_RAW_CALL_TRANSCRIPTS_26_RECORDS.md` | 367,839 B | 4,090 | **VERBATIM canonical** — 26 records, bodies copied byte-for-byte from source transcripts | Canonical, unmodified |
| `SOURCE_RAW_REFINED_CALL_TRANSCRIPTS_26_RECORDS.md` | 139,137 B | 960 | **DERIVED canonical reading layer** — same 26 records and numbering, structured clarity, never replaces verbatim | Canonical, unmodified |
| `RAW_CALL_TRANSCRIPTS.md` | 3,077 B | 58 | 23 Dec status/index + preservation contract; all bodies marked PENDING | **Superseded as status** |
| `RAW_REFINED_CALL_TRANSCRIPTS.md` | 4,299 B | 56 | 23 Dec status/index; all 26+ marked NOT VERIFIED | **Superseded as status** |

The two 23 Dec indexes were written before the 26-record compilation (22 Dec). Their "PENDING / NOT VERIFIED" lines are stale and must not be used to judge the corpus.

## Verification result — 26/26

Record bodies were extracted between the `<<<BEGIN_VERBATIM record=N>>>` / `<<<END_VERBATIM record=N>>>` markers and hashed.

- **26 of 26** bodies match their claimed source sha256, including the documented newline exception for records 10, 14, 19 and 20.
- Record 17 (11 Dec meeting) has two hashes in its header: the `.txt` source (`9a7015bd…`, matches the body) and the authoritative original DOCX (`ad47b147…`, not inlined). The first parse flagged 17 because it read the DOCX hash; the body is correct.
- No record body was edited to produce this file.

## The 44-byte difference — resolved, no edit made

The refined copy in this pack points record 14 to:

`meetings_vinay/dec9_meeting_transcript.md` — **does not exist**.

The byte-identical copy in `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS_26_RECORDS.md` points record 14 to:

`02_memory/sources/transcripts/provided/2026-12-09/sync_setup_evals_bank_transcript.md` — **exists, 58,627 B**.

The vault pointer is correct. This file records the resolution rather than rewriting either 26-record file, so the vault mirror stays byte-identical.

## Standing rule for this corpus

1. Raw is immutable. The verbatim file is the source of record; the refined file is a derived reading layer and never replaces it.
2. One canonical copy per layer. Mirrors must be byte-identical, or marked as derived with a date.
3. No appending to the two superseded indexes. Corrections go to dated addenda such as this file.
4. A record is verified only when its body hash equals the source hash. "Present" is not "verified".