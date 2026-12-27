# L1-SOUTH COMPLETE VERSION CONTRACT — `L1-SOUTH-H7-V0.2-2026-12-27`

- **Contract ID:** `L1-SOUTH-H7-V0.2-2026-12-27`
- **Version Target:** Hack7 Core `0.1.2` → **`0.2.0`** & Vault Vision Adapter `0.1.0` → **`0.2.0`** (local branch `hack7/v0.2-model-agnostic` off `main` `b6b17a667975507deae2ee209542b49cb1fb0bbc`)
- **From:** `L1-SOUTH` (`orca_session_id:e0b44c4a-abec-4050-a829-5464df1401e5`), Vault Vision / South + Hack7 Evolution Owner (`VS R&D CP`)
- **To:** `L0-SOUTH` (`orca_session_id:b039a5ca-266a-4d81-a2f4-f25df4048b97`), Execution Lead inside `/Users/srujansai/Desktop/South`
- **Execution Workspace:** `/Users/srujansai/Desktop/South` (never edit `VS R&D CP` canon except writing your return under `05_returns/vault_vision/`)
- **L0 Return Path:** `/Users/srujansai/Desktop/VS R&D CP/05_returns/vault_vision/L0-SOUTH-H7-V0.2-RETURN-2026-12-27.md`
- **Issued:** `2026-12-27` (IST)
- **Status:** `CONTRACT_ISSUED` (replaces idle stand-by; execution NOT_STARTED until L0-SOUTH returns verified artifacts)

---

## 1. Authority, Objective & Three-Way Acceptance Alignment (`H7-8`)

**Authority chain:**
- Owner verbatim directives: `raw.md` `O-1155`, `O-1156`, `O-1249`, and `O-1250` (`00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-27_O-1250.txt`, SHA-256 `2becc5952aff8f1192997fb5f655c448c81acceefb4f8348bf26d745126b20c6`).
- Governance & charters: `00_START_HERE.md`, `AGENTS.md`, `08_prompts/ROLE_CHARTERS_2026-12-27.md`, `00_governance/CURRENT_PROTOCOLS_2026-12-23/12_OWNER_ULTIMATE_L2_L1_L0_HACK7_EXECUTION_AND_COMMERCIALIZATION_OVERRIDE_2026-12-25.md`, `15_OWNER_ULTIMATE_EXECUTION_AND_CONTINUOUS_EVOLUTION_DIRECTIVE_2026-12-27.md` (§3 `H7-0`..`H7-8`), `21_HARNESS_MIGRATION_AND_MODEL_AGNOSTIC_OPERATION_2026-12-27.md` (§6 South `HOLD` → `ACTIVE`), and `04_dispatch/outbox/L2-ORDER-ORCA-FLEET-STANDUP-2026-12-27.md`.
- Hack7 specs: `09_hack7_adaptation/HACK7_MASTER_SPEC.md`, `HACK7_30_ITEM_CATALOGUE.md`, `SOUTH_FIRST_HACK7_ROADMAP.md`, `SOUTH_HACK7_ACCEPTANCE_GATE.md`.

**Objective:** Execute **one cohesive complete-version upgrade (`H7-V0.2`)** inside `/Users/srujansai/Desktop/South` turning `harness/hack7/` from an untracked, opencode-locked, partially wired `0.1.2` tree into a **version-controlled, model-agnostic, live-state-backed, benchmark-verified, packaged `0.2.0` Hack7 core + Vault Vision adapter**.

**Three-Way Acceptance Alignment (`H7-8` / Protocol 12 §7):**
1. **Owner Intent:** Survive abandonment of Paseo; ensure Hack7 runs on *any* capable CLI/model runtime without hard-coded vendor locks, tracks real skill/plugin invocation paths (not wishlists), maintains append-only verifiable project memory, runs continuous GitHub-stars evolution safely, and ships a valid model benchmark.
2. **Portfolio / Downstream Stakeholder Fit:** Produce a sealed, pure, tested `hack7-core-0.2.0.tar.gz` artifact that downstream Vault Stack lanes (ZEE Theme A, ZEE Theme B, P05, MED-RX-05 — and RAG-RL only after owner lift) can adopt cleanly without copying South OCR specifics or multi-GB blobs.
3. **Commercial / Enterprise Readiness:** Establish deterministic auditability (hash-chained event log + M3 research-to-decision graph), fail-closed provider rotation/cooldown, verified invocation registries, and non-fabricated benchmarking required for defensible client/enterprise agentic delivery.

*Out of scope for `H7-V0.2`:* South OCR training/GPU/MPS runs, Akshara experiments, lifting `OCR_PAUSED`, external stakeholder sends, or editing `product/`/`level2/`/`src/`/`configs/`.

---

## 2. Verified Disk Baseline & Non-Negotiable Constraints

Both `L1-SOUTH` (independently) and `L0-SOUTH` (`05_returns/vault_vision/L0-SOUTH-ORCA-READINESS-2026-12-27.md`, 7,147 B, SHA-256 `5fe018a35ee7ca4b70ead694509b41d743eaeb959dcaff57fb628f2096ea5436`, 6/6 core/bench hashes matched exactly) verified the following baseline on `2026-12-27`:

