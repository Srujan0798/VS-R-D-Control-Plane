# Vinay–Srujan Call Register — canonical source inventory

**Verified:** 2026-12-11 · **Scope:** 15 recorded calls, 4 Nov–10 Dec 2026; all 15 have text transcripts and normalized event/report routing. The 11 Dec Choda/Vinay discussion is an additional provided transcript-only meeting record, not a sixteenth local recording. R2 Otter is an external interview and is excluded. The separate 28/29 Nov resolution conversation remains user-provided history, not another recording.

This register maps the master directive's logical `03_CALLS` roles onto the existing archive; it does not create a second source tree. Raw audio, transcripts, checked notes and structured events retain their existing canonical locations.

## Status legend

- **SM** — current bytes match `02_memory/sources/SOURCES_SHA256.txt`.
- **EM** — current bytes match the structured call event.
- **U** — no recorded checksum entry was located; this is an inventory omission, not a mismatch. Current hash is supplied where useful.
- Speaker attribution in notes is contextual. Machine/provided transcripts do **not** provide reliable speaker diarization.

## Logical layout mapping

| Directive role | Canonical existing location |
|---|---|
| `raw/` | `_originals_received_2026-12-03/Vinay/` (all 11 recordings after the 7 Dec lossless move) |
| `transcripts/` | `02_memory/sources/transcripts/local_whisper/` and `02_memory/sources/transcripts/provided/` |
| `call_notes/` | `02_memory/knowledge/calls/`; structured supplements in `02_memory/events/` and `06_reports/` |
| `CALL_REGISTER.md` | This file |
| Expectations history | `01_portfolio/VINAY_CEO_INTENT_AND_OWNERSHIP_PLAYBOOK.md`, `01_portfolio/VINAY_LEDGER.md`, `02_memory/knowledge/calls/CALLS_SYNTHESIS.md` |
| Decision/commitment evidence | Per-call `.checked.json`, plus structured events for 29 Nov, 4 Dec and 7 Dec |
| Action register | `01_portfolio/VINAY_LEDGER.md`, `02_memory/knowledge/calls/CALLS_SYNTHESIS.md` §5, current dispatch packets |

## Chronological register

### 1. `call_2026-11-04_2107` — 4 Nov 2026 21:07

- **Raw:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(00917976828201)_20261104210731.mp3`
- **Duration:** 88.944 s (01:28.944)
- **Raw SHA-256:** `6b3e3cb11e57bd75b7b0ae365c58209c9674308c190df50caa7af9864d809d03` — SM
- **Transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_00917976828201__20261104210731.{txt,json}` — SM; 14 segments, 00:00–01:26.68.
- **Notes:** `02_memory/knowledge/calls/call_2026-11-04_2107.{md,json,checked.json}` — checked QC 7 kept / 13 dropped.

### 2. `call_2026-11-04_2208` — 4 Nov 2026 22:08

- **Raw:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(00917976828201)_20261104220816.mp3`
- **Duration:** 246.984 s (04:06.984)
- **Raw SHA-256:** `8da8cbdb765ebb5a5c2c5a26320e6a9da77baead9bfe8373a1f95490cc49576d` — SM
- **Transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_00917976828201__20261104220816.{txt,json}` — SM; 67 segments, 00:00–04:04.72.
- **Notes:** `02_memory/knowledge/calls/call_2026-11-04_2208.{md,json,checked.json}` — checked QC 20 kept / 9 dropped.

### 3. `call_2026-11-11_2306` — 11 Nov 2026 23:06

- **Raw:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261111230655.mp3`
- **Duration:** 394.680 s (06:34.680)
- **Raw SHA-256:** `7ea2cfb53d44cde4a2828bb36d7d1c34bd56f1de94d56e7d51e01d1636b5f72a` — SM
- **Transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_07976828201__20261111230655.{txt,json}` — SM; 64 segments, 00:00–06:35.84. Final segment extends ~1.16 s beyond container duration; flagged, not treated as extra audio.
- **Notes:** `02_memory/knowledge/calls/call_2026-11-11_2306.{md,json,checked.json}` — checked QC 19 kept / 21 dropped.

### 4. `call_2026-11-13_1615` — 13 Nov 2026 16:15

- **Raw:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261113161500.mp3`
- **Duration:** 2,452.416 s (40:52.416)
- **Raw SHA-256:** `ed4e8a751afb70899c9f869a4f54b7a35a8d3cb741e618739c05e8672a9183ae` — SM
- **Transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_07976828201__20261113161500.{txt,json}` — SM; 505 segments, 00:00–40:48.06.
- **Notes:** `02_memory/knowledge/calls/call_2026-11-13_1615.{md,json,checked.json}` — checked QC 80 kept / 2 dropped.

