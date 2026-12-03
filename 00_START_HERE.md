# VS-RDCP: start here (state as of 2026-12-03)

**Read order:** this file → `00_governance/STANDING_ORDERS.md` (all of Srujan's orders, limits, status; READ FIRST) → `CLAUDE.md` → `08_prompts/FINAL_VS_RDCP_HANDOFF.md` → `01_portfolio/VINAY_LEDGER.md` → `01_portfolio/relationship_context.md`.

| What | Where |
|---|---|
| Projects + live session names | `01_portfolio/project_registry.yaml`, `workspace_paths.yaml` |
| Everything Vinay said, asked for or shared (37 project rows + 8 portfolio) | `01_portfolio/VINAY_LEDGER.md` |
| Raw sources (read-only, hashed) | `02_memory/sources/` (WhatsApp, audio zip, transcripts/provided, transcripts/local_whisper) |
| Links (34) | `02_memory/LINKS_REGISTER.csv` |
| Events (append-only) | `02_memory/events/` |
| Packets sent | `04_dispatch/outbox/`, delivery and ACK log `04_dispatch/delivery_log.jsonl` |
| Project returns + drafts for Srujan | `05_returns/<project>/` |
| Reports | `06_reports/` |
| Hack7 spec and gate | `09_hack7_adaptation/` |

**Current phase:**
- South is building the Hack7 core (VV-003) plus the OCR backlog (VV-005).
- RAG-RL (RR-005) and Medical (MD-005) are running their ledger backlogs.
- When South's gate is verified by L1, RR-003 and MD-003 (core adoption) are sent.

**Standing rules:**
- Plain short updates in Srujan's words, read before sending; no agent messages Vinay.
- Nothing from Vault Stack leaves Vault Stack.
- NVIDIA free key caps: South 3 / RAG-RL 2 / Medical 2; MiniMax CP and GLM z.ai for the rest.
- Patient audio never leaves the Mac.
