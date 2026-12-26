# CHAT HYBRID — Vault Stack — RAG RL group — through 2026-12-09

> Canonical date-organized chat record in the Vault Stack Control Plane Source Vault.
> Built 2026-12-23 21:00 IST by VS-L2-ORCHESTRATOR. Source exports are preserved untouched; this file is derived.
> The primary export is copied verbatim; variant-only lines from earlier/superseded exports follow, deduplicated.

## 1. Facts & provenance

- **Thread ID:** `CHAT-rag-rl-group`
- **Thread:** Vault Stack — RAG RL group
- **Coverage (primary export):** 2026-11-30 → 2026-12-09
- **Messages in primary export (parsed):** 28
- **Senders in primary:** (system), Vinay Gahlot, no need
- **Primary (newest, most complete) export:** `02_memory/sources/whatsapp/2026-12-10-R2/WhatsApp_Chat_with_RAG_RL_RAG.txt` — 5,079 bytes, sha256 `8b378094af787407d858e71e81fc09026a830c2a8f3b37e4cdcc7a58eb83ab7a`
- **Variant-only messages preserved (not in primary, deduplicated):** 0 (of which same-timestamp alternative text: 0)

### Source variants merged (all preserved on disk, untouched)

| Role | Path | Format | Coverage | Msgs | Bytes | sha256 (16) | Variant-only msgs |
|---|---|---|---|---|---|---|---|
| PRIMARY | `02_memory/sources/whatsapp/2026-12-10-R2/WhatsApp_Chat_with_RAG_RL_RAG.txt` | WhatsApp txt | 2026-11-30 → 2026-12-09 | 28 | 5,079 | `8b378094af787407` | — |

## 2. Primary export — verbatim

Everything between the fences is the untouched primary export text (no edits):

````text
30/11/26, 10:11 pm - Messages and calls are end-to-end encrypted. Only people in this chat can read, listen to, or share them. *Learn more*
30/11/26, 10:05 pm - You created group "RAG RL 📥".
30/11/26, 10:05 pm - This group was added to the community "Vault Stack 🐦‍🔥." Tap to view.
01/12/26, 1:13 pm - no need: Experiment (11 Reliance filings, 20 rules, 126 questions; 6 filings for building, 5 held out as a test set, giving 56 test questions):

