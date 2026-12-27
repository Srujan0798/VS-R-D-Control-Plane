# L0-SOUTH ORCA readiness — 2026-12-27

**Role:** L0-SOUTH, South / Vault Vision + Hack7
**Workspace:** `/Users/srujansai/Desktop/South`
**Captured:** 2026-12-27 14:39:49 IST
**Status:** `SOURCE_RECONSTRUCTED` for the requested baseline; implementation work is `NOT_STARTED` pending the L1-SOUTH contract.

## Authority and scope

Read the L0 brief, `/Users/srujansai/Desktop/VS R&D CP/00_START_HERE.md`, `08_prompts/ROLE_CHARTERS_2026-12-27.md` §3, the H7 gates in `15_OWNER_ULTIMATE_EXECUTION_AND_CONTINUOUS_EVOLUTION_DIRECTIVE_2026-12-27.md` §3, `21_HARNESS_MIGRATION_AND_MODEL_AGNOSTIC_OPERATION_2026-12-27.md`, and `04_dispatch/outbox/L2-ORDER-ORCA-FLEET-STANDUP-2026-12-27.md`.

L0 owns contract execution, bounded worker routing, integration and reproducible evidence inside South. Worker reports route to L0 and this return routes to L1-SOUTH. The Hack7 gate map is H7-0 inventory, H7-1 capability coverage, H7-2 routing, H7-3 evals, H7-4 persistent memory, H7-5 orchestration, H7-6 reliability, H7-7 controlled self-improvement, and H7-8 product/commercial bridge.

The required L1 contract does **not** exist at `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-SOUTH-CONTRACT-2026-12-27.md` (file test exit 1); Orca inbox/check also returned `No messages.` (exit 0). I have not started workers or selected tasks without that contract.

## Workspace baseline

- Branch: `main`; HEAD: `b6b17a667975507deae2ee209542b49cb1fb0bbc`; relation shown by Git: `main...origin/main [ahead 2]`.
- Tracked working-tree changes: modified `.gitignore`, `level2/engines/local/__init__.py`, `level2/engines/test_registry.py`, `level2/run_engine.py`; deleted `test_file.txt` (pre-existing baseline observed; not changed by this task).
- Git reports 51,846 untracked paths when expanded with `git status --porcelain=v1 -uall`. This is an existing broad dirty baseline; I did not stage, clean, or otherwise change it.
- Root filesystem at capture: 460 GiB total, 13 GiB used, 32 GiB available, 29% capacity.
- `harness/` disk usage: 17 GiB. No large files were created.

## Hack7 files and findings

Files named in the brief are nested below `harness/hack7/` rather than directly below `harness/`:

- `harness/hack7/core/router/provider_router.py`
- `harness/hack7/core/skillguard/always_on.json` — 34 always-on entries, 9 routing entries, 3 rules.
- `harness/hack7/adapters/vault_vision/plugins_table.csv` — 30 data rows plus header.
- `harness/hack7/core/f8_state/event_log.py` — 187 lines.
- `harness/hack7/core/modes/m3_register.py` — 322 lines.
- `harness/bench/BENCH_INVALID_2026-11-17.md` — 17 lines, 1,262 bytes.
- Seal manifest: `harness/hack7/core/core.sha256` (5,206 bytes).

The launcher scripts show direct OpenCode execution: `run_worker.sh` calls `opencode run` with a model from `windows.conf`; `run_block.sh` calls `opencode run` and uses `worker_opencode.json` by default, with the research variant selectable. `queue_runner.sh` starts those block scripts. A search for `provider_router` in those launchers and `windows.conf` found no references (exit 1), so the provider router is not wired into this launcher path. The OpenCode config files were checked for top-level shape only; values and credentials were not printed.

SHA-256 fingerprints for the inspected core files:

