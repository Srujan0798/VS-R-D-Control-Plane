# Title-Level OCR DRAFT — Coverage Memo

**Theme A (ZEE Contract OCR) — 27 December 2026**  
**Status: DRAFT — non-gated. Not for production, gating, or licensing decisions.**  
**Companion to:** `master_rights_table_title_level_draft_2026-12-26.csv` (211 rows, SHA `d22693b2…ba8a2ad51b0e`), which was **not** modified and **not** merged into.

## 1. Deliverables

- OCR draft CSV: `master_rights_table_title_level_ocr_draft_2026-12-27.csv` — **152 data rows** + header, 51 columns (identical header to the 26 Dec draft).
- SHA-256: `77b7262dffdf251b70f75b418c4079ff01d06ac72553f95d269a4b46fee8dc8c`
- Coverage memo: this file.
- OCR text + per-page confidence: `/Users/srujansai/.hermes/cache/scratch/ocr/` (working files, not deliverables).
- Extraction/build scripts: `/Users/srujansai/.hermes/cache/scratch/ocr/extract_ocr.py`, `build_csv.py`, `memo.py` (working copies; no engine file touched).

**OCR-derived label:** every row's `Comments` begins `OCR-DERIVED —` and states the engine, PSM mode, DPI, schedule/annexure, and that the row came from an image-only page. No row is silently merged into the 26 Dec draft.

## 2. Scope and method

- Corpus: the 3 unique scanned PDFs in `/Users/srujansai/Desktop/ZEE/contract_ocr/samples/`:
  - `Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26.pdf` — 21 pages, one 1654×2338 full-page image per page.
  - `Dubuzz Event - REV_Executed.pdf` — 22 pages, one 1656×2339 image per page. The ` (1)` copy is byte-identical (same SHA-256) and was not re-OCR'd.
  - `Etisalat _ Final_2-compressed_Final.pdf` — 32 pages, 1,360 images (thin header/footer strips plus scans). The ` (1)` copy is byte-identical and was not re-OCR'd.
- All three have **0 characters** of text layer; every page is image-only. PyMuPDF 1.27.2 rendered pages; Tesseract 5.5.5 (`eng`, `--psm 6` survey at 300 DPI; `--psm 4`/`--psm 6` extraction at 400–500 DPI) produced the text.
- One row per title/movie where the OCR text yields a legible title. `Product ID` = title; `YOR` = year from the title line; `Material Language` = language token; `Start Date`/`End Date` = explicit dates only; `Star Cast` = cast text as OCR'd.
- **Default is `NOT_MEASURED`.** `no` is written only where the source explicitly negates a right. **No `no` was written**: no scanned page contains an explicit per-title negation that could be tied to a single column. `yes` is written only where the annexure heading/column explicitly grants the right (Dubuzz `OTT, YT, FB`; Etisalat AVOD/SVOD lists).
- `type_of_rights` left empty (``) as the nullable enum placeholder pending Vinay's vocabulary, matching the 26 Dec draft.
- Every row carries `provenance_source` (PDF filename), `provenance_page`, and `provenance_quoted_span` (the OCR line or normalized excerpt).
- No engine file was modified (`decide.py`, `pipeline.py`, `extract.py`, schema/parse modules untouched). No production bundle, deploy, or external contact. No PHI.

## 3. Per-PDF results

| PDF | Pages | Text layer | Pages OCR'd | Empty pages | Low-confidence pages (<70 mean word conf) | Min / mean conf | Rows | Pages with rows |
|---|---|---|---|---|---|---|---|---|
| Adwise ... (160 Hindi dubbed) | 21 | scanned (0 chars) | 21 | — | — | 76.8 / 86.8 | 106 | 14, 15, 16, 17, 18, 19, 20 |
| Dubuzz Event - REV_Executed | 22 | scanned (0 chars) | 22 | 22 | 21 | 35.3 / 88.5 | 15 | 21 |
| Etisalat _ Final_2-compressed_Final | 32 | scanned (0 chars) | 32 | — | 24, 25, 26, 27, 29, 30, 31, 32 | 22.9 / 76.1 | 31 | 26, 31 |
| **Total** | **75** | 3 scanned | **75** | 1 | 9 | — | **152** | — |

Notes: Annexure B title schedule, pp.14–20; terms/annexures A/C pp.1–13,21. Annexure program list on p.21; p.22 blank. Annexure A lists pp.24–26 and 30–31; p.27–29, 32 supplementary.

