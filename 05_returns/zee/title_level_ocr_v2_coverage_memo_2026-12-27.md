# Title-Level OCR v2 Coverage Memo

Status: actual 550 DPI OCR benchmark completed; no new title or Material Language cells passed verification. Existing draft cells are carried forward as baseline only.

Original draft SHA-256: `77b7262dffdf251b70f75b418c4079ff01d06ac72553f95d269a4b46fee8dc8c` (unchanged).
Output rows/columns: 152/51; output SHA-256: `2d8cbc3b76df8a67e9cbaaea395926a9c5ac0f2192be429a32deb35e4ec4d672`.
The `type_of_rights` field is empty on all rows. Comments retain a single `OCR-DERIVED —` prefix.

## Baseline and after counts

| PDF | Existing rows after | Material Language filled after | New verified title cells | New verified language cells | Unresolved known slots |
|---|---:|---:|---:|---:|---:|
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 106/160 | 10/106 | 0 | 0 | 54 |
| Dubuzz Event - REV_Executed | 15/17 | 15/15 | 0 | 0 | 2 |
| Etisalat _ Final_2-compressed_Final | 31/not established for pp.24–25/30 | 31/31 | 0 | 0 | NOT_MEASURED (no reliable title denominator) |

Total carried-forward title rows: 152; Material Language filled: 56/152. Unresolved Material Language slots: 96.
Dubuzz has 15/17 recovered titles (2 unresolved). Adwise has 106/160 recovered titles (54 unresolved). Etisalat retains 31 previously recovered titles from pp.26 and 31; the row denominator for pp.24–25/30 is not safely established, so no count is invented.

## Reproducibility

Unique hash-deduplicated PDFs: 3; rendered pages: 75; column slices: 150.
Rendering: 550 DPI; two vertical half-page ROIs; OpenCV horizontal/vertical morphological ruling suppression (40 px kernels); Gaussian adaptive threshold (block 31, C=15); Tesseract PSM 6.
Versions: PyMuPDF 1.27.2.3; OpenCV 4.10.0; NumPy 2.3.5; pytesseract 0.3.13; Tesseract 5.5.5.
Raw word text, boxes, and confidence values are in `outputs/l2_1423/theme_a_product/work/TA-V1.5/WP4_RETRY/raw_ocr_evidence.json`. No new title or language cell passed source review; no new row is claimed.

## Per-page observed OCR confidence

