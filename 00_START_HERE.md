# START HERE — Vault Stack R&D Control Plane (`VS R&D CP`)

Updated: `2026-12-24 23:10 IST`. Single canonical bootstrap router for any agent/model entering `/Users/srujansai/Desktop/VS R&D CP`. Pre-edit snapshot: `_archive_2026-12-23/governance_bootstrap_pre_2026-12-24/`.

## 1. Mandatory Reading Order

1. `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` (governing role/portfolio addendum)
2. `00_governance/CURRENT_PROTOCOLS_2026-12-23/00_GOVERNING_FINAL_OPERATING_CONTRACT.md` & `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` (L2 mentor/monitor contract)
3. `00_governance/CURRENT_PROTOCOLS_2026-12-23/11_SOURCE_FILE_MAP_2026-12-24.md` & `00_SOURCE_VAULT/00_INDEX.md` (single model-agnostic source vault)
4. `01_portfolio/L2_ACTIVE_ORDER.md` (§0f governs; earlier sections are history)
5. `01_portfolio/CURRENT_LIVE_STATE.md` (top 24 Dec projection)
6. `01_portfolio/project_registry.yaml` & `01_portfolio/workspace_paths.yaml` (live fleet IDs & workspace roots)

## 2. Portfolio (7 lanes — 5 active, 2 held)

- **Active — evolve:** `ZEE Theme A` (Contract OCR, `TA-V1.3` live / `TA-V1.4` verified local), `ZEE Theme B` (Video RAG, `TB-V1.3` live), `Media Second Brain` (`P05`, active contract/eval evolution).
- **Active — closed/owner-gated (do NOT spin 20-min audit workers):** `Medical Dataset` (Track 1 Bengali audio closed; Track 2 `MED-RX-05` owner-gated), `MediaCell` (`P04`, mechanically closed/manifest OK; rights 10/10 & external send owner-gated).
- **HOLD (preserve, no swarm):** `South / Vault Vision / Vajrastra` (`/Users/srujansai/Desktop/South`), `RAG-RL` (`/Users/srujansai/Desktop/RAGRL`).

## 3. Hierarchy & Hard Boundaries

- **L2 (`VS-L2-ORCHESTRATOR`):** Owner mentor/trainer (`DOMAIN | TASK | GOAL | PILLAR STATUS`), architectural critic, L1 quality/evidence monitor, and model-agnostic Source Vault custodian. **Does NOT** act as project boss, write project code, route models, spawn/dispatch project workers, or impersonate Srujan. (L2 may run read-only research subagents for its own synthesis per 24 Dec `1948` directive.)
- **L1 (one per active project, in CP beside L2):** Source-led product owner issuing complete-version contracts to its L0.
- **L0 (one per active project, in its project workspace):** Execution lead owning worker routing, model/token allocation, integration, testing, deployment, and project-folder hygiene.
- **Workers:** Report to L0 only. Planning target ≥5 useful workers per *active evolving* project — never fabricate running counts or spawn empty windows.
- **Hard limits:** Strict G-PHI isolation (no patient images/OCR text in CP or hosted models; `MEDICAL_REVIEW_FINAL` incident G-PHI status is **NOT CLOSED**); never print/echo credentials or API keys; no external contact with Vinay, Nilesh, or Harshil (owner sends); no `git push`; preserve immutable raw sources/transcripts/chats/audio (derive/archive with hash manifests before any removal of redundant derived copies).
- **Model routes (verified 24 Dec):** `antigravity/gemini-pro-orchestrator` live; `grok/grok-4.7` live; `opencode/freellmapi/*` gateway live (burst free-tier rate limits observed); `minimax-code` exhausted (2056); `nvidia-nim/*` broken (404/timeout); `opencode/opencode/*-free`, `pplx-orch-a/*`, `zai-coding-plan/*`, `groq/*` dead/unconfigured.

Older Dec 3–8 `STANDING_ORDERS.md`, `ULTIMATE_MASTER_PROTOCOL_V2`, and `VINAY_EMAIL_PACKAGE*` references are retired under `_archive_2026-12-23/`.