## 4. Per-page OCR confidence (300 DPI, psm 6 survey)

| # | PDF | Page | Chars | Words | Mean word conf | Flag |
|---|---|---|---|---|---|---|
| 1 | Adwise ... (160 Hindi dubbed) | 1 | 1742 | 279 | 85.94 | ok |
| 2 | Adwise ... (160 Hindi dubbed) | 2 | 2255 | 359 | 93.00 | ok |
| 3 | Adwise ... (160 Hindi dubbed) | 3 | 1332 | 235 | 83.46 | ok |
| 4 | Adwise ... (160 Hindi dubbed) | 4 | 3355 | 534 | 93.06 | ok |
| 5 | Adwise ... (160 Hindi dubbed) | 5 | 4325 | 697 | 93.26 | ok |
| 6 | Adwise ... (160 Hindi dubbed) | 6 | 3885 | 669 | 91.41 | ok |
| 7 | Adwise ... (160 Hindi dubbed) | 7 | 3172 | 505 | 92.12 | ok |
| 8 | Adwise ... (160 Hindi dubbed) | 8 | 4219 | 652 | 93.12 | ok |
| 9 | Adwise ... (160 Hindi dubbed) | 9 | 4126 | 629 | 93.61 | ok |
| 10 | Adwise ... (160 Hindi dubbed) | 10 | 3963 | 655 | 94.95 | ok |
| 11 | Adwise ... (160 Hindi dubbed) | 11 | 3933 | 618 | 93.98 | ok |
| 12 | Adwise ... (160 Hindi dubbed) | 12 | 3383 | 565 | 93.66 | ok |
| 13 | Adwise ... (160 Hindi dubbed) | 13 | 2163 | 359 | 90.18 | ok |
| 14 | Adwise ... (160 Hindi dubbed) | 14 | 1561 | 295 | 82.60 | ok |
| 15 | Adwise ... (160 Hindi dubbed) | 15 | 1931 | 327 | 76.85 | ok |
| 16 | Adwise ... (160 Hindi dubbed) | 16 | 2327 | 376 | 78.94 | ok |
| 17 | Adwise ... (160 Hindi dubbed) | 17 | 2498 | 424 | 77.27 | ok |
| 18 | Adwise ... (160 Hindi dubbed) | 18 | 2296 | 384 | 77.21 | ok |
| 19 | Adwise ... (160 Hindi dubbed) | 19 | 2056 | 350 | 77.68 | ok |
| 20 | Adwise ... (160 Hindi dubbed) | 20 | 1807 | 323 | 78.49 | ok |
| 21 | Adwise ... (160 Hindi dubbed) | 21 | 665 | 119 | 82.10 | ok |
| 22 | Dubuzz Event - REV_Executed | 1 | 1346 | 227 | 85.59 | ok |
| 23 | Dubuzz Event - REV_Executed | 2 | 1379 | 189 | 77.47 | ok |
| 24 | Dubuzz Event - REV_Executed | 3 | 2076 | 377 | 87.71 | ok |
| 25 | Dubuzz Event - REV_Executed | 4 | 1819 | 342 | 81.84 | ok |
| 26 | Dubuzz Event - REV_Executed | 5 | 3365 | 524 | 93.22 | ok |
| 27 | Dubuzz Event - REV_Executed | 6 | 3271 | 516 | 94.76 | ok |
| 28 | Dubuzz Event - REV_Executed | 7 | 3148 | 491 | 94.63 | ok |
| 29 | Dubuzz Event - REV_Executed | 8 | 3153 | 495 | 93.74 | ok |
| 30 | Dubuzz Event - REV_Executed | 9 | 3410 | 519 | 92.46 | ok |
| 31 | Dubuzz Event - REV_Executed | 10 | 3031 | 496 | 93.85 | ok |
| 32 | Dubuzz Event - REV_Executed | 11 | 2588 | 429 | 93.41 | ok |
| 33 | Dubuzz Event - REV_Executed | 12 | 2870 | 426 | 93.32 | ok |
| 34 | Dubuzz Event - REV_Executed | 13 | 3178 | 463 | 92.93 | ok |
| 35 | Dubuzz Event - REV_Executed | 14 | 2949 | 465 | 93.93 | ok |
| 36 | Dubuzz Event - REV_Executed | 15 | 3291 | 519 | 93.65 | ok |
| 37 | Dubuzz Event - REV_Executed | 16 | 3021 | 477 | 92.89 | ok |
| 38 | Dubuzz Event - REV_Executed | 17 | 3129 | 469 | 93.17 | ok |
| 39 | Dubuzz Event - REV_Executed | 18 | 2601 | 444 | 94.35 | ok |
| 40 | Dubuzz Event - REV_Executed | 19 | 2727 | 439 | 92.84 | ok |
| 41 | Dubuzz Event - REV_Executed | 20 | 2018 | 347 | 87.48 | ok |
| 42 | Dubuzz Event - REV_Executed | 21 | 652 | 116 | 35.27 | LOW <70 |
| 43 | Dubuzz Event - REV_Executed | 22 | 0 | 0 | -1.00 | EMPTY |
| 44 | Etisalat _ Final_2-compressed_Final | 1 | 1889 | 334 | 73.64 | ok |
| 45 | Etisalat _ Final_2-compressed_Final | 2 | 2147 | 390 | 80.96 | ok |
| 46 | Etisalat _ Final_2-compressed_Final | 3 | 2278 | 418 | 80.34 | ok |
| 47 | Etisalat _ Final_2-compressed_Final | 4 | 2348 | 415 | 80.35 | ok |
| 48 | Etisalat _ Final_2-compressed_Final | 5 | 3414 | 534 | 89.27 | ok |
| 49 | Etisalat _ Final_2-compressed_Final | 6 | 3378 | 547 | 90.51 | ok |
| 50 | Etisalat _ Final_2-compressed_Final | 7 | 3158 | 495 | 89.65 | ok |
| 51 | Etisalat _ Final_2-compressed_Final | 8 | 3301 | 540 | 88.83 | ok |
| 52 | Etisalat _ Final_2-compressed_Final | 9 | 3171 | 509 | 88.92 | ok |
| 53 | Etisalat _ Final_2-compressed_Final | 10 | 3191 | 497 | 89.38 | ok |
| 54 | Etisalat _ Final_2-compressed_Final | 11 | 2582 | 432 | 88.22 | ok |
| 55 | Etisalat _ Final_2-compressed_Final | 12 | 2786 | 432 | 87.94 | ok |
| 56 | Etisalat _ Final_2-compressed_Final | 13 | 3027 | 466 | 89.41 | ok |
| 57 | Etisalat _ Final_2-compressed_Final | 14 | 3288 | 494 | 89.21 | ok |
| 58 | Etisalat _ Final_2-compressed_Final | 15 | 3110 | 498 | 89.72 | ok |
| 59 | Etisalat _ Final_2-compressed_Final | 16 | 3174 | 518 | 89.71 | ok |
| 60 | Etisalat _ Final_2-compressed_Final | 17 | 3213 | 484 | 89.72 | ok |
| 61 | Etisalat _ Final_2-compressed_Final | 18 | 3051 | 485 | 89.19 | ok |
| 62 | Etisalat _ Final_2-compressed_Final | 19 | 3372 | 538 | 90.10 | ok |
| 63 | Etisalat _ Final_2-compressed_Final | 20 | 3432 | 542 | 88.87 | ok |
| 64 | Etisalat _ Final_2-compressed_Final | 21 | 2601 | 446 | 89.59 | ok |
| 65 | Etisalat _ Final_2-compressed_Final | 22 | 2654 | 440 | 88.55 | ok |
| 66 | Etisalat _ Final_2-compressed_Final | 23 | 2893 | 484 | 85.46 | ok |
| 67 | Etisalat _ Final_2-compressed_Final | 24 | 4195 | 702 | 31.47 | LOW <70 |
| 68 | Etisalat _ Final_2-compressed_Final | 25 | 9476 | 1736 | 39.11 | LOW <70 |
| 69 | Etisalat _ Final_2-compressed_Final | 26 | 2177 | 397 | 57.10 | LOW <70 |
| 70 | Etisalat _ Final_2-compressed_Final | 27 | 786 | 143 | 68.20 | LOW <70 |
| 71 | Etisalat _ Final_2-compressed_Final | 28 | 2055 | 328 | 89.80 | ok |
| 72 | Etisalat _ Final_2-compressed_Final | 29 | 127 | 15 | 41.07 | LOW <70 |
| 73 | Etisalat _ Final_2-compressed_Final | 30 | 2907 | 345 | 22.93 | LOW <70 |
| 74 | Etisalat _ Final_2-compressed_Final | 31 | 4017 | 583 | 26.77 | LOW <70 |
| 75 | Etisalat _ Final_2-compressed_Final | 32 | 941 | 157 | 51.65 | LOW <70 |