- **Git:** branch `main`, `HEAD b6b17a667975507deae2ee209542b49cb1fb0bbc` (`main...origin/main [ahead 2]`), `256` top-level `git status --short` entries (`51,846` expanded `-uall`), `git ls-files harness/` = `0`.
  - Pre-existing tracked working-tree changes (DO NOT revert, modify, or stage): `M .gitignore`, `M level2/engines/local/__init__.py`, `M level2/engines/test_registry.py`, `M level2/run_engine.py`, `D test_file.txt`.
- **Disk & write budget:** `/` = `460 GiB` total, `13 GiB` used, **`32 GiB` available** (`29%`). `harness/` = `17 GiB` (`hack7/` = `16G`, `hack7_phase0_2026-12-02/` = `849M`, `lv1/` = `543M`, `pre_lv5/` = `391M`).
  - **Hard net write cap for `H7-V0.2`:** **`< 50 MiB`**.
  - **Hard abort floor:** stop writes and escalate immediately if `df -h /` free space drops **`< 20 GiB`**.
- **Core seal & purity (verified baseline):**
  - Correct path (brief shorthand omitted `harness/hack7/core/` and positional `core_dir`):
    - `python3 -I harness/hack7/core/tools/seal_core.py --verify harness/hack7/core` → `verify OK (54 files)`, exit `0`.
    - `python3 -I harness/hack7/core/tools/check_core_purity.py harness/hack7/core` → `purity OK (9 words, 54 files)`, exit `0`.
  - `harness/hack7/VERSION` = `0.1.2`; `harness/hack7/core/VERSION` = `0.1.2`.
  - `core.sha256` `TREE` = `81d11e25f98261c6900b8ce7769ad2a4e510c19d0cef7c50ef6d2e46ca104f7f`.
- **Known `G01_snapshot` baseline nuance:** `check_snapshot.sh` diffs `git status --porcelain=v1` against frozen `porcelain_before.txt` (241 entries), whereas disk already carries 256 top-level entries (15 post-Dec-2 untracked root additions such as `05_returns/`, `SEND_TO_VINAY/`, `raw*.md`, `_archive_2026-12-23/`, `_inbox_from_L1/`, `_quarantine/`, `lead_split_expected.csv*`). **Do NOT edit `porcelain_before.txt`.** Report the exact porcelain diff honestly.

### Baseline SHA-256 Fingerprints

| File (relative to `/Users/srujansai/Desktop/South`) | SHA-256 |
|---|---|
| `harness/hack7/core/core.sha256` | `8ba1d05f2ea8bf56089a1d53d4575c650cb48ba307deb157d06312a58243969f` |
| `harness/hack7/run_worker.sh` | `0d8431521f0e11a496046380ec6acf8632a9231aa1c8a151075e0f5a570011df` |
| `harness/hack7/run_block.sh` | `279a53ffe245454eb6ad7c7c23e886439ee27ccea1d67675ac9d0d789a7ad214` |
| `harness/hack7/queue_runner.sh` | `d30dc80cb4898266744387cefcc0966c98e36dceb0229542a4344692be3dea01` |
| `harness/hack7/windows.conf` | `be3bcb13cc2d5677b3f215df2f6594794d90c2419ee033db30204b3a5ae54ea3` |
| `harness/hack7/worker_opencode.json` | `a7e16a1a3404e8df304dc0f55b025f224778eece9dd27a62e5f3500e70b755ae` |
| `harness/hack7/worker_opencode_research.json` | `b016a88a89e5f5c0ee5e2a0d7b962b6223f0403764207adaebd34fe98ec944ff` |
| `harness/hack7/core/router/provider_router.py` | `528f5159ddadf6ea5a2f14f3bc9ea9aa24248b5d434c5eceb5978ffe385ddb90` |
| `harness/hack7/core/skillguard/always_on.json` | `c04df0956d2f6fb25461f32d7380fd5c7ba0d35ceddc33ec72bceb97eed93533` |
| `harness/hack7/adapters/vault_vision/plugins_table.csv` | `35d492a704c84486b0867c80a47a156f9cd1e65957d9c7676466d1d02feb0e7c` |
| `harness/hack7/core/f8_state/event_log.py` | `5d5e9417f866e74ed9430c5450cf68238499132588ba98ce24dce8fe8bd18d18` |
| `harness/hack7/core/modes/m3_register.py` | `61045baa5933b6c5764ce547d2d28bfaa7fd2c5efad33531f678ef6e4f554968` |
| `harness/bench/BENCH_INVALID_2026-11-17.md` | `4a28a31b21eced0d22272195c628d1ee00c41d9d7496429e906efd6b74035311` |

### Verified Host Tooling Surface
- `~/.agents/skills/`: `85` skills (incl. `graphify`, `catchup`, `readchk`, `nba`, `factchk`, `mandela`, `ssotize`, `laya-gate`, `re0*`, `shower`, `sip`, `detool`, `modelchk`, `review-security`, `review-bugbot`, `orca-cli`, `orchestration`, etc.).
- `~/.gemini/config/skills/`: `9` skills.
- `~/.grok/installed-plugins/`: `superpowers-21e2a56d` (plus `mcp-server-guide-dc7d2988`, `neon-d5522c0b`).
- `~/.claude/plugins/cache/ecc/`: `ecc`.
- CLIs on `PATH`: `graphify` (`/Users/srujansai/.local/bin/graphify`), `codex` (`/Users/srujansai/.local/bin/codex`), `claude` (`/Users/srujansai/.npm-global/bin/claude`), `opencode` (`/opt/homebrew/bin/opencode`), `uv` (`/Users/srujansai/.local/bin/uv`). `obsidian` is **NOT found** on `PATH` (check `/Applications/Obsidian.app` honestly if checking GUI install; never claim installed without verifying).

