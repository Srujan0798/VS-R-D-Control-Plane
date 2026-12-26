# L1 Theme A — Span Next Return — 2026-12-18

**Status: PARTIAL**
Generated (IST): 2026-12-18 01:47. Deadline referenced: 10:00 IST 18 Dec 2026 — returned well ahead of deadline.
Executed by: Theme A L1 (this session). No agents created, no messages sent.

## What was done

1. Read the L0 provenance recheck return (`L0_THEME_A_PROVENANCE_RECHECK_2026-12-17.md`).
2. Checked for `FAIL6_CLASSIFICATION.json` at the specified path — **not present**; the 6-FAIL classification has not yet been produced by any lane.
3. Re-verified counts from the batch files themselves (read-only): **PASS 95 / FAIL 6 / UNVERIFIED_SCANNED_IMAGE 30 = 131** FOUND rows. All 6 FAILs are `source_class: direct`, located in batch_001 (1), batch_002 (3), batch_003 (1), batch_004 (1).
4. All 6 batch files re-hashed — byte-identical to the hashes recorded in the L0 return. Nothing in the recheck tree was modified.
5. Wrote the next L0 protocol dispatch (below). It specifies a new method — classify the 6 strict-containment FAILs into a closed class set, hold the 30 scanned rows at `UNVERIFIED_SCANNED_IMAGE` pending an owner-specified local image check that is not a new OCR engine — and is not a copy of the 2026-12-17 recheck result.

## Counts (verified from files, not restated from memory)

| Item | Count | Source |
|---|---|---|
| Strict-containment FAILs to classify (Lane 1) | 6 | batch_001–006, `result: FAIL` |
| Scanned FOUND rows on hold (Lane 2) | 30 | batch_001–006, `result: UNVERIFIED_SCANNED_IMAGE` |
| PASS rows (untouched by the next protocol) | 95 | batch_001–006, `result: PASS` |
| Total FOUND rows rechecked 2026-12-17 | 131 | sum |
| Non-FOUND rows (untouched) | 37 | L0 acceptance inputs |
| FOUND coverage metric | 131/168 | separate — see below |
| Scanned semantic grade | 42/42 | separate metric; **not merged** with 131/168; unchanged |
| Labels | NEW_CORRECT 4, CONFLICT_W2 8, UNRESOLVED 0 | unchanged, frozen |

## Paths

**Dispatched (new):**
- `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L0-THEME-A-SPAN-NEXT-2026-12-18.md`

**Inputs (read-only):**
- `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0_THEME_A_PROVENANCE_RECHECK_2026-12-17.md`
- `/Users/srujansai/Desktop/ZEE/outputs/theme_a_provenance_recheck_2026-12-17/` — `batch_001.json` … `batch_006.json`, `recheck_summary.json`
- `/Users/srujansai/Desktop/ZEE/outputs/theme_a_provenance_recheck_2026-12-17/FAIL6_CLASSIFICATION.json` — **checked, absent**; this is the output path the dispatch assigns to the next L0 run.

**Not touched (verified or instructed):** batch files, `recheck_summary.json`, `accuracy_metrics_current.json`, `POST_FREEZE_12_ADJUDICATION.md`, `handoff_nilesh_2026-12-17/` (zip already sent by owner — not rebuilt).

## Hashes (sha256)

| File | sha256 |
|---|---|
| `04_dispatch/outbox/L0-THEME-A-SPAN-NEXT-2026-12-18.md` (dispatched) | `f17a86240e02a3600045f1fa21a397549a9ff8cd1e51c33e541475e6cea789ff` |
| `05_returns/zee/L0_THEME_A_PROVENANCE_RECHECK_2026-12-17.md` (input) | `d7557c38a6c3b4e001519aaaf1c226f5380654f1f002920d71725cc66c8e0618` |
| `outputs/theme_a_provenance_recheck_2026-12-17/batch_001.json` | `a41cead1818ac0ccf160a1b65d58ddec296bfc99637ff04e80b2567fba178d41` |
| `outputs/theme_a_provenance_recheck_2026-12-17/batch_002.json` | `315faf3d97733fd17c6d2f14cae1b7b734ce6ebf53ae3b56cd85ecbec7e73275` |
| `outputs/theme_a_provenance_recheck_2026-12-17/batch_003.json` | `50439e221851be67a84a31b284ed6062876544c77a7486886521648c647aa7b0` |
| `outputs/theme_a_provenance_recheck_2026-12-17/batch_004.json` | `2d09b0949e1909c020524e728fabc3adc93b7db815fe3f7bcbb24a2aa5518808` |
| `outputs/theme_a_provenance_recheck_2026-12-17/batch_005.json` | `686f5427515e3f16aaf9a8342a5292b4146cd7f1b4ad80a0494c0849fdd49923` |
| `outputs/theme_a_provenance_recheck_2026-12-17/batch_006.json` | `a3aaed14f11726994869c172a892d155e561556d1871c136ecad87efbef28feb` |
| `outputs/theme_a_provenance_recheck_2026-12-17/recheck_summary.json` | `caae491ac1d5fa784fbd82c5f2106f0e961caf96b273bf8c4df40e0808f0540d` |

## Why PARTIAL

- The next L0 protocol is dispatched, but not yet executed: 6/6 FAIL classes and the `FAIL6_CLASSIFICATION.json` artifact do not exist yet.
- The 30 scanned rows remain `UNVERIFIED_SCANNED_IMAGE` by design until the owner specifies a local image check that is not a new OCR engine.
- L2 adjudication of the 6 FAILs remains open. No new accuracy or semantic score is claimed; 42/42 stays separate from 131/168.

## Constraints honored

- Nilesh zip not rebuilt; 131-row provenance recheck not rerun; no OCR run.
- No edits to batch files, `accuracy_metrics_current.json`, or `POST_FREEZE_12_ADJUDICATION.md`; labels unchanged (4 / 8 / 0).
- No clause or stored-value text was copied into the dispatch or this return; identifiers (slot ids, page numbers, hashes) only.
- No agents created; no messages sent; no new OCR engine; Theme B not started; `NEXT_HYPOTHESIS.txt` not opened.