Extraction re-OCR'd the title-bearing pages at 400–500 DPI with psm 4/psm 6; the survey figures above are the 300 DPI pass used for confidence screening.

## 5. Row reconciliation by document

| Document | Rows | Pages contributing | Note |
|---|---|---|---|
| Adwise … 160 Hindi dubbed movies | 106 | 14–20 | Annexure B holds 160 schedule slots; 106 distinct titles were separable. 54 slots were not reliably separable (missing/merged row numbers, split title lines) and were **not** invented. |
| Dubuzz Event - REV_Executed | 15 | 21 | Annexure lists 17 licensed programs; 15 titles legible. 2 program rows were not separable from the ruling lines. |
| Etisalat _ Final_2-compressed_Final | 31 | 26, 31 | p.26 Arabic-dubbed AVOD movies (7) + SVOD shows (4); p.31 SVOD Hindi/Regional list (20 legible rows). |
| **Total** | **152** | — | — |

## 6. Value discipline and counts

- Master cells: 7752 total; 6539 `NOT_MEASURED` (84.4%); 46 `yes` (0.6%); 0 `no`.
- `yes` cells: 15 Dubuzz `OTT` + 11 Etisalat p.26 (7 `Digital AVOD`, 4 `Digital SVOD`) + 20 Etisalat p.31 `Digital SVOD`.
- `no` cells: 0. No explicit per-title negation was found in the OCR text.
- `type_of_rights` empty: 152 (100%).
- `Material Language` measured: 56/152; `Start Date` measured: 117/152.