### Absolute Do-Not-Touch List (Zero edits, moves, deletes, or git staging)
1. `harness/hack7/bakeoff/weights/` (`7.7G`)
2. `harness/hack7/pilot/out/render/pages/` (`7.3G`)
3. `harness/hack7_phase0_2026-12-02/snapshot/` (`848M`, incl. `porcelain_before.txt`, `south_HEAD_b6b17a66.bundle`, `south_worktree_2026-12-02.tgz`, `not_copied_hash_only.tsv`)
4. `harness/hack7/tasks/logs/.started_BLOCK_*` markers (10 files observed: `G2`, `H1`, `K1`, `K1b`, `K2`, `K3`, `K4`, `K5`, `K6`, `K7`)
5. `harness/hack7/experiments/akshara/` (`116K`, closed, verdict `REJECT`)
6. All 5 `*_PROPOSAL_NOT_APPROVED*` files (owner-gated):
   - `harness/hack7/analysis/VV-L04/decisions_PROPOSAL_NOT_APPROVED.csv`
   - `harness/hack7/analysis/VV-L18/VV-L18_LINEAGE_ANNEX_PROPOSAL_NOT_APPROVED_20261206.md`
   - `harness/hack7/analysis/VV-L18/VV-L18_LINEAGE_PROPOSAL_NOT_APPROVED_20261206.csv`
   - `harness/hack7/analysis/VV-L21/expansion_design_20261206/expansion_design_PROPOSAL_NOT_APPROVED.json`
   - `harness/hack7/analysis/VV-L26/clean_candidate_20261206/EXAM_PROPOSAL_CLEAN_PROPOSAL_NOT_APPROVED.csv`
7. All 5 `G02_plugin_layer` hash-pinned files (`harness/plugins_verified.csv`, `harness/build/plugins_use.csv`, `harness/build/core/skills/IN_USE.csv`, `harness/BOSS_NOW.txt`, `harness/hack7_phase0_2026-12-02/audit/A_plugins.md`) and `harness/hack7/adapters/vault_vision/plugins_table.csv` (cross-reference it; do not mutate).
8. All 138 `G15_do_not_touch` binaries (`not_copied_hash_only.tsv`).
9. Pre-existing dirty root/product files: `.gitignore`, `level2/engines/local/__init__.py`, `level2/engines/test_registry.py`, `level2/run_engine.py`, `test_file.txt`, plus `product/`, `level2/`, `src/`, `configs/`.
10. Historical benchmark & dist artifacts: `harness/bench/BENCH_INVALID_2026-11-17.md`, `harness/bench/results.csv`, `harness/hack7/dist/hack7-core-0.1.{0,1,2}.tar.gz*`, `harness/hack7/adapters/vault_vision/gate_items.json`.

### Hard Operational Bans & Core Purity Rules
- **Core Purity (`harness/hack7/core/**`):** Python 3 stdlib only; zero forbidden project words (checked by `check_core_purity.py`: `south`, `ocr`, `bodhan`, `indic`, `sarvam`, `vinay`, `srujan`, `vault`, `/Users/`); no hardcoded `$HOME` or vendor lock inside `core/`. Put all South/host specifics under `adapters/vault_vision/`, `state/`, `vc/`, or `bench_v2/`.
- **Bans:** NO `git push`, NO `rm` of originals/evidence/protected trees, NO credential reads or prints (`.env`, `auth.json`, `~/.ssh`, tokens), NO downloads/installs of unvetted external packages/weights, NO GPU/MPS/training/OCR runs, NO external contact (Vinay/Nilesh/Harshil).

---

## 3. Six Cohesive Workstreams (`WS-A` … `WS-F`)

### `WS-A` — Safe Version-Control Plan & Guarded Local Branch for `harness/`
**Goal:** Bring `harness/hack7/` source/code/config/docs under safe local git version control without committing large binaries, secrets, protected paths, or touching `main` or root `.gitignore`.

**Deliverables:**
1. `harness/.gitignore` (local to `harness/`; do NOT edit root `.gitignore`) excluding:
   - `hack7/bakeoff/weights/`, `hack7/pilot/out/render/pages/`, `hack7_phase0_2026-12-02/snapshot/`, `lv1/`, `pre_lv5/data/*.csv`, `bench/runs/`, `hack7/tasks/logs/`, `hack7/dist/*.tar.gz`, `pre_lv5/call_2026-11-13/private/`
   - `*.safetensors`, `*.bin`, `*.pt`, `*.pth`, `*.onnx`, `*.png`, `*.jpg`, `*.jpeg`, `*.tgz`, `*.tar.gz`, `*.zip`, `*.db`, `*.sqlite`, `*.sqlite3`, `*.mp4`, `*.wav`, `__pycache__/`, `*.pyc`.