| PDF | Page | Words with confidence | Mean (%) | Min (%) | Max (%) |
|---|---:|---:|---:|---:|---:|
| Dubuzz Event - REV_Executed | 1 | 280 | 36.24 | 0.0 | 94.0 |
| Dubuzz Event - REV_Executed | 2 | 239 | 32.3 | 0.0 | 96.0 |
| Dubuzz Event - REV_Executed | 3 | 436 | 37.71 | 0.0 | 94.0 |
| Dubuzz Event - REV_Executed | 4 | 380 | 39.42 | 0.0 | 96.0 |
| Dubuzz Event - REV_Executed | 5 | 695 | 38.44 | 0.0 | 96.0 |
| Dubuzz Event - REV_Executed | 6 | 676 | 37.84 | 0.0 | 95.0 |
| Dubuzz Event - REV_Executed | 7 | 653 | 36.8 | 0.0 | 96.0 |
| Dubuzz Event - REV_Executed | 8 | 640 | 37.21 | 0.0 | 95.0 |
| Dubuzz Event - REV_Executed | 9 | 633 | 38.06 | 0.0 | 95.0 |
| Dubuzz Event - REV_Executed | 10 | 606 | 41.67 | 0.0 | 96.0 |
| Dubuzz Event - REV_Executed | 11 | 519 | 38.15 | 0.0 | 95.0 |
| Dubuzz Event - REV_Executed | 12 | 539 | 36.96 | 0.0 | 95.0 |
| Dubuzz Event - REV_Executed | 13 | 584 | 36.41 | 0.0 | 95.0 |
| Dubuzz Event - REV_Executed | 14 | 580 | 37.16 | 0.0 | 93.0 |
| Dubuzz Event - REV_Executed | 15 | 656 | 37.92 | 0.0 | 96.0 |
| Dubuzz Event - REV_Executed | 16 | 627 | 38.67 | 0.0 | 96.0 |
| Dubuzz Event - REV_Executed | 17 | 603 | 38.24 | 0.0 | 94.0 |
| Dubuzz Event - REV_Executed | 18 | 549 | 40.88 | 0.0 | 95.0 |
| Dubuzz Event - REV_Executed | 19 | 524 | 38.29 | 0.0 | 96.0 |
| Dubuzz Event - REV_Executed | 20 | 466 | 35.37 | 0.0 | 96.0 |
| Dubuzz Event - REV_Executed | 21 | 145 | 37.49 | 0.0 | 94.0 |
| Dubuzz Event - REV_Executed | 22 | 0 | NOT_MEASURED | NOT_MEASURED | NOT_MEASURED |
| Etisalat _ Final_2-compressed_Final (1) | 1 | 382 | 37.98 | 0.0 | 93.0 |
| Etisalat _ Final_2-compressed_Final (1) | 2 | 476 | 39.05 | 0.0 | 94.0 |
| Etisalat _ Final_2-compressed_Final (1) | 3 | 487 | 37.01 | 0.0 | 94.0 |
| Etisalat _ Final_2-compressed_Final (1) | 4 | 545 | 38.88 | 0.0 | 93.0 |
| Etisalat _ Final_2-compressed_Final (1) | 5 | 784 | 39.11 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 6 | 762 | 40.54 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 7 | 755 | 39.63 | 0.0 | 93.0 |
| Etisalat _ Final_2-compressed_Final (1) | 8 | 769 | 39.65 | 0.0 | 94.0 |
| Etisalat _ Final_2-compressed_Final (1) | 9 | 717 | 39.2 | 0.0 | 92.0 |
| Etisalat _ Final_2-compressed_Final (1) | 10 | 713 | 38.01 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 11 | 591 | 38.12 | 0.0 | 92.0 |
| Etisalat _ Final_2-compressed_Final (1) | 12 | 643 | 36.43 | 0.0 | 92.0 |
| Etisalat _ Final_2-compressed_Final (1) | 13 | 631 | 35.42 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 14 | 747 | 37.97 | 0.0 | 93.0 |
| Etisalat _ Final_2-compressed_Final (1) | 15 | 674 | 36.61 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 16 | 739 | 40.73 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 17 | 721 | 37.17 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 18 | 684 | 36.5 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 19 | 746 | 38.14 | 0.0 | 93.0 |
| Etisalat _ Final_2-compressed_Final (1) | 20 | 778 | 39.25 | 0.0 | 93.0 |
| Etisalat _ Final_2-compressed_Final (1) | 21 | 595 | 39.49 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 22 | 624 | 39.04 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 23 | 657 | 38.37 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 24 | 808 | 34.41 | 0.0 | 96.0 |
| Etisalat _ Final_2-compressed_Final (1) | 25 | 1553 | 33.33 | 0.0 | 94.0 |
| Etisalat _ Final_2-compressed_Final (1) | 26 | 562 | 37.75 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 27 | 294 | 41.46 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 28 | 467 | 36.27 | 0.0 | 92.0 |
| Etisalat _ Final_2-compressed_Final (1) | 29 | 47 | 47.79 | 0.0 | 96.0 |
| Etisalat _ Final_2-compressed_Final (1) | 30 | 587 | 32.5 | 0.0 | 92.0 |
| Etisalat _ Final_2-compressed_Final (1) | 31 | 541 | 33.57 | 0.0 | 95.0 |
| Etisalat _ Final_2-compressed_Final (1) | 32 | 168 | 34.85 | 0.0 | 91.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 1 | 413 | 38.79 | 0.0 | 95.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 2 | 500 | 37.71 | 0.0 | 95.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 3 | 312 | 33.77 | 0.0 | 92.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 4 | 712 | 35.94 | 0.0 | 94.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 5 | 881 | 34.48 | 0.0 | 95.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 6 | 799 | 37.15 | 0.0 | 95.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 7 | 619 | 35.09 | 0.0 | 95.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 8 | 806 | 35.28 | 0.0 | 96.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 9 | 825 | 34.41 | 0.0 | 96.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 10 | 794 | 35.34 | 0.0 | 95.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 11 | 788 | 36.9 | 0.0 | 95.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 12 | 672 | 38.32 | 0.0 | 96.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 13 | 491 | 37.17 | 0.0 | 94.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 14 | 400 | 38.02 | 0.0 | 95.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 15 | 593 | 35.6 | 0.0 | 92.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 16 | 547 | 35.95 | 0.0 | 94.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 17 | 565 | 37.0 | 0.0 | 92.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 18 | 568 | 37.8 | 0.0 | 94.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 19 | 515 | 35.6 | 0.0 | 92.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 20 | 520 | 34.72 | 0.0 | 93.0 |
| Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26 | 21 | 155 | 35.52 | 0.0 | 85.0 |
