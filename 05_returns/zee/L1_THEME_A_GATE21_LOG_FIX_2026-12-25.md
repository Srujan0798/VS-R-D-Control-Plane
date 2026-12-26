# L1-A Return — gate_checks.py v1.3-Fallback Fix (2026-12-25)

## Scope executed (exactly this, nothing more)
Removed the silent v1.3 fallback in `pytest_summary()` and `vitest_summary()` only. When the v1.4 log is absent, the function now returns `NOT_TESTED` with a recorded reason. No PASS criteria, thresholds, e2e logic, or other checks were touched.

## Diff (tools/gate_checks.py)

`pytest_summary()` — line ~338:
```diff
-    path = EVIDENCE / "pytest.log"
+    path = EVIDENCE / "v1.4" / "pytest_v1.4.log"
+    # v1.4 only — no fallback to the v1.3 log. A missing v1.4 log must NOT
+    # silently pass on stale v1.3 evidence.
     if not path.is_file():
-        return {"pass": False, "reason": f"missing: {path.relative_to(ROOT)}"}
+        return {"pass": False,
+                "reason": f"v1.4 pytest log missing (no v1.3 fallback): {path.relative_to(ROOT)}"}
```

`vitest_summary()` — line ~362:
```diff
-    path = EVIDENCE / "vitest.log"
+    path = EVIDENCE / "v1.4" / "vitest_v1.4.log"
+    # v1.4 only — no fallback to the v1.3 log. A missing v1.4 log must NOT
+    # silently pass on stale v1.3 evidence.
     if not path.is_file():
-        return {"pass": False, "reason": f"missing: {path.relative_to(ROOT)}"}
+        return {"pass": False,
+                "reason": f"v1.4 vitest log missing (no v1.3 fallback): {path.relative_to(ROOT)}"}
```

Only the two `path = EVIDENCE / "…log"` lines and their now-removed-ness changed. The `e2e_summary()` candidate logic at lines 389-422 was NOT touched. The pre-existing `bare`-output parsing addition in `pytest_summary` and the `e2e` candidates in `e2e_summary` were already in the working tree before this task (not introduced by me).

## New file hash
- **tools/gate_checks.py:** 54,223 bytes
- **SHA-256:** `93ca701310d1f03de861c4a2e342a4ef9fab00ee0e04cdfa4c1846b65086df19`

## Before/after gate table (full, 27 gates)
Captured by running `/usr/local/bin/python3 tools/gate_checks.py` before and after. Exit code 1 in both (from gate 13 FAIL and gate 21 NOT_TESTED — unrelated to this change).

| Gate | Before | After | Evidence path(s) |
|---|---|---|---|
| 1 Upload-to-results | PASS | PASS | corpus_real.json, pytest_v1.4.log, e2e |
| 2 Attribute schema | PASS | PASS | schema check |
| 3 No hallucination | PASS | PASS | check_no_hallucination |
| 4 Provenance | PASS | PASS | check_provenance |
| 5 Click opens page | PASS | PASS | page_click evidence |
| 6 Highlight/source | PASS | PASS | region evidence |
| 7 Source viewer | PASS | PASS | viewer evidence |
| 8 Failure cases | PASS | PASS | failure_cases_summary |
| 9 Regression set versioned | PASS | PASS | regression + pytest_v1.4.log |
| 10 Quality claims | PASS | PASS | check_claims (10 files) |
| 11 Clean setup | PASS | PASS | clean_setup logs |
| 12 Git hygiene | PASS | PASS | g12_git_hygiene |
| 13 Engine equivalence | **FAIL** | **FAIL** | g13: live_ruff_clean=False (pre-existing, unrelated) |
| 14 Health independent | PASS | PASS | g14_health |
| 15 Time budget | PASS | PASS | g15_time_budget |
| 16 Bounded busy queue | PASS | PASS | g16_bounded_busy |
| 17 Access control | PASS | PASS | g17_access_control |
| 18 Store hygiene | PASS | PASS | g18_store_hygiene |
| 19 Remote reachability | PASS | PASS | g19_reachability |
| 20 Hosted E2E | PASS | PASS | g20_hosted_e2e |
| 21 Recovery runbook | NOT_TESTED | NOT_TESTED | g21_recovery_runbook (skipped=3 failed=1) |
| 22 Bulk/ZIP ingestion | PASS | PASS | g22_batch_ingestion |
| 23 Batch matrix | PASS | PASS | g23_batch_matrix |
| 24 corrected_value persists | PASS | PASS | g24_corrected_value |
| 25 Batch E2E | PASS | PASS | g25_batch_e2e |
| 26 Reference cross-check | PASS | PASS | g26_reference |
| 27 Ablation | PASS | PASS | g27_ablation |

**Status counts before = after:** 25 PASS, 1 FAIL (gate 13), 1 NOT_TESTED (gate 21). No gate changed status.

## Gate 13 note (unchanged, pre-existing, NOT fixed here)
Gate 13 FAILs on `live_ruff_clean: False` (and `median_regression_pct: 10.42`). This is unrelated to the fallback fix and was FAILing before the edit. I did not adjust it, per the instruction to stop and report rather than adjust.

## Proof the defect is fixed (in-memory, no files moved)
- With v1.4 logs present: `pytest_summary` → pass=True (127 passed); `vitest_summary` → pass=True (95 passed).
- With v1.4 logs present: `pytest_summary` → pass=True (127 passed); `vitest_summary` → pass=True (95 passed).
  - With v1.4 log absent while v1.3 fallbacks ARE present (old defect scenario): function returns `reason` → `status_of(...) == NOT_TESTED` for BOTH pytest and vitest. No v1.3 fallback path remains.
  - Full simulation: fake EVIDENCE containing only `pytest.log`/`vitest.log` (v1.3) and no `v1.4/` subdir → both functions `pass=False, has_reason=True` → NOT_TESTED.

## NOT done (explicit)
- Did NOT touch e2e preference logic (scope item 2).
- Did NOT change any PASS criteria/threshold/other check (scope item 3).
- Did NOT deploy, restart, cut over, change production, or deploy TA-V1.4.
- Did NOT git push.
- Did NOT contact Vinay/Nilesh/Harshil.
- Did NOT fill human gold (still 0/168; no AI-generated gold).
- Did NOT claim any accuracy percentage.

## Honesty lock
`correctness vs human gold: NOT MEASURED` (0/168). No accuracy percentage.