# L1 LANE STATE — 2026-12-22 (post-unified-final-protocol ramp-up)

> SUPERSEDED REPORTING RULES: all earlier 15-minute status/spam rules in this file's history are void. Reporting = completed version review, urgent decision, or urgent blocker only (per GOVERNING_FINAL_OPERATING_CONTRACT.md §C and L1_STANDING_ORDER_UNIFIED_2026-12-22.md).

## Active protocol set (single authoritative)
`/Users/srujansai/Desktop/VS R&D CP/00_governance/CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/`
— installed 2026-12-22 from `~/Downloads/VINAY_VAULT_UNIFIED_FINAL_PROTOCOLS_2026-12-22/`, hashes byte-exact.
Retired set archived: `00_governance/ARCHIVE/PROTOCOLS_2026-12-21_RETIRED_2026-12-22/`.

## Priority lanes — Theme A / Theme B (Vinay's end-to-end completion demand)

| Lane | Role | Agent ID | Provider | State |
|---|---|---|---|---|
| THEME-A (Contract OCR) | L1-A product owner (r4) | `abacd93a-7d77-4b77-a078-7bd0a78957ae` | antigravity/gemini-4-neon (full-access) | RUNNING — respawned 23 Dec 00:02 IST; L0-A r2 `09bc311b-b5b6-4953-b85b-b17efc30010f` running TA-V1.3 in ZEE |
| THEME-B (Video RAG) | L1-B product owner (r4) | `88047fab-d0ef-4c29-9da8-49c736d90006` | antigravity/gemini-4-neon (full-access) | RUNNING — respawned 23 Dec 00:02 IST; L0-B r4 `51464616-e5b6-46a2-b891-9a3a21afd230` running TB-V1.2 in ZEE |

Superseded/closed L1/L0 sessions (do not message): L1-A r1 `139eff86-7f88-4cd0-b93b-0675b94e95f1`, L1-B r1 `868cabb0-50ac-403b-ba23-d3a86af89698`, L1-A r3 `254e5543-85d0-4001-b985-1d7274cc335d`, L1-B r3 `a7356d1c-053e-4b42-989d-6a262fc66c0c`, L0-A r1 `ce8cef3c-e163-4934-947a-740b1b487134`, L0-A r1 W1 `899ac1de-e1aa-4eba-ba62-8c1196ed3ac6`, L0-B r1 `724137ad-b804-4695-ba2d-34b73fc73587`, L0-B r3 `299cc668-09ea-4c3c-bed8-dd0563f7227b`.

Route truth (22 Dec 18:31 UTC = 23 Dec 00:02 IST): only `antigravity/gemini-4-neon` verified live for agents. FreeLLMAPI google key 429 quota-exceeded 18:31Z; qwen3.8-27b 400; nvidia-nim hang; copilot monthly quota; claude test hung; glm-acp no key; minimax exhausted; zai-coding-plan until 03:35 IST.

L0s are spawned by the L1s inside `/Users/srujansai/Desktop/ZEE` per the version cycle. Workers report only to L0.

## Other lanes (not the current max priority)
- MED / MediaCell lanes: previous bosses errored (provider timeouts). Respawn only after Theme A/B are stable, or on explicit owner instruction.
- MiniMax (minimax-code) is quota-exhausted account-wide — do not route to it.

## Dead/retired agents this date (do not reuse)
5c897808 (TA r1), 23043928 (TB r1), 001a41a4 (MED r1), e77a1796 (MC r1), 4136a25a (TA r2), 08c04c45 (TB r2), 7d4631d3 (MED r2), 1929c48e (MC r2).

## Self-healing
Watchdog schedule `31f1c2d9` (15-min): target updated 23 Dec 00:32 IST to antigravity/gemini-4-neon full-access with r4 L1 IDs and antigravity-only route truth. Its only job is to detect errored/idle lane agents and nudge them back per §6 of the standing order. It must not generate status reports.