### 5. `call_2026-11-14_1847` — 14 Nov 2026 18:47

- **Raw:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261114184726.mp3`
- **Duration:** 874.872 s (14:34.872)
- **Raw SHA-256:** `33acf6a7f1723567ecc6f78755f88db810082a6edbfa8138de663031ca1712cf` — SM
- **Transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_07976828201__20261114184726.{txt,json}` — SM; 165 segments, 00:00–14:32.72.
- **Notes:** `02_memory/knowledge/calls/call_2026-11-14_1847.{md,json,checked.json}` — checked QC 77 kept / 26 dropped.

### 6. `call_2026-11-17_0726` — 17 Nov 2026 07:26

- **Raw:** `_originals_received_2026-12-03/Vinay/17-11-2026 07.26.m4a`
- **Duration:** 279.273 s (04:39.273)
- **Raw SHA-256:** `69e256f622600e96781436b136e651a5449ab35801cd62f9884777b8a372835c` — SM
- **Local transcript:** `02_memory/sources/transcripts/local_whisper/17-11-2026_07.26.{txt,json}` — SM; 65 segments, 00:00–04:39.42.
- **Provided transcript:** `02_memory/sources/transcripts/provided/17-11-2026_07.26.transcribe-free.json` — SM; 27 timestamped segments, 00:00.82–04:37.41; empty speaker fields.
- **Notes:** `02_memory/knowledge/calls/call_2026-11-17_0726.{md,json,checked.json}` — checked QC 23 kept / 0 dropped.

### 7. `call_2026-11-17_0743` — 17 Nov 2026 07:43

- **Raw:** `_originals_received_2026-12-03/Vinay/17-11-2026 07.43.m4a`
- **Duration:** 1,073.897 s (17:53.897)
- **Raw SHA-256:** `fd757fc1686ab86c1d0ca63d0d94cd4d910de43e6599d14eb98f9902f0201a0f` — SM
- **Local transcript:** `02_memory/sources/transcripts/local_whisper/17-11-2026_07.43.{txt,json}` — SM; 167 segments, 00:00–17:54.02.
- **Provided transcript:** `02_memory/sources/transcripts/provided/17-11-2026_07.43.transcribe-free.json` — SM; 98 timestamped segments, ending 17:50.169625; empty speaker fields.
- **Notes:** `02_memory/knowledge/calls/call_2026-11-17_0743.{md,json,checked.json}` — checked QC 62 kept / 0 dropped.

### 8. `call_2026-11-28_2305` — 28 Nov 2026 23:05

- **Raw:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(00917976828201)_20261128230507.mp3`
- **Duration:** 758.904 s (12:38.904)
- **Raw SHA-256:** `c40d85bb241bdd14f3621ea045807cb3095441cfcabf3b16e573e8dd618fb751` — SM
- **Transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_00917976828201__20261128230507.{txt,json}` — SM; 157 segments, 00:00–12:38.18.
- **Notes:** `02_memory/knowledge/calls/call_2026-11-28_2305.{md,json,checked.json}` — checked QC 19 kept / 27 dropped.
- **History caution:** the subsequent resolution occurred in a separate unrecorded WhatsApp conversation; do not reopen this resolved disagreement as current status.

### 9. `call_2026-11-29_1534` — 29 Nov 2026 15:34

- **Raw:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261129153435.mp3`
- **Duration:** 852.720 s (14:12.720)
- **Raw SHA-256:** `a43422efaefb7baa64dbb8e74a32411df593f1830d4cbee3aaf44fe5fa7984c4` — SM
- **Local transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_07976828201__20261129153435.{txt,json}` — SM; 181 segments, 00:00–14:06.70.
- **Provided transcript:** `02_memory/sources/transcripts/provided/2026-11-29_1534.transcribe-free.json` — 149 timestamped segments, 00:00.21–14:08.73; empty speaker fields. SHA-256 `5eddab6792b89bf610393ea20add635c8fdd9bad9247fb79ed38e671d7f9cc05` — SM.
- **Duplicate provided copy:** `02_memory/sources/Vinay_Gahlot_07976828201__20261129153435.json` — byte-identical; one source, not independent evidence.
- **Notes/event:** `02_memory/knowledge/calls/call_2026-11-29_1534.{md,json,checked.json}`; `02_memory/events/2026-11-29_call_vinay_001.json` — checked QC 44 kept / 8 dropped.

### 10. `call_2026-12-04_1347` — 4 Dec 2026 13:47

