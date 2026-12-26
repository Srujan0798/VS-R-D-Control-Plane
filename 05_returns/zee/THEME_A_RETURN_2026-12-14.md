# ZEE Theme A recovery return — contract OCR

**Status:** COMPLETED-VERIFIED for the L0 recovery scope: direct C3 PASS and W4 whole-package ACCEPT are reproduced. Broader Theme A product work remains **IN_PROGRESS** for Vinay's ≥90% accuracy target, engine comparison, and UI; those are not declared complete.  
**Recovery L0:** `a2e11020-6814-4e99-83a2-36b587917269`  
**Operational L1:** `b0eedd8d-c199-4880-b653-508e785852be`  
**Replaced failed L0:** `c53e5fc1-6316-41ec-a8ee-f45c5dddc153`  
**Packet:** ZEE Theme A recovery, 2026-12-14 brief and subsequent L1 correction directives through 2026-12-16.

## 1. Correct population and arithmetic

The source directory contains 14 PDF files but **12 unique contracts by SHA256 content**. Dubuzz and Etisalat each have one byte-identical duplicate. The runtime classifier produces:

- **9 direct-text contracts:** 9 × 14 = **126 slots**.
- **3 scanned contracts:** 3 × 14 = **42 slots**.
- **Combined:** 12 × 14 = **168 slots**.

Lionsgate is `direct_text` under `backend/page_classifier.py` (first-three-page average 167 characters ≥ threshold 100), although the older static `docs/SAMPLE_CLASSIFICATION.json` labels it scanned. The actual scanned set is Adwise, Dubuzz, and Etisalat.

Prior claims reconcile as follows:

- **49.4%:** 83/168 = 49.404762%. It mixes three empty scanned records into the denominator.
- **Original direct-only baseline:** **83/126 = 65.873016%**, not 68.8%.
- **77/112 = 68.75%:** this is the 9-direct set with FilmKaravan/FWD and its six FOUND slots removed. It is not a valid 9- or 12-contract metric.
- The prior agent's 68.8%/77.1% “after” figures and 18.2 s/page GPU figure were not supported by a completed result artifact and are rejected.

Worker A independently reproduced these findings: `contract_ocr/docs/recovery/WORKER_A_BASELINE_AUDIT.md` (`ses_d8b736545ffe4j41pUhXiMGA5I`).

## 2. Direct-text measured result

### Canonical v2 artifacts

- Result: `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/direct_text_recovery_results_v2.json`
- Reproduction: `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/direct_text_recovery_results_v2_reproduce.json`
- Both SHA256: **`49a97a90d80b2a450cac49be7b2f608582f7a40e74c46486770767d89638a19a`**
- The two files are byte-identical (`cmp` exit 0).
- Scorecard: `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/direct_text_recovery_results_v2.scorecard.json`
- Full per-slot delta: `/Users/srujansai/Desktop/ZEE/contract_ocr/docs/recovery/DIRECT_V2_DELTA.json` and `.md`.
- Canonical policy: `/Users/srujansai/Desktop/ZEE/contract_ocr/docs/recovery/CANONICAL_RUN_POLICY.md`.

**Measured:** **101 FOUND + 25 NOT_PRESENT = 126 slots; 80.158730% FOUND-slot coverage.** Every NOT_PRESENT slot has an auditable searched-page/label note. Basic provenance passes **101/101** FOUND values: page, absolute bbox, confidence, method, and evidence. Independent Worker C3's full re-review returned **PASS / ISSUES 0**, including value/evidence source-order checks (`docs/recovery/WORKER_C3_DIRECT_V2_VERIFICATION_SOURCE_ORDER_FIX.md`).

### Before/after by attribute

| Attribute | Original direct 9 | Recovery v2 |
|---|---:|---:|
| term_of_agreement | 8/9 | 9/9 |
| territory | 9/9 | 9/9 |
| excluded_territory | 5/9 | 7/9 |
| permitted_languages | 9/9 | 9/9 |
| license_fees_payment_tranches | 9/9 | 9/9 |
| dubbing_rights | 7/9 | 8/9 |
| subtitling_rights | 8/9 | 8/9 |
| exclusivity | 8/9 | 9/9 |
| holdback | 0/9 | 3/9 |
| excluded_rights | 0/9 | 6/9 |
| specific_restrictions | 5/9 | 8/9 |
| kind_of_licensed_rights | 9/9 | 9/9 |
| name_of_sub_licensee | 5/9 | 5/9 |
| yt_channels | 1/9 | 2/9 |
| **Total** | **83/126 = 65.8730%** | **101/126 = 80.1587%** |

