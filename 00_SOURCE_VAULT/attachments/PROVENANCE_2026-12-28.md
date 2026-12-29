# PROVENANCE MANIFEST — 2026-12-28 (IST)

**Ingest window:** 2026-12-28 22:02–22:06 IST · **Worker:** ingestion worker (dispatched) · **Rule:** copy never move; originals in `~/Downloads` preserved immutably; nothing modified or deleted at source.

## 1. The 6 owner sources (verified sha256 BEFORE copy — all matched expected values; no STOP triggered)

| # | Original path | Vault path | Bytes | SHA-256 | Ingest time (IST) | Notes |
|---|---|---|---:|---|---|---|
| 1 | `/Users/srujansai/Downloads/Brainstorming before final architecture.docx` | `00_SOURCE_VAULT/attachments/SOURCE_2026-12-28_Brainstorming before final architecture.docx` | 269,084 | `3e066d9dfc74929cc10713be8fe1171eb5526a1b3f491b5d64f900252b5a31a9` | 2026-12-28 22:02 | Copy hash-identical to original |
| 2 | `/Users/srujansai/Downloads/Content Intelligence .docx` | `00_SOURCE_VAULT/attachments/SOURCE_2026-12-28_Content Intelligence .docx` | 433,266 | `19e27f49984a777ec6d9b596b176acb9235be5318b80e690a69452c3e519f2e5` | 2026-12-28 22:02 | Copy hash-identical to original |
| 3 | `/Users/srujansai/Downloads/serial intelligence and search architecture - implementation plan.docx` | `00_SOURCE_VAULT/attachments/SOURCE_2026-12-28_serial intelligence and search architecture - implementation plan.docx` | 423,973 | `e1c590eb62a19fecc02124277978776a9c95173a62c91f0b57c93b674984c062` | 2026-12-28 22:02 | Copy hash-identical to original |
| 4 | `/Users/srujansai/Downloads/Vinay Gahlot(00917976828201)_20261225160544.mp3` | NOT copied — already ingested as call 27 | 6,753,600 | `994d71669899c9dafb7f0e90917631ec39f3da1f0bf72e18c21e9ac8cd7e7ed4` | 2026-12-28 22:02 | Existing vault copy: `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/Vinay Gahlot(00917976828201)_20261225160544.mp3` (call 27, `calls/27_2026-12-25_1605_vinay-gahlot/`). Downloads copy hash **matches call 27 exactly** (size + sha256). Recorded as match; not duplicated. |
| 5 | `/Users/srujansai/Downloads/Vinay Gahlot(00917976828201)_20261228132802.mp3` | `00_SOURCE_VAULT/calls/28_2026-12-28_1328_vinay-gahlot/Vinay Gahlot(00917976828201)_20261228132802.mp3` | 1,481,472 | `79a7b8017f505481e64a0e691b54a4cc62d1fd0d09d59ff7fecfe296a33bc435` | 2026-12-28 22:02 | New call folder created; copy hash-identical to original |
| 6 | `/Users/srujansai/Downloads/WhatsApp Chat with Vinay Gahlot.zip` | `00_SOURCE_VAULT/attachments/SOURCE_2026-12-28_WhatsApp Chat with Vinay Gahlot.zip` | 7,882,280 | `66decde83fc9d2d69e1ca6d5fbcee8a8be1b9cc8810cfbed0e83fce671c10118` | 2026-12-28 22:02 | Copy hash-identical to original; contents also extracted (see §2) |

## 2. Derived files produced during this ingest

| Derived file | Vault path | Bytes | SHA-256 | Produced |
|---|---|---:|---|---|
| Extracted verbatim text (docx 1) | `00_SOURCE_VAULT/attachments/SOURCE_2026-12-28_Brainstorming before final architecture.txt` | 54,002 | `3e732cda701306c228c42e27f4486ae98eb86cd68703f0ecf4e81a08f3cc8c4a` | 2026-12-28 22:03 (python zipfile + word/document.xml, paragraph breaks preserved, not summarised) |
| Extracted verbatim text (docx 2) | `00_SOURCE_VAULT/attachments/SOURCE_2026-12-28_Content Intelligence .txt` | 109,643 | `b090e8160816fa12540f0fd1dbdff853f409b5f2067130e0b3cc97fadff3ed5d` | 2026-12-28 22:03 |
| Extracted verbatim text (docx 3) | `00_SOURCE_VAULT/attachments/SOURCE_2026-12-28_serial intelligence and search architecture - implementation plan.txt` | 57,312 | `c8ea6d1719c716fcaf19a9d117838143b109a4775ccd51db3fc6c6ccb52ae87c` | 2026-12-28 22:03 |
| WhatsApp export extracted contents | `02_memory/sources/whatsapp/2026-12-28/` (37 files) | chat txt 141,146 B | chat txt `e82e6f8cb2c3d642e2f9c4a52f6b8b5e7efaa1b6c84de15d84bc9c4964b9d5b2` | 2026-12-28 22:04 (unzip -o). Prescription images (`IMG-20261215-WA0002..0006`, `IMG-20261218-WA0004..0008`) and `DOC-20261216-WA0001..0005.txt` present but **not opened** (G-PHI convention, per existing 23 Dec vault zip handling). |

## 3. New call folder

`00_SOURCE_VAULT/calls/28_2026-12-28_1328_vinay-gahlot/` — contains `ATTACHMENTS.md` (size + sha256) and `CALL_HYBRID.md` (transcription status + evidence below).

## 4. Transcription status — 28 Dec 13:28 call

**SUCCESSFUL (local, offline).**
- Command: `python3 /tmp/transcribe28.py` → **exit code 0**
- Pre-step: `ffmpeg -y -i <mp3> -ar 16000 -ac 1 -c:a pcm_s16le /tmp/call28_16k.wav` → exit 0 (16 kHz mono WAV, 370.4 s)
- Model: sherpa-onnx NVIDIA parakeet-tdt-0.6b-v2-int8 at `/Users/srujansai/Desktop/_paseo_binary_backup_2026-12-27/models/local-speech/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/` (encoder.int8.onnx / decoder.int8.onnx / joiner.int8.onnx / tokens.txt)
- Method: audio split at silences into 20 segments (whole-clip decode unstable past ~69 s per model README); each segment decoded and concatenated, verbatim.
- Output written to `CALL_HYBRID.md` in the new call folder (timestamped, no speaker diarization — attribution undifferentiated; English-only model, Hindi/Hinglish may be imperfectly rendered).
- Transcript NOT invented; all text is decoder output. Nothing summarised.

## 5. 25 Dec 16:05 mp3 (call 27) match

Downloads copy `/Users/srujansai/Downloads/Vinay Gahlot(00917976828201)_20261225160544.mp3` (6,753,600 B, sha256 `994d71669899c9dafb7f0e90917631ec39f3da1f0bf72e18c21e9ac8cd7e7ed4`) compared against existing call-27 vault copy `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/Vinay Gahlot(00917976828201)_20261225160544.mp3` (6,753,600 B, same sha256) → **MATCH**. Not duplicated.
