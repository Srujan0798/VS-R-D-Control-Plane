# START HERE — Vault Stack R&D Control Plane (`VS R&D CP`)

Updated: `2026-12-29` (Workspace Elite Protocol v1 / 15 Workspace Elites + Full Paseo/Hermes → Orca migration). Single canonical bootstrap router for **any**
agent, model or harness entering `/Users/srujansai/Desktop/VS R&D CP`. Harness-neutral by design: nothing
here requires a specific model, provider or runtime.

## 1. Mandatory reading order

1. `AGENTS.md` — governing contract, role architecture, hard limits.
2. `00_governance/CURRENT_PROTOCOLS_2026-12-23/21_HARNESS_MIGRATION_AND_MODEL_AGNOSTIC_OPERATION_2026-12-27.md`
   — what was migrated, the fleet shape now in force, the owner's scoped override, and the open contradictions.
3. `08_prompts/ROLE_CHARTERS_2026-12-27.md` — L2 / L1 / L0 / worker charters and return contracts.
4. `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md`,
   `00_GOVERNING_FINAL_OPERATING_CONTRACT.md`, `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md`.
5. `00_governance/CURRENT_PROTOCOLS_2026-12-23/15_OWNER_ULTIMATE_EXECUTION_AND_CONTINUOUS_EVOLUTION_DIRECTIVE_2026-12-27.md`
   — the current execution standard and completion vocabulary.
6. `00_governance/CURRENT_PROTOCOLS_2026-12-23/11_SOURCE_FILE_MAP_2026-12-24.md` and `00_SOURCE_VAULT/00_INDEX.md`
   — the single model-agnostic source vault.
7. `01_portfolio/L2_ACTIVE_ORDER.md` — **§0i governs**; earlier sections are immutable history.
8. `01_portfolio/project_registry.yaml` — authoritative lane map and verified state.
9. `01_portfolio/CURRENT_LIVE_STATE.md` — current projection.
10. `01_portfolio/orca_fleet.json` — live visible Orca session IDs for L2 / 6 L1 / 5 L0 (`opencode_fleet.json` is superseded).
11. `00_governance/CURRENT_PROTOCOLS_2026-12-23/22_WORKSPACE_ELITE_PROTOCOL_2026-12-29.md` — governing WEP v1 hierarchy, version ladder, Commandment, G-PHI ZIP rule, and secret-safe roster rule (`O-1254`).
12. `01_portfolio/WORKSPACE_ELITE_REGISTRY.yaml` — v2 registry of all 15 Workspace Elites (`WE-01..WE-08` Capability Elites + `WE-09..WE-15` Project Elites + desktop incubators).
13. `01_portfolio/SKILL_CAPABILITY_REGISTRY_2026-12-29.json` — machine-verified skill & Hack7 recipe paths (`scripts/verify_skill_capability_registry.py`).
14. `06_reports/2026-12-29_L2_FULL_HISTORY_CONCERN_AND_BACKUP_AUDIT.md` — 5-tier backup & 1,254-concern audit (`scripts/wep_corpus_and_backup_miner_2026-12-29.py`).
15. `scripts/wep_control_plane_probe.py` — mandatory secret-safe fleet, registry-mirror, skill-registry, G-PHI, and ZEE v1 progress probe (replaces raw `orca worktree ps`).

## 2. Portfolio (7 lanes)

- **Active — evolve:** `ZEE Theme A` (Contract OCR; `TA-V1.3` live, `TA-V1.4` verified local, not deployed),
  `ZEE Theme B` (Video RAG; `TB-V1.3` live), `Media Second Brain` (`P05`),
  `South / Vault Vision` (**active as of 27 Dec owner directive** — Hack7 harness evolution and
  model-agnostic conversion; previously HOLD).
- **Closing / owner-gated:** `Medical Dataset` (Track 1 Bengali audio closed; `MED-RX-05` five prescriptions
  blocked on owner visual + clinical review), `MediaCell` (`P04`, closed for handoff; remaining items are
  owner gates; no L0).
- **HOLD:** `RAG-RL` — preserve, no window, no swarm.

## 3. Hierarchy

- **L2 (`VS-L2-ORCHESTRATOR`)** — owner mentor/trainer (`DOMAIN | TASK | GOAL | PILLAR STATUS` in
  `07_training/`), source/decision authority, L1 quality and evidence monitor, Source Vault custodian.
  Does **not** write project code, route project models/tokens, contact stakeholders, `git push`, or
  impersonate Srujan. Under the 27 Dec owner override it *does* stand up and maintain the L1/L0 sessions.
- **L1 (one per lane, in this control plane beside L2)** — source-led product owner; issues one cohesive
  complete-version contract to its L0; verifies L0 evidence; escalates contradictions.
- **L0 (one per project, inside the project workspace)** — execution, worker routing, model/token
  allocation, integration, tests, deployment, packaging, folder hygiene.
- **Workers** — report to their L0 only; 5–10 bounded parallel workers per active L0, never fabricated.

## 4. Hard limits

- **G-PHI:** no patient images, prescription OCR text or clinical content in this control plane or in any
  hosted model. `MEDICAL_REVIEW_FINAL` incident G-PHI status is **NOT CLOSED** (owner ruling pending).
- **Credentials:** never print, echo, quote or copy keys, tokens, TOTP seeds or passwords.
- **External contact:** never contact Vinay, Nilesh or Harshil. Srujan alone sends.
- **No `git push`**, no production restart/cut-over/rollback, no destructive action without owner approval.
- **Evidence:** a file, agent turn or report existing is not completion. Require runnable paths/URLs, exit
  codes, hashes, measured metrics — or an explicit `NOT MEASURED`.
- **Originals:** preserve raw audio, chat exports, transcripts and owner directives immutably.

## 5. Where the migrated Paseo/Orca state lives

- `02_memory/paseo_export_2026-12-27/` — 1,661 agent definitions, 2,009 scope index, 122 full transcripts (synced to 14:00 `paseo.db`),
  schedules, projects, creations, redacted config, `MANIFEST.sha256` (239 files), `PHI_SCAN_REPORT.json`,
  `BINARY_BACKUP_POINTER.md`.
- `02_memory/hermes_export_2026-12-27/` — Hermes `MEMORY.md`, `USER.md`, `SOUL.md`, `AGENTS.md`, `rules/` (122 files),
  structured secret-redacted `config.redacted.yaml`, `gateway_state.redacted.json`, `cron_summary.json`,
  `MANIFEST.sha256` (131 files, 0 secret hits).
- `02_memory/orca_export_2026-12-27/` — prior L2 session plus 13 child conversations (heuristic text
  extraction from protobuf; readable, not lossless).
- `/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27/` — 12 medical-lane transcripts,
  relocated out of `VS R&D CP` under G-PHI (`12/12 OK`; CP quarantine holds only `MANIFEST.sha256` + `POINTER.md`).
- `/Users/srujansai/Desktop/_paseo_binary_backup_2026-12-27/` — complete raw Paseo backup (`db/paseo.db*`,
  attachments, uploads, `agent_requests`, `models/local-speech`, daemon logs, metadata dirs; 4,028 files hashed).
  Outside this folder on purpose.

Older Dec 3–8 `STANDING_ORDERS.md`, `ULTIMATE_MASTER_PROTOCOL_V2` and `VINAY_EMAIL_PACKAGE*` references are
retired under `_archive_2026-12-23/`. The pre-27-Dec role templates in `08_prompts/` are superseded by
`ROLE_CHARTERS_2026-12-27.md` and kept as history only.