This is **+18 FOUND slots / +14.285714 percentage points** over the original direct-only artifact. It is extraction coverage, not a labeled accuracy score.

Implemented and regression-tested: direct entry-point repair; bounded holdback and reserved-rights clauses; explicit denial clauses; exact-TVOD inline exclusivity; same-line span aggregation; actual YouTube URL/table extraction without inferred continuation names; fragment rejection; verbatim evidence joins; and NOT_PRESENT search/dependency notes. Full suite: **43 tests passed**, with targeted Ruff and `py_compile` checks passing.

## 3. Scanned VaultStack measured result

The original Adwise run completed naturally at `/home/srujan/zee-ocr-finder/results/adwise_gpu.json`: **4500.69 s / 21 pages = 214.318571 s/page**, but all 294 slots were marked NOT_PRESENT while request errors were hidden. It is not a valid extraction-accuracy baseline.

The corrected runner is `/home/srujan/zee-ocr-finder/backend/run_scanned_gpu_recovery.py`, SHA256 **`c54ba774f72f7b354706694a65a2dca3c67d30c7c36f0234a409773ce30ef083`**. It uses 120 DPI, JPEG quality 85, `num_ctx=4096`, `num_predict=1600`, a constrained JSON schema, one HTTP session, per-page atomic checkpoints, explicit ERROR/UNCERTAIN states, and image-pixel → absolute PDF-point conversion.

| Contract | Pages | Success / error pages | Total seconds | Seconds/page | Consolidated statuses |
|---|---:|---:|---:|---:|---|
| Adwise | 21 | 21 / 0 | 95.9140969410 | 4.5673379496 | 14 FOUND |
| Dubuzz | 22 | 22 / 0 | 96.5140540920 | 4.3870024587 | 12 FOUND + 2 UNCERTAIN |
| Etisalat | 32 | 32 / 0 | 142.1695197770 | 4.4427974930 | 12 FOUND + 2 UNCERTAIN |
| **Total / weighted** | **75** | **75 / 0** | **334.5976708100** | **4.4613022775** | **38 FOUND + 4 UNCERTAIN** |

Scanned FOUND-slot coverage is **38/42 = 90.476190%**, with **zero page-level provenance failures** in the executed geometry/schema check. This is not 90% verified semantic accuracy.

Per attribute, 12/14 attributes are FOUND in all three scanned contracts. `excluded_territory`, `holdback`, `excluded_rights`, and `yt_channels` are FOUND in two and UNCERTAIN in one. No consolidated slot is NOT_PRESENT or ERROR.

### W6/W7 adjudicated scanned candidates

The 38 FOUND + 4 UNCERTAIN figures above are the **raw runner output**, not the final conservative adjudication. W6 corrected the candidates and W7 independently accepted all 42 slots after calendar, URL, demotion, dubbing-completeness, bbox, and search-evidence controls:

| Candidate | FOUND | NOT_PRESENT | UNCERTAIN |
|---|---:|---:|---:|
| Adwise | 11 | 3 | 0 |
| Dubuzz | 8 | 4 | 2 |
| Etisalat | 11 | 3 | 0 |
| **Adjudicated total** | **30** | **10** | **2** |