2. `harness/hack7/vc/HARNESS_VC_POLICY.md` — documents what is tracked vs excluded, LFS/external-backup guidance for the `16.1 GB` binaries, branch policy, and exact `G01_snapshot` porcelain delta (241 Phase-0 entries vs 256 current entries; `porcelain_before.txt` untouched).
3. `harness/hack7/vc/harness_track_manifest.json` — explicit allowlist of tracked `harness/hack7/` files + sizes + SHA-256 + category.
4. `harness/hack7/adapters/vault_vision/tools/check_harness_vc.py` — fails closed (exit 1) if any staged file:
   - exceeds `1 MiB` (per-file cap), or total staged exceeds `25 MiB`;
   - matches any path in the Do-Not-Touch list (weights, renders, snapshot, `.started_BLOCK_*`, `experiments/akshara`, `*_PROPOSAL_NOT_APPROVED*`, `pre_lv5/call_2026-11-13/private/`);
   - touches any pre-existing dirty tracked file (`.gitignore`, `level2/...`, `test_file.txt`);
   - matches secret patterns (API keys, private key headers, tokens, bearer strings, passwords).
5. Create local branch **`hack7/v0.2-model-agnostic`** from `main` (`b6b17a667975507deae2ee209542b49cb1fb0bbc`), run `check_harness_vc.py` on staged files, and commit **locally only** (NO `git push`) the allowlisted `harness/.gitignore` + `harness/hack7/` text/code/config/state files. Run WS-A's initial commit after `WS-F` seals (or commit per milestone on `hack7/v0.2-model-agnostic` with final verified tree state).

**Acceptance (`G17_harness_vc_policy`):**
- `git rev-parse main` equals `b6b17a667975507deae2ee209542b49cb1fb0bbc` (untouched).
- `git rev-parse --abbrev-ref HEAD` equals `hack7/v0.2-model-agnostic`.
- `git ls-files harness/ | wc -l` is `> 0`.
- `python3 -I harness/hack7/adapters/vault_vision/tools/check_harness_vc.py --repo . --check-tracked` exits `0` (0 files > 1 MiB, total <= 25 MiB, 0 protected paths, 0 secrets, 0 dirty `level2/` files).
- `.git` directory size growth measured before/after is **`< 10 MiB`**.

---

### `WS-B` — Model-Agnostic Harness-Adapter Seam Wiring `provider_router.py` (`H7-2`, `H7-5`, `H7-6`)
**Goal:** Eliminate hard-wired `opencode run` bypasses; route all launchers through `core/router/provider_router.py` with cooldown failover, budgets, hang protection, and F8 event logging.

**Deliverables:**
1. `harness/hack7/core/router/harness_adapter.py` (Python 3 stdlib-only, purity-clean, `--help`, single-line result summary) — wraps `provider_router.Router`:
   - Generic provider template substitution supporting `{prompt}`, `{workdir}`, `{model}` strictly via `shlex.quote` (no shell injection).
   - Supports `--config`, `--state`, `--prefer`, `--workdir`, `--model`, `--prompt-file` / `--prompt`, `--timeout`, `--max-attempts`, `--dry-run`, `--event-log` (appends structured F8 events via `core/f8_state/event_log.py`).
   - Enforces acquire → execute with hang-kill → `classify` → release → cooldown rotation on `429`/`rate_limited`/`hang` → honest `POOL_EXHAUSTED` (non-zero exit, never fakes PASS).
2. `harness/hack7/core/tests/test_harness_adapter.sh` — isolated `mktemp -d` test verifying: (a) normal execution + output capture, (b) 429 triggers cooldown and rotates to fallback provider, (c) hang is killed cleanly and rotates, (d) budget exhaustion returns honest `POOL_EXHAUSTED` (non-zero), (e) `--dry-run` executes zero subprocesses, (f) F8 event log written and passes `event_log.py verify`.
3. `harness/hack7/adapters/vault_vision/providers.json` — model-agnostic local CLI provider profiles (`codex`, `claude`, `opencode`, `local_stub`) with realistic `max_concurrent`, `budget_calls`, `fallback_to`, `cooldown_s`, `hang_seconds`. Zero secrets; zero dead `opencode/*-free` primary.
4. Rewire `harness/hack7/run_worker.sh`, `harness/hack7/run_block.sh`, and `harness/hack7/queue_runner.sh` to invoke `harness_adapter.py` + `provider_router.py` + `state/event_log.jsonl` by default:
   - Keep CLI arguments backwards-compatible (`run_worker.sh <BLOCK> <win>`, `run_block.sh <BLOCK> <win>`, `queue_runner.sh <QUEUEFILE>`).
   - Preserve existing permission guard configs (`worker_opencode.json`, `worker_opencode_research.json`).
   - Provide explicit opt-in `LEGACY_OPENCODE=1` rollback toggle.
   - Never modify or remove `.started_BLOCK_*` markers.
   - Update `windows.conf` comment/header pointer if needed (or keep `windows.conf` intact and document `providers.json` as primary — do not break `modes_map.json`).

**Acceptance (`G18_router_seam`):**
- `bash harness/hack7/core/tests/test_harness_adapter.sh` prints `PASS` and exits `0`.
- `rg -l 'provider_router|harness_adapter' harness/hack7/run_worker.sh harness/hack7/run_block.sh harness/hack7/queue_runner.sh` returns all **3** scripts (exit `0`).
- End-to-end launcher smoke run using `--provider local_stub` (via env override on a temp task/block under `harness/hack7/evidence/` or `/tmp`, leaving `tasks/logs/.started_BLOCK_*` untouched) updates router state JSON and appends valid events to an F8 log that passes `event_log.py verify`.

