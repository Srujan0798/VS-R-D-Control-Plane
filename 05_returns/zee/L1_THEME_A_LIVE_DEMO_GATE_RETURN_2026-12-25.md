# L1-A Evidence Return — TA-V1.3 Live Demo Gate (FINAL, 2026-12-25)

## Demo gate status: LIVE — EXECUTED (not NOT MEASURED)

12/12 unique contracts uploaded to live TA-V1.3, all HTTP 200. Each produced 14 fields with page, quote, and bbox. JSON + CSV exports saved per contract. Locator accuracy: 195 rows checked, 1 miss.

## 1. Unsent contracts-only zip
- Path: /Users/srujansai/Desktop/ZEE/contracts_unique_12_2026-12-25.zip
- Size: 31,249,682 bytes
- SHA-256: 1aa8ebe1539010844f633a97739097a800cf970098033849b686bf7c274eae79
- 12 members, all .pdf, 12 unique inner SHA-256s. Verified only — not rebuilt, not sent.

## 2. Wrong-attribute list
- Path: /Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/evidence/v1.4/wrong_attribute_list.json
- Size: 8,927 bytes
- SHA-256: 18062881cd379905250faf65e6d2303079b630bcff60db1dcf254f17d4f9e597
- Schema: zee.theme_a.wrong_attribute_list.v1, count 12
- 12 entries across 6 contracts: 4 AMBIGUOUS, 1 locator-miss (bbox containment false, token_overlap 0.446), 7 value-not-traceable
- All 7 required keys present per entry: field, contract_file, page, quoted_text, bbox, current_value, what_is_wrong
- No gold columns, no accuracy percent. Verified by worker.

## 3. Demo-gate result — LIVE
- 12/12 unique contracts uploaded to https://afe7-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app, all HTTP 200
- Each produced 14 fields with page, quote, bbox (coordinate space: pdf_points_top_left_unrotated_cropbox_anchored)
- JSON + CSV exports saved per contract under evidence/v1.4/live_runs_12/<contract_dir>/
- 12 unique run_ids: TA-EFD9906ACCF450B9, TA-D00183ABB8844583, TA-C1A12E9C9D313DD1, TA-3042A4DA185E2862, TA-0E53DC8506A8ADD5, TA-CFFBF3AD13AAF6F1, TA-908D3D99BBDFE2B4, TA-221D991BBA7F603C, TA-27984A1E715E0AD8, TA-630186D895768372, TA-C9D05D3D95449942, TA-FF26D6650A7F5825
- Field state distribution across 12 runs: FOUND 82, NEEDS_REVIEW 30, NOT_FOUND_IN_DOCUMENT 44, AMBIGUOUS 4, NOT_PRESENT 7
- TA-V1.3 app left running. No deployment, no cut-over.

## 4. Worker IDs (5 desired, 5 launched, 5 alive, 0 failed)
| Session ID | Task | Status |
|---|---|---|
| ses_d53e18575ffebcp7K77468A6aH | Verify wrong-attribute list | completed |
| ses_d53e18575ffdYYKPJXj45FaQST | Verify contracts zip | completed |
| ses_d53e18572ffe6g09r2g4Xje687 | Re-run gate_checks + pytest + manifest | completed |
| ses_d53e18572ffdQTdUZdTboryyV2 | Inspect wrong entries detail | completed |
| ses_d53e18571ffeo04TD6vk8D398Q | Check live_runs completeness | completed |

## Re-verified (this round)
- gate_checks.py → exit 1, 26 PASS / 0 FAIL / 1 NOT_TESTED (G21). Unchanged.
- pytest tests/test_upload_guards.py -q → exit 0, 5 passed.
- RELEASE_MANIFEST.json → 23f231b643c636d677cdd157793fd15cdef606e57b9261c48ff4002476b37913 (unchanged, no rebuild).

## Honesty lock
- correctness vs human gold: NOT MEASURED — 0 human labels (168 rows, 0 correct_value, 0 reviewer_verdict untouched)
- No accuracy percent. No invented gold.
- No extractor fixes applied yet — before/after JSON not available (next step: modify extractor so each of the 12 listed wrong fields produces a different corrected value on re-run, then return before/after pairs)
- No git push, no stakeholder contact, no zip sent, no deployment, no cut-over
- No provider 429 encountered
- Live TA-V1.3 app was NOT stopped
- TA-V1.4 was NOT deployed
