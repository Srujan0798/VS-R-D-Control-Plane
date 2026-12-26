# WhatsApp Source Intake Receipt — 2026-12-27

## Archives moved into the project
- `02_memory/sources/whatsapp_ingest_2026-12-27/WhatsApp Chat with Vinay Gahlot.zip` (7,876,573 B, SHA-256 `d3bba43dc090b6d1270fd5c17e4e9e87f410504237c9822f266098d8362b8dc2`).
- `02_memory/sources/whatsapp_ingest_2026-12-27/WhatsApp Chat with Nilesh.zip` (10,675 B, SHA-256 `3f3664867370c3cb2808989154c4bc37d575e07c29d849e87b40458c92c2f913`).

Originals moved from Downloads; hashes unchanged.

## Extracted
- Vinay: 37 files; chat 1,664 lines; includes RAGRL reports, `VINAY_DIRECTION_2026-11-12.pdf`, DOC PDFs/DOCX, images, and the RAG-RL methodology docx.
- Nilesh: 3 files; chat 224 lines; `VINAY_TEST_GUIDE.md` (5,595 B) and `TESTER_GUIDE.md` (1,998 B).
- `MANIFEST.sha256`: 42 entries covering every extracted file; generated this turn.

## Read / indexed
- `VINAY_TEST_GUIDE.md`: Video Finder TB-V1.2, 12 verified queries, 42/50 within ±5 s, 43/50 with the 16-second window, median 452 ms, 3 CC-BY clips, limits (spoken dialogue weak, English only, 3 clips).
- `TESTER_GUIDE.md`: Contract OCR TA-V1.3, 14 attributes, synthetic fixtures only, correctness vs human gold NOT MEASURED, 180-second budget / 503 busy.
- Vinay chat tail (19/12/26–25/12/26): MED-RX white-band variant clean with 35 medications but no accuracy number; independent clinician gold still needed; 25/12/26 3 pm meeting.
- Nilesh chat tail (23/12/26): review "seems fine"; then instruction to deprioritize video RAG, prioritize contract, share the whole folder as a zip, and use Gemini to cross-check/debug attribute extraction; says he is also using Gemini.

## Routing
- Theme A / Contract OCR: Nilesh's 23/12/26 instruction (prioritize contract testing; share folder zip; Gemini cross-check) → L1-A/L0-A.
- Theme B / Video RAG: Vinay's 23/12/26 deployment status (20/22 gates) but Nilesh says deprioritize new work → hold new feature scope, keep production.
- MED-RX-05: 19/12 status; independent clinician gold still required; release remains blocked.
- Source vault: both zips ingested; remaining docx/pdf/jpg members extracted/hashed but not all read — label `EXPECTED_INPUT` until read.

## Not reproduced
- Access keys and any credentials in the chats are not copied into this receipt.