- `/Users/srujansai/Desktop/ZEE/contract_ocr/recovery_002/w6_open_item_resolution/adwise_candidate_v3_consolidated_v6_corrected.json` — SHA256 `fa3081be9df075aaad1f7dec1e64a7b1ad687c2a41b8ca6e608492dcfdff81ac`
- `/Users/srujansai/Desktop/ZEE/contract_ocr/recovery_002/w6_open_item_resolution/dubuzz_candidate_v3_consolidated_v6_corrected.json` — SHA256 `f38c5812a4b1fab9044317d1cbded6a4cbd1afb15f1f64dde9c0c96044a2a02b`
- `/Users/srujansai/Desktop/ZEE/contract_ocr/recovery_002/w6_open_item_resolution/etisalat_candidate_v3_consolidated_v6_corrected.json` — SHA256 `6d1f9c930eb8815d745787b4a4b70aa67f748a0e50854b7d6ee71414e82b2a3f`
- W7 independent report: `/Users/srujansai/Desktop/ZEE/contract_ocr/recovery_002/w7_independent_consolidated_verification/independent_consolidated_verification_w6_round3.json` and `.md` — **ACCEPT**, 30 FOUND + 10 NOT_PRESENT + 2 UNCERTAIN.
- W4 final integrated verdict: `/Users/srujansai/Desktop/ZEE/contract_ocr/recovery_002/w4_negative_controls/w6_round3_integrated_acceptance.json` — **ACCEPT**, 21/21 controls pass, including C21/C22, demotions, composite dubbing, bbox/collision, non-FOUND evidence, negative controls, and sealed hashes. L0 reproduced `TESTS: 21 | FAILS: []` with `python3 w4_negative_controls/validate_w6_round3_controls.py` from `contract_ocr/recovery_002`.
- W4's whole-package acceptance uses `recovery_002/direct_text_recovery_results_v4.json` SHA256 `b831ab56c2a40309491844fbdb183f3bff4e68e972bd91d20201bfa6cb30f53f` plus the three W6 Round 3 candidates above. Direct v4 independently has the same 101 FOUND + 25 NOT_PRESENT counts as direct v2, whose separate C3 PASS is documented above.

### Full scanned artifact paths

- `/home/srujan/zee-ocr-finder/results/adwise_recovery_full_120dpi.json` — SHA256 `2c869beb1cbdc650ab950176deb8f96435ad07e2c599baeeb359d76ccebf49d0`
- `/home/srujan/zee-ocr-finder/results/dubuzz_recovery_full_120dpi.json` — SHA256 `4939156a7f715ef39076cbec9b0f4bf8b92d1ae5a2107b7fee4472dc550504d7`
- `/home/srujan/zee-ocr-finder/results/etisalat_recovery_full_120dpi.json` — SHA256 `d6265243322738192c044fcc1d6d18564ce155c627b01048fbd721262b72dc38`
- `/home/srujan/zee-ocr-finder/results/scanned_recovery_aggregate_scorecard.json` — SHA256 `f30799ac19448efdb60020e5eaab9907c5a6c2cb336cac8f182f509d5096727d`
- Per-contract `.scorecard.json` files and `.log` files are in the same directory.

Adwise elapsed throughput improved **46.924176×** versus the original failed run. This is a measured timing comparison, not a claim of equivalent extraction quality.

## 4. Combined 12-contract arithmetic

Two explicitly separated measurements are retained:

- **Raw pipeline output:** 139 FOUND + 25 NOT_PRESENT + 4 UNCERTAIN = 168 slots; **139/168 = 82.738095%** coverage.
- **Current direct-v2 + W6/W7-adjudicated candidates:** 131 FOUND + 35 NOT_PRESENT + 2 UNCERTAIN = 168 slots; **131/168 = 77.976190%** coverage.

These corrected figures replace all previous “overall accuracy” claims. They remain coverage, not semantic accuracy. W4 has accepted the whole 168-slot package and direct C3 has passed; residual semantic risks are listed below rather than converted into an accuracy score.

## 5. Reproduction commands

### Direct text

```bash
cd /Users/srujansai/Desktop/ZEE/contract_ocr
python3 -m unittest tests.test_recovery_direct tests.test_recovery_manifest tests.test_scanned_recovery -v
python3 backend/run_direct_recovery.py \
  --output backend/direct_text_recovery_verify.json \
  --manifest backend/recovery_sample_manifest_verify.json
cmp backend/direct_text_recovery_results_v2.json backend/direct_text_recovery_verify.json
python3 backend/provenance_scorer.py backend/direct_text_recovery_verify.json
```

### Scanned GPU

Use one process at a time. The full execution used sequential Adwise → Dubuzz → Etisalat runs; no duplicate GPU jobs were launched.

