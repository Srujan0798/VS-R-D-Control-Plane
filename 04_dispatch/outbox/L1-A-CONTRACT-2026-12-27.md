# L1-A Complete Version Contract — `TA-V1.5-MASTER-RIGHTS-AND-PROVENANCE`

- **Contract ID:** `TA-V1.5-MASTER-RIGHTS-AND-PROVENANCE`
- **Date:** `2026-12-27 IST`
- **Priority:** `P1` (parallel with Theme B `P0` per directive `15_` §2 and `01_portfolio/L2_ACTIVE_ORDER.md` §0i; **do NOT modify Theme B files, branches, or services**)
- **From:** `L1-A` — ZEE Theme A (Contract OCR) Product Owner (`orca_session_id:7ce4d23a-d1ab-4f31-aeb6-82b7ce7c3eb3`)
- **To:** `L0-A` — ZEE Theme A Execution Lead (`orca_session_id:e888b198-a24c-4870-8720-5d63f40af4fd`, workspace `/Users/srujansai/Desktop/ZEE`)
- **Authority:** `00_START_HERE.md`, `08_prompts/ROLE_CHARTERS_2026-12-27.md` (§2/§3), `04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md`, `12_OWNER_ULTIMATE_L2_L1_L0_HACK7_EXECUTION_AND_COMMERCIALIZATION_OVERRIDE_2026-12-25.md`, `15_OWNER_ULTIMATE_EXECUTION_AND_CONTINUOUS_EVOLUTION_DIRECTIVE_2026-12-27.md` (§2 P1), `21_HARNESS_MIGRATION_AND_MODEL_AGNOSTIC_OPERATION_2026-12-27.md` (§7 #4, #5), `04_dispatch/outbox/L2-ORDER-L1-A-2026-12-27.md`, Record 27 (25 Dec 16:05 IST Vinay call), Nilesh 23 Dec WhatsApp, Vinay 18 Dec WhatsApp.
- **L0-A Completion Return Path:** `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0-A-TA-V1.5-COMPLETION-2026-12-27.md` + Orca mail reply/status to `orca_session_id:7ce4d23a-d1ab-4f31-aeb6-82b7ce7c3eb3`.

---

## 0. Hard Limits & Honesty Locks (Non-Negotiable)

1. **Zero production touch:** Live VaultStack PC `TA-V1.3` (`https://afe7-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app`) stays completely untouched. No deploy, restart, cut-over, rollback, or Gate G21 execution without explicit owner authorization.
2. **Engine lock honored:** Keep `outputs/l2_1423/theme_a_product/product/contract_extractor/{decide.py,pipeline.py,extract.py,typers.py}` untouched (dirty working tree locked by 26 Dec 22:37 IST decision in `TASK_SUMMARY.md`). Fragmentary-token fixes go in `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/` producing a new versioned results artifact (`v3`), preserving `v2` and original `provenance_scorer.py`.
3. **Immutable originals preserved:** Do **NOT** overwrite or delete `master_rights_table_title_level_draft_2026-12-26.csv`, `master_rights_table_title_level_ocr_draft_2026-12-27.csv`, `master data rights.xlsx`, or any source PDF/ZIP.
4. **Honesty locks:**
   - `type_of_rights` stays empty (`""`, `BLOCKED_ON_VINAY`) on every row. Do NOT infer or populate it.
   - Human-gold accuracy stays `NOT MEASURED` (`review_worksheet.csv`: `0/168` filled). Do NOT populate `correct_value` or `reviewer_verdict` with AI/model output.
   - Never claim `"provenance clean"` or `"100% accurate"` unless the deterministic semantic value-in-span verifier passes on disk with saved evidence.
   - Never invent illegible titles in scanned PDFs.
5. **Security & external boundaries:** Zero credentials/keys/tokens printed or copied. No `git push`. No external contact with Vinay, Nilesh, or Harshil. No fabricated worker counts, metrics, or exit codes.
6. **Theme B isolation:** Do NOT touch `/Users/srujansai/Desktop/ZEE/video_finder/`, Theme B branches, outputs, or services.

---

## 1. Verified Baseline & Disk Truth

L1-A verified the following artifacts directly on disk (reconciled with `L0-A-ORCA-READINESS-2026-12-27.md`, 6,895 B, SHA-256 `898eaf8d01781d218f1d369f58d7c84cfacece5a05160f18141995db9f8cb7df`):

| Artifact | Path | Verified Size / Shape | SHA-256 / State |
|---|---|---|---|
| 26 Dec direct-text title-level draft (**IMMUTABLE — DO NOT OVERWRITE**) | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_draft_2026-12-26.csv` | `191,513` B, 212 lines (header + 211 rows × 51 cols) | `d22693b275a389b2e52d1d3ec16c7dafdf2b43ba5c6536db8a57ba8a2ad51b0e` |
| Existing `v2` CSV (**FALSE ARTIFACT — Protocol `21_` §7 #4**) | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_v2_2026-12-27.csv` | `191,513` B, 212 lines (Dec 27 05:08) | `d22693b275a389b2e52d1d3ec16c7dafdf2b43ba5c6536db8a57ba8a2ad51b0e` (**byte-identical to 26 Dec draft**; prior Paseo L0-A canceled mid-turn) |
| Title-level draft builder | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/build_title_level_draft.py` | `35,153` B, 796 lines | Baseline reference (leave untouched; build new `v2` generator) |
| 27 Dec OCR draft (**IMMUTABLE — DO NOT OVERWRITE**) | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_ocr_draft_2026-12-27.csv` | `155,949` B, 153 lines (152 rows: Adwise 106/160, Dubuzz 15/17, Etisalat 31 from pp.26 & 31) | `77b7262dffdf251b70f75b418c4079ff01d06ac72553f95d269a4b46fee8dc8c` |
| Master schema source | `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/spreadsheet/master data rights.xlsx` (also in `ZEE/_inbox_from_L2/2026-12-25_VINAY_CONTRACTS_AND_RIGHTS/`) | 47 verbatim headers / 100 rows; zero `type_of_rights` in 324 shared strings | `f5f01ee2eaba21c10d0c412cde5c84ea1db8cd5e0b5618e00e94017c676c966f` |
| Direct-text 14-attribute scorecard baseline | `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/direct_text_recovery_results_v2.scorecard.json` | 9 contracts, 126 slots, 101 found (80.2%), `provenance_compliance_pct: 100.0`, `hallucination_risk_count: 3` (`FWD/kind_of_licensed_rights="TVOD"`, `Lionsgate/name_of_sub_licensee="Picture"`, `Kable One/excluded_territory="India"`) | Weakest attrs: `yt_channels` 22.2%, `holdback` 33.3%, `name_of_sub_licensee` 55.6%, `excluded_rights` 66.7%, `excluded_territory` 77.8% |
| Direct-text scorer baseline (**PRESERVE**) | `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/provenance_scorer.py` | `7,823` B, 191 lines | Geometric/field-presence checks only — no semantic value-in-span check |
| Product repo baseline | `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product` | Branch `ta-v1.4`, HEAD `a46b86a00c6e7eb5df06e8e5bcde82fe1208f964`, tag `ta-v1.4` → `43c5684d`; 8 modified tracked files (`App.tsx`, `AttributeTable.tsx`, `PdfViewer.test.tsx`, `PdfViewer.tsx`, `decide.py`, `typers.py`, `build_release.py`, `gate_checks.py`) | Release manifest `23f231b643c636d677cdd157793fd15cdef606e57b9261c48ff4002476b37913` (150/150 OK); `runs/` has 14 dirs (12 contracts + 2 synthetic `TA-5B56FB4BC831259B`, `TA-A42BAAC52462CE66`) per `AUDIT_REPORT_THEME_A_2026-12-27.md` |
| Readiness test evidence (`L0-A`) | `outputs/l2_1423/theme_a_product/release/evidence/run_20261227T091010Z.log` & `locator_accuracy_release.json` | `run_tests.sh` exit 0 (194/195 quote-in-rect, 99.49%, 1 miss; `E2E=0`, no `tests/` in release); `pytest` exit 1 (**130 passed, 2 failed**: `test_extract_text_layer` `b3a6ce8e…` vs `2df6a18c…`, `test_regression` 14 vs 12) | Logs: `19a400463e8c687fef13c4ad1cb4a9f6c85042a1121127a76e47a821cd3f6d52`, `c7af30bffc9cbca8b244f4874a7a36e68464315a8f7f22d803bcddb7680a51b2` |
| Human-gold review worksheet | `outputs/l2_1423/theme_a_product/evidence/v1.4/human_gold_review/review_worksheet.csv` | `52,946` B, 168 rows | `600025ee25bbeb7276b4ad902411826ee43db9d642be09b543208240626d1d02` (`correct_value` 0/168, `reviewer_verdict` 0/168) |
| ZEE protocol drop manifest (**Protocol `21_` §7 #5 RESOLVED**) | `/Users/srujansai/Desktop/ZEE/_inbox_from_L2/2026-12-27_PROTOCOL_DROP/MANIFEST.sha256` | `1,021` B, 8 lines (Dec 27 03:31) | `a3299920a48a80751e39b37a88604d45da6b4d355eec6432fba0ac8c1a5fb1e1` — `shasum -a 256 -c` **8/8 OK** (7 original 01:33 files + 03:31 alias `00_OWNER_…` byte-identical `b1745962…` to `15_OWNER_…`) |

---

## 2. Work Packages (WP1–WP5) & Acceptance Criteria

Decompose WP1–WP5 into **5–7 genuinely useful bounded parallel workers** inside `/Users/srujansai/Desktop/ZEE` (native subagents and/or `orca orchestration worker-start --environment local --worktree current`). Report real worker IDs, assigned WPs, outputs, and states — never fabricate counts.

### WP1 — Genuinely New Title-Level Master Rights Table `v2` & Per-Cell Provenance Sidecar
- **Goal:** Replace the false byte-copy `master_rights_table_title_level_v2_2026-12-27.csv` (`d22693b2…`) with a genuinely regenerated, source-verified `v2` table built deterministically from the 9 direct-text PDFs in `/Users/srujansai/Desktop/ZEE/contract_ocr/samples/` (keeping the 26 Dec draft untouched).
- **Generator script:** `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/tools/build_master_rights_v2.py` (or inside `ZEE/contract_ocr/`). Record exact path and SHA-256.
- **Outputs:**
  1. `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_v2_2026-12-27.csv` — 211 data rows + header, 51 cols (47 verbatim xlsx headers + `type_of_rights` + 3 provenance cols). **SHA-256 MUST NOT equal `d22693b2…`.** Note replacement of the Dec 27 05:08 false copy in the memo.
  2. `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_v2_provenance_2026-12-27.jsonl` — one JSON record per asserted cell (`yes`, `no`, and key metadata fields): `{row_index, product_id, column, value, source_pdf, page, verbatim_quote}`.
  3. `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_v2_memo_2026-12-27.md` — cell-level diff vs 26 Dec draft, counts of `yes` / `no` / `NOT_MEASURED` / empty `type_of_rights`, and PDF reconciliation notes.
- **Mandatory verified corrections (from L1-A primary PDF inspection):**
  1. **Row 85 (`Kshatriya`, RDC p.19 row 70):** Re-anchor to exact verbatim p.19 text (`70 / Kshatriya / Hindi / English only / Worldwide / Yes / 22-Sept-26 / 21-Sept-29 / Sunny Deol,Sanjay Dutt,Dharmendra,Vinod Khanna`) with explicit column mapping so `Subtitling="yes"` (`English only`), `Territory | WW="yes"` (`Worldwide`), and Clip Rights `Yes` are all semantically supported by p.19 verbatim text (fixing the dropped `Yes` / missing Subtitling label in the draft span).
  2. **Row 139 (`Baal Shiv`, Siddharth Broadcasting):**
     - **Fix factual legal error:** The 26 Dec draft set `Territory | WW="yes"`, contradicting Siddharth PDF p.1 verbatim `"Territory"` → `"India only"`. Change `Territory | WW` to `"no"` with verbatim p.1 quote `"Territory: India only"`.
     - **Re-anchor `Dubbing="yes"`** to verbatim p.2 quote: `"Language of Dubbing Rights (if applicable): Dubbed in Odia language. It is agreed that the dubbing shall be done at Licensee’s own cost with recourse to the Licensor."`
     - **Re-anchor `Subtitling="no"`** to verbatim p.2 quote: `"Languages of Subtitling Rights (if applicable): Not permitted"` (plus p.3 `"not dub, translate, or subtitle..."`).
     - Update `provenance_page` to `"1, 2, 3, 5"` (or `"1, 2, 5"` matching cited pages) and ensure `provenance_quoted_span` and JSONL sidecar carry verbatim PDF quotes covering every asserted cell. (If `Satellite="yes"` is also asserted from p.1 `"non-exclusive Satellite Pay TV Rights"`, cite verbatim p.1 quote and log the addition in the diff memo.)
  3. **Rows 170–193 (`Alpha Pictures`, 24 rows — newly surfaced L1-A defect):** All 24 rows in the 26 Dec draft assert `Territory | WW="yes"`, while `provenance_quoted_span` (`"{sr}. {title} | YOR {yor} | {lang}"`) never mentions Worldwide or Territory. Re-anchor all 24 rows with verbatim p.2 (`"Licensed Territory: Worldwide"`) and/or p.23 (`"Territory/ies: Worldwide"`) quote alongside each p.23 title schedule entry.
  4. **All 211 rows:** Audit every asserted `yes`/`no` cell across all 9 direct-text PDFs (including Lionsgate `"Worldwide Except India"` / `"Worldwide Except China, Hong Kong and Macau"`, Kable One `"Worldwide including India"`, Saina Play, RDC rows 16–88, FWD, Mediacorp, Parimala) so 100% of asserted cells carry verbatim PDF support with zero ungrounded synthetic spans. Enforce `type_of_rights=""` on 211/211 rows and `NOT_MEASURED` on all unsourced cells.

### WP2 — Deterministic Semantic Value-in-Span Verifier (Geometric Coverage vs Semantic Support Split)
- **Goal:** Eliminate the false `"100% provenance compliance"` illusion where well-formed geometry/span presence hides unsupported or polarity-inverted values.
- **Deliverables:**
  1. `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/tools/semantic_provenance_verifier.py` + unit tests `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/tests/test_semantic_provenance_verifier.py` (pytest exit 0).
  2. `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/provenance_scorer_v2.py` (non-destructive; preserve original `provenance_scorer.py`).
- **Required separate metrics (never blended):**
  - `geometric_locator_coverage_pct` — valid page, bbox bounds, quote/span present verbatim in source PDF page text.
  - `semantic_value_in_span_support_pct` — asserted value and polarity semantically entailed by verbatim span:
    - rejects missing attribute mentions (e.g., `Subtitling=yes` with no subtitling token/column, `Dubbing=yes` with no dubbing clause, `Territory | WW=yes` with no territory/worldwide quote);
    - rejects polarity inversions (e.g., `"Not permitted"` supporting `"yes"`, `"India only"` supporting `Territory | WW="yes"`);
    - rejects degenerate/fragmentary spans (`evidence_text.strip().lower() == value.strip().lower()`, or missing operative clause context).
- **Mandatory verification runs (save JSON outputs to `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/`):**
  1. Untouched 26 Dec draft (`d22693b2…`): **MUST exit non-zero** and flag row 85 (`Kshatriya`), row 139 (`Baal Shiv` — Dubbing, Subtitling, AND `Territory | WW`), AND rows 170–193 (`Alpha Pictures`).
  2. `direct_text_recovery_results_v2.json`: **MUST flag all 3 fragmentary-token entries** (`FWD/TVOD`, `Lionsgate/Picture`, `Kable One/India`) and emit `semantic_value_in_span_support_pct < 100.0%` separately from `geometric_locator_coverage_pct = 100.0%`.
  3. New `master_rights_table_title_level_v2_2026-12-27.csv` + `master_rights_table_title_level_v2_provenance_2026-12-27.jsonl`: **MUST exit 0** with `100.0%` semantic value-in-span pass (**0 unsupported asserted cells**).

### WP3 — Fragmentary-Token Rejection (`TVOD`/`Picture`/`India`) & Weakest-Attribute Failure Audit
- **Goal:** Eliminate the 3 confirmed fragmentary-token hallucinations in `contract_ocr/backend/` and produce an evidence-backed classification of the 5 weakest attributes + 4 confirmed false negatives. **Do NOT edit frozen `theme_a_product/product/contract_extractor/{decide.py,pipeline.py,extract.py,typers.py}`.**
- **Deliverables:**
  1. New fragmentary-token rejection & full-clause recovery logic in `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/` producing `direct_text_recovery_results_v3.json` + `direct_text_recovery_results_v3.scorecard.json` (scored by `provenance_scorer_v2.py`) with `hallucination_risk_count: 0`:
     - **`FWD / kind_of_licensed_rights = "TVOD"`:** Recover full operative clause (p.1/p.2: `"EXCLUSIVE TVOD DIGITAL RIGHTS ... Google Play & iTunes"`) with verified bbox, OR downgrade honestly to `UNCERTAIN`/`NEEDS_REVIEW`.
     - **`Lionsgate / name_of_sub_licensee = "Picture"`:** Reject bare token `"Picture"`; verify against Lionsgate PDF whether a real sub-licensee entity exists, else downgrade honestly to `NOT_PRESENT`/`NEEDS_REVIEW`.
     - **`Kable One / excluded_territory = "India"`:** Inspect Kable One PDF pp.15–18 (schedule states `"Worldwide including India"`). Verify whether `"India"` is included rather than excluded; reject false `"India"` extraction with exact verbatim PDF quote proof.
  2. Weakest-attribute audit covering the 5 weakest attributes (`yt_channels` 22.2%, `holdback` 33.3%, `name_of_sub_licensee` 55.6%, `excluded_rights` 66.7%, `excluded_territory` 77.8%) across all 9 direct-text contracts, cross-referencing the 4 confirmed false negatives from `ZEE/contract_ocr/audit_theme_a/AUDIT_REPORT_THEME_A_2026-12-27.md` §6.1 (`FWD` exclusivity p.1, `Siddharth` dubbing_rights p.2, `RDC` specific_restrictions p.2, `FWD` subtitling_rights p.2).
     - Output: `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/TA_V15_WEAKEST_ATTRS_AND_FRAGMENT_AUDIT_2026-12-27.json` and `.md`.
     - Classify every non-FOUND slot strictly as one of: `GENUINE_ABSENCE_IN_PDF`, `FALSE_NEGATIVE_IN_EXTRACTOR`, `FRAGMENTARY_TOKEN_REJECTED`, `NEEDS_HUMAN_REVIEW`.

### WP4 — High-DPI Column-Aware Scanned-PDF Annexure Table Recovery (`v2` OCR Draft)
- **Goal:** Improve verifiable title recovery and column alignment on the 3 unique scanned PDFs in `/Users/srujansai/Desktop/ZEE/contract_ocr/samples/` (keeping `master_rights_table_title_level_ocr_draft_2026-12-27.csv` `77b7262d…` untouched).
- **Script location:** Save reproducible script inside `/Users/srujansai/Desktop/ZEE/contract_ocr/` (NOT `~/.hermes/cache/scratch/`). Record path and SHA-256.
- **Deduplication:** Deduplicate the 2 byte-identical `(1)` copies (`Dubuzz`, `Etisalat`) by SHA-256 so only 3 unique PDFs (`Adwise` 21 pp, `Dubuzz` 22 pp, `Etisalat` 32 pp) are processed.
- **Method:** 500–600 DPI rendering with column-aware slicing / ruling-line suppression / adaptive thresholding using locally available engines (Tesseract word boxes / RapidOCR / OpenCV projection — log exact versions and settings).
  - **`Adwise` pp.14–20:** Aim to raise verifiable title coverage above baseline `106/160` AND recover `Material Language` column alignment above baseline `56/152` across the OCR table.
  - **`Dubuzz` p.21:** Test 600 DPI + ruling-line suppression on the 2 unrecovered slots (`15/17 → up to 17/17` ONLY if genuinely legible).
  - **`Etisalat` pp.24–25 & p.30 (plus pp.26 & 31):** Benchmark high-DPI + adaptive threshold + RapidOCR/Tesseract; include ONLY rows passing explicit word-confidence / legibility thresholds. **NEVER invent illegible titles.**
- **Deliverables:**
  1. `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_ocr_v2_2026-12-27.csv` — 51 cols, `Comments` prefixed `OCR-DERIVED —`, `type_of_rights=""`, unsourced cells `NOT_MEASURED`.
  2. `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/title_level_ocr_v2_coverage_memo_2026-12-27.md` — before/after per-PDF row counts, `Material Language` fill count, per-page confidence stats, and unresolved/illegible slot counts.
  3. WP2 semantic verifier JSON run on `master_rights_table_title_level_ocr_v2_2026-12-27.csv`.

### WP5 — Record 27 UI & Reviewer Workflow Fixes + Automated Verification (Local Repo Only)
- **Goal:** Fix L1-A-identified UI/review defects and prove all Record 27 UI & reviewer asks with automated tests (**local repo only; zero deploy, zero prod touch, zero edits to `decide.py`/`pipeline.py`/`extract.py`/`typers.py`**).
- **Mandatory fixes in `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/frontend/src/components/AttributeTable.tsx`:**
  1. **Per-row comment isolation (line 54 defect):** Replace single shared `useState<string>('')` `reviewNote` with per-row state `Record<string, string>` keyed by `row.key` so typing a comment on one attribute never leaks across all 14 rows.
  2. **Record 27 [06:51–07:42] wording & separation:** Update flag button title/label to **"Flag for another opinion"** (explicitly distinct from OCR re-run). Verify `onReview(key, 'flagged', note)` persists via the review endpoint without invoking any extraction/OCR re-run.
- **Automated verification tests (`PdfViewer.test.tsx`, `AttributeTable.test.tsx`, backend review pytest, plus local Playwright E2E if installed):**
  - **U1:** Resizable viewer (`data-resizable="true"`, `style.resize === 'both'`).
  - **U2:** Scrollable PDF + page-jump form + click-field scroll centering (`computeScrollTarget`) + page 1 default render (no white screen when selection lacks full provenance).
  - **U3:** Ctrl+F / Cmd+F behavior reconciled and tested (verify keyboard handler vs native find, plus multi-page text-layer search match count & navigation; honestly note scanned 0-text PDFs return 0 matches).
  - **U4:** Full-page highlight actually renders `data-full-page="true"` and displays page number on photo-PDFs where rect geometry is unavailable.
  - **U5 / U6:** Per-row comment isolation across ≥2 fields, `"Flag for another opinion"` with comment persistence, multi-reviewer entries, and explicit proof (mock/route assertion or backend test) that flagging does **NOT** trigger OCR re-run.
  - **U7:** Previous runs pane rendered below export links and clickable via `onOpenRun`.
- **Required fresh commands & exit codes in L0-A return:**
  - `npm run test` (Vitest, 0 failed)
  - `npx tsc --noEmit` (exit 0)
  - `npm run build` (exit 0; record new local bundle filename + byte size + SHA-256; mark **NOT DEPLOYED**)
  - `python3 -m pytest tests/test_upload_guards.py tests/test_semantic_provenance_verifier.py` + review-workflow pytest (exit 0)
  - `python3 tools/gate_checks.py` (report honest exit code, G21 `NOT_TESTED`, and pre-existing `decide.py`/14-run baseline honestly — do NOT mask failures or mutate baseline silently).

---

## 3. L0-A Return Contract & Status Vocabulary

Write `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0-A-TA-V1.5-COMPLETION-2026-12-27.md` containing:
1. Per-WP status using protocol `15_` §5 vocabulary ONLY: `NOT_STARTED`, `SOURCE_RECONSTRUCTED`, `IMPLEMENTED`, `TESTED`, `INDEPENDENTLY_VERIFIED`, `STAKEHOLDER_REVIEW_READY`, `ACCEPTED`, `BLOCKED`, `FAILED`, `SUPERSEDED`.
2. Real worker roster: worker ID, runtime/mechanism, WP assigned, output path, completion state (0 fabricated counts).
3. Exact artifact paths, byte sizes, and freshly computed full `shasum -a 256` hashes (verifying `v2` CSV ≠ `d22693b2…`).
4. Exact commands run, exit codes, timestamps/run IDs, and log paths.
5. Before/after metrics table (WP1 cell counts & diff, WP2 geometric vs semantic percentages, WP3 fragment count & weakest-attr classification counts, WP4 OCR counts & `Material Language` fill, WP5 test/build/bundle stats).
6. Actual Hack7 / skills / tools invoked with exact commands and outputs (never just listed).
7. Explicit honest open gaps & owner gates (`type_of_rights` `BLOCKED_ON_VINAY`, human gold `NOT MEASURED 0/168`, `TA-V1.3→V1.4/V1.5` cut-over, G21 live recovery, dirty `decide.py`/`typers.py` revert vs re-baseline, 14-run vs 12-run `runs/` baseline contamination, Vinay 18 Dec OpenContracts/ContextGem/LexNLP reply, 5 real uploaded contracts disposition on VaultStack PC, Nilesh folder ZIP send).

Notify `L1-A` via Orca mail once `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0-A-TA-V1.5-COMPLETION-2026-12-27.md` is written and hash-verified:
```bash
/Applications/Orca.app/Contents/Resources/bin/orca orchestration send \
  --environment local \
  --to orca_session_id:7ce4d23a-d1ab-4f31-aeb6-82b7ce7c3eb3 \
  --type status \
  --subject 'L0-A TA-V1.5 Execution Return Ready for L1-A Review' \
  --body-file '/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0-A-TA-V1.5-COMPLETION-2026-12-27.md' \
  --report-path '/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0-A-TA-V1.5-COMPLETION-2026-12-27.md' \
  --json
```
