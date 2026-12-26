# L1-A Return — Gate 13 Equivalence Evidence (2026-12-25, superseded)

## Status: SUPERSEDED by L1_THEME_A_FOLLOWUP_2026-12-25.md

This file was created on 2026-12-25 at 22:29:55 and carried stale claims (NOT_TESTED for equivalence half, wrong file hashes, attribution errors). It is now superseded by the corrected follow-up return. Do not cite this file's old content.

## Current gate 13 status (disk-verified, 2026-12-25)

### Gate 13: "Engine behaviour unchanged (12/12 real + N/N synthetic) and lint-clean (ruff = 0)"

**Result:** FAIL. Gate tally: 24 PASS / 2 FAIL / 1 NOT_TESTED (27 gates). Gate 9 FAIL, gate 13 FAIL, gate 21 NOT_TESTED.

### Lint half: PASS
- `product/contract_extractor/decide.py`: ruff reports "All checks passed!" (exit 0). The two `dropped` variable assignments at lines 286 and 300 were commented out. This fix is sound.
- File: 22,161 B · SHA-256 `8be10b8710afc9814529c3b6ea8ec8277daf556fa9791c5d8147e86f43f7cf64` (current working-tree version at 22:04:18 on 2026-12-25, +123/-3 lines vs HEAD). The released TA-V1.3 version is 16,361 B with sha `61d41abc006bdce90f6b7c5d42a0c3f283d1a422b71549bf68318b810ef8187e`.

### Equivalence half: FAIL (measured, not stale)
The engine equivalence was re-run against the current tree on 2026-12-25. The result is a measured FAIL, not a staleness gap:

- `evidence/v1.3/engine_equivalence.json`: 7,182 B · SHA-256 `a2a5e38e47d74ecc893499487856034f91f6871a394f4002cee7523ab9813a4b` · generated_utc 2026-12-25T16:59:02Z
- pass: false
- real_identical: 4/14
- synthetic_identical: 4/7
- median_regression_pct: 13.25%

This is not a bookkeeping problem. The `decide.py` change added new decision logic: `compatible` verdict with installment-vs-total decomposition in `relation()`, `_tokens_in_quote()` helper, and `Decision.disambiguate()`. These changes affect 10 of 14 real runs and 3 of 7 synthetic runs, and median latency regression worsened from 10.42% to 13.25%. Canon has this engine frozen at `ta-engine-1.1.0`. The gate's premise is that behaviour is unchanged. It is not.

### Gate 9: FAIL
"Regression set and expected outputs are versioned" — regression check now engine_equivalence_pass: false. One of the three cut-over blockers.

### Gate 21: NOT_TESTED
Recovery runbook, 3 skipped/1 failed. One of the three cut-over blockers.

### L2's position (not negotiable)
Gate state: 24 PASS / 2 FAIL / 1 NOT_TESTED. Non-PASS gates: 9 (FAIL), 13 (FAIL), 21 (NOT_TESTED). `decide.py` is 22,161 B, SHA-256 `8be10b87…`, mtime 22:04:18, still uncommitted. The owner's decision — revert to keep `ta-engine-1.1.0` frozen, or accept a new engine version (which would require re-baselining expected outputs) — does not hinge on wording in these returns. But the returns must not misrepresent measured evidence.

### Vinay redirect items (open and unaffected)
PDF-viewer root cause, 14-field-vs-47-column mapping, output-layer change and dependencies, zero-provenance rows. These remain open.

### Standing honesty lock
`correctness vs human gold: NOT MEASURED` (0/168 labels). No accuracy percentage anywhere.

### Artifact hashes (disk-verified)
- `product/contract_extractor/decide.py`: 22,161 B · SHA-256 `8be10b8710afc9814529c3b6ea8ec8277daf556fa9791c5d8147e86f43f7cf64`
- `tools/gate_checks.py`: 54,223 B · SHA-256 `93ca701310d1f03de861c4a2e342a4ef9fab00ee0e04cdfa4c1846b65086df19`
- `evidence/v1.3/engine_equivalence.json`: 7,182 B · SHA-256 `a2a5e38e47d74ecc893499487856034f91f6871a394f4002cee7523ab9813a4b`
- `evidence/v1.3/latency_before_after.json`: 4,344 B · SHA-256 `7488711f1d64924e8dd804b0d0dbea487b0b3f87e1af1ce054d125817eac5cc1`
- `05_returns/zee/L1_THEME_A_FOLLOWUP_2026-12-25.md`: 15,388 B (this file's own hash is not recorded within itself)
- `05_returns/zee/L1_THEME_A_GAPS_1_2_3_2026-12-25.md`: 8,979 B (this file's own hash is not recorded within itself)

No deploy, no restart, no cut-over, no git push, no contact with Vinay, Nilesh or Harshil. Human gold stays 0/168 and NOT MEASURED.