- **Raw:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(00917976828201)_20261204134750.mp3`
- **Duration:** 1,007.232 s (16:47.232)
- **Raw SHA-256:** `be768dd47986b171716f48b44bc3f13c2adba3060e5a89c0e632975b5b0814ad` — EM
- **Transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_20261204134750.txt` — 298 coarse timestamp rows. Current SHA-256 `6bd48d4c3c413f017bbe641bf0dc9cb2058a89f34e283ac378202409fc567685` — U.
- **Timestamp anomaly:** final row `[1006-1036]` ends 28.8 s beyond the actual audio. Do not treat the overrun as extra verified audio.
- **Notes/event:** `02_memory/knowledge/calls/call_2026-12-04_1347.{md,json,checked.json}`; `02_memory/events/2026-12-04_call_vinay_002.json` — checked QC 47 kept / 0 dropped.
- **Gap:** no local Whisper JSON and no `SOURCES_SHA256.txt` entry. Historical event path under `02_memory/sources/audio/` is stale; the raw path above is current.

### 11. `call_2026-12-07_1225` — 7 Dec 2026, recorded tail + separate recollection

#### A. Actual recorded tail

- **Raw:** `_originals_received_2026-12-03/Vinay/Vinay Gahlot(07976828201)_20261207122532.mp3`
- **Container duration:** 266.280 s (04:26.280). Transcribed tail ends at 263.76 s (04:23.76), explaining earlier rounded “4m24s” wording.
- **Raw SHA-256:** `036ef48b6951b35eae037092c41e3742989ac3cf4ccf5130bc350a5a9f4bb197` — EM
- **Transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_07976828201__20261207122532.{txt,json}` — 45 segments, 00:00–04:23.76; JSON has word timestamps. TXT `787c6d22db65291bcfddf8993900e046fac85d993067fbd88657f48ce6b5a571`; JSON `d71a694dca7b157c596fb450a5b8eab0cfc0903287417c0c3a19082492d3f371` — EM.
- **Structured evidence:** `02_memory/events/2026-12-07_call_vinay_003.json`; `06_reports/2026-12-07_call_003_portfolio_report.md`.
- **Speaker caution:** no source-level diarization; Vinay/Srujan labels in derived notes are contextual.

#### B. First approximately 16 minutes — recollection only

- **Account:** `02_memory/sources/transcripts/provided/2026-12-07_1225_unrecorded_16min_srujan_account.txt`
- **Current SHA-256:** `57dbed208263b8d7fd030c0258648aba40046adc263e9960ace131f926b757db` — U.
- This is Srujan's contemporaneous first-person account. It is **not** a recording or verified verbatim transcript. Quotes inside it are paraphrase/recollection and broad time ranges, not segment-level audio timestamps.
- No raw audio exists for these approximately 16 minutes. Exact 959k/1-lakh meaning remains unresolved and is excluded from CEO claims.

#### C. Integration status

- The 7 Dec call is included here and in the 11-call playbook/ledger. It has no standard `call_2026-12-07_1225.{json,checked.json}` triad and is not merged into the old ten-call quote-check artifact merely to appear complete.
- `02_memory/sources/CALL_ID_MAP.txt` now includes the 7 Dec normalized stem.

### 12. `call_2026-12-08_1403` — 8 Dec 2026 14:03

- **Raw:** `02_memory/sources/recordings/2026-12-08/Vinay Gahlot(00917976828201)_20261208140339.mp3`, SHA-256 `30834bc9511dd8b282b1b1a49e3f4df813b596b74e95b609824208f8ed831fd4`.
- **Transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_00917976828201__20261208140339.{txt,json}` — 125 segments, local/offline Whisper; no reliable diarization.
- **Normalized meaning:** `02_memory/events/2026-12-08_call_vinay_004.json`; integrated report `06_reports/2026-12-08_call_004_portfolio_report.md`.
- **Routing:** RAG-RL original-evidence/package correction, Medical method mapping only, Vault Vision read-only GPU preflight. No agent external send.

### 13. `call_2026-12-09_1407` — 9 Dec 2026 14:07 (Call 13)

- **Raw:** `02_memory/sources/recordings/2026-12-09/Vinay Gahlot(07976828201)_20261209140740.mp3`, SHA-256 `e4ea65f90f2e4631652ee42dff6d0d339704d6d52948e34efbdd5c36e45317a1`.
- **Transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_07976828201__20261209140740.{txt,json}` — 223 segments / 26m24s, local/offline Whisper.
- **Normalized meaning:** `02_memory/events/2026-12-09_call_vinay_005.json`; integrated report `06_reports/2026-12-09_call_005_portfolio_report.md`; knowledge triad `02_memory/knowledge/calls/call_2026-12-09_1407.{md,json,checked.json}`.
- **Boundary:** this is the RAG-RL method/commercial/protocol call, **not** a P05 requirements source. P05 handoff material that labels it as P05 evidence is corrected in execution.

### 14. `call_2026-12-10_1655` — 10 Dec 2026 16:55 (P05 scheduling)

- **Raw:** `02_memory/sources/recordings/2026-12-10/Vinay Gahlot(00917976828201)_20261210165507.mp3`, SHA-256 `d1191998b66c07b690b0801cad47c1618dc6a0d4bc97c08dcb2ba3f7ff7a196a`.
- **Transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_00917976828201__20261210165507.{txt,json}` — 29 segments / 64.368s; also a provided Descript transcript under `02_memory/sources/transcripts/provided/2026-12-10-R2/`.
- **Normalized meaning:** `02_memory/events/2026-12-10_call_vinay_007.json` items C15-F01/C15-F02. This short call announces a new project/proposal and scheduling only.