---

### `WS-C` — Machine-Readable Capability Registry & GitHub-Stars Adaptation Pipeline (`H7-0`, `H7-1`, `H7-2`, `H7-7`)
**Goal:** Replace name-only lists (`always_on.json`) and all-OFF historical tables (`plugins_table.csv`) with a schema-validated, host-verified, machine-readable capability registry with real invocation paths and a continuous GitHub-stars discovery/trial pipeline.

**Deliverables:**
1. `harness/hack7/core/schemas/capability_card.schema.json` — enforces all 15 Protocol 15 §3 fields:
   `name`, `exact_source`, `version_or_date`, `license`, `task_fit`, `inputs_outputs`, `invocation_path`, `execution_locality` (`local`/`cloud`/`hybrid`), `privacy_security`, `resource_cost`, `benchmark`, `failure_modes`, `integration_status`, `owner`, `rollback` (plus optional `modes`, `skill_aliases`, `catalogue_ref`).
2. `harness/hack7/core/capabilities/capability_registry.py` (stdlib-only, purity-clean, `--help`) implementing:
   - `validate <registry.json> [--verify-live]` — validates schema + uniqueness; with `--verify-live`, fails closed (exit 1) if any entry marked `INSTALLED_VERIFIED` or `ACTIVE` has an unresolvable path or binary.
   - `route <registry.json> --task-type <type> [--mode <M1..M7|F8|F9>]` — deterministically selects relevant verified capabilities with rationale (no indiscriminate stuffing).
   - `audit <registry.json>` — prints counts by `integration_status` and surfaces unverified/disabled/recipe-only entries honestly.
