# VS-RDCP: start here (state as of 2026-12-03)

**Read order:** this file → `00_governance/STANDING_ORDERS.md` (all of Srujan's orders, limits, status; READ FIRST) → `CLAUDE.md` → `08_prompts/FINAL_VS_RDCP_HANDOFF.md` → `01_portfolio/VINAY_LEDGER.md` → `01_portfolio/relationship_context.md`.

| What | Where |
|---|---|
| Projects + live session names | `01_portfolio/project_registry.yaml`, `workspace_paths.yaml` |
| Everything Vinay said, asked for or shared (37 project rows + 8 portfolio) | `01_portfolio/VINAY_LEDGER.md` |
| Raw sources (read-only, hashed) | `02_memory/sources/` (WhatsApp, audio zip, transcripts/provided, transcripts/local_whisper) |
| Links (42 register rows / 39 canonical resources) | `02_memory/LINKS_REGISTER.csv` |
| Events (append-only) | `02_memory/events/` |
| Packets sent | `04_dispatch/outbox/`, delivery and ACK log `04_dispatch/delivery_log.jsonl` |
| Project returns + drafts for Srujan | `05_returns/<project>/` |
| Reports | `06_reports/` |
| Hack7 spec and gate | `09_hack7_adaptation/` |

**Current phase (updated 2026-12-08):**
- Read `06_reports/2026-12-08_execution_status.md` first for exact completion state, GPU/SSH diagnosis, canonical package map and next actions. `06_reports/README.md` defines current versus historical reports and package roles.
- Not everything is complete: RAG-RL production coverage is 22/260 with 42/260 unadopted sidecar evidence; Medical has zero measured residual on four current samples but an independent detector gate failure and human review/full-dataset consent open; Vault Vision has local demos only and no real trained checkpoint.
- External package for Srujan's review: `VINAY_EMAIL_PACKAGE_2026-12-07.zip` (`f6228e1b…`, CRC and 11/11 manifest verified). `VINAY_EMAIL_PACKAGE/` is its payload tree; `SEND_TO_VINAY/` is owner-review staging. `_staging_2026-12-07/internal_archive_pre_md024.zip` is historical internal material, not for Vinay.
- Variant-consolidation packets RR-025, MD-025 and VV-032 are in progress. Preserve all evidence; only generated superseded delivery variants may be quarantined with before/after hashes.

**Standing rules:**
- Plain short updates in Srujan's words, read before sending; no agent messages Vinay.
- Nothing from Vault Stack leaves Vault Stack.
- NVIDIA free key caps: South 3 / RAG-RL 2 / Medical 2; MiniMax CP and GLM z.ai for the rest.
- Patient audio never leaves the Mac.
