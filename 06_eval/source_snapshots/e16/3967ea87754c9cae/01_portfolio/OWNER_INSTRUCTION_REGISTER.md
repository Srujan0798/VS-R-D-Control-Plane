# OWNER INSTRUCTION REGISTER — complete, deduplicated

**CONSTITUTION (read first, above everything else):** `00_governance/VIGILANTE_V_VS_RDCP_FOUNDATIONAL_PROTOCOL.md` (permanent owner-intent operating constitution, owner-supplied 15 Dec) + `00_governance/FOUNDATIONAL_OWNER_INTENT_APPENDIX.md` (merged supplement: owner's first-person intent, refined control-plane spec, Maya/M.U.N.I. exclusion boundary). The categories below are its operational index.

Built 2026-12-15 by VS-L2-ORCHESTRATOR from the full re-stimulation the owner ordered: raw.md Part I (O-0001…O-0568, first entries 17 Nov 2026), raw_refined.md (all 802 lines), STANDING_ORDERS 1–161, the 15 Dec LIVE OWNER INPUT blocks, all owner-directive source files 2026-12-11 → 2026-12-15, and the VIGILANTE V protocol package (event `2026-12-15_owner_vigilante_v_protocol_001`).

Purpose: everything Srujan has instructed, normalized once, with where it is codified and how it is automated — so no agent ever needs him to re-explain it. Repetition in raw.md was never new intent; it is emphasis. Where emphasis was repeated "eons of times" (his words), that instruction is marked ALWAYS-ON.

## 1. Hierarchy and autonomy — ALWAYS-ON
- **Chain of command:** owner → L2 → L1 bosses → L0 leads → workers. Only the boss may message L2; only L1s message L2; only L0/workers message their L1/L0. L2 must not be disturbed with routine status. (SO 150, 152)
- **Population:** four cells (ZEE Theme A, ZEE Theme B, Medical, mediaCell), each 1 L1 + 1 L0 + 3–4+ workers; 21+ total agents running continuously, preferred 25. Running means active evidence, not a session row. (SO 153, 158, 156)
- **Every level self-evolves:** L1 and L0 continuously re-read raw/calls/chats, derive the next whole work package themselves, iterate workers to "peak, ultimate" completion, handle their own model failover; L2 monitors L1 only and revives failed L1s. (SO 154, 155, 160)
- **Completion is a whole-chain verdict** — report to L2 only on whole verified completion or a genuine owner-level blocker. (SO 152)

## 2. Sources — ALWAYS-ON
- **Everything gets ingested:** every call → transcript → normalized event; every WhatsApp chat; every meeting recording; every ZIP; owner moves files from Downloads into governed storage with hash/manifest. Nothing stays "in Downloads" where he can't see it. (SO 145; source-chain audit)
- **Read from the literal start, in full, one by one** — not summaries. Re-stimulate all prior inputs before acting. (raw.md O-0003 onward; 15 Dec directive)
- **Machine-verified chain:** every source → transcript → event → raw link must be checkable. `scripts/audit_source_chain.py` + `02_memory/sources/SOURCE_CHAIN_INDEX.md` (0 gaps as of 15 Dec).

## 3. Memory — ALWAYS-ON
- **raw.md is verbatim and append-only.** Every owner message preserved exactly, no dedup, agent text never presented as his. raw_refined.md is the index; standing orders are the codified rules. (raw.md header; SO 154)
- **Continuously update and use them** — an agent that has not read raw before acting is defective. (15 Dec directive, repeated)

## 4. Counterparty communication (Vinay / Nilesh)
- **No internal vocabulary** (Hack7, L1/L0, V4, control plane, Theme A/B) in anything meant for them. (SO 161; 15 Dec owner messages)
- **Drafts only for actual pending incoming messages** — never pre-drafted. Nilesh = short engineer-to-engineer; Vinay = plain owner-to-CEO, honest numbers. Read `01_portfolio/RELATIONSHIP_EXPECTATIONS.md` before drafting. No agent ever contacts either. (SO 146, 161)

## 5. Execution quality — ALWAYS-ON
- **Real, reproducible artifacts, not AI slop.** Every claim needs a command whose output reproduces it. Metric corrections are append-only with evidence. (SO 149; verification rules)
- **Not traditional-only:** new variants, new techniques, more research than others, Hack7 integrated across projects (South core is the source; other cells adopt the verified generic core while preserving their harnesses). Owner: "not just ai slop but beyond everyone". (12-15 Hack7 directive)
- **Work continuously overnight / while owner is away** — do not stop at plans, do not idle, use subagents to max potential. Model exhaustion at any level is never an excuse; failover belongs inside each level. (SO 144, 151)

## 6. Commercial orientation — ALWAYS-ON
- **Everything must become executable/economic** — from technical work to something sellable/profitable; L1 owns this conversion using calls/chats/meetings as the source. (SO 154; 12 Dec calls)
- **`01_portfolio/COMMERCIAL_EVOLUTION_MAP.md` is the binding money map** — five ranked paths (ZEE first, Second Brain proposal, RAG-RL bank demo, mediaCell data selling, VaultVision license-safe OCR), Vinay's conversion rules, owner-side owed items, and the requirement that every cell's work package names the path it serves. Work that serves no path gets cut.
- **Client-facing:** framework-level only, senior-ready material, honest numbers (see RELATIONSHIP_EXPECTATIONS). P05 proposal folder stays unsent until the owner approves its quality.

## 7. Hard limits — never overridden
- G-PHI closed: no patient data to hosted providers, no patient content in this control plane. No agent→Vinay/Nilesh/ZEE contact. No `rm`, no `git push`, no external sends, no production deployment, payments or access-policy changes without explicit owner approval. Nilesh's GPU processes untouched.

## Automation state (what runs without the owner pinning)
| duty | mechanism | status 15 Dec |
|---|---|---|
| source-chain integrity | `scripts/audit_source_chain.py` → SOURCE_CHAIN_INDEX.md | verified 0 gaps |
| agent registry truth | `scripts/refresh_agent_runtime_registry.py` → AGENT_RUNTIME_REGISTRY.json | live counts, label fix applied |
| L1 revival | L2 sends recovery prompts to closed/error L1s | done manually 15 Dec; scheduled now |
| L2 self-evolution | Paseo schedule `L2-AUTO-EVOLVE` (every 2h) | created 15 Dec (replaces 13 paused legacy schedules) |
| raw/refined/state updates | L2 on every owner turn + each scheduled run | active |
| counterparty drafting | pending-message rule + RELATIONSHIP_EXPECTATIONS profile | active (Nilesh draft ready) |

Legacy note: 13 older schedules (hourly monitors, per-lane 6h reports, staggered MiniMax L1 bosses) are all **paused** after repeated failures (SO 155). They are history, not automation. The single active L2-AUTO-EVOLVE schedule is the live replacement; per-cell autonomy lives in the persistent L1 agents themselves, not in cron spam.