>Finding the right page: keyword search (BM25) gets the right page first 65% of the time. ARI (a small model trained in 25 s on a CPU) and STAIR (a fine-tuned Qwen 1.5B trained on Kaggle's GPU) both reach 96%.
>Getting the answer: hand-written rules got 48/56 right with 0 wrong. A local AI model (phi3) alone got about 35/56 right with 13 wrong, because it makes things up.
>Combined system: rules, then re-OCR of damaged rows, then a vision model, then a person. It got 54/56 right with 0 wrong, and the other 2 go to a person with the page number.
>Findings: search isn't the bottleneck, since ARI nearly always finds the page. Small local models answering alone are the problem. My first combination was worse (7 wrong) because it sent "not in this filing" cases and damaged rows to the AI, and I fixed that.
>Product bug found: financials.py matched numbers to years by column position, so a row that lost a cell would silently misdate numbers. It now skips such rows, with a test.

>Limitations: the test set is small (56 questions) and all from one company. The page text comes from the OCR layer already embedded in the scanned PDFs (extracted with pdftotext -layout), not from Docling. The app has no PDF upload yet.

>Next: test on another company's filings, compare Docling's table output on the damaged rows, and benchmark against the other interns' work when it's shared.
03/12/26, 7:52 pm - no need: RAGRL - Detailed report for Vinay - [REDACTED_PHONE].docx (file attached)
RAGRL - Detailed report for Vinay - [REDACTED_PHONE]
03/12/26, 7:52 pm - no need: RAGRL - Short note for Vinay - [REDACTED_PHONE].docx (file attached)
RAGRL - Short note for Vinay - [REDACTED_PHONE]
03/12/26, 8:12 pm - Vinay Gahlot: Hi Srujan 

I will share what she tested
03/12/26, 8:12 pm - no need: ok fine
03/12/26, 8:12 pm - Vinay Gahlot: One thing I observed today while experimenting to fine tune a model for this
03/12/26, 8:13 pm - Vinay Gahlot: LLMs suck at numbers
03/12/26, 8:13 pm - Vinay Gahlot: I am not sure how she gets this much accuracy
03/12/26, 8:13 pm - no need: of course man, those are LLMs not gods
03/12/26, 8:14 pm - no need: thats why people are developing thesee plugins, ide, cli, newly ADEs, Harness, OS
03/12/26, 8:16 pm - no need: if not this she might be a real developer with ML experiences
03/12/26, 8:59 pm - Vinay Gahlot: IIT M 3rd year ..no ML experience
03/12/26, 9:00 pm - no need: then she is doing some magic man
03/12/26, 9:01 pm - Vinay Gahlot: Need to check her repo
03/12/26, 9:01 pm - no need: ok
07/12/26, 1:33 pm - no need: _Vinay, let me put this cleanly without jargon. We didn't abandon the professor's paper — we split Phase 1 from Phase 2:_

_In Phase 1, we proved the paper's neural reranking works on Indian filings (evidence recall jumped from 57% to 71% on Reliance and 90.5% on TCS), and we proved why its naive online RL loop broke (dropping to 21%): financial PDFs have hundreds of nearly identical tables that differ only by year or standalone vs. consolidated scope, so letting an LLM teacher reward the retriever without checking math makes it overfit to boilerplate._

_In Phase 2 (what we are running now), we built the missing piece the paper didn't have: a 5-Part Financial Verifier (checks exact value, fiscal year, standalone/consolidated scope, balance-sheet math Assets = Equity + Liabilities, and exact PDF page/line). Now our RL loop uses that exact mathematical verifier as a clean +1/0 reward instead of noisy LLM guesses. We also paired local open-source student rankers (Qwen / 400M rankers) against Kimi-style frontier teachers so the finished product runs 100% on-prem inside banks with zero data leakage._

_Here are real outputs you can show buyers today: across 19 NSE companies (1,235 filings, 6,876 pages), our engine ran in 32 minutes with 0 wrong figures (100% precision on every returned number). Next two weeks: we run our verifier-rewarded RL training pass alongside my deep RL study this week, and expand checklist coverage from 22 to 60+ commercial rows so it's pitch-ready for banks._ <This message was edited>
07/12/26, 1:42 pm - no need: i mean RLVR for next 2 weeks…
09/12/26, 7:43 pm - no need: phase 1
09/12/26, 7:43 pm - no need: [LINK_REDACTED_IN_SANITIZED_EXPORT]
09/12/26, 7:44 pm - no need: phase 2
09/12/26, 7:44 pm - no need: [LINK_REDACTED_IN_SANITIZED_EXPORT]
09/12/26, 7:44 pm - no need: phase 3
09/12/26, 7:44 pm - no need: [LINK_REDACTED_IN_SANITIZED_EXPORT]
09/12/26, 7:45 pm - no need: phase 4
09/12/26, 7:45 pm - no need: [LINK_REDACTED_IN_SANITIZED_EXPORT]
````

## 3. Messages present only in earlier / superseded exports

None — every parsed message in every variant is present in the primary export.

## 4. Attachments received in this thread's primary export folder

Folder: `02_memory/sources/whatsapp/2026-12-10-R2/` — pointer sheet `ATTACHMENTS.md` in this folder; full index `00_SOURCE_VAULT/attachments/00_ATTACHMENTS_INDEX.md`.

No media files in the primary folder.

## 5. Integrity

- Primary export sha256: `8b378094af787407d858e71e81fc09026a830c2a8f3b37e4cdcc7a58eb83ab7a` (5,079 bytes).
- Variant exports: 0 files/members, all preserved. No source file was modified, moved or deleted by this build.
- Machine manifest: `00_SOURCE_VAULT/chats/CHAT_VAULT_MANIFEST.json`.
