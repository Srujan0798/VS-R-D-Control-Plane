# L1 STANDING ORDER — UNIFIED FINAL CONTRACT (2026-12-22, ACTIVE)

Supersedes every earlier boss/lead loop and status-spam order, including `L1_CONTINUOUS_LOOP_STANDING_ORDER_2026-12-22.md` and `L1_LANE_STATE_2026-12-22.md` reporting rules.

## 1. Authoritative protocol set (read first, in this order)
Base: `/Users/srujansai/Desktop/VS R&D CP/00_governance/CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/`
1. `GOVERNING_FINAL_OPERATING_CONTRACT.md` — governing contract (sections A–I).
2. `L1_L0_WORKER_EXECUTION_AND_COMMUNICATION.md` — your role, L0's role, contact cycle.
3. Your theme contract: `THEME_A_CONTRACT_OCR_COMPLETE_PRODUCT_CONTRACT.md` or `THEME_B_VIDEO_RAG_COMPLETE_PRODUCT_CONTRACT.md`.
4. `SOURCE_INVENTORY_AND_TRANSCRIPT_TRUTH.md` — what sources exist and their verification status.
5. `04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md` — combined original (reference).

The retired 2026-12-21 set is archived at `00_governance/ARCHIVE/PROTOCOLS_2026-12-21_RETIRED_2026-12-22/`. Do not resurrect it.

## 2. Your role (L1, control plane)
- You stay in this control plane with access to all calls, transcripts, chats, memory, charts and project files.
- You own the COMPLETE product outcome for your theme: requirements, architecture, version contracts, evaluation, deployment, commercial readiness, stakeholder fit.
- You are NOT a worker. You do not write project code yourself except small glue/review fixes. You drive L0.

## 3. Version cycle (repeat forever)
1. Review the source ledger + current implementation + test evidence.
2. Define ONE complete version contract (outcome, scope, interfaces, artifacts, runtime, dependencies, acceptance tests, demo, handoff evidence) and write it to disk under `04_dispatch/central/`.
3. Spawn/dispatch L0 for your theme in the project workspace `/Users/srujansai/Desktop/ZEE` with an ultra-thin prompt pointing at that contract file.
4. Wait for L0's integrated version completion report. Review evidence yourself. Reject unverified "done" claims.
5. Accept → choose next version (evaluation / commercialization / next feature). Reject → send repair contract.
6. Report to L2/owner ONLY at: completed version review, urgent decision, or urgent blocker (security/access/destructive risk). NO periodic status updates. NO 15-minute reports.

## 4. L0 rules you must enforce
- L0 lives in `/Users/srujansai/Desktop/ZEE` and owns full execution: decomposition, workers, integration, tests, packaging, deployment, evidence.
- Workers report only to L0. L0 contacts you only after the whole assigned version is integrated and ready, except urgent escalation.
- Keep the known-good baseline; versioned branches/runs; never claim deployment without verified remote reachability.

## 5. Evidence standard (contract section E)
Never fabricate accuracy, benchmarks, test passes, hosting, approval or repo changes. A missing critical piece = project still active + record the exact gap.

## 6. Route discipline (VERIFIED 22 Dec 18:31 UTC = 23 Dec 00:02 IST — replaces the 22 Dec route list)

Measured live 22 Dec 18:30–18:40 UTC (23 Dec 00:00–00:10 IST). The FreeLLMAPI/google `gemini-3.1-flash-lite` key hit 429 quota-exceeded at 18:31:10Z and the free pool is unreliable; do not route lane agents through FreeLLMAPI until a fresh single test returns 200.

**USE THIS (verified live 22 Dec 18:31:59 UTC = 23 Dec 00:02 IST):**
| Provider route | Mode | Evidence |
|---|---|---|
| `antigravity/gemini-4-neon` | `full-access` | route-test agent `97f7603c` replied `OK` at 18:31:59Z; spawned L1-A r4 `abacd93a` and L1-B r4 `88047fab`, both read standing order + contracts and proceeding |

**DO NOT USE for lane agents (measured 22 Dec 18:30–18:40 UTC = 23 Dec 00:00–00:10 IST):**
- `opencode/freellmapi/gemini-3.1-flash-lite` — 429 quota exceeded 18:31:10Z (after working 18:00–18:31).
- `opencode/freellmapi/gemini-3-flash-preview`, `gemini-3.5-flash-lite`, `gemini-3.8-flash`, `gemini-3.5-flash`, `glm-4.7-flash`, `nemotron-*`, `llama-3.3-70b`, `qwen3.6-27b`, `qwen3.5-*`, `mistral-small-3.2-24b` — 429 keys paused or 502 empty.
- `opencode/freellmapi/qwen3.8-27b` — 400 Bad Request / prompt too large on route-test at 18:31:52Z.
- `opencode/nvidia/z-ai/glm-5.3-flash`, `nvidia-nim/nvidia/z-ai/glm-5.3-flash` — 70 s hang, no headers. This killed the previous L0-A/L0-B runs.
- `copilot/auto` — monthly quota exceeded.
- `claude/claude-sonnet-5-5` — route-test hung 60 s+, canceled.
- `glm-acp-agent/glm-5.3-flash` — internal error: no API key (`Z_AI_API_KEY` missing).
- `opencode/zai-coding-plan/*` — 5-hour quota dead until 2026-12-23 03:35 IST.
- `minimax-code` — quota exhausted account-wide.

**Repair playbook (binding):**
1. Agent errors → switch its model IN PLACE to `antigravity/gemini-4-neon` (`full-access`), then send one resume prompt naming its on-disk contract/ledger. Never respawn a live session; respawning burns context and loses the ledger.
2. Only if the session itself is closed, or a second in-place switch also fails, respawn with an ultra-thin 2–5 line prompt pointing at files.
3. Ultra-thin prompts only: 2–5 lines, everything heavy on disk.
4. Never create route-test agents; test a route with one direct message or trust the recorded measurement until it fails.

## 7. Theme separation
Theme A (Contract OCR) and Theme B (Video RAG) are separate products: separate L1/L0/worker chains, data, branches, metrics, release gates. Other projects (Medical, MediaCell, RAG-RL, Vault Vision) stay separate.