## 7. Data-quality notes and anomalies

- **Adwise Sr. No. column:** only a minority of row numbers were OCR'd (the column is narrow/faint). Rows were keyed on title + year, not on the printed serial; 106 distinct titles were recovered, 54 slots remain unresolved. The annexure's `Lang` column frequently sits on a separate OCR line, so `Material Language` is `NOT_MEASURED` for most Adwise rows rather than guessed.
- **Adwise cast noise:** wrapped cast lines and ruling artefacts remain in `Star Cast` (e.g. trailing `Immediate`, `; Hindi ons`); these are verbatim OCR fragments, not cleaned data.
- **Dubuzz p.21:** mean word conf 35.27 (lowest non-empty page); the table is dense with ruling lines. 15 of 17 program titles were legible; the remaining two were not invented. p.22 is a blank page (0 chars, 0 words).
- **Etisalat p.24–25, p.30:** low mean confidence (22.9–57.1) and mangled titles/dates; 0 rows extracted rather than risk fabricated titles. p.26 (57.1 at 300 DPI) is clean under psm 4 at 400 DPI and was used. p.31 (68.2) yielded 20 legible numbered rows; status/cost cells are `NOT_MEASURED`.
- **Etisalat p.27–29, p.32:** supplementary specs/terms and repeated Arabic-dubbed lists; no additional separable title rows were added.
- **Duplicate files:** `Dubuzz Event - REV_Executed (1).pdf` and `Etisalat _ Final_2-compressed_Final (1).pdf` are byte-identical to their non-suffixed copies (same SHA-256); each document was OCR'd once.

## 8. Engine and production integrity

- No engine file modified: `decide.py`, `pipeline.py`, `extract.py`, schema/parse modules untouched; no production bundle, deploy, or external contact.
- All work local and reversible; the OCR draft is a new file, and the 26 Dec document-level/title-level drafts are untouched.

## 9. Blockers and next steps

1. **Coverage gap, not a blocker:** Adwise 106/160 and Dubuzz 15/17 titles. Re-OCR at 600 DPI with `--psm 4` and a column-aware table model, or manual review of the 54 + 2 unresolved slots, is required to close them. Do not infer missing titles.
2. **Etisalat p.24–25/p.30:** low-confidence scans; 0 rows extracted. Manual review or a higher-resolution/rescanned copy is needed before any row is added.
3. **`Material Language`:** the Adwise `Lang` column is on separate OCR lines; a column-aware table pass would recover it. Until then these cells are `NOT_MEASURED`.
4. **`type_of_rights`:** awaiting Vinay's vocabulary; left empty by design.
5. **Status:** non-gated extraction draft. Gate owners should review the 152 rows, the OCR-DERIVED labels, and the provenance columns before any downstream use.
