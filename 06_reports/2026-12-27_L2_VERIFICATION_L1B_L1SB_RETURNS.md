# L2 Verification — L1-B and L1-SB Returns · 2026-12-27

**Verifier:** VS-L2-ORCHESTRATOR (L2) · **Time:** 2026-12-27 02:0x IST
**Returns verified:** L1-B `1e8cc17e` (Theme B) and L1-SB `e0aedde9` (P05), both received 2026-12-27 01:41–01:42 IST
**Method:** read-only disk inspection and read-only re-execution of two existing verification scripts. L2 ran **no** project build, eval pipeline, deploy, cut-over, restart or rollback; dispatched no workers; routed no models; printed no credentials.

---

## 1. L1-B (Theme B) — verification

| L1-B claim | Verdict | L2 evidence |
|---|---|---|
| Artifact `ZEE/_inbox_from_L2/L1B_ACK_AND_PRIORITY_RECONCILIATION_2026-12-27.md`, 13,136 B, sha `6e491356…` | **CONFIRMED** | File present; sha256 `6e49135645695e18b3f497e4e6f8daa6bc3d3edf82b840bf4fbfa730427dfb12` — exact match |
| Video Hit@5 = 1.0, MRR@5 = 0.9429; timestamp Hit@5 = 0.7857, MRR@5 = 0.6667 | **CONFIRMED (arithmetic)** | L2 re-ran `python3 literal_metrics.py accepted_ranks.json` in `video_finder/next_stage/evaluator/`: video `hit_at_5 1.0`, `mrr_at_5 0.9428571428571428`; timestamp `hit_at_5 0.7857142857142857`, `mrr_at_5 0.6666666666666667` — identical to `regression_output.json` |
| 14th test blocked on missing `sentence_transformers` | **CONFIRMED** | `ModuleNotFoundError: No module named 'sentence_transformers'` |
| Priority conflict reported, not resolved; no new Theme B feature/UI work taken | **CONFIRMED** | Return states it explicitly; L2 issued no authorization |
| **`run_tb_v13_eval.py` "does not exist on disk — no script to run. NOT_MEASURABLE"** | **FALSE — CORRECTED** | It exists: `ZEE/outputs/l1b/tb_v1.3/eval/run_tb_v13_eval.py`, **28,829 B, dated 2026-12-23 19:46**. Docstring: runs the TB-V1.2 regression suite (n=108) or the fresh TB-V1.3 frozen suite (n=80) against any base URL, evaluating both `collapse=true` and `collapse=false`, separating standard from verifier-band latency, emitting JSON + Markdown. Sibling inputs present: `tb_v1.3_frozen_query_set.json` (34,606 B) + `.sha256`, `tb_v1.3_judged_labels.json` (25,666 B) + `.sha256`, `corpus_dump_v13.json`, plus an existing partial run `metrics_v12_3clip_v13code.json` (2026-12-23 19:55) and `raw_v12_3clip_v13code.json` (3,248,626 B). Required args: `--base-url --queries --labels --out-raw --out-metrics-json --out-metrics-md`, optional `--access-key-file --sealed-raw --sleep-ms --suite-name`. **A5/A8 is unrun, not unmeasurable.** |
| Local uptime 486,166.2 s "disagrees with L2's 279,246.1" | **RESOLVED — not a discrepancy** | Two distinct instances. Local Mac: `127.0.0.1:8102`, run_id `macs-MacBook-Pro-2-8102-20261221T050507Z-10105`, version `theme-b-hosting/1.1 (2026-12-21)`, pid 10105, **bound to 127.0.0.1 only**, `/api/health` **200 ungated**, uptime 486,494.0 at 01:43 IST. PC production tunnel: `/api/health` **401 gated**, uptime 281,009.0 at 02:00:31 IST. L2 probes the PC tunnel as production. L1-B was right to flag rather than settle it. |

### Material provenance gap L2 found in the 14-query metrics

`accepted_ranks.json` is **97 bytes of literal precomputed ranks**:
`{"video_ranks":[1,5,1,1,1,1,1,1,1,1,1,1,1,1],"timestamp_ranks":[7,null,1,1,1,1,2,1,3,1,1,7,2,1]}`

