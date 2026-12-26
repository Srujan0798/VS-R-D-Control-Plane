# L0 Theme A — Provenance Recheck (FOUND slots only) — 2026-12-17

**Status: PARTIAL**
Generated (IST): 2026-12-17 23:05. Deadline referenced: 10:00 IST 18 Dec 2026 — returned well ahead of deadline.
Executed by: OpenCode failover session (Claude lane sessions were down with ECONNREFUSED).

## Scope

Re-check of **already-FOUND Theme A slots only**, as recorded in the L0 acceptance inputs
(`outputs/theme_a_l0_2026-12-15/final_acceptance/accuracy_metrics_current.json` — read-only, not modified).

- FOUND rows re-checked: **131** (Direct **101**, Scanned **30**)
- Non-FOUND rows (37): **untouched, no values invented**
- Labels unchanged: **NEW_CORRECT 4, CONFLICT_W2 8, UNRESOLVED 0**
- **42/42** scanned semantic grade remains a separate metric; it is **not** merged with **131/168** FOUND coverage, and no new semantic score is claimed here.
- No OCR engine was run. No stored values were invented. Theme B not started. NEXT_HYPOTHESIS.txt not opened.

## Result counts (from `recheck_summary.json` only)

| Result | Count |
|---|---|
| PASS | 95 |
| FAIL | 6 |
| UNVERIFIED_SCANNED_IMAGE | 30 |
| **Total FOUND rows** | **131** |

- **PASS**: stored value is contained in the recorded PDF page's extracted text (Direct rows).
- **FAIL (6)**: strict page-text containment failures — the stored string is **not** contained in the recorded page's text. These are recorded findings against the provenance claim, **not a new accuracy score**. No labels were changed and `accuracy_metrics_current.json` was not edited; adjudication of these 6 is L2's call. Per-row notes distinguishing recomposition/consolidation/paraphrase artifacts from wrong-page cases are inside the batch files.
- **UNVERIFIED_SCANNED_IMAGE (30)**: all 30 Scanned FOUND rows landed on image-only pages (text extraction empty in both reading orders). Per instruction they are recorded, **not** marked FAIL, and no new OCR was run.

## Batch files (bytes final; do not overwrite)

Directory: `/Users/srujansai/Desktop/ZEE/outputs/theme_a_provenance_recheck_2026-12-17/`

| File | Rows | sha256 |
|---|---|---|
| `batch_001.json` | 25 | `a41cead1818ac0ccf160a1b65d58ddec296bfc99637ff04e80b2567fba178d41` |
| `batch_002.json` | 25 | `315faf3d97733fd17c6d2f14cae1b7b734ce6ebf53ae3b56cd85ecbec7e73275` |
| `batch_003.json` | 25 | `50439e221851be67a84a31b284ed6062876544c77a7486886521648c647aa7b0` |
| `batch_004.json` | 25 | `2d09b0949e1909c020524e728fabc3adc93b7db815fe3f7bcbb24a2aa5518808` |
| `batch_005.json` | 25 | `686f5427515e3f16aaf9a8342a5292b4146cd7f1b4ad80a0494c0849fdd49923` |
| `batch_006.json` | 6 | `a3aaed14f11726994869c172a892d155e561556d1871c136ecad87efbef28feb` |

Also in that directory: `recheck_summary.json` (counts + batch sha256, generated 2026-12-17T23:05:58+05:30).

Each row carries: `slot_id` (`<pdf_sha256>:<attribute>:<page>`), `source_class` (direct/scanned), `contract`, `pdf`, `pdf_sha256`, `page`, `bbox`, `stored_value`, `result`, plus `note` on the 6 FAIL rows.

## Method

- Source PDFs: `contract_ocr/samples/` (all present; the three Scanned vendor sha256 values match those recorded in the W6 corrected candidate files).
- Page text: poppler `pdftotext`, two reading orders (default and raw).
- Containment: whitespace-insensitive, NFKC-casefolded comparison of stored value against the recorded page's text. PASS requires containment in the recorded page.
- Scanned rows on pages with empty extraction → `UNVERIFIED_SCANNED_IMAGE` (never FAIL on empty extraction).
- pdftotext bbox-region cropping proved unusable on these Docusign-generated PDFs (empty crops even on known-PASS rows), so verdicts rest on full recorded-page text only; recorded bboxes are carried through unchanged.

## Why PARTIAL

- All 131 FOUND rows are recorded across 6 batches (5 × 25 + 6).
- PARTIAL because the 30 Scanned rows remain `UNVERIFIED_SCANNED_IMAGE` (image-only pages, no OCR permitted this round) and the 6 Direct strict-containment FAILs await L2 adjudication. No 131/131 provenance claim is made by this recheck.

## Constraints honored

- `accuracy_metrics_current.json`, Direct v4, OLD-v2, `POST_FREEZE_12_ADJUDICATION.md`: read-only where touched at all; not modified.
- Nothing added to the Nilesh handoff zip (`handoff_nilesh_2026-12-17/`); no zip rebuilt.
- No messages sent to any agent or human; no medical files; no MediaCell send; NEXT_HYPOTHESIS.txt not opened; Theme B not launched.
