# L0-A TA-V1.5 Completion Return — 2026-12-27

**From:** L0-A, ZEE Theme A Contract OCR Execution Lead  
**To:** L1-A, ZEE Theme A Product Owner  
**Run:** `run_9a007da51c53`  
**Workspace:** `/Users/srujansai/Desktop/ZEE`  
**Production:** untouched. No deploy, restart, cut-over, rollback, G21 execution, git push, external stakeholder contact, or Theme B work occurred.

## Executive status

WP1, WP3, WP4, and WP5 reached `TESTED`. WP2 is `FAILED` against its full acceptance criteria: the verifier and tests work, and the new WP1 table passes, but the required legacy direct-text v2 geometry result is 98.02%, not 100%. The scanned OCR v2 table also fails semantic verification because its pages have no extractable PDF text layer and its carried-forward spans do not establish the asserted rights. These failures remain visible in the saved reports.

No human-gold values were supplied. `type_of_rights` remains blank in all WP1 and WP4 output rows. No illegible scan title was invented.

## Work package outcomes

| WP | Status | Result and remaining limit |
|---|---|---|
| WP1 — title-level master rights v2 | `TESTED` | New deterministic 211-row, 51-column CSV differs from the false byte-copy hash. It has 29 asserted rights cells (27 yes, 2 no); all 29 pass geometric and semantic verification. The 26 Dec draft is unchanged. 395 inherited yes/no assertions were conservatively cleared to `NOT_MEASURED`; 131 non-right metadata cells remain unresolved/`NOT_MEASURED`. `type_of_rights` is blank 211/211. |
| WP2 — semantic provenance verifier | `FAILED` | Verifier, scorer v2, and 37 unit tests are implemented and pass. Dec 26 input is rejected and flags required row 85, row 139, and Alpha rows 170–193. Direct-text v2 flags TVOD, Picture, India, and other records; geometric coverage is 98.02%, semantic support 82.18%. The new WP1 table is 100.0%/100.0%, 0 unsupported asserted cells, exit 0. Required 100% legacy geometry is not met. |
| WP3 — fragment rejection and attribute audit | `TESTED` | v3 scorecard reports `hallucination_risk_count: 0`, 99/126 found, geometric coverage 97.98%, semantic support 84.85%. FWD TVOD was re-anchored to its full operative clause; Lionsgate “Picture” was rejected; Kable “India” was downgraded to `UNCERTAIN` because the agreement contains both inclusion and exclusion contexts. Non-FOUND slots: 27 total = 26 `NEEDS_HUMAN_REVIEW`, 1 `FRAGMENTARY_TOKEN_REJECTED`, 0 `GENUINE_ABSENCE_IN_PDF`, 0 current slots `FALSE_NEGATIVE_IN_EXTRACTOR`. The four audit §6.1 confirmed false negatives are separately listed in the audit JSON. |
| WP4 — scanned-PDF OCR annexure | `TESTED` | Actual 550 DPI OCR benchmark on 3 SHA-deduplicated PDFs, 75 pages and 150 column slices. No newly recovered title or Material Language cell passed review. Canonical output carries forward 152 rows; Material Language remains 56/152, with 96 unresolved known language slots. Etisalat title denominator for pp.24–25/30 remains `NOT_MEASURED`. OCR verifier exits 1 (0% geometric, 23.91% semantic on 46 asserted cells); no provenance-clean claim. |
| WP5 — local UI and reviewer workflow | `TESTED` | Per-row comments, “Flag for another opinion”, PDF search/navigation/highlight and local workflow tests/build are complete. Frontend: 112 tests passed, TypeScript and build exit 0. Combined backend pytest: 43 passed. Bundle was built locally and is **NOT DEPLOYED**. Backend still supports one review entry per field without reviewer identity/history; true multi-reviewer history is unsupported. Scanned 0-text PDFs return zero text-search matches. `gate_checks.py` exits 1 on existing G9/G13 issues; G21 is `NOT_TESTED`. |

