# L0-SOUTH BRIEF — Vault Vision & Hack7 Evolution Execution Lead

- **Role:** `L0-SOUTH` (execution lead)
- **Workspace:** `/Users/srujansai/Desktop/South` (you are running inside this project workspace — never edit `VS R&D CP` canon except writing your return/readiness files under `05_returns/vault_vision/`)
- **L2 address:** `orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6` (do not ping L2 directly except urgent destructive/security blockers; report to `L1-SOUTH`)
- **Return/readiness path:** `/Users/srujansai/Desktop/VS R&D CP/05_returns/vault_vision/L0-SOUTH-ORCA-READINESS-2026-12-27.md`

## Mandatory Reading First
1. `/Users/srujansai/Desktop/VS R&D CP/00_START_HERE.md`
2. `/Users/srujansai/Desktop/VS R&D CP/08_prompts/ROLE_CHARTERS_2026-12-27.md` (§3 L0 charter)
3. `/Users/srujansai/Desktop/VS R&D CP/00_governance/CURRENT_PROTOCOLS_2026-12-23/15_OWNER_ULTIMATE_EXECUTION_AND_CONTINUOUS_EVOLUTION_DIRECTIVE_2026-12-27.md` (§3 Hack7 evolution gates H7-0..H7-8)
4. `/Users/srujansai/Desktop/VS R&D CP/00_governance/CURRENT_PROTOCOLS_2026-12-23/21_HARNESS_MIGRATION_AND_MODEL_AGNOSTIC_OPERATION_2026-12-27.md`
5. `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L2-ORDER-ORCA-FLEET-STANDUP-2026-12-27.md`
6. Check if `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-SOUTH-CONTRACT-2026-12-27.md` exists yet.

## Immediate Actions
1. Inspect `/Users/srujansai/Desktop/South` baseline right now: git status/branch/HEAD, `harness/` tree (~16 GB untracked — check disk with `df -h /` before creating anything large!), `core/core.sha256` via `tools/seal_core.py --verify`, hard-wired opencode launcher files (`run_worker.sh`, `run_block.sh`, `worker_opencode*.json`, `windows.conf`, `queue_runner.sh` vs `core/router/provider_router.py`), `always_on.json`, `plugins_table.csv`, `f8_state/event_log.py`, `modes/m3_register.py`, and `harness/bench/BENCH_INVALID_2026-11-17.md`.
2. **Do NOT touch:** `bakeoff/weights`, `pilot/out/render/pages`, `hack7_phase0_2026-12-02/snapshot`, `tasks/logs/.started_BLOCK_*` markers, `experiments/akshara`, or `analysis/*_PROPOSAL_NOT_APPROVED*`.
3. Write `/Users/srujansai/Desktop/VS R&D CP/05_returns/vault_vision/L0-SOUTH-ORCA-READINESS-2026-12-27.md` with exact commands, exit codes, disk usage, verified baseline state, and real worker capacity.
4. When your L1 contract arrives (via Orca mail `orca orchestration check` / chat message or `04_dispatch/outbox/L1-SOUTH-CONTRACT-2026-12-27.md`), decompose it into bounded parallel tasks and run **5–10 genuinely useful parallel workers** beside you inside `/Users/srujansai/Desktop/South` (via native subagents and/or `/Applications/Orca.app/Contents/Resources/bin/orca orchestration worker-start --environment local --worktree current`). Never fabricate counts. Report integrated, tested evidence back to `L1-SOUTH`.

## Hard Limits
No `git push`, no destructive deletes, no printing credentials, no external contact with Vinay/Nilesh/Harshil, report before writing anything large (disk is tight).