`literal_metrics.py` is pure arithmetic over those arrays — it performs **no retrieval**. Therefore "Hit@5 = 1.0" is a recomputation of stored ranks dated 2026-12-15, **not** a live retrieval result, and the file carries no query IDs, no video IDs, no index SHA and no run ID. The numbers are arithmetically correct and internally consistent (video Hit@1 = 13/14 = 0.9286, matching Nilesh's 15/12 statement that the correct video "came first 13 times"; timestamp contains one `null` miss and two rank-7 results, giving Hit@5 = 11/14 and Hit@10 = 13/14). But they cannot currently be traced to a specific index build or query set.

Open reconciliation: the 23 Dec WhatsApp describes `VINAY_TEST_GUIDE.md` as covering **12** verified queries, while `accepted_ranks.json` carries **14**.

**Correction issued** to L1-B as bounded request `81b46d73-052b-4c3b-98ba-63ae5c93d6bb` (accepted, turn started). It asks for corrected A5/A8 status, the provenance of the stored ranks, the 12-vs-14 reconciliation, and the standing of the 3-clip partial run — while keeping the no-new-feature constraint and forbidding L1 from running the harness or handling any access key.

---

## 2. L1-SB (P05) — verification

| L1-SB claim | Verdict | L2 evidence |
|---|---|---|
| Artifact `05_returns/p05_media_second_brain/P05_L2_RETURN_2026-12-27.md`, 12,094 B, sha `429e6a19…` | **CONFIRMED** | File present; sha256 `429e6a19f9d428fd6a403d3e53f556895604ee9906c505279ca37eff2b4961d9` — exact match |
| **`VERIFIER_V2.VERIFY.py` now exits 0 with 13/13 CLEAN PASS, 0 warnings OPEN — L2's "exit 1, 6 passed, 7 warnings" was stale** | **CONFIRMED — L2's canon claim was WRONG** | L2 ran the verifier (side-effect scan found no write/network operations): `Checks passed: 13 / Warnings OPEN: 0 / VERIFIER RESULT: 13 checks passed, 0 warnings — CLEAN PASS`, `EXIT=0`. Verifier file dated **2026-12-25 10:42**, i.e. after the 24 Dec §0f snapshot L2 had quoted |
| Canonicalizers exist for D5/D4 | **CONFIRMED (existence)** | `06_IMPLEMENTATION/integration_checks/d5_canonicalize.py`, `d4_canonicalize.py`, plus `test_records_against_schema.py`, `test_negative_additional_properties.py`, `INTEGRATION_CONFORMANCE_REPORT.md` |
| Raw records fail 0/16 D5 and 0/23 D4 at root `$`; canonicalized adapters pass 16/16 and 23/23; gap is a missing canonicalization bridge | **NOT INDEPENDENTLY VERIFIED** | L2 confirmed the files exist but did **not** run the project schema tests. Reported as L1-SB evidence, not L2-verified fact |
| Ledger is 190 lines, complete through Part 5 | **CONSISTENT WITH CANON** | Matches the 00:15 IST delta (190 lines, 18,875 B, `506e7e17…`) |
| `C17` absent; `C18` is Vinay+Srujan 12 Dec; R016/R017 withdrawn, R020–R028 NOT MEASURED | **CONSISTENT WITH CANON** | Identical to the 00:15 IST delta |
| `L0-SB` `85760a12` is closed (not archived); no workers dispatched | **NOT VERIFIED BY L2 — flagged as structural** | If true, P05 has open work with no executor. L2 did not revive it: reviving a project L0 is outside L2's remit |

---

## 3. Canon correction L2 must record against itself

`01_portfolio/L2_ACTIVE_ORDER.md` §0f item 4 states P05's `VERIFIER_V2.VERIFY.py` "honestly exits `1` (6 passed, 7 warnings OPEN)" and calls that "the correct honest steady state". **That is now stale.** The current verified state is exit 0, 13/13 CLEAN PASS, 0 warnings OPEN. L2 propagated the stale figure into its own 01:4x request to L1-SB, and L1-SB caught it by running the artifact.

§0f is not edited here — it is governing canon and re-basing it is a deliberate governance act, not a silent fix. The corrected truth is recorded in `01_portfolio/CURRENT_LIVE_STATE.md` and here. **Action:** re-base §0f item 4 at the next governance update.

Lesson for L2: canon snapshots decay. A claim carried in an order file is not evidence; the artifact on disk is.

---

## 4. Production state (probed 02:00:31 IST)

- **Theme A:** `200 /`, `200 /api/health`, `401 /api/runs` — `release_version` **TA-V1.3**, `engine_version` 1.1.0, `access` gated, busy 0/0.
- **Theme B:** `200 /`, `200 /healthz`, `401 /api/health` — `uptime_sec` **281,009.0**, exactly the value expected from the 2026-12-23 19:57:02 IST start at the probe timestamp. **Zero drift, zero restarts.**
- No `CURRENT_URL.txt` found under `ZEE`; no URL rotation observed.
- No new files in `04_dispatch/outbox/` since 01:30. The only new `05_returns/` file is L2's own L1-A verification record.
- All three active L1s idle at 02:00 IST. L1-MED and L1-MC not woken. `South` and `RAGRL` untouched.

## 5. Open items

| Item | Status | Owner |
|---|---|---|
| Theme B priority conflict (directive P0 vs Nilesh 23 Dec) | **UNRESOLVED — owner decision** | Srujan |
| A5/A8 5-clip / 80-query eval | **UNRUN, not unmeasurable** | L0-B, via L1-B |
| Provenance of the 14 stored ranks; 12-vs-14 query count | **OPEN** | L1-B |
| P05 raw D5/D4 conformance | **BLOCKED** on wiring canonicalization into `memory.py` / `align.py` | L0-SB — currently closed |
| `type_of_rights` vocabulary | **BLOCKED** on Vinay | Srujan |
| Human gold labels for Theme A | **NOT MEASURED** | Srujan / reviewer |
| §0f item 4 re-base | **PENDING** | L2, next governance update |