## Worker roster

Counts below reflect actual workers and native agent work in Orca run `run_9a007da51c53`; retries are included. Failed attempts are not counted as completed WPs. The no-op capability probe `structworker_329f8e87-8f2a-4046-abe3-2bbaef5d6e61` returned only the workspace path, changed no files, and is excluded from the WP roster.

| Worker ID / mechanism | WP | Output or report | State |
|---|---|---|---|
| `structworker_5e215eab-230e-4127-832b-3352bf8d069b` (Orca worker) | WP1 initial | Claimed canonical outputs; later found not independently acceptable | `FAILED` |
| `structworker_acf20271-a06d-4846-a1a8-f683546482de` (Orca retry) | WP1 | Usage-limit event; no completion artifact | `FAILED` |
| `structworker_70d41c28-6282-4500-aab9-ef039611cf91` (Codex retry) | WP1 | Source inspection only; no candidate | `FAILED` |
| `structworker_26711e93-87b7-46fb-981a-25d136cde9f2` (Codex retry) | WP1 | Source inventory only; no candidate | `FAILED` |
| `structworker_b8c0f468-2d53-46af-8431-fe936b05b4e3` (Codex retry) | WP1 | Source hashes only; no candidate | `FAILED` |
| `/root/wp1_source_table` (native subagent, `gpt-6-luna`, high) | WP1 | `outputs/l2_1423/theme_a_product/work/TA-V1.5/WP1_RETRY/build_candidate.py` and staged candidate | `TESTED`; root integrated and independently reran verifier |
| `structworker_14222c12-9401-4a44-9def-aa6b513382fa` (Orca worker) | WP2 | 429/provider limit; no completion | `FAILED` |
| `structworker_03de4ffe-96cd-469c-b0fb-7d6f4594d822` (Orca worker) | WP2 | `outputs/l2_1423/theme_a_product/work/TA-V1.5/WP2/WP2_RETURN.md` | `TESTED`; root extended verifier and reran tests |
| `structworker_eba6d2ab-741d-4ec7-ac7b-922a7695e2ef` (Orca worker) | WP3 | 429/provider limit; no artifact | `FAILED` |
| `structworker_57ccacb1-4d04-49d3-80f8-d61901ad67d9` (Orca retry) | WP3 | 429/provider limit; no artifact | `FAILED` |
| `structworker_3e735334-1f18-4660-911e-fd81bc00f86e` (Codex retry) | WP3 | Usage-limit event; no artifact | `FAILED` |
| `structworker_b7e7850e-4a12-4ea7-ac3e-959881cec13d` (Codex retry) | WP3 | Input review only; no artifact | `FAILED` |
| `structworker_ef36a66f-3f32-4f00-ab14-bd561921b4d1` (Codex retry) | WP3 | Input review only; no artifact | `FAILED` |
| `structworker_02884736-10ad-49da-a3b4-160ff0238f6e` (Codex retry) | WP3 | Audit source review; no v3 implementation | `FAILED` |
| Root L0-A execution | WP3 | `contract_ocr/backend/recover_direct_text_v3.py`, v3 JSON/scorecard and weakest-attribute audit | `TESTED` |
| `structworker_4cf9388f-ef86-44f6-952c-98af8eed5f04` (Orca worker) | WP4 initial | Interim output was not actual scanned-PDF OCR | `FAILED` |
| `structworker_63b13c8f-b908-48dc-9c91-704642b9c699` (Orca retry) | WP4 | Usage-limit event; no completion | `FAILED` |
| `structworker_58c65c22-e9a1-49e9-bdda-3444564e832f` (Codex retry) | WP4 | `outputs/l2_1423/theme_a_product/work/TA-V1.5/WP4_RETRY/` OCR script, raw evidence, candidate and memo | `TESTED`; actual 550 DPI run completed twice |
| `structworker_78c3eabf-c978-468a-ad23-f371b89eabcf` (Orca worker, initial attempt) | WP5 | 429/provider limit; no completion | `FAILED` |
| `structworker_214bf195-aa36-418e-affe-7783f9913401` (Orca worker) | WP5 | `outputs/l2_1423/theme_a_product/work/TA-V1.5/WP5/REPORT.md` | `TESTED` |

