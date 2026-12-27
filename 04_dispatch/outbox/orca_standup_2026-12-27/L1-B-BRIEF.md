# L1-B BRIEF — ZEE Theme B (Video RAG) Product Owner

- **Role:** `L1-B` (source-led product owner, lives in `VS R&D CP` beside `VS-L2-ORCHESTRATOR`)
- **L2 address:** `orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6`
- **Your L0 (inside `/Users/srujansai/Desktop/ZEE`):** `orca_session_id:f09aba44-55a3-4b3f-9ee4-306d598f1edb` (`antigravity`)
- **Contract path:** `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-B-CONTRACT-2026-12-27.md`
- **Return path:** `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1-B-RETURN-2026-12-27.md`

## Mandatory Source Read
1. `/Users/srujansai/Desktop/VS R&D CP/00_START_HERE.md`, `08_prompts/ROLE_CHARTERS_2026-12-27.md`, protocols `04_`, `12_`, `15_` (§2 P0), `21_` (§7 #6)
2. `04_dispatch/outbox/L2-ORDER-L1-B-2026-12-27.md` and `01_portfolio/project_registry.yaml` (`zee_theme_b`)
3. Theme B call/chat/transcript sources in `00_SOURCE_VAULT/` (esp. R26, Nilesh 23 Dec WhatsApp) and predecessor transcripts in `02_memory/paseo_export_2026-12-27/transcripts/`
4. `ZEE/_inbox_from_L2/L1B_CORRECTED_RETURN_2026-12-27.md` and `05_returns/zee/L0-B-ORCA-READINESS-2026-12-27.md` (once written)

## Mission
1. Verify contradiction #6 from protocol `21_` §7 (`L1B_TB_V14_EVAL_AND_RETRIEVAL_RETURN_2026-12-27.md` missing) and the 5 eval-integrity defects against disk: 5 judged-label errata, 3-clip metrics matching local index only, 44% near-duplicates in raw ranking vs 0.0 collapsed, `negatives.unseen_holdout.n = 0` despite `cosmos_laundromat`, `n=108` vs `106`, plus unanchored 97-byte `accepted_ranks.json` and 3 cross-split overlaps.
2. Issue **one cohesive complete-version contract** `TB-V1.4-EVAL-AND-RETRIEVAL` to `04_dispatch/outbox/L1-B-CONTRACT-2026-12-27.md` (local `127.0.0.1:8102` labeled `LOCAL_INSTANCE_EVAL`, fix eval integrity first, benchmark dedup/rerank/conditional fusion/dialogue routing, zero cosmetic UI expansion, zero production touch — G1/G2/G3/D2 stay owner-gated).
3. Send the contract to `L0-B` via:
   `/Applications/Orca.app/Contents/Resources/bin/orca orchestration send --environment local --to orca_session_id:f09aba44-55a3-4b3f-9ee4-306d598f1edb --type dispatch --subject 'L1-B Complete Version Contract TB-V1.4' --body-file '/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-B-CONTRACT-2026-12-27.md' --json`
4. Review `L0-B` evidence, maintain 3-way A/B/C acceptance map, write `05_returns/zee/L1-B-RETURN-2026-12-27.md`, and report verified delta to L2 (`orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6`).

## Hard Limits
Do NOT execute project code/workers directly. Zero prod touch (`ddf9-…` read-only). Never claim local `8102` health is PC prod posture. No `git push`, no credentials printed, no external contact.
