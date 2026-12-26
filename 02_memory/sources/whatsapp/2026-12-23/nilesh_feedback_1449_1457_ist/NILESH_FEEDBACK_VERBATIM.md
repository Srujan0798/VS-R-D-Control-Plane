# Nilesh WhatsApp feedback — 23 Dec 2026, 14:49–14:57 IST

- **Source type:** owner-relayed WhatsApp thread excerpt (Nilesh ↔ owner Srujan, contact "no need")
- **Recorded:** 2026-12-23 15:05 IST
- **Note:** `~/Downloads/WhatsApp Chat with Nilesh.zip` (export created 14:32 IST) predates these messages; it ends at Nilesh's 14:31 IST "Okay". These lines were relayed by the owner and are reproduced verbatim below.

## Verbatim (Theme A — contract part)

| Time (IST) | Speaker | Message |
|---|---|---|
| 14:52:27 | Nilesh | And in contract one it seems good but we have to do more and more testing by putting contracts and checking are we getting exact attributes |
| 14:53:05 | Nilesh | As for some it is still not getting correct while for most it is giving correct ones |
| 14:53:26 | owner | ok i wil improve thsoee |
| 14:53:39 | Nilesh | Can you share you code on github |
| 14:54:02 | owner | i will send the files bro i cant send the github |
| 14:54:02 | owner | i havent set it up |
| 14:54:29 | Nilesh | Okay then share me the whole folder in zip format and not files |
| 14:54:50 | owner | do u need both or only contract |
| — | Nilesh | only Contract |
| 14:56:43 | Nilesh | I would recommend you to put contracts on gemini etc , anything and ask that to extract attributes and then upload same contract here and test each attributes value and try to debug where they went wrong |
| 14:57:13 | owner | ha i am aslo usng gemini ,, |
| 14:57:30 | Nilesh | Do this it will help you |

## Verbatim (Theme B — video RAG priority)

| Time (IST) | Speaker | Message |
|---|---|---|
| 14:50:18 | Nilesh | See first of all don't focus on video rag much for now |
| 14:50:25 | Nilesh | So coming on contract part |
| 14:50:37 | Nilesh | Just to know which model are we using now |

Also in the same thread the owner answered Nilesh "i am using qwen" to the model question. Current deployed TA-V1.3 fact: deterministic local engine — PyMuPDF 1.27.2.3 (text layer) + RapidOCR 3.10.1 / ONNX Runtime 1.26.0 (scanned pages), 0 external model calls; Qwen2.5-VL 7B via local Ollama was the earlier scanned-page candidate route (W5), not part of TA-V1.3.

## L0-A actions taken (owner-requested) — 2026-12-23 15:04 IST

- Built contract-only zip for owner to send Nilesh: `/Users/srujansai/Desktop/ZEE_THEME_A_CONTRACT_TA-V1.3_2026-12-23.zip`
  - 2.4 MB, 153 files, sha256 `6fbc11231c147b25bb79a703b91414c23ab9e2c2471e640424076e60b73b1913`
  - Contents: `product/`, `frontend/` (src + dist), `tests/`, `e2e/`, `tools/`, `docs/`, `hosting/`, `hosted/TESTER_GUIDE.md` + `CURRENT_URL.txt`, `synthetic_corpus/` (9 synthetic PDFs), `README.md`, `DEFECTS.md`, `README_FIRST.md`, `start.sh`, `stop.sh`.
  - Safety scan: 0 access-key hits, 0 real-contract filenames/hashes, 0 non-synthetic PDFs.
  - Smoke test: start → `/api/health` → extract `01_direct_table_all14.pdf` (14/14 FOUND) → stop.
- No production changes; live TA-V1.3 untouched.

## L1 notifications sent

- L1-A (`bd8ab14b-97e1-4e9b-a504-dd1f78297759`) — full update + requested ledger/TA-V1.4 scope updates; message queued (agent quota-limited at 15:05 IST, reset ~10 min).
- L1-B (`bde94b22-b2f5-435d-833c-d3e803c548f8`) — video deprioritization + pause new TB work, keep live production maintenance-only; message queued (agent quota-limited at 15:05 IST, reset ~5 min).
