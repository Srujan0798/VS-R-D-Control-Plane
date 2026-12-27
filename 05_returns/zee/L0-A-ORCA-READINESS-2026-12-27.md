# L0-A ORCA Readiness — ZEE Theme A

**Date:** 2026-12-27  
**Status:** `SOURCE_RECONSTRUCTED` (baseline only); TA-V1.5 execution `NOT_STARTED` because the L1-A contract file is absent.  
**Workspace:** `/Users/srujansai/Desktop/ZEE`

## Authority and scope

Read the L0-A brief and required dispatch/governance files, including the L0 charter (§3), owner directive (§2 P1), L2 Theme A order, and Orca fleet stand-up order. The ZEE workspace has no applicable `AGENTS.md`. `L1-A-CONTRACT-2026-12-27.md` was checked and is missing at the specified outbox path. The brief conditions worker decomposition on that contract arriving; no workers were started and no contract changes were made.

Project baseline inspection only. No production action, cut-over, engine edit, external contact, or push was performed. `type_of_rights` remains empty / `BLOCKED_ON_VINAY`; human-gold correctness remains `NOT MEASURED (0/168)`.

## Artifacts and hashes

| Artifact | Finding | SHA-256 |
|---|---|---|
| `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_draft_2026-12-26.csv` | 211 data rows, 51 columns | `d22693b275a389b2e52d1d3ec16c7dafdf2b43ba5c6536db8a57ba8a2ad51b0e` |
| `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_v2_2026-12-27.csv` | 211 data rows, 51 columns; **byte-identical** to Dec 26 draft | `d22693b275a389b2e52d1d3ec16c7dafdf2b43ba5c6536db8a57ba8a2ad51b0e` |
| `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_ocr_draft_2026-12-27.csv` | 152 data rows, 51 columns | `77b7262dffdf251b70f75b418c4079ff01d06ac72553f95d269a4b46fee8dc8c` |
| `outputs/l2_1423/theme_a_product/release/RELEASE_MANIFEST.json` | TA-V1.4 manifest; 150 listed files | `23f231b643c636d677cdd157793fd15cdef606e57b9261c48ff4002476b37913` |
| `_inbox_from_L2/2026-12-27_PROTOCOL_DROP/MANIFEST.sha256` | 8 manifest lines; all 8 entries verify | `a3299920a48a80751e39b37a88604d45da6b4d355eec6432fba0ac8c1a5fb1e1` |

## Baseline gaps verified

- Title-level data row 85 (`Kshatriya`) has `Subtitling=yes`, but its cited p.19 span is a row containing title, language, a `yes`, territory and dates without a column label; it does not semantically establish Subtitling. Row 139 (`Baal Shiv`) has `Dubbing=yes`, `Subtitling=no`, while its cited p.2,5 span is only the licensed-content title, episode count and fee. These values are unsupported by the current cited spans. Both rows in the dated v2 are unchanged from the Dec 26 draft.
- Prior L1-A verification records the three fragmentary-token cases `kind_of_licensed_rights=TVOD`, `name_of_sub_licensee=Picture`, and `excluded_territory=India`, with evidence previews equal to each token. Its recorded weakest attribute hit rates are `yt_channels=22.2%`, `holdback=33.3%`, and `name_of_sub_licensee=55.6%`. These are prior verified baseline figures, not rerun in this readiness check.
- The 2026-12-27 OCR draft is separate from the 211-row master draft. The companion coverage memo records Adwise 106/160 titles with Material Language alignment unresolved, Dubuzz 15/17, and Etisalat p.24–25/30 with no titles added due to low-confidence/illegible rows. These remain open for column-aware recovery and human review; no illegible title should be inferred.
- The human-gold worksheet at `outputs/l2_1423/theme_a_product/evidence/v1.4/human_gold_review/review_worksheet.csv` has 168 rows. `correct_value` and `reviewer_verdict` are empty across all rows; accuracy remains NOT MEASURED (0/168).
- A semantic value-in-span check is still needed in addition to geometry/bbox coverage. The prior L1-A return explicitly notes that the earlier 101/101 provenance score measured span/form/geometry and did not test whether the span supports the extracted value.
- `_inbox_from_L2/2026-12-27_PROTOCOL_DROP/MANIFEST.sha256` has 8 entries (not the 7 entries recorded in an earlier L1-A return). All entries passed `shasum -a 256 -c` in this run.

## Commands and exit status

| Command | Exit | Result |
|---|---:|---|
| Python byte/hash/CSV inspection of the three title-level CSVs | 0 | Dec 26 draft and dated v2 have identical 191,513-byte contents and SHA; 211 rows each. OCR draft has 152 rows. |
| `python3 outputs/l2_1423/theme_a_product/tools/verify_release_tree.py outputs/l2_1423/theme_a_product/release` | 0 | TA-V1.4; 150/150 listed files verified; zero missing/mismatched files; manifest file count and byte total match. |
| `(cd _inbox_from_L2/2026-12-27_PROTOCOL_DROP && shasum -a 256 -c MANIFEST.sha256)` | 0 | 8/8 entries OK. |
| `outputs/l2_1423/theme_a_product/release/run_tests.sh` | 0 | Python 3.14.3. The release has no `tests/` directory, so pytest was skipped. Locator metric: 12 runs, 195 rows, 194/195 quote-in-rect checks (99.49%); one miss. Runner skipped E2E (`E2E=0`). This is locator geometry/quote containment, not semantic support or human-gold accuracy. |
| `python3 -m pytest outputs/l2_1423/theme_a_product/tests -q` | **1** | **130 passed, 2 failed**, 5 warnings, 116.45s. `test_extract_text_layer`: generated `result_sha256` `b3a6ce8e…` differs from pinned audit `2df6a18c…`. `test_regression`: 14 run directories found where the assertion expects 12. No code was changed. |
| TA-V1.4 release-tree verifier rerun after release test runner | 0 | 150/150 declared files still verify. The runner generated two unlisted files under release `evidence/`: `run_20261227T091010Z.log` (SHA `19a400463e8c687fef13c4ad1cb4a9f6c85042a1121127a76e47a821cd3f6d52`) and `locator_accuracy_release.json` (SHA `c7af30bffc9cbca8b244f4874a7a36e68464315a8f7f22d803bcddb7680a51b2`). Manifest verification permits extras and still passes. |

The run runner evidence file is `outputs/l2_1423/theme_a_product/release/evidence/run_20261227T091010Z.log`. The locator output is `outputs/l2_1423/theme_a_product/release/evidence/locator_accuracy_release.json`.

## Next action / blocker

L1-A must deliver `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-A-CONTRACT-2026-12-27.md` (or route the contract through Orca mail). On arrival, read the complete contract, derive bounded task IDs and acceptance checks, then dispatch only genuinely useful workers supported by the runtime. Until then, no TA-V1.5 implementation or worker count is claimed. Open gates remain: semantic provenance re-anchoring, fragmentary-token handling and weakest attributes, scanned annexure recovery, 168 human-gold labels, Vinay's `type_of_rights` vocabulary, and owner-gated TA-V1.3→V1.4 cut-over/G21.

## Skill/runtime use

Applied installed catchup/readchk/factchk/mandela/ssotize/verification guidance for state-grounded inspection, validation independence, and evidence before claims. South's `scripts/skill_catalog_guard.py` is not present in this workspace; no such script was run. No worker or Orca mail invocation was performed because the contract trigger is unmet.
