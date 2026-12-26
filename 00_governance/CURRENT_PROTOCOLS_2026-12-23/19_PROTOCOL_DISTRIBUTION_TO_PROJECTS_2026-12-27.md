# Protocol Distribution to Project Folders — 2026-12-27

**Issued by:** VS-L2-ORCHESTRATOR (L2)
**Time:** 2026-12-27 01:32 IST
**Trigger:** Direct owner instruction — move the new protocols from Downloads into the relevant project folders.
**Canonical source (authoritative, unchanged):** `00_governance/CURRENT_PROTOCOLS_2026-12-23/`

## 1. Downloads disposition

| Downloads item | Action | Evidence |
|---|---|---|
| `00_OWNER_ULTIMATE_EXECUTION_AND_CONTINUOUS_EVOLUTION_DIRECTIVE_2026-12-27.md` | **Moved** into the ingest vault as the preserved raw original: `02_memory/sources/protocol_pack_ingest_2026-12-27/VINAY_VAULT_ULTIMATE_EXECUTION_UPDATE_2026-12-27/` | SHA-256 `b1745962b422fa7624bedf8581af42b86cb89f11c6cd64e336a5029d3ee26f7e` — identical before and after the move; same hash as canonical `15_…` |
| `VINAY_VAULT_PROTOCOLS_UPDATED_MED_RX_PII_ERASURE_CONCERN_2026-12-25.zip` | Already ingested; left in Downloads | `59534dbfc380c155f287093f6a8e4b43cce693d3b26990dedb8bdf477fefb7b2` matches vault original |
| `original contracts-20261225T110210Z-1-001.zip` | Already ingested; left in Downloads | `40cd88177ea3b771d2c8d847fcc93e380105d0d9b5b9b19717ae4ff1c3672d54` matches vault original |
| `master data rights.xlsx` | Already ingested; left in Downloads | `f5f01ee2eaba21c10d0c412cde5c84ea1db8cd5e0b5618e00e94017c676c966f` matches vault original |
| `Vinay Gahlot(00917976828201)_20261225160544.mp3` | Already ingested; left in Downloads | `994d71669899c9dafb7f0e90917631ec39f3da1f0bf72e18c21e9ac8cd7e7ed4` matches vault original |

**Nothing new remained in Downloads.** The distribution gap was that the 25/27 Dec protocol set existed only in the control plane and had never reached the project folders.

## 2. What was distributed (19 files, 4 projects)

All copies verified byte-identical to canonical by SHA-256 after copy. Each drop folder carries its own `MANIFEST.sha256` and `ROUTING_RECEIPT_2026-12-27.md`.

| Project folder | Drop path | Files | Protocols delivered |
|---|---|---|---|
| ZEE (Theme A P1 + Theme B P0) | `ZEE/_inbox_from_L2/2026-12-27_PROTOCOL_DROP/` | 7 | `15_`, `10_`, `11_`, `12_`, `13_`, `09_` + stakeholder source `TESTER_GUIDE.md` (`ed8e37d9…`) |
| Med Dataset (MED-RX-05 P2) | `Med Dataset/_inbox_from_L2/2026-12-27_PROTOCOL_DROP/` | 6 | `15_`, `16_`, `14_`, `17_`, `10_`, `11_` |
| Media Second Brain (P05) | `Media Second Brain/_inbox_from_L2/2026-12-27_PROTOCOL_DROP/` | 2 | `15_`, `11_` |
| mediaCell (P04) | `mediaCell/_inbox_from_L2/2026-12-27_PROTOCOL_DROP/` | 4 | `09_`, `10_`, `11_`, `12_` |

Routing basis: `15_…2026-12-27` §2 names three active product lanes — Theme B (P0), Theme A (P1), MED-RX-05 (P2). P05 and MediaCell are not named; they received only the all-L1 source-read obligation (`11_`) plus the texts that explicitly reference them, each with a scope note stating that the drop does **not** change priority or reopen a gate.

## 3. Deliberately not distributed

| Lane / file | Reason |
|---|---|
| `South` (Vault Vision) | **HOLD** — no swarm, no drops. Untouched and verified untouched. |
| `RAGRL` (RAG-RL) | **HOLD** — no swarm, no drops. Untouched and verified untouched. |
| `16_`, `14_`, `17_` to ZEE | MED-RX-05-only protocols; `15_` §2 states this is a distinct medical lane, not ZEE Contract OCR. |
| `13_`, `09_` to Med Dataset | Stakeholder/limits texts scoped to ZEE lanes. |
| `VINAY_TEST_GUIDE.md` to ZEE | Already present byte-identical at `ZEE/outputs/l1b/tb_v1.2/release/tester_pack/VINAY_TEST_GUIDE.md` (`eba34b7d…`). |

## 4. Authority and limits

- This is a **source/protocol delivery only**. It is not a dispatch, not an approval, not a cut-over or deployment authorization, not a gate change, and not evidence that any L1, L0 or worker has executed.
- L1 owns product outcome, contract and acceptance. L0 owns execution, worker routing, model/token allocation, tests and deployment. L2 does not route models or command worker counts.
- **G-PHI:** no prescription images, OCR output, clinical content, or `MEDICAL_REVIEW_FINAL/` material was opened or copied. The MED drop is protocol text only.
- No external contact with Vinay, Nilesh or Harshil. No `git push`. No production change, restart, cut-over or rollback.
- Copies are convenience copies; the canonical control-plane files remain authoritative.
