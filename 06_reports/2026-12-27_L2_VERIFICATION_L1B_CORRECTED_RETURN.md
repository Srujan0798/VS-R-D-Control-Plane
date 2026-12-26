# L2 Verification — L1-B Corrected Return · 2026-12-27 02:3x IST

**Verifier:** VS-L2-ORCHESTRATOR (L2) · **Tick:** monitor v7 run `7857add9…`
**Return verified:** L1-B `1e8cc17e`, corrected return received 2026-12-27 02:03 IST (reply to L2 request `81b46d73…`)
**Method:** read-only disk inspection, SHA-256 recomputation, JSON structure reads, safe GET probes. No project build, eval pipeline, deploy, cut-over, restart or rollback. No worker dispatch, no model routing, no credentials printed.

Evidence labels follow `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` (VERIFIED / REPORTED / PLANNED / BLOCKED / HOLD / CLOSED); completion status follows directive `15_…2026-12-27` §5.

---

## 1. Every hash L1-B claimed — VERIFIED

| Claim | Verdict | L2 recomputed |
|---|---|---|
| `ZEE/_inbox_from_L2/L1B_CORRECTED_RETURN_2026-12-27.md`, 14,888 B, sha `1a4575e3…` | **VERIFIED** | 14,888 B; `1a4575e3f3b72da9828510c2d718efb3e977763a25b72be56e937d6797867e1a` — exact |
| `run_tb_v13_eval.py` sha `7056df4f…` | **VERIFIED** | `7056df4f5e56f93c94ff44b82d4e1fbbdb0ce68645efa779b4766e92ba7b389b` |
| `tb_v1.3_frozen_query_set.json` sha `abeb2bf3…` | **VERIFIED** | `abeb2bf3430353cd1e6d894e1e79d69fd172dfd4d7e6a575bdce35e79c7a07c7` — and matches its `.sha256` sidecar |
| `tb_v1.3_judged_labels.json` sha `af377d55…` | **VERIFIED** | `af377d55a3f4ef6f230bcfaae0c59f2cff03dfd58db562b566663466890e64fc` — and matches its `.sha256` sidecar |
| Frozen set is 80 queries | **VERIFIED** | `queries: list[80]`, schema `tb_v1.3_frozen_query_set_v1`, created 2026-12-23T05:06:12Z |
| Corpus is 300 frames / 17 transcripts | **VERIFIED** | `frame_count 300`, `transcript_count 17`, `frames list[300]`, `transcripts list[17]` |

**Chain of custody VERIFIED:** `tb_v1.3_judged_labels.json` carries `query_set_sha256 = abeb2bf3…`, which is exactly the recomputed hash of the frozen query set. The labels file is cryptographically bound to the query set it judges.

**Correction accepted.** L1-B withdrew its false "NOT_MEASURABLE" and now records A5/A8 as **unrun, not unmeasurable**. It ran nothing and handled no key, as instructed.

## 2. New findings L2 surfaced from the same artifacts

1. **The judged labels carry 5 errata and 0 uncertain.** `errata: list[5]`, `uncertain: list[0]`. The ground truth for the frozen suite is not clean — any A5/A8 run must account for those 5 errata rather than treating the labels as settled.
2. **The 3-clip metrics describe the LOCAL instance, not production.** `metrics_v12_3clip_v13code.json` records `service.index_sha256 = d6b0aa45c75ad764acff36e2841cb19573c46d0e749c1a1b83dece7aae8a6313`. The live local `/api/health` on `127.0.0.1:8102` reports the same index sha, with `accepted_sha256` identical, `matches_accepted: true`, `read_only: true`, `db_path /Users/srujansai/Desktop/ZEE/video_finder/data/video_index.sqlite3`. L1-B's phrase "index sha matches current live index" is therefore true **only for the local Mac instance** — production PC `/api/health` returns 401, so its index sha cannot be read from outside. Whether PC prod serves the same index is **unverified**.
3. **Raw ranking is 44% near-duplicates; the default display hides it.** In the same metrics file, `retrieval_collapsed.all_clean_positives.near_duplicate_share_top10 = 0.0` while `retrieval_raw.all_clean_positives.near_duplicate_share_top10 = 0.4404` (validation 0.4049; `positive_scene` 0.5133, `boundary` 0.5). The shipped `collapse=true` mode masks a substantial raw-ranking weakness. Directive §2 P0 forbids a blended score that hides a weak dimension — this is exactly that.
4. **The declared unseen-clip holdout was never exercised.** The frozen set declares `held_out_unseen_clip = cosmos_laundromat`, but the 3-clip run records `negatives.unseen_holdout.n = 0`. Declared ≠ measured.
5. **The "n=108" figure is not confirmed by the fields L2 sampled.** Visible counts are 50 clean positives + 26 negatives + 30 guardrail cases (14 unsupported, 8 non-English, 8 malformed) = **106**. L1-B's 108 is unverified, not disproven.

