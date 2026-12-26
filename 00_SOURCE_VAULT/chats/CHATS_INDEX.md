# 00_SOURCE_VAULT/chats — CANONICAL CHAT VAULT INDEX (organized by thread, dated through last message)

**Built:** 2026-12-23 21:00 IST by VS-L2-ORCHESTRATOR · **Threads:** 5

Sources are the preserved WhatsApp exports under `02_memory/sources/whatsapp/` (untouched). Each folder holds a **hybrid chat MD** (`CHAT_HYBRID.md`: provenance + primary newest export verbatim + deduplicated messages found only in earlier/superseded exports + attachment table) and `ATTACHMENTS.md`.

| Thread | Folder | Coverage | Primary messages | Variants merged | Variant-only preserved | CHAT_HYBRID.md sha256 (16) |
|---|---|---|---|---|---|---|
| Vinay Gahlot ↔ Srujan (1:1) | `2026-12-23_vinay-gahlot-1to1/` | 2026-09-08 → 2026-12-23 | 1297 | 12 | 134 (117 alt) | `adaedd8012cb76ba` |
| Nilesh ↔ Srujan (1:1) | `2026-12-23_nilesh-1to1/` | 2026-12-03 → 2026-12-23 | 163 | 4 | 1 (1 alt) | `600416d9bdb9a784` |
| Vault Stack — General group | `2026-12-07_general-group/` | 2026-11-30 → 2026-12-07 | 26 | 2 | 2 (2 alt) | `e8d2e6e717bded06` |
| Vault Stack — Medical Dataset group | `2026-12-07_medical-dataset-group/` | 2026-11-30 → 2026-12-07 | 30 | 0 | 0 (0 alt) | `02e63f473c191922` |
| Vault Stack — RAG RL group | `2026-12-09_rag-rl-group/` | 2026-11-30 → 2026-12-09 | 28 | 0 | 0 (0 alt) | `12b4d9325ea96b8b` |

## How to read
1. Newest state of each conversation: the PRIMARY export inside each `CHAT_HYBRID.md` §2 (the latest cumulative export).
2. Edited/deleted messages and format differences: §3 (variant-only lines with their source exports).
3. Files received in chat: each thread's `ATTACHMENTS.md` and `00_SOURCE_VAULT/attachments/00_ATTACHMENTS_INDEX.md`.
4. Calls remain in `00_SOURCE_VAULT/calls/` (`00_CALLS_INDEX.md`); transcripts canon in `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` + `03_RAW_REFINED_CALL_TRANSCRIPTS.md`.

## 25 Dec 2026 export

The hybrid files in the table above still end on 2026-12-23. They were not rebuilt. The new originals are the vault. `00_SOURCE_VAULT/tools/build_chat_vault_2026-12-23.py` was not run.

- Vinay zip: `02_memory/sources/whatsapp/2026-12-25/owner_export_1004/WhatsApp Chat with Vinay Gahlot_2026-12-25_1004.zip` — 7,876,487 bytes, SHA-256 `da54a7d46d23aa0d0f481cb1f526e6b606d5fecd5631572e69ff61c1808e7362`. Moved from Downloads after the copy hash matched, then the Downloads file was unlinked.
- The only new timestamped message after the 23 Dec Vinay zip is `25/12/26, 10:01 am - no need: hello vinay have u tested those`. `no need` is Srujan. He already sent it. There is no Vinay reply in the export. Do not contact Vinay.
- Other diff lines are older edited or variant lines. They are not new messages and they are not new measurements.
- Nilesh zip: `02_memory/sources/whatsapp/2026-12-25/owner_export_1004/WhatsApp Chat with Nilesh_2026-12-25_1004.zip` — 10,675 bytes, SHA-256 `3f3664867370c3cb2808989154c4bc37d575e07c29d849e87b40458c92c2f913`. Inner files match the 23 Dec vault zip byte for byte: chat txt sha16 `c44f9020ccb0142b`, `TESTER_GUIDE.md` sha16 `ed8e37d912354850`, `VINAY_TEST_GUIDE.md` sha16 `eba34b7ddf692881`. Do not open the guides into a report. Last line remains `23/12/26, 2:58 pm - no need: okay`. The outer zip hash differs by zip metadata.
- Duplicate audio, the protocol zip, and file 12 were hash-matched and moved to `02_memory/sources/downloads_ingested_2026-12-25/already_in_vault/`. The two mp3s are full-SHA-256 equal to `02_memory/sources/recordings/2026-12-20/` and `2026-12-21/`. File 12 matches the installed governing copy (`23173a4046112eb3…`). The protocol zip matches the already-installed upload (`92d5f29102a9a012…`).
- `WhatsApp Chat with Vinay Gahlot.zip` and `WhatsApp Chat with Nilesh (1).zip` were already absent at move time. A later Downloads listing still does not have them. They are not recreated.
- Left in Downloads: resumes, the AirG.A.P pitch PDF, `evals.png`, jpegs, `HAR0S_FINAL_HYBRID_PROMPT.md`, one photo, and `rwx-dan-manges.mp4`.

## Notes
- The Vinay 1:1 thread merges 13 exports (`2026-12-10` → `2026-12-23 14:31`; includes the two earliest `_chat*.txt` exports in bracket format and the 8 Dec MediaCell-update paste). Older exports contain messages later edited/deleted in WhatsApp; they are preserved in §3, not discarded. The 25 Dec export is the section above, not yet merged into `CHAT_HYBRID.md`.
- The Nilesh 1:1 thread merges 5 exports (latest through 2026-12-23 14:58). The 25 Dec Nilesh zip adds no chat line.
- Group threads: General (2 sources + zip member), Medical Dataset group, RAG RL group — single exports from 2026-12-10-R2.
- Attachment text extractions `DOC-20261216-WA0001..0005.txt` are PDF-to-text extracts; originals remain `.pdf`/`.docx` in the same folder.