| File | SHA-256 |
|---|---|
| `harness/hack7/core/router/provider_router.py` | `528f5159ddadf6ea5a2f14f3bc9ea9aa24248b5d434c5eceb5978ffe385ddb90` |
| `harness/hack7/core/skillguard/always_on.json` | `c04df0956d2f6fb25461f32d7380fd5c7ba0d35ceddc33ec72bceb97eed93533` |
| `harness/hack7/adapters/vault_vision/plugins_table.csv` | `35d492a704c84486b0867c80a47a156f9cd1e65957d9c7676466d1d02feb0e7c` |
| `harness/hack7/core/f8_state/event_log.py` | `5d5e9417f866e74ed9430c5450cf68238499132588ba98ce24dce8fe8bd18d18` |
| `harness/hack7/core/modes/m3_register.py` | `61045baa5933b6c5764ce547d2d28bfaa7fd2c5efad33531f678ef6e4f554968` |
| `harness/bench/BENCH_INVALID_2026-11-17.md` | `4a28a31b21eced0d22272195c628d1ee00c41d9d7496429e906efd6b74035311` |

## Worker capacity

`orca orchestration worker-list --environment local --json` returned `{"workers":[],"scope":{"source":"all"}}`, exit 0: **0 currently active Orca workers**. `orca orchestration worker-start --help` exited 0 and documents supervised starts on the local environment, but no worker was started, so a measured launch capacity or five-to-ten-worker readiness is **NOT MEASURED**. Once L1 supplies a contract, I will split it into independent task IDs with acceptance checks and start only genuinely useful workers; actual starts and receipts will set the count.

## Exact commands and outcomes

Commands were run from `/Users/srujansai/Desktop/South`; listed exit codes are observed. The first two failed attempts are retained for reproducibility and transparently corrected below.

| Command | Exit | Result |
|---|---:|---|
| `python3 scripts/skill_catalog_guard.py --block` | 0 | Printed canonical always-on skills and task routing. |
| `bash scripts/agent_bootstrap.sh` | 0 | Printed South board/start guidance and session baseline. |
| `git status --short --branch` | 0 | `main...origin/main [ahead 2]`, dirty tree. |
| `git rev-parse HEAD` | 0 | `b6b17a667975507deae2ee209542b49cb1fb0bbc`. |
| `git branch --show-current` | 0 | `main`. |
| `df -h /` | 0 | 32 GiB available; 29% capacity. |
| `du -sh harness` | 0 | `17G harness`. |
| `python3 tools/seal_core.py --verify` | 2 | Brief’s path is absent at repo root (`tools/seal_core.py`). |
| `python3 harness/hack7/core/tools/seal_core.py --verify` | 2 | Correct script path; usage showed required `core_dir` argument. |
| `python3 harness/hack7/core/tools/seal_core.py --verify harness/hack7/core` | 0 | `verify OK (54 files)`. |
| `/Applications/Orca.app/Contents/Resources/bin/orca orchestration check --environment local` | 0 | `No messages.` |
| `/Applications/Orca.app/Contents/Resources/bin/orca orchestration inbox --environment local` | 0 | `No messages.` |
| `/Applications/Orca.app/Contents/Resources/bin/orca orchestration worker-start --help` | 0 | Supervised worker-start CLI is present. |
| `/Applications/Orca.app/Contents/Resources/bin/orca orchestration worker-list --environment local --json` | 0 | Zero workers listed. |
| `test -f '/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-SOUTH-CONTRACT-2026-12-27.md'` | 1 | Contract absent at expected path. |
| `rg -l 'provider_router' harness/hack7/run_worker.sh harness/hack7/run_block.sh harness/hack7/queue_runner.sh harness/hack7/windows.conf` | 1 | No launcher/config reference found. |
| `git status --short --untracked-files=no` | 0 | Four modified tracked files and one deleted tracked file, as listed above. |

## Next action

Wait for the L1-SOUTH contract in Orca mail or the named outbox path. On arrival, extract its acceptance criteria, decompose them into bounded tasks, use real worker starts and receipts, integrate only authorized outputs in South, run the specified reproducible checks, and update this return with evidence before notifying L1-SOUTH. Until then: no task-specific workers, tests, or source changes are claimed.