```bash
ssh -i ~/.ssh/vinay_ocr_rsa -o StrictHostKeyChecking=no srujan@100.105.243.101
export PYTHONPATH="$HOME/zee-ocr-finder:$HOME/zee-ocr-finder/backend"
PY="$HOME/zee-ocr-venv/bin/python"
RUNNER="$HOME/zee-ocr-finder/backend/run_scanned_gpu_recovery.py"
OUT="$HOME/zee-ocr-finder/results"
"$PY" "$RUNNER" --pdf "$HOME/zee-ocr-finder/Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26.pdf" \
  --output "$OUT/adwise_recovery_verify.json" --dpi 120 --timeout 180 --num-predict 1600
```

Repeat with the Dubuzz and Etisalat source paths and distinct output names. The runner refuses to overwrite an existing output unless explicitly told to do so.

## 6. Workers and verification state

- Worker A `ses_d8b736545ffe4j41pUhXiMGA5I`: independent baseline arithmetic — complete.
- Worker B `ses_d8b736545ffdmSIVo17SmwRHvG`: scanned diagnostics and isolated runner — complete; 20 original mock tests plus one schema regression added.
- Worker C2 `326f5026-e607-49ee-af45-fb7dbeb685d4`: verified all 99 prior FOUND values structurally/source-supported but returned FAIL on an added exact-baseline-parity criterion and semantic issues; its report is preserved, not treated as acceptance.
- Worker C3 `ses_d850cb879ffeD57L3wum2G0lD6`: initial direct-v2 review FAIL isolated to Parimala/Mediacorp source ordering; full re-review of corrected `49a97a90…` pair — **PASS**, `ISSUES 0 {}` / `OVERALL PASS`. Report: `/Users/srujansai/Desktop/ZEE/contract_ocr/docs/recovery/WORKER_C3_DIRECT_V2_VERIFICATION_SOURCE_ORDER_FIX.md`.
- Worker D `ses_d8500e824ffesXKe67teJYA3xz`: independent full-scanned review — timed out without a verdict; no acceptance inferred.
- Worker W7 `103d03fb-5384-4ed8-b638-b39a15ed66e2`: W6 Round 3 independent verification — **ACCEPT**, all 42 slots and controls pass.
- Worker W4 `5605b313-8516-4c72-9c3e-8b3fd4d73741`: integrated controls on the W6 Round 3 candidates — **ACCEPT**, 21/21 pass; L0 reproduced the validator and hashes. Report: `/Users/srujansai/Desktop/ZEE/contract_ocr/recovery_002/w4_negative_controls/w6_round3_integrated_acceptance.json`.
- Full scanned background shell: `sh_27af200ad001SpyUy5XuQDdaQI` — completed.

No Nilesh process was killed or modified. Nilesh's GPU PIDs observed during recovery were `1247765` and `1247768`. No UI work or external contact/send was performed.

## 7. Remaining accuracy gaps and next action

1. **Independent semantic acceptance is not yet complete.** FOUND coverage and model confidence are not legal accuracy or hallucination rates. A zero-hallucination claim is not made.
2. Direct coverage remains low for `holdback` (3/9), `yt_channels` (2/9), `name_of_sub_licensee` (5/9), and `excluded_rights` (6/9). Other values still require legal review for attribute-to-clause correctness even when textually supported.
3. Scanned semantic review must check every consolidated value against the cited page image, especially `excluded_territory`, `holdback`, `excluded_rights`, `name_of_sub_licensee`, and `yt_channels`.
4. Vinay's newer **≥90% accuracy** target is **not established** by 82.7381% raw combined coverage, 77.9762% adjudicated combined coverage, or 90.4762% raw scanned coverage. A labeled ground-truth evaluation is still required.
5. The Vinay sample pack, Surya OCR/Docling/pdfplumber/Datalab engine comparison, RAG-RL post-extraction verification, and basic UI are queued follow-up work, not completed deliverables in this return.

**Next action:** preserve the hash-pinned acceptance package and proceed to the separately governed labeled-accuracy, engine-comparison, sample-pack, and UI lanes. Direct C3 and scanned W7/W4 have passed; Worker D timed out and is not counted as verification. No Theme A product-completion or ≥90%-accuracy claim is made by this recovery return.
