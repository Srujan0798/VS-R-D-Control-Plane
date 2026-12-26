# LIVE AGENT RUNTIME DASHBOARD (V6 visible-execution board)

Generated: `2026-12-19T01:23:50.987361+05:30`
Source: `paseo agent ls --json` — actual runtime, not a static assignment claim.

**Running: 14** | L2 2 | L1 5 | L0 1 | workers 6 | error/history 8

## Active cell checks

| Project | Active L1 | Active L0 | Active workers | Minimum (1+1+3) | Preferred (1+1+4) |
|---|---:|---:|---:|---|---|
| zee_theme_a | 0 | 0 | 0 | GAP | GAP |
| zee_theme_b | 1 | 0 | 0 | GAP | GAP |
| medical_dataset | 3 | 0 | 0 | GAP | GAP |
| mediacell | 0 | 0 | 0 | GAP | GAP |

## Running agents

| Agent | Project | Level | Model | Current task | Supervisor | Last activity |
|---|---|---|---|---|---|---|
| `6fad71ba` TA-L0-R2 failover lead | control_plane | l0 | `opencode/google/gemini-3.5-flash-lite` | TA-L0-R2 failover lead | `418daf49` | 2026-12-18T18:15:10.660Z |
| `313395ca` VS-SECOND-BRAIN-L1-FINAL-INTEGRATION | control_plane | l1 | `opencode/nvidia/moonshotai/kimi-k3.1-pro` | L2-SECOND-BRAIN-2026-12-18-1423 | `2a3aa31c` | 2026-12-18T19:53:41.424Z |
| `2a3aa31c` VS-L2-ORCHESTRATOR | control_plane | l2 | `opencode/nvidia/moonshotai/kimi-k3.1-pro` | VS-L2-ORCHESTRATOR | `None` | 2026-12-18T19:53:38.689Z |
| `a4521633` You are VS-L2-ORCHESTRATOR in /Users/srujansai/Desktop/VS R& | control_plane | l2 | `nvidia-nim/nvidia/minimaxai/minimax-m3.1-flash` | You are VS-L2-ORCHESTRATOR in /Users/srujansai/Desktop/VS R& | `None` | 2026-12-18T19:53:50.953Z |
| `e2da1ca4` SB-W5 Independent Review | control_plane | worker | `opencode/zai/glm-4.5-flash` | SB-W5 Independent Review | `c8834f7c` | 2026-12-18T19:51:52.951Z |
| `bf41318e` TA-W4B-R3 evaluator fix | control_plane | worker | `opencode/pplx-orch-a/perplexity/glm-5.3-flash` | TA-W4B-R3 evaluator fix | `418daf49` | 2026-12-18T19:41:13.060Z |
| `87ecc8d7` TA-W5A2-R3 scanned provenance | control_plane | worker | `opencode/pplx-orch-a/perplexity/glm-5.3-flash` | TA-W5A2-R3 scanned provenance | `418daf49` | 2026-12-18T19:40:11.458Z |
| `b651044d` W-F3 weights | control_plane | worker | `opencode/google/gemini-3.5-flash-lite` | W-F3 weights | `1e91e3c2` | 2026-12-18T19:40:06.241Z |
| `5f4896f2` W-IND labels | control_plane | worker | `opencode/google/gemini-3.6-flash` | W-IND labels | `1e91e3c2` | 2026-12-18T19:41:09.345Z |
| `b9b1ea93` W-SSH preflight (repl) | control_plane | worker | `opencode/google/gemini-3.5-flash-lite` | W-SSH preflight (repl) | `1e91e3c2` | 2026-12-18T19:41:11.502Z |
| `a545bce5` VS-MEDICAL-AUDIO-L1 — variant completion | medical_dataset | l1 | `opencode/nvidia/nvidia/nemotron-3-ultra-550b-a55b` | L2-MEDICAL-AUDIO-2026-12-18-1423 | `2a3aa31c` | 2026-12-18T19:53:49.523Z |
| `9f684fb8` VS-MEDICAL-CELL-L1 — dataset product completion | medical_dataset | l1 | `opencode/nvidia/z-ai/glm-5.3-flash` | L2-MEDICAL-CELL-2026-12-18-1423 | `2a3aa31c` | 2026-12-18T19:53:33.740Z |
| `036e0754` VS-MEDICAL-RX-L1 — local-only review iteration | medical_dataset | l1 | `opencode/nvidia/minimaxai/minimax-m3.1-flash` | L2-MEDICAL-RX-2026-12-18-1423 | `2a3aa31c` | 2026-12-18T19:53:20.127Z |
| `9fc31aaa` VS-THEME-B-L1-EXECUTION-ONLY — F3 SSH labels | zee_theme_b | l1 | `opencode/pplx-orch-a/perplexity/glm-5.3-flash` | L2-THEME-B-FOLLOWUP-2026-12-18-2140 | `2a3aa31c` | 2026-12-18T19:41:24.045Z |

## Evidence boundary

Running status comes from Paseo. `last_checkpoint` is null unless the agent explicitly supplies one. `workspace_cwd` is an execution location, not proof of an output artifact. Project deliverables require separate file/test verification.