### 15. `call_2026-12-10_1659` — 10 Dec 2026 16:59 (P05 requirements)

- **Raw:** `02_memory/sources/recordings/2026-12-10/Vinay Gahlot(07976828201)_20261210165932.mp3`, SHA-256 `6f43fd8155425df330d51c3987c416bd455205152172a834412310869abc4349`.
- **Transcript:** `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_07976828201__20261210165932.{txt,json}` — 58 segments / 497.928s, local/offline Whisper.
- **Normalized meaning:** `02_memory/events/2026-12-10_call_vinay_007.json` items C16-F01…C16-C02; P05 intake and live execution packet `P05-2026-12-11-002`.
- **Established scope:** confidential media client; TV-serial creative second brain; sourced recommendations from internal data; autonomous research plus interactive queries; local/current evidence; non-technical proposal audience; previous vendor pilot failure. At this call, requirements PDF/video were committed but not evidenced as received; the 11 Dec source batch supplies later meeting/strategy/sample-data material but does not prove every promised video/PDF or complete corpus arrived.

### 16. `meeting_2026-12-11_choda_vinay` — 11 Dec 2026 (provided transcript only)

- **Original:** `02_memory/sources/transcripts/provided/2026-12-11/Dec 11 meeting.docx`, SHA-256 `ad47b147c1e4e94ff724e5c1c858fb640f97ae1187a70e147cb89a004bb2ca5a`; byte-identical project copy retained in P05.
- **Derived text:** `02_memory/sources/transcripts/provided/2026-12-11/Dec 11 meeting.txt`, 387 lines, SHA-256 `9a7015bd73c5fa630bce0c47ed8a60dcb3cf7f7ece61ba0331e2c0a1886dcd9c`; CP/project copies are byte-identical. Manifest: `02_memory/sources/transcripts/provided/2026-12-11/MANIFEST.json`.
- **Recording boundary:** the document references a 57-minute recording, but no audio/video file is supplied. Speaker labels and garbled turns remain machine-transcript evidence, not audio-verified attribution.
- **Normalized meaning:** `02_memory/events/2026-12-11_call_vinay_008.json`; source-batch event `02_memory/events/2026-12-11_p05_client_source_batch_001.json`.
- **Routing:** P05 `P05-2026-12-11-003` plus `P05-2026-12-11-003A`; all other projects NO_CHANGE. Internal EOD high-level technical proposal; Vinay owns pricing; deterministic/hybrid design, scene-aligned Show Memory, human decisions and conservative on-prem/no-third-party target envelope. No external send or client/pilot approval is established.

## Source-integrity gaps and dispositions

1. **7 Dec note triad:** absent. Use the structured event and portfolio report; do not fabricate a checked JSON or speaker labels.
2. **4 Dec JSON/checksum:** absent. Preserve the TXT anomaly and record a future local-JSON backfill only if genuinely needed; do not re-transcribe over the original.
3. **Historical audio ZIP:** `02_memory/sources/audio/Vinay-20261202T192507Z-1-001.zip` is absent from the working tree but verified in Git index (`3e487fb5fd611dab33ef9f1a4288d56922fc4a94faafb02be52565081bc643b5`). All nine member recordings survive individually under `_originals_received_2026-12-03/Vinay/`; nothing is missing.
4. **Duplicate derivatives:** `02_memory/knowledge/inputs/`, `03_call_ingestion/inbox/`, and `02_memory/knowledge/packs/` contain derived copies. They are not independent sources and must not supersede canonical transcripts/checked notes.
5. **Speaker attribution:** no reliable diarization exists across the corpus. Keep Vinay/Srujan labels qualified unless directly supported by context.
6. **7 Dec source map/synthesis:** this register and `CALL_ID_MAP.txt` now include Call 11; the old ten-call synthesis and quote-check remain historical until deliberately revalidated.

## Current next actions

- Preserve all raw sources and existing checked history unchanged.
- Use `01_portfolio/VINAY_LEDGER.md` as the action/expectation index and this register as the source/evidence index.
- Complete only the missing evidence genuinely required for current delivery; do not rerun all 11 calls or create another documentation tree.