3. `harness/hack7/core/tests/test_capabilities.sh` — isolated `mktemp -d` test covering valid card pass, missing-field fail, live-path fail-closed check, routing precision, and audit output.
4. Backwards-compatible `--registry <path>` flag added to `harness/hack7/core/skillguard/skill_guard.py` (default behavior with `always_on.json` unchanged).
5. `harness/hack7/adapters/vault_vision/capability_registry.json` — complete, honestly audited host registry covering:
   - **All 19+ Hack7 core & adapter tools** (`provider_router`, `harness_adapter`, `council`, `m3_register`, `event_log`, `task_fsm`, `claims`, `validate_contract`, `loop_runner`, `dag`, `check_layers`, `run_gate`, `skill_guard`, `capability_registry`, `heavy_guard`, `worker_supervisor`, `ledger_loop`, `two_key`, `voice_gate`, `data_boundary`, `task_suite`, `intake_register`, `seal_core`, `check_core_purity`, `package_core`).
   - **Verified local skills/plugins/CLIs on this Mac** (with exact disk paths / `SKILL.md` / CLI paths): `~/.agents/skills/` (prioritize `graphify`, `catchup`, `readchk`, `nba`, `factchk`, `mandela`, `ssotize`, `laya-gate`, `re0`, `re0-loop`, `re0-memo`, `re0-work`, `shower`, `sip`, `detool`, `modelchk`, `review-security`, `review-bugbot`, `orca-cli`, `orchestration`, plus full verified count/index of remaining installed skills), `~/.gemini/config/skills/`, `superpowers-21e2a56d`, `ecc`, CLIs (`graphify`, `codex`, `claude`, `opencode`, `uv`), and `obsidian` (check actual path on disk; mark `NOT_INSTALLED` or exact app path honestly).
   - **All 30 original Hack7 catalogue items** cross-referenced against untouched `plugins_table.csv` (explicitly preserving the `owner_decision` vs `audit_proposal` column truth from `LIMITATIONS.md` #4).
   - **All owner-named tools from `O-1155`, `O-1156`, `O-1250`:** Graphify, Obsidian, Context7, CodeRabbit, Ralph Loop, Mobbin, Conductor, Gary Brain, Headroom, gstack, GSD, BMAD Method, Last 30 Days, Agent Reach, REA — each labeled strictly with verified disk truth (`INSTALLED_VERIFIED`, `RECIPE_ONLY`, `MCP_CONFIGURED_DISABLED`, `CANDIDATE_PROPOSED`, or `NOT_INSTALLED`). **Never fabricate install status.**
6. `harness/hack7/adapters/vault_vision/tools/verify_capability_registry.py` — validates `capability_registry.json --verify-live`, checks all 30 catalogue items are present, checks all owner-named tools are present, checks zero `INSTALLED_VERIFIED` entries have broken invocation paths.
7. **Continuous GitHub-Stars Adaptation Pipeline:**
   - Instantiate `harness/hack7/state/intake_register.jsonl` via `core/intake/intake_register.py` seeded with owner-named non-installed candidates (`Context7`, `CodeRabbit`, `Ralph Loop`, `Mobbin`, `Conductor`, `Obsidian`, `Gary Brain`, `Headroom`, `gstack`, `GSD`, `BMAD Method`, `Last 30 Days`, `Agent Reach`, `REA`) as `PROPOSED` (note: do NOT auto-adopt without `TRIALLED_PASS` + license!).
   - Build `harness/hack7/adapters/vault_vision/evolution/github_stars_intake.py` + `CADENCE_SPEC.md` defining daily/weekly/monthly GitHub-stars discovery and the 5-gate adoption policy (Protocol 15 §3). Supports `--offline-fixture <json>` for deterministic testing with zero unvetted installs and zero network calls required to pass tests.

**Acceptance (`G19_capability_registry`):**
- `bash harness/hack7/core/tests/test_capabilities.sh` prints `PASS` (exit `0`).
- `python3 -I harness/hack7/adapters/vault_vision/tools/verify_capability_registry.py harness/hack7/adapters/vault_vision/capability_registry.json` exits `0` with 0 broken `INSTALLED_VERIFIED` paths, 30/30 Hack7 catalogue items mapped, and all named `O-1155`/`O-1156`/`O-1250` tools explicitly present with honest statuses.
- `python3 -I harness/hack7/core/intake/intake_register.py check harness/hack7/state/intake_register.jsonl` exits `0`.
- `github_stars_intake.py --offline-fixture ...` runs cleanly (exit `0`) without modifying live packages.

---

### `WS-D` — Live F8 Event Log, M3 Research/Decision Graph & Obsidian/Graphify Bridge (`H7-4`)
**Goal:** Turn the implemented-but-unused memory modules (`event_log.py`, `m3_register.py`) into a real, live, hash-chained project state & decision graph for South/Hack7 `v0.2`, exportable as plain Obsidian-compatible Markdown with `[[wikilinks]]` and readable by Graphify.

**Deliverables:**
1. `harness/hack7/state/event_log.jsonl` + `harness/hack7/state/projection.json` — populated using `core/f8_state/event_log.py` and `core/f9_control/task_fsm.py`, recording:
   - `O-1250` activation (`HOLD` → `ACTIVE`),
   - `L1-SOUTH-H7-V0.2-2026-12-27` contract intake,
   - real `task_fsm.py` transitions (`PROPOSED → CLAIMED → RUNNING → VERIFYING → DONE` or honest `BLOCKED`/`FAILED`) for every `H7-V0.2` task (`WS-A`..`WS-F`),
   - `H7-V0.2` architectural decisions (e.g., `harness/.gitignore` vs root `.gitignore`, `providers.json` seam, `bench_v2` fail-closed invalidation).
2. `harness/hack7/state/m3_decision_graph.jsonl` — populated using `core/modes/m3_register.py`, containing at least **one full connected `source -> hypothesis -> experiment -> measurement -> decision` chain** (grounded in a real preregistration file + its SHA-256 + real measured `WS-E` benchmark result — NOT a `NOT_RUN` demo stub; leave `demos/vv002_register.jsonl` untouched).
3. `harness/hack7/adapters/vault_vision/tools/export_decision_graph_md.py` — reads `state/event_log.jsonl`, `state/m3_decision_graph.jsonl`, `state/intake_register.jsonl`, and `adapters/vault_vision/capability_registry.json`, and emits plain Obsidian-compatible Markdown notes with `[[wikilinks]]` + `INDEX.md` under `harness/hack7/state/graph_md/` (zero external deps, deterministic, `< 5 MiB`).
4. Bounded link-integrity check over `harness/hack7/state/graph_md/` (verifying 0 dangling `[[wikilinks]]`), plus bounded read-only Graphify detection/extraction check if supported on `harness/hack7/state/graph_md/` (do **NOT** run Graphify on `raw.md` or chat hybrids; record exact command/exit code or honest limit).

**Acceptance (`G20_live_memory_graph`):**
- `python3 -I harness/hack7/core/f8_state/event_log.py verify harness/hack7/state/event_log.jsonl` exits `0` (`>= 10` events).
- `python3 -I harness/hack7/core/f8_state/event_log.py project harness/hack7/state/event_log.jsonl` matches `harness/hack7/state/projection.json`.
- `python3 -I harness/hack7/core/modes/m3_register.py check harness/hack7/state/m3_decision_graph.jsonl` exits `0`, and `m3_register.py chain harness/hack7/state/m3_decision_graph.jsonl <DECISION_ID>` exits `0` showing real `SOURCE`, `HYPOTHESIS`, `EXPERIMENT`, `MEASUREMENT`, and `DECISION` (`RETAIN`/`MODIFY`/`REJECT`, not `NOT_RUN`).
- `harness/hack7/state/graph_md/INDEX.md` exists with 0 dangling `[[wikilinks]]`.

---

### `WS-E` — Valid Model-Agnostic Benchmark Replacement (`H7-3`)
**Goal:** Replace the invalidated `harness/bench/BENCH_INVALID_2026-11-17.md` benchmark (lines 76–121 MiniMax 429, 0 tokens, stale work dirs falsely passing) with a reproducible, fail-closed, model-agnostic `bench_v2/` suite — while preserving `BENCH_INVALID_2026-11-17.md` and `harness/bench/results.csv` untouched as history.

**Deliverables under `harness/hack7/bench_v2/`:**
1. `check_discrimination.py` — executes existing checkers under `harness/bench/check/` against `harness/bench/check/cases/*_good` and `*_bad` (if present; note any task lacking cases honestly) proving checkers pass good fixtures and fail bad fixtures.
2. **Tier 1 Deterministic Core + Adapter Suite:** run `core/suite/task_suite.py run --root harness/hack7/core --k 3 --out harness/hack7/bench_v2/results/core_suite_v0.2_k3.json` (plus baseline comparison against `0.1.2` extracted into a temp dir via `mktemp -d`, verifying 0 regressions via `task_suite.py compare`).
3. `run_model_bench.py` — model-agnostic Tier 2 benchmark runner routing strictly through `harness/hack7/core/router/harness_adapter.py` over fresh isolated `mktemp -d` workdirs:
   - Strict fail-closed invalidation: 0 tokens (when token count reported), empty output, HTTP `429` / rate-limit / quota / auth error, non-zero runtime crash, or timeout MUST route to `results_invalid.jsonl` (NEVER `results_valid.jsonl`).
   - Full provenance columns: `run_id`, `timestamp_utc`, `task_id`, `provider_profile`, `model_requested`, `model_reported`, `exit_code`, `elapsed_s`, `tokens_in`, `tokens_out`, `tokens_total`, `tool_calls`, `workdir_isolated`, `checker_verdict`, `invalidation_reason`, `harness_version`, `core_tree_sha256`.
   - **Negative-control 429 test:** execute one synthetic 429 stub run and verify it lands in `results_invalid.jsonl` (`results_valid.jsonl` untouched).
   - **Bounded live runs:** run tasks `T2, T3, T5, T7` (1–3 repeats depending on rate limits/latency; state exact `n`) across **each actually working local CLI provider profile** in `providers.json` (e.g., `codex`, `claude`, `opencode`). If a second provider is unavailable/rate-limited/unauthenticated, record it honestly as `NOT_MEASURED` with the exact non-secret error class — never fabricate or fall back to fake stubs for Tier 2 valid rows!
   - Keep `T1, T4, T6, T8, T9, T10` honestly labeled `NOT_RUN` unless genuinely executed.
4. `harness/hack7/bench_v2/BENCHMARK_REPORT_2026-12-27.md` — supersedes `harness/bench/BENCH_INVALID_2026-11-17.md`, documenting: exact commands, checker discrimination results, Tier 1 `k=3` pass^k & regression delta vs `0.1.2`, negative-control proof, Tier 2 per-task valid vs invalid counts + measured metrics (or `NOT_MEASURED`), known limits, and SHA-256 of every result JSONL/JSON.

**Acceptance (`G21_valid_benchmark`):**
- `harness/bench/BENCH_INVALID_2026-11-17.md` and `harness/bench/results.csv` SHA-256 unchanged.
- `core_suite_v0.2_k3.json` reports `pass_pow_k_all: true` and `task_suite.py compare` vs `0.1.2` reports `regressions=0`.
- Negative-control 429 row verified in `results_invalid.jsonl` and absent from `results_valid.jsonl`.
- Checker discrimination report exists with exact pass/fail counts.
- `BENCHMARK_REPORT_2026-12-27.md` exists with honest live Tier 2 results (or explicit `BLOCKED`/`NOT_MEASURED` reason per unavailable provider — never fabricated).

---

### `WS-F` — Core `0.2.0` Seal, Packaging, Unified Gate `G02`–`G21` & Protected-Path Audit
**Goal:** Integrate `WS-A`..`WS-E`, pass all unit + integration tests, maintain 100% core purity, seal and package `hack7-core-0.2.0`, verify zero damage to all protected paths, and commit cleanly on `hack7/v0.2-model-agnostic`.

**Deliverables & Commands:**
1. Run **every** test in `harness/hack7/core/tests/test_*.sh` (all 25 existing + `test_harness_adapter.sh` + `test_capabilities.sh` = 27+ tests, 100% PASS).
2. Bump versions:
   - `harness/hack7/core/VERSION` → `0.2.0`
   - `harness/hack7/VERSION` → `0.2.0`
   - `harness/hack7/adapters/vault_vision/adapter.json` → `"adapter_version": "0.2.0"`, `"core_version_tested": "0.2.0"` (preserve `plugin_layer` hashes!).
3. Update `harness/hack7/adapters/vault_vision/modes_map.json` (add `harness_adapter.py`, `capability_registry.py`, `capability_card.schema.json`, and their tests), `harness/hack7/ARCHITECTURE.md`, and `harness/hack7/LIMITATIONS.md` (truthfully recording resolved items and remaining open limits, e.g., `G01_snapshot` porcelain delta, `A1–A7` gap, `P01–P12` RWX quarantine, `plugins_table.csv` owner-lock disagreement, `product/` 3 write warnings).
4. Seal & package core:
   - `python3 -I harness/hack7/core/tools/check_core_purity.py harness/hack7/core` → exit `0`
   - `python3 -I harness/hack7/core/tools/seal_core.py harness/hack7/core` → exit `0`
   - `python3 -I harness/hack7/core/tools/seal_core.py --verify harness/hack7/core` → exit `0`
   - `python3 -I harness/hack7/core/tools/package_core.py harness/hack7/core harness/hack7/dist` → produces `hack7-core-0.2.0.tar.gz` + `.sha256` (preserve `0.1.0`–`0.1.2`!).
5. Create `harness/hack7/adapters/vault_vision/gate_items_v0.2.json` (preserving `gate_items.json`) containing:
   - `G01_snapshot_archives` (honest bundle/archive SHA-256 check + printed porcelain delta note without modifying `porcelain_before.txt`),
   - `G02_plugin_layer` through `G16_docs_hash`,
   - `G17_harness_vc_policy`, `G18_router_seam`, `G19_capability_registry`, `G20_live_memory_graph`, `G21_valid_benchmark`.
6. Execute:
   `python3 -I harness/hack7/core/gates/run_gate.py --items harness/hack7/adapters/vault_vision/gate_items_v0.2.json --root . --out harness/hack7/evidence/v0.2_2026-12-27`
   → require **all gates PASS** (exit `0`), with `G15_do_not_touch` showing `changed or missing: 0`.
7. Check `df -h /` after completion (confirm `< 50 MiB` net write and `> 20 GiB` free), check `du -sh .git` before vs after commit, check all 5 `*PROPOSAL_NOT_APPROVED*` files + `experiments/akshara` + `.started_BLOCK_*` intact, then finalize local commit on `hack7/v0.2-model-agnostic` (NO `git push`).

---

## 4. L0 Worker Swarm & Execution Governance

- Per `ROLE_CHARTERS_2026-12-27.md` §3 and `O-1250`, **`L0-SOUTH` owns exact worker decomposition, count, model/token allocation, and integration**.
- Recommended parallel split (6–8 bounded workers, zero overlapping file writes, shared files claimed via `claims.py`):
  - **W1 (`WS-A`):** `harness/.gitignore`, `vc/*`, `check_harness_vc.py`
  - **W2 (`WS-B` core):** `core/router/harness_adapter.py`, `core/tests/test_harness_adapter.sh`
  - **W3 (`WS-B` adapter):** `adapters/vault_vision/providers.json`, `run_worker.sh`, `run_block.sh`, `queue_runner.sh` (depends on W2 CLI interface)
  - **W4 (`WS-C` core + registry):** `core/schemas/capability_card.schema.json`, `core/capabilities/capability_registry.py`, `core/tests/test_capabilities.sh`, `skill_guard.py --registry`, `adapters/vault_vision/capability_registry.json`, `verify_capability_registry.py`
  - **W5 (`WS-C` evolution):** `state/intake_register.jsonl`, `adapters/vault_vision/evolution/github_stars_intake.py`, `CADENCE_SPEC.md`
  - **W6 (`WS-D`):** `state/event_log.jsonl`, `state/projection.json`, `state/m3_decision_graph.jsonl`, `export_decision_graph_md.py`, `state/graph_md/`
  - **W7 (`WS-E`):** `bench_v2/check_discrimination.py`, Tier 1 `k=3` suite + `0.1.2` compare, `bench_v2/run_model_bench.py`, negative-control + bounded live runs, `BENCHMARK_REPORT_2026-12-27.md`
  - **W8 (`WS-F` integration/verifier):** full `core/tests/`, version bump, `seal_core`, `package_core`, `gate_items_v0.2.json`, `run_gate.py`, protected-path audit, local git commit on `hack7/v0.2-model-agnostic`
- **Truth rule:** Never fabricate worker counts or receipts. Report real Orca worker IDs / subagent IDs and real exit codes only. If runtime capacity limits parallelism, state the exact measured capacity.

---

## 5. L0-SOUTH Return Contract

Write your full evidence return to:
`/Users/srujansai/Desktop/VS R&D CP/05_returns/vault_vision/L0-SOUTH-H7-V0.2-RETURN-2026-12-27.md`

Then notify `L1-SOUTH` via Orca mail (`--body-file`, never heredoc):
```bash
/Applications/Orca.app/Contents/Resources/bin/orca orchestration send \
  --environment local \
  --to orca_session_id:e0b44c4a-abec-4050-a829-5464df1401e5 \
  --type status \
  --subject 'L0-SOUTH H7-V0.2 Return Ready' \
  --body-file '/Users/srujansai/Desktop/VS R&D CP/05_returns/vault_vision/L0-SOUTH-H7-V0.2-RETURN-2026-12-27.md' \
  --json
```

Your return MUST include:
1. Per-workstream (`WS-A`..`WS-F`) status using exact vocabulary (`IMPLEMENTED`, `TESTED`, `INDEPENDENTLY_VERIFIED`, `BLOCKED`, `FAILED`, `NOT_STARTED`).
2. Local branch name, `main` HEAD check (`b6b17a66…`), `hack7/v0.2-model-agnostic` commit SHA(s), `git ls-files harness/ | wc -l`, and `.git` size before/after.
3. Exact commands run + exit codes + stdout tails for `WS-A`..`WS-F` and `run_gate.py` (`G01_snapshot_archives` + `G02`..`G21`).
4. Artifact paths + byte sizes + SHA-256 hashes (incl. `hack7-core-0.2.0.tar.gz`, `core.sha256` `TREE`, `capability_registry.json`, `event_log.jsonl`, `m3_decision_graph.jsonl`, `BENCHMARK_REPORT_2026-12-27.md`, `gate_run.json`).
5. Real worker roster (actual IDs, assigned WS, runtime, status, evidence paths) — zero fabricated rows.
6. Disk check (`df -h /` before & after; net bytes written) and protected-path verification (`G15` + 5 `*PROPOSAL_NOT_APPROVED*` + `experiments/akshara` + `.started_BLOCK_*` + `G02` files + dirty `level2/` files).
7. Explicit blockers, `NOT_MEASURED` items, risks, and honest known limits.
8. Do NOT ping L2 directly (only urgent destructive/security blockers). Report strictly to `L1-SOUTH`.