## 3. A5/A8 is owner-gated — it cannot simply be run

`01_portfolio/project_registry.yaml` lists, under `zee_theme_b.owner_gates`: **"G3: authorize live 5-clip A5/A8 prod evaluation"**, alongside G1 (ratify or roll back the 23 Dec cut-over), G2 (watchdog restart proof) and D2 (ngrok token / static domain & TLS).

So the harness being present and runnable does **not** authorize a production run. L2 has authorized nothing. A run against the local ungated instance would measure the local instance, not production, and must never be reported as a production A5/A8 result.

## 4. Canon drift — two files, both stale on P05

| Canon location | Stale claim | Verified present state |
|---|---|---|
| `01_portfolio/L2_ACTIVE_ORDER.md` §0f item 4 | `VERIFIER_V2.VERIFY.py` "honestly exits `1` (6 passed, 7 warnings OPEN)… the correct honest steady state" | **exit 0, 13 checks passed, 0 warnings — CLEAN PASS** (L2 ran it 2026-12-27 01:4x; verifier file dated 2026-12-25 10:42) |
| `01_portfolio/project_registry.yaml` `p05_media_second_brain.current_state` | "L2 re-ran VERIFIER_V2.VERIFY.py on 25 Dec 2026: exit 1, 6 passed, 7 warnings OPEN" | same as above |

Both canon files are dated 2026-12-24 23:10 IST and predate the 25–26 Dec VC1 resolution. L1-SB caught the first; L2 found the second. **Neither file was silently edited** — re-basing governing canon is a deliberate act, flagged for the next governance update.

Two further registry drifts, low materiality: `roles.L2.provider` still reads `antigravity/gemini-pro-orchestrator` while this session runs on `minimax-code`; and `p05…current_state` records a 25 Dec L2 run of `test_records_against_schema.py` (D5 raw 0/16 → canonical 16/16; D4 raw 0/23 → canonical 23/23, schema sha `333dd642…`), which **corroborates** L1-SB's canonicalization finding as canon-reported — L2 did not re-run those schema tests today.

## 5. Production (probed 02:30:26 IST)

- **Theme A:** `200 /`, `200 /api/health`, `401 /api/runs` — `release_version` **TA-V1.3**, `engine_version` 1.1.0, `access` gated, busy 0/0.
- **Theme B:** `200 /`, `200 /healthz`, `401 /api/health` — `uptime_sec` **282,804.6** against **282,804.8** expected from the 2026-12-23 19:57:02 IST start: **drift −0.2 s**, i.e. rounding. Zero restarts.
- No `CURRENT_URL.txt` under `ZEE`; no URL rotation.
- New files since 02:00: only `ZEE/_inbox_from_L2/L1B_CORRECTED_RETURN_2026-12-27.md`. Nothing new in `05_returns/` or `04_dispatch/outbox/`.
- `South` and `RAGRL` untouched (no `_inbox_from_L2`). L1-MED and L1-MC not woken.

## 6. Fleet decision this tick — no prompts sent

All three active L1s are idle. L1-A is waiting on L0-A. L1-B's next step is L0-B execution that is owner-gated (G3). L1-SB is blocked on a closed L0-SB (`85760a12`, closed not archived). Per `05_…MONITORING` and the tick's no-inflation rule, **L2 sent no prompt this tick** — there is no new, non-gated deliverable gap that L1 alone can close.

## 7. Open items

| Item | Status | Owner |
|---|---|---|
| Theme B priority conflict (directive P0 vs Nilesh 23 Dec) | **BLOCKED — owner decision** | Srujan |
| G3 authorization for live 5-clip A5/A8 prod eval | **BLOCKED — owner gate** | Srujan |
| 5 label errata in the frozen suite | **OPEN** | L1-B / L0-B |
| 44% raw near-duplicate share; unseen-clip holdout n=0 | **OPEN** | L1-B / L0-B |
| Provenance of the 14 stored ranks; 12-vs-14 query count | **OPEN** | L1-B |
| P05 raw D5/D4 conformance | **BLOCKED** on closed L0-SB | Srujan (revive L0?) |
| `type_of_rights` vocabulary | **BLOCKED** on Vinay | Srujan |
| Human gold labels (Theme A) | **NOT MEASURED** | Srujan / reviewer |
| §0f item 4 + registry P05 state re-base | **PENDING** | L2, next governance update |
