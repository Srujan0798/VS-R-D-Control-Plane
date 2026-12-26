# CHAT HYBRID — Vault Stack — General group — through 2026-12-07

> Canonical date-organized chat record in the Vault Stack Control Plane Source Vault.
> Built 2026-12-23 21:00 IST by VS-L2-ORCHESTRATOR. Source exports are preserved untouched; this file is derived.
> The primary export is copied verbatim; variant-only lines from earlier/superseded exports follow, deduplicated.

## 1. Facts & provenance

- **Thread ID:** `CHAT-general-group`
- **Thread:** Vault Stack — General group
- **Coverage (primary export):** 2026-11-30 → 2026-12-07
- **Messages in primary export (parsed):** 26
- **Senders in primary:** (system), Vinay Gahlot, no need
- **Primary (newest, most complete) export:** `02_memory/sources/whatsapp/2026-12-10-R2/WhatsApp_Chat_with_General.txt` — 3,375 bytes, sha256 `658c5b3c1aaca00a0c1e5d2f092794cba8fdd97182cd16460d4465283f2de556`
- **Variant-only messages preserved (not in primary, deduplicated):** 2 (of which same-timestamp alternative text: 2)

### Source variants merged (all preserved on disk, untouched)

| Role | Path | Format | Coverage | Msgs | Bytes | sha256 (16) | Variant-only msgs |
|---|---|---|---|---|---|---|---|
| PRIMARY | `02_memory/sources/whatsapp/2026-12-10-R2/WhatsApp_Chat_with_General.txt` | WhatsApp txt | 2026-11-30 → 2026-12-07 | 26 | 3,375 | `658c5b3c1aaca00a` | — |
| variant | `02_memory/sources/whatsapp/community/2026-12-07/WhatsApp Chat with General.zip` → `WhatsApp Chat with General.txt` | zip member txt | 2026-11-30 → 2026-12-07 | 26 | 3,424 | `d5b180a4989dc3ed` | 1 |
| variant | `02_memory/sources/whatsapp/pasted_2026-11-30_to_12-01_new_chat.txt` | pasted excerpt | 2026-11-30 → 2026-12-01 | 23 | 2,056 | `1a461a46adec33ff` | 2 |

## 2. Primary export — verbatim

Everything between the fences is the untouched primary export text (no edits):

````text
30/11/26, 10:11 pm - Messages and calls are end-to-end encrypted. Only people in this chat can read, listen to, or share them. *Learn more*
30/11/26, 9:56 pm - You created group "General".
30/11/26, 11:25 pm - Vinay Gahlot: hello Srujan
30/11/26, 11:25 pm - Vinay Gahlot: whats up man
30/11/26, 11:46 pm - no need: Hello
30/11/26, 11:46 pm - no need: Vinay
30/11/26, 11:46 pm - no need: I am traveling man
30/11/26, 11:46 pm - no need: To home 🏡
01/12/26, 12:56 pm - no need: Hello vinay
01/12/26, 12:57 pm - no need: We start full focus on these 3 topics man
01/12/26, 12:57 pm - no need: Send those ... Requirements what u have mentioned
01/12/26, 1:08 pm - Vinay Gahlot: Man I already shared the requirements with you when we spoke
01/12/26, 1:09 pm - no need: Vinay
01/12/26, 1:09 pm - no need: For rag rl you said u will send hers worked part
01/12/26, 1:10 pm - no need: For the medical dataset i haven't got anything yet...
01/12/26, 1:10 pm - no need: And I think vault vision is the one I don't need any new data for. I am running it
01/12/26, 1:11 pm - Vinay Gahlot: Experiment (11 Reliance filings, 20 rules, 126 questions; 6 filings for building, 5 held out as a test set, giving 56 test questions):

>Finding the right page: keyword search (BM25) gets the right page first 65% of the time. ARI (a small model trained in 25 s on a CPU) and STAIR (a fine-tuned Qwen 1.5B trained on Kaggle's GPU) both reach 96%.
>Getting the answer: hand-written rules got 48/56 right with 0 wrong. A local AI model (phi3) alone got about 35/56 right with 13 wrong, because it makes things up.
>Combined system: rules, then re-OCR of damaged rows, then a vision model, then a person. It got 54/56 right with 0 wrong, and the other 2 go to a person with the page number.
>Findings: search isn't the bottleneck, since ARI nearly always finds the page. Small local models answering alone are the problem. My first combination was worse (7 wrong) because it sent "not in this filing" cases and damaged rows to the AI, and I fixed that.
>Product bug found: financials.py matched numbers to years by column position, so a row that lost a cell would silently misdate numbers. It now skips such rows, with a test.

>Limitations: the test set is small (56 questions) and all from one company. The page text comes from the OCR layer already embedded in the scanned PDFs (extracted with pdftotext -layout), not from Docling. The app has no PDF upload yet.

>Next: test on another company's filings, compare Docling's table output on the damaged rows, and benchmark against the other interns' work when it's shared.
01/12/26, 1:11 pm - Vinay Gahlot: The above one is for rag
01/12/26, 1:12 pm - Vinay Gahlot: [LINK_REDACTED_IN_SANITIZED_EXPORT]
01/12/26, 1:13 pm - Vinay Gahlot: it contains data samples-  we need to make these audio ready for model training
01/12/26, 1:13 pm - no need: Is this for .. medical Dataset
01/12/26, 1:13 pm - Vinay Gahlot: yes
01/12/26, 1:14 pm - Vinay Gahlot: do check from your side what all pre-processing we need to do for model training
01/12/26, 1:14 pm - no need: You mean for medical Dataset model
01/12/26, 1:15 pm - no need: Okay
07/12/26, 1:40 pm - no need: vinay i will send a clear current status report and medical output n other status and the next steps and outcomes in mail in an by evening
````

## 3. Messages present only in earlier / superseded exports

These lines are absent from the primary export (WhatsApp edits, deletes, or format-difference lines). They are preserved here verbatim and deduplicated; each entry lists the source exports that contain it. `ALT` = same timestamp/sender as a primary message but different text (edited/superseded version).

| # | Date | Time | Sender | Flag | Text | Seen in variants |
|---|---|---|---|---|---|---|
| 1 | 2026-12-01 | 13:11 | Vinay Gahlot | ALT | [peer experiment text — identical to RAGRL/research_notes/peer-experiment-2026-12-02.md: 11 Reliance filings, 56 test questions, BM25 65%, ARI and STAIR 96%, combined 54/56 with 0 wrong, financials.py column-position bug] | pasted_2026-11-30_to_12-01_new_chat.txt |
| 2 | 2026-12-01 | 13:12 | Vinay Gahlot | ALT | https://drive.google.com/drive/folders/1a3S9MNqB2R3uW9jRn0v29r7UM2ZiIR__?usp=sharing | community/2026-12-07/WhatsApp Chat with General.zip::WhatsApp Chat with General.txt; pasted_2026-11-30_to_12-01_new_chat.txt |

## 4. Attachments received in this thread's primary export folder

Folder: `02_memory/sources/whatsapp/2026-12-10-R2/` — pointer sheet `ATTACHMENTS.md` in this folder; full index `00_SOURCE_VAULT/attachments/00_ATTACHMENTS_INDEX.md`.

No media files in the primary folder.

## 5. Integrity

- Primary export sha256: `658c5b3c1aaca00a0c1e5d2f092794cba8fdd97182cd16460d4465283f2de556` (3,375 bytes).
- Variant exports: 2 files/members, all preserved. No source file was modified, moved or deleted by this build.
- Machine manifest: `00_SOURCE_VAULT/chats/CHAT_VAULT_MANIFEST.json`.