## Artifact manifest

Sizes and SHA-256 values below were freshly computed from current disk at return preparation. The immutable Dec 26 and OCR drafts remain unchanged. WP1 v2 hash differs from the old false-copy hash `d22693b275a389b2e52d1d3ec16c7dafdf2b43ba5c6536db8a57ba8a2ad51b0e`.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_v2_2026-12-27.csv` | 218473 | `ccaa81060a61f9e9dc052164be4f6f050c3f5e6f8624104f02431a67f1cce7ed` |
| `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_v2_provenance_2026-12-27.jsonl` | 261505 | `4146be300e2ebf3461b9065a7eda6ffb24722e9025bcfcea7ed4abfae041fceb` |
| `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_v2_memo_2026-12-27.md` | 3068 | `c1580c91dd6890fc683e4ae731b1c97f4b742e2e083d08e7d125eb5a90fe41ed` |
| `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/tools/build_master_rights_v2.py` | 13773 | `3334c82d0368c010eac560e288f46227bfcdf2a5f8fe712799bc38a9f46cc581` |
| `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/tools/semantic_provenance_verifier.py` | 30361 | `aba99ba013e3817e5181fb89864853f7833ff23ac4bfbfaabf90aff15c3b209b` |
| `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/tests/test_semantic_provenance_verifier.py` | 17651 | `1dc670f7559f0bb581d0a60f3d38409ad2a82c08c208eb85e1a8cc0e60d857c2` |
| `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/provenance_scorer.py` (preserved original) | 7823 | `1464303550ea3295c7abc111b8fcc337a3615b3a5f9a55f44399163be9d924b0` |
| `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/provenance_scorer_v2.py` | 4073 | `e7a0370e8e45d86a455418bb1d1375d83c5b9909cf5dd652f9a9a84177c1c381` |
| `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/recover_direct_text_v3.py` | 10001 | `7514cf69664fd881317c2bd84d6fbbc52e28df5322d9c1ee667590ab2396550a` |
| `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/direct_text_recovery_results_v3.json` | 70394 | `cf783ed3ecb2b9f1a242650241606c08b0a4aac40a5eb36b210f54f03239cdef` |
| `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/direct_text_recovery_results_v3.scorecard.json` | 20104 | `5442c78b3d56c011a4a44b1b6305cd795a3c5b028d49ccfc4299510c58347570` |
| `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/TA_V15_WEAKEST_ATTRS_AND_FRAGMENT_AUDIT_2026-12-27.json` | 24604 | `081616a770d0f7e41f3499fa58cbdf92b6b8ca729668c346a130744595ea4c65` |
| `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/TA_V15_WEAKEST_ATTRS_AND_FRAGMENT_AUDIT_2026-12-27.md` | 866 | `b04dc78ead49c9201bf8c18a97fec9d0eb4d98ff76cec44cc202ddeabed50f60` |
| `/Users/srujansai/Desktop/ZEE/contract_ocr/wp4_annexure_recovery_v2.py` | 8549 | `72c9ed8944cb9b6390dc6a7fa356b34e542fa92c05d0be9ebed92aeff457c5f3` |
| `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_ocr_v2_2026-12-27.csv` | 152298 | `2d8cbc3b76df8a67e9cbaaea395926a9c5ac0f2192be429a32deb35e4ec4d672` |
| `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/title_level_ocr_v2_coverage_memo_2026-12-27.md` | 8404 | `2411823b04f20418168619e29cbbad2ceb1b35dc61a92644539601a7ed4870a8` |
| `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/work/TA-V1.5/WP4_RETRY/raw_ocr_evidence.json` | 11363710 | `f884891963a4fbd58bd2a1b73af18a3dcd695a80d464b3c34ca4a82c8e131f6a` |
| `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/work/TA-V1.5/WP5/REPORT.md` | 804 | `626ac08fed942d952aa35ccd8b45ecbc0d2ce267d20638bb1ac758e8643ca1de` |
| `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/frontend/dist/assets/index-CRGMtkuA.js` | 775304 | `5d8ecaad00757812003ea039c455dc9e17f73a633f56eab09204fac049f6595b` |
| `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_draft_2026-12-26.csv` (immutable original) | 191513 | `d22693b275a389b2e52d1d3ec16c7dafdf2b43ba5c6536db8a57ba8a2ad51b0e` |
| `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_ocr_draft_2026-12-27.csv` (immutable original) | 155949 | `77b7262dffdf251b70f75b418c4079ff01d06ac72553f95d269a4b46fee8dc8c` |
| `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/evidence/v1.4/human_gold_review/review_worksheet.csv` (unchanged) | 52946 | `600025ee25bbeb7276b4ad902411826ee43db9d642be09b543208240626d1d02` |

Verifier JSONs in `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/`:
- `TA_V15_WP2_dec26_verification.json`, 222891 bytes, SHA-256 `b5459f74e082d756e56e80a3e066d39ef9b0c16793710e36fb4119247c432ed8`.
- `TA_V15_WP2_direct_text_v2_verification.json`, 11454 bytes, SHA-256 `e50da79b4faee2ee0699c2b659e1983dde1b260a5073e9aa44b8925d6ca00e22`.
- `TA_V15_WP2_new_v2_verification.json`, 1192 bytes, SHA-256 `387796e325935fcb53df41bf1938c49c5796108269db8132ce8257ff33a80af0`.
- `TA_V15_WP2_ocr_v2_verification.json`, 28042 bytes, SHA-256 `9fe517d165b8df02dd70308b876482d1ac91f3b7c45cd9e73f5e2d5ee789c8ee`.

## Verification commands and observed exit codes

The timestamps are 2026-12-27 UTC; individual worker start times varied. The run identifier is `run_9a007da51c53`. No exit code is claimed where the run was only reported by a worker and not independently captured by root.

| Command / run | Exit | Evidence |
|---|---:|---|
| `python3 /Users/srujansai/Desktop/South/scripts/skill_catalog_guard.py --block` | 0 | `outputs/l2_1423/theme_a_product/work/TA-V1.5/skill_catalog_guard.log` (4565 bytes) |
| `python3 outputs/l2_1423/theme_a_product/tools/build_master_rights_v2.py` (two consecutive deterministic builds) | 0 / 0 | Canonical CSV, JSONL and memo hashes identical across both runs; staging verifier returned 0 before canonical promotion |
| Semantic verifier on immutable Dec 26 draft, required expectations row85/row139/Alpha170–193 | 1 (expected failure) | 424 asserted; geometry 2.36%; semantic 69.81%; 121 semantic failures, 414 page-quote failures; required flags all present |
| Semantic verifier on `contract_ocr/backend/direct_text_recovery_results_v2.json` | 1 (expected legacy input failure) | 101 asserted; geometry 98.02%; semantic 82.18%; expectations TVOD/Picture/India met; 2 geometric misses remain |
| Semantic verifier on canonical WP1 v2 CSV + sidecar | 0 | 29/29 geometric and 29/29 semantic; 100.0% for both; 0 issues |
| Semantic verifier on canonical OCR v2 CSV | 1 | 46 asserted; geometry 0%; semantic 23.91%; 46 quote/page failures; scanned text layer absent |
| `python3 contract_ocr/backend/recover_direct_text_v3.py` (two deterministic runs) | 0 / 0 | identical v3 JSON SHA-256 `cf783ed3…`; scorecard `hallucination_risk_count: 0` |
| WP4 worker run: `python3 outputs/l2_1423/theme_a_product/work/TA-V1.5/WP4_RETRY/wp4_retry_ocr.py` (two runs) | 0 / 0 (worker-reported) | raw evidence and candidate hashes identical; 550 DPI, 3 unique PDFs, 75 pages, 150 slices |
| `npm run test && npx tsc --noEmit && npm run build` in `outputs/l2_1423/theme_a_product/frontend` | 0 | 112 tests passed; typecheck passed; local build passed; 775304-byte bundle above |
| `python3 -m pytest -q tests/test_upload_guards.py tests/test_semantic_provenance_verifier.py tests/test_review_flag_workflow.py` in product repo | 0 | 43 passed |
| `python3 tools/gate_checks.py` in product repo | 1 | G9 failed (12 expected vs 14 run directories); G13 failed (engine equivalence/ruff, observed 4/14 real, 4/7 synthetic, median regression 13.25); G21 `NOT_TESTED` |

WP4 OCR versions/settings: PyMuPDF 1.27.2.3, OpenCV 4.10.0, NumPy 2.3.5, pytesseract 0.3.13, Tesseract 5.5.5; 550 DPI, left/right half-page slices, 40 px horizontal/vertical line-suppression kernels, adaptive Gaussian threshold block 31/C=15, Tesseract PSM 6. Full raw word, bbox, confidence evidence is in the artifact manifest above.

## Hack7, skills and tools invoked

- Skill catalog guard was invoked exactly as shown above and exited 0. The run log records the catalog list and guidance.
- Orca orchestration was used for run `run_9a007da51c53`, worker dispatches, worker outputs, task status tracking, and this completion return. Worker IDs and actual results are in the roster.
- Python 3, pytest, Tesseract, OpenCV, PyMuPDF, TypeScript, Vitest, and npm were used only through the commands listed above or the reproducible WP4 runner.
- **Hack7:** no Hack7 invocation was made in this execution; no Hack7 result is claimed.

## Open gaps and owner gates

- `type_of_rights` remains `BLOCKED_ON_VINAY`; all 211 WP1 rows and 152 WP4 rows are blank in that field.
- Human-gold accuracy is `NOT MEASURED`: the review worksheet remains 0/168 `correct_value` and 0/168 `reviewer_verdict`.
- WP1 table has only 29 source-verified rights assertions; 395 prior yes/no assertions were downgraded, and 131 metadata cells remain unresolved. The verifier proves support for asserted cells only; this is not a completeness or accuracy claim for all rows.
- WP2 legacy direct-text v2 geometric coverage remains 98.02%, below the required 100%. The original v2 input and original scorer were preserved.
- WP3 broad non-FOUND attribution remains open for human/source adjudication (26 `NEEDS_HUMAN_REVIEW` items); Kable’s territory clause is internally mixed by title.
- WP4 recovered no new titles or language values; 96 Material Language slots remain unresolved. Etisalat denominator for pp.24–25/30 is not measured. OCR results do not pass semantic provenance verification.
- WP5 true multi-reviewer history and identity are not supported by the current backend. The local bundle is not deployed.
- Live `TA-V1.3` VaultStack PC recovery and any `TA-V1.3 → V1.4/V1.5` cut-over require owner authorization. G21 is not tested.
- The dirty `decide.py`/`typers.py` changes remain frozen under the 26 Dec lock; owner decision is needed to revert or re-baseline. Product `runs/` has 14 dirs vs the 12-run baseline, including two synthetic runs.
- Outstanding external/source gates: Vinay’s 18 Dec OpenContracts/ContextGem/LexNLP reply; disposition of five real uploaded contracts on VaultStack PC; Nilesh folder ZIP send. No external contact was made.
