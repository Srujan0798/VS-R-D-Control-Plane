# RAW CALL TRANSCRIPTS — every Srujan ↔ Vinay / Nilesh call, verbatim

Compiled 2026-12-22 by a documentation worker in the Vault Stack R&D control plane, for Srujan.

**Scope authority:** `02_memory/sources/transcripts/_canonical/CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` — 24 audio calls (22 with Vinay, 2 with Nilesh) plus 2 transcript-only meetings = **26 records**. Every transcript below was copied byte-for-byte from the canonical transcript layer. No source file was modified, moved, renamed or deleted in producing this file.

---

## How to read this file

1. **26 numbered sections, chronological by call date and time (IST).** Sections 14 and 17 are the two transcript-only meetings; neither source states a start time, so each header states the basis on which it was placed.
2. **Section numbers 1–26 are this file's chronological numbering.** The index's own numbering covers audio calls only (1–24), so it is carried in each header as **Index call #**. The two meetings have no index number.
3. **Bodies are verbatim.** Nothing was corrected, tidied, re-punctuated, summarised, re-labelled or "ASR-fixed". Transcription errors are preserved exactly as transcribed, including lower-case runs, missing punctuation and mis-heard words. If a transcript reads "cma and db", it reads "cma and db" here.
4. **Each body sits between two marker lines**, `<<<BEGIN_VERBATIM record=NN>>>` and `<<<END_VERBATIM record=NN>>>`. The bytes between those markers are the source file's bytes, with no added indentation, quoting or fence. To extract record NN, take everything after the newline that ends the BEGIN marker line up to the start of the END marker line.
5. **One documented exception to pure byte-identity:** 4 of the 26 source files end without a trailing newline (records 10, 14, 19 and 20). For those, exactly one newline was appended after the body so the END marker sits on its own line. Nothing else was added or removed, and each of those headers says so. Verification strips that single separator byte before hashing.
6. **Headers are metadata about the source, not part of the transcript.** Duration and transcription tool are reported only where the source file itself states them; where it does not, the header says so rather than filling the gap from another file.
7. **20 Dec and 21 Dec:** the body below is the canonical (undiarized) transcript. The acoustic diarization for those two calls is referenced by path only and is deliberately not inlined as raw text.
8. **Speaker attribution is inference everywhere except 20 Dec and 21 Dec.** Only those two calls have acoustic diarization; for the other 22 recordings, and for both meetings, any speaker named in derived records was inferred from content, not measured.
9. **Reading the bodies as Markdown:** some sources are themselves Markdown or contain Markdown-looking lines (for example the 9 Dec meeting transcript). They are reproduced raw, so they will render unevenly. The markers and the file, not the rendering, are authoritative.

---

## Manifest — 26 records, chronological

Full 64-character sha256 values are in each section header; this table carries the first 16 characters.

| # | Date / time (IST) | Counterparty | Duration (only if the source states it) | Audio | Source transcript copied | sha256 (first 16) | Index call # |
|---|---|---|---|---|---|---|---|
| 1 | 2026-11-04 21:07 IST | Vinay Gahlot | not stated | `_originals_received_2026-12-03/Vinay/Vinay Gahlot(00917976828201)_20261104210731.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261104210731.txt` | `04af3d5a2ee05be9` | 1 |
| 2 | 2026-11-04 22:08 IST | Vinay Gahlot | not stated | `_originals_received_2026-12-03/Vinay/Vinay Gahlot(00917976828201)_20261104220816.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261104220816.txt` | `074611d1d2f1d7cd` | 2 |
| 3 | 2026-11-11 23:06 IST | Vinay Gahlot | not stated | `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261111230655.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261111230655.txt` | `2efb59778b59f297` | 3 |
| 4 | 2026-11-13 16:15 IST | Vinay Gahlot | not stated | `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261113161500.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261113161500.txt` | `10b4926f23c9c322` | 4 |
| 5 | 2026-11-14 18:47 IST | Vinay Gahlot | not stated | `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261114184726.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261114184726.txt` | `15e81ef66f26fbfb` | 5 |
| 6 | 2026-11-17 07:26 IST | Vinay Gahlot | not stated | `_originals_received_2026-12-03/Vinay/17-11-2026 07.26.m4a` | `02_memory/sources/transcripts/_canonical/17-11-2026_07.26.txt` | `def2b74950f605fe` | 6 |
| 7 | 2026-11-17 07:43 IST | Vinay Gahlot | not stated | `_originals_received_2026-12-03/Vinay/17-11-2026 07.43.m4a` | `02_memory/sources/transcripts/_canonical/17-11-2026_07.43.txt` | `8f46f8b2f4ed5f9c` | 7 |
| 8 | 2026-11-28 23:05 IST | Vinay Gahlot | not stated | `_originals_received_2026-12-03/Vinay/Vinay Gahlot(00917976828201)_20261128230507.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261128230507.txt` | `a73a4915518e4d50` | 8 |
| 9 | 2026-11-29 15:34 IST | Vinay Gahlot | not stated | `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261129153435.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261129153435.txt` | `68aea96fdbe0c4e3` | 9 |
| 10 | 2026-12-04 13:47 IST | Vinay Gahlot | not stated | `_originals_received_2026-12-03/Vinay/Vinay Gahlot(00917976828201)_20261204134750.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_20261204134750.txt` | `6bd48d4c3c413f01` | 10 |
| 11 | 2026-12-07 12:25 IST | Vinay Gahlot | not stated | `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261207122532.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261207122532.txt` | `e2df4eb4fa7412a9` | 11 |
| 12 | 2026-12-08 14:03 IST | Vinay Gahlot | 358.632 s | `02_memory/sources/recordings/2026-12-08/Vinay Gahlot(00917976828201)_20261208140339.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261208140339.txt` | `de3f9a2e90fcdb54` | 12 |
| 13 | 2026-12-09 14:07 IST | Vinay Gahlot | 1584.072 s | `02_memory/sources/recordings/2026-12-09/Vinay Gahlot(07976828201)_20261209140740.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261209140740.txt` | `7b04bb9edaa92dc0` | 13 |
| 14 | 2026-12-09, start time not stated in the source | Vinay Gahlot | 73 mins (source header) | no local audio | `meetings_vinay/dec9_meeting_transcript.md` | `d7c872b5bdd84d88` | — (meeting) |
| 15 | 2026-12-10 16:55 IST | Vinay Gahlot | 64.368 s | `02_memory/sources/recordings/2026-12-10/Vinay Gahlot(00917976828201)_20261210165507.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261210165507.txt` | `4548cc9959ee1017` | 14 |
| 16 | 2026-12-10 16:59 IST | Vinay Gahlot | 497.928 s | `02_memory/sources/recordings/2026-12-10/Vinay Gahlot(07976828201)_20261210165932.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261210165932.txt` | `cd4d652206194f36` | 15 |
| 17 | 2026-12-11, start time not stated in the source | Vinay Gahlot | 57 mins (source header) | no local audio | `02_memory/sources/transcripts/provided/2026-12-11/Dec 11 meeting.txt` | `9a7015bd73c5fa63` | — (meeting) |
| 18 | 2026-12-12 18:27 IST | Vinay Gahlot | not stated | `02_memory/sources/recordings/2026-12-12/call_2026-12-12_1827.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261212182753.txt` | `bc39a875b90f38c9` | 16 |
| 19 | 2026-12-14 11:47 IST | Vinay Gahlot | not stated | `02_memory/sources/recordings/2026-12-14/Vinay Gahlot(00917976828201)_20261214114756.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261214114756.txt` | `b5c2c599b4f8e674` | 17 |
| 20 | 2026-12-14 12:52 IST | Nilesh | not stated | `02_memory/sources/recordings/2026-12-14/Nilesh(08290290059)_20261214125211.mp3` | `02_memory/sources/transcripts/_canonical/Nilesh_08290290059__20261214125211.txt` | `0ee7c38e4d6161aa` | 18 |
| 21 | 2026-12-15 22:14 IST | Vinay Gahlot | not stated | `02_memory/sources/recordings/2026-12-15/Vinay Gahlot(07976828201)_20261215221425.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261215221425.txt` | `acd82057e82acb4b` | 19 |
| 22 | 2026-12-16 13:28 IST | Vinay Gahlot | 133.0 s | `02_memory/sources/recordings/2026-12-16/Vinay_Gahlot_20261216_132842.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_20261216_132842.txt` | `5c93902496a0d27e` | 20 |
| 23 | 2026-12-17 11:35 IST | Vinay Gahlot | 240.6 s | `02_memory/sources/recordings/2026-12-17/Vinay Gahlot(00917976828201)_20261217113553.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261217113553.txt` | `e7fe3b9d9ebb0a31` | 21 |
| 24 | 2026-12-17 17:53 IST | Nilesh | 182.424 s | `02_memory/sources/recordings/2026-12-17/Nilesh(00918290290059)_20261217175322.mp3` | `02_memory/sources/transcripts/_canonical/Nilesh_00918290290059__20261217175322.txt` | `c0764ce28344a74a` | 22 |
| 25 | 2026-12-20 20:04 IST | Vinay Gahlot | 591.2 s | `02_memory/sources/recordings/2026-12-20/Vinay Gahlot(00917976828201)_20261220200429.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261220200429.txt` | `f4ee1f39b33b8a5b` | 23 |
| 26 | 2026-12-21 16:29 IST | Vinay Gahlot | 375.6 s | `02_memory/sources/recordings/2026-12-21/Vinay Gahlot(07976828201)_20261221162900.mp3` | `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261221162900.txt` | `68bdcf37c80b7e5c` | 24 |

---

## Integrity statement

All counts below were produced by walking the filesystem, not recalled from the index.

**Record coverage**

- 26 records = 24 audio calls + 2 transcript-only meetings. 22 calls with Vinay, 2 with Nilesh (2026-12-14 12:52 and 2026-12-17 17:53).
- 24 canonical `.txt` transcripts exist in `02_memory/sources/transcripts/_canonical/`. All 24 were used, one per audio call. **24 of 24 located; 0 records could not be sourced.**
- The 2 transcript-only meetings were sourced from `meetings_vinay/dec9_meeting_transcript.md` (record 14) and `02_memory/sources/transcripts/provided/2026-12-11/Dec 11 meeting.txt` (record 17). Neither has local audio.
- Total source bytes copied into this file: **306,658 bytes** across the 26 bodies.

**Audio coverage**

- 24 audio files, one per call, all located and hashed: 11 in `_originals_received_2026-12-03/Vinay/` (2026-11-04 to 2026-12-07) and 13 in `02_memory/sources/recordings/<date>/` (2026-12-08 to 2026-12-21).
- The 24 audio files have **24 distinct sha256 values**, so no two of the 24 are the same recording.
- 21 further audio files exist in quarantine directories — 12 under `02_memory/sources/recordings/_quarantine/` and 9 under `02_memory/sources/downloads_migration_quarantine/`. All 21 were hashed and every one is byte-identical to one of the 24, so they are duplicates, not additional calls. (The index's "9 files" for `recordings/_quarantine` matches only its `2026-12-10-R2-duplicates/` subdirectory; the walk found 12 files in that directory tree in total.)
- No audio file exists for 2026-12-11 or 2026-12-09's setup meeting, consistent with the index.

**Other transcript layers inspected, not inlined**

- `02_memory/sources/transcripts/_canonical/segments/` — 5 timestamped segment JSON files.
- `02_memory/sources/transcripts/local_whisper/` — 30 files (15 `.txt` + 15 `.json`).
- `02_memory/sources/transcripts/provided/` — 16 files, of which `2026-12-11/Dec 11 meeting.txt` is record 17.
- `02_memory/sources/recordings/<date>/*_transcript.txt` — 8 transcripts stored beside their audio. All 8 were compared with `cmp` against their canonical copies and all 8 are byte-identical.

**Verification performed on this file**

- Every body was re-extracted from this file, between its markers, and hashed. Result: **26 of 26 re-extracted bodies match their source sha256** (22 exactly; 4 after stripping the single appended separator newline described in "How to read" item 5 — records 10, 14, 19 and 20).
- Every source transcript hash was recorded before this file was written and re-checked afterwards: **26 of 26 unchanged**.
- All 24 audio files were hashed before and after: **24 of 24 unchanged**.
- No source, transcript, event or audio file was modified, moved, renamed or deleted. `raw.md`, `raw_refined.md`, `raw_v1_backup_2026-12-10.md` and `raw_refined_v1_backup_2026-12-10.md` were not touched.

---

## Exclusions and material deliberately not included

**Excluded on the third-party-interview rule: nothing.** Every audio file in this control plane was enumerated and hashed, and all 24 distinct recordings are Srujan–Vinay or Srujan–Nilesh calls. No recording or transcript of Vinay interviewing a third party (a candidate or interviewee) was found inside this control plane, so nothing was excluded on that ground. Two related items were checked and kept in scope:

- Record 5 (2026-11-14 18:47) discusses an interview Srujan had with a third party. The recording is the Srujan–Vinay call in which Srujan reports on it; Vinay is not interviewing anyone, so the record is in scope.
- Record 17 (11 Dec meeting) contains Vinay saying he took "four or five interviews from their team" and offered to share them. Those interview transcripts are not present in this control plane; they sit in the P05 project workspace outside it. The meeting record itself is a Srujan–Vinay discussion and is in scope.

**Present in the control plane but outside the 26-record index scope, so not included here:**

- `02_memory/sources/transcripts/provided/2026-12-07_1225_unrecorded_16min_srujan_account.txt` — an owner-written account of an unrecorded 16-minute segment; not a recording and not an index record.
- `02_memory/sources/transcripts/provided/2026-12-08_vinay_original_pdf_feedback.txt` and its `.meta.json` — owner-supplied feedback text, not a call transcript.
- `02_memory/sources/transcripts/provided/2026-12-10-R2/*.txt` — 5 de-timestamped renders of calls that are already covered by records 1, 6, 7, 9 and 15.
- `02_memory/sources/transcripts/provided/*.transcribe-free.json` — 3 JSON transcripts of calls already covered by records 6, 7 and 9.
- The 21 duplicate quarantined audio files listed above.
- Segment JSON, whisper JSON, Fathom summary and the 11 Dec `.docx` original — all referenced by path in the relevant headers, none inlined.

---

## Record 01 — 2026-11-04 21:07 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-11-04 21:07 IST
- **Duration:** not stated in the source (last timestamp present in the source body: `01:25.68`)
- **Audio:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(00917976828201)_20261104210731.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261104210731.txt`
- **Source sha256 (verified by me):** `04af3d5a2ee05be9cb300f6dc51c2a1ccbdc2001c2158e811c932cf2e4e33305`
- **Source size:** 1,248 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-11-04_call_vinay_2107.json`
- **Index call #:** 1 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=01>>>
# Vinay Gahlot(00917976828201)_20261104210731.mp3  sha256=6b3e3cb11e57bd75b7b0ae365c58209c9674308c190df50caa7af9864d809d03  model=mlx-community/whisper-large-v3-turbo  lang=en
[00:00.00] I saw this was really good only two things first is I think on slide number seven where
[00:07.00] we put benchmarks of all the
[00:13.00] slide seven yeah where we put all the benchmarks of open OCR that we calculated yes so both
[00:24.00] so both then is still not in the list
[00:28.80] i'm able to yeah both and both and is not in the list like five six seven okay seven
[00:36.00] uh yes yes i am able to see so both then is still not on the list okay i'll add it and
[00:42.96] no no i said no it is not the final i just uh due to just see
[00:47.20] okay so just add both in here and one more thing in the last slide now we just mentioned like
[00:55.66] what's stopping from the 1.2 why are we just aiming for server we should mention that uh
[01:01.72] what's stopping from the next leap and what accuracy we want to achieve maybe
[01:06.10] mention that better accuracy than server okay yes
[01:09.92] So what's the plan for having better accuracy than server and then add like that.
[01:21.68] Just make those two changes and send.
[01:25.68] Cool.
<<<END_VERBATIM record=01>>>

---

## Record 02 — 2026-11-04 22:08 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-11-04 22:08 IST
- **Duration:** not stated in the source (last timestamp present in the source body: `04:04.26`)
- **Audio:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(00917976828201)_20261104220816.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261104220816.txt`
- **Source sha256 (verified by me):** `074611d1d2f1d7cda6693ad5cf35c05050011c28d6576e3b53a1b4f4811c4164`
- **Source size:** 3,684 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-11-04_call_vinay_2208.json`
- **Index call #:** 2 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=02>>>
# Vinay Gahlot(00917976828201)_20261104220816.mp3  sha256=8da8cbdb765ebb5a5c2c5a26320e6a9da77baead9bfe8373a1f95490cc49576d  model=mlx-community/whisper-large-v3-turbo  lang=en
[00:00.00] Hello.
[00:01.00] Hi, nice.
[00:02.00] Rojan, very good slides.
[00:04.00] Only two questions I have in these slides.
[00:08.00] There is a slide in which…just a second…you have mentioned…knowing when to ask a human.
[00:17.00] What is this?
[00:19.00] Which slide?
[00:21.00] There is a slide after the benchmarks knowing when to ask a human.
[00:26.00] Can you say number?
[00:29.00] The number slide number is in top left slide number 11 slide number 11
[00:37.50] it is something like like mostly we will be asking a normal based on these
[00:46.24] validators but this is something like when we should ask if some rating is
[00:50.76] some accuracy is very less it will be flagged for a human to review it in such
[00:56.32] But man, like the message is not coming.
[00:58.94] Make it simple.
[01:00.52] Make it simple.
[01:04.56] I am not able to get what it's conveying.
[01:07.80] The heading should convey the whole message from the slide what you want to convey.
[01:12.24] Okay.
[01:13.54] And one more slide.
[01:15.04] Second, that is in the live demo, real examples.
[01:22.40] Live demo.
[01:23.16] So, it feels like the whole output is not there.
[01:29.40] Okay.
[01:30.40] If you see, so we put it in appendix, put one appendix, one page and one output, one
[01:40.54] page, one output, kind of two, three pages you can put.
[01:45.02] Okay.
[01:46.02] We have time like time till 1230 but I mentioned you 10 because I want to ensure we don't so not
[01:55.80] 1230 1159 and I'm just waiting to board a train in next 10 minutes I'll board a train now this
[02:02.52] quarter from a flight and in the train I'll send it I have email and everything is ready I just
[02:08.82] need to attach it so just add like make these singles yeah and we'll do that okay so that
[02:16.80] particular slide and put an appendix there and in appendix maybe we can put there in the
[02:24.30] in which slide we can put that the samples don't put it in appendix keep it here only
[02:32.36] make 2-3 slides
[02:33.66] don't put it in appendix
[02:35.28] like 10, 11, 12
[02:36.54] actual samples
[02:38.10] one page
[02:38.70] only one slide
[02:39.44] and one output
[02:40.00] that's it
[02:40.72] and how to show
[02:44.02] in that like
[02:44.80] one question is
[02:45.66] take this output
[02:48.10] how we can prove
[02:50.30] that it's coming
[02:51.04] from our engine
[02:52.20] that we can't
[02:56.12] show them live
[02:56.88] no
[02:57.14] but anything
[02:59.92] in the code
[03:00.60] side of things
[03:01.40] how we have done
[03:02.16] in our screen if we can take a screenshot if no no no that can't be possible because it's just
[03:08.32] the output after giving to our model it's just the output which is pasted here that's all
[03:13.44] so okay so maybe just take a screenshot type of thing like so from wherever no no it runs in the
[03:20.16] back background no we can't okay okay so okay no worries yeah take sample outputs and uh just put
[03:28.56] as it like make it look realistic even whatever file and anything you're getting just take a
[03:36.56] screenshot from there or it looks like it should be taken from some program or something it should
[03:42.32] not like some thing we just copied from anywhere okay you are saying about this live demo 10s
[03:50.96] yeah so you might have already done that now there might be some lot of files okay
[03:58.56] So just these two things and we can let it.
[04:02.06] Yeah.
[04:02.76] Cool.
[04:04.26] Thank you.
<<<END_VERBATIM record=02>>>

---

## Record 03 — 2026-11-11 23:06 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-11-11 23:06 IST
- **Duration:** not stated in the source (last timestamp present in the source body: `06:25.14`)
- **Audio:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261111230655.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261111230655.txt`
- **Source sha256 (verified by me):** `2efb59778b59f297d6db60a81714deb25c7c92984541c6b06d05017aaa601cb3`
- **Source size:** 4,597 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-11-11_call_vinay_2306.json`
- **Index call #:** 3 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=03>>>
# Vinay Gahlot(07976828201)_20261111230655.mp3  sha256=7ea2cfb53d44cde4a2828bb36d7d1c34bd56f1de94d56e7d51e01d1636b5f72a  model=mlx-community/whisper-large-v3-turbo  lang=en
[00:00.00] Hello Vinay. How are you man? I'm fine man.
[00:06.00] What are you doing man? I'm doing well.
[00:10.00] Yes man, work work, nothing.
[00:14.00] Okay.
[00:18.00] You tell man like what I asked, like we didn't, I wanted to connect on that day but it was like,
[00:24.00] I think we need to choose some other model.
[00:33.00] Like we can take some license.
[00:36.00] Something like I will send you that.
[00:39.00] There is option like we can use it.
[00:42.00] No, no, but why to take your license like to make our own.
[00:46.00] We need to use open source and then build it on top of it.
[00:54.00] I have seen both options. I have seen 2-3 other models. So it will be more time. It will take more time again. So for this using both them we can take some license or something. There is an option which we can use it in the same way. If not we can also use other models. I have seen those.
[01:17.00] Okay, but man like we need to, more than we need to discard.
[01:28.00] Because, like that license will always hurt us in terms of when we want to commercialize
[01:44.00] that we can't directly commercialize we are like we can use then quen now
[01:57.60] yeah then use quen paddle or some new like there's data obviously what's the new data
[02:04.88] and add them to turn off or something.
[02:07.92] Surya is also there.
[02:17.68] So look for those models and then when you can see some scratch.
[02:22.96] So, I think what we developed as sensors on top of those things, I think these are in
[02:37.92] the right direction.
[02:38.92] Only we need to change the model.
[02:44.92] And maybe in the base model, if we can find something decent, which has some indic, I would say this tokenizer.
[02:59.08] Indic tokenizers.
[03:04.60] Hello.
[03:06.52] So we need to choose a model which have already some indic or tokenizer or we need to add indic tokenizers to some.
[03:14.44] and then make or model.
[03:17.40] Okay.
[03:23.96] So,
[03:25.74] I think
[03:27.92] there will be some more work to you on.
[03:32.78] But,
[03:34.58] need to do it.
[03:36.38] So, how is your
[03:38.14] schedule and all look like?
[03:40.60] When are your exams?
[03:41.96] Schedule, I will be having this
[03:43.88] last 10 days this month's last 10 days okay so you have another like 10 days
[03:53.00] pullman so yeah for the next three four days let's try to pull things
[03:59.48] and yeah once your exams are over let's start building some like with this
[04:07.88] So apart from OCR, I would like you to put your hand in some agent or some other projects as well.
[04:17.88] Right.
[04:18.88] Yeah.
[04:19.88] So we'll start working on them.
[04:25.88] And in this OCR thing, I'll identify the right people.
[04:31.88] I think after work, now I get a bit clarity on what type of people we need to bring in for these kind of specific jobs.
[04:43.64] So, we'll bring two, three people in, let's aim for the winter internship.
[04:50.74] If you have, like if you know someone from your college or something, I think that should be great.
[04:57.08] From here people...
[04:58.68] If you don't know it's fine.
[04:59.46] no no no i think i don't know no one is familiar with this type of training
[05:05.06] no it will take long process in my friends i think no one is there because it is fourth year
[05:10.98] now everyone are preparing for uh placements yeah yeah so not a new so man just think for like do
[05:22.10] can you give me a report by tomorrow morning like about what we discussed regarding whatever models
[05:28.42] are the best options when we start building on that can you share that i'm not clear like what
[05:34.10] report are you asking uh which model like so if we discard both then which model we need to
[05:41.30] maybe one two three you are saying like uh like we are competitors of those no so we can't use
[05:46.42] the competitors model again yeah because this is more of a licensed model it's not open with
[05:52.66] it's for something like uh like selling or commercializing or in the future it won't be
[05:57.62] helpful yeah so if we are putting efforts then at least we should be able to commercialize that
[06:03.22] right we are not able to do that no point doing that
[06:08.18] so last like when i pay me something how will i do if i don't commercialize anything
[06:18.18] so yeah so by morning give me some let's share me some ideas what can be done then go
[06:25.14] okay
<<<END_VERBATIM record=03>>>

---

## Record 04 — 2026-11-13 16:15 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-11-13 16:15 IST
- **Duration:** not stated in the source (last timestamp present in the source body: `40:46.06`)
- **Audio:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261113161500.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261113161500.txt`
- **Source sha256 (verified by me):** `10b4926f23c9c322bd0732890c84c17e0d08abc1294da7b967f094710bf4f56e`
- **Source size:** 34,142 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-11-13_call_vinay_1615.json`
- **Index call #:** 4 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=04>>>
# Vinay Gahlot(07976828201)_20261113161500.mp3  sha256=ed4e8a751afb70899c9f869a4f54b7a35a8d3cb741e618739c05e8672a9183ae  model=mlx-community/whisper-large-v3-turbo  lang=en
[00:00.00] You invited me like 5 questions in the morning, yes?
[00:04.16] Ah, yes, yes.
[00:06.68] So the language you used is like,
[00:10.02] you are interns, you are 2 lakh PJs.
[00:13.30] So do you don't consider yourself a part of Wallstuck?
[00:16.18] Yeah.
[00:19.52] These questions are from AI, not from me, man.
[00:24.28] So what's that you need to take care, man?
[00:26.62] This is not AI, like...
[00:29.08] I got it, I got it.
[00:30.38] Talking to me.
[00:32.70] Because you are having that, like I am not having any relation with, yeah, I am having relation with Sujan.
[00:39.50] So I expect Sujan to at least read what he is saying.
[00:45.48] Like that's why I have sent you the summarized of five questions.
[00:51.22] No, but so that's the part that we need to take care of.
[00:54.86] And again, that's the bottleneck in AI.
[00:56.58] AI has made the things easy but monitoring its cogrids has become the bottleneck.
[01:05.26] Yes, yes, some things are so weird like it can't even check those small ones.
[01:10.58] Yes, these are very small things like things are very very large cores and all.
[01:16.18] That's where the safety concern is there in AI.
[01:19.18] Okay.
[01:20.18] I am so busy that I am doing those.
[01:26.00] I have sent you directly without checking it.
[01:29.28] No I totally understand it man but these are very basic things you could click on.
[01:36.42] I was like man why Slyojan is sparing me like your 2 lakh pages, your interns.
[01:43.18] So yeah man take care of these things.
[01:50.18] Not that agents will rule the world.
[01:55.18] Okay so you first mentioned that I will answer each.
[02:02.18] So maybe if you are you recording it?
[02:06.18] Yes yes I am recording it.
[02:08.18] How do you record it?
[02:10.18] I'm recording call recording. Okay then you put the call recording into your agent. It will give
[02:19.06] the transcript. Okay so first is hackathon data set. So we have our own terms like we can use it
[02:28.18] for testing or for publishing score like it was fully prepared by us so it's license is also with
[02:34.50] Okay.
[02:35.50] Yeah, so that's what part then second part is yeah so like second also answers that yeah
[02:46.74] we can use it.
[02:50.80] So which languages do they have type types or only images?
[02:54.88] These data sets are mainly PDFs.
[02:58.74] Okay.
[02:59.74] yeah and like if you want the type text we discuss i think with you only know that we
[03:11.42] can do via wikipedia ah yes yes noto format yeah noto format from the wikipedia yeah
[03:22.46] So if you need that kind of text, you can use it from there.
[03:30.54] So clients refuse from Chinese models.
[03:35.22] Very good question here.
[03:40.22] Yes, companies will have issues in Chinese models.
[03:47.22] Preferably it would be good if we take one non-Chinese model as well if we are taking
[03:56.54] like mix of models.
[03:58.14] Maybe something by this France company Mistral.
[04:03.78] There are a lot of new labs in the US and these are creating multiple good models.
[04:09.98] Mr. Nest is very cheap and it is so affordable. It is an old company. It will work fine.
[04:18.98] Mr. Nest licenses are fully open source. Selvam is also built using Mr. Nest only.
[04:27.98] Or maybe we can use something from NVIDIA.
[04:30.98] NVIDIA also built a 3-lit build.
[04:33.98] Oh, man, life is a world.
[04:41.50] We can talk at length, but I'll skip from now.
[04:48.22] And the GPU box you mentioned, can you free up?
[04:52.62] Man, like it's an issue right now.
[04:54.80] 100 GB is very, very new.
[04:57.84] Okay, okay.
[04:58.84] Just for training that's up.
[05:00.58] So, you also need the full GPU?
[05:05.58] Not fully but I need something to work on.
[05:09.58] Like work on means I didn't get it?
[05:13.58] Like for training and for those test cases, all these.
[05:17.58] Any space.
[05:19.58] So, do you think like this 100 GB of space will be required for putting that data?
[05:26.58] Hmm, yes it will be full page. For now I don't need that much but totally for completing everything
[05:34.74] I need 100 GB. So for that like 2 lakh files I think it would not be more than like 30-40 GB.
[05:43.46] Okay but we are having many types of models to try you know that's why.
[05:50.10] If we can do one by one it takes less it won't take that much.
[05:53.38] Okay, so let me check man, but it's on the difficult side of things.
[06:00.26] I'm also like waiting for some payment to come at least so that we can have this environment.
[06:07.22] We are planning to like buy our own server and have a daily good space.
[06:12.58] So if you have like this requirement, maybe can you give details about like what you plan
[06:24.26] to do and like maybe training multiple models, give me two, three line write up. I'll check
[06:29.86] with our tech team, the CTO, my younger brother and then we can take a call.
[06:36.18] My younger brother, he has also told that let's buy a proper server.
[06:43.18] But man, let's see.
[06:46.18] Where are you buying the servers?
[06:50.18] We know like there are proper shop.
[06:53.18] We know vendors who can provide them.
[06:56.18] Okay, you are saying you are taking from the local or the network.
[06:59.18] Yes.
[07:00.18] So like my younger brother, he knows all these networking servers, he can build a private
[07:09.12] data center also.
[07:13.60] So this is in our priority list.
[07:15.22] So give us like a two, three line write up.
[07:18.42] Why?
[07:19.42] What do you want to intend to do?
[07:20.62] Let's see if we can make it.
[07:23.62] And labeling.
[07:26.12] So, yeah, labeling, can you give me a copy for labeling?
[07:32.52] What, how you want to get the labeling then?
[07:36.36] Labeling means, like for every language I think.
[07:43.48] Yeah.
[07:44.48] Like if it is clear for every language, it will be fine for test cases and improving
[07:50.84] the lore.
[07:52.84] Yeah, we will do that hard part, not an issue. Give me the SOP. I will operationalize it.
[08:01.84] That's on me. I will bring out people and I will talk to people and get these things in.
[08:09.84] But give me the SOP, give me the full picture like what exactly needs to be done and how.
[08:15.84] Yeah, give me samples also, maybe like a step by step process with some screenshot on a
[08:26.02] dog pile or maybe if you can record one small screen recording of like how to do that.
[08:35.94] So if I have those, I can then scale it.
[08:39.22] We can hire people for specific this task and then we can explain things.
[08:46.22] Okay.
[08:47.22] Clear?
[08:48.22] So, and you mentioned short within, you shared details about Maya plan also.
[09:02.22] Your core idea is that we have to switch it.
[09:05.22] We are rebuilding both in architecture and open parents.
[09:09.22] Yes.
[09:10.22] The dog layout, we read the script and picking the base by how well it's planned.
[09:16.22] It didn't hold up and we found some problem.
[09:19.22] It doesn't cover only broken PDF text in mode and then it's good.
[09:24.22] So, like, so essentially like what is the crux of that?
[09:30.22] So we are on the same page here.
[09:34.22] Like what I mentioned shared in the resource part to you that was also AI generated but
[09:41.90] I'll tell you like before sending that file to you I read every line.
[09:47.10] Okay okay.
[09:48.10] Same.
[09:49.10] So at least have that habit man.
[09:53.78] Okay man.
[09:54.78] One time I am so confused so I have sent you without reading.
[09:59.78] No no it's fine.
[10:01.78] but like so i'm asking you not to like maybe do that every time but make a system that you need
[10:10.02] to check this you need to check this that's also taking care okay okay okay so that's why i want to
[10:18.98] yeah so uh so you have already the access of that data set yeah um maybe what you can do is
[10:29.94] is you give me time till tonight let me ask my team that uh like how to add that because
[10:41.52] that will be that will again fill up our memory like we have like 30 40 gb only and if it's
[10:47.64] 30 40 gb then there will be issues so give us time till tonight for tomorrow and we'll
[10:58.58] set up all the data into the my system only so you are able to access the gpu properly
[11:06.10] are you able to now i'm getting i'm getting the access of gpu
[11:10.58] yeah no not an issue no not so yeah so the blocker from my side is the data yeah
[11:20.90] to give you a data so that you can easily use it. And from your side the
[11:28.50] action status I need the SOP for looping it. Cool. Also like if you have five 10 minutes
[11:36.90] I want to discuss few more things. Okay. So like you might be also reading lot of things happening
[11:46.66] in like the AI space, a lot of things for the phone. So what do you think like where people
[11:55.14] are going, what direction is working for people? I think nowadays you see even I'm not interested
[12:04.18] in applying this AI engineer because it became something like a normal job how previously people
[12:12.42] used to fight for this job so same thing happens here so yeah there is no trend on no you can hire
[12:20.34] cheaply these AI engineers but the main thing is we need if we want a person to like something
[12:29.70] become better he should become a strategist or he should become a distributor himself
[12:34.42] he should know the concept and he should know how to distribute like you if you see
[12:38.34] you're both balanced in the technical side and also the distribution side
[12:44.50] either that says so the mostly he should have the basics of understanding all the fundamentals
[12:50.74] if the fundamentals are clear the agentic worker side is where the elite people are focusing on
[12:59.06] like something like agentic workflows and managing things people are not doing just these
[13:08.34] something like fine tuning or normal prompt engineering or these people are mostly coming
[13:15.44] to this authentic workflow and this harness management and the reverse engineering they
[13:21.16] are coming to these main things.
[13:24.10] The flow is totally this side and if you see in the higher scale all these B2B applications
[13:32.72] and B2B services are also being gone.
[13:36.14] If you see YC, we can get almost the update where the future trend is going.
[13:41.10] You see all the YC lists, you can get the idea where the next future is going because
[13:46.90] what all we are doing now, these were already gave by YC 3-4 years back.
[13:54.20] Now they are trending.
[13:55.70] So we should focus, if you want to focus on the future, if you see the YC is
[14:01.58] I mean the voice is what we call them I see the statements are yeah these statements are
[14:11.24] keep changing I need to understand the threats of like where the things are going yeah like we can't
[14:17.90] directly focus on them just we could see a one year two year back voice use statement so they
[14:23.72] will be currently in the middle pseudo stage they'll be right they'll be in the pre stage
[14:29.72] of raising we can focus on them if we focus directly on the current list it will be so
[14:34.60] competition we can't directly have competition there so if we check one two years back
[14:39.92] yc list we can get an idea where we could shift like last summer or last winter like this summer
[14:48.92] and last winter we can see we can focus on those so man like one thing i am seeing that will be
[14:57.40] very important is the security part.
[14:59.94] Security part is the most important because
[15:01.68] everyone is using air, the security
[15:04.04] is being depleted.
[15:07.08] So,
[15:08.68] I am
[15:09.92] discussing all this man because
[15:11.34] I mentioned you know we are going to Singapore.
[15:14.04] Have I mentioned you?
[15:15.66] No, I think I haven't mentioned.
[15:17.58] Okay, so I forgot to mention you.
[15:19.82] So we got selected by GIF City
[15:21.52] and they are sponsoring
[15:23.16] like first for setting up a booth at Singapore FinTech Festival.
[15:28.16] You said you said a booth you want to you want to keep some two three like all this
[15:35.16] what we call focus.
[15:36.16] That's what you have said.
[15:40.16] I think you mentioned last time when you're going in flight or train.
[15:45.16] Yes.
[15:46.16] So I am thinking of like what we can pitch to the global clients there.
[15:53.16] If we are going there, what can we pitch there?
[15:59.16] So that's the question I had in mind.
[16:03.16] So we had some, like our team has already developed some due diligence apps and some kind of autonomous research.
[16:15.16] research apps. So the due diligence app is simple. You give us a checklist, you give us the rules by
[16:23.24] which you want to check and we will generate the full end-to-end report in a minute.
[16:28.84] That's really mostly a rule-based thing but it's very quite deterministic and we've made the rules
[16:34.12] quite holistic. So it was for the due diligence part. What the other part is autonomous research.
[16:40.44] let's see a private equity fund wants to research about the company
[16:47.72] so like if they just provide the details of the company the what will do autonomous research okay
[16:55.64] and autonomous research wants to see myro fish i think it's just so popular it's not even coming
[17:04.36] outside because it is so
[17:06.54] so dangerous
[17:08.62] like it is working so well
[17:10.44] even it is not booming outside
[17:12.34] check Mirofish
[17:13.88] can you just type it
[17:16.90] I'll type it, I'll send you Mirofish
[17:18.80] ok
[17:21.04] so
[17:21.96] we are collecting for
[17:24.08] doing due diligence
[17:25.54] companies are like doing
[17:27.96] like agentic research
[17:30.36] before investments
[17:31.50] and
[17:32.76] for creating that investment plan like we have so we are like in touch with our private equity
[17:40.96] guy and he gave us some points about 50 60 points to find out and from that we can help them creating
[17:49.96] ppts and all so that can have like a autonomous research thing completely on prem so completely
[17:59.76] So it's like, so our team has developed few search products.
[18:07.76] So we are working for a media company.
[18:12.76] The project is in the final stage.
[18:15.76] And here also we have built one search product.
[18:19.76] In search product, it's like it will not go to.
[18:22.76] So what we have done is use fire crawl and some other API, some other browsers.
[18:28.76] and from that we have made the search possible like without Google or anything like we can have we can run our own search
[18:35.76] okay so like if it's what I'm thinking like world is changing in such a way that man
[18:44.76] agents are doing most of the search part like Google search business like getting done yeah
[18:51.76] Like mostly the agents will also get the search from Google really man.
[18:58.76] No man, no no. So we can do that search without Google also.
[19:04.76] So we have already built that product, we have already worked out those things.
[19:10.76] And we have seen really decent results.
[19:13.76] So we integrated fire call with some other search api and another browser.
[19:19.76] some open source browsers and we are able to do that search part.
[19:26.76] Yeah, so in terms of agent and everything, like the whole, how the whole internet works
[19:34.08] man.
[19:35.08] You go on Google and you have to search, I need that, I need that.
[19:40.42] But today if you see the whole internet goes like you just type it on the agent and that's
[19:46.60] it.
[19:47.60] I think you should also see this Kimi like it's taking me another subscription so I have stopped
[19:54.64] this it's so complex and it's so good. On see Kimi if you try Kimi if you see how the architecture
[20:01.04] works you can understand how research is so good you can also ask them to once apply Kimi type of
[20:08.16] workflow and architecture if you keep the ultra mode or something it will be the upper mode if
[20:14.40] If you just ask it one research task, it will make a council of agents.
[20:18.78] It will be so good.
[20:21.16] You can see, I haven't seen it.
[20:23.38] I have used many areas, but I haven't seen such type of architecture in no AI platform.
[20:30.70] Kimi.
[20:31.36] Kimi.
[20:31.96] Kimi is wonderful.
[20:33.14] Even the model is wonderful, but this mode, this mode something like ultra or some beast.
[20:39.74] So, I'll tell you what happens in these modes, yeah.
[20:43.20] So,
[20:43.54] essentially this is a
[20:45.96] way of packaging things
[20:48.34] it's not something
[20:50.46] like they are doing
[20:51.72] differently there
[20:53.32] my good guess is
[20:56.18] they are providing
[20:58.16] more compute
[20:59.38] resources for that particular task
[21:02.28] and that's why
[21:03.66] it performs
[21:05.36] it goes more
[21:07.20] like what you have said
[21:09.76] it's something like where other
[21:11.70] AI agents do with their max modes but Kimi is something different you should once check it
[21:18.34] okay I have many like all these agents like they will provide more data and do some more research
[21:24.66] if you see charge gpt also updated a lot previously it's something even the update update it
[21:30.74] it feels like something just evolved or become big but it's not something like strategically
[21:35.38] it has evolved but i only see it in kimmy once see that kimmy mode sure i'll do that definitely
[21:43.78] in some time only so i want your perspective man like what in finance like you also did some stocks
[21:51.56] and all do you have do you have some ideas where like i'm seeing like a lot of companies in finance
[21:59.20] what they are doing
[22:01.50] on the
[22:03.04] like providing business
[22:05.34] their time to cash
[22:07.54] like if you say
[22:09.12] I have got 2-3
[22:11.24] new opportunities, people are mainly
[22:13.58] focusing on something like
[22:14.90] smart investing
[22:16.36] no man
[22:19.28] this is a
[22:20.70] maybe later we can think
[22:23.60] there
[22:24.04] but
[22:27.64] investing is one area
[22:32.54] where you definitely can be
[22:34.56] thought of but not now.
[22:36.88] Maybe down the line three months.
[22:38.98] Our current focus is mainly
[22:40.50] enterprise. But yeah, for
[22:42.54] some, like if we get some time
[22:44.34] and some things are sorted, we start
[22:46.70] getting revenue. We have good
[22:48.54] teams and welcome.
[22:50.40] We definitely will jump on some other
[22:52.64] big problem statements as well.
[22:54.12] but in terms of Pentec have you like while searching out jobs and all so have you seen
[23:07.16] like what Pentec companies are doing and all that is what I have said no I have got I have said
[23:12.06] previously I haven't selected for that GCC company no so from that I have gotten another opportunity
[23:20.16] like from college it's an inter-IT competition like you know you try it you know so inter-IT
[23:29.52] tech so i will send you that you can understand in which way they are seeing i have thought to
[23:34.80] participate in but the timeline is completed i haven't applied it applied like it is so good
[23:42.00] like they are asking to make an agent workflow such way that it gives like in which way to
[23:50.16] I mean invest all these in the PDF all those many things it is so good I thought
[23:56.22] to instantly in the applay but that deadline is completed okay I will send
[24:04.02] the PDF it is so good you can see in which way like it and like I have also
[24:09.30] seen some other FinTech projects many people are we are like trying to go this
[24:16.26] way like because that is what like it's something like how YC and NVIDIA
[24:22.62] then like they are not focusing on the models and they are not focusing like
[24:27.66] the starting phase and last phase they are focusing focusing on the middle phase
[24:32.40] something like selling the shovels in such way they are giving the service so
[24:37.64] that people like in the rat race they are giving the service for them and they
[24:44.54] are fighting themselves so in such way these companies GCC companies are doing because in
[24:49.86] the private equity and this FinTech if they just give the service and the means what is
[24:54.70] that namakam what we will call namakam belief like if you give some belief or trust like
[25:00.40] so in such way like everyone will trust and it it will be anyway evolved in the future
[25:06.94] so we will be permanent there in that stage we won't be in the rat race fighting or in
[25:11.70] way of giving or accepting it will be in something like shovel way so that everyone will use our
[25:17.54] product in such way i will send you i will send you that you will get clarity okay so man still
[25:28.34] in terms of mode what do you think what is it look in terms of mode of a company like
[25:34.98] like it's not a thing that other companies can easily copy.
[25:39.04] No, distribution is a mode, but in terms of technology, what do you think is a mode today?
[25:45.98] Ah, mode today is...
[25:49.98] Like if you can see, I think mode means...
[25:57.98] Like a new way of response that's all, we think new way of response or new way of output
[26:06.82] we can give that's all.
[26:08.38] Because everything, everyone are doing everything, they are just upgrading, upgrading, upgrading,
[26:13.22] but if you see how RLCD came out, like everyone are fighting on greater response, greater response,
[26:19.22] while this guy came with RLCD and gave this Jav, how he has intelligently seen that opportunity
[26:27.96] and he is, he just came, so he is not in the competition, but the person in the competition
[26:34.76] should use his RLCD model Jav.
[26:38.56] In such way, if you see like giving it in a new way, new opportunity, if you find some
[26:43.88] research papers and see the what we call that degraded or what we call it overhyped or what
[26:52.44] like what we call that name something which is underrated underrated technique or underrated
[27:00.44] like method if we use such type of things to get a new way of output it would abnormally
[27:06.68] give us an opportunity in this market so man i have so i told you know i worked at mit
[27:14.70] and their professors so their group really is a very interesting paper two days back
[27:19.92] so they have implemented a new kind of a rag method which is very very good at extracting
[27:29.14] the information from multiple sources and while doing rag it do rl oh okay okay yeah
[27:39.46] like he said like is it training on the like how a new type of data should be extracted or the what
[27:47.14] method it has done in this rag process so it's like uh updating the model weights or the
[27:56.02] while extracting. So it's doing those calculations while doing that.
[28:02.90] Because everyone is confusing like when they should be using rag. If it is a small or instant
[28:10.70] thing, they are using normal model and using rag. If it is a repetitive thing, they are
[28:15.46] using fine tuning. If it is a pseudo, I think this thing works a lot because both ways it
[28:20.68] will be improving simultaneously both rag and reinforcement learning
[28:28.68] final state fine tuning so like can you try to implement this paper like
[28:37.00] will not take much time if they have code and everything written okay if it's there i plan to
[28:44.92] integrate that in the due diligence part because then the due diligence we have some rag modules
[28:50.68] so we can replace that rag with the new way of rag and okay like i understand like how and
[28:58.36] how and where like why we should do it i mean i'm like because what model are we having to do it on
[29:05.88] because we need some base now to work on yeah yeah we have a full-fledged application ready
[29:11.80] for that already application application is like it won't bother me like i'm saying the model or
[29:17.80] the architect I mean the what we call the setup setup so you see the both the rag and
[29:24.60] this fine tuning on which and what we should do yeah we should have a model and then theme and
[29:32.92] so yeah these are rag models are like BM25 3 billion models and these are very small models
[29:38.84] yeah so that we will be able to easily set up it on my machine yeah so just go through that paper
[29:49.40] just read it okay maybe i would say like maybe we can for one two days uh we can like you stop
[29:58.68] fine-tuning work if you have like other work as well because i am thinking of like because
[30:04.52] we are making a big commitment of saying going to Singapore and spending a lot of time money
[30:08.68] and energy as well yeah so I want to get some good leads from there. So when we are talking to the
[30:17.08] companies even for fine tuning let's say we do some like fine tuning on the finance side of things
[30:25.72] and make things better do those kind of things and if we have those examples ready then we will
[30:33.24] be able to get a lot of international clients yes yes
[30:38.92] oh like i said it will be good yes it will be good like doing both uh
[30:44.20] rag i think uh rag there are some new things man i have seen two three videos or people are if you
[30:52.92] see this ibm and uh yeah ibm then that's also yeah that's also good one like ibm if you see this ibm
[31:01.32] technical persons will say all the new updates people are saying uh do we still need rag
[31:10.76] do we still need rag so there will be no use of a tag in future so i have saved all those videos
[31:17.88] i should see them i think yeah that's what i have also seen it's good but i have not tried
[31:24.12] like a lot of time it's a lot of hype also for marketing people have figured out like how to
[31:30.84] change the narrative on social media. So I'll share you that paper. Just read it.
[31:39.24] Maybe like this OCR work we can do after like two three days and I'm in Singapore.
[31:46.20] Let's focus on reading some good demos like our team is already working.
[31:50.92] But I want you to also focus on that. But if we are able to pull good demos now,
[31:55.72] I think even getting one client from there makes things very easy for us.
[32:00.84] and might be you not need to look for another job
[32:03.84] ah i see
[32:08.84] yeah that's okay
[32:10.84] can you make me clear like which one like so
[32:14.84] i'll share you that paper
[32:17.84] yeah first focus on that paper only what they have done
[32:20.84] like this one is doing both
[32:24.84] yeah RL
[32:26.84] yeah and just like explore it like I'm I've not got the like full time I am
[32:35.94] multiple like juggling in multiple things and managing multiple things
[32:41.16] have like get it explored by tonight and then we'll sit tomorrow and we'll try to
[32:50.76] create some really good demos
[32:52.84] in the next two days.
[32:54.62] Yeah.
[32:56.44] So I'll be leaving on Monday
[32:58.62] evening. The event is
[33:00.90] from Tuesday or sorry.
[33:02.74] Yeah, event is from Wednesday.
[33:04.52] We have time but like for
[33:06.64] next two, three
[33:08.80] days let's try to pull up
[33:10.86] really good so that
[33:12.88] helps in getting good clients.
[33:15.40] Okay.
[33:17.76] Yeah, then after like
[33:18.90] let's jump on this OCR thing because
[33:20.72] it doesn't have deadline and don't have much incentive.
[33:26.72] So yeah, let's work on that.
[33:29.36] I'm sharing you the paper.
[33:31.70] And I'll also suggest you to, I think, from the things you are reading,
[33:38.28] I think you are doing a lot of scrolling on social media.
[33:42.96] One thing you can do, man, because you are totally into it,
[33:47.66] follow all the
[33:50.22] leading people
[33:52.34] in AI industry on Twitter and
[33:54.06] just crawl Twitter.
[33:55.92] I mostly
[33:57.36] see Twitter only.
[34:01.02] Okay.
[34:02.26] But yeah, I think that will give you
[34:04.38] much deeper insights into
[34:06.32] how things are improving.
[34:08.80] Is it true or wrong?
[34:10.28] Maybe correct me if I am wrong here.
[34:12.94] Like, there is, I am
[34:14.36] seeing some narrative on Twitter
[34:15.90] that after the Anthropics stopped distillation of the RIA models
[34:22.34] from the Chinese lab.
[34:24.24] Anthropics?
[34:25.84] Yes.
[34:26.46] Oh, Claude.
[34:28.82] So they took measures to stop distillation of the RIA models.
[34:34.20] After that distillation,
[34:36.30] the new Chinese models are not at par with the US models.
[34:42.74] Yes, yes.
[34:43.46] like something like cloud has decreased its limits and it is not giving all free access to everyone
[34:52.98] okay like previously all these models might using the cloud abnormally so that like they are using
[35:01.38] it for testing their models and developing their models so cloud has stopped it so aggressively
[35:07.06] So, many people are like all these, they will use so aggressively multiple, like they will
[35:14.68] be taking higher amount of subscriptions in eBay billing.
[35:17.62] So, their training part has stopped because all Chinese models like take one type of data
[35:25.24] sets and all these Americans have some other type of data sets.
[35:28.82] So, what they used to do is they take cloud subscriptions and use them for training their
[35:34.30] model.
[35:35.30] model so with their data sets and with these American data sets they are becoming more advanced
[35:42.02] so that's why cloud has stopped I think it's happened some six seven months back yeah so do
[35:48.74] you see like with this stoppage the new Chinese models are not performing really up to cloud
[35:58.34] Yes, yes. I think not the models which have already boomed. I think it is, I am not getting
[36:05.18] such hype on this. Keeping Kimi exceptional while seeing this GLM and other models, Minimax,
[36:14.86] they are not getting such hype how previously they have got on this.
[36:20.82] So is that hype only or like the actual results?
[36:23.82] Like actual results previously there used to be such a high amount of results but now everything is fading out like it is being normal like it's being generalized like how people use Gemini models but they won't care such as a Claude Fable and a GPT Astra such way.
[36:42.14] People are not caring such highway because everyone are using normal free models and they are not caring about the higher models.
[36:51.74] They are only using Claude and Kimi that's all.
[36:54.74] It has decreased. People are not using GLM and this QN.
[37:01.14] I think QN is a normal model, a base model.
[37:03.74] So like GLM, Kimi and Minimax.
[37:07.14] People have stopped reducing using this.
[37:12.14] because every model is giving almost a good response so people are using mostly free models
[37:19.66] okay so yeah why we will one will play like uh
[37:23.10] speaking series model can't doing good work so are you using omni router by any chance
[37:30.46] do you use omni router omni router i'm saying nvidia
[37:35.50] No, this is another AI tool which helps to connect all the free API tokens.
[37:43.42] No, I am not using like I am getting a decent amount of coverage from Nvidia API keys.
[37:51.58] It is free.
[37:52.58] They have updated their rate limiting.
[37:54.70] Okay.
[37:55.70] I am getting almost 7-8 sessions continuously in parallel.
[38:01.18] Oh man, that's okay.
[38:04.54] Like previously even one model used to hang out but it is totally free.
[38:08.64] Now even it is coming 7-8 sessions in parallel free.
[38:13.96] Like it is almost it is totally free NVIDIA but it is coming 7-8 sessions in parallel
[38:21.42] I am able to work on it.
[38:23.60] Like if I use more than 7-8 it is giving like you have like something like you have using
[38:32.48] more requests per minute then it is a hanging event that's all.
[38:37.48] Okay.
[38:38.48] They have updated a lot.
[38:41.48] I am not using any other subscriptions also.
[38:45.48] That's good man.
[38:48.48] Cool man.
[38:49.48] So I will just share you that paper.
[38:52.48] I will need to catch up with you.
[38:55.48] Let's at least have this 30 minutes conversation at least a week.
[38:59.48] same thing will move really fast.
[39:02.48] Okay, like we have discussed three things, first thing the updates of the current model
[39:07.72] and the current thing is this paper about for your Singapore presentation and the middle
[39:14.14] thing what we have discussed around that FinTech thing I think we have no update, like we have
[39:20.98] not finalized nothing about the FinTech thing.
[39:23.98] Yeah, we have two products.
[39:26.78] So, I am saying in this call, in this call we haven't finalized anything.
[39:31.66] So, it won't be necessary.
[39:32.66] Yeah, I will be just sharing me one PDF which you mentioned here.
[39:36.58] Ah, that's all.
[39:37.58] Okay, okay.
[39:38.58] Okay, from my side, from my side the updates of the current OCR process and stop it for
[39:46.76] now and focus on this paper, the third item what we have discussed.
[39:52.42] the research yeah i'm just sharing the paper and the links are getting good
[39:58.50] cool man any other idea that come up to your mind
[40:02.26] like in terms of yeah you were about to provide me that search library also you
[40:06.82] didn't uh
[40:08.50] provided its name what is a search library okay sorry yeah you
[40:13.62] mirror fish or something yes i will send it like it comes under
[40:17.06] like you have said no for that researching you have developed something.
[40:24.06] Yeah, we have already developed that so let's try those other APIs as well and make it really
[40:31.06] robust.
[40:32.06] Okay, like for that research thing I have suggested you to use a Mirofish and this Kimi
[40:39.06] Ultra mode that.
[40:40.06] Yeah, I will do that Kimi Ultra mode.
[40:43.06] Okay, okay.
[40:44.06] Cool man, thank you.
[40:46.06] Bye bye.
<<<END_VERBATIM record=04>>>

---

## Record 05 — 2026-11-14 18:47 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-11-14 18:47 IST
- **Duration:** not stated in the source (last timestamp present in the source body: `14:26.72`)
- **Audio:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261114184726.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261114184726.txt`
- **Source sha256 (verified by me):** `15e81ef66f26fbfb90734d38fd6b39de2183e9708b3c4cf67bdbb8689e3b8735`
- **Source size:** 10,031 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-11-14_call_vinay_1847.json`
- **Index call #:** 5 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** The body discusses an interview Srujan had with a third party. That interview is described inside this Srujan–Vinay call; it is not a recording of Vinay interviewing anyone, so this record is in scope.
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=05>>>
# Vinay Gahlot(07976828201)_20261114184726.mp3  sha256=33acf6a7f1723567ecc6f78755f88db810082a6edbfa8138de663031ca1712cf  model=mlx-community/whisper-large-v3-turbo  lang=en
[00:00.00] Hello I am Audible.
[00:03.00] Yes, good.
[00:04.00] Yeah man, how was the interview?
[00:07.00] It's fine, it went well.
[00:10.00] Done for the same company that got postponed yesterday?
[00:15.00] Yes, that's one.
[00:17.00] Nice man.
[00:19.00] So what all things they are asking in post training and all these interviews?
[00:24.00] He is mainly focused on this RLHF and RLEIF.
[00:31.00] Okay.
[00:32.00] Like their present thing is at the final stage of post training.
[00:38.00] Okay, yeah post training, yeah.
[00:41.00] Good man, like these are like, if you are reading all these things at this stage man, this is really really good.
[00:50.00] definitely it will take you at really good places in your career.
[00:57.76] cool so did you get chance to implement that library?
[01:04.12] library yes yes I have done some setup.
[01:09.44] there's new thing the ARI with RAG with RL.
[01:16.24] I have done some setup.
[01:19.80] I should read the paper once again and I should see what actually works for it.
[01:30.24] So, how you want to check it or something?
[01:37.48] I am not clear.
[01:41.00] So, like I just want to see like if there is a way if we can test it or something.
[01:48.60] Okay, like I haven't gone through it totally. I have just said my agent to use my previous harness
[01:54.60] like what we are using for south, I mean this for a vault vision. So, it is doing it has done
[02:04.04] some research and it has figured out some possibilities in which way we should use it
[02:10.52] and which way we can use that chemi intuition all those all it has done that research i should
[02:17.16] see how it actually works okay okay so yeah let me know when you are ready i just wanted to have
[02:28.28] check one in there are even i am new to it so i need like if even if you or someone who has some
[02:36.12] clear command yeah i'll be there i'll come if someone has instruct me clearly like what it
[02:44.20] actually does and what it because they have clearly mentioned they are using kimi k3 i have
[02:49.64] previously said you like me is most good in this way of like research and everything
[02:58.28] Even that professor used the Kimi K3 for this research.
[03:03.28] I mean in that paper he clearly mentioned Kimi K3 using for this and also he has kept three methods for retrieval.
[03:13.28] I think he shown the three methods at the starting.
[03:17.28] Yeah, yeah. So, he also used the limit but the limit is very less.
[03:23.28] Yes, yes.
[03:26.12] No, no, I am not.
[03:27.54] No, no, I am not.
[03:28.44] Like he mentioned in the research paper,
[03:30.68] he used a Kimi.
[03:31.66] That's why I am saying.
[03:33.60] Okay, no, you also mentioned,
[03:35.18] yesterday before research,
[03:36.72] he used Kimi.
[03:37.74] No, no, no, I haven't used Kimi.
[03:40.88] So which model you were mentioning?
[03:42.68] You were also mentioning,
[03:43.74] I remember Kimi when you used it.
[03:46.12] No, no, I haven't mentioned anything.
[03:49.64] No, I said he used it.
[03:51.90] That's what I am saying.
[03:53.28] No, yesterday when we were discussing like which models were using in all, like Chinese
[04:02.36] models are not good in all, you were saying that I am using Kimmy and it's giving me good
[04:08.28] results.
[04:09.28] For which one are you saying?
[04:13.28] In general, your day to day coding.
[04:15.28] In general, I use everything combined.
[04:18.28] Like Kimmy I used to use it previously but I am not using it now.
[04:24.28] Okay.
[04:25.28] It gives more excellent way of thing but currently I have taken only 2 subscriptions.
[04:32.28] If I take 3, 4 it takes more money and more like I should do more analysis so that's all.
[04:40.28] I am currently using only a few A models.
[04:43.28] So which subscriptions you have?
[04:46.28] I'm having a Claude and Grok and Minimax.
[04:53.48] But Grok, I'm not sure, maybe it's true or not, but people are saying that it's not that way.
[05:04.52] Grok is good or not? Grok is in the top tier. It has almost covered everything.
[05:09.80] like the Grok CLI its harness is wonderful.
[05:13.40] Sir, yeah Grok CLI is like the Codex CLI only no?
[05:18.52] Sorry, it is Cursor CLI only no?
[05:21.80] No, no, no it is something more different.
[05:23.96] Grok CLI it is currently in the top one, I mean the open source harness it is the top,
[05:32.12] it is in the top because no other one is matching it.
[05:36.04] It almost came to the front-air.
[05:39.80] Its VLI is working so excellent.
[05:43.80] So, Grok's VLI we can use other models as well?
[05:49.80] I think I have not tried it because I am getting decent amount of its usage.
[05:55.80] I have not got any time.
[05:57.80] I have not ran out of usage.
[06:00.80] Its harness is so good.
[06:05.80] Okay.
[06:06.80] Cool man.
[06:07.80] So yeah, let me know when you are done with that.
[06:14.84] So we can connect.
[06:16.96] I just want to check how it's working and then based on that, we will build like some
[06:25.56] software layers or some kind of thing.
[06:27.80] Like even I am not clear like what we should do with that research paper like I haven't
[06:34.84] read it clearly i have only read the half of the paper so the thing is research people man like
[06:43.00] do you have any rag project with you no no i haven't done any rag project
[06:49.40] okay so i want to check like how its rag is working okay for due diligence
[07:01.32] Okay.
[07:02.32] So in due diligence, essentially what you need to do is, then you want to retrieve certain
[07:13.32] quantities.
[07:14.32] Let's say I want to see, like I have some compliance document of the company, let's
[07:24.56] say company registration and all.
[07:27.04] And I want to check the company's compliance are running out time or not.
[07:34.28] So for example, if the company's income tax held before 15th of the quarter ending or
[07:44.16] not, advanced tax.
[07:47.16] So there is a rule that number of directors appointed could be less than three minimum.
[08:00.22] So is the rule applicable here?
[08:03.70] So I want the retrieval model to figure out where call this information will be in the
[08:13.72] PDFs which we provided and then provided the provided the result that right with full source also.
[08:25.00] Yeah, so this is what it's needed.
[08:37.00] So I have a sample dataset.
[08:47.00] and i can share you that sample data set you can build i think that will be like a baby project
[08:54.76] for you okay okay
[09:03.56] so sample rag data i'll just share with you just a second
[09:17.00] Okay.
[09:25.32] Okay.
[09:29.64] Yes.
[09:33.86] Yes.
[09:37.08] Okay.
[09:39.28] Yes.
[09:41.22] Yes.
[09:43.56] Thank you.
[09:46.16] documents, there is a checklist also. So if you open the doc, sorry folder, there is a
[09:56.48] checklist also. So from the checklist, I need to find all these 20 things. And for finding
[10:06.32] out that thing you can use the lag which is mentioned in the paper situation okay
[10:19.92] now it's clear
[10:24.32] so yeah i think you can spawn your agent i'll do that but can you say the
[10:32.08] and you should tell me the big picture like what are we doing and what are we expecting and how we
[10:38.34] should like route this so the big picture is what happens in most of the finance firms
[10:49.10] they need to take a lot about the documents or the financials of the company before
[10:57.34] So this process is called due diligence.
[11:03.34] Currently lot of big CA firms like CWCE, so QCLBB or EY, all these firms or maybe there
[11:15.44] are small CA firms also which check these documents and provide a green signal on the company like
[11:26.84] the company's just operating.
[11:31.84] Alright, I am not clear.
[11:33.84] Can you repeat it again?
[11:34.84] Check the compliances of the company like are they sticking to the rules defined by
[11:40.84] the government of India for the tax file name and our period.
[11:45.84] Yes, like it will be useful when they need to retrieve all these rules and check in such
[11:52.84] way or saying.
[11:53.84] Yeah.
[11:54.84] So first is like retrieving the right information then after retrieving check it against the
[12:01.84] rules.
[12:02.84] Something like here where we can do reinforcement learning on that model or that process?
[12:12.84] Process so that it starts identifying the right thing for the checking.
[12:23.84] So that how to do that process I think it's also provided there.
[12:28.08] I think they have shared the code also.
[12:30.08] Yes, I think I have seen some code, small code.
[12:34.08] Yeah, so I think we can use it and try and implement that.
[12:39.40] So I want to just compare, let's say I have this method, the way it's in the new research
[12:48.96] people or I have a let's say this word simple rag or I have a deterministic check using
[13:00.30] like passing these things via decent.
[13:09.62] So like I just want to have a comparison of three and how it's working.
[13:18.72] And maybe that will help us.
[13:20.82] So if we see any improvements with the other thing.
[13:25.90] So we will be on top of that we can build a lot of things.
[13:33.20] Okay.
[13:34.20] So that's the plan.
[13:38.48] So just want to check the software part, we can make it really quick for any of the company.
[13:44.94] So if the core engine part, the technology part is working, then we can use it.
[13:53.00] Yep.
[13:54.00] So let's connect around like 10.30 to 11.
[13:58.72] Okay.
[13:59.72] This.
[14:00.72] Because we need to have something.
[14:04.72] This is like a tile deadline to build.
[14:06.72] Otherwise, I would have not pushed you so much.
[14:09.72] Yep.
[14:10.72] Have a look at it and then let's cancel.
[14:16.72] Okay.
[14:17.72] Cool.
[14:18.72] Any questions or like if you feel any doubts or just take them.
[14:26.72] yeah
<<<END_VERBATIM record=05>>>

---

## Record 06 — 2026-11-17 07:26 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-11-17 07:26 IST
- **Duration:** not stated in the source (last timestamp present in the source body: `04:35.94`)
- **Audio:** `_originals_received_2026-12-03/Vinay/17-11-2026 07.26.m4a`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/17-11-2026_07.26.txt`
- **Source sha256 (verified by me):** `def2b74950f605fe7d1f4ae60424ce7b9dd9801290a2141a635f8637cbba1e58`
- **Source size:** 3,402 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-11-17_call_vinay_0726.json`
- **Index call #:** 6 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Audio is `.m4a`; the source header names the same file and records its sha256.
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=06>>>
# 17-11-2026 07.26.m4a  sha256=69e256f622600e96781436b136e651a5449ab35801cd62f9884777b8a372835c  model=mlx-community/whisper-large-v3-turbo  lang=en
[00:00.00] You have mentioned the model ranking the candidates approach.
[00:04.60] No, it is without RL.
[00:09.44] Okay, but without RL, what's the approach?
[00:12.72] Like, there is a different approach.
[00:15.18] Then, what's the approach here?
[00:17.96] I'm not clear.
[00:20.58] So, you have mentioned the model ranking the candidates.
[00:24.04] What exactly is happening here in this approach?
[00:26.98] Like, it is doing normally.
[00:30.00] What normally?
[00:32.24] Like the rag thing, retrieving.
[00:35.68] So rag you are already doing
[00:37.34] about simple rag BM25
[00:39.88] you are already doing.
[00:41.22] Then how it's different?
[00:42.16] You have mentioned another
[00:43.90] rag method
[00:45.38] simple rag BM25 only
[00:48.40] then the model ranking
[00:50.02] the candidate, the model plus the learning step.
[00:52.58] Okay, okay, okay.
[00:54.92] That is the
[00:56.02] model ranking thing.
[00:57.40] From the paper there is a model ranking
[00:59.72] concept something without RL
[01:01.82] okay
[01:04.82] okay that one
[01:05.94] what essentially is that
[01:07.94] hmm
[01:08.58] hello
[01:09.76] hello
[01:13.64] yeah yeah
[01:15.78] I'm listening to you so I just wanted to
[01:17.70] understand like what exactly
[01:19.82] it is okay
[01:21.26] like this is
[01:24.06] without learning like
[01:25.90] the rag method which he mentioned
[01:27.78] in that paper that one I am saying
[01:29.32] so yeah but without learning what it's doing
[01:33.44] like it is just doing the model ranking the candidates
[01:37.76] so can you explain it in very simplistic term model ranking the candidates so give me an example and explain that
[01:47.90] example like if you see
[01:51.90] like it is the previous step of
[01:57.66] Wait one second
[02:19.66] Like you are able to see that no and that
[02:22.12] ranks no 0.7 0.2 so what we have done is we have used this GVEN model so I think that
[02:33.46] is also a bit different so I am not having that Kimi it needs more space to use it so
[02:42.58] I am so man also give me in very simplistic terms and don't write it via AI write it in
[02:49.68] your terms okay with your hand okay okay like what this is happening in that step okay yeah
[03:00.64] and like why it's like if it's without training it's so good as compared to the normal rack
[03:07.04] and why after training like it's steep it's coming down so steep
[03:12.72] So, like learn from a fundamental way, like what's exactly happening, why it was not able
[03:23.36] to catch those results.
[03:24.80] But overall, it's good, man.
[03:26.64] Like if without training also, it's giving better accuracy, it's good.
[03:32.24] Like not a small difference, like it's a 13, 14% difference.
[03:36.56] There's a big difference.
[03:37.76] Yeah. So yeah, with AI, like I still prefer, like, understand, like, running the agents
[03:54.40] and all is really good. But understand things should be also there, man.
[04:00.28] yeah so have your own understanding at least have a mental model what exactly is happening
[04:11.68] where it's what's going what's coming out and all okay yeah
[04:16.54] cool man so yeah have a check it check on it and just text me regarding
[04:27.96] cool
[04:35.94] but I take it
<<<END_VERBATIM record=06>>>

---

## Record 07 — 2026-11-17 07:43 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-11-17 07:43 IST
- **Duration:** not stated in the source (last timestamp present in the source body: `17:53.02`)
- **Audio:** `_originals_received_2026-12-03/Vinay/17-11-2026 07.43.m4a`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/17-11-2026_07.43.txt`
- **Source sha256 (verified by me):** `8f46f8b2f4ed5f9caae26f96777f6bbce91626ec10b08abc5a7819b0ec7a0397`
- **Source size:** 10,104 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-11-17_call_vinay_0743.json`
- **Index call #:** 7 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Audio is `.m4a`; the source header names the same file and records its sha256.
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=07>>>
# 17-11-2026 07.43.m4a  sha256=fd757fc1686ab86c1d0ca63d0d94cd4d910de43e6599d14eb98f9902f0201a0f  model=mlx-community/whisper-large-v3-turbo  lang=en
[00:00.00] Hello.
[00:01.00] How are you?
[00:02.00] Ya, Sujan, I saw the message.
[00:04.00] So, essentially you are saying that what we are doing is like giving the whole dataset
[00:13.00] and asking the model to rank it, ya?
[00:17.00] But doesn't it be a very timely process?
[00:22.00] Based on if it makes a shift in such a way it will be good like dividing it.
[00:31.00] Okay, maybe like can we have some like the index rules from it and the model can rank
[00:39.10] the page number from the index.
[00:41.50] Okay.
[00:42.50] index the table of contents we have or is it like it is happening from that or like each page we are
[00:52.98] like the model is reading all of the content of that and then ranking that each page yes like it
[00:59.42] will be like a calling like you can see that order of the result you can see five calls per
[01:04.82] round three rounds like 15 models call per question in such way so but the issue is let's
[01:14.22] say if we have 10,000 documents okay so how like how much time it would took now 10,000
[01:22.74] documents would be too high okay so what's the processing time it's taking to rank each
[01:31.54] pages for that okay i will see that how much it like but i need these from you like these folders
[01:38.42] i need more folders from you so reliance data there are a lot big big folders also okay say
[01:45.94] if you send those we can see on training on them and also and also if you can answer those
[01:53.94] So three questions in the latest docs.
[01:57.06] What are the three questions man?
[02:00.70] Like two more folders in the same shape from issues.
[02:05.62] Two more folders in the same shape what it means here?
[02:12.06] Like wait I am reading it.
[02:18.94] we need like how like what you have sent me in such way i need um more data from you i mean those
[02:25.90] folders folders no i'll just share you right now i just checked it like the conversation and you can
[02:33.34] can you read those last two questions can you just point out to them i'll just read and reward
[02:42.46] so were you sleep like so you made an all-nighter and like what's have you woken up early what's
[02:53.02] this no no i i saw to to entirely reset i have slept at six o'clock and woke up at three
[02:59.14] okay woke up in three morning three okay so i'm so shocked because i'm in singapore
[03:10.54] So I am like how come you are in different time zone.
[03:17.54] Essentially you are working in Singapore time zone only.
[03:22.54] Yes it will be 3-4 hours earlier.
[03:25.54] Yeah 3 hours.
[03:28.54] Ok I pointed see can you see the docs.
[03:31.54] Just a second.
[03:33.54] If you go to last, you can see the last 3 questions.
[03:40.38] Just answer me those thoughts.
[03:42.38] Two more folders in the same shape from issues we not build a key for.
[03:49.58] What's the key?
[03:50.58] Like if you see some are having keys, that's what I'm saying.
[03:57.88] What kind of key?
[04:00.88] Oh, keys, if you see, you sent me those dogs, no?
[04:14.88] Okay.
[04:15.88] Is it a dog key or?
[04:20.88] No, not dog key, like a...
[04:23.88] Can I say that?
[04:25.88] One second.
[04:27.88] You have sent me one...
[04:29.88] I'll open that what you have sent.
[04:39.88] Download sample data.
[04:41.88] You are having the csv files, no?
[04:47.88] What's csv file?
[04:49.88] No, in the downloads what you have sent me.
[04:57.88] Hello. Hello, I am just sharing all the documents.
[05:27.88] Thank you.
[05:57.88] Like if you also see from this diligence like finding the page like it is not the main thing
[06:19.60] here.
[06:20.60] Like it's about knowing which here and figure all these figures belongs to which citation
[06:25.60] like these will be the most thing we should be finding no instead of pages
[06:31.68] yeah I think having that timeline of things is a very important
[06:39.60] and also about these checklists you're saying these binding the figures out to the period
[06:57.82] that name names it like i am just sharing you a checklist right okay and also we can check
[07:07.04] those with the previous filing no and say nothing these are like the standard checklist okay
[07:27.28] you can also see i got three findings from what you asked
[07:30.72] color okay I will see those ones also see these checklists and for those three
[07:43.28] questions okay I will mention those are here you can read them
[08:00.72] so i have just added only few dogs here okay i'll open it
[08:17.36] maybe in same list maybe i i'm adding a folder new in the same the due diligence folder which
[08:27.44] i mentioned you know let me check if these are the folders
[08:47.36] Hi.
[09:11.24] Like the more the documents, the more will be good for you, no?
[09:14.48] Yes
[09:17.18] Okay, you are sending everything okay forms. Oh, these are so good
[09:28.56] Okay
[09:31.34] This is good
[09:44.48] Thank you.
[10:14.48] So I have also added a new set of datasets in that and the dataset name.
[10:40.48] So if you go to this folder that is shared to you now.
[10:45.98] If you go to new.
[10:48.10] In that I have created a folder called new.
[10:50.30] If you go there.
[10:51.12] One second.
[10:51.50] One second.
[10:51.72] I am opening.
[10:56.08] Which you have sent me sheets now.
[11:00.08] First is sheet.
[11:01.66] The sheet is the checklist.
[11:04.64] Where have you sent the docs?
[11:08.06] Your docs.
[11:08.70] You already have that sample data.
[11:14.70] One sec.
[11:16.70] Which one? Ah, okay, okay. Previous one.
[11:30.70] So you have sent it directly in mail, you know?
[11:32.70] You haven't sent it in chart.
[11:34.70] Yeah, I'll just put the link on the chat.
[11:41.70] Okay, okay.
[11:58.70] Okay, okay.
[12:00.70] Yes, sir.
[12:04.70] I'm seeing board meetings, financial results and company updates.
[12:14.70] Yeah.
[12:15.70] There are around like 300 documents.
[12:18.70] Maybe around 500.
[12:21.70] Okay.
[12:22.70] Yes, I got a Reliance Industries and financial results and company updates.
[12:31.70] Okay.
[12:32.70] Yeah.
[12:34.70] Okay, this I got.
[12:46.70] Okay, and you see you asked about key and like from the key there are three follow-ups for you to understand and these are the last three questions I need.
[12:56.70] Okay.
[12:58.70] So like but I didn't get like fully what is key.
[13:04.70] Like keys like it's not actually key it's like the scanning filing thing.
[13:10.70] Why is calling it key?
[13:13.70] Like for reference that's all like that is the main thing that's why.
[13:20.70] Like for scanning every time it will send such type of key to remember those things.
[13:26.70] Okay.
[13:27.70] Rule-man is sorted.
[13:32.70] You have the next set of experiments.
[13:34.70] Okay.
[13:35.70] And those last two questions.
[13:40.70] what are the the threshold question whose rule sit in the question rather than for example
[13:57.80] is cab we want the rule from you so they all the rules are in the checklist okay in which
[14:04.28] checklist this one the checklist which i share to you now okay the sheets okay okay okay
[14:12.20] okay the engine not the description it runs on our machine takes a folder and a checklist
[14:20.84] and 20 rows with the figure page period next place is episode so like in our case in most
[14:30.36] Most of the cases, for due diligence, the problem we are trying to solve, the checklist
[14:36.20] is always fixed.
[14:38.20] Yeah, they need to check this, this, this, this, this, this, this, all kind of thing.
[14:45.88] One way to do is, we know for which point, what all documents we need to check.
[14:55.76] Yeah, no need to go for all the documents and just ask our model to even do not ask like
[15:06.00] just map those documents deterministically and provide answers from that only.
[15:16.70] This can be done.
[15:17.70] Just like for most of the due diligence usually this is the scenario.
[15:23.00] Okay.
[15:24.00] You can check, you can think in that direction.
[15:30.00] Okay.
[15:31.00] So this is how we are already building one tool.
[15:35.00] Okay.
[15:36.00] Yeah, but I wanted to have like an independent point of view, like without having this deterministic
[15:42.90] thing, how close we can come and this method I think was good too.
[15:48.90] Okay.
[15:50.90] you did now. So let's check on those part. Let's see what my professor has built. Let's
[16:01.00] share the findings to the professor and let's see if we can crack out some collaboration
[16:05.66] with MIT or some headline with MIT. Okay. Yeah, man, don't worry. If you are working
[16:14.90] really good you sky is the limit and i can open up a lot big doors for you you're not not even
[16:21.62] thought of so yeah let's experiment on this then we'll share these findings with the professor
[16:32.50] and let's see where it is okay like uh you have said about this threshold and also the folders
[16:39.86] and what about this engine thing so what is the engine not a description and what the engine means
[16:48.66] what do you mean by engine here like here like it is the something like you can see engine is
[16:55.06] the script what we run here like like a folder with the affiliate so that is so what so it's
[17:04.26] like the thing already mentioned no?
[17:06.42] hmmm
[17:07.42] and we need like the professor has used the Kimi model so for using Kimi model we need
[17:14.70] more storage in SSD
[17:16.42] no man Kimi is so large
[17:20.02] ah yes so large it is
[17:21.50] it is so large
[17:24.02] how he has used it I think he might use a paid subscription or he might have a cluster
[17:28.64] of GPU with him
[17:30.02] Cool it's fine but I will check like even with the small models we can mention the professor
[17:37.02] that we did with Quinn not Kimmy but we can share that with him.
[17:43.02] Cool man.
[17:46.02] Take care.
[17:47.02] Okay if I have any doubts I will mention in the chat.
[17:51.02] Yeah yeah sure.
[17:52.02] Okay.
[17:53.02] Cool.
<<<END_VERBATIM record=07>>>

---

## Record 08 — 2026-11-28 23:05 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-11-28 23:05 IST
- **Duration:** not stated in the source (last timestamp present in the source body: `12:35.18`)
- **Audio:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(00917976828201)_20261128230507.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261128230507.txt`
- **Source sha256 (verified by me):** `a73a4915518e4d504e5f7d04b0b7cca6c6f73af11a41f437da191424e3fd966b`
- **Source size:** 9,944 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-11-28_call_vinay_2305.json`
- **Index call #:** 8 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=08>>>
# Vinay Gahlot(00917976828201)_20261128230507.mp3  sha256=c40d85bb241bdd14f3621ea045807cb3095441cfcabf3b16e573e8dd618fb751  model=mlx-community/whisper-large-v3-turbo  lang=en
[00:00.00] Hello, good night. Hello. Hello, sorry.
[00:04.08] I'm so fine. I'm too busy in last three days. I haven't seen anything. Sorry.
[00:11.52] No worries, no worries. What's going on?
[00:14.88] Like I am preparing for a new concept. Which concept?
[00:24.48] New concepts. I'm saying exploring new ones.
[00:30.00] on the side of things like distribution distribution of like distribution of
[00:42.80] this a product and how to distribute how to do the service like what exactly a
[00:49.32] part of what you are doing that same thing I didn't get a distribution like
[00:58.14] we already have the distribution so why you are not thinking like uh like i need to know some
[01:05.10] basics you know so i'm going into some basics in distribution and also i have been selected
[01:12.14] for the presentation of this uh ide what id like uh yeah like a this is a program kept by our college
[01:23.90] like I have selected further like I ideas even entrepreneur YouTube okay I said no previously
[01:35.54] I'm willing I thought to do that air gap would a solution air gap for a reason in the VTI
[01:42.98] I have to do the solution.
[01:49.98] They said to talk to the professor and continue.
[01:54.98] Okay.
[01:55.98] So, do you want to have like, you can be very clear with me and let me be transparent,
[02:01.98] that would be very good for you.
[02:03.98] Like, I will keep you the PPP like what I have proposed and why they have selected me.
[02:11.98] Okay.
[02:13.36] Okay, I'll send it.
[02:17.88] I'm having currently the last one and for the main thing, the job which I have said passed
[02:25.24] well.
[02:27.14] Huh?
[02:28.00] I have said, you know, passed the job.
[02:31.92] Yeah, yeah.
[02:32.64] The previous one, the company you were trying.
[02:34.96] Like previously I got rejected because I'm lacking of some like more fundamentals.
[02:40.72] they are mainly seeing about RL, AIF and RL, VR and DPo.
[02:49.72] Like they are into really main industry. I am just in the beginning.
[02:55.72] So I got another opening about this is only for Indian people.
[03:03.72] in the next two weeks like your project has helped me mostly for getting into the basic level now i
[03:12.36] am doing another like i am doing another project with machine so it's like making some data sets
[03:20.04] to evaluate the frontier model okay oh with because like they need some experience to guide
[03:29.08] any topic so i have done with the wallet vision no yeah so this is the main base what i have to
[03:37.48] apply for the machine no man you can't put any walls to data to any of the things about your
[03:43.32] no no it's not wall stack it's the experience like where the model fails no no even the experience
[03:51.00] also like if you are whatever you are using like building anything using what you get access here
[04:02.12] then this comes under non-compliance but it is not like something like giving the data it's like a
[04:09.64] oh where do model fails so they need the experience like oh but you have access of
[04:16.76] all the things that and like whatever you are doing so then like you like you picking out things
[04:22.52] from my end and feeling like you try to do at your own i'm not feeling very confident about
[04:27.88] what you're doing like i trusted you but feels like uh you don't want to walk under me it's like
[04:34.20] you want to take things from here and uh like uh no i need to clear you that like what the machine
[04:43.72] is like they're having the like what can I say it's not like giving this data it's like
[04:53.60] experience like they're taking something like where do the real models like fail like where
[05:01.60] do the top tier models fail like you know what and all those things I've done those guys seriously
[05:07.18] So then I'll be very honest.
[05:10.14] Okay.
[05:11.12] If you want to work on all this stuff, I think it will be difficult for me to connect in the field.
[05:17.60] Okay.
[05:18.22] Yeah.
[05:19.42] If I am providing all of that access, I would assume that like that is a lot of
[05:37.18] access has been provided to you
[05:38.86] based on a lot of trust and
[05:40.78] there is a thing that we
[05:43.02] want to get you one board
[05:45.18] okay it's not
[05:47.12] provided for anything for free
[05:48.56] GPU and all that
[05:50.18] I am putting effort with you
[05:53.42] as you mentioned
[05:55.00] that you want to join full time
[05:56.64] and all
[05:57.86] but while doing that
[06:01.12] let me complete it
[06:03.10] so while doing that
[06:04.74] I see you do not have focus
[06:06.68] You have, like you want to apply to multiple jobs from whatever you have learned from here.
[06:12.68] So I'm not sure, man, like you want to stay work together and like if you are working
[06:17.44] at one place, man, like you need to think from your side, like why are you like why
[06:23.68] are you, like, like all these are very expensive resources.
[06:27.68] Are you getting access to that for free?
[06:29.68] Hello?
[06:36.68] Hello?
[06:37.68] Yeah man, like you looking out multiple things.
[06:43.68] I don't think so you want to stay with Wallstine.
[06:46.68] No, my main thing is to do with you.
[06:51.68] No, your focus is other things man.
[06:55.68] You want your own startup.
[06:57.68] you want jobs in other things.
[07:00.68] So then where is my thing?
[07:02.60] If you don't like whenever I call you,
[07:05.08] then only you most of the time.
[07:07.76] Like when I because like the previous work case
[07:10.50] which I need to update,
[07:11.78] but here in the current work,
[07:13.60] like I haven't got any clear data to like reach you.
[07:17.94] That is why I'm on the current work.
[07:20.30] I'm not updating.
[07:20.82] No, but like almost like seems like
[07:23.22] you have almost three, four directions like focus.
[07:27.68] I totally understand interviews in all our years but it feels like you don't have confidence
[07:33.44] that we will make it full time on-boarding.
[07:38.44] That's why you are doing all those things.
[07:42.44] Why you need to look for a job?
[07:46.44] Like my parents are presenting no?
[07:50.52] So that's why I am for them I am just applying for this job.
[07:54.18] I totally understand that all these resources have been provided to you.
[07:58.86] What I mentioned in the starting day of things, because you will get you on board again.
[08:04.98] On that test, I provided you all the access.
[08:08.82] But you don't have trust that I'll on with you?
[08:17.60] Hello.
[08:19.38] Hello?
[08:20.32] Yeah, I'm just asking you.
[08:21.86] Like you don't have the trust that I will offer you on Big Wall Street.
[08:25.32] I'm having the main trust on you Vinay.
[08:27.40] So that is why I'm cool.
[08:30.70] So then why do you focus on other jobs involved?
[08:33.18] Like it feels like every time you are focused on jobs, man.
[08:37.36] So if you join jobs, do you think that I'll allow you to work at medical basis?
[08:44.44] No, no, no, no.
[08:45.30] Because I need to dedicate my full time to you, no?
[08:49.60] Yeah.
[08:50.00] I totally understand like some internship and all you might be doing, that's fine.
[08:57.40] But it feels like most of the time your focus is on job management.
[09:01.96] Think about it.
[09:03.64] Like if I trust you man, like I need complete honesty.
[09:08.22] And whatever you are trying to do, I'm getting a sense that you are not fully here.
[09:15.82] but because you have got access and all like some of the RL work and all you've got the
[09:21.88] experience to experiment you are using that experience to get another kind of work that's
[09:27.52] the complete sense uh what I'm getting to do you be clear if I would have not provided you all of
[09:38.20] that actually will be able to apply for them. Okay, I got it. I got it.
[09:47.52] So be very clear. Even if things are working in remote doesn't mean that I'm being lenient.
[09:55.30] I have a trust on you. That's why I'm providing you all of that. Okay. But if you have you
[10:04.20] You can tell me if you have this focus or not.
[10:11.20] Like when I am totally willing to work with you man.
[10:15.20] So then why do you focus on these other jobs?
[10:22.20] Like what can I say about those?
[10:25.20] No, no. So then it doesn't give justice to me.
[10:28.20] Why do you all GPU and all those resources?
[10:32.20] Why then you be very clear think of it till tomorrow, how you want to pursue then only
[10:48.44] we can like work.
[10:52.44] work like that man so you can tell like what if you have an answer right now like
[11:04.98] because like we have stopped at the south no like I mean the south means the
[11:11.46] wallet vision we have not stopped man I just asked you to like we have not
[11:20.46] stopped like why we have stopped like oh we have i just asked you to look out those particular
[11:26.62] things i was going to Singapore just have uh check on that set of things but when you're
[11:34.54] also every time is not now i will tell you so i didn't do this this is the
[11:39.18] It doesn't work in startups man.
[11:41.68] It works in NNCs.
[11:43.82] Your manager sits on you.
[11:46.18] Who is going to kill?
[11:47.52] Who is going to buy this car?
[11:48.24] What is going to do?
[11:50.24] This is not how startups work.
[11:52.10] We need to take ownership.
[11:54.34] That's how you get equity for all.
[11:56.60] If you don't show that commitment, that ownership,
[12:02.32] which means, right?
[12:09.18] So don't think by time pass you'll get yourself.
[12:16.18] I feel like things have been taken very late.
[12:23.18] So think of it and tell me about tomorrow.
[12:30.18] Okay.
[12:32.18] Okay?
[12:34.18] Okay.
[12:35.18] Yeah, all right.
<<<END_VERBATIM record=08>>>

---

## Record 09 — 2026-11-29 15:34 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-11-29 15:34 IST
- **Duration:** not stated in the source (last timestamp present in the source body: `14:06.10`)
- **Audio:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261129153435.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261129153435.txt`
- **Source sha256 (verified by me):** `68aea96fdbe0c4e367f80dc220173e5b57b3453c085159e2589abe01f7926b8b`
- **Source size:** 11,772 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-11-29_call_vinay_001.json`
- **Index call #:** 9 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=09>>>
# Vinay Gahlot(07976828201)_20261129153435.mp3  sha256=a43422efaefb7baa64dbb8e74a32411df593f1830d4cbee3aaf44fe5fa7984c4  model=mlx-community/whisper-large-v3-turbo  lang=en
[00:00.00] Hello.
[00:02.00] Yes, I am.
[00:03.00] Yes, I am.
[00:05.00] Yeah.
[00:06.00] So, first thing is, you worked on that part, yeah.
[00:11.00] That three methods which we did.
[00:14.00] What is that?
[00:15.00] Lab 3.
[00:17.00] Yeah, the work which you were doing, the professor's paper.
[00:22.00] Ah, okay.
[00:23.00] Yes, I got it.
[00:25.00] So, I assigned this task to one more intern. She's a, I think Madras, like, civil or some
[00:33.72] other branch. She did one to other methods. One of them was like, there was, she used
[00:44.20] another encoding, encoder model, which she fine-tuned to find the, like, the right page
[00:51.88] where to find the data like which data like data what are provided yeah for like for a checklist
[01:00.52] point which data do we need to look at and yeah so that was also giving some results
[01:07.56] and then there is a method by ibm called stair method okay she used that so if they were separate
[01:16.76] like there were different results but when she combined that the accuracy shoot up to around
[01:25.16] 97 or 98 percent okay like like what they're comparing with like this 100 like what is the
[01:31.56] benchmark for them to compare with 100 percent so benchmark is the right answers to the checklist
[01:38.20] questions that has been asked okay okay so that also showed some very promising results so i thought
[01:48.28] i'll share what she did and uh maybe you asked on your end like if she has done in her what she
[01:57.00] have done is reproducible or not okay like what do you want like like she has done something unique
[02:03.96] or not or is it something random yes no no so this is not something random or something
[02:12.68] no everything is no no i'm saying what she have done what she have done you're telling
[02:16.60] so i'll share you the exact i'll share you the exact all written things proper okay
[02:23.24] one thing is that yeah second thing is i'll share you some samples of medical data
[02:30.84] So, what is this medical data related to the new concept you have there?
[02:35.84] No, so this medical data is completely different.
[02:38.84] Do you remember?
[02:41.84] So, do you remember I asked you like we can fine tune some CPU based model for medical data?
[02:48.84] Like when I have discussed about the SairGap, you said some professionals are working on
[02:57.84] thing is that one like you said you are having you are having some persons
[03:06.30] working on this medical field like medical yes yes yes okay so board so we
[03:15.24] have got a request for the data for that so one thing is like I'll share you one
[03:21.60] two samples of that data and what you can do what we need to do is remove the
[03:27.52] personal identifiable information from the data. Okay. So whatever name and all customer data,
[03:37.20] I mean the patient data. Yes. Okay. So we need to remove it from it. So by removing means making
[03:46.64] it completely blank at that time or something. So we need to process that part.
[03:51.84] So second part is that. And third part is that OCR part that we are already working
[04:03.72] on the Bhaasini part. So with the new model.
[04:06.84] Valt Vision.
[04:07.84] Yeah, Valt Vision.
[04:09.84] Okay.
[04:10.84] So a lot of Indian labs are also like building their encoder models specifically on Indic
[04:21.72] languages and all.
[04:22.72] I think you should see this Sarbham.
[04:25.72] They are like coming so fast.
[04:30.72] They are doing many things.
[04:32.72] Just seen today morning like Sarbham has released many things.
[04:37.72] Yeah, it's fine man. If there are more players in the market then only quality will improve.
[04:47.72] Otherwise, how the quality will improve.
[04:53.72] So yeah, these are the three things we need to focus on.
[04:59.72] So the first two parts I'll share those things with you and yeah we'll carry on with the third part.
[05:10.06] Let me know anything else. So in the third part I forgot like what was the final architecture we were building.
[05:18.88] Like you're saying about Vault Vision.
[05:21.36] Vault Vision, yes.
[05:23.00] Okay, then what we have done here so like we have stopped with Bodan model because of some license problem.
[05:28.40] yes so we have thought to do some like we have got some phyto for uh other free models what we
[05:37.34] can use them so something like paddle uh glm and quen and all those so we are figuring out
[05:43.86] like this yeah i remember like in one of the research which i shared with you so there was a
[05:52.46] be how both in was built using 10 vlm okay so if we can replicate that at least like what
[06:05.66] like how they have built in such yeah yeah so they have used something else okay i think
[06:11.82] i i'm not clear about this licensing i think the license is something the process they have
[06:17.18] their model and also the process I think if you do that won't it like come under their
[06:24.30] license like if you replicate the process part we can tweak and get out of it no one
[06:33.02] is coming no one will be able to check the process so in when we can do like if they
[06:43.26] do process A we can do a similar process A or B and that will not I think there should not be a
[06:51.34] big deal with the process part but we need to just think through the let's say if they use QN
[06:58.46] maybe some better version of QN or some other model having there okay and we take help from it
[07:06.38] okay and i think like we might be confused in the future like we shall first decide like
[07:14.90] divide the names like the like the first part what we are focusing on the rag rl rag rl yeah
[07:22.44] okay yeah i think we haven't kept any name or some project name for that yeah okay let's keep
[07:29.74] it rag rl or something rag rl yeah okay and coming to the second second thing what
[07:39.34] medical medical okay any idea about like have you guys anything started or is it
[07:47.26] so we have not started on the like the fine tuning part but before fine tuning
[07:53.26] we just need to remove the personally identifiable information from the data
[07:58.86] okay then what we should be doing with this that's it first if we can so this is like creating a
[08:06.30] company like this marco okay you're saying this is the i had data set for the bigger company yeah
[08:15.34] okay yeah preparing data sets for a bigger company i think i think this is the correct name like
[08:21.74] preparing data sets for the like frontier models for the frontier companies to
[08:25.82] yes yeah yeah and third is vault vision like a medical data set yeah it starts with medical
[08:37.40] but will we will we need to check like what other things people process for other kind of data and
[08:43.92] all when i like i think it would be best if we create a group for both of us we will like make
[08:51.14] three separate charts so that you want the data won't we won't confuse because we are keep on
[08:58.50] sharing and point outing from the old charts okay like i will create a group just for you and me and
[09:07.06] i will create three alt vision and medical medical data set and this work a rag rl it would be fine
[09:15.78] right yeah okay cool so yeah let's work on these things so the only thing is like i'm waiting
[09:27.26] like let's crack one thing man yeah okay so if we are able to like do any commercial part from
[09:34.94] any of that thing even like the bhasanit thing something comes out of it so yeah then i think
[09:41.86] so it will be very easy for us to like i haven't ever explored about this like commercializing from
[09:48.10] this ocr models even i'm not clear like how will that come out because i have seen that
[09:53.70] so that i will take care of the commercial part only part is like whatever the three are like
[10:02.28] building on three things now so like if something's come out of it so then we will be able to
[10:10.14] formalize things within us that will give me that complete thing like which i mentioned now one two
[10:16.56] months so in the next one two months let's take a target that let's try to build the region cylinder
[10:26.40] mark okay so if something good has been built that's then your job is over now then it's my
[10:33.86] part
[10:34.36] I will
[10:35.20] I will
[10:36.32] I need to get
[10:37.28] the path here
[10:37.98] like where we are
[10:38.78] going because
[10:39.44] if we done
[10:39.96] something
[10:40.40] like I have
[10:41.44] trust on you
[10:41.98] but
[10:42.22] I will also
[10:43.30] share all those
[10:44.04] things with you
[10:44.98] it's not that
[10:46.70] easy for you
[10:47.46] because man
[10:48.38] like it needs
[10:49.00] a lot of
[10:49.48] understood
[10:49.86] connection
[10:50.28] I'm unable
[10:52.30] to get the
[10:52.86] intuition of
[10:53.42] yours
[10:53.72] because I'm
[10:54.82] in the
[10:55.06] beginner
[10:55.30] stage
[10:56.16] yeah
[10:58.12] so
[10:58.92] I do
[11:00.48] like
[11:00.72] these really
[11:01.96] good technical
[11:02.86] things
[11:03.44] out of these three things maybe we are working on three one will eventually work out
[11:08.80] this rag rl thing now we have a
[11:12.16] wait a minute your voice i'm getting stuck
[11:15.28] hello
[11:18.18] hello
[11:22.50] hello
[11:25.94] hello
[11:28.88] hello
[11:29.38] yeah so i'm telling that
[11:32.90] Like in this, the DAG are the thing now.
[11:35.66] We have a product already.
[11:37.66] Okay.
[11:38.66] Like that product have been like, demonstrated the product in Singapore.
[11:43.42] They got into some big, some banks also, some financial institutions as well.
[11:49.66] But the only thing is, we need to make that engine so robust.
[11:54.14] Okay.
[11:55.14] That we beat any other player in the market in terms of financial accuracy.
[12:00.14] Okay.
[12:01.14] Okay.
[12:02.14] 
[12:02.14] results. That's why I've asked you to work on it. So good, very high chances in a month or two,
[12:10.70] we will be able to sell that product to one or two good clients. Okay. So things are in good
[12:19.98] So very big banks have shown that interest in the product that we have.
[12:24.98] Okay.
[12:28.98] Yeah, just focus on like the part, like that part, like the accuracy part.
[12:35.98] So I'll share you the details.
[12:37.98] Okay.
[12:38.98] If you are able to do good experiments and build on that, I think,
[12:42.98] we will be having a very good, out of the best financial product.
[12:46.98] like a lot of Indians are not thinking that's what is that.
[12:49.98] Even big companies do not have that kind of product.
[12:52.98] Okay.
[12:53.98] Yeah, so, yeah, let's work, and yeah, we tell man, like have fun, like, we should be like having fun while walking.
[13:04.98] Okay, okay, like I will say you by tomorrow like what I am doing, like I will be staying or not so that,
[13:11.98] There will be no something like I should be coming to your office or that all things no?
[13:18.98] No no not required man.
[13:20.98] Okay. Remote thing only. Work from your home man.
[13:26.98] Your parents will be happy, you will be happy, you will be having good food at home.
[13:30.98] Okay okay.
[13:31.98] And you will be able to work more.
[13:35.98] Like quality matters man, like in today's time like it doesn't matter like how many
[13:43.30] hours you put like but 5-6 hours or 7 hours you'll put there will be much more quality
[13:49.60] than to put at a hostel alone taking care of all the things at your hostel.
[13:56.98] yeah
[13:59.22] cool man
[14:02.24] okay bye bye take care
[14:06.10] thanks
<<<END_VERBATIM record=09>>>

---

## Record 10 — 2026-12-04 13:47 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-04 13:47 IST
- **Duration:** not stated in the source (the source body uses `[start-end]` second ranges; last range present: `1006-1036`)
- **Audio:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(00917976828201)_20261204134750.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_20261204134750.txt`
- **Source sha256 (verified by me):** `6bd48d4c3c413f017bbe641bf0dc9cb2058a89f34e283ac378202409fc567685`
- **Source size:** 13,271 bytes
- **Transcription tool:** not stated in the source (the file carries no metadata header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-12-04_call_vinay_002.json`
- **Index call #:** 10 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Body handling:** source file ends **without** a trailing newline; exactly one newline was appended after the body as a line separator so the END marker sits on its own line. Nothing else was added or removed.

<<<BEGIN_VERBATIM record=10>>>
[0-9] oh yes yeah man so what's going no update i saw your text and all but
[10-13] after these texts what are the action items and
[16-19] so these are agent generated things what is where is your thinking
[21-30] hello hello hi i feel it yeah i saw your text man but these are agent generated things when
[30-37] where is your mind what's next to do on that what's next to do so i like uh from the
[39-47] the thing is uh like we have completed only half so after company like uh i'm doing the last final beta
[49-57] okay what uh regarding on which part so like we are having the next 12 companies test no
[57-60] so we should complete the next 12 companies
[63-70] and from where you got the data like from online i have taken this okay so you you created the
[70-81] proper data sets for them yes can you share those data with me okay i will share i remember uh i saw
[81-87] like there you asked for some data also have i approved that or get got it done you requested to
[88-93] share a folder and all uh like previously like from like you have shared me in the whatsapp
[93-96] no so while while i have opened it again it is not coming
[96-102] okay okay okay let me check what's the issue happening
[105-106] what's this
[106-118] what's this
[118-119] i think
[119-132] yeah you should be able to do that
[132-146] yeah so you will be able are you able to access them now
[146-147] so
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[147-147] 
[176-183] I think that you should be able to discuss it now.
[183-188] Yes, I got it.
[188-199] So, okay. So, in the state method or like which method exactly we are, you are experimenting
[199-202] and that was not clear from the text.
[202-208] Yes, like yesterday night I have done the main thing.
[208-214] Okay. Which didn't you take some voice for break? You did the what part?
[214-220] The experiment timing, the long timing one.
[220-224] Long timing one? Like I didn't get what's the long timing one?
[224-231] So, in the experiments there is an experiment for the long timing, like for the long session room.
[231-234] So, I got 300 calls.
[234-236] Okay.
[236-242] Okay, that we have completed. So, it taken me like 32 minutes filling.
[242-247] And then like, so have you got a call from Nailish also?
[247-253] Oh, Nailish. Yeah. He messaged me about some agents. Like what models I'm using.
[253-264] So, yeah. So, I asked him like to have a chat with you, how you are like setting up your agent and all.
[264-270] So, are you mainly like you have paid subscriptions or like you mainly using open source?
[270-273] So, mainly free. Like cloud I'm having subscription. That's all.
[273-274] Okay.
[274-275] So, Grok?
[275-280] So, Grok bot you are using for free?
[280-289] Like Grok it's a glitch. So, I will get it for like a 3000 subscription I'm getting for 700. So, that's why I'm continuing it.
[289-291] How to get that?
[291-307] Like a, like a, it's a glitch. So, that's all. Like previously I have kept auto payment. So, they haven't updated their auto payment bug. So, I'm still getting the 3000 subscription for 700.
[307-314] So, I'm continuing it. So, you have the subscription now then?
[314-321] Yes. Yes. So, it's not free now man. Yes. So, using Grok bot on the cloud?
[321-326] No, not Grok bot. Like it's a XCLI.
[326-333] Of course, I will get Grok bot also but I'm not using Grok bot.
[333-353] Okay. So, you are using XCLI and this cloud. Got it. And yeah. So, this is about this finance one. Second one is like have you checked on the fine tuning part?
[353-355] Which one?
[355-357] Over OCR one.
[357-358] Yeah.
[358-359] Mm-hmm.
[359-377] So, I think you, there are three groups. One is, so yeah, one RAG you are doing. The vision one, what's the status for that?
[377-381] Like I'm doing like this OCR South and this RAG.
[381-388] Okay. So, OCR why South only not all? No, no all everything.
[388-391] Okay. So, you are just focusing on these two only now?
[391-396] You have got that medical data set no? I have done.
[396-399] Yes. That's already done?
[399-405] That's I have completed like I have got some results and some output.
[405-415] So, you have not shared it with me? No, no like yesterday night only it has completed. So, I have stopped it because the main focus is this no?
[415-418] Like I haven't reviewed it. That's why I have kept in hold.
[418-421] So, yeah, just review it and share it with me.
[421-422] Okay.
[422-436] So, yeah, these are man the early pipelines and like if we are able to do these things, we can like, we can build a business around that.
[436-451] So, cool man, yeah. So, I'll share my experiment of what I was trying to do yesterday.
[451-453] So, you are saying a good RAG, RAG RL.
[453-463] Yeah, yeah. So, RAG RL but I just wanted to fine tune a model and I started on Hugging Face and I just want to play with fine tuning.
[463-464] Okay.
[464-476] So, the fine tuning task was to make the LLM better to find out which from which page to find out the financial information.
[476-477] Okay.
[477-499] Yeah, so, I was creating some samples, some data samples I created. So, what happened like so, it has some figures like 2.1 CR, 11 CR or 30 CR or something.
[499-500] Yeah.
[500-501] Okay.
[501-507] So, like, GPD was not able to identify those figures properly man like converting into wrong number of zeros.
[507-508] Okay.
[508-513] The, like Astra model, not the any other model.
[513-524] So, what I feel is, not sure man like how people are using these AI things for financial things.
[524-536] Like for finance, I think it won't work like you should use like some skills I think in the plugins you can upload, you can use the skills for these specialized tasks.
[536-541] You see in a chat.jpt you can upload plugins once check those.
[541-542] Okay.
[542-545] Where are these plugins?
[545-554] Like if you click plus you can see, you can see the plugin option like all the, down you can see every plugin you can attach.
[554-558] Okay, plugins is there.
[558-571] In that you should search for deep research. If you need clearly a finalized short term, like full deep depth answer, you can keep deep research or else you can keep the related plugin.
[571-579] Yeah, plugin even plugin is there, but click they are not able to identify the right numbers man.
[579-587] Right numbers because like these are not specified for such type of tasks. So, we could use some other variant models.
[587-588] Okay.
[588-596] Like these are agents, these are online agents, no. So, they won't work such efficient as local ID agents.
[596-601] Okay, so how to tackle them?
[601-618] You can use from IDE. I mean, oh look, okay, I should say this like, like there is a new term ADE. Like we should focus on those also ADE. There is new, like a new phase is coming. IDE has completed. Now people are starting ADE.
[618-628] What is that ADE? So, now if you see all this cursor and VS code and this all these, like people are using just the AI.
[628-635] So, like DE is common something like IDE. So, integrated development environment.
[635-642] So, where AI can be used. Now everyone is coming to all these agent, agent API and agent Kara.
[642-649] So, now the next term is, I think you know about this cloud desktop and codex desktop.
[649-653] So, like I think have you used those or not?
[653-661] I have used that. I have used that. I have used cloud desktop for some time but there was like privacy concerns so I deleted that.
[661-678] Okay, okay. Like those are the hypen ones. Like those are just having the hype but not like meeting the real deed. So, like ADE has developed and this ORCA and T3 and these are coming into the right. So, we should start using them for more production.
[678-684] Like the ORCA and T3 and T3. Like there are anything open source for them?
[684-694] No, like everything we can use free. Like those are not models. They are IAD. I mean they are the environment where we can use.
[694-701] Okay, environment we can use. Okay, I have kept you a photo. Okay, let's just see it.
[701-703] Just a second.
[703-704] Okay.
[704-705] Okay.
[705-706] Okay.
[706-720] These are ADE like I agent development environment agent development environment. Oh nice man. So, ORCA is a new company.
[720-723] Hmm, ORCA is a new one.
[723-724] Orca.
[724-727] Yeah, they are like 1.8 billion companies.
[727-743] Yeah, they are like 1.8 billion companies.
[743-753] So, it is like the Orca security or which one Orca?
[753-757] Like Orca AD, type Orca AD.
[757-759] Orca AD.
[759-763] Agent development environment.
[763-764] Okay.
[764-770] Like you can download it and you can use.
[770-771] Okay.
[771-773] Orca.
[773-775] Create.
[775-787] So, you see the agent development Orca.dev now.
[787-792] So these are like ran, clorecode and then parallel.
[792-797] Now with boar, hendui, and vandal.
[797-802] So these are like complete local, I would say the.
[802-803] Yes.
[803-807] And but it can run on all of those things.
[807-808] Yes.
[808-811] So what's the difference?
[811-818] Like if you see like something like how should I compare it.
[818-824] Like IDE is just like a basic beginner for just EI.
[824-827] Like AI related LLM things.
[827-834] Now coming to AD, it is totally like focused about agents.
[834-837] Like multi-orchestration and high level of work.
[837-838] Okay.
[838-839] Good man.
[839-840] Yeah.
[840-843] Are these open source or alternative?
[843-844] No, no.
[844-848] Like these are like these are every time open source.
[848-853] Like the subscription might be the API billing might be subscription.
[853-854] But these are free.
[854-855] Okay.
[855-856] Like we can use them free.
[856-857] Like we can use them free.
[857-861] But the provider should be coming from our side.
[861-862] Not from their side.
[862-863] Yeah.
[863-865] We can use our on-prem model.
[865-866] Yes.
[866-867] Yes.
[867-871] And these are really good in coding.
[871-873] We should set up the environment with that.
[873-874] Yes.
[874-875] These are not just for coding.
[875-877] Like coding is done by the model.
[877-879] These are the harness and the OS.
[879-880] Yes.
[880-881] Yes.
[881-882] Yes.
[882-883] So like how we have seen previously.
[883-887] All the CLIs and the ID is for in the ID category.
[887-889] So these are an advanced category.
[889-890] Okay.
[890-892] That's good man.
[892-898] So if we have like I think you need to say a few like developers to set up these.
[898-901] Because like in your servers are like for running those.
[901-904] Like these are Orca, T3 and Paradev.
[904-907] So the agents who can run so cool.
[907-912] Like the automation work or completing the work without taking stress.
[912-917] It will be good for yourself from your side from your server side.
[917-918] Yeah.
[918-919] Yeah.
[919-923] So I am thinking man I have an extra Mac book.
[923-924] So it's not okay.
[924-934] I'll just like repair get it repaired with an Apple center and for all these experiments
[934-935] we can use that laptop.
[935-936] Hmm.
[936-944] So I'll ensure that no like proprietary information on things are there and we can like experiment
[944-946] with these things on the laptop.
[946-947] Yeah.
[947-948] Good man.
[948-949] Nice.
[949-950] Where are you reading this man?
[950-951] I have not saw this on twitter and all.
[951-952] No.
[952-953] I am seeing only on twitter.
[953-954] Like all my followers are so goated.
[954-955] Okay.
[955-956] Share me a follower list.
[956-957] Okay.
[957-958] Okay.
[958-959] There are some good people to follow.
[959-960] Like I don't know like my previous.
[960-961] Like where you will find them.
[961-962] Yeah.
[962-963] Okay.
[963-964] Okay.
[964-965] Okay.
[965-966] Okay.
[966-967] Okay.
[967-968] Okay.
[968-969] Okay.
[969-970] Okay.
[970-971] Okay.
[971-972] Okay.
[972-973] Okay.
[973-974] Okay.
[974-975] Okay.
[975-976] Okay.
[976-977] Okay.
[977-977] 
[977-977] 
[977-978] Okay.
[978-982] So that means like if you see people keep posts, you should not see their things.
[982-985] You should see what they are commenting for.
[985-989] If you see some people will comment for some posts, you should go to them.
[989-992] From there you can see their followers.
[992-997] Then you will get the top people.
[997-998] Okay man, yeah, I'll do it.
[998-1000] I am getting your customer call.
[1000-1001] Okay.
[1001-1002] Okay.
[1002-1003] Okay.
[1003-1004] But yeah, cool man, good man.
[1004-1005] Thank you.
[1005-1006] Bye.
[1006-1036] Thank you.
<<<END_VERBATIM record=10>>>

---

## Record 11 — 2026-12-07 12:25 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-07 12:25 IST
- **Duration:** not stated in the source (the canonical header's `duration_s:` field is empty, and the body carries no timestamps)
- **Audio:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261207122532.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261207122532.txt`
- **Source sha256 (verified by me):** `e2df4eb4fa7412a912f574f68a4a801aa1f26612a5b4f08992fd3a446db413b5`
- **Source size:** 3,114 bytes
- **Transcription tool:** not stated in the source (the canonical header's `model:` field is empty)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-12-07_call_vinay_003.json`
- **Index call #:** 11 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** The canonical file's metadata header is present but every field (`source_audio`, `source_path`, `source_sha256`, `duration_s`, `model`, `transcribed_at`, `note`) is empty. The audio path above is taken from the transcript filename, which matches the recording held in `_originals_received_2026-12-03/Vinay/`.
- **Note:** This canonical body carries no per-segment timestamps. The timestamped original is `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_07976828201__20261207122532.txt` (not inlined).
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=11>>>
# Call transcript (canonical copy)
# source_audio: 
# source_path: 
# source_sha256: 
# duration_s: 
# model: 
# transcribed_at: 
# note: 

 Okay. Finally, we need all the next things what we should do in the Vault Vision and you need the report for medical dataset? Not the report. I need, so I asked you in the medical dataset to remove the personally identifiable information. So, we need to, from the exact, the audio samples which I shared to you, I need to listen to those audio samples. have you received removed those personally identifiable information from those data sets have you done that or like those are completed like i have got up to about something like a 1400 files i got those i have where you got like one like for the training part I have excluded those I mean I have removed those I have got 40 and of and I have got something like like to compare them with the gold items I think for a training part we need to compare them with the gold items where gold means the reference benchmarks what we should like I have collected some I got I got only two when I have seen those like two to each I got those for training those we need some benchmark to verify those. So those I am saying. So from where you got that data? From online. Okay. So but the task was simple when like first just remove the personal identifiable information. So this is like when someone is talking about. Those we have completed Vinay. Those we have completed. I will send those. yeah and on top of that what you did like for training and all the training like i have been making the gold uh items like to compare and to verify the benchmarks for the better results okay so it's even like have you read about reinforcement learning properly or like do know the basics and all for rl or you're just using it into i have just read some research papers and some one course in online and one course with professor that's all i haven't done any core rl so can you spend some time on that part That will be good for your learning as well. So even then because you are trained doing RL and also at least you should understand all the basics very deep. Then only you will be able to do something confidently and commercialize things based on the suggestion of AI agents. Yeah, so do spend some time on reading RL and maybe do some basic experiments also about RL. So like yeah, for this week at least spend some good time on RL. I think this medical data and all of this, once and then I think it will we not put much effort on it. I think we'll put much effort on it once the basics are clear. Yeah. So, learn about RL and I'll also read those things parallel with you and we'll discuss those things. Cool, man. So, have you noted down the action items and all? Were you recording that? or no like i'm noting down like i'm typing okay cool man like are you recording like are you having any recording no i'm not recording okay okay i have not not written so yeah let's connect once or like share those things once your laptop is ready and yes required we'll have a quick call or otherwise we'll connect tomorrow thank you man
<<<END_VERBATIM record=11>>>

---

## Record 12 — 2026-12-08 14:03 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-08 14:03 IST
- **Duration:** 358.632 s (source: `duration_s: 358.632`)
- **Audio:** `02_memory/sources/recordings/2026-12-08/Vinay Gahlot(00917976828201)_20261208140339.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261208140339.txt`
- **Source sha256 (verified by me):** `de3f9a2e90fcdb54a59100e4d8eced2b99c951e036007690085c8398606a3ec4`
- **Source size:** 5,401 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**. The source body contains no speaker labels, and the source header itself states: "Machine transcript. No reliable speaker labels. Mixed English/Hindi/Telugu speech may be mis-rendered; speaker attribution and quotations require audio verification."
- **Event record:** `02_memory/events/2026-12-08_call_vinay_004.json`
- **Index call #:** 12 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Source header also records `transcribed_at: 2026-12-08T14:35:54.842426+05:30` and the audio sha256.
- **Note:** This canonical body carries no per-segment timestamps. The timestamped original for this call is the whisper JSON at `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_00917976828201__20261208140339.json` (not inlined).
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=12>>>
# Call transcript (canonical copy)
# source_audio: Vinay Gahlot(00917976828201)_20261208140339.mp3
# source_path: /Users/srujansai/Desktop/VS R&D CP/02_memory/sources/recordings/2026-12-08/Vinay Gahlot(00917976828201)_20261208140339.mp3
# source_sha256: 30834bc9511dd8b282b1b1a49e3f4df813b596b74e95b609824208f8ed831fd4
# duration_s: 358.632
# model: mlx-community/whisper-large-v3-turbo
# transcribed_at: 2026-12-08T14:35:54.842426+05:30
# note: Machine transcript. No reliable speaker labels. Mixed English/Hindi/Telugu speech may be mis-rendered; speaker attribution and quotations require audio verification.

 Hello Vinay. Hey hi Sujan, how are you man? Fine man. Man, you mentioned that you will be sharing that sample data sets of the companies on which you are running that RAG RL. Can you share those files, like the test data sets which you have prepared? You were mentioning that you were testing them on like 19-20. Please share that. Please share in sometime. We are also doing some other experiments in parallel. So, we will manage all of those things. Some also like good approaches we are seeing. So yeah, we will mix man all of them. Okay, I can help out. Yeah. Please share that. And how everything else is going? Everything is good now. My laptop is fine. I am working. Huh? I am working. I have also made this medical data sets the second part. I mean the second part. Okay. I mean the second like first ones I have sent you know, 4 audio calls. Yeah, yeah. So you mentioned there were some issues in that. Yeah, then we are having 16-11 times of overlapping. Like that it is not clear. I think you know Bengali, I know what is that language? No man. Yeah, I know this is Bengali but I don't know Bengali. I don't know Bengali. Okay. Okay. Like you know. No, no, I don't know. I don't know only Teligo. So it has tested and it has only up to 11 to 12 overlapping. So it's not ready. So what do you call overlapping? I mean like you said to remove that personal data. Personally. Yeah. Like there are many more points where the personal data is there but almost we have decreased it to 11-12 overlapping we are having. So like what you still not got like what is the how do you define the overlapping? It is still we are not able to remove it but but the personal data is open overlapping between the removed audio like between the removed audio. Okay. Got it. It is still overlapping. Okay. So why do you like find out like so was the AI model not able to identify like what's the exact personal data? Like personal data is not something like if it is a numerical and also bits we can remove numerical but it is something like. Name or something? It is not we can't define very clearly and exactly if it is a personal data or not because if it is something like more voice and more frequency we can remove noise to see if we have a call how noise cancellations removes because of the frequency. So how you are approaching it? So my approach would be how I would approach this is I would have this script first for the script and with the timestamps. Yeah. So like nearby timestamps. So and then I'll create a pipeline where like these so first from the script I'll identify which call things I need to remove from the audio and then I'll map it on the timeline. So when these words are exactly being spoken in the timeline then from that particular timestamps I'll remove all of that. Okay. Like if you see when I like this is something basic I mean not basic it is something like it will call like something direct approach. Like if you go like this it will take more memory more time and more space. Yeah. It will take time that's why but it will be so good. No. It will be good but the main thing we need to solve is the time efficiency and the memory because this model what we call that is a brute force if you see brute force I think you know brute force approach it will go it will get the output but it will take maximum. Yeah. Time maximum. It will take everything maximum but output will come but it will be good for 10 minutes to 5 minutes cost but if you go long and more complex it will get a struggle that is why. No I understand your point but what we can do so we need to then parallelize time. Let's say we have like 5 audios yeah. So we need to. I got it. I got it. So divide and do parallel way. Yeah. Like one like do one time properly then see like how much memory and all are doing then we can like maybe there might be some steps sequential or some parallel so we can make them parallel and sequential combination of both based on which step is taking more time and then how we can like scale it and make it much more efficient. Okay. So the quality would be much more better. The approach which I suggested. I should have I think spoken it to you on the day one only. I thought you might be doing it like that only. Okay. So yeah try this way. Okay. So because we have already done some video analysis on this type of way. They are mentioning now. So it works good and it helps identify all type of information from the video and so like video is like image plus audio. Yeah. Audio so it will definitely work. What about the RL? RL you need the data what I have used for training. Yeah. You mentioned that you have like sample data. I'm having evaluation. Yeah. So just share a folder and drive. Okay. Yeah. Okay. Cool man. Yeah. Thank you. Yeah. Thank you.
<<<END_VERBATIM record=12>>>

---

## Record 13 — 2026-12-09 14:07 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-09 14:07 IST
- **Duration:** 1584.072 s (source: `duration_s: 1584.072`)
- **Audio:** `02_memory/sources/recordings/2026-12-09/Vinay Gahlot(07976828201)_20261209140740.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261209140740.txt`
- **Source sha256 (verified by me):** `7b04bb9edaa92dc01e5c69515b9c7bdeb86a3e7ee236ce2b6963fd215d0b12c4`
- **Source size:** 20,034 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**. The source body contains no speaker labels, and the source header itself states: "Machine transcript. No reliable speaker labels. Mixed English/Hindi/Telugu speech may be mis-rendered; speaker attribution and quotations require audio verification."
- **Event record:** `02_memory/events/2026-12-09_call_vinay_005.json`
- **Index call #:** 13 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Source header also records `transcribed_at: 2026-12-09T15:22:09.286139+05:30` and the audio sha256.
- **Note:** This canonical body carries no per-segment timestamps. The timestamped original is `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_07976828201__20261209140740.txt` (not inlined).
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=13>>>
# Call transcript (canonical copy)
# source_audio: Vinay Gahlot(07976828201)_20261209140740.mp3
# source_path: /Users/srujansai/Desktop/VS R&D CP/02_memory/sources/recordings/2026-12-09/Vinay Gahlot(07976828201)_20261209140740.mp3
# source_sha256: e4ea65f90f2e4631652ee42dff6d0d339704d6d52948e34efbdd5c36e45317a1
# duration_s: 1584.072
# model: mlx-community/whisper-large-v3-turbo
# transcribed_at: 2026-12-09T15:22:09.286139+05:30
# note: Machine transcript. No reliable speaker labels. Mixed English/Hindi/Telugu speech may be mis-rendered; speaker attribution and quotations require audio verification.

 Hello Vennay. Hi Sujan. Hello Vennay. So all of your requests are clear to my LECTIC team. Okay. And so yeah most of these are already done. Only the NVIDIA SMI now. So I think we need to restart the system that will also for like solved. But rest all of those are okay. Done. Like you can take this system. Okay. And yep wanted to know what's going where you are in terms of your experiment and all. In experiment like I have medical data set I have sent you the recordings no. I have also having the second version of recordings. And the main part we should do is training. So it's a continuous automation like we need to find more data and the training part. So it's over. I will send the second version of voice also. I mean the recordings for blank recordings. Okay. Coming to the south. Okay. It's all set up after come like I will take the access and I will run it. And coming to the rag thing. So I have completed I have mentioned no like our status is a. Yeah. From the 60th. So yeah. First of all the you didn't answer it properly. That you had all the documents but you mentioned that it took directly. So while you were not able to answer that properly. I got it when I like I haven't downloaded it manually because it takes more time. So I said it to download. So it has downloaded in temporary file. So I haven't seen it in this folder like the main folder what I'm working in a laptop. It takes me like that also. I'm not here like I'm also listening for first time like we can download files in the temp folder. Yes. Like that is where that is where they done because you see every CLI and all this they take some extra space in their memory. They it won't be seen in even in the find finders or folders of the laptop. That is where they work. Okay. So they all work in temp memory. Like a temporary or like when you in such a way they will be having some spaces in the disk. So it won't be available for us to see. We should ask you to give the location manually so we can only see it from the terminal. Okay. Like if it has downloaded in the folders itself or what happens is it will become bloated and if you want to send like a files to the GitHub repo it will be like more time and it will take like we won't upload in GitHub but the main folder appearance they won't keep there. That's all. Okay. So like because if you see the main part is training not getting the data no so they will keep all this type of data or whatever we kept a prompt or some data which we are not willing to store. It will store in temporary until the project span or until the task is completed. They will store in temporary and they will delete those after the task is completed not instantly but after some time. Because the project workspace is what all we need to see and what all we need to share or what all we need to work on. So that's why they won't keep those there. Okay. So nice. So what are like where we are in terms of the experiments like you mentioned like the technique which you also added it improved the accuracy you were doing that experiment on other like 19-20 firms. So what were the results of them and like if we feel like it's working really good so we can try it on maybe larger scales. Yeah. Sure. Like I think the RAG RL we can make it good because I have seen I have read more things like the financial due diligence like it's not the part like we can do RAG RL alone and also the due diligence but mixing the combination of both can work better because this like if you see I have seen about RAG and RL both combination of work it has came even before one year from 2025 but integrating these both there are only few people really few research papers in the past one month like after the professor has kept this research paper there are only few people working on this so we can pick up faster Okay but RL part so initially you were mentioning that was not like working but yes because yes because it is the first time first like experimental where because there is no event approved so that is what we are doing so if we change some modifications and see some other variant of tests if it work we can go. Okay so to make it work for the finance part like you included one another layer that you did from your side classifying those and I have finished so and from that you are you mentioned now like we are getting like all correct answers from the second method only on the new modification of RAG thing so I am still not okay okay like something is like a normal way and RAG way and RAG plus the like training it after retrieving like that is the thing we haven't proved yet but the RAG in the new method is a good like what the paper suggests it is good okay and RAG in the new method we like take the inspiration from the paper itself only hello so I just wanted to like have that understanding the RAG with the new method so what exactly is this and we took it from the paper you know so the RAG with the new method the new method from what I remember is the RAG which like we put all the data into the model first itself and then ask from it or what was that I forgot about like it's like two types of ways like what happened is like the professor has used Kimi yes so we are using another model uh when so we are comparing those both like how it is evenly doing well as compared to that no like but what exactly we are doing in the new method for that RAG is basically like you create embeddings and when you put a query you you also create an embedding from this maybe extend the query and then you find the similar embeddings from that yeah you know and then you do some ranking re-ranking and all so I just wanted to know like what exactly we are doing in the new RAG method which you are mentioning you're asking the methodology and the concept yes okay now like I have noted it down but I will say in raw terms so if you see so we have made some certifier if you see a certifier I have made a certifier version 3 like that is the main engine like it is something in a python script you can see enough of a python script okay like that is where the main code runs okay hello but what exactly is happening inside that hello hello hello hello when I am coming out from okay when these things should be we are running those experiments where like in a week it should be on your tips okay are you able to listen now yeah definitely something like what we have done is uh it's like like um while giving the output we will be doing uh like uh there will be between there are five four methods in the process but in those two methods in a like comparing like two methods and two methods keeping aside in between those we are using something like cross encoder re-ranker okay this is like the multi vector cross encoder re-ranker or like that is a normal uh what uh people will be doing but we are doing a more something like a small like a pre-trained uh cross encoder like which is all like which we are already having uh uh like many people are using but it is some uh pre-trained one which we are using only specifically something like 18 re-ranker like 400 m model like 400 million parameter like modern beret models like which is in cross encoder like using this what exactly like the cross encoder does like uh so it helps in like we're saying in managing like uh like encoder what it does is instead of giving it uh on just a belief of this it will re-rank it again so that uh the confidence and uh something like what what can we say like uh accurate more better okay so cross encoder we are uh training like we are using it we are using this small uh pre-trained one inside this methodology i mean this is a five-step process okay so that so after like you have the embeddings already let's say the simple rag does find the like let's say first 50k or something similar chunk but with those similar chunks we are putting another step of cross encoder who is checking and providing like re-ranking them again yeah okay you know like the main thing from the project is like if you see the traditional retrieval ways where uh like these are query embeddings are static or an encoder weights like those are weights which are frozen those can't be changed like what these small uh pre-training and encoder things are coming to air is what uh where the base uh like uh what comes is they can they can change and they can update like during the inference like during the process like if you see how normal traditional way goes is they will use this cross encoder mode like a encoder for re-ranking and they will use the same thing which is already frozen like frozen means it won't change on the like after every simple update they can't be changed but here coming to the uri how where the weight can be on the fly like during the inference or during the processor on every query it can be changed something like if you take some batches of 20 or some batches of 10 like on every query we arrives we can uh on the every retrieval and every judgment we can improve it uh on a large scale and how we are improving that like the something like if you see these are r motorization that is the main methods are has used on the long model like sar use it and we have exactly implemented that or like so that is the main method sar has proposed okay and we implemented the same method and with that we are getting it is a new method like it is not available such uh like it's not established such a depth in the current market so everyone knows it so that's it is like something like if we found a new method so that is what sar has founded a new mother that is what we are implementing and trying it to prove okay so this is not an established method and even not looking production side to offering to the customers that is what we have an edge to girlfriend okay then we have also so like so and you are saying that we have also proved this yeah oh no like a little bit that's what we need to like that is the thought step no like uh something like the reasoning teacher done on it like how the reasoning model prefers the document to be ranked for the domain like without needing heavy reasoning like it it will prefer uh in which way the documents or the users need it in that way it will re-rank it like it will be ranked on the domain like instead of having a high reasoning models like it will it is the adoption loop so based on the like every retrieval how like if you see rl like from the human feedback or very failed rewards how these all have given uh edge to the ai or the reinforcement learning loop in such way here it won't be focused on only one thing like on some heavily trained model it will uh prefer them on every ranking it will prefer what the user is expecting what the user is wanting in such way it will adapt on every loop on every loop it will adopt okay okay i'll send the entire uh uh i think i'll just read that okay i think the paper itself is the paper itself is so new in a way yeah i totally understand but like the only thing i would recommend you to uh like once you have this kind of clarity now like the traditional rag i was able to imagine you and like in one line or one and a half line i was able to describe you like what is happening so when you are working try to have that kind of understanding and imagination of things okay like what exactly where it's happening what portion where how things are moving and then only you will be able to catch something you know like let's say here the professor mentioned but you need to develop that sense like when we are trying to solve a problem where what are the different parts to it and when you also start imagining like what's happening there now so then like you will also see a stark difference in the even like outputs here so i think you're going in the right direction only but your understanding of things can be just in just conversation so from our conversation i would say that you did the experiment but your understanding is still is not fully clear what exactly what you got it means my intuition is not excellent as you yeah so you need to start developing that it's okay like you are doing and not but to start like working on that part like we before firing your agents now this picture should be in your mind that what my agent would be doing from this or similar to this and from that what i would be getting okay we need not to depend on agent and if you are something not like something is not clear in your mind like we can easily understand from llm itself maybe maybe maybe if it's a tough language or some very complex scientific language uh it can be built better now so when you start developing that image in the minor uh then you will see like the great difference in the way you approach problems and come out with solutions. Yeah so I'll just think through it like how you can also develop I'll share some reading materials also if I find it but this is the way like you are able to solve problems. So if you need to solve like actual problems so that level of thinking is required otherwise you will never get the confidence that what I'm thinking what I'm doing will it work or not. But if you have that thing in your mind working so it will definitely work. So yeah it's a learning journey for you. You're quite young so you'll learn by time but they are giving you some direction like how to do that yeah. So yeah try doing that and share me that note. Just spend like 10-15 minutes on because you have I feel like you are doing something in the right direction but because you don't have that clarity till now no. So I'm not confident to be very honest. Okay. So because if you have done something parallel you know so you are fully confident you'll be able to explore in those things in very simple words and you'll have like full control of ease and everything there. Yeah. Okay. No worries man but yeah good good experiments and good direction even like filling up these things single-handedly with ease and all still is good man. Not that easy what you are doing. So but I'll always try you to reach your best potential. Okay. So cool man you had lunch or all? Hello? No. Hello? Just asking do you have had you had your lunch or not? No no I ate breakfast late. Okay. And how is everything at home? Everything fine when I... Are you taking out some time for your fitness going out or something? I will be doing in the morning and evening both. What exactly you are doing morning and evening? In the morning I will do so I will be doing my lunch and evening and evening. So I will be doing my lunch and evening. Nice. Nice. So yeah these are good habits man like these keep you uh very fresh and energized man. Then only you'll be able to put your good intellect into your work. If you like don't do exercise or take care of your well-being then you'll be able to put your good intellect into your school. So yeah I will be doing my school. School man. Okay man. So and when you will be back in Ahmedabad? When is your session is starting? What will I? When is your college is starting again? When the college will be starting on I like I will be second when I, January 2nd. Okay. I will be there in early Jan. Let's meet. There might be I will be shifting to Ahmedabad. So we'll be meeting more often. Okay okay like you are not in Gandhinagar? I am right now in the Angla hall. Okay. Okay. So I was just a few months but I feel that I should be there in Gandhinagar for a minute. Okay. So we're still deciding but there are high chances that I will be there. Cool man. Yeah so give me that note. So I just want to and might be if you have recorded this so you might have get an idea what exactly I'm looking for. Like how, what's happening here, what layers you are changing. Like the main thing is like you see the idea itself is new but the idea can't itself be in a commercialized or can't be getting into the market but we need to see in which way it could be offering us to sell or get some clients from the business side, financial side. Yeah. Because if we are able to get that with food accuracy and so yeah that will help a lot of financial actually. Like from yesterday I have started like yesterday I have thought like it's not just reading this paper. I have seen who else have written these papers and who else are exploring then I have seen it's not just RAG RL and ERI. There are many URI, CRI, there are many new concepts in this reinforcement learning people are exploring and trying to prove. So I have I have said like I have started on some another research loops like seeing in which always it would be best for commercializing. So I have run it in a loop I will be seeing it later. I will send also it for you. Like the loop setup can you show me like if you know maybe in around like 4-5 pm I just want to look at your setup and Nothing minute like something like it's not prompt it's not prompt it's a protocol you should mention it clearly give me a protocol so if you see prompt prompt is something like Can you like make me do it or I will just I will just say now just you understand it you can you can clearly figure out what like if you see like I will just compare with our relationship like what we have instantly done is you and me as a me as an intern and you as a manager so you just told me on task and I will just complete it and I will give it so comparing this with the current AI you are the user and I am the AI I think you just ask me to do your work and if to automate this I will just give a prompt so you will give it to AI and AI will complete it so what you are saying is something the prompt will say to AI so it will complete the work it will just complete the work as intent or some small task but what you are doing is it's not a prompt it's a protocol it's a cycle so you should ask it to understand what your intentions are and what we I need to do and what I need to get in and continue something and you ask it to give a protocol not prompt okay ask it to give a protocol I will just okay I will just send you how I have started this media cell okay I have also kept a name so for this media thing it's media cell I have kept it name name I will send a protocol send the protocol what I have like I am doing in the local but instead of just relaying and local I have also doing some online research so for that I have divided it to two phase local and in local we are having local agents and idea but we will get free agents in online now like for some so I have made it to give me a protocol so they will also give their output and then we can merge it all this and make final report like for you and giving you like giving what all opportunities we have for this like I have started opening open a and anthropic and these all there is no potential man for these we can't directly contact them or those but we have many plenty of more options okay go to them so I have made it a protocol so protocol is something like how we are doing like we are seeing something like uh something like uh you have said man I think I will understand it's best like when you just show me I think that that way I generally grasp things so quickly okay so might be like we connect around like 4 5 pm and you are free for like 10-15 minutes okay yeah I'll just have my uh lunch and feeling with Andy okay okay yeah is there okay no 4-5 pm are you available now okay cool man yeah I'm gonna see you then thank you bye bye
<<<END_VERBATIM record=13>>>

---

## Record 14 — 2026-12-09, start time not stated in the source — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-09, start time not stated in the source
- **Duration:** 73 mins (stated in the source header: "VIEW RECORDING - 73 mins (No highlights)")
- **Audio:** no local audio
- **Source transcript (copied verbatim from):** `meetings_vinay/dec9_meeting_transcript.md`
- **Source sha256 (verified by me):** `d7c872b5bdd84d88a1fe8c37cc3bbd942caab97a504ed88c6af75a518fb79d63`
- **Source size:** 58,627 bytes
- **Transcription tool:** no ASR model named in the source. The source header carries a `fathom.video` share link; the event record `02_memory/events/2026-12-09_meeting_vinay_006.json` describes the file as a Fathom-provided speaker-attributed Markdown transcript with timestamps and generated action items
- **Diarization:** none — there is no audio for this meeting in this control plane. The source's block-level speaker labels are machine-generated, not acoustic diarization.
- **Attribution caveat:** This record has no audio in this control plane, so nothing here is acoustically verified. The block-level speaker labels in the source are machine-generated, not acoustic diarization, and the event record for this meeting states that no audio review was performed and that unclear names and technical claims remain provisional.
- **Event record:** `02_memory/events/2026-12-09_meeting_vinay_006.json`
- **Index call #:** none — the index lists this as one of the two transcript-only meetings
- **Note:** Transcript-only meeting — no local audio exists in this control plane. The Fathom share URL in the source is a link, not a stored file.
- **Note:** The same bytes are held as an immutable copy at `02_memory/sources/transcripts/provided/2026-12-09/sync_setup_evals_bank_transcript.md` (verified byte-identical, same sha256). The Fathom summary at `meetings_vinay/dec9_summary.md` is a secondary generated aid and is not inlined here.
- **Note:** Ordering note: the source states no start time. It is placed after the 2026-12-09 14:07 call because the portfolio's own sequence numbers put `2026-12-09_call_vinay_005` at `call_number_in_portfolio_sequence: 13` and this meeting at `14`. That is ingestion-sequence evidence, not a stated clock time.
- **Body handling:** source file ends **without** a trailing newline; exactly one newline was appended after the body as a line separator so the END marker sits on its own line. Nothing else was added or removed.

<<<BEGIN_VERBATIM record=14>>>
sync - December 09
VIEW RECORDING - 73 mins (No highlights): https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh

---

0:00 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  All ADE is the agent development environment. So I have started using these ADEs. So this is Pesio, T3, and Orca.  So the best possible, like, to adopt Goodly, I am using this Pesio. So here is where I am doing RAGRL and Medical Dataset and South Project.  And I have started the medical cell also. So I have created this VaultStack Research and Development Control Plan. If you see, so when I, like, instead of me saying, if you ask, like, what do you need clarity, can give you, because there is much more to say.  Hello. Hello. Sorry, sorry, man. I think I was on mute. So I was telling like, what is this south project?  Okay, this is the I mean, I haven't changed the name. It is a VaultVision. Vision na? Yeah. Okay.

1:21 - Vinay Gahlot (VaultStack AI)
  So previously I used to do in cursor.

1:26 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  So this is how the setup looks. And if you see, I'm using open code. I will show how this cloud loop runs.

1:38 - Vinay Gahlot (VaultStack AI)
  Okay, so in, so right now it's grog build, not cursor, I think.

1:42 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  No, we are having also, ah, I know internet. Like I'm saying in the interface, like I'm using cloud and grog previously I used to use this.

1:54 - Vinay Gahlot (VaultStack AI)
  You see here, you can see loop.

1:55 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Yeah, yeah, loop. You know, loop. Yeah. I think I am out of my subscription, so I am not using it, but I will still show.

2:06 - Vinay Gahlot (VaultStack AI)
  If someone does not have a subscription, then how they can use it? No, no, they can't use.

2:12 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Can we use our open source? I think we should change it from the backend, okay, I think we have...  You have the SSS access, no? I think I haven't tried it because it will disturb all its backend, so I haven't used it.  With open code, it has access, so I have used it for it, but not for these projects. Open code also, we can, like open code also, I have a lot of open tools now, free models.  Okay, okay, if you see here... Okay, Vinay, if you see, if you give a task for it, and if you just keep a loop here, the loop, okay, slash loop, slash loop, and if you send it, run for 24 hours and complete the task, like what it will do is, if you after, it will make sub-agents, like Vinay, I think I'm not having the subscription, so I can't demonstrate it now, so that's why I have, not an issue, okay, so that's why I have stopped, stopped this, and I have been using this new ADEs, I have stopped using IDEs, you see, will show currently, I will show currently, if you see, it is running, so I think this is the best platform for you and me to use, because if you want to use this cursor and grog build from the starting, it is taking more time, so now, these ADEs are literally so good to use, if you see, I will just show something, okay,  Okay, I will just give the call recording to it, and I will say update, okay, you see the real, I have just uploaded the call recording, okay, okay, before it I should say like it won't work for everyone like this, how should I say this?  Okay, Vinay, if you see here the protocols, you see this is not a prompt, it is protocol. Okay.

5:07 - Vinay Gahlot (VaultStack AI)
  Okay, I will say to write some protocols and give me the setup.

5:11 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Like I will explain my, like how I, how I need to run the automation and how it should replicate or how it should help me or how it should make me to learn and how it should evolve, self-evolving.  I will just say to give the protocols. So this is not a prompt, you can see, you can see the steps here, see how to understand the, how to understand your perspective.  Like I should link to your ideology. that is why I have sent you to keep a section, how I should connect to your perspective.  And here it is the main, so I have created this BSRNDCP. So this is something like VaultStack research and development control plane.  So like if you see what all instructions I will be getting from you, it is not something related to one project.  will get three, four multiple projects from you. So, so I have set up this like control plane control plane okay if you see here you can see the setup if you see this portfolio memory so you don't think you should do like this just say say to set up what you are doing if you say it idea and ask setup is the main thing to set up the memory this is the workspace for what all I am working for these four projects okay this I got medical data so you just understand the names you can you can set up ask yeah Ask the AI to just explain your idea and ask it to give an setup so you can set up in workspace and from there you can work so it will give a zip file then you can come and give to an agent here so if you open an agent here that's all so here why these ADS are famous because you can use multiple providers if you see cloud code you can't use in open code you can just use providers only which are compatible with open code  But here, if you see, I can use Copilot, Codex, Claude, Antigravity, Hermes, GLM, Minimax, okay, other than OpenCode, okay, other than OpenCode, can use Hermes, GLM Agent, Antigravity, and I have recently found out this free LLM API, so it is the main thing where people are using, it has some 80, some 80, some up to 10 billion, 10 billion, it is giving free things, I think you need to set up this, it will, all agents will coming from one API key, I will show all those models for you, so free LLM API, free LLM API, just to see it, think, if you are using cloud subscription, okay, if you don't want to ruin the cloud subscription, set up into OpenCode, okay, see here models,  Okay, just see how to set up free LLM API, one minute, I will send it, I will send it one minute, I have Omnidout also, now Omnidout also, it's the same thing, but Omnidout I think it's not working that great, that is why, like, that is not my first recommendation I have got to use, so that is why I'm using this, okay, simply you can just type, I'll share my screen, or No, no, no, you can just see the, in YouTube, you can see a simple video, 10 minutes, you can set up it, and if you see, okay, I will show how it works, are you able to see here, yes, I am able to see, all these models I have set my, I have set my AI to set up, so I'm having
  ACTION ITEM: Set up Free LLM API; configure OpenCode/ADE w/ keys, rate-limit checks, top-model harness - WATCH: https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh?timestamp=529.9999  Some recommendations, how the model should be, you know, the main thing for me is reliability, where it should rely on my sources clearly, so that is my main perspective and also intelligence, so if you see here, this is the main interface models, here you can add keys, okay, I will send you this screenshot, first try to set up all these models, you can just get all these keys free.

9:25 - Vinay Gahlot (VaultStack AI)
  So, have you, like, so for setting up all, have you used Claude or something while setting it up or you, No, no, no, no, normal models, No, manual.

9:46 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  So, that is fair, for open code, everything, for open code, it is simple, you can, you can just go here, if you see.

9:54 - Vinay Gahlot (VaultStack AI)
  No, no, I use open code, but I am just asking, like, you just, can we set up. Can a command to OpenCode to set up all these things?  No, yes, you can just say it. That is where I have understood I'm wasting time and I have gestured to set up.

10:08 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  That is where I have, for NVIDIA and OpenCode and these all I have set up manually, then I thought as this app is installed in my laptop, my OpenCode can have access to this, I mean, backend.  So for every time I said to, for every day I'll say those two check the status and disable what are the keys having rate limits.  You see here you're having rate limits of all these. Like, when they're out of limit, it will show penalty, then you can disable those.  So today I have disabled these models, so it won't make my sessions run out. Okay. the main thing is first you need to set up this free LLM API API, then coming to OpenCode, you can use OpenCode normally, but now I'm.  I you to use this PSEO, PSEO or Orca, I think Orca is best for you to go but I haven't started it is it, I think for you it will be better to use Orca because here we'll be having a bot, so like instead of how I have set up here control plane, like I have given it all instructions how it should help me to manage all these projects, you can directly set up your bot, you can see bot, its main purpose is to, control all these projects, so currently if I kept all in automation, I will stop learning, so I am using PSEO, okay, I will send this app, so that's why, so you will listen, because it's so autonomous that you will stop learning, that's why you're using PSEO, yes, yes, so that's why I have stopped using Orca, because there is nothing to learn, so I have currently stopped Orca and I'm using PSEO, where here everything  It's a bit manual, okay? Okay. So the main thing is, first, before getting into this, you need to ask it to give the setup, like how you need to automate your work, like how it should help you, in which way you are, just ask the name, let's explain how you want to go and how you want to run, you're mentioning the loop, how you should automate it continuously, say it, like how you are willing to automate it, where you want, like, continuously monitor it, main thing is, set up, ask it to give the, give it the setup.  So what happens after, like I need to search for the setup when I, it is somewhere in my charts.  So. Ah, here we may, if see this, handoff. Ah, I got it. If you see, this is the entire protocol.  Okay, I forgot to mention. I have developed my harness, no? So that is the main thing where I can do all this flawless.  So I have developed my harness, Hack7Harness. So I have sent you those 30 plugins and I should show my harness idea.  I will show you all my harness idea. If you want to ask it, you can adopt this. It will help you.

13:54 - Vinay Gahlot (VaultStack AI)
  So you are running your harness from your phone?

13:57 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  No, no. The photo I need to send. If I need to explain, it takes more time. Okay.

14:31 - Vinay Gahlot (VaultStack AI)
  I will be sharing those two photos.

14:35 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  I think just by words, NEA could understand what the main hardness would be. Are you able to see it when I sent you in the water?  Yes, yes, I those two photos. Okay. For better pre-setup, the harness is good, but instantly you can make many harnesses, so I will download the zip and I will show what I have, okay, the harness setup is downloaded, okay, okay, if you see, are you able to see here?
  ACTION ITEM: Send harness/control-plane zips + model screenshot to Vinay - WATCH: https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh?timestamp=910.9999  Yes, I can see that. Okay, what happens is, I set it to set up the harness, so this is the, like, it is uni setup, you can use for any project, anything, you can see how the first folder is, it will store all the governance, if you want, I will send this, like, don't use it because it is based on what I am doing, if you want to modify it, modify it, I will send the zip file.  I will send you, something from scratch, so, just, like, give it reference, what you are actually willing to, like, ask it to explain.  This is the setup. The setup is for managing all three, four projects. Instead of a bot, what I have developed is this harness.  can see it. The main thing is setup for automation. The simple thing is, if you want to use a dedicated Grok CLI or Claude CLI, you don't need to worry about this.  If you are willing to keep subscription, you can use Claude or all those. No, I don't want to. This is subscription.

16:32 - Vinay Gahlot (VaultStack AI)
  I'm not sure, like, every time, how much we can talk about the research sort of thing.

16:36 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  It will be limited to only one platform. It won't be from a cross-modal context. So that is why I have been developing this.  The first thing is harness. Harness is based on your personal thing. Have I said, okay, I have sent the harness and also the setup and from there, like, these are the pre-things, but from here, continue.  Continuing the main thing. Okay. I said, I will show you how the protocols work now. Yeah. So this is A2A protocol or what kind of protocol?

17:12 - Vinay Gahlot (VaultStack AI)
  So this is just a protocol, like how to complete the entire task in an automated way or in a continuous way without stopping.

17:23 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  It will continuously evolve and it will continuously give me the report and it will explain me in all multi-way.  Okay. Okay. What I have downloaded previously, VS Control Plan stack, handoff. Okay. I think if you read this, you can understand.  Okay. I will also send this. Okay. I, you see these both are a harness, which is totally personal. Okay.  So you created a harness specific for the three projects that we are doing here.

17:57 - Vinay Gahlot (VaultStack AI)
  For anything, for any project or for anything.

18:00 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  To not get such type of errors again and again. So that's why I have created this harness. This is the process like it will first do a council on Kang, and it will go in a hierarchical orchestration.  And it will, for every aspect, it will go research in an integration way, not in parallel, but it will integrate all its sub agents.  And then the main thing is skills and ecosystem where people have already would made some skills popular. So such type of skills it will be using.  And then the harness and loop engineering. So harness is the thing where it will be like an organization or some community, like how it how you are willing to work or how what is your process in which way like you you sometimes say, like a go in and deterministic way, go in a focused way.  So such type of things do not neglect. You can mention all them in harness and loop engineering. And then graph engineering.  is something like, you want to go in a stack way, not only after this, you will be going into this, it will be something like, it will go in all directions and it will find the best way and then it will start from there and then dual layer integration is, so we are developing products for software helping, so what I have thought is, instead of using the plugins only for helping the development, it could also help inside the product itself.  So, these are my personal intelligence of harness and this is the setup. Okay. Okay. Now.

20:03 - Vinay Gahlot (VaultStack AI)
  Man, how much time it took you to build all of those things? Years.

20:09 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Years? Like from last year, September, I have started this Vibe Coding, and from there, have, you see, I'll show you my drafts, I have cleared many of it.  You see, all my projects? Oh man. Okay, these are the initial adopter. is something like it will adopt to every item in the agentic era to what you're building.  will only adopt only such type of things. And eternity is taking the, like you will stop at a level of your project.  From there, it will take it to in higher stage. Omniverse is something like which fills the gaps between you and the developer.  So from From these, all my artistic raps and ideas, have finally developed, thought to develop, I have got an idea and I have developed this control plane, now I finally, my final project is Muni, so I haven't still started this, so it is like totally me, totally me, and all this intelligence, so my mind, I think you know the word Mati, you know Mati.  Mati means, yeah, buddhi, not buddhi, intellect, like taking the buddhi into action, it is a pseudo-transport, it is not static and it is not kinetic, it is a middle, it is beyond, like it is both, so that's where like my mati and also the action, what all this control plane harness and all this, he will be developing this, so that it could totally replicate my ideas, because we see, we might type many things in the, all the charts.  So all those charts, inputs are our memory and our remains, so from those I'm willing to train it in the future but not now, okay, I have sent you the harness and I have sent you the setup, now I need to say you the protocol, okay, yesterday, okay, you have given me about this, okay, so medical, so what a general thing you ask it is, find these places of data, asset management or this research roles, where we can find those, if I just type some idea and send it, what basic level is, I will just explain it, it will give answers, but instead of it, if you explain the raw concern, what you are willing to do, it will ask it, give you a prompt, will give to other agent or some deep research, it will give almost this much type of prompt, only this much, I mean one page or two.  But I asked it to give protocol, so what the protocol uses, it's like entire instruction, so I have explained what all I need, and I have said it to write a protocol, so I will get the information from online, so already the offline models has developed, here if you see work, the A agents work, B agents work, C agents work, D agents work completed, but I can't rely on local, so I have said it to make a protocol.  You see, what is the required outcome, so start with OpenAI, Anthropic, Google and Deep Seek, so variant A, variant B, and how my final output should I need, I need all the list of all the people, I think in which way I need, like I need the NMD file which has contacts, and CSV file like this, like Excel, like Excel access, know, the sheets.  Like CSV is an excel format. Yeah, yeah. And then outreach, like how should I outreach them, how should I verify them and the non-negotiable rules and then how to contact them, like contact classification.

24:17 - Vinay Gahlot (VaultStack AI)
  all like, so the protocol generated all of them automatically or like protocol is something like you have already defined or like.

24:25 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Ah, like I should explain it now, I should explain it how I want, what is my outcome, the word itself can understand when I like prompt itself.  means a short task, protocol itself means end to end completion. So if you make it understand what the protocol should be, if you just type about protocol, it will give a basic protocol based on its trained data.  But if you clearly mentioned what the outcomes are, where you should reach, what is our main intention, it can understand.  And from there, it has written master schema, how the rules and how the wordings and how the high, medium, low.  The confidence where is the first priority. And here if you see the protocols, I think my ChatGPT is already having my memory.  I will say every time to store my memory. So that's why it already has my Hack7 and also the setup idea.  So that's why it gave Agent1, Agent2, Agent3. Agent1 goes to the Frontier Labs and the Agent2 goes to the global market to reach out like all these main platforms.  And then Agent3, it searches mainly about audio, music, and media, and native companies. And it will give output in these type of MD files and CSV files.  And Agent4 goes to a regional, like instead of going to direct global, it will get into India, Asia, Europa, and such way.  And Agent5 is something like independent verifier. It will remove all this and it will go independently, see that duplicates so that it will get only one and one of  So from there, so my method itself makes the final output good, Vinay, so what I will do is, I will make this protocol run by three, four, seven agents, I will also show it, seven agents, and I will bring all those, so here are two phases, generally I used to come from online, but here I am already having the setup, so I am doing from local and also online and again managing them, and here is the main thing, prioritization model, so where we should prioritize the first thing, these are the rules, P1, P2, P3, and where I should hold on, and why I should reject, and finally, this is the merge protocol, after getting all the outputs, where, how I should merge, so this is the protocol, and I will show the outputs, how I got the outputs, you see, these are the all online agents I have searched today, which will continuously run for 20, 30 sessions without giving break.  So how, like, and where they were getting tokens, free LLM API, free, these are free, these are online, no, they will get, they will give us a free, okay, I will just show Servum's output, so I think if you see, MediaSell Pro, this is here, okay, this is MediaSell, okay, okay, this was Servum's new model output, Servum also provide some free API, yes, yes, yes, you see, we got some companies, oh man, there should I look back, hmm, you see, the protocols, results, are you able to see when I, OpenAI to hold, Anthropic to hold, so,  So in such a way, instead of, I'll show how it runs. If you see here, like what it has.  also controlling your browser also.

28:10 - Vinay Gahlot (VaultStack AI)
  Hmm.

28:11 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Yes.

28:15 - Vinay Gahlot (VaultStack AI)
  I have not enabled those permissions for like any of these works. Okay. Hmm.

28:21 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  No, no, I have sent it manually. Like I have sent it manually because it takes time for it. So I have done it manually because it's just one protocol.  No, that's right. Okay. You see how its reports are there from Brazil, Africa. It went to everything. The protocol itself, the word itself can give more impact when I, with your word, I think it can do a lot.  Even I'm just getting some 10, 50% of your understanding and I'm doing this much. If you implement your ideas into this all, I think you can do more good.  That's right. So first, but I need. to, as you mentioned, I need to create my own harness first. It's your wish, like if you want to create laurels, it can adapt itself, like if it is a lifelong, like I am willing to work with you, like I thought to work with, like I am actually willing to work with you long, so I have, this is my first setup, I am still willing to do do, but I got the chance, I have set up this control plane and harness, so this is the first way I have implemented my harness.  So for a lifelong process, I have set it up, so here it has the harness, where in south, I will show the harness, one second, are you able to see this Vinay, adapter, so core, so see, you see, how it will run the loops, you see, it has the code, like how it will be running the loop.  So loop, and how the models it will route, how it will route, and how the schemas, like actually these will be harness for every CLI and for every platform there will be harness, but we are not someone which will be stick to one model, so that's why this harness is good.  So ask it to, you just say it in which way you are willing to develop the harness and also give my photos, I mean, in which way you are willing to understand the methodologies and say to develop such type of harness and ask it to give the setup and then bring it from the online agent to a local ADE.  I think you stop using IDE because it is for mostly technical guys, even I am not using it now, it is best to use ADE like Pesio or Orca, currently I think Orca will be best for overall, I think Pesio will be good for now, like for starting.  If you want to use more, I think this agent in agent room are so advanced, so I am not using them, okay, harness I have shown you, so one thing, South.

31:15 - Vinay Gahlot (VaultStack AI)
  So what's the, like the first starting point, like, you downloaded all of them? Starting one? So let's say for this, the South project or the OCR project, so starting point is like, in the starting only, you develop harness?

31:32 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  No, no, no, I got in, like I have said, no, I have to, I'm doing the project normally, then after some time, I am, I am using plugins, like ECC, agent skills, all these, then I have understood instead of every time saying, like you, at that stage, you have said to, said me to do another project, so I have understood, it is not for this project, so I have started to do harness, so then I have said it to integrate.  All the study plugins, I think I have kept you those photos, I will send those also. the good plugins you mentioned, like a lot of hackathon winners, which open source those plugins, so you have created all of, like you have integrated or like connected all of them and created it.  Ah, yes, yes, like this is my first phase of harness, I just thought keeping these, if you see, so these all plugins, I thought just by integrating these plugins, I can be, I can do anything, then I understood it is not only the thing, so these all will here, skills and tools and integrations, only in this fourth part, all these skills, MCPs, plugins and tools, these all are other type of ideas.  Where these four skills, I think, mean this fourth thing, I am willing, So apply in both ways, if see, like applying from the external, if you see the product is, like in your plan itself, will be using, in your product itself, you will be using this entire skills and plugins, and for developing this project, you will take those help, so this is like dog feeding, the dog feeding concept is using the, your harness or your product, for your product developing itself, so that is called dog feeding, so in such a way, I am willing to do both ways, developing the product and also inside the product, so these are the seven, like seven, operating model, so if you see, the first thing is harness for your personal intelligence, and this is the, control plane for managing all these, projects, different projects, okay, and you are asking for loop, it is simple, you can just ask it to continue, run for some time, PCO automatic,  It has this option, if you see, I haven't seen these stopped for a few weeks, they are running.

34:07 - Vinay Gahlot (VaultStack AI)
  Okay, Paisi, all the research and everything is running in parallel. Here, if you see, go here, see, it got a task from my orchestrator, I have said, no, this is my orchestrator.

34:22 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Yeah. So it has, I'll show how it's, you see, sent by me as a portfolio or orchestrator. Okay, see, just see, this is, this is meant by prompt, this is meant by prompt.  So time box and close the RR30, this is some task or some, this is a, like I have been doing from starting.  It is a sub task and a sub, what can I say, like a sub domain where I should complete this, where it will give the evidence for all these, like a rag RL to prove it.  It's simple task of. After completing this task, it will again give its report to my main control plane, sent by this RAGRL lead, this one.  Okay, so all subagents are there and they are continuously running. It will send back, so whenever I feel to upgrade it or to make me understand or give the report or so to explain the status and what all, I won't message here because here I'm storing if you, you should, I should, I think you should ask me where are these files?  What are these files? You see RAGRL has its main project, it files and its details and it experiments. All these four projects has its details, but if coming to here, this is where all the memory of all these projects, how we should proceed instead of running a loop, how we should take it into the next thing.  So I have shown you the setup, I have sent you the zip file. No? Yeah, yeah. Okay. So the zip file has how to manage all these projects and all this.  So here is the governance, authority and scope. I think everything has some details when I need to see how the VaultStack.  Okay. I need to explain this. Okay. So minus one is the layer where the workers live. Zero is the stage where all these projects, project one, project two, project three, project four.  So level one is me, the ownership of all these projects. So for helping me, I have created this VaultStack control plane.  So from me and control plane, it will be a talk like from me, from the control plane to ownership, such way.  And from the control plane to all these three projects will be the lead. So they won't be even, they won't be doing the work.  They will assign to the minus one, which will. That's well.

36:56 - Vinay Gahlot (VaultStack AI)
  Which will minus one level, which will open code. So it will use open.

37:00 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  OpenCode, which has my hack 7 harness, where the setup and the control plane will be living in between these two levels, and in between these two levels, this hack 7 harness will be done, if you want the harness, I can send it, I think it is totally in south, maybe send the harness for, okay, so harness will be for all of those, you know, like harness, you can use it for any project or any hackathon, anything, I will also send the harness, harness, okay, first thing is harness, okay, so and do you have like free time, so I know like you are working here, but man I'm not sure like when we will be able to monetize, but there are some works I can refer you where you can like work two, three hours

38:00 - Vinay Gahlot (VaultStack AI)
  So four hours and get some good money, Marko or like this data labeling thing now which you mentioning, are you doing that part or not and you had an interview and all that you cleared, no I have completed it a long ago I have stopped it but if you have time and you I think that will help you learn also RL also you can do that, you can send me the hardness.  man like you put a lot of effort on this and it will take me time to understand all of this yeah so I'll set it up or so I think the first pre-requisite is to set up this free LLM API and then  Starting with harness is your personal data, and from your personal to managing all this, you need the control plane, I have sent the zip file, have I sent, okay, I haven't sent it, okay, you can understand like handoff of this control plane from here, okay, okay, these,

40:18 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  This is the, like these both are same, the zip file and this, both are control plane, and the second thing is you need to setup, ask it to give the setup for your local IDE or ADE, and after this, you should ask it to give protocols, protocols to start the work, okay, I'm, uh, in my final stage, I'm showing you the results, no, okay, if you see the protocols, from the protocols, I have got these types of MD files, like what all companies, new target,  If you see Whisper Flow, Antoloka, Runway, Runway is the back-end operating thing, and Lelapa, Lelapa, Lama GPT, so it has funded 11 labs and hacking phase, improved routes, and from Gemini also have run the protocols, I will show off.

41:21 - Vinay Gahlot (VaultStack AI)
  So, you have like, these protocols are like a, I would say it's a prompt that you have made, how you want to do things?

41:33 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Yes, yes, it's not a prompt, it's a protocol. So, how to run the protocol, you just need to… Just, you need to send the file to it and say to run it.  So, where I need to send the file to the ADE or direct to the NEL?

41:52 - Vinay Gahlot (VaultStack AI)
  Online agent, NEL, we can use it even in local or any way, but online agents would be fine because they have…

42:00 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Naturally, the tool callings, it will be best, even you can run it in local, no problem, but for you, it will be so new to understand in the local, so it will be best to get from here results.

42:12 - Vinay Gahlot (VaultStack AI)
  So, everywhere you put the same, I would say, the protocol. What will I? So, let's say this, the companies which I need to find for the model training, so you put the same protocol in all, like Gemini, Law, Yes, yes, yes, yes, that is the protocol, yes, yes, Now, how you will collect all and bring something one?

42:38 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  No, they will be giving my zip now, you can see here, I can download these files. Okay, and after downloading those files into, where you will collate all?  In the project. Okay, in this, uh, store here, like, I will, if you see, folder, in desktop, in this, uh, media cell, I will...  store everything here, and then the main protocol starts, like I will, like from there, the main, if you see in the protocol, where is the protocol, okay, if you see the merging protocol, okay, so what it done, what it does is, all these, all agents protocols, I will say, say to merge, so instead of all these, I will be getting a final hybrid, like you need to remember these terms, like merging, a hybrid, a final output, if you say it, it won't give, it won't append, append means it won't add up, it will return all NS seren, it will make final, one hybrid output, so instead of having 10, 10 outputs, you will be having a hybrid, one output, one output, so that is the main protocol you need, and the results you need, to continue the work, that's what, that's it.

44:00 - Vinay Gahlot (VaultStack AI)
  So now it's clear, so you have like created some protocol based on the best practices, how you want to do UIDAI tool calling and research, and once like every protocol comes, you download the outputs, put them into the same folder, and then same folder you run in any ADE, like Orca, or like from there, you should give it to only a top model.

44:23 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  So I think only the top model will be, you should not even say the top model to do the work, then again you should ask the top model to give the protocol, protocol, so I will give it to my agent, like workers, they will do the work in parallel, because if you run the top agent, all your tokens will be out, you should ask again it to give a protocol, so I will give it to my agent, so it will merge every aspect and every topic, then I will come to you, then you can do the main work and give me the next steps, my like only few doubts are, so when you

45:00 - Vinay Gahlot (VaultStack AI)
  So brought in local, like, up to when you, like, online running, I think it's easy, but not on Instagram, but when you are running in your ADE, where you are getting the tokens, it's from, like, open, the free LLM API, that's how you are getting the tokens?

45:16 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  No, I haven't started using free LLM API, because I'm having these models, no, like, anti-gravity, Hermes, and GLM, and Minimax code, all this.  All free in, like, some limiting, uh, parts, uh, PCOS. Hmm, yes, like, from those, I know what models are top-tier models, Kimi, anti-gravity, orchestrator, and GLM, I will use those for, uh, as a boss, I said, level 1, level 2, level level 1, okay, okay, don't, uh, consider it, because level, that is for entire, entire, entire control plane, so you can, for doing a simple task, level 1, level 0, that's all.  Level 1 is the boss, or some lead, level 0 is the workers. level 1, 1, level level Ask the level 1, 2, give the protocols, I will send it to my local agents, and simple, Vinay, you will get instructions from the higher level of model, and you will use local models like free models, all free models you will use for running and completing the task, and you will say it, all these results are completed, if you want any modifications or the process, how you should be going, you will explain it to the main agent, mean the main boss.  So how you, how you then again explain it to the main boss, so let's say these workers completed their work, then how the main boss will check their work for the workers, everything, every agent will be having access to my, all folders, no, this is an ID, where it has connection to the folders, and backend and background, everything, you should just, even better, let's say the local agents completed some work, but the boss, needs to check the work has been completed,

47:00 - Vinay Gahlot (VaultStack AI)
  Is properly or not? Ah, like I will say it now, like check the work, like see it has reported in this.

47:05 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Okay, so here only you can take some big model from this Paisio and it can check the work, verify the work.  Like from here without even my instruction how it is checking is, I have already said it will send a reverse message to the main boss.  Okay. So previously I used to say it every time once see the output, I am seeing some error here, we need to fix this.  Then I will ask the best process or my intuition I will give, how I am willing to fix this and it will give the protocol.  I will send it to the local agents. Previously I used to do in such way in cursor, I mean the grog built now, but I thought it takes more time to paste and copy.  So that's why I have seen this option, like ADs have, like from agent to agent, they have communication. So I have started using this AD.

47:59 - Vinay Gahlot (VaultStack AI)
  Oh. Have you checked that freehand by Microsoft?

48:04 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Which one?

48:05 - Vinay Gahlot (VaultStack AI)
  So Microsoft recently released a new research which mentioned that hardness is like a cage to the intelligence of the model.  So they proposed a new hardness called freehand which repeats all the hardness like core, core, cursor and all. Freehand Microsoft.

48:43 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  So yeah, it's like beating all the existing, like not all existing but the most popular ones, OpenCode, Pi and Deep Seek, you can see, Deep Seek, I used Deep Seek.  Deep Seek. Yes, Vinay.

49:04 - Vinay Gahlot (VaultStack AI)
  So we need to check this as well.

49:07 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  That is why I have set my harness to integrate all the harness we are having, DeepSeek, Hermes, adopt all the best methodologies of each harness is having, that is if you can see here.  So it's like you have your own proprietary harness. You see, harness, like its main, in the harness itself, the fifth process is harness, getting harnesses from different harnesses and merging them to a best usable harness.

49:36 - Vinay Gahlot (VaultStack AI)
  Okay.

49:37 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  So I knew it, like, because harness for one particular organization, it will be different and for another it will be different.  So I thought to make this harness where it will adopt every possible and every existing idea. That's why I have made this harness.

49:56 - Vinay Gahlot (VaultStack AI)
  So man, like harness and evils, can you think of some combination? you. Thank you. Thank What is it, evils?

50:02 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Yeah, evils. No, no, no, I am not aware of this.

50:08 - Vinay Gahlot (VaultStack AI)
  Yeah, evils are the most important part. after hardness, evils are the part that are the most difficult part. So if you have the right evils, so whatever task I am defining, if you put the right evils in that, so your even like 10-5% checking is also not required.
  ACTION ITEM: Read evals literature; propose evals plan for workflow - WATCH: https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh?timestamp=3027.9999  Okay.

50:38 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Okay, I will check it. Okay, behavioral problem, non-deterministic product assurance. I think this is what we need to focus on.

50:55 - Vinay Gahlot (VaultStack AI)
  Yeah, so evils, everyone is looking for evils. So...

50:59 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  So... Yes, Vinay, okay.

51:08 - Vinay Gahlot (VaultStack AI)
  Aithashog, like how you miss EVALS? No, no, I haven't came to it.

51:13 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  No, but yeah, yeah, you are so deep into it and you did. I think EVALS is something now what I am doing when I like, like it's not totally but a bit like it won't go in a robotic way.  It will, you see here previously, I think he said something like, like there are not deterministic, it is like behavioral patterns.  Like that is what I am saying in a bit, not completely like this one, but it is, I mean like it won't go in a only robust way.  It will go in behavioral, how the relation should be, how my intentions are, right? So I am giving the calls and the wordings of myself.  I am saying it to develop on my behavioral way. How you should focus and how you should self. Every time.  I think this will relate to it more.

52:05 - Vinay Gahlot (VaultStack AI)
  So when you should read about emails, I think your Twitter feed is not optimized. So what I have done specifically, like my Twitter feed got sometimes worse, so I again started.  So one thing I did, so I asked ChatGPT to give me all the best versions in like reinforcement learning, frontier research, all different kinds of things in the startup world.

52:33 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  So I'm following all of those group of people on Twitter.

52:37 - Vinay Gahlot (VaultStack AI)
  So I spend a lot of daily my scrolling is just Twitter only majorly or LinkedIn. So, or sometimes some Insta also because some news channels and AI and all, if something we miss now, they will tell.  And, and, and, and, weekly two or three times I read this alpha-signal newsletter as well, you should also read that alpha-signal, but I am more on this reading side, I am not doing the implementation side, because I need to take care of business and at least customers and also it's very difficult to implement and all, that's why I wanted to learn from you, I think it's a very productive session today.

53:43 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  I think I covered everything, I think main thing is I will be using harness and my memory, that's all, harness.  I will not implement it directly what you said.

53:57 - Vinay Gahlot (VaultStack AI)
  Just understand it and then… Yeah, yeah. So, I would love to explore the evals, yeah, just explore the evals and where we can fit it, like then after the evals, but I think I'll integrate all of that into my workflow.

54:14 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Start using this passive, you can, or else you can directly go to Orca, it will be good. Passive, I think, is good, man.  Don't want, I also don't want completely everything automated, so.

54:30 - Vinay Gahlot (VaultStack AI)
  So, yeah, I'll use Paisio, and this free LLM API, think these two first I need to do, yeah? Yes, yes.

54:39 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  But yeah, good, man.

54:40 - Vinay Gahlot (VaultStack AI)
  You're putting a lot, good effort. How much the previous company was giving you that the LLM analyzing task, the one you mentioned that you get selected for analyzing the LLMs and its output?

54:58 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  You're saying job. Fathom or Machina. Machina, think it was something part-time, no? Ah, Machina is part-time. How much they were paying?  Like it is based on the task, like for one hour, twenty to twenty-five dollars, something.

55:15 - Vinay Gahlot (VaultStack AI)
  It's very less, so, I'll share my screen and you can select what you like, I'll forward you to them.  Um, just checking, so, alignment and enterprise source operation. Wow.

55:52 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Where are you getting this, Vinay? Huh?

55:55 - Vinay Gahlot (VaultStack AI)
  Where are you getting this? So, I've been before.

55:59 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  this? Where are I'm

56:00 - Vinay Gahlot (VaultStack AI)
  So the foundation of this company got the idea after working into this company, so I worked as a contractor for 2-3 months, got to understand then thought where the world will be heading and then I always started that, so I want you to experience this as well, you will get an idea of Frontier RL and all those things, and so what you want your focus is on, you want to do what can you do in the I will check, I will check it, so if I refer you, there is a good chance that you get selected, I can refer you as well.

56:43 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Okay, then see, just see automation, RL is a agentic, developer set-based, Like Auditor, software in AI and A2, Workflows, Permission, Multitenant, Foundation, IITGN, if it is again back-end and front-end, I can't go it.

57:23 - Vinay Gahlot (VaultStack AI)
  So man, here is the thing is, you will work with Markor, and essentially it will be like, their clients are Google, OpenAI, Anthropics, and these tasks you will be improving on the models.  Okay, okay.
  ACTION ITEM: Review RL basics - WATCH: https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh?timestamp=3474.9999

57:52 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  So have you created RL environments? Which one? Reinforcement learning environments. Like what environment are you asking? RL environments.

58:05 - Vinay Gahlot (VaultStack AI)
  I'm not aware of those. So you start to read about reinforcement learning as well.

58:15 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  So everything, these models and all are improving.

58:18 - Vinay Gahlot (VaultStack AI)
  So RL we are doing in this RAG part also. Just learn basics and most of the companies which are becoming so good at making printing money are creating RL environments.  So they also, so you will be creating RL environments for these tasks here.

58:40 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  So two, three things for you.

58:43 - Vinay Gahlot (VaultStack AI)
  First is I think evils is the most important. First focus some time on evils, read about them.

58:50 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Okay.

58:51 - Vinay Gahlot (VaultStack AI)
  And then focus on RL basics. Okay. Yeah, first, like, on the conceptual side, make these, have a thorough grip on those things.  Ewells, man, everyone is, like, is the year of Ewells, 2027. So right now, what we are doing in the research side of things, but what you have done, we need to replicate it on the product building side.  For some particular business functions, can we automate completely like that? But, yeah, man, going in a good direction, I feel so that the way we are going will crack something.  I always can't, like, talk very openly, but so then I'll tell you, like, this entrepreneurship journey, na.

1:00:01 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  It takes time, man. takes everything.

1:00:08 - Vinay Gahlot (VaultStack AI)
  Some days are highs, some days are lows, but it takes a... So we are, like, we want to get into this data business and also everything we are getting, but nothing is, like, well, we have cracked anything or something.  That that part of things. But yeah, definitely we'll close some things, say, really cool, and then we'll focus maybe one direction, but having that research thing, always that is necessary in a startup.  Even you have clients or not, but if you are not adapting to what's market is going, you will miss the bus, and you might be aware that most of the world is moving.  Towards post-quantum encryption. yes, and all this December is post-quantum, I have seen.

1:01:07 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Like, from December 8th, I think he has said yesterday, Ethereum founder has given a big statement.

1:01:16 - Vinay Gahlot (VaultStack AI)
  So, there was, there is a start-up in my, like, cohort at Gipsady, they do post-quantum encryption only. They work with Indian Army defense, they have raised a good round man and they're growing.  So, our philosophy right now is we don't want to take a round and still want to grow. Okay.

1:01:43 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Soon, man.

1:01:44 - Vinay Gahlot (VaultStack AI)
  We'll have some, like, good, I would say, prospects in pipeline. Hope it closes and we, once, think, when to contract, close now.  Then, so, no issue.
  ACTION ITEM: Schedule recurring 30‑min sync every 3 days w/ Srujan - WATCH: https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh?timestamp=3718.9999

1:02:00 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  But yeah, good man, good work.

1:02:03 - Vinay Gahlot (VaultStack AI)
  Really, I think we're putting a really, really good effort. So yeah, keep that entropy going. And I would say that every three days, we just have this half an hour kind of thing.  think that so we both are filling each other's gap, like EVAS and all those things you are not aware of.

1:02:24 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  I'm reading all of those things.

1:02:26 - Vinay Gahlot (VaultStack AI)
  You helped me fasten those execution points. Yeah, so then we will be, I think, let's say we are, if we are working at 2x or 3x, then we'll be able to work as maybe 10x or 15x.  Yes, of course. Cool man, so you, tomorrow, you have a family outing?

1:02:49 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  No, I need to go to another place.

1:02:53 - Vinay Gahlot (VaultStack AI)
  So, at your relatives? Hmm.

1:02:56 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Cool, so yeah, have fun.

1:03:00 - Vinay Gahlot (VaultStack AI)
  We'll connect to Friday, Saturday. Cool, man. So anything else you need from this GPU thing and all is sorted, yes?

1:03:11 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  My GPU is good and also RAGAR and everything. Everything is good. Cool, man. Yeah, so yeah, you share me the updates, anything cracks out or all.  Okay.

1:03:21 - Vinay Gahlot (VaultStack AI)
  And then we, yeah, let's see. I think, what is your main focus?

1:03:26 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  What are you doing, your main focus on RAGAR and you are searching on it? Yeah, yeah, RAGAR is the, like, major focus.  Okay, like, I will send a few documents, like, uh, yesterday, like, I have, uh, so I'll give you an idea, so, uh, like, like, what I, like, what I have done yesterday is, like, not yesterday, I think, day before yesterday, uh, one second.  Okay, you can see these, like, uh, from this commercialization. There are many ideas, you can see and read this.

1:04:09 - Vinay Gahlot (VaultStack AI)
  So man, I'll tell you why I am giving you the context like when I am giving, making you focus on that because when I went to Singapore, I got an inbound interest from a large bank.

1:04:34 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Okay. And so talks are there, no demo has been scheduled and all.

1:04:42 - Vinay Gahlot (VaultStack AI)
  But before like we show our existing demo to them, I'm just trying if we are able to crack something really good, man.  Getting just entry into a big bank will make us survive. Anybody this Keep going. us it Yes, that's cool.

1:04:59 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Thank Bye. Of course, I am not aware of what your orientation is, I will just send these phases, if you see, there are some hundred top ideas, you can see in which way we could go, okay, I will send these, I have just completed only four phases, you can read all these documents and see me in which way it would be better, so, like, already I have done the current project, but we will also integrate it, that's all.  I didn't, get it, like, current, like, the thing is, like, what, I'm, what the RAG RL I'm doing, I'm doing it, but, from online side, I have, I'm doing another phase, like, seeing what all other ideas we could explore.  Okay, other ideas explored in the AI side of it? No, this RAG RL and due diligence. Okay. Okay, those, I have completed only four phases, I will send those four.
  ACTION ITEM: Review RAG‑RL phases 1–4; send priorities to Srujan - WATCH: https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh?timestamp=3954.9999  Just read those and say like what you are willing to mainly do. Yeah, we need to prioritize. Whereas when I will send the Google itself, I will send these links itself once check are you able to open those because it will be good if you read from here instead of docs.  Okay.

1:06:29 - Vinay Gahlot (VaultStack AI)
  Cool, man. I will send it in the community.

1:06:34 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Yes.

1:06:38 - Vinay Gahlot (VaultStack AI)
  So that's the only thing that's why like daily I'm asking updates for written scenes.

1:06:43 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  So we have one demo. I showed them in Singapore.

1:06:47 - Vinay Gahlot (VaultStack AI)
  They liked it. But I'm like if we are getting the entry into the Doona, we show them something they even can't think of.

1:06:55 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Oh, yes, yes. Like one stick. These, have run this with a high protocol, so this is in the phase two, it is a one-tenth or one-fifteenth part, I should again merge all these 15 parts, and all these phase two and phase one, so.  Then you will be running on that your local, yeah? Then after all this online, this is entirely like what I am currently doing, it is totally dedicated from you, and this I am seeing other ideas.  Okay, so you are exploring at your… This is this is entirely another domain, in the domain, one from local I am doing in one way, in online I am doing one way, this is totally from online.  Man, shall we publish some research papers? Research papers, I am not, I think I am not such confident for research papers.  Oh man. Like I haven't done it even once. We can publish easily. Okay.

1:07:55 - Vinay Gahlot (VaultStack AI)
  These are so good, we can just keep these.

1:07:57 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Like, yeah, yeah, I'll read those things. Like, Okay, just see this phase, these are not, you can understand this Gemini itself can do well, but this is just 1 10th or 1 15th of the entire thing what I have done.  Okay, so yeah, I'll read those things.

1:08:16 - Vinay Gahlot (VaultStack AI)
  Man, let me, I think, you got a good point. Let me see. Okay, just from series, you can understand in which way we can go the best way, because you know the idea about what the bank is expecting and what from your industry, way you can suggest and go the best Yeah, I think that will help, because only thing is we need to stand out, like it should not look like that we are like any other services company, just they plug, just what is available in the market or what's the industry standard, they just stitch it.

1:08:53 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Okay, see when I think I have completed phase 4, I think there is one last phase I need to complete.

1:09:00 - Vinay Gahlot (VaultStack AI)
  So, let it complete and then you maybe you can… No, those are separate, separate, separate. You can read those four and meanwhile I will send this.

1:09:08 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Okay, yeah, sure. Okay, it has a clean detail Vinay, about every inch we can go, once check those all.

1:09:20 - Vinay Gahlot (VaultStack AI)
  Okay, start from phase one, yeah? Once confirm me, like, are you able to see those or not? Yeah, I'll just check it out.

1:09:27 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Yeah, I think Vinay, if you go into these, we'll get definitely a chance. Okay.

1:09:42 - Vinay Gahlot (VaultStack AI)
  Like, if I am also thinking, like, if we have something concrete, I'll have a chat with the professor also.

1:09:49 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Okay, once check these, you can get more idea. Yeah, okay. Pullman, yeah, I'll walk.

1:10:01 - Vinay Gahlot (VaultStack AI)
  Are you able to read this?

1:10:03 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Yeah, I just opened the first one.

1:10:05 - Vinay Gahlot (VaultStack AI)
  I got it open for me. Cool, man. Good. So only thing is, so for you, as I mentioned today, develop that habit, like how to, because this is so much of information.  Yeah. And with AI, a lot of slop might be also coming. Yeah. I cut. So you need to develop that intuition, like what, how to cut out that noise, and in very simple terms, in your own language, how you grasp those things.

1:10:42 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
  Okay.

1:10:43 - Vinay Gahlot (VaultStack AI)
  Like as you build on the hardness side of things, know, so hardness is like more on the application. You learned about like this, this, this, this, this, this, and you try to build our own, you were reading things, then you saw like all these plugins, then you saw this, this another thing, and then you made.  But so this is on the application side. If you come one level down, it's like, what's the math behind all of that?  Or not math, but what's the core principle? How which thing is enabling? So I'll give you a certain as I mentioned about the rag part.  So even we can go into much deeper into that, how this traditional rag works? Yeah, the embedding, embeddings, embeddings, then query, query is as an embedding, we can expand that embedding, and then matching via k nearest neighbor, top 50, and top 52.  From those top 50, we find the context. So you see like in one line, whole rag, complete end-to-end depth is also covered.  So similarly, this ARA thing, this process, this starts with this, what's happening after this, what's happening after this, so if you are able to visualize in that way now, your problem solving will drastically improve because you will be able to identify like at which portion from what thing I need to enable so that it works in the certain way it should be working or I am desiring it to work.  So you will be able to apply those blocks. But yeah, good man, I think you will eventually learn all those things while you're working with me and as you, I'll force you to explain it.  But yeah, good man, good job. Bye-bye, take care.
<<<END_VERBATIM record=14>>>

---

## Record 15 — 2026-12-10 16:55 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-10 16:55 IST
- **Duration:** 64.368 s (source: `duration_s: 64.368`)
- **Audio:** `02_memory/sources/recordings/2026-12-10/Vinay Gahlot(00917976828201)_20261210165507.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261210165507.txt`
- **Source sha256 (verified by me):** `4548cc9959ee1017b009f04eebe2359e4882e8fe24f8ae6d96e21fb6788d0a4e`
- **Source size:** 1,984 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**. The source body contains no speaker labels, and the source header itself states: "Machine transcript. No reliable speaker labels. Mixed English/Hindi/Telugu speech may be mis-rendered; speaker attribution and quotations require audio verification."
- **Event record:** `02_memory/events/2026-12-10_call_vinay_007.json`
- **Index call #:** 14 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Source header also records `transcribed_at: 2026-12-10T23:01:48.399560+05:30` and the audio sha256.
- **Note:** This canonical body carries no per-segment timestamps. The timestamped original is `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_00917976828201__20261210165507.txt` (not inlined).
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=15>>>
# Call transcript (canonical copy)
# source_audio: Vinay Gahlot(00917976828201)_20261210165507.mp3
# source_path: /Users/srujansai/Desktop/VS R&D CP/02_memory/sources/recordings/2026-12-10/Vinay Gahlot(00917976828201)_20261210165507.mp3
# source_sha256: d1191998b66c07b690b0801cad47c1618dc6a0d4bc97c08dcb2ba3f7ff7a196a
# duration_s: 64.368
# model: mlx-community/whisper-large-v3-turbo
# transcribed_at: 2026-12-10T23:01:48.399560+05:30
# note: Machine transcript. No reliable speaker labels. Mixed English/Hindi/Telugu speech may be mis-rendered; speaker attribution and quotations require audio verification.

Hello. Hello, Ghanai. Hello, Ghanai. Hello, Ghanai. Are you... Will be... Like you will be staying at your relatives' place today or you are coming back to... No, I am travelling. Ok, so you are travelling to their place or like you are travelling back to your family? I am travelling to their place. Ok, so you will be out for one two days? No, I can actually work from there. Ok, so I need to discuss some other things with you. Let me know when is a good time to connect today. Hello, Ghanai. Hello, Ghanai. After three hours. Hello. Ghanai, after three hours. Ok, sure. So, once you get free... So, there is a new project that we need to give a proposal. Ok, I will... Ok, I will... I will... I will call you again whenever you go. Yeah, yeah. So, yeah, when you get free, just give me a call. Ok, bye. Take care. Bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye, bye
<<<END_VERBATIM record=15>>>

---

## Record 16 — 2026-12-10 16:59 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-10 16:59 IST
- **Duration:** 497.928 s (source: `duration_s: 497.928`)
- **Audio:** `02_memory/sources/recordings/2026-12-10/Vinay Gahlot(07976828201)_20261210165932.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261210165932.txt`
- **Source sha256 (verified by me):** `cd4d652206194f36b55845865dcf9458478a00ac178cf6ff829bd79ea38da61b`
- **Source size:** 6,019 bytes
- **Transcription tool:** `mlx-community/whisper-large-v3-turbo` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**. The source body contains no speaker labels, and the source header itself states: "Machine transcript. No reliable speaker labels. Mixed English/Hindi/Telugu speech may be mis-rendered; speaker attribution and quotations require audio verification."
- **Event record:** `02_memory/events/2026-12-10_call_vinay_007.json`
- **Index call #:** 15 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Source header also records `transcribed_at: 2026-12-10T23:02:00.128231+05:30` and the audio sha256.
- **Note:** The index maps this transcript to the same event file as the 16:55 call and flags the per-file mapping as unverified: "date-matched; per-file mapping unverified".
- **Note:** This canonical body carries no per-segment timestamps. The timestamped original is `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_07976828201__20261210165932.txt` (not inlined).
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=16>>>
# Call transcript (canonical copy)
# source_audio: Vinay Gahlot(07976828201)_20261210165932.mp3
# source_path: /Users/srujansai/Desktop/VS R&D CP/02_memory/sources/recordings/2026-12-10/Vinay Gahlot(07976828201)_20261210165932.mp3
# source_sha256: 6f43fd8155425df330d51c3987c416bd455205152172a834412310869abc4349
# duration_s: 497.928
# model: mlx-community/whisper-large-v3-turbo
# transcribed_at: 2026-12-10T23:02:00.128231+05:30
# note: Machine transcript. No reliable speaker labels. Mixed English/Hindi/Telugu speech may be mis-rendered; speaker attribution and quotations require audio verification.

hello yeah hi so can you say it now no no so let's go you reach to your home I just need to have like 30 minutes chat with you once you are free then we can connect so I need to create a client proposal which one and so that's for that I'm like okay on my proposal on which one so this is something different than all three which you are doing okay so I'll give you the context so but let's chat when you are like at home and we can talk about it I'm in bus now I'm free now like before I'm taking tickets for it is that's no I'm free okay okay so man we are like working with a media company okay okay it's a confidential thing so I can't really reveal it again but like as you were developing the thing which you showed no kind of second brain or like how I think you were trying to develop those harnesses and all yeah so they want a second brain for their creative process okay so let's say the tv serials and all yeah so if you see tv serials so there is a process of like how tv serial should work what is clicking with the customers and what are different things like what kind of sets to build what kind of characters to build okay so all these things are at a like peter's experience not something that people knew it yeah so it comes with experience so so we want to create a ai system ai model that people can even who so it's a right recommendations from their internal data okay okay it is so if it is like should it respond to the user or is it really yeah it should respond to the user it will have some multi-agentic systems and all okay it will synthesize all the different kind of informations ai system would have and then based on it it will give all the recommendations for that okay like is it based on the serial or the topic for the developers or from the user side both both so we need to incorporate the user side of things as well their creative side of things as well so think of it like four five things combining and then giving proper answers with the right sources mentioned like why it's providing this answer okay you know this is not something related to the fourth thing we are doing media so this is like the for the first thing we did something different uh with them okay now they want this one okay got it yeah so they tried with one of the uh like other vendors okay so what the other vendor did they put up a show and asked its recommendation like will it work or not or some kind of recommendations into like into particular geography this will work or not so it was giving some wrong recommendations so they scraped the pilot so i think like it will be best taking the local advice or those i think it has done totally on globally instead of asking the local or the current people yeah so like lot of nuances comes into the creative part so you need to think through design through the creative process and all so i'll share you some um in a pdf i'll just share you like what are the requirements and what the creative process look like and then we need to decide like what portion we can try to start with a poc okay poc means proof of concept then if it works then we can scale it through their org like uh have they said anything like they're having the servers or repo or any workspace like that that will be taken care of just you think on the solutioning side infrared you don't think much think of it how we can make it one in the best kind of solution that they can think of or maybe make make it something that learns with time with their inputs and become a really good good they're inside yeah two okay like each is like uh it should be like uh static or it should be like interactive one like or it should be running autonomously developing on every new the thing it should be autonomous as well and it should be like interacting as well because autonomous is required for like a lot of research checking out multiple things and all and bringing out conclusions from things and interactive should like it should be user-ended friendly also that users can type certain things like which type of set will work for these kind of situations or these kind of story plots and all things like that are not going to be able to do so i'll share you uh these details and sometimes i'm also centering it's very open-ended thing but you need to think through what best can be done and uh i feel so like you had a good sense on like you because you were developing a lot of hardness and all those things you know so think about it and uh maybe this was for now this is so important then all the three runs we are because this is uh we just need to give them the proposal so if we can can highest probability of converting into client is this one among all the works you are doing yeah okay yeah just uh think through it and don't worry just travel we can connect to once you reach home and then we can brainstorm things meanwhile i'll share you some materials to read you okay so are you having any idea like from your side like how it could be better to start and better to integrate so that we need to tell them and these are not technical people yeah so just like man have a good travel good time with your family if you get some ideas just go through it maybe keep in your mind uh will and uh i think let's reach to your destination when we connect you yes i'll send the video and then i'm also synthesizing give me an hour or so i'll send it to you okay thank you
<<<END_VERBATIM record=16>>>

---

## Record 17 — 2026-12-11, start time not stated in the source — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-11, start time not stated in the source
- **Duration:** 57 mins (stated in the source header: "VIEW RECORDING - 57 mins (No highlights)")
- **Audio:** no local audio
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/provided/2026-12-11/Dec 11 meeting.txt`
- **Source sha256 (verified by me):** `9a7015bd73c5fa630bce0c47ed8a60dcb3cf7f7ece61ba0331e2c0a1886dcd9c`
- **Source size:** 46,054 bytes
- **Transcription tool:** no ASR model named in the source. `02_memory/sources/transcripts/provided/2026-12-11/MANIFEST.json` describes this file as "derived inspection text; original DOCX remains authoritative"
- **Diarization:** none — there is no audio for this meeting in this control plane. The source's block-level speaker labels are machine-generated, not acoustic diarization.
- **Attribution caveat:** This record has no audio in this control plane, so nothing here is acoustically verified. The block-level speaker labels in the source are machine-generated, not acoustic diarization, and the event record for this meeting states that no audio review was performed and that unclear names and technical claims remain provisional.
- **Event record:** `02_memory/events/2026-12-11_call_vinay_008.json`
- **Index call #:** none — the index lists this as one of the two transcript-only meetings
- **Note:** Transcript-only meeting — no local audio exists in this control plane. The manifest in the same folder states: "The DOCX references a 57-minute recording, but no audio/video recording for this discussion is present in the supplied batch. Do not claim local recording receipt or audio-verified speaker attribution."
- **Note:** The authoritative original is `02_memory/sources/transcripts/provided/2026-12-11/Dec 11 meeting.docx` (sha256 `ad47b147c1e4e94ff724e5c1c858fb640f97ae1187a70e147cb89a004bb2ca5a`), not inlined here.
- **Note:** Ordering note: this is the only 2026-12-11 record in the index, and the source states no start time, so it is placed by date alone.
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=17>>>
Choda / Vinay - December 11
VIEW RECORDING - 57 mins (No highlights)
@0:00 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Hello. Hello. Hi, I was on mute.
@0:08 - Vinay Gahlot (VaultStack AI)
How are you, man? I'm fine, man.
@0:11 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Cool, man.
@0:12 - Vinay Gahlot (VaultStack AI)
So, yeah, needed some serious work. That's why this meeting. So, because we need to send a proposal and I was not able to share the PDFs because I took my time and I went to midnight.
So, I just walk you through those things. So, essentially, like from what I shared with you, can you just give me a brief understanding, like what you got about from what I shared to you?
Okay, on the meeting, I mean the call.
@0:48 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Call, yeah. Okay, like I have understood like there are six, seven steps. I have made an outlet, like an outline.
So, it's something like for past. Like we have five findings like doing it something like like first with the evidence and gate we should confirm like what they're really expecting from like the output what the AI or the bot should reply them like after confirming the facts then we can start the project coming with the problem thing like Vinay like do you need from the outer view or only the product development view?
@1:32 - Vinay Gahlot (VaultStack AI)
No, no, so first share me your understanding of the problem statement then go into solution.
@1:40 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Okay, like we need to create the second brain, no, like for the creative process like for the serials or some media or all these things like coming with the first thing is like from the scripts or story so first we will be finding the plots or the characters or
All in a wide range like what all we can catch up to and what all we can see and from there we'll be storing those data as raw and from there we'll start with some session of data like we'll start with some initial responses how the audience or how the client is expecting the answer to be and from there we'll be starting a grounded creative engine.
From there we'll go to a next step like hybrid creative support like answers where we can instead of just with the normal explanation we can also give them in an advanced way like how they are good with those type of answers and there will be another parallel we'll be doing some autonomous like multi-agent creative research like in which way it will be better than like in which way we can do more research to give them a better answer and then we can sell give them a a better answer and
And coming to starting with the question from the question itself for the family drama for the serial time, like what classes of work we can record or we can store and then how we can recommend them in which way we can like which is a strong performing record or strong performing answer.
And then we can see evidence from, if you see from the serial type, from serial A, this episode, or this particular aspect or this thing, we can see evidence like how it is really matching or how it is clearly verifying the answer what we have given.
And from there, we can keep in another bar like confidence, confidence thing, like, you see, in which purpose or in which, like, on taking what, on what reference we are giving the confidence.
And from there, like, what we are willing to change or what we are willing to in the, from the mid-run, what we can rebuild and what clearly not.
What and what we haven't done yet in like from the question then we can go to recommendations or some evidence from the evidence we can give them the confidence of what we are up to and from there in the next part what we have not claimed yet what we have what we can change and that will be our initial state of a model from there we can update it clearly I'm having three four concepts of outline but this is the main outline when I don't know I think so yeah that's really good I think we are on the same page so always so when you just not this but like for your overall when you start speaking to anyone now so always start with very basic so and the problem statement so it helps them connect easily so it improves your your articulation so but yeah now we are on the same
ACTION ITEM: Send interview transcripts + Articraft doc to Srujan via email + TeamWorldStack - WATCH
@5:00 - Vinay Gahlot (VaultStack AI)
page and felt that like you have understood it fully yeah and now what we need to do so I I think you understand most of the things but I took around like four or five interviews from their team okay yeah and then I distilled them if you want maybe I can share you those interviews as well but okay share them like that those will be clear for this will be helpful for me to understand in which way they're asking in what their intuition is sure I'll share those with you uh before I share with you uh yeah once confirm me that is this uh famton video positive network issue like is the recording still there yeah recording still here yeah at my okay okay maybe I can do another round of recording as well but I think it's happening uh here okay I can check it
@6:00 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
So, because man, we need to close it by EOD, yeah.
@6:05 - Vinay Gahlot (VaultStack AI)
So, that's why. And you never disappoint a customer when they ask for a proposal.
@6:14 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
We are saying today.
@6:17 - Vinay Gahlot (VaultStack AI)
Yeah, so we just need to send them, we don't need to give them the POC and all, but we need to give them a high-level thing of what we will do and how much we will charge.
That, I'll take care, but how, like, what to do and all that, I think, we need input from you.
And I think it's a good, just, it might be a coincidence that, like, you, I was not aware that you were so deep into this second brain and all.
But, and you have really worked hard and I think this will help us in getting this client work. So, I'm just, just a second, I'll just share my screen and I'll just walk.
So, we keep. Even like AI will do the work, I always believe that even whatever AI says, first things should be clear in our mind, we should relying on AI, so, sharing my whole screen, is my screen visible?
One second, yeah, so the client name is very confidential, okay, should be between you and me both, no any third person, even to your parents also, okay, we are into very strict NDAs, and that can cost us more, rather than earning from them.
Okay, so yeah, because we need to maintain that kind of privacy, and all, if you are working for big companies, so you've got to know, from whom we are working?
@7:55 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
No, the content.
@8:00 - Vinay Gahlot (VaultStack AI)
yeah okay so we are working for the okay okay i thought it these are the main industries which are ruling in this media content yeah i think for your north it is mainly mainly z and sony yeah but they have i think a lot of regional presence in south as well so they call it as project gut okay so it's like from gut means a lot of i understand like it's something like a gut feeling yeah a gut feeling so a lot of creative decisions are taken from gut feeling it's only gut it can't be every time from brain or intellectual thinking yeah so they want to institutionalize that like from a lot of a lot of times they mention that like a lot of shows they have frameworks and all
To pass at each and every stage, let's say some story has come up and so they have all the frameworks, all the checks and balances where the person says that the story will work or not.
Yeah, but a lot of times based on the creative person, based on that good feeling, these projects get passed and sometimes these work well, sometimes it doesn't work well.
So, it's all about, we need to help them make better decisions on what will work best. Some ways of it can be, I think you brought up a lot of structure part, but I bring in some other, like I was reading a lot of research and all, so how we can make that.
@9:56 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
So, Vinay, Vinay, Vinay, second, one second, one one second. Yeah.
@10:23 - Vinay Gahlot (VaultStack AI)
So we need to help them make better decision choices.
@10:29 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Okay. What set will work best? What type of character will work best?
@10:34 - Vinay Gahlot (VaultStack AI)
What kind of attributes will work best? Yeah. So every decision is taken on like, what will bring more engagement?
What people will relate more? I'm just writing around using what people. So One way is, what do you mention, like institutionalizing all what they have already built.
Second thing is, try to simulate the user, their responses, and based on it, choose what will be a better choice if we profile the target audience whom we are targeting.
@11:30 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Clop it with external trends. Like, you know, I'm not understanding, like, like, what we are actually building is something like, like, should they be continuously talking with it?
@11:44 - Vinay Gahlot (VaultStack AI)
Yeah, they will be talking to it. They will be asking various questions, like, so they want to, so let's say some writer wants to write a story.
@11:56 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
So, a lot of your part comes in that.
@12:00 - Vinay Gahlot (VaultStack AI)
What has worked in, let's say, UP region, and what kind of emotions people relate to, what are the top five best shows for that particular region?
Okay, okay, got it.
@12:18 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Okay, I'll say three type of understandings what I got, because from the audience side, it can't be clicked that much, but in the middle, in the, like, like, above them, like, if you say, if you say the same type, minus one, zero, and one, I think in a minus zero, where people, I think it can't be such effective, but in level zero, the creators, and level one, the organizers, it will be good.
Is that clear with you? Like, if you see, organizers can use this first to host which type of content, or which type of serials, or which type of place, and from the creator side, in the level zero, like, they can deviate, or they can move to a...
Fathom storyline or which aspect or which emotion they can feel but from the audience side it can't be such way like they can they will use it every time because they're mostly interested in seeing like consuming the content but not every time like asking the CIA for this so yeah yeah so let me complete that so for consuming the audience part I have read some research papers that previously like for getting to the audience part what companies do is like focus group discussion these are called FGDs they give they will invite people they will make them understand things and then they will review to their suggestions their thoughts in a very qualitative way not like a quantitative way and then based on the feedbacks of this FGDs creative decisions take
@14:00 - Vinay Gahlot (VaultStack AI)
So, in India, right now, how most of these, so our focus is TV series, TV serials, this all Saas Bahu, and all these kind of things.
Okay. All the daily shops, like our parents and our family members, which they watch daily 8am, 8pm this show, or 9pm this show.
Okay. This is the target audience right now.
@14:29 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Hmm. Okay, then I got it. If you see, Jio Hotstar, I think, I'm recently willing to, I like, I'm connecting mostly to this Hindi part, and I'm willing to learn Hindi.
You see, I am actually trying to see that Big Boss 13, I think you are aware of that. Yeah, Big Boss 13 is going, yeah.
@14:50 - Vinay Gahlot (VaultStack AI)
No, Big Boss 13 has completed 7 years ago.
@14:55 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
But still the audience are connecting to him, you know, Swapnil Shukla. Okay. In such a way, if you see in Big Boss, they will be giving some questions or live chat aspects, what they like and what they're expecting.
So in such a way, they are getting the audience information. Okay. In the app itself. In the Jio Hotshell, you see, under Big Boss, they are already having not only one type of interacting way, they are having like seven to eight type of interactive ways with all the audience.
Okay. I think once check it, you can understand in which way they are contacting with, I mean, they are interacting with people who are watching it.
Okay. I have, I just use Jio Star for watching IPL, nothing. Okay. Once check, once open any, like, mostly I think for serials, they haven't, haven't started it, but for Big Boss Live, you can see it is going on.
Okay.
@15:56 - Vinay Gahlot (VaultStack AI)
So what we can do like from these inputs. Okay. We can create digital personas of people and from these digital personas, we can ask like what it likes, what it doesn't like, and LLMs are really good in those things.
@16:11 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Like not from idea, but from personas, they can train more well. Yeah, so because we can define like LLM, are like this, this, this person, this person, this, this person, or 10 people, how you will rate this particular thing or and all.
And based on that, you can have like a very quick feedback.
@16:32 - Vinay Gahlot (VaultStack AI)
And so there are papers that like these are 90% accurate.
@16:37 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
So this is good. They save a lot of money like FGDs and all. But you highlighted a very important aspect that they need to improve their feedback loop as well.
@16:50 - Vinay Gahlot (VaultStack AI)
So right now, how it's mostly done there from what I understood is, so there is another rating agency. agency.
agency. It's Bark. Okay. So at the end, like how they earn money is through via advertisements. Okay.
@17:09 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Yeah.
@17:10 - Vinay Gahlot (VaultStack AI)
Or maybe some small brand deals for in their set and all.
@17:16 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
So these are the two only way they earn revenue ads and like brand collab for like shoot and all something.
Yeah. So the advertising, uh, advertisers pay based on the views.
@17:34 - Vinay Gahlot (VaultStack AI)
So for views, uh, uh, in India, there is a, uh, neutral agency called BARC.
@17:42 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Okay. Which releases ratings for each, uh, show minute by minute. Okay.
@17:52 - Vinay Gahlot (VaultStack AI)
Like each minute, how much was the rating and also how they measure it. They have some created a sample.
Okay. of people and install some special devices at their homes and they measure their behavior and based on that sample set they extrapolate it to all and advertisers will be ready to play just based on the barc ratings so if your barc rating is high advertisers will pay more that's okay like it's something like who comes first or who gives more like they can be the first priority yeah okay so uh so this is uh like how this uh they earn money so at the end like if engagement is more they will make more money yeah and how the engagement will be more like based on what the audience is liking maybe they would like to see what is working
Previously, we've got people going to the emotion level of thing, emotion and psychology, because human emotion and psychology is always same, always, these are packaged into new forms, like even from the 20 years back, the emotions and all the same, it's that they are packaged in a different way.
So, this is the, like, I want to give you the overall context of things. I'll share you that part.
So, these are the processes I have figured out, like, so I will put all these interview scripts into, uh, Claude, and, uh, this is what we got.
I'll just walk you through it, maybe if we find out something else. And, uh, so, their issues are also, like, their problems.
The statements are knowledge also leaks like most of their like FGDs and all now they are into decks so every week or every I think after a show or every week or so they create decks where they have all this information regarding the audience what the audience is liking the behavior and all so all this analysis they do but these are scattered into these uh your PPTs or so these are very precious things but like they can't synthesize the 10 years of data what is work for this what is work for this so autonomous research agents I think will definitely help there yeah then
So one is that, then, like, most, so, so minute rating to scene synthesis, this is, so, they also do, like, scene by, so, as I mentioned, BARC will give you minute by minute ratings, for sure, yeah, so they do scene by scene analysis also, which scene improved the TRP, or which plot improved the of the show, so, they have this kind of analysis as well, but all sets into this PPTs, no structured database where they are doing all these kinds of analysis, might need to think, do, can we have some structured database or something also, so,
can be a mix of all those things, not just one thing, because having that perfect solution, you need to assemble multiple things and then you can make sense out of that.
Yeah, and systems are said that like nothing is, no single solution can solve all the problems. So we need to, I think for that part, maybe put some structured databases and all, make this automatic, this scene level.
analysis and structure it properly into databases and through SQL and all, try to gather all these insights serial-wise or compare those serial-wise and all.
@22:47 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Like mainly, Vinay, if you see, like as I'm clearly, briefly seeing Big Boss and all these, like people are mostly like trying to interact from the live charts.
So if you see, like as I've they're underpaid. From comments itself, we can get most of the data, from the comments itself, because I am disappointed, from the last time, I am not aware of, he has died, Siddharth Shukla.
Okay. Like, are still, even after seven years, that is the only Big Boss people are still connected in Hindi.
It's been 20 years from last month of Big Boss they have celebrated, but still they are, still content, like, still they are getting hype of the Big Boss, even still now, by playing Siddharth Shukla's videos, in their, in their promos, or in their celebrations, or such, still, by getting such type of related people.
So, they still know, like, what's working, in a large way, but in a micro-focused way, they should still focus, because, it, it, it would become pale, or it would become common, if we still play the same thing, what people are, but we
It go in a micro way so that in a micro detailing way so that they could relate to it more.
So man like do these shows have a Insta pages or not? Yes man that is why they are still getting more they are getting more data and they're connecting even their main page like who is the manager he will also reply.
Okay so can you give me some any example? Like from our thing if you see Geohorster he himself will message for our trolls or for our reels like what our content creators make.
Boss. Like not solely Big Boss for every movie if you see we make a meme on our new movie or new chart or new like situation Geohorster him like he himself will reply for those videos like he will be active like our Telugu people are mostly
into this media. So they will, they should, they will almost reply for most of the trendiest memes or trendiest reels.
Like if there is a movie release, or if there is a trend going on, even he will make the reels according to those.
Okay, so these pages are so active, yeah?
@25:19 - Vinay Gahlot (VaultStack AI)
Yes, our Geohorster.
@25:20 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
for these, for shows and all these are not active, yeah? No, I think I am not into any serials, but in Geohorster itself, they will be, they will be, because our Tergo community is so low in the serials, but in Indie, I think they are most active.
@25:38 - Vinay Gahlot (VaultStack AI)
Okay, so I am just opening, uh... You can see their pages, they will constantly keep some 1020 reels every day.
@25:48 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Where? Geohorster, and, uh, what is that? I am not getting it, mean, Geohorster, and, uh, there are two types.
What is this? I'll check one second. Starma, G, their pages itself, they will upload, you you can see in Instagram.
From their comments and from their charts, they are getting most of the data because they are actively aware of posting, so they will, their managers itself, their managers and their script writers will message them and they will contact, you are saying this, FDE, know, that is something like group discussion, you their managers and their script writers, will get up because they have no work.
They will be doing only this particular work. So they themselves will see what, I think there will be mostly PR stunts.
PR will take money and only popularize only these type of contents. So even those will be mostly politics. People will only do on who gave money.
They will raise only such type of peoples.
@26:56 - Vinay Gahlot (VaultStack AI)
But mostly those won't occur in wide range because The audience will roast them.
@27:02 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Okay.
@27:03 - Vinay Gahlot (VaultStack AI)
So, like, that Insta engagement is also very much necessary, yeah?
@27:08 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
That is the main, how these scriptwriters and these managers are getting to know what, like, they will experiment every scene and every scenario.
If it doesn't work, they won't do it again because people will hate them and people will stop using those.
@27:23 - Vinay Gahlot (VaultStack AI)
So, a live sentiment analysis of, like, Insta pages and all, that is also required. That needs to be automated, like, that can't be manual, huh?
@27:36 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Because those people, they will be totally engaging in those continuous, you because they should upload continuously for every hour.
If you see, they are not uploading at once, they will be uploading for every hour in a scenario where, you see, if such a serial or such event is coming in the time, they will be keeping a particular time, 11, 12, 1, 2, in such way, they will upload.
Not a chronological way, not randomly. Okay. They will make the people to desire to get an idea of what is going on, how it is evolving, how the tense is going on.
So they will be constantly, so that is why they are not lagging. But in a high efficient way, this will help them a lot.
But we can't overcome them because like I am saying as per our Telco audience and Telco community, they will be so active in this.
But in Hindi, I am not aware of those. Okay. Yeah. So this is a very important insight that.
@28:38 - Vinay Gahlot (VaultStack AI)
So we were thinking of doing some, bringing some kind of external data and maybe from those trends and all, try to match those things.
But why not to have this specifically focused thing running on Instagram via their teams and do sentiment analysis on them and help them.
@29:00 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
um analyze those things instead of doing manually we can do it in a better way I think that will be a very very good addition to them but need to check how we can do that sentiment analysis for a particular page on Instagram mostly I think it will be hard but it can't be easy because they who are the page managers they will even I'm not clear even if I went to a so Z team will create and manage those pages that's it like they won't just manage it but they will constantly contact in the Twitter I think in Twitter if it is mostly related to pseudo-industry and pseudo-serial they will be mostly contacting in Twitter we think Twitter is only for us but they are the ones who use those efficiently Twitter Twitter, Insta both it's not that Twitter only maybe Twitter, Insta
Snapchat, like if you see Twitter, Twitter is the main where those are real moderators or real content official who are organizing and who have a community meet, they will be mostly in Twitter, but for the social engaging, they will come to here, like if you see the top level of audience or top tier of engaging in a professional way, not like I'm seeing audience itself, they will be contacting and replying in Twitter, you can see those in Twitter, only the, I mean, just simple way, in a low level, low audience, in a low mindset, I mean, simple, casual audience, like a random audience, mostly in Instagram, but the main class of audience will be connected to them in Twitter.
And what about Reddit and YouTube? Those are for a long range of audience for YouTube and Reddit is for personalized, personalized, like where people need answers, where people need to connect only such.
If it is a global aspect and if it is a top tier aspect, it can be connected in Twitter.
If it is a random or casual or personalized one, they can connect in Reddit in YouTube. It is just a simple aged persons like how aunties or how uncles or all these like common audience where like serials are mostly seen by these aged persons.
So they will be very easy to contact in YouTube. So from polls, from posts and YouTube comments or such type of things.
Okay. So this is very helpful man.
@31:42 - Vinay Gahlot (VaultStack AI)
So next, let's move to the next part. So this was I think very good analysis of the signal part.
I think some part was there, but I think you added some really good points here. Next goes to the next like what, how these bets are taken.
So What they mentioned is they tried with another AI provider. So it's not that we are the only AI provider they are working with, we are with multiple AI providers and they tried with them and I think one of them put an API of cloud by extracting some parameters and might have they have not thought through the solution much regarding recommendation of solution like which will this solution really work or not.
@32:31 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
So they mentioned there was a very popular show called Vasudha.
@32:38 - Vinay Gahlot (VaultStack AI)
It was a hit in every market, but the AI model failed the basic test as a failure. So at the end it comes to the recommendation, whatever, like how many signals all and all we are getting.
So So It is coming at a like green signal or not like what should work and all so like a gut feeling yeah so we need to make that gut feeling explainable by our various analysis that we can do okay so one is that the sentiment analysis overall for the social media I think that feedback can be taken care of and then what kind of analysis can be done let's say so how they will test the model they will put up some show in video form or something then we need to extract the all the parameters from that video script everything yeah and then find out the story arc narrative arc all these kind of emotional thing genre and all those things
And then we need to connect those features to what has worked, what has not worked, then do this, FGDs and all, then based on maybe I have these two analysis in mind, maybe we can put more analysis or more kind of like some autonomous research on like what has been done and it gives us a complete report.
like what has worked, what has not worked, we make a full lot of analysis there and then based on it, we give our answer like if it's saying no, then why it's saying no, if it's saying yes, then why it's saying yes, it should not be a one-time thing.
And we need to do it via not that big models. Do you think the small models will be able to do that or we need to...
@35:03 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Like from the planning of higher models. Huh? Like from the planning of the higher models, like if we have a clear plan structure in which way it will be best to focus and best way to start from the top-tier models, then with the local models, it will be easy to make them work.
@35:25 - Vinay Gahlot (VaultStack AI)
So, but every time planning, so can't be done, so we can design...
@35:30 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Like if we have the design ones clearly, then it's over, then the low-level or mid-level agents can almost match them.
@35:39 - Vinay Gahlot (VaultStack AI)
So, uh, every time, so how much big model do you think they would need here? Uh, is a, like GPT OSS or something like of maybe or a hundred, one-twenty billion model will work?
@35:54 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Cloud, cloud, cloud, cloud or Kimmy. They want to do it on-prem also.
@36:00 - Vinay Gahlot (VaultStack AI)
So they don't want to share their all the data with any other third party.
@36:06 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
They can install Kimi, Kimi 3. Kimi 3, but how much GPUs will be required for them? GPUs, Kimi, they can run in a DGX Spark.
@36:22 - Vinay Gahlot (VaultStack AI)
96 GB.
@36:26 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Kimi, I think, now it has some trillion parameters. It has some trillion parameters. So that's the thing, no, man?
@36:41 - Vinay Gahlot (VaultStack AI)
No, like, it needs two TB, no.
@36:45 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Two TB, no. What, even a phone has two TB? Which phone, man? Apple, like one TB, one end of TB, and even the laptops are coming with four TB.
Can't they, man? You manage 2, 4 TB.
@37:02 - Vinay Gahlot (VaultStack AI)
No, so 2, 4, so, but GPU, 2 TB is big, man. GPU, what's...
@37:09 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
laptop itself is having a 4 TB maximum, nah. Yeah, yeah, so our, the system that you are working is also 1 TB.
@37:16 - Vinay Gahlot (VaultStack AI)
So, that's not a issue, but how much GPU will be required for running that?
@37:24 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
GPU... Because Kimi will need a GPU, nah. Uh, like GPU, if you see, VRAM, almost 1.5 to 2 TB plus.
Okay, if they can't, we can just use it for one time from online, if we get a script, they can evolve it, you know, even with normal models, because every model is almost up to the reach, if they clearly check the benchmarks of the models, which are almost reaching the top 10 models, they can use it.
@37:56 - Vinay Gahlot (VaultStack AI)
Yeah, we can see, like, what type of query... And all they are doing, based on that, we fine-tune a maybe mid-size model and then they can run it.
@38:11 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Okay.
@38:11 - Vinay Gahlot (VaultStack AI)
But this year for all these autonomous tasks and all, we need a big model.
@38:17 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Like no need. Like if you have that setup initially, we can run it with normal models itself. Okay.
@38:24 - Vinay Gahlot (VaultStack AI)
yeah, fun time setup, we can do. Like we will do in the POC and all. Okay. So then resolution is here, what they want, like in very specific, which I was mentioning about, like the analysis and all.
@38:40 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
So they need a content graph plus a ledger of evidence back, learnings, feeds, modules, match to a value pool.
@38:47 - Vinay Gahlot (VaultStack AI)
Okay.
@38:49 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Yeah. And like run, create, and this is a framework. The brain advises insights and human makes the call. Probabilities come only from back.
Tested model, never from LLM text.
@39:02 - Vinay Gahlot (VaultStack AI)
Okay. You're saying human every time.
@39:07 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Yeah.
@39:08 - Vinay Gahlot (VaultStack AI)
So it's like, so when a writer is writing, so they want like a writer to, so writer will give a query that, what are the top 10 shows for this type of genre that is really, what are the story arc of these?
So, from the system, because we need to create the structured database in such a way that we have all this info very properly structured and based on that, we can very reliably share those outputs to the users.
Okay.
@39:47 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
So, we need to think through what kind of some structure we need to provide to it.
@39:54 - Vinay Gahlot (VaultStack AI)
Because a lot of the queries on like what has worked previously, what is all done. If we structure that part, so that part will be very well taken care of.
And then some of the exploratory part, we can use some autonomous systems.
@40:08 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
And third part is the FGD part and all.
@40:12 - Vinay Gahlot (VaultStack AI)
There's simulated users and then social media sentiments and all that can take care of you. So how this whole process and all works.
So it's all about like it starts with finding a story.
@40:28 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Hey, what's the insight?
@40:30 - Vinay Gahlot (VaultStack AI)
What's the need gap? Remake, it's anything like a remake, revisit, pitch, trends, ad hoc, and all. So then after the story of Greenlight is done, like platform, brief, garden filter, narration, just by the memory, then write the Bible.
Canopsis to like up to 300 episodes, canvases, look, book, then script and shoot, screenplay, dialogue, budget, shoot cycles, and all.
Okay.
@40:59 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Then
@41:00 - Vinay Gahlot (VaultStack AI)
Episode years, like BARC weekly ratings, minute-by-minute data, they are the, can make it automatic. Yeah. Okay. And then read the audience, FGDs, calls, social media, their views and all.
Okay. As you mentioned that current comments are unread, like there is no way. So I think very good point and review and distill like weekly and monthly decks show DNA so we, then they need to review and all those things.
that process will be very structured.
@41:36 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Even look, we can try to remove LLMs from this process. Okay. And then course correct.
@41:44 - Vinay Gahlot (VaultStack AI)
Then writer goes, changes the scripts and all. Hmm. So this is all. Then where the value is cpools run and create.
What really?
@41:57 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
So here, like where the value is.
@42:02 - Vinay Gahlot (VaultStack AI)
Yeah, so in the value pool is run product revenue on running shows, see which scenes held or lost viewers after each episode, turn FGD and social feedback into few trusted insights, get an early warning, it's like cause and proven fixes when a show dips, know whether a viral trend or competitive promo fits my show in time to act.
So right now, how they work as a lean startup, like every time when the ratings go down, they will conduct FGDs, get market intelligence, and make the changes.
And then second is create, raise the hit rate of new content, find everything Z has learned that applies to all my show, all interviews, keep every story discussed in a searchable idea bank.
Get story, track, and making recommendation that know when to leave a show alone. Okay. Get to a situation option from Z-Archive.
Tep pitch against the brief, the garden filter, need gaps, and simulated audience. there is a gap analysis also taken care, like what are the insights and all.
So they gave some idea regarding, like, so there was a recent buzz around husbands getting murdered on honeymoon. Yeah.
So that, at that time, they had one show and they introduced that element in that and become a really hit for them.
Yes. They're following the trend.
@43:53 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Yeah, yeah. But the only thing is, so they knew, like, at that time, that team knew.
@44:00 - Vinay Gahlot (VaultStack AI)
that it worked so they took into their pdfs and their ppds and worked in that but there is no institutional memory if someone new comes that what worked specifically for that they should be live they should be live into every aspect of the current social media in every aspect from every direction that is live so that live having going live is fine but the thing is what changes they have made how the decisions they have made it sits with the person memory yes you need to create the second brain such that a new person came the person should also be able to learn or like search those things in a very seamless way or get those things in a very seamless way and then invest better decisions so third is like create a movie for tv and estimates its longevity
from one line and judge whether a remake or legacy IP will travel, what to change, a benchmark, cost, shoot cost, producer delivery risk and all.
So all these things are the main levers of revenue for them. So it has what Claude has suggested is like one memory, three modules.
What is that? One, so the, what Claude has designed the solution for this one memory, three modules, okay, six design principles, like advice and sight, humans decide, Z evidence first, all things will be based on the, like, what is worked in Z or from the evidence in their internal data, okay, that's only from back-tested module, like the number should be not something random, it should, for the number part, that we need to make.
@46:00 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
proper structured databases and all.
@46:02 - Vinay Gahlot (VaultStack AI)
And judgment, not rules on craft. So it should be like on the creative side of things, judgment, not on the rules and separate lenses, expiring learnings, like how did each get their own success measures?
Every learning is a scope and review date.
@46:26 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
On-prem and need to know data never leaves the finance until data are restricted.
@46:31 - Vinay Gahlot (VaultStack AI)
So a lot of these, they will, at later stage, provide us financial data. The three modules is for running the existing show, like a scene lab, alliance, minute ratings to scenes, tag emotions, troops and characters, separate content effects, and some ad breaks and competition.
Show memory, a living page per show, DNA, worked and not worked, arg. Metrics draft the monthly deck review automatically, research synthesizer and social comments into themes with counts, codes, and, uh, dissent, show pulse weekly health check against the show's own baseline, raising an early red flag with likely causes and past fixes, and radar show, uh, scores viral trends in cultural calendar and competitive promos for fit with each shows.
Okay. Then for the creation part, uh, the idea bank captures every pitch, narration, story, discussion with consent, make it searchable.
I think that part we need to, uh, very important for, from like, what you will be designing here, you see, like, they will give us, like, let's say, 100, 200, uh, PDFs and, uh, their PPTs.
@48:00 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
We need to ensure that the LLM provides citation-backed answers with a really good reasoning for all of them. Okay.
Yeah.
@48:11 - Vinay Gahlot (VaultStack AI)
And then story doctor recommends that the story tracking and making levels each citing a Z precedent leave as it is a valid answer.
@48:25 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Hmm.
@48:26 - Vinay Gahlot (VaultStack AI)
Then story room generate four to five situation option from the archive and flags repetition against the show DNA. Audience simulator runs synthetic FGDs with personals built from the past FGDs calibrated against real FGDs before use.
@48:43 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Okay. Vinay also send me this Vinay. It is most helpful for me. Yeah. Yeah. I'll send you this as well.
This is Articraft.
@48:51 - Vinay Gahlot (VaultStack AI)
should download it in docs Vinay or else I'll it directly.
@48:55 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
No. I'll download in the docs. I'll also share you those meetings. the the Like what about that PDF you said?
Which PDF? You said you will be sharing yesterday a PDF. So yeah, this autograph I was about to mention.
@49:11 - Vinay Gahlot (VaultStack AI)
So I got late, I went to some other event as well. So then in invest, it's like create a movie for TV and predicts its airing, decays, adaption advisor, separates the emotional core from cultural texture and predicts regional fit, production sentinel, and all ask the brain.
So I did questions answering everything across the brain's whole.
@49:37 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Okay.
@49:40 - Vinay Gahlot (VaultStack AI)
So I think these can be like three modules running for the live shows, new content and capital bets and all answer intelligence, LLM explains, model core,-premise, productive models, classifiers, and then knowledge layers, content graph, learning ledger, evidence tool, metric.
warehouse and sources and ingestion.
@50:04 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Now, I think it's pretty clear to me while also discussing with you. I'll probably figure it out. Huh? We'll figure it out like we are just in the starting stage now.
Yeah, yeah. But having that, so for me, like if I get this clarity now, that's it.
@50:26 - Vinay Gahlot (VaultStack AI)
Then I can easily draw down things, relate things and create the final end-to-end solution. what will work, what will not work.
Hmm. So, in the pilots, foundation, pilot, two tracks, scene lab, memory, research, ask, idea, story, and audience simulator, scale, run all those things and then invest.
Okay. Does a shared memory save time on sharpen weekly decisions on shows? and like these are examples and all those things here.
Okay. And these are in KPIs and all risk and mitigation. Yeah, what we need from Z teams and all.
So this is all. I think it's clear when this is what was the requirements and how we make it.
So what needs to make, I think it's pretty clear and you can also run from these things. I'll share the interview transcript.
@51:36 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Okay. But our USP, man, this is like, I took the interviews and Claude gave me. Okay. Yeah. So anyone can do it.
@51:49 - Vinay Gahlot (VaultStack AI)
So now we need to think one layer above it, how to structure it properly and what all, uh, techniques, databases,
And all the structure we will be using for each functionalities that makes complete sense. It should not be a completely LLM-driven thing, but a lot of things they have asked will need to be LLM-driven.
Let's say there's a scene lab and all research synthesizer, audience simulator, but somewhere down the line, we need to make things structured as well here.
Let's say the bar cratings and all get things in a proper way as well, because LLMs, we can't always believe that they will provide the right answer and then very high-stake decisions.
So we need to combine the mathematical element or the deterministic element as well in this.
@52:57 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
I was... was...
@53:00 - Vinay Gahlot (VaultStack AI)
Like I had a session with in the incubator side, like people are reaching at the way like the LLMs are also working in a deterministic way.
I'm not sure like how that exactly been done, but today, so when we had this session with one of the OEO founders, like he was employee fifth at OEO.
So he started, what is that, OEO, PRISM, the hotel company, Ritesh Agarwal, Shark Tank, yeah, so he was the fifth member at OEO, and, uh, yeah, so he started his own AI company, building on services plus FDE in financial sector.
@53:56 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
So, uh, he...
@54:00 - Vinay Gahlot (VaultStack AI)
It was like he had a meeting with people who worked at Entropic and all, so they mentioned that they are able to program LLMs in a way that it works nearly deterministic way.
So yeah, we need to also research on these parts as well, like people in the big labs are able to do that, then we should also figure out like how to do that and then I think our life will be easy for if we want to build this project.
Yeah, so I think that's it from my side. So what I would say, I would need help in the structuring part, like which techniques and all that we will be using, how we will be present building it because before proposing to anything.
That thing should be completely clear in our mind, like what exactly we're going to build and how it's going to work.
So, yeah, I need some help in that part. Like even for the LLM part, how you will structure it, what frameworks you will use, how you will ensure that it's very deterministic and all those things.
ACTION ITEM: Upload proposal draft to TeamWorldStack; email Vinay - WATCH
So, take some time. Let's say let's meet in the evening and try to close it.
@55:33 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Okay, like I will be sending one of my parallel research prep, like a client proposal, once check it, you know.
Like you are already working?
@55:44 - Vinay Gahlot (VaultStack AI)
Like I'm already working from yesterday.
@55:46 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
So, this is not the final, this is like if I have done some 40-30 parts, it is only one part from the 40.
Okay. Once check it, I will send docs. Yeah, so share. let's see. see.
@56:00 - Vinay Gahlot (VaultStack AI)
the doc with me on TeamWorldStack and I'll share you this as well and I'll share you. we haven't created any community regarding that.
will send in general. Yeah, so I think so send in general but mostly share it on the email as well.
Okay. This is, so all serious client stuff should be on email. should not be.
@56:25 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Yeah.
@56:27 - Vinay Gahlot (VaultStack AI)
Cool man. So let's try to build something really good and yeah, try to get this contract. Yep.
@56:35 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Okay.
@56:36 - Vinay Gahlot (VaultStack AI)
Cool man. Thank you.
@56:39 - Choda Srujan Sai 23110081 (IIT Gandhinagar)
Bye-bye.
@56:40 - Vinay Gahlot (VaultStack AI)
Okay.
<<<END_VERBATIM record=17>>>

---

## Record 18 — 2026-12-12 18:27 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-12 18:27 IST
- **Duration:** not stated in the source (the source header carries no duration field and the body carries no timestamps)
- **Audio:** `02_memory/sources/recordings/2026-12-12/call_2026-12-12_1827.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261212182753.txt`
- **Source sha256 (verified by me):** `bc39a875b90f38c93dd8225d3c45f94fcede0877985f7e392bdc06986239ca42`
- **Source size:** 7,468 bytes
- **Transcription tool:** not stated in the source (the file carries no metadata header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-12-12_owner_call_013_summary.md`
- **Index call #:** 16 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Filename mismatch, recorded as found: the source header names `source_audio: Vinay Gahlot(07976828201)_20261212182753.mp3`, while the stored audio file is named `call_2026-12-12_1827.mp3`.
- **Note:** The source header records `copied_from: /Users/srujansai/Desktop/Media Second Brain/_inbox_from_L1/stimulation/2026-12-12/Vinay_Gahlot_07976828201__20261212182753.txt` and `copied_utc: 2026-12-14T10:48:55.795726Z`. No other copy of this transcript exists inside this control plane.
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=18>>>
# Call transcript (canonical copy)
# copied_from: /Users/srujansai/Desktop/Media Second Brain/_inbox_from_L1/stimulation/2026-12-12/Vinay_Gahlot_07976828201__20261212182753.txt
# copied_utc: 2026-12-14T10:48:55.795726Z
# source_audio: Vinay Gahlot(07976828201)_20261212182753.mp3

 Hello Vinay. Yes, I was thinking what we can do in terms of creative suggestions. Which one? Hello Vinay, for which one Vinay? Yeah, so this is like one kind of functionality in the, this your file only. So, they need some creative suggestions. Now, let's say what type of story and all those things. Okay, okay, okay. So, this creativity depends on the temperature of the model. Yes, yes. So, we can like provide the creative solution. They want extremely highly creative, very low creative, low creative means like normal only. Or something on a very higher end or something very exploratory or something. That I was thinking like we can put up these kind of functionalities there. Yeah, okay. And what it doesn't do means you have like this one section here. What it doesn't do real client data. So, there was another section where it was clearly mentioned that what it does and what it doesn't. Hmm. So, in real client data, what do you mean by real client data? So, you are saying in the docs. Yeah, in the docs. So, what is the draft? No. No. Like it is just a draft, no? So, it is mentioning like what it is not doing. Like it is doing only the part which I have set to complete. Like what all we need for that. Yeah, but I didn't understand that part. So, can you mention it in which file you are saying? So, you were having file. History or workspace or technical brief. Hmm. Okay. Spec, way of encode for final. Proposal draft P05 owner proposal drafted in the process. Hmm. Hmm. Then which section? I copied, twisted that section. I haven't dropped it. So where have you sent it when I? On WhatsApp no no? No I haven't got it. I have mentioned that particular section no? It was a copycatred thing. No when I haven't got any message in. Okay okay you are saying we have already kept it after 2pm. Okay okay okay. Yeah. Okay so what it doesn't do the real client data uses only systematic. So we have not given it until yet we are only in the idea phase so it is just mentioning I am not doing the main part until I get the main documents or all this. Eventually we will get it. So don't put it in that way because I have mentioned. That is what I have said. It is just a draft. I haven't made this final yet. So it will be a waste of time if your team is free. So that's why I have just sent the draft to either pre planning that's all. No no man so in the like before the team and the people who are these are very senior people. So we need to give something kind of final thing only to them yeah. Okay okay. So have like have you created on the final side of things or still it will take some time? No no no. So where like what with portion you are thinking then like where you are? Like the portion is like the retrieval part and these coming to these preposal. In the final preposal I am not clear in which way of architecture to keep because I am having some confusion in the technical side and the final evaluation. So yeah discuss those things with me. Hmm? Discuss those things with me where do you are not like sure we can brainstorm and like finalize as far. Okay. So like it's let me know when you want to connect for this. Okay. We are connecting sometime when you are available. Hmm. Or take a are you free now on this? Now I am not sure like what I could I should talk with you because I am not clear in the final space. Okay yeah so you take your time. We connect in maybe half an hour or one hour. I think let's connect after an hour or so. Is that okay? Okay. Yeah I think you are going in the right direction. My like I also thought but about it. So whatever we were doing for this finance rag can we use those things here as well. If you see. Which one right? The rag rag rl. Rag rl. No I think I am not sure because there is nothing here to use rag rl. Because it is just an experiment we are doing no? Yeah. We don't need such type of hyper integration here. Here is more of a right. Is it something that we need to build for these or what do you think? to use RIGR because it is just an experiment we are doing no. We don't need such type of hyper integration here. Here is more of right keygens or something that we need to build for these or what do you think? Which one? This project one man let's say for all the previous data. So like from all the research work I've seen like RIGR works better than even agents for getting context. We just do some good RIGR part and put all those RIGR context into the model and do the model processing part. I'm not getting it when you are saying RIGR into this current second brain thing. Yeah, so all so we will structure all their data like where the trends are and all those things are. So yeah based on that we build RIGR on top of that. Yeah, I haven't came through that idea. I will see. Huh? I haven't gone through that idea. I haven't thought that way. So what are your thoughts then? Like we can do it in normal way because the architecture itself is enough to satisfy them or to evolve into big space. Like what they are expecting to keep everything new. It will be totally new. Like instead of getting the first client's requirements it will be more new even for us. I'm not getting when like what client requirement you are asking. Like we have all got all the client requirement. No, already. No, I have no. Like first we need to confirm with that. No, if we directly add this RIGR, it will be confusing for us. Like which one to... No, no, not RIGR but simple RIGR also works. No. No, simple RIGR will obviously work well. It is normal thing what agents are all the... like we can use RIGR simply. Yeah, so I am not... I am not mentioned RIGR, I just mentioned about simple RIGR. Ah, okay. Then that we can get. Like put all those informations with some structure and put RIGR around it. Only thing is they want the outputs to improve. So we can have a feedback loop where we can like do based on the feedback do some post training and all from the simple RIGR answer. Ah, yes, yes, yes, they can do it actually. Okay. And specifically like on their text, maybe we can find to the model as well. Okay. On their like presentations and all, we can just fine tune a model and then use the RIGR with that fine tune model. Hmm. So, what type of architecture you are thinking for? Hmm, we can integrate it in the... At the feedback loop, we can add it and also at the Cleveland part, we can add it. Yeah, but it's not required. So this is my thought, but what's your thought man? Like you are working from last one day completely on it. Hmm, yes, man. I am having the plan. I will start. Like the thing is, it's coming from the source, like what all source we are having. Like we can create a content thread. You need not to depend. No, man. So you need to use your mind. We can't need to, we can't just rely on agents to tell us like what, what to build for it. So, use your mind man, like how to design the system and then we'll be able to do that. Otherwise, you'll be just get into that loop of what agents are telling and all, we'll not be able to build anything. So, think from that perspective and then try to close it now. Yeah, so let's connect after an hour and then we see, yeah? Okay. Okay.
<<<END_VERBATIM record=18>>>

---

## Record 19 — 2026-12-14 11:47 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-14 11:47 IST
- **Duration:** not stated in the source (the file carries no metadata header and the body carries no timestamps)
- **Audio:** `02_memory/sources/recordings/2026-12-14/Vinay Gahlot(00917976828201)_20261214114756.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261214114756.txt`
- **Source sha256 (verified by me):** `b5c2c599b4f8e6749c87c4b9526d4f7d4b3029de22123941debe1cfedc09f1ae`
- **Source size:** 9,599 bytes
- **Transcription tool:** not stated in the source (the file carries no metadata header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-12-14_call_vinay_009.json`
- **Index call #:** 17 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Byte-identical to the transcript stored beside its audio at `02_memory/sources/recordings/2026-12-14/vinay_20261214_1147_transcript.txt` (verified with `cmp`).
- **Body handling:** source file ends **without** a trailing newline; exactly one newline was appended after the body as a line separator so the END marker sits on its own line. Nothing else was added or removed.

<<<BEGIN_VERBATIM record=19>>>
 Hello, hi Srojan. Hi, hello. Hey man, what's up? What's up man? Hello, I'm Audible. Hello, here is your Audible. What's up, how's everything going for you? Everything is fine man. So you are back at home or at Relative Space? No, I'm staying here. So you'll be working from here? I'll be working from here. Cool man, so... We have like discussed more. So, good time to speak, no? Yes sir. So yeah, we discussed more things and the solution can be much better. So, for now, you can pause that work. Which work? This content brain. Okay, second brain. Second brain, no? Second brain, no? So, we will figure out like, we need to do some experiments, then only we will propose that we have decided. Okay. So, these done some like the framework kind of thing. We'll give them the proposal and then we see what happens. Okay. So, that's fine. I'll take care of that. And then we need to do actual work and things are proceeding, yeah? Okay. So, then what are the remaining works with you? One is the RAGRL thing. And second is the OCR thing, yeah? Yeah. Yeah. So, have you... So, before... We are having that, no? Media self-searching. I think I will send you the list. Yeah, yeah, yeah. You have not sent me the list. This media selling company, yeah? Mm-hmm. I will send the list. Okay. And if... Medical... Yeah, medical. So, yeah, you have also not shared that... One... That... PDFs. Sorry, no. The voice. Mm-hmm. I have not received them as them. I will send those. I have sent you the first variant, no? I will send the second variant. So, today, how's your bandwidth, man? Like, you'll be working for FuPayWise or not? Mm-hmm. I can work. You can work, no? Mm-hmm. So, like, that media thing, man. So, things have changed drastically. What's your name, yeah? I've... We thing, no? So, as I may... I'm not... The content brain thing, no? Okay, okay. So, the content brain, I'll tell you, is the second project we were about to do. We had already, like, did a POC for one of the projects already with them. Mm-hmm. But we were about to get the project. Mm-hmm. But they've got their own AI head. Mm-hmm. And other vendors working on the same thing. Mm-hmm. So, we need to show something extra. Okay. To get that work. Mm-hmm. So, it's... I thought, like, it's done. So, that's why I asked you to first focus on that second part. Okay. Okay. But something needs to be taken care in those parts. Yeah. Okay. So, there are two parts. Mm-hmm. So, one is the OCR part. So, you need to work with... On this. You are saying the... Hello. ... 50,000. Mm-hmm. We will all digitalize all of them. Okay. From last 10, 20, 30 years. Whatever they are. Mm-hmm. So, what we need to do from these OCRs. Mm-hmm. So, I have asked their legal team. We need to find out certain attributes. Okay. Like, there are 15, 16 attributes that we need to take out from these OCRs. Mm-hmm. So, these cannot be of two types. Like, sometimes it's like direct PDF. Mm-hmm. So, OCR not required. Sometimes images OCR required. Okay. So, from these PDFs, we just need to extract those 14, 15 quantities. Okay. So, are you aware like what techniques are used to extract these things directly from PDF? You are saying only such type of content. Yeah. So, in the RAG RL part, what we were doing, the initial part, like there were certain quantities in the PDF. We were just extracting them. Mm-hmm. We need to do that the same thing here. Okay. So, no RAG or something, just like the defined quantities, where is that quantity? And from where, like we need to design the UI says that from wherever we are extracting that quantity, it should have its reference. Okay. Like from where we have a broad bit. Yeah. So, from the reference one click, it should be directly visible. Let's say, so one example, they have, let's say license the movie. Mm-hmm. Let's say Chandu champion. Mm-hmm. So, Chandu champion, the movie name should come. So, what, wherever Chandu champion license is there in the contract and on the one click, we should open that PDF directly. So, there should be a link also after whatever we are getting from the OCR or the PDF directly. Okay. Yeah. Then like which territories. So, let's say it's in UK, US. So, all of the countries there. Mm-hmm. So, the exact country name with the, that's in the digital records. Maybe we put it in a tabular form or any other data structure, which is very easy to maintain the data on that side and then reference. Okay. So, that their legal team can verify it and make everything digitalized so that they can make the delivery really fast. Okay. So, this is the OCR part. And second is to do something extra on the first part. So, we need to create a video finder. Okay. From online. Not online. So, they have like a lot of videos, movies, everything with them. Yeah. So, let's say I want to find out, give me movie scenes where a dog is there. Mm-hmm. So, I need to have all those particular scenes directly into the list. Oh. Where a dog is displaying. Okay. Yeah. So, these can be done via video embeddings. Yeah. Like Google have released some kind of embedding model with them. Gamma. Gamma. Yeah. Gamma, yeah. Gamma, image, or video kind of embeddings. Mm-hmm. And then some Chinese Tencent and all these labs have also made some kind of such tools there. Okay. So, that like we need to find, extract all things possible from the video. Uh. Create their embeddings, create their tagging. Right. And index them. Mm-hmm. So, these two things Nilesh is working on, but I want you to work with him as well. Okay. So, that we create it really good, best in class. Mm-hmm. And deliver it. And like the timeline is a bit tight. Because we will get these things only if we are able to show things like quickly and really good. Okay. So, I will give Nilesh number to you. Okay. And you can have a chat with him. Okay. And work on these things. So, first I think he will ask for OCR. He has already made some part of that video things. Okay. But I want like, I see like if you both work together, I think things will be much better. Mm-hmm. And you will be able to build the best in case for that. Mm-hmm. Awesome. Okay. Okay. Okay. Okay. Now, our current focus is only on this. These two. D. D. D. D. D. D. D. D. D. D. D. D. D. D. D. D. D. D. D. D. D. D. D. D. D. for next 2-3 days let's try to finish these things. I feel if you two work together we'll be able to do that. So I'm sharing Nilesh number to you and I'll also inform you that he'll be working with him. So he'll share the reports with you and you can also do your independent research what we should do best. So like what about these sources like are there any requirements like previous thesis or second brain you have sent me requirements no the company's requirement. Yeah the company requirement no so you whatever you had done so are you still like working on it or like how much do you think you have completed you mentioned no they you already find out some of these companies and all. Which one are you saying I'm saying about these these. I didn't get many. I'm saying about Z you know like for Z you have sent the company requirements what all they need exactly. In a zip file you have sent all those requirements of the company actual requirements like in which scenario in which aspect they need. I'm not getting it I'm just getting confused can you just point me to that. So like you have sent me four files which zip file has your cloud understanding of the second brain and the other zip file is having your like interviews with them. Yeah yeah so that project now so that I mentioned like that we need to provide the proposal. So we discussed it internally. So for that proposal that the second video finding thing which I'm mentioning you know. So that will be required in that also. Okay. So what we plan to do is we will put up a emotion level tagging of all those things. Yeah. Yeah. And whatever like work that not work we will tag them as well. And then we will create a second brain. That's why I'm asking you to build that so that we can show to them that this way we're going to work. But on but before like concretizing that or like finalizing that I'm going to propose in a way that what will be the overall framework for them because we can't provide the exact technology we are going to build to the client because otherwise they have their own AI team also right now so they can build that. So I'll just give them a framework level high level of things what we're going to do and we're going to ask for some samples with them and we see if it's working then only we're going to proceed ahead otherwise we'll not build that. So that's why I mentioned to you that you just not need to take care for that for one to these we'll just play with the proposal and all those things. Meanwhile work on this OCR and this video finding thing. I mean I like for OCR and video you got the idea but are there no real requirements or real sources on what we should test and all. So Nilesh will tell you so like OCR we have already got the original templates. Okay. Yeah so the data is with him and for the video part Nilesh has downloaded some public sources videos and you built on that. Okay. Clear? Okay I can get all information from Nilesh for all these two projects in this is the one. Okay. Yeah so there is like Z yeah so yeah and yeah meanwhile you share me those samples and the list of companies that you have already filled out. Okay. That are medical and media stuff. Yeah. Okay. Cool sorted so yeah I am sharing Nilesh number to you have a call with Nilesh. Okay. Cool man. Okay. Thank you.
<<<END_VERBATIM record=19>>>

---

## Record 20 — 2026-12-14 12:52 IST — Nilesh

- **Counterparty:** Nilesh
- **Date / time (IST):** 2026-12-14 12:52 IST
- **Duration:** not stated in the source (the file carries no metadata header and the body carries no timestamps)
- **Audio:** `02_memory/sources/recordings/2026-12-14/Nilesh(08290290059)_20261214125211.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Nilesh_08290290059__20261214125211.txt`
- **Source sha256 (verified by me):** `0ee7c38e4d6161aa024a24a8f6437a52a06ef517cf4c3d69207ebff8eaacb01c`
- **Source size:** 7,995 bytes
- **Transcription tool:** not stated in the source (the file carries no metadata header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-12-14_call_nilesh_001.json`
- **Index call #:** 18 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Byte-identical to the transcript stored beside its audio at `02_memory/sources/recordings/2026-12-14/nilesh_20261214_1252_transcript.txt` (verified with `cmp`).
- **Body handling:** source file ends **without** a trailing newline; exactly one newline was appended after the body as a line separator so the END marker sits on its own line. Nothing else was added or removed.

<<<BEGIN_VERBATIM record=20>>>
 Hello? Hello. Hello Nilesh. Hello. Like when you said to me that we are having most priority of these two projects in these few days, so he said to stop other projects and do work on these. He said you are already working on this, you have prepared some OCR model and also extracted some videos from online. Yeah, yeah. Okay, like he said to me what we are about to do, like I need more clarity and the sources where we could test and do those. If you could suggest me and help me, we can do. Yes. So first of all, first one is OCR part. It is a separate project in which it means there are many signed contacts for movies and all. Okay. So we have to extract 14 specified attributes like what is the holdback amount, tag 2, and you know this part that for whom we are building it. Which one? This contact part. Contact. Hello. Hello. Hello. Hello. Hello. Hello Nilesh. How do you know that we are building this for a media company? Like Z. Yes. So they need this part that nearly 15-20 pages PDFs. It's something like RFQs to BOQ. Yeah, yeah. We need all the bill of quantities instead of reading all the paper again and again. Yeah, yeah, yeah. So we have to extract only 14 attributes for now. Okay. They are specified the 14 ones and they are given the 10-15 samples for now. Okay. So for the PDF part, if the PDF actually holds the text in PDF form only, then we can extract it directly using 5MU PDF and all. And if it contains any scanned images, so we will be using models like Gwenn or Pondel OCR. Yes, awesome. Hello. Yes, sir. So for this, if you can build it from scratch or whatever you like, I was trying building it. Two, three important things must be noted. Firstly, that you can build it in particularly for now separately only. Okay. Not to include in the. So for this, um, like what are you saying not to include in? No, no, leave it. You have to make it a separate project now. Okay. And try to include the React and TypeScript only in FrankTend so that on merging we will not have any conflicts and for backend use Python only. Okay. And, okay, UI part should be like this only that when our contact is uploaded. Hmm. After it is processed, all the 14 attributes should be shown on the screen. Okay. It's simple. Yes, like what all RFQs we get. Yes. Even it is PDF or any other format. We need all the 14 attributes to come in the bill of quantities where any format what they like. Yeah. Okay. And whenever we click any of the attribute like for example, TypeTree is live worldwide. Okay. TypeTree like India. So when we click TypeTree, then it should, on the right hand side also we have, we will also show the PDF part. Okay. Like whenever we click it, it should refer to the original source where we got it from which page. Yeah. So that we can view it manually also later on. Hmm. Okay. Like not only just the PDF but it should go to the exact page or location where we go. Exact location. Okay. PDF is already there on the right hand side. Hmm. So for the models you can, you are on the Volstack system via TailScale. What is that? Hmm. You do have the access to the PC of Volstack or you don't have? You are saying about TailScale, I am having access to the GPU. I am not. I mean the Linux server. Haha. No issue. Like, you know what all the models you have installed and which method you are doing so that I could do another type of pro-selling or? You can do with this only. There is no issue with this but I am more focusing on the right part of the video part which I am. Okay. Like, so what type of expectations, like I will be doing on most wide range. So, where we should first focus on? Like on basic models. I am not going to hear you. Can you repeat? Like, I will be doing, I won't be doing just in a narrow part. I will be doing in a wider range. So, in which, like are you, like willing, I don't know. I mean like are you suggesting only to do on base models or any other models to check the best output? You can do whatever you want. Okay. But for now, means I have implemented the OCR part for like invoices or to scan the events card. But for this, the information is directly written. Like for invoices, we can directly see the name is or to the header. Okay. In this, it contains tables, paragraphs and all. So, we have to extract wisely. Okay. We should, we may need to include LLM model or whatever. But for now, we have tested models like for OCR, QN 2.5 BL, 10 billion parameters on Valtstack and Paddle OCR. They both are good ones. Okay. But you can upgrade to the higher version also if you want. Okay. Like Manu, what extent we can extend this? Like what type of billion parameters? For now, that it should work on Valtstack now. Okay. So, we can't exceed that. Okay. If it currently fit in the Valtstack, it will be enough for... Okay. Yeah. Because we have to show to the client on this Valtstack PC. Okay. Can you mention what all models you have installed on the Valtstack? So, it won't... Like I don't need to install them again. I can install only what I am willing to do more. Yeah. In Ollama, QN 2.5 BL is there. QN 2.5? 5 BL. Okay. 7 billion parameters. And on CPU part, there is a Paddle OCR models. Okay. Paddle OCR, fine. Anyway. Okay. You are using only those two. Yeah. We will use these HPP structure libraries and all to accept the... We can use dockling and all. Okay. So, to get the active structure of the... Okay. So, you can type from your end. Whatever means. We have to get the results only. Okay. Okay. And the second part is... I will take your help whenever I need. Okay. Okay. We are building our video reg system. Mm-hmm. For example, like we'll... When I upload a video. Mm-hmm. For example, that I uploaded 10 videos. Mm-hmm. Now, in this, it will take 5 to 10 minutes to proceed with. Then, I can ask any questions. Do you know reg also, na? What is it, man? Do you know normal reg? What we do with reg in text? Ah, yes, yes. So, we have to do the same thing with the videos part. Mm-hmm. So, what I have done till now is... I have divided the video each and each frame into many frames. Okay. And for each frame, I am passing it in two ways. First is, the square model only. Which I am telling you now, for content. Yeah. Mm-hmm. 2.5 VL. Yeah. Okay. What it does, that it actually sees a single segment of frame, we can say. And it describe it. That, let's say, in an image, let a frame, a boy sitting near a river. Okay. So, it will just describe it, this model, a boy sitting near a river. And this text, then, will be converted into embeddings. Okay. Using our text models. Mm-hmm. And other part, I am doing is, SGLIP2 model is there of Google. Mm-hmm. It also does the same purpose. So, I am doing that, both the models, both the embeddings go in our content. Okay. And then, using RRF, we get the final clips. Mm-hmm. The clips retable part is that, it is done less than a second for now. Okay. We just need to increase accuracy. And for now, I have also included, whispers models. Okay. The whisper flow. Yeah. Okay. So that, we can accept the dialogue also. Like, when someone said that, I like it. So, you should get the exact clip for that also. Okay. Okay. So, you can start the contact part, first. So, you are saying, this video one. No, no, contact OCR. Okay, okay. What is it, can you repeat that word, you are saying, contact. Actually, there are the contacts or agreements only, na. Okay, okay, okay. That's why we said, contact OCR. part first. You are saying this video one? No no, contact OCR. Okay okay. What is that? Can you repeat that word? You are saying contact. Actually they are the contacts or agreements only. Okay okay. That's why we say it contact OCR. Okay. I'll share the folder or the files. Do you have that? No no no, when I said get it from you. Sorry? Like when I said get it from you. Okay I'll share the, in this folder there are the 10-12 sample PDFs which he gave us and also the 14 attributes are written in this. Okay. So you can start to document that. No. Okay.
<<<END_VERBATIM record=20>>>

---

## Record 21 — 2026-12-15 22:14 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-15 22:14 IST
- **Duration:** not stated as a duration field (the source body is segment-timestamped; last segment end timestamp: `08:48.820`)
- **Audio:** `02_memory/sources/recordings/2026-12-15/Vinay Gahlot(07976828201)_20261215221425.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261215221425.txt`
- **Source sha256 (verified by me):** `acd82057e82acb4b8158216264470549ddd3765f0a322800a6833174ad5432be`
- **Source size:** 13,632 bytes
- **Transcription tool:** not stated in the source (the file carries no metadata header; the body uses an openai-whisper `segment N` layout)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-12-15_call_vinay_010.json`
- **Index call #:** 19 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Byte-identical to the transcript stored beside its audio at `02_memory/sources/recordings/2026-12-15/vinay_20261215_2214_transcript.txt` (verified with `cmp`).
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=21>>>
[00:00.000 --> 00:04.000] segment 0
Hello. Hi Susan.

[00:04.000 --> 00:06.000] segment 1
I know I like a phone.

[00:06.000 --> 00:10.000] segment 2
Yeah man, you probably send those things. I reminded you two times.

[00:10.000 --> 00:12.000] segment 3
Which one?

[00:12.000 --> 00:18.000] segment 4
You mentioned, you said about the company where we can sell the data.

[00:18.000 --> 00:22.000] segment 5
You are saying about this media sell.

[00:22.000 --> 00:29.000] segment 6
Yeah, the media data you mentioned about, which company will be needing the training data for media companies.

[00:29.000 --> 00:35.000] segment 7
You asked about the companies where we can sell data.

[00:35.000 --> 00:37.000] segment 8
Yes.

[00:37.000 --> 00:41.000] segment 9
You have not sent that report yet.

[00:41.000 --> 00:45.000] segment 10
I have sent those for 3-4 days back when I...

[00:45.000 --> 00:47.000] segment 11
Where?

[00:47.000 --> 00:49.000] segment 12
I have sent in the community no?

[00:49.000 --> 00:55.000] segment 13
You sent in the... what is the group name?

[00:55.000 --> 00:57.000] segment 14
MediaSelf.

[00:57.000 --> 00:59.000] segment 15
MediaSelf.

[00:59.000 --> 01:00.000] segment 16
MediaSelf.

[01:00.000 --> 01:01.000] segment 17
MediaSelf.

[01:01.000 --> 01:03.000] segment 18
Okay, you have already sent my name.

[01:03.000 --> 01:04.000] segment 19
I forgot to mention.

[01:04.000 --> 01:05.000] segment 20
Okay.

[01:05.000 --> 01:07.000] segment 21
So, but used...

[01:07.000 --> 01:10.000] segment 22
Okay, MediaSelf over routes.

[01:10.000 --> 01:11.000] segment 23
Okay, okay, okay.

[01:11.000 --> 01:12.000] segment 24
Got it.

[01:12.000 --> 01:14.000] segment 25
Got it, nice.

[01:14.000 --> 01:17.000] segment 26
And what about the current...

[01:17.000 --> 01:19.000] segment 27
These two things, OCR and all?

[01:19.000 --> 01:20.000] segment 28
What's the update today?

[01:20.000 --> 01:21.000] segment 29
Oh, nice.

[01:21.000 --> 01:27.000] segment 30
So, and what was the update on the OCR and this second thing you were...

[01:27.000 --> 01:31.000] segment 31
OCR, today we have completed all the 75 pages.

[01:31.000 --> 01:36.000] segment 32
So, today it's been like almost near to 80.

[01:36.000 --> 01:38.000] segment 33
So, today we have completed the full run.

[01:38.000 --> 01:44.000] segment 34
So, from now we can have the initial benchmarks and we can complete it in 2 days.

[01:44.000 --> 01:48.000] segment 35
To the maximum where we can get it to the most accuracy.

[01:48.000 --> 01:49.000] segment 36
So, can you show me the results?

[01:49.000 --> 02:03.000] segment 37
Like I will send you those, you're asking accuracy or?

[02:03.000 --> 02:13.000] segment 38
No, no, I just wanted to see the samples like from what kind of PDF or what outputs were not coming.

[02:13.000 --> 02:17.000] segment 39
So, give me like 4-5 samples of what's going right.

[02:17.000 --> 02:20.000] segment 40
4-5 samples of where the accuracy was not there.

[02:20.000 --> 02:21.000] segment 41
Okay.

[02:21.000 --> 02:26.000] segment 42
Just share those with me.

[02:26.000 --> 02:30.000] segment 43
And what about that search part?

[02:30.000 --> 02:33.000] segment 44
Video search is going well.

[02:33.000 --> 02:38.000] segment 45
I have also like Nilesh asked to keep in the server.

[02:38.000 --> 02:42.000] segment 46
So, I have also sent to him the videos back-end server.

[02:42.000 --> 02:44.000] segment 47
So, you can also see it.

[02:44.000 --> 02:49.000] segment 48
And yesterday I have done on this top 10 results.

[02:49.000 --> 02:53.000] segment 49
Today we have also completed this top 15.

[02:53.000 --> 02:59.000] segment 50
And coming to that video thing, it is almost showing like what you have asked for the timestamp.

[02:59.000 --> 03:01.000] segment 51
And the accuracy everything is good.

[03:01.000 --> 03:06.000] segment 52
And it is showing from like it is finding the aspect.

[03:06.000 --> 03:12.000] segment 53
But still it should be trained more.

[03:12.000 --> 03:13.000] segment 54
Okay.

[03:13.000 --> 03:19.000] segment 55
So, like in 1-2 days, you will be able to see the results.

[03:19.000 --> 03:23.000] segment 56
Yes, there will be as much as good we can, we could make.

[03:23.000 --> 03:27.000] segment 57
I thought one, the OCR thing will be quite straightforward.

[03:27.000 --> 03:28.000] segment 58
I'm not sure.

[03:28.000 --> 03:37.000] segment 59
So, have you tried like after this extraction thing, have you tried it from Regex also?

[03:37.000 --> 03:43.000] segment 60
Regex, like in that what we have discussed, I have discussed with Nilesh.

[03:43.000 --> 03:48.000] segment 61
So, so, Regex like we are, you are saying that Regex, no?

[03:48.000 --> 03:49.000] segment 62
Yes.

[03:49.000 --> 03:54.000] segment 63
Yeah, so, like Regex is also one kind of similarity, sir.

[03:54.000 --> 03:55.000] segment 64
So, right.

[03:55.000 --> 04:01.000] segment 65
He also said that, but what happens if you use it is like it breaks on this contract.

[04:01.000 --> 04:04.000] segment 66
Like this value sits in the table, but.

[04:04.000 --> 04:07.000] segment 67
Okay, got it.

[04:07.000 --> 04:10.000] segment 68
So, then what tables we need to use that.

[04:10.000 --> 04:11.000] segment 69
Yes, yes.

[04:11.000 --> 04:14.000] segment 70
Like, the pages and scans will be in tables now.

[04:14.000 --> 04:17.000] segment 71
So, it can't be, then it will be more complex.

[04:17.000 --> 04:22.000] segment 72
So, I have, he said it will be risky, so that I also thought not to use.

[04:22.000 --> 04:27.000] segment 73
So, then you use, you tried using dock link.

[04:27.000 --> 04:29.000] segment 74
What were I?

[04:29.000 --> 04:30.000] segment 75
Dock link.

[04:30.000 --> 04:31.000] segment 76
Dock link.

[04:31.000 --> 04:36.000] segment 77
Dock link is all I am using, I am seeing like which comes better.

[04:36.000 --> 04:38.000] segment 78
I am using all these other variants.

[04:38.000 --> 04:43.000] segment 79
Yeah, dock link, plug mic, clumber or something, not sure what you are using.

[04:43.000 --> 04:44.000] segment 80
Like a PYM view PDF.

[04:44.000 --> 04:45.000] segment 81
Yeah, yeah.

[04:45.000 --> 04:46.000] segment 82
All this.

[04:46.000 --> 04:58.000] segment 83
So, there is one also OCR called Data Dog or something, no?

[04:58.000 --> 05:02.000] segment 84
Data, there is a company called Data Dog or Data Log.

[05:02.000 --> 05:03.000] segment 85
Data Dog.

[05:03.000 --> 05:08.000] segment 86
We also released this OCR or Surya OCR is working.

[05:08.000 --> 05:13.000] segment 87
There were, I know, there were OCR, like Surya OCR and all.

[05:13.000 --> 05:14.000] segment 88
Hey!

[05:14.000 --> 05:16.000] segment 89
Surya OCR too.

[05:16.000 --> 05:19.000] segment 90
Can you try Surya OCR too?

[05:19.000 --> 05:29.000] segment 91
Surya OCR, I think last time I gave less accuracy or something.

[05:29.000 --> 05:31.000] segment 92
What is it tonight?

[05:31.000 --> 05:36.000] segment 93
I just checked like Surya OCR also accuracy is near 80.

[05:36.000 --> 05:37.000] segment 94
Okay, okay.

[05:37.000 --> 05:39.000] segment 95
I will still check it.

[05:39.000 --> 05:40.000] segment 96
Let's see.

[05:40.000 --> 05:45.000] segment 97
There are some new ones also.

[05:45.000 --> 05:53.000] segment 98
So, I think you need to try with three, four things.

[05:53.000 --> 05:54.000] segment 99
Then I think it could work.

[05:54.000 --> 05:57.000] segment 100
At least 90% we should aim.

[05:57.000 --> 06:01.000] segment 101
I think it should be easily manageable because the data is not that complex.

[06:01.000 --> 06:10.000] segment 102
And like most of the time OCR is not required at all also.

[06:10.000 --> 06:16.000] segment 103
So, when OCR is not required, we just need to find out where what thing it's now.

[06:16.000 --> 06:17.000] segment 104
Yes, so nice.

[06:17.000 --> 06:23.000] segment 105
So, maybe we can go up to hard coding as well.

[06:23.000 --> 06:29.000] segment 106
If the template is like this, get these quantities.

[06:29.000 --> 06:36.000] segment 107
Okay, you are saying if there is something like table or some image, get only this.

[06:36.000 --> 06:42.000] segment 108
Yeah, so what we can do is, let's say image is there, table is there.

[06:42.000 --> 06:54.000] segment 109
We can have some itself condition to at least verify that what table or this portion is that.

[06:54.000 --> 06:57.000] segment 110
And then just take that input from that.

[06:57.000 --> 06:58.000] segment 111
Okay, okay.

[06:58.000 --> 06:59.000] segment 112
I will add.

[06:59.000 --> 07:04.000] segment 113
Like put up a logic to verify what table or what section it's there.

[07:04.000 --> 07:07.000] segment 114
And from there, you just extract the info.

[07:07.000 --> 07:08.000] segment 115
Okay.

[07:08.000 --> 07:09.000] segment 116
I think it should work man.

[07:09.000 --> 07:25.000] segment 117
We had like got a really good accuracy in this checklist point and all now for this financial docs.

[07:25.000 --> 07:30.000] segment 118
So, I think this is much easier than finance man.

[07:30.000 --> 07:31.000] segment 119
Yeah.

[07:31.000 --> 07:35.000] segment 120
So, yeah, try this way also.

[07:35.000 --> 07:36.000] segment 121
I think it should work.

[07:36.000 --> 07:37.000] segment 122
Okay.

[07:37.000 --> 07:49.000] segment 123
Just see, try to relate like how these finance docs were getting really good accuracy and try to replicate some of the things that you executed there.

[07:49.000 --> 07:50.000] segment 124
Okay.

[07:50.000 --> 07:59.000] segment 125
So, the accuracy increased when, remember you put your some logic in that between and then after the accuracy went to 100%.

[07:59.000 --> 08:00.000] segment 126
Mm-hmm.

[08:00.000 --> 08:03.000] segment 127
So, you need to put that similar logic here.

[08:03.000 --> 08:04.000] segment 128
Okay.

[08:04.000 --> 08:05.000] segment 129
For this particular use case.

[08:05.000 --> 08:06.000] segment 130
Yeah.

[08:06.000 --> 08:07.000] segment 131
Okay.

[08:07.000 --> 08:08.000] segment 132
Cool man.

[08:08.000 --> 08:12.000] segment 133
So, how is things going man at home and all?

[08:12.000 --> 08:13.000] segment 134
You came here for vacations or what was the plan here?

[08:13.000 --> 08:14.000] segment 135
Like vacation.

[08:14.000 --> 08:15.000] segment 136
Okay man.

[08:15.000 --> 08:18.000] segment 137
So, hope you are having time with this.

[08:18.000 --> 08:19.000] segment 138
Okay.

[08:19.000 --> 08:20.000] segment 139
Yeah.

[08:20.000 --> 08:21.000] segment 140
Okay, man.

[08:21.000 --> 08:23.000] segment 141
So, I hope you are having time with this.

[08:23.000 --> 08:24.000] segment 142
Okay.

[08:24.000 --> 08:25.000] segment 143
Yeah.

[08:25.000 --> 08:26.000] segment 144
Yeah.

[08:26.000 --> 08:27.000] segment 145
Yeah.

[08:27.000 --> 08:28.000] segment 146
Yeah.

[08:28.000 --> 08:30.000] segment 147
Some time with family as well.

[08:30.000 --> 08:31.000] segment 148
Mm-hmm.

[08:31.000 --> 08:32.000] segment 149
Are you getting the time?

[08:32.000 --> 08:33.000] segment 150
I am getting.

[08:35.000 --> 08:36.000] segment 151
Cool man.

[08:36.000 --> 08:37.000] segment 152
See you, go.

[08:37.000 --> 08:38.000] segment 153
All right.

[08:38.000 --> 08:39.000] segment 154
Take care.

[08:39.000 --> 08:40.000] segment 155
Okay.

[08:40.000 --> 08:42.000] segment 156
Take care.

[08:42.000 --> 08:42.000] segment 157


[08:42.000 --> 08:42.000] segment 158


[08:42.000 --> 08:42.000] segment 159


[08:42.000 --> 08:43.000] segment 160
Take care.

[08:43.000 --> 08:44.000] segment 161
Take care.

[08:44.000 --> 08:44.000] segment 162


[08:44.000 --> 08:44.000] segment 163


[08:44.000 --> 08:45.000] segment 164
Take care.

[08:45.000 --> 08:46.000] segment 165
Take care.

[08:46.100 --> 08:47.000] segment 166
Take care.

[08:47.000 --> 08:48.000] segment 167
Take care.

[08:48.000 --> 08:48.000] segment 168


[08:48.000 --> 08:48.820] segment 169
Take care.

[08:48.820 --> 08:48.820] segment 170


[08:48.820 --> 08:48.820] segment 171


[08:48.820 --> 08:48.820] segment 172


[08:48.820 --> 08:48.820] segment 173


[08:48.820 --> 08:48.820] segment 174


[08:48.820 --> 08:48.820] segment 175


[08:48.820 --> 08:48.820] segment 176


[08:48.820 --> 08:48.820] segment 177


[08:48.820 --> 08:48.820] segment 178


[08:48.820 --> 08:48.820] segment 179


[08:48.820 --> 08:48.820] segment 180


[08:48.820 --> 08:48.820] segment 181


[08:48.820 --> 08:48.820] segment 182


[08:48.820 --> 08:48.820] segment 183


[08:48.820 --> 08:48.820] segment 184


[08:48.820 --> 08:48.820] segment 185


[08:48.820 --> 08:48.820] segment 186


[08:48.820 --> 08:48.820] segment 187


[08:48.820 --> 08:48.820] segment 188


[08:48.820 --> 08:48.820] segment 189


[08:48.820 --> 08:48.820] segment 190


[08:48.820 --> 08:48.820] segment 191


[08:48.820 --> 08:48.820] segment 192


[08:48.820 --> 08:48.820] segment 193


[08:48.820 --> 08:48.820] segment 194


[08:48.820 --> 08:48.820] segment 195


[08:48.820 --> 08:48.820] segment 196


[08:48.820 --> 08:48.820] segment 197


[08:48.820 --> 08:48.820] segment 198


[08:48.820 --> 08:48.820] segment 199


[08:48.820 --> 08:48.820] segment 200


[08:48.820 --> 08:48.820] segment 201


[08:48.820 --> 08:48.820] segment 202


[08:48.820 --> 08:48.820] segment 203


[08:48.820 --> 08:48.820] segment 204


[08:48.820 --> 08:48.820] segment 205

<<<END_VERBATIM record=21>>>

---

## Record 22 — 2026-12-16 13:28 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-16 13:28 IST
- **Duration:** 133.0 s (source: `duration_s: 133.0`)
- **Audio:** `02_memory/sources/recordings/2026-12-16/Vinay_Gahlot_20261216_132842.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_20261216_132842.txt`
- **Source sha256 (verified by me):** `5c93902496a0d27ed9761f9d202de3fc0c46e068c6d9c07377cf688208878297`
- **Source size:** 4,202 bytes
- **Transcription tool:** `not recorded in source JSON (openai-whisper segment format)` — quoted from the source header
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-12-16_call_vinay_011.json`
- **Index call #:** 20 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** The source header states this text was rendered on 2026-12-22 from the existing JSON to close index gap G7, and that the source JSON was left untouched: "RENDERED: 2026-12-22 by VS-L2-ORCHESTRATOR from the existing JSON (G7 gap closure). Source JSON untouched."
- **Note:** Timestamped segments: `02_memory/sources/recordings/2026-12-16/Vinay_Gahlot_20261216_132842_transcript.json` (not inlined).
- **Note:** Byte-identical to the transcript stored beside its audio at `02_memory/sources/recordings/2026-12-16/Vinay_Gahlot_20261216_132842_transcript.txt` (verified with `cmp`).
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=22>>>
# Call transcript
# audio: Vinay_Gahlot_20261216_132842.mp3
# audio_path: /Users/srujansai/Desktop/VS R&D CP/02_memory/sources/recordings/2026-12-16/Vinay_Gahlot_20261216_132842.mp3
# audio_sha256: 9cd2eb21245cf63dadc38e910d1228f5b6ea80e7db4eaf3c971f702dbefafa51
# model: not recorded in source JSON (openai-whisper segment format)
# language: en
# duration_s: 133.0
# transcribed_utc: not recorded in source JSON
# NOTE: single-stream ASR, no speaker diarization. Speaker turns are not separated.
# timestamps: per-segment start/end seconds in Vinay_Gahlot_20261216_132842_transcript.json
# RENDERED: 2026-12-22 by VS-L2-ORCHESTRATOR from the existing JSON (G7 gap closure). Source JSON untouched.

[0000.00 --> 0002.00] segment 0: Hello.
[0002.00 --> 0004.00] segment 1: Hello. Hi man.
[0004.00 --> 0006.00] segment 2: Hi Vinay.
[0006.00 --> 0015.00] segment 3: Yeah, just wanted to check man, like that text of doctors writing is very pathetic for us. I know.
[0015.00 --> 0030.00] segment 4: So, do you know someone in medical field, like maybe we can take their help just to like get an idea of 1, 2, 3, like 3 things and can verify from them.
[0030.00 --> 0034.00] segment 5: I think I'll ask my brother once.
[0034.00 --> 0037.00] segment 6: Your brother is a doctor?
[0037.00 --> 0042.00] segment 7: No, he, they have done doctor and he has shifted to software, so I'll ask once.
[0042.00 --> 0044.00] segment 8: Yeah, you can ask him.
[0044.00 --> 0045.00] segment 9: Okay.
[0045.00 --> 0047.00] segment 10: I think that would be best.
[0047.00 --> 0049.00] segment 11: Hmm.
[0049.00 --> 0059.00] segment 12: That, like these, they might have a list of like medicines they have from where we got the data, no?
[0059.00 --> 0061.00] segment 13: Okay.
[0061.00 --> 0074.00] segment 14: So, let me check with them as well. I just got in my mind right now only. So, let me check with them if we have the medicine list. I think that will be much secure again.
[0074.00 --> 0075.00] segment 15: Hmm.
[0075.00 --> 0076.00] segment 16: Yeah.
[0076.00 --> 0077.00] segment 17: So, let me check with them and you also check with the doctor's help.
[0077.00 --> 0078.00] segment 18: Okay.
[0078.00 --> 0091.00] segment 19: So, because this data selling man, we can have like some revenue from that, like so, we are getting some partner. So, because I knew these people, so they are providing us data, they will also earn money. We will have some revenue, so good for us.
[0091.00 --> 0092.00] segment 20: Hmm.
[0092.00 --> 0093.00] segment 21: Yeah, so just check with your brother. I'll also check with them.
[0093.00 --> 0094.00] segment 22: Okay.
[0094.00 --> 0095.00] segment 23: So, I'll ask my brother once.
[0095.00 --> 0096.00] segment 24: Okay.
[0096.00 --> 0097.00] segment 25: Yeah, so let me check with them.
[0097.00 --> 0098.00] segment 26: Okay.
[0098.00 --> 0099.00] segment 27: So, let me check with them.
[0099.00 --> 0100.00] segment 28: Okay.
[0100.00 --> 0101.00] segment 29: So, let me check with them.
[0101.00 --> 0102.00] segment 30: Okay.
[0102.00 --> 0103.00] segment 31: So, let me check with them.
[0103.00 --> 0104.00] segment 32: Okay.
[0104.00 --> 0110.00] segment 33: So, let me check with them and we try to like, we'll try to send the samples by end of day today.
[0110.00 --> 0111.00] segment 34: Okay.
[0111.00 --> 0112.00] segment 35: Cool.
[0112.00 --> 0113.00] segment 36: Okay, man.
[0113.00 --> 0114.00] segment 37: Bye.
[0114.00 --> 0115.00] segment 38: Bye.
[0115.00 --> 0116.00] segment 39: Bye.
[0116.00 --> 0117.00] segment 40: Bye.
[0117.00 --> 0118.00] segment 41: Bye.
[0118.00 --> 0119.00] segment 42: Bye.
[0119.00 --> 0120.00] segment 43: Bye.
[0120.00 --> 0121.00] segment 44: Bye.
[0121.00 --> 0122.00] segment 45: Bye.
[0122.00 --> 0123.00] segment 46: Bye.
[0123.00 --> 0124.00] segment 47: Bye.
[0124.00 --> 0125.00] segment 48: Bye.
[0125.00 --> 0126.00] segment 49: Bye.
[0126.00 --> 0127.00] segment 50: Bye.
[0127.00 --> 0128.00] segment 51: Bye.
[0128.00 --> 0129.00] segment 52: Bye.
[0129.00 --> 0130.00] segment 53: Bye.
[0130.00 --> 0131.00] segment 54: Bye.
[0131.00 --> 0132.00] segment 55: Bye.
[0132.00 --> 0133.00] segment 56: Bye.
<<<END_VERBATIM record=22>>>

---

## Record 23 — 2026-12-17 11:35 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-17 11:35 IST
- **Duration:** 240.6 s (source: `duration_s: 240.6`)
- **Audio:** `02_memory/sources/recordings/2026-12-17/Vinay Gahlot(00917976828201)_20261217113553.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261217113553.txt`
- **Source sha256 (verified by me):** `e7fe3b9d9ebb0a31032cec67da4487ee2beee88d8df32723565c804a854bed31`
- **Source size:** 4,362 bytes
- **Transcription tool:** `faster-whisper large-v3 int8 cpu (offline local)` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**: the source body contains no speaker labels, so any speaker named in derived records was inferred from content, not measured.
- **Event record:** `02_memory/events/2026-12-17_call_vinay_1135_and_10call_review.json`
- **Index call #:** 21 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Source header also records `transcribed_utc: 2026-12-17T06:25:24Z` and the audio sha256.
- **Note:** Byte-identical to the transcript stored beside its audio at `02_memory/sources/recordings/2026-12-17/vinay_20261217_1135_transcript.txt` (verified with `cmp`).
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=23>>>
# Call transcript
# audio: Vinay Gahlot(00917976828201)_20261217113553.mp3
# audio_path: /Users/srujansai/Desktop/VS R&D CP/02_memory/sources/recordings/2026-12-17/Vinay Gahlot(00917976828201)_20261217113553.mp3
# audio_sha256: 3c9073443fd0c2db3617cbeae099c0b8805e42be4d990b12a03415175c8d7da1
# model: faster-whisper large-v3 int8 cpu (offline local)
# language: en (p=1.000)
# duration_s: 240.6
# transcribed_utc: 2026-12-17T06:25:24Z
# NOTE: single-stream ASR, no speaker diarization.

[000.30 --> 025.40] segment 0: Hello Vinay. Hi Sujan. Hi Vinay. And what's up? I have sent you the medical things you have shared. So I just wanted to know what's the status of that OCR for the contracts thing. What is it? OCR for the media contracts.
[025.40 --> 031.64] segment 1: i have got it almost 92 percent like above 92 percent accuracy yesterday
[031.64 --> 035.60] segment 2: nice do you feel like it's still uh
[036.48 --> 043.18] segment 3: there is a scope there like it is normal no it is basic they just need a
[043.18 --> 050.04] segment 4: like it is just a ocr thing no ocr or like the pdf thing the extraction thing also
[050.04 --> 055.80] segment 5: like you are saying that from the pdf it will point out where we have brought it from
[055.80 --> 065.18] segment 6: yes like if they are new to it we can commercialize but if it is a technical
[065.18 --> 072.28] segment 7: thing if it is normal no i think we will commercialize it for other companies as well
[072.28 --> 079.00] segment 8: okay i think the video part is good so that is why nilish is also focusing on the video thing
[079.00 --> 083.80] segment 9: no no so apart from the video part
[083.80 --> 087.68] segment 10: i am doing both
[087.68 --> 091.52] segment 11: but that OCR is
[091.52 --> 096.26] segment 12: we need to give some outputs so that
[096.26 --> 099.78] segment 13: their team can check them outputs and
[099.78 --> 102.50] segment 14: we just need to start that OCR process
[102.50 --> 108.26] segment 15: can you make me clear like in which way we are going with that OCR
[108.26 --> 113.34] segment 16: because the video thing i have understood so clearly because it will find the video emotion
[113.34 --> 119.98] segment 17: so we can make it in you are liking it you are liking that video what more i feel no no like i'm
[119.98 --> 127.36] segment 18: feeling it like it has some scope to like grab some attention but in this ocr thing we are doing
[127.36 --> 133.38] segment 19: for almost three ocrs now that was alt vision alt vision we are doing it in higher scope because
[133.38 --> 139.38] segment 20: like higher scope so it might reach us in more way you see in this medical part also it's not
[139.38 --> 145.46] segment 21: something like uh all of us can do it has some i'll tell you i'll tell you what are all like
[145.46 --> 153.14] segment 22: behind all of them so uh this multimedia thing now this is kind of one requirement
[153.94 --> 158.90] segment 23: for from the media company only but we will capitalize on that which is a big market
[158.90 --> 166.90] segment 24: the video thing is mentioned now we will capitalize on that for sure and then this ocr
[166.90 --> 172.10] segment 25: contracts thing is a part of the one of the projects we are already doing so we need to
[172.10 --> 181.06] segment 26: deliver it fast okay to because we we need to close the contract so for closing the contract
[181.06 --> 187.30] segment 27: we need to show these capabilities so that's why this contract ocr is like a bit important
[187.30 --> 197.08] segment 28: and then this the medical thing in online this is for selling data so we are trying to get some data
[197.08 --> 202.42] segment 29: brokers and set the data so I have got some connects so from these connects they believe
[202.42 --> 210.22] segment 30: me that's why they are provided their data to me so if you are able to get the data contract so we
[210.22 --> 216.08] segment 31: will have some money man from that money you can set up our research division and maybe use the
[216.08 --> 223.44] segment 32: same data to build our own models okay so that's the commercial angle of all of
[223.44 --> 231.14] segment 33: these three so I'll connect with you in afternoon and just show me that OCR
[231.14 --> 236.58] segment 34: contract part then we'll take it from there yeah
<<<END_VERBATIM record=23>>>

---

## Record 24 — 2026-12-17 17:53 IST — Nilesh

- **Counterparty:** Nilesh
- **Date / time (IST):** 2026-12-17 17:53 IST
- **Duration:** 182.424 s (source: `duration_seconds: 182.424`)
- **Audio:** `02_memory/sources/recordings/2026-12-17/Nilesh(00918290290059)_20261217175322.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Nilesh_00918290290059__20261217175322.txt`
- **Source sha256 (verified by me):** `c0764ce28344a74ad173aa2220530731a70a6fd0ba969a6d30b0b29fcbe4765c`
- **Source size:** 4,412 bytes
- **Transcription tool:** `faster-whisper-large-v3 int8 cpu (existing local path, offline)` (stated in the source header)
- **Diarization:** none — single-stream ASR. No acoustic diarization exists for this recording (index gap G5 partial / G9 open).
- **Attribution caveat:** Only the 20 Dec and 21 Dec calls have acoustic diarization (index gap G5). For this record speaker attribution is **inference**. The source body contains no speaker labels, and the source header itself states: "NOTE: single-stream ASR, no speaker diarization; speaker attribution is provisional".
- **Event record:** `02_memory/events/2026-12-17_nilesh_1753_call_and_whatsapp_reupload_canonicalization_001.json`
- **Index call #:** 22 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Source header also records `transcription_seconds: 56.931`, `language: en (p=1.000)`, a `model_path` outside this control plane, and the audio sha256.
- **Note:** Byte-identical to the transcript stored beside its audio at `02_memory/sources/recordings/2026-12-17/nilesh_20261217_175322_transcript.txt` (verified with `cmp`).
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=24>>>
# Nilesh call transcript — 17 Dec 2026 17:53:22 IST
# audio: Nilesh(00918290290059)_20261217175322.mp3
# audio_sha256: 2dbdfb956aaaa7516d9e28b8523d47964a3b8a297339efe92f103a26197c5e1b
# model: faster-whisper-large-v3 int8 cpu (existing local path, offline)
# model_path: /Users/srujansai/Desktop/Med Dataset/work/models/faster-whisper-large-v3
# language: en (p=1.000)
# duration_seconds: 182.424
# transcription_seconds: 56.931
# NOTE: single-stream ASR, no speaker diarization; speaker attribution is provisional

[000 0001.04 --> 0017.34] Hello, hello. Hello, are you available right now? For two minutes? So, I was asking about the contract OCI one. Have you got better results or is it like?
[001 0017.34 --> 0019.32] about 90
[002 0019.32 --> 0019.68] plus
[003 0019.68 --> 0020.46] accuracy
[004 0020.46 --> 0022.96] okay
[005 0022.96 --> 0026.11] so have
[006 0026.11 --> 0026.37] you
[007 0026.37 --> 0028.41] are you
[008 0028.41 --> 0028.99] working on
[009 0028.99 --> 0029.33] it more
[010 0029.33 --> 0029.81] because
[011 0029.81 --> 0030.61] there is
[012 0030.61 --> 0031.17] one senior
[013 0031.17 --> 0031.61] guy also
[014 0031.61 --> 0032.11] with us
[015 0032.11 --> 0033.75] who is
[016 0033.75 --> 0034.29] working
[017 0034.29 --> 0035.01] in a
[018 0035.01 --> 0035.27] large
[019 0035.27 --> 0035.67] MNC
[020 0035.67 --> 0036.19] he is
[021 0036.19 --> 0037.11] telling me
[022 0037.11 --> 0037.87] that you
[023 0037.87 --> 0038.35] can share
[024 0038.35 --> 0038.65] me the
[025 0038.65 --> 0038.99] code I
[026 0038.99 --> 0040.01] can help
[027 0040.01 --> 0040.61] you a
[028 0040.61 --> 0040.99] little bit
[029 0040.99 --> 0041.27] more
[030 0041.27 --> 0041.99] okay
[031 0041.99 --> 0043.41] yes
[032 0043.41 --> 0044.89] so where
[033 0044.89 --> 0045.29] we are
[034 0045.29 --> 0045.91] stuck or
[035 0045.91 --> 0046.25] something
[036 0046.25 --> 0046.75] so we
[037 0046.75 --> 0047.13] can tell
[038 0047.13 --> 0047.55] him
[039 0047.55 --> 0048.11] okay
[040 0048.11 --> 0048.45] I will
[041 0048.45 --> 0048.67] share
[042 0048.67 --> 0057.55] yes so either you can share it on github or somewhere i will send the zip file or i will
[043 0057.55 --> 0063.69] send the entire process sorry i will send the entire file or entire zip file i will send it
[044 0063.69 --> 0070.61] or it's better you will if you can push a code on github as he is asking on github only
[045 0070.61 --> 0077.21] okay because when i said uh don't keep keeping repo i haven't used the repo
[046 0077.21 --> 0083.46] you can make
[047 0083.46 --> 0083.94] ok
[048 0083.94 --> 0086.92] I will send you the
[049 0086.92 --> 0088.30] I will send you the
[050 0088.30 --> 0090.18] I will send you the folder
[051 0090.18 --> 0093.04] zip file you can use it
[052 0093.04 --> 0095.40] you have got 90% accuracy
[053 0095.40 --> 0095.94] in the
[054 0095.94 --> 0098.46] because have you seen that
[055 0098.46 --> 0100.96] many of the results are not there in the PDF
[056 0100.96 --> 0102.94] so isn't that the problem
[057 0102.94 --> 0105.18] or the results are there
[058 0105.18 --> 0107.20] in the PDF and we are not able to accept them
[059 0107.20 --> 0109.12] it's mostly
[060 0109.12 --> 0110.98] like some are not PDFs
[061 0110.98 --> 0117.46] many things are images not directly we can copy but many things are pd i mean images no so that's
[062 0117.46 --> 0125.30] why it is the main problem so for images we are using quen it will it is accepting the whole text
[063 0125.94 --> 0131.14] isn't it it's not only when i'm using multiple ones and seeing the best ones
[064 0134.66 --> 0142.58] okay okay i'll send you the approach and uh in which way i'm doing and if any problems
[065 0142.58 --> 0150.74] see if not if any improvements you both can suggest uh let's figure it out and have you worked
[066 0150.74 --> 0161.77] on that video i'm also doing on the video one have you checked mine or not i like i have got the i
[067 0161.77 --> 0167.21] mean you have said i am able to exit i haven't checked it i will check it and i will also
[068 0167.21 --> 0169.17] say what
[069 0169.17 --> 0170.81] in the report on it.
[070 0171.61 --> 0171.95] Okay.
[071 0173.47 --> 0173.77] Okay.
[072 0174.55 --> 0175.99] So, sharing that content
[073 0175.99 --> 0176.53] one, okay?
[074 0176.83 --> 0177.07] Cool.
[075 0178.51 --> 0179.25] Thank you.
[076 0179.71 --> 0179.95] Bye.
<<<END_VERBATIM record=24>>>

---

## Record 25 — 2026-12-20 20:04 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-20 20:04 IST
- **Duration:** 591.2 s (source: `duration_s: 591.2`)
- **Audio:** `02_memory/sources/recordings/2026-12-20/Vinay Gahlot(00917976828201)_20261220200429.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261220200429.txt`
- **Source sha256 (verified by me):** `f4ee1f39b33b8a5b5dcf28b4757dbdb3a35847af53b101e9bf657b4c261e05cf`
- **Source size:** 6,748 bytes
- **Transcription tool:** `faster-whisper large-v3 int8 cpu` (stated in the source header)
- **Diarization:** acoustic diarization exists for this call, in separate files: `02_memory/sources/recordings/2026-12-20/vinay_20261220_2004_diarized.json` and `02_memory/sources/recordings/2026-12-20/vinay_20261220_2004_diarized.txt`. Referenced by path only — not inlined here. Produced by `02_memory/sources/recordings/diarize_calls.py`.
- **Attribution caveat:** Acoustic diarization exists for this call, but only in the separate files listed above — the body below is the undiarized canonical transcript. Per the index's diarization limits, turns shorter than the 1.0 s analysis window are flagged `short_turn_unreliable` and forced to `confidence: low`, `MIXED` means the window vote and segment embedding disagreed, and cluster-to-name is a content-anchored **inference**, not a measured identity.
- **Event record:** `02_memory/events/2026-12-20_call_vinay_2004.json`
- **Index call #:** 23 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Source header states: "NOTE: single-stream ASR, no speaker diarization. Speaker turns are not separated." The body below is that undiarized transcript; diarization exists only in the separate files named above.
- **Note:** Timestamped segments: `02_memory/sources/recordings/2026-12-20/vinay_20261220_2004_transcript_segments.json` (not inlined).
- **Note:** Byte-identical to the transcript stored beside its audio at `02_memory/sources/recordings/2026-12-20/vinay_20261220_2004_transcript.txt` (verified with `cmp`).
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=25>>>
# Call transcript
# audio: Vinay Gahlot(00917976828201)_20261220200429.mp3
# audio_path: /Users/srujansai/Desktop/VS R&D CP/02_memory/sources/recordings/2026-12-20/Vinay Gahlot(00917976828201)_20261220200429.mp3
# audio_sha256: 4f6e8835de29811a3a29152b04dfb148425ae08065cf8b054adf25e90a209268
# model: faster-whisper large-v3 int8 cpu
# language: en (p=1.000)
# duration_s: 591.2
# transcribed_utc: 2026-12-20T20:40:34Z
# NOTE: single-stream ASR, no speaker diarization. Speaker turns are not separated.
# timestamps: per-segment start/end seconds in vinay_20261220_2004_transcript_segments.json

Hello Vinay. Hello. Hey, how are you? I'm fine man. How's it going for you? Like today I'm in traveling so I'm unable to call you. So are you back home? I'm back home and tomorrow I'm having an event. I can't message you but the work will be going on if you message. I mean if you send any updates or any add-ons I will do those. But tomorrow I can't contact you. The work is going on. I think for that extraction thing, what is happening is if you see the in-painting, the theme is called in-painting. If on images there are so many like licensing or some type of thing where people write their own names or company names on pictures or images. so for removing those this is the method came from many Google or Lama in painting so they will remove the entire content but here we are not we should not use some generalized software AI but we are using the fine-tuning models okay so if you want to regarding the OCR thing no no no I'm saying about this five So we need to clearly train it so it will remove only the unwanted data or patient's data. So if we use impainting it is removing entirely, entire part even the part which we need or don't need. I mean those names, age, if we remove totally it won't be good to look. If it is totally unnecessary we can remove it so fine. No, but I think looking wise it won't be good, so that is what I have understood and I have made a blur and a total white band and only white band for the content what we want to remove but it is not looking so professional, so I thought to do it in such a way like you see like a Google AI mode if we use blur it will remove only the part which we don't need have used it like something like magic something like magic if we don't want only the we just remove it we couldn't identify that we have we have used it or not okay so i'm trying some seven eight variants of methods i'm comparing in which way it would look better and best because it is something we are doing new okay like it should perform like we can't we can't have some benchmark so it should uh as it is a low model it should work as some top tier model yeah so here our benchmark can't be to be top tier model because even if they can't do it i'm saying for text part i'm saying for text part we are not having any benchmarks i have tried in online i haven't got any prescriptions your voice is fading man your voice is fading hello hello hello hello yeah i'm audible now okay so okay one more thing i wanted to ask so uh what is the status in that video uh this uh video rag type of thing where scene and all we were getting so what's the speed for that so it is like I am doing frame by frame work so it is finding it can you show me like what you have built in now because I need to demo it tomorrow evening man ok you need something to demo or show how it is working in the video part yeah yeah I need to show them I will send later no no I need to it live on my system so that I show from my system okay uh like uh he's in contact now nilish he's also doing now uh i have you are on the same thing only or no he's doing separate and i'm doing separate i have already sent him the files and how it is working i think you can ask nilish i have sent him the entire code okay like if there is any updated method or those i will send to Okay, I'll check with Nilesh and were you able to connect with Harshal? No, no, no, I think I have, I haven't got any call with Harshal. Okay, no worries. And okay, so that, the video finding part, do you feel it's good? Yeah? Hello? Yes, Vinay. The video finding part is working good, yeah? Yes. yes okay and what about this contract ocr for medium contract ocr extraction it is normal now so we need to make it more clear that's all there is nothing special we can do it like the main only thing is it need to match like we are having both things now we have what it should match and how it should extract so that is i have no idea it has already crossed the 90 percent technology if we are making it 95 90 that's it so i would say uh for now like this prescription thing now you can like this is not the highest priority so you can work by like by like taking time but this ocr and this video thing now okay yeah so ocr part i think you should have no way so uh let me talk to hershel also and uh i'll check with you but on the this video search or video rack and this ocr this you can take like time and uh you know like when you you have ideas you can just put the agents you learn on it and let it do like i have already saved the idea in which way the page is already fixed so from now on uh we can't uh outsmart them like i have kept me all my ways of methods and whatever i have kept it so i have reached the peak and the only thing we can do or i can do now is i am seeing various new variants what are good optimizers okay today and today i have almost accepted what all i could do but from today what uh you have almost just accurate above 90 what uh that extra variance is the best among the other things that is what i know did you check that i think open contract or something tool which i shared to you so this is built specifically for the task we were doing from ocr and pbs have you checked that i have read it i've seen it totally separate system something like that like we should have that just specifically built for what we are doing okay so see how it's working and see like it's some of its ideas we can take and make our thing better so exactly we need to find out what's the clause in the contract and all those things so that's what it is so my expectation is i will be we will be having a lot of this contract and from these contracts i want to make a very structured output such that what all the media things like the protein things which i share to you get into a proper table or a proper structure okay so that with the yes no button where and the reference also so that one can easily verify like these are the terms and condition on which the contract was signed yeah so that's the like expectation for the output yeah so check that i think that should help and i'll connect with nilesh regarding that cool man okay bye take care
<<<END_VERBATIM record=25>>>

---

## Record 26 — 2026-12-21 16:29 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-21 16:29 IST
- **Duration:** 375.6 s (source: `duration_s: 375.6`)
- **Audio:** `02_memory/sources/recordings/2026-12-21/Vinay Gahlot(07976828201)_20261221162900.mp3`
- **Source transcript (copied verbatim from):** `02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261221162900.txt`
- **Source sha256 (verified by me):** `68bdcf37c80b7e5cf6a1de64657ddad0630b7eaab985c2279e947529f5271f34`
- **Source size:** 4,812 bytes
- **Transcription tool:** `faster-whisper large-v3 int8 cpu` (stated in the source header)
- **Diarization:** acoustic diarization exists for this call, in separate files: `02_memory/sources/recordings/2026-12-21/vinay_20261221_1629_diarized.json` and `02_memory/sources/recordings/2026-12-21/vinay_20261221_1629_diarized.txt`. Referenced by path only — not inlined here. Produced by `02_memory/sources/recordings/diarize_calls.py`.
- **Attribution caveat:** Acoustic diarization exists for this call, but only in the separate files listed above — the body below is the undiarized canonical transcript. Per the index's diarization limits, turns shorter than the 1.0 s analysis window are flagged `short_turn_unreliable` and forced to `confidence: low`, `MIXED` means the window vote and segment embedding disagreed, and cluster-to-name is a content-anchored **inference**, not a measured identity.
- **Event record:** `02_memory/events/2026-12-21_call_vinay_1629.json`
- **Index call #:** 24 (`CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` §2)
- **Note:** Source header states: "NOTE: single-stream ASR, no speaker diarization. Speaker turns are not separated." The body below is that undiarized transcript; diarization exists only in the separate files named above.
- **Note:** Timestamped segments: `02_memory/sources/recordings/2026-12-21/vinay_20261221_1629_transcript_segments.json` (not inlined).
- **Note:** Byte-identical to the transcript stored beside its audio at `02_memory/sources/recordings/2026-12-21/vinay_20261221_1629_transcript.txt` (verified with `cmp`).
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=26>>>
# Call transcript
# audio: Vinay Gahlot(07976828201)_20261221162900.mp3
# audio_path: /Users/srujansai/Desktop/VS R&D CP/02_memory/sources/recordings/2026-12-21/Vinay Gahlot(07976828201)_20261221162900.mp3
# audio_sha256: ddac5b0274b6d2ad353de490117a9f3fba1cd23717d459b92d0299c7de3ab0b8
# model: faster-whisper large-v3 int8 cpu
# language: en (p=1.000)
# duration_s: 375.6
# transcribed_utc: 2026-12-21T18:39:52Z
# NOTE: single-stream ASR, no speaker diarization. Speaker turns are not separated.
# timestamps: per-segment start/end seconds in vinay_20261221_1629_transcript_segments.json

hello hey hi so then how are you man i'm fine what are you up to hello hello yeah just asking what are you up to uh as soon i came outside i just kept i just kept it running and i came outside so what's running and where is the status of what uh coming to cma and db uh there are uh like both are running uh the thing is they are almost ready for demo but i'm getting in problem with the so what kind of problem for the ocr thing only i'm getting problem that's why it's a what problem yes the server problem i'm unable to connect i am taking in that so okay so after one one improvement man then you need to take care like I have been constantly telling you that you need to like focus on your coding skills as well like most of the time like what we do like let the agents do the thing and you reply like the reply of the agents ask those particular things man like this will not sustained to be very honest yeah it doesn't feel like like you have put your brain power in it yeah the way you reply so i go like when i had a word with nilish and other team members of what you shared to him and herschel so you need to focus on improving the code quality like you are very good at like doing multiple things by agent spawning things but at the end the code quality the output quality also matters and and that's specifically like talking to you because you are not from computer science background yes so you don't have that like full I'd say academic background of like how to build things and all yeah so that portion man you need to like level up already you are doing good but man for like full startup like even if you go to any other company now so that skill needs more i'll say refinement so going good but you need to level up it up learn on those things learn on the proper frameworks proper coding i'll say the frameworks or like how to do like build production level code how to structure the code So, that part, man, whatever prompt you do, you will not be able to build properly until and unless you don't know these things. So, that part, man, focus on this part as well. I know you are, like, working hard and, like, trying to find out things. But I think it's almost 15-20 days you're working regularly. Yes, sir. I think you focused on three things like can you show me anything that is like full completed I haven't completed anything yeah so like that's another thing that you need to take care like I know like I provided you like there was change in priorities sometime in between for some days but you need to think through man like with very good production level code, full understanding. Let's try to close some things, yeah? So, it's nothing like you are doing bad or something. It's just that level, you are already doing good, but we need to always improve ourselves, make our level up. Yeah? So, it's in this direction. So, yeah, work on this coding part as well. So, how you build the code, structure the code, share the revenue and like if you like ask these agents to build it, they will put up a very rubbish code. So, you need to learn those basics and frameworks how to build production level code, how to structure it. I think it's not a big deal. Yeah, it's just that you need to know how to write down particular things, how to structure those things because you're also doing it for first time. Yeah, you might have not built any production late code before that. Have you done that? No, no, no. So that's the learning path. So yeah, focus on these things. So that will also really help. Okay. Yeah. And yeah, try to close one thing, please. Yeah. Cool. So do let me know what major focus is right now? We should have both team A and team B. Huh? Team A I didn't get it the Z is the theme A and theme B the OCR contract and the video extract the video stuff video extraction and contract OCR yeah so the contract OCR like the video extraction part is the first one priority from my side and the OCR is second you are working on both but giving you an idea like where what all I need yeah so I think you shared some repo also can you host it on server and set it up for me so that I can see it ok I will do it yeah cool man see you then just message me when you post it ok bye bye
<<<END_VERBATIM record=26>>>

---

---

## Record 27 — 2026-12-25 16:05 IST — Vinay Gahlot

- **Counterparty:** Vinay Gahlot
- **Date / time (IST):** 2026-12-25 16:05 IST (basis: the audio filename timestamp `20261225160544`)
- **Duration:** not stated in the transcript source. The audio file's measured duration is 1688.4 s (28:08), reported in `02_memory/knowledge/VINAY_CALL_2026-12-25_REQUIREMENTS.md`; that figure comes from audio metadata, not from the transcript, and is flagged here as second-hand.
- **Audio:** `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/Vinay Gahlot(00917976828201)_20261225160544.mp3`
- **Audio sha256 (verified by me):** `994d71669899c9dafb7f0e90917631ec39f3da1f0bf72e18c21e9ac8cd7e7ed4`
- **Audio size:** 6,753,600 bytes
- **Source transcript (copied verbatim from):** `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/TRANSCRIPT_whisper_large_v3.txt`
- **Source sha256 (verified by me):** `f79db9917943298c1ee4e22465a351d1cf8d074509c5551934a1acfe4698e1f9`
- **Source size:** 17,676 bytes
- **Transcription tool:** whisper large-v3, run locally (stated in the source filename and in `02_memory/knowledge/VINAY_CALL_2026-12-25_REQUIREMENTS.md`; the transcript file itself carries no tool header). The audio was not uploaded to a hosted service.
- **Diarization:** none. Single-stream ASR; no acoustic diarization exists for this call.
- **Attribution caveat:** Speaker attribution in any derived record for this call is inference from content, not measurement.
- **Event record:** none dedicated to this call. Related: `02_memory/events/2026-12-26_0035_owner_o1157_vinay_call_verdict_ramp_directive_ingested.json`, `00_SOURCE_VAULT/calls/27_2026-12-25_1605_vinay-gahlot/CALL_HYBRID.md`, `02_memory/knowledge/VINAY_CALL_2026-12-25_REQUIREMENTS.md`.
- **Index call #:** none. `CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` covers 24 audio calls through 2026-12-21 and does not include this call.
- **Body handling:** source file ends with a trailing newline; body copied byte-for-byte, nothing added or removed.

<<<BEGIN_VERBATIM record=27>>>
[00:00] Hello.
[00:02] Hi, good night.
[00:04] Hey, hi, how are you?
[00:06] I'm fine.
[00:08] Everything going for you?
[00:10] Wish you a happy Christmas, having a good time?
[00:12] What's up?
[00:14] I just came home
[00:16] a week ago and I'm doing fine.
[00:18] Okay.
[00:20] So, do you celebrate Christmas?
[00:22] Or like,
[00:24] what's about
[00:26] around your native place?
[00:28] No, I think Christmas we won't celebrate. Just holiday.
[00:32] Just holiday?
[00:34] So what are the main festivals you celebrate?
[00:38] Santranthi, Vinayak Chowthi, Dasara.
[00:42] Okay, Santranthi, 14th will be cool.
[00:47] So, I was travelling for last 3-4 days and not able to connect with you.
[00:53] So, wanted to, you shared that thing, right?
[00:57] like that video extraction thing and uh ocr detection the four parts it is clearly showing
[01:05] the page what we want and also what we have extracted in those 14 categories
[01:12] okay so can you set it up on my uh machine i have kept it so how i can access it i will send
[01:24] instructions like i have i have kept it if you could ask your friends it's okay i mean they
[01:30] appear so else i will send how to access it i know just give me the on which port you have made it
[01:37] running i will be able to express it so what are yours i have also kept those links once i tried
[01:45] i want to see those how they are working what do you share that if you open the link and uh if you
[01:53] yeah contract ocr theme okay so you can see okay you have set up it with the ngrok okay so it is
[01:59] working right now yes it is working oh nice and so i will check once
[02:08] i think uh below that copy the key first so yeah demo is protected what's the key copy in the i
[02:15] mean the message i have kept the key once i copy it and paste it good man
[02:23] so are you seeing video okay so i'm yeah so i'm i opened this contract one okay contract
[02:35] one access key okay so i'll just open a sample contract here
[02:51] you opened it you can see there are previous runs you can upload those and see yeah i'm just trying
[02:57] any document from my side and okay do it then upload it the copies of them
[03:14] i'm ready to extract so extract
[03:21] Okay.
[03:23] You can see the reference.
[03:25] Terms of agreement.
[03:26] What is it?
[03:28] So I just started it.
[03:30] Okay.
[03:31] So terms of agreement, it's mentioned need verification.
[03:40] Okay.
[03:43] Have you kept the key?
[03:46] Yeah, I kept the key.
[03:47] I am able to access that also.
[03:49] so territory like Pakistan only
[03:53] so might be
[03:55] what Pakistan are you saying?
[04:00] yeah so there is a contract
[04:01] I can share you this as well
[04:04] you can see there
[04:10] you can contract PDF you can upload it
[04:12] yeah yeah so I have the original
[04:16] once in a while. Have I
[04:18] shared you some of the samples
[04:20] which their team shared to me?
[04:22] No, no, we haven't sent about that.
[04:25] Nilesh has sent me
[04:26] a zip file, a small zip file of
[04:28] 6-7 files
[04:30] that's all. Okay, okay, okay.
[04:32] Sorry, man, I forgot to send you.
[04:34] I'll just...
[04:35] It is based on Z, no?
[04:38] Z, no?
[04:40] Yeah, Z contract.
[04:42] I think we haven't created
[04:44] any contract. I mean, we haven't created
[04:46] any community you know okay no problem send it in the chat yeah so i'll uh share so you can create
[04:54] the community i'll just paste you the drive link there okay then send it to me like give me the
[05:01] access i will take it from um okay are you able to access it yeah just a second
[05:46] So I will share that to you.
[06:03] So some of the field I think it is showing found something not found so out of 14 I think
[06:09] it is showing permitted damages.
[06:12] yes like what all it has fine it is showing only those it's not showing everything like
[06:18] if the paper is having all the 14 attributes it will show so the only thing is the pdf
[06:27] is not loading properly it might be but internet is fine like all other things are running
[06:32] for me only the PDF referencing so that's not opening and maybe what you can put one
[06:51] thing in the UI
[06:52] is that you have
[06:55] put a
[06:57] flag also. So flag
[06:59] for another review.
[07:01] So maybe put a comment also.
[07:04] And like what do you
[07:05] mean by like flag for another
[07:07] review? What's the functionality here?
[07:11] Like if he's
[07:13] not clear and if he's asking for
[07:15] another review. Like if he's
[07:17] asking another person's review.
[07:19] like if he is not clear about his review
[07:21] and also flagging for others
[07:23] opinion
[07:24] like we can't take a single person
[07:27] flag for another opinion
[07:29] why did not review
[07:31] make it opinion
[07:33] so that
[07:35] like
[07:36] both persons are doing the review
[07:39] who are seeing this everyone will do
[07:41] the review
[07:42] so for review also
[07:47] like one angle here is like the OCR by functionality it's reviewing the document also so I thought
[08:00] like initially it's like making the OCR run again okay so it might create confusion somewhere
[08:11] okay
[08:15] how are the outputs like are you like
[08:19] so in terms of what is it i think the output is i would say fine like all the 14 categories
[08:27] like what all it has so it should be
[08:33] so let's say it has mentioned like subtitling rights I'll just how I can share my
[08:43] one more thing you can do in the UI so the PDF source thing so that window is right now fixed
[08:57] so you can make it flexible
[08:59] so that
[09:00] ok so I can
[09:02] the thing is like
[09:04] when I said keep the UI simple for
[09:07] like we are doing the main work
[09:08] so I haven't
[09:09] so I am just sharing you
[09:13] the CSV of
[09:14] that also including in that
[09:17] ok
[09:18] so I am just giving you the
[09:21] CSV and the output
[09:22] which I got
[09:23] you are directly testing the original
[09:26] files now yeah yeah okay okay like i have you sharing this with me yeah i'm just sharing you
[09:34] okay so the original documents so i first one which will be there in the file now so this is
[09:45] the only one which i ran right now and then the other other docs will have the ones will be
[09:56] Thank you.
[10:26] I just shared that with you.
[10:30] I am uploading the other documents.
[10:32] I thought I could check.
[10:39] What other documents are here?
[10:42] The other documents are empty.
[10:43] I am uploading the other documents here.
[10:46] Okay.
[10:46] And the...
[10:49] What are these?
[10:53] Like the PDF and the Excel.
[10:54] so this is the original document PDF is there and this is the output CSV I got from Dubai
[11:05] running the OCR this is Dubai what is happening Dubai no no the output of the OCR which I
[11:16] ran on this ngrok file.
[11:20] So, I'm just uploading another document.
[11:32] Just check those documents. I feel like there are some scope
[11:36] of improvement here. And
[11:40] mostly it's regarding how exact terms are getting
[11:44] into it young so there's a first one oh what are these documents so these are the original
[11:57] documents that we need to uh upload okay okay okay i'm saying that these names this is black widow
[12:04] crime wait sunflower yeah what's the which name at last in the ending of the period
[12:17] okay these are movie names of series i mean the program yeah so that i think that needs to be
[12:26] directly we should have taken
[12:28] so these are all
[12:33] the movie name their annexure
[12:35] their duration their rights
[12:37] so our also plan
[12:41] is to build something like that
[12:43] maybe in more comprehensive
[12:44] what is it
[12:45] from the
[12:47] model what I have sent its output
[12:50] what you have
[12:51] yeah
[12:51] Yeah.
[13:21] I remember seeing that I am so there are like 15 20 agreement I think we're gonna I think
[13:37] we can discuss now even I have kept it I am seeing only yes and needs verification that's
[13:44] yeah like from 14 it's almost half are indicated and half it needs verification
[13:52] yeah so now what we need to i mean what we need to clear and modify here
[14:00] so clear and modify here is let's say i think we need to uh in this 15 documents
[14:11] kind of licenses and all
[14:13] so first
[14:15] are you able to see the PDF
[14:18] beside it
[14:19] no not properly
[14:21] it is not going properly to me
[14:25] are you seeing total
[14:26] white
[14:26] yeah
[14:28] given I am getting white
[14:34] I am only getting the
[14:35] I mean what all it has found
[14:38] I am only seeing those
[14:39] but if you see in that
[14:41] box I mean in that small indicator it is showing
[14:46] the real text what it has found but the PDF is not visible
[14:50] clearly I will correct. Yeah
[14:54] no worries and in that also like I was telling that
[14:58] like if this so in one scroll
[15:02] everything is not visible yeah. So what we can do is make
[15:06] it adjustable so whenever PDF is required
[15:10] So the window size can be let's say width can be changed or height can be changed so that things can be like if you want to see something particular can be easily seen on the screen.
[15:23] Okay, like something like if we click on the aspect what we want to see it will move there.
[15:28] But we should be also able to move up and down to see its previous or further.
[15:33] yeah so in this like territory is mentioned pakistan only yeah so and permitted languages
[15:43] in the english license and payment branches so license is showing pdf so this pdf was not
[15:52] so it's showing something but the white it's showing i think the pdf viewing is problem but the
[15:57] data like what the pdf is actually having you can see a small box above that you can see what it
[16:03] actually has yeah problem I will fix it
[16:12] So, then I'm just revising, I'm just checking on the original font rank.
[16:22] So, here like if I do this, patient element, commercial icons, select.
[16:35] So, Licensed Territory Pakistan Only Licensed Platform Channels.
[17:01] So, there is a list of licensed.
[17:03] there was some last 14 option now name of link and YouTube channel so it's shown some YouTube
[17:15] channel but it needs verification in sub license I think it's yeah but YouTube and Facebook also
[17:25] channels are there so you're saying in the thing yeah so in the also i'm now right now verifying
[17:33] it from the original doc yeah so if you open the pdf page number two only so it's exclusivity for
[17:43] Pakistan only yeah okay yeah I think I mean I okay I think that these are I
[17:55] think in the PDF I totally recognize your city's really a link of cities in
[18:01] the PDF you see in some videos I think this is something like a photo taken as
[18:06] PDF yeah so here is when I think it's photo taken now what we can do for PDFs
[18:14] is we can just show the page number okay I got it I think I think if it is a
[18:24] normal PDF if it is a link it might be possible like we could show it but here
[18:29] like it is like handwritten
[18:32] thing
[18:32] yeah yeah
[18:34] no it's only means
[18:35] so
[18:41] to just
[18:44] walk through it
[18:45] I see like some
[18:47] we can make it more richer
[18:49] so the terms of
[18:52] agreement I think we need to verify with their team
[18:54] but license and
[18:56] payment ranges something is there
[18:58] so territory Pakistan excluded territory no nothing mentioned formatted languages
[19:04] that's fine dubbing rights not granted yeah subtitling rights at English at
[19:13] subtitling rights English at license cost so you need to see like why it's not
[19:20] included
[19:22] English here.
[19:23] Then exclusivity
[19:25] is showing
[19:28] indicator
[19:31] yes and value
[19:32] non-exclusive.
[19:36] And
[19:37] I think there could
[19:39] be the type of rights also
[19:40] somewhere mentioned.
[19:42] If not mentioned, we need to include it
[19:44] like the type of rights.
[19:47] So, I think
[19:48] in terms of agreement or somewhere we need to add one column of rights which rights like
[19:54] this is exclusive abod rights and hbod for purdu for netflix yeah and youtube so this is very
[20:04] important so after exclusivity maybe we add another column of which type of rights or i can
[20:14] share you a list of all possible rights yeah and you just select which of which
[20:22] like which rights are it as we OD then exclusive for Pakistan only and all so I
[20:31] share you a PDF regarding how they maintain right what we know how they
[20:38] maintain yeah so there is a way to do to
[20:45] Maybe like if we see that if we can, I'm sharing a master data rights file with you.
[21:14] Okay, are they sharing in the same drive?
[21:18] I think it is a separate link.
[21:23] So, essentially we need to at the end from this agreement create this table.
[21:29] Okay.
[21:32] We have sent spreadsheet.
[21:40] Master data, right.
[21:42] so how we can use this
[21:45] for extracting
[21:46] part
[21:47] so at the end we need to create
[22:07] this table like what's the movie name
[22:09] year of release
[22:10] even like these things are fine we can remove like this year of star cast and all but from
[22:16] here like start date end date which territory then the cable satellite terrestrial maybe digital avod
[22:26] fvod which rights if it's there it's yes otherwise no okay okay then arabic dub all dubbing also
[22:37] there so you're like from that pdf if you whatever pdf we need to see it like from this
[22:45] uh contract extraction we need to get this type of output like master rights output master data
[22:54] yes so that we can add in like uh addition to what are there and essentially all these things
[23:02] will lead to this only.
[23:04] What we have created, I think
[23:05] there are some extra payment terms
[23:07] and all those things.
[23:09] But at the end, it will come
[23:11] out of it except the payment.
[23:13] So let's say payment and here
[23:15] some things are there.
[23:17] Even if you are saying after
[23:19] we have downloaded the CSV
[23:21] or
[23:21] after we have downloaded the CSV
[23:25] or JSON file,
[23:27] it should be in such way.
[23:29] Yes.
[23:32] So, but yeah man good start I see like almost 60-70% going in good direction I think some
[23:44] Once you try those previous runs you can understand how it is actually locating and how it is
[23:50] showing.
[23:51] How I can check those previous runs?
[23:53] You can see like below those export JSON and export CSV you can see previous runs.
[24:00] you can scroll those like media crop executed contract
[24:07] okay yes
[24:11] okay that is also i think we can image only but it is or it's a pdf
[24:20] like what uh the knowledge has sent me those pdfs
[24:25] okay once I am check this how it is identifying how it is so no payment terms is finding that
[24:37] okay so this is one file man only okay oh no no maybe in terms of scrolling previous
[24:45] page number and all can we make it scrollable such that uh uh like i do not know you can you can type
[24:57] you can select next page to next to the next next yeah but that's not a great experience like i'm
[25:02] saying okay okay i understood like if it is scrollable like what happens is it will it will
[25:07] scroll up i mean we have selected the page what we want to see now so that's why i'm going to
[25:14] only once it's shared so that's where like what we can do for that selected page we can highlight
[25:21] that page like let's see how we can highlight the entire page i'll show you one ui we have
[25:28] already built that uh then you'll be able to do that okay yeah so excluded right now
[25:35] So man, like you can directly verify that like, so one thing is we need to bring that
[25:46] kind of table.
[25:47] Yeah.
[25:48] And from the table, you just need to see like terms of agreement, I think it's not coming.
[25:55] So also we need to check with the legal team what exactly they mean by terms of agreement.
[26:00] territory we are able to identify excluded territory not there permitted languages are
[26:07] there the license and payment we need to check i think good like some already things already
[26:15] good in place i think bit tweaking is required in some you know like alignment on those uh
[26:21] the Excel file which I shared to you.
[26:25] What is that?
[26:27] The format of this CSV file, the rights register, master rights.
[26:33] Then I think it will be in good shape.
[26:36] Okay.
[26:38] So yeah, good start man.
[26:40] So just check, you can also check like where.
[26:43] I am able to see that, I am able to verify both.
[26:46] I will do that.
[26:48] here you can see that like the license and payment fees yeah so i am not sure see schedule
[26:55] so i just need to go to schedule here i'm opening the first one
[27:10] so if you i'm not sure if the full pdf is here now if it's a pdf if we make it fully
[27:17] scrollable we can do control f also and we can do the search really fast as well instead of just
[27:23] looking at each page okay so i'll show you that uh thing later tonight so then i need to leave
[27:31] but good start uh just do some the verification by yourself and see where we are lagging
[27:39] then we'll connect after dinner or somewhere time when you are like we can mutually agree like when
[27:46] you are free and your family free now they'll connect okay and then we'll close it i'll show
[27:52] you how that uh ui and all is running and can be made here okay cool man but yeah good shot man
[28:01] okay bye
<<<END_VERBATIM record=27>>>

---
## Addendum 2026-12-26 — Record 27 appended; this file now carries 27 records

Appended append-only by VS-L2-ORCHESTRATOR on 2026-12-26. Nothing above this line was edited.

- **Prefix integrity:** sha256 of the file before this append = `4d1ef16cba60be7e375af699a744fbad1b4dd3db5bccecd2ae0066d1644cf7ca` (367,839 bytes). The first 367,839 bytes after the append hash identically — verified PASS.
- **Scope now:** 27 records = 26 (24 audio calls + 2 transcript-only meetings) + Record 27 (2026-12-25 16:05 IST, Vinay Gahlot). The "26 records" statements in *How to read this file*, the *Manifest* and the *Integrity statement* above are superseded by this addendum; the earlier text is left in place so the history of the file stays auditable.
- **Manifest row for the new record:** | 27 | 2026-12-25 16:05 IST | Vinay Gahlot | not stated in transcript (1688.4 s from audio metadata) | `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/Vinay Gahlot(00917976828201)_20261225160544.mp3` | `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/TRANSCRIPT_whisper_large_v3.txt` | `f79db9917943298c` | — (not in index v2) |
- **Total source bytes copied into this file:** 306,658 + 17,676 = 324,334 bytes across 27 bodies.
- **Counterparty split:** 25 records with Vinay Gahlot (23 audio calls + 2 transcript-only meetings), 2 with Nilesh (records 20 and 24).

### Vinay meetings and calls — dated register (owner request, 2026-12-26)

**Meetings with Vinay — 3 on record in this file.**

| Date (IST) | Record | Start-time basis | Source transcript (body inlined in this file) | sha256 (first 16) | Recording status |
|---|---|---|---|---|---|
| 2026-12-09 | 14 | not stated in the source | manifest path `meetings_vinay/dec9_meeting_transcript.md` is **not present in the control plane**; the immutable copy that was used is `02_memory/sources/transcripts/provided/2026-12-09/sync_setup_evals_bank_transcript.md` (58,627 bytes, sha256 `d7c872b5bdd84d88…`, matches the Record 14 header) | `d7c872b5bdd84d88` | **No local audio.** Source header carries a Fathom share link: "VIEW RECORDING - 73 mins". |
| 2026-12-11 | 17 | not stated in the source | `02_memory/sources/transcripts/provided/2026-12-11/Dec 11 meeting.txt` (46,054 bytes, sha256 `9a7015bd73c5fa63…`, matches the Record 17 header); original DOCX sits beside it | `9a7015bd73c5fa63` | **No local audio.** Source header states "VIEW RECORDING - 57 mins"; `MANIFEST.json` records that no audio/video for this discussion was supplied. |
| 2026-12-25 16:05 | 27 | audio filename timestamp | `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/TRANSCRIPT_whisper_large_v3.txt` | `f79db9917943298c` | **Local audio present and verified:** `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/Vinay Gahlot(00917976828201)_20261225160544.mp3` (6,753,600 bytes, sha256 `994d71669899c9da…`). |

The 25 Dec session was scheduled as a meeting — see `00_governance/CURRENT_PROTOCOLS_2026-12-23/13_VINAY_2026-12-25_3PM_MEETING_PREP_AND_STAKEHOLDER_UPDATE.md` (3 PM prep) — and connected at 16:05 IST as the call recorded above. No third, separate Vinay meeting transcript exists anywhere on this machine's control-plane, Desktop or Downloads trees as of this append; a Desktop-wide search for `*meeting*` / `*vinay*` folders and files returned only the two meetings above, the P05 client-meeting batch (ZEE creative team, no Vinay participation), and the held Vault Vision lane's October meeting packet, which is outside this canon's scope (this canon starts 2026-11-04).

**All Vinay records in this file, by date.**

| Date / time (IST) | Record | Type | Audio on disk | Source transcript | sha256 (first 16) |
|---|---|---|---|---|---|
| 2026-11-04 21:07 IST | 1 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261104210731.txt`` | ``04af3d5a2ee05be9`` |
| 2026-11-04 22:08 IST | 2 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261104220816.txt`` | ``074611d1d2f1d7cd`` |
| 2026-11-11 23:06 IST | 3 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261111230655.txt`` | ``2efb59778b59f297`` |
| 2026-11-13 16:15 IST | 4 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261113161500.txt`` | ``10b4926f23c9c322`` |
| 2026-11-14 18:47 IST | 5 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261114184726.txt`` | ``15e81ef66f26fbfb`` |
| 2026-11-17 07:26 IST | 6 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/17-11-2026_07.26.txt`` | ``def2b74950f605fe`` |
| 2026-11-17 07:43 IST | 7 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/17-11-2026_07.43.txt`` | ``8f46f8b2f4ed5f9c`` |
| 2026-11-28 23:05 IST | 8 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261128230507.txt`` | ``a73a4915518e4d50`` |
| 2026-11-29 15:34 IST | 9 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261129153435.txt`` | ``68aea96fdbe0c4e3`` |
| 2026-12-04 13:47 IST | 10 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_20261204134750.txt`` | ``6bd48d4c3c413f01`` |
| 2026-12-07 12:25 IST | 11 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261207122532.txt`` | ``e2df4eb4fa7412a9`` |
| 2026-12-08 14:03 IST | 12 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261208140339.txt`` | ``de3f9a2e90fcdb54`` |
| 2026-12-09 14:07 IST | 13 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261209140740.txt`` | ``7b04bb9edaa92dc0`` |
| 2026-12-09, start time not stated in the source | 14 | meeting (transcript-only) | no local audio (source header carries a Fathom recording link) | ``meetings_vinay/dec9_meeting_transcript.md`` | ``d7c872b5bdd84d88`` |
| 2026-12-10 16:55 IST | 15 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261210165507.txt`` | ``4548cc9959ee1017`` |
| 2026-12-10 16:59 IST | 16 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261210165932.txt`` | ``cd4d652206194f36`` |
| 2026-12-11, start time not stated in the source | 17 | meeting (transcript-only) | no local audio (source header carries a Fathom recording link) | ``02_memory/sources/transcripts/provided/2026-12-11/Dec 11 meeting.txt`` | ``9a7015bd73c5fa63`` |
| 2026-12-12 18:27 IST | 18 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261212182753.txt`` | ``bc39a875b90f38c9`` |
| 2026-12-14 11:47 IST | 19 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261214114756.txt`` | ``b5c2c599b4f8e674`` |
| 2026-12-15 22:14 IST | 21 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261215221425.txt`` | ``acd82057e82acb4b`` |
| 2026-12-16 13:28 IST | 22 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_20261216_132842.txt`` | ``5c93902496a0d27e`` |
| 2026-12-17 11:35 IST | 23 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261217113553.txt`` | ``e7fe3b9d9ebb0a31`` |
| 2026-12-20 20:04 IST | 25 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261220200429.txt`` | ``f4ee1f39b33b8a5b`` |
| 2026-12-21 16:29 IST | 26 | call | audio path listed in manifest, file NOT found on disk | ``02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261221162900.txt`` | ``68bdcf37c80b7e5c`` |
| 2026-12-25 16:05 IST | 27 | call | local audio present, verified on disk | `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/TRANSCRIPT_whisper_large_v3.txt` | `f79db9917943298c` |

**Not in this register:** records 20 (2026-12-14 12:52 IST) and 24 (2026-12-17 17:53 IST) are Nilesh calls. They remain in this file as records, but they are not Vinay meetings or calls.

---
