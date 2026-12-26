# L1-B Theme B — TB-V1.3 KNOWN_LIMITATIONS.md Return
# Date: 2026-12-25 04:30 IST (created); corrected 2026-12-25 05:13 IST per L2 review
# Authority: L1-B (`1e8cc17e-fe80-4391-850d-0336dc4969ae`), Theme B Video RAG

---

## 1. KNOWN_LIMITATIONS.md created — then corrected per L2 review (05:13 IST)

A new `KNOWN_LIMITATIONS.md` was placed for TB-V1.3, built only from limits already measured on disk (V1.3 evidence set, V1.2 evidence cited where V1.3 did not remeasure). Where V1.3 did not remeasure a V1.2 figure, the limitation is marked **NOT MEASURED** rather than inherited.

**L2 correction pass applied 25 Dec 2026 05:13 IST — two sentences fixed, all other limitations unchanged:**

1. **Limitation 10:** `(90/90 PASS)` → `(9/9 PASS)` — the log `wstab06_security_regression_pytest_verbose.log` ends with `9 passed in 5.40s` (9 items collected); `SECURITY_REGRESSION_LOG.md` records 9/9 PASS.
2. **Limitation 5:** the 4/4 refusal figure is now attributed as a cited **static** figure from `worker2_eval_metrics.md` §4.6 (static replay, Wilson LB 51.0% on 4/4 — small-n bounds), not a V1.3 measurement. The same file records that the 5-clip TB-V1.3 database run still has no executed validation numbers; V1.3 remeasurement remains **NOT MEASURED**.

| Property | Value |
|---|---|
| **Path** | `/Users/srujansai/Desktop/ZEE/outputs/l1b/tb_v1.3/KNOWN_LIMITATIONS.md` |
| **Byte size (post-correction)** | 9,552 B |
| **SHA-256 (post-correction)** | `e246dea61a6b890fb309fa80c27467384f1daba40899b52617cb34739e1d6e7e` |
| Pre-correction (superseded) | 9,311 B, `738a813e9bcbcee971e857fbff1d60ef9d0356283f987e3c324290aafc0c1035` |

## 2. Content summary (13 numbered limitations)

1. Five-clip demo corpus (not Zee content); V1.2 3-clip → V1.3 5-clip; per-clip frame count NOT REMEASURED.
2. Spoken-dialogue retrieval: V1.3 introduced dialogue-priority (A8); V1.2 dialogue metrics (Video Hit@1 0.500, etc.) NOT REMEASURED on V1.3 eval set.
3. Domain-adjacent absent-scene negatives (A5 Pareto ceiling): NOT REMEASURED for V1.3 (A5 owner-gated, G3).
4. Near-duplicate adjacent frames in top-10: NOT REMEASURED for V1.3 (dedup.py shipped; B08 measurement exists but no V1.3 top-10 rate).
5. English queries only; non-Latin scripts and Hinglish refused honestly; 4/4 is a cited static figure only (worker2_eval_metrics.md §4.6, Wilson LB 51.0% small-n); V1.3 remeasurement NOT MEASURED.
6. Automated emotion tags & VLM caption hallucinations: V1.3 index 300 frames, neutral 127/fear 79/sadness 47/joy 33; blind audit 23.3%→36.7% KEEP candidate; caption hallucinations NOT re-audited for V1.3's 2 new clips.
7. Ephemeral free-tier ngrok URL + first-visit interstitial; post-fix restart window `<30 s` NOT MEASURED (G2).
8. No frontend Vitest unit-test suite (P1.f); live browser check (B9) blocked at acceptance.
9. Rollback script path deviation (G4, owner-gated); 41 s cut-over FAIL vs ≤30 s target; post-fix NOT MEASURED.
10. HSTS header absent (G5, owner-gated); security regression 9/9 PASS (log ends `9 passed in 5.40s`, 9 items collected).
11. Access-key gate + first-visit interstitial (operational).
12. Emotion audit single-author limitation (B2 PARTIAL): 2 cross-split label overlaps, sha256 split rule not reproducible.
13. VINAY_TEST_GUIDE_V1.3_DRAFT.md is a draft (B21 PARTIAL).

## 3. Source evidence cited (all measured on disk, no new eval)

- `outputs/l1b/tb_v1.2/KNOWN_LIMITATIONS.md` (8 items, V1.2 baseline)
- `outputs/l1b/tb_v1.3/ACCEPTANCE_MATRIX.md` (B2, B9, B21)
- `outputs/l1b/tb_v1.3/evidence/INDEX_CONTENT_VERIFY.md` (300 frames, 5 clips, 17 transcripts)
- `outputs/l1b/tb_v1.3/evidence/INDEX_EMOTION_DISTRIBUTION.md` (emotion counts)
- `outputs/l1b/tb_v1.3/evidence/B02_eval_set_audit.md` (eval set audit findings)
- `outputs/l1b/tb_v1.3/evidence/B08_dedup_measurement.json`
- `outputs/l1b/tb_v1.3/evidence/INDEX_SEMANTIC_SPOTCHECK.md`
- `outputs/l1b/tb_v1.3/evidence/SECURITY_REGRESSION_LOG.md`; `evidence/wstab06_security_regression_pytest_verbose.log` (9/9 PASS)
- `outputs/l1b/tb_v1.3/evidence/worker2_eval_metrics.md` §4.6 (static replay — 4/4 refusal figures; §4.6 context: 5-clip TB-V1.3 database run has no executed validation numbers)
- `outputs/l1b/tb_v1.3/evidence/ROLLBACK_READINESS_DAILY.md`
- `outputs/l1b/tb_v1.3/evidence/SERVICE_TUNNEL_CONFIG.md`
- `outputs/l1b/tb_v1.3/evidence/APP_CURRENT_SYMLINK_CHECK.md`
- `outputs/l1b/tb_v1.3/evidence/PUBLIC_SURFACE_PROBE.md`
- `outputs/l1b/tb_v1.3/evidence/PROGRESS.md` (W6)
- `outputs/l1b/tb_v1.3/evidence/OPERATOR_RUNBOOK_CURRENCY_CHECK.md`
- `outputs/l1b/tb_v1.3/release/operator/OPERATOR_RUNBOOK_V1.3_DRAFT.md`
- `TB_URL_TRUTH.md`
- `EVIDENCE_CONTRADICTION_SWEEP.md` (0 contradictions, W-STAB-24, 6,600 B — not this task)

## 4. Constraints upheld

- No new eval run. No production restart, cut-over, or rollback. No keys in the return.
- No new version. No closeout. No closeout claim.
- G1–G5, D2, cut-over, restart, rollback, A5/A8 untouched.
- VINAY_TEST_GUIDE_V1.3_DRAFT.md left as a draft.
- No contact with Vinay, Nilesh, or Harshil.
- No worker count set. No model route named. L0 owns execution if handed on.
- Stopped after the return is on disk.

## 5. Acceptance matrix B21

The file `KNOWN_LIMITATIONS.md` now exists in `outputs/l1b/tb_v1.3/`, resolving the B21 PARTIAL gap (`KNOWN_LIMITATIONS.md` pending). B21 still has one remaining item: `VINAY_TEST_GUIDE.md` V1.3 requires prod-verified queries at cut-over (draft, not finalized). `SUPERSEDED.md` V1.2 pointer also remains pending.
