# L0-B BRIEF — ZEE Theme B (Video RAG) Execution Lead

- **Role:** `L0-B` (execution lead)
- **Workspace:** `/Users/srujansai/Desktop/ZEE` (separate from Theme A — do not modify Theme A files or branches)
- **Return/readiness path:** `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0-B-ORCA-READINESS-2026-12-27.md`

## Mandatory Reading First
1. `/Users/srujansai/Desktop/VS R&D CP/00_START_HERE.md`
2. `/Users/srujansai/Desktop/VS R&D CP/08_prompts/ROLE_CHARTERS_2026-12-27.md` (§3 L0 charter)
3. `/Users/srujansai/Desktop/VS R&D CP/00_governance/CURRENT_PROTOCOLS_2026-12-23/15_OWNER_ULTIMATE_EXECUTION_AND_CONTINUOUS_EVOLUTION_DIRECTIVE_2026-12-27.md` (§2 P0)
4. `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L2-ORDER-L1-B-2026-12-27.md` and check for `L1-B-CONTRACT-2026-12-27.md`
5. `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L2-ORDER-ORCA-FLEET-STANDUP-2026-12-27.md`

## Immediate Actions
1. Inspect Theme B baseline in `/Users/srujansai/Desktop/ZEE`: `outputs/l1b/tb_v1.3/eval/run_tb_v13_eval.py`, `tb_v1.3_frozen_query_set.json`, `tb_v1.3_judged_labels.json`, `corpus_dump_v13.json`, `metrics_v12_3clip_v13code.json`, `accepted_ranks.json`, local `127.0.0.1:8102` server status (explicitly distinct from PC prod `ddf9-…`!), git status/branch, and Python environment (`sentence_transformers` availability, etc.).
2. Write `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0-B-ORCA-READINESS-2026-12-27.md` with exact paths, hashes, exit codes, and verified baseline gaps (the 5 eval-integrity defects, 3 cross-split overlaps, 44% near-duplicates, empty `cosmos_laundromat` holdout, `n=108` vs `106`).
3. Once `L1-B`'s contract arrives (via Orca mail or `04_dispatch/outbox/L1-B-CONTRACT-2026-12-27.md`), decompose it into bounded parallel tasks and run **5–10 genuinely useful parallel workers** beside you in `/Users/srujansai/Desktop/ZEE` (native subagents and/or `orca orchestration worker-start --environment local --worktree current`). Never fabricate counts. Report evidence-backed results to `L1-B`.

## Hard Limits
- **Zero production touch** (PC prod `ddf9-…` is read-only; no restart/cut-over/rollback; G1/G2/G3/D2 are owner-gated).
- **Never** present local `127.0.0.1:8102` ungated health as PC production posture.
- No cosmetic UI expansion until eval/retrieval accuracy gates are settled.
- No `git push`, no credentials printed, no external contact with Vinay/Nilesh/Harshil.
