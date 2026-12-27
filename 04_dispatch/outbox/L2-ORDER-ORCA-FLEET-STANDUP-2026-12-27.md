# L2 ORDER — ORCA FLEET STAND-UP (27 Dec 2026)

**From:** `VS-L2-ORCHESTRATOR` (Orca session `orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6`, Antigravity conversation `1b0b8195-2e48-49fc-a7bf-12703467a677`)
**Supersedes:** `04_dispatch/outbox/L2-ORDER-OPENCODE-FLEET-STANDUP-2026-12-27.md` (which launched headless `opencode.db` sessions invisible in Orca and mostly dead on groq 8k TPM / nvidia 404 / MiniMax quota errors)
**Authority:** `00_START_HERE.md`, `08_prompts/ROLE_CHARTERS_2026-12-27.md`, `00_governance/CURRENT_PROTOCOLS_2026-12-23/15_OWNER_ULTIMATE_EXECUTION_AND_CONTINUOUS_EVOLUTION_DIRECTIVE_2026-12-27.md`, `21_HARNESS_MIGRATION_AND_MODEL_AGNOSTIC_OPERATION_2026-12-27.md`, and owner directive `O-1250` (`raw.md`).

## 0. Purpose & Shape

Srujan has moved off Paseo to Orca and will delete Paseo. All Paseo, Hermes, and Orca state has been exported into model-agnostic files under `VS R&D CP/02_memory/` (plus medical transcripts relocated strictly inside `/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27/` and raw Paseo binaries backed up outside canon at `/Users/srujansai/Desktop/_paseo_binary_backup_2026-12-27/`).

**Visible Orca hierarchy:**
- **L2 (`VS-L2-ORCHESTRATOR`)** — in `VS R&D CP` (`orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6`), single owner-facing voice, monitor, trainer (`07_training/`), and vault custodian.
- **6 visible L1 chat windows beside L2 in `VS R&D CP`:** `L1-SOUTH`, `L1-B`, `L1-A`, `L1-SB`, `L1-MED`, `L1-MC`.
- **5 visible L0 chat windows inside their project Orca workspaces (never in `VS R&D CP`):**
  - `L0-SOUTH` → `/Users/srujansai/Desktop/South`
  - `L0-B` → `/Users/srujansai/Desktop/ZEE`
  - `L0-A` → `/Users/srujansai/Desktop/ZEE`
  - `L0-SB` → `/Users/srujansai/Desktop/Media Second Brain`
  - `L0-MED` → `/Users/srujansai/Desktop/Med Dataset`
  - `MediaCell (P04)` has **no L0** (closed for handoff; remaining items owner-gated).
  - `RAG-RL` is **HOLD** (0 windows, 0 swarm; preserve untouched).
- **Workers:** 5–10 genuinely useful bounded parallel workers spawned by each active L0 inside its project workspace (via native subagents and/or `orca orchestration worker-start --environment local --worktree current`). Never fabricate counts or spin busywork on closed/owner-gated lanes.

## 1. Live Orca Session Map
See `01_portfolio/orca_fleet.json` for exact `orca_session_id` / handle mappings. Session IDs are traceability only; all canon, contracts, and returns live in files inside `VS R&D CP` and project folders.

## 2. Role Boundaries & Hard Limits
- **G-PHI absolute:** Zero patient images, prescription OCR text, or clinical content inside `VS R&D CP` or sent to any hosted external model/service. Clinical material stays inside `/Users/srujansai/Desktop/Med Dataset`.
- **Credentials:** Never print, echo, quote, or copy API keys, tokens, TOTP seeds, or passwords.
- **External contact:** Never contact Vinay, Nilesh, or Harshil. Srujan alone sends.
- **No `git push`**, no production restart/cut-over/rollback, no destructive deletes without explicit owner authorization.
- **Evidence standard:** Runnable paths/URLs, exit codes, SHA-256 hashes, measured metrics — or explicit `NOT MEASURED`. A plan, turn, or file existence is not completion.
- **Communication:** Worker → L0 → L1 → L2 → Owner. Use Orca mail (`/Applications/Orca.app/Contents/Resources/bin/orca orchestration send --environment local --to <target> ...`) with `--body-file` for multi-line messages (never shell heredocs `<<`).

## 3. Canonical Return Paths
- `ZEE Theme A` / `ZEE Theme B`: `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/`
- `Media Second Brain (P05)`: `/Users/srujansai/Desktop/VS R&D CP/05_returns/p05_media_second_brain/` (and mirror in `Media Second Brain/05_returns/p05_media_second_brain/`)
- `Medical / MED-RX-05`: `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/` (metadata-only receipts; clinical files strictly inside `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/`)
- `MediaCell (P04)`: `/Users/srujansai/Desktop/VS R&D CP/05_returns/mediacell/`
- `South / Vault Vision + Hack7`: `/Users/srujansai/Desktop/VS R&D CP/05_returns/vault_vision/`
