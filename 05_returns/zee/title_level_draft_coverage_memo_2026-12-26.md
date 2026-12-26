# Title-Level Extraction DRAFT — Coverage Memo

**Theme A (ZEE Contract OCR) — 26 December 2026**  
**Status: DRAFT — non-gated. Not for production, gating, or licensing decisions.**

## 1. Deliverables

- Draft CSV: `master_rights_table_title_level_draft_2026-12-26.csv` — 211 data rows + header, 51 columns (48 master columns + `type_of_rights` + 3 provenance columns).
- SHA-256: `d22693b275a389b2e52d1d3ec16c7dafdf2b43ba5c6536db8a57ba8a2ad51b0e`
- Builder script: `build_title_level_draft.py` (this directory; does not modify any engine file).
- Coverage memo: this file.

## 2. Scope and method

- Corpus: the 14 PDFs in `/Users/srujansai/Desktop/ZEE/contract_ocr/samples/` (12 unique documents; `Dubuzz Event - REV_Executed.pdf` and `... (1).pdf` are byte-identical, as are the two `Etisalat _ Final_2-compressed_Final` copies).
- Text layer read with PyMuPDF 1.27.2 (`page.get_text()`). A PDF with 0 characters across all pages is recorded as **SCANNED / NOT MEASURED** and yields 0 rows; no OCR was run for this draft.
- Annexure schedules were read with `page.find_tables()`; wrapped titles were re-joined from the text layer where the table detector split them.
- One row per title/movie. `Product ID` = title; `provenance_source` = PDF filename; `provenance_page` = page(s); `provenance_quoted_span` = the supporting excerpt.
- **Default is `NOT_MEASURED`.** `no` is written only where the source text explicitly negates the right. `type_of_rights` is left empty (``) as the nullable enum placeholder pending Vinay's vocabulary.

## 3. Per-PDF results

| # | PDF | Pages | Text layer | Chars | Pages <500 chars | Images | Rows | SHA-256 (first 16) | Note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Lionsgate x ZIPR License Agreement 13 10 2026_ fully executed_ 15 movi | 25 | text | 48,823 | 9 | 135 | 15 | `f877e8c126789977` | 15 rows extracted |
| 2 | Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_Sep | 21 | **SCANNED** | 0 | all |  | 0 | `ff2b9fd0cd304d0b` | No text layer on any of 21 pages (all image-only). 160-title list is an image; not OCR'd in this draft. |
| 3 | Etisalat _ Final_2-compressed_Final (1).pdf | 32 | **SCANNED** | 0 | all |  | 0 | `f58a8baa7010f660` | Byte-identical duplicate of 'Etisalat _ Final_2-compressed_Final.pdf' (same SHA-256); no text layer (32 image-only pages). |
| 4 | Etisalat _ Final_2-compressed_Final.pdf | 32 | duplicate | 0 |  |  | 0 | `f58a8baa7010f660` | Byte-identical to Etisalat _ Final_2-compressed_Final (1).pdf (same SHA-256); not re-counted. |
| 5 | RDC MEDIA KOO KOO tv _ 73 movies_ partially signed copy by client _Aug | 20 | text | 54,230 | 0 | 21 | 73 | `7b9fb97d2a411c29` | 73 rows extracted |
| 6 | Executed Version First Addendum Agreement - Saina Play (002).pdf | 6 | text | 11,058 | 1 | 12 | 50 | `5cade5f02364d6df` | 50 rows extracted |
| 7 | Dubuzz Event - REV_Executed (1).pdf | 22 | **SCANNED** | 0 | all |  | 0 | `0109d5f5f01f3c62` | Byte-identical duplicate of 'Dubuzz Event - REV_Executed.pdf' (same SHA-256); no text layer (22 image-only pages). |
| 8 | Dubuzz Event - REV_Executed.pdf | 22 | duplicate | 0 |  |  | 0 | `0109d5f5f01f3c62` | Byte-identical to Dubuzz Event - REV_Executed (1).pdf (same SHA-256); not re-counted. |
| 9 | _Siddharth_Broadcasting_x_ZIPR_ Execution_Version_License_Agreement_-_ | 5 | text | 11,410 | 1 | 16 | 1 | `5280a7d43d71136e` | 1 row extracted |
| 10 | Syndication Agreement_Kable One x_ZI-IPR 17.08.2026 _fully executed.pd | 19 | text | 51,886 | 1 | 60 | 30 | `8887dff6a7000ea7` | 30 rows extracted |
| 11 | Alpha Pictures - Final.pdf | 24 | text | 59,980 | 0 | 62 | 24 | `25d4c95f9d2b32c6` | 24 rows extracted |
| 12 | FWD Complete with Docusign FilmKaravan Master Sales Service  Agreement | 12 | text | 42,832 | 0 | 55 | 10 | `111bd3dd4adf58ac` | 10 rows extracted |
| 13 | Mediacorp - Executed Contract_Housemates.pdf | 23 | text | 80,901 | 0 | 20 | 5 | `b04352eec440d666` | 5 rows extracted |
| 14 | Executed Contract_Parimala & Co_Karuppu.pdf | 23 | text | 80,826 | 0 | 14 | 3 | `9932726e3fbae679` | 3 rows extracted |

**Totals:** 14 PDF entries → 9 text-bearing documents, 3 scanned documents, 2 byte-identical duplicate copies, 211 title rows.

## 4. Row reconciliation by document

| Document | Rows |
|---|---|
| RDC MEDIA KOO KOO tv _ 73 movies_ partially signed copy by client _August 26.pdf | 73 |
| Executed Version First Addendum Agreement - Saina Play (002).pdf | 50 |
| Syndication Agreement_Kable One x_ZI-IPR 17.08.2026 _fully executed.pdf | 30 |
| Alpha Pictures - Final.pdf | 24 |
| Lionsgate x ZIPR License Agreement 13 10 2026_ fully executed_ 15 movies_October26.pdf | 15 |
| FWD Complete with Docusign FilmKaravan Master Sales Service  Agreement Draft - 29.10.2026.docx. | 10 |
| Mediacorp - Executed Contract_Housemates.pdf | 5 |
| Executed Contract_Parimala & Co_Karuppu.pdf | 3 |
| _Siddharth_Broadcasting_x_ZIPR_ Execution_Version_License_Agreement_-_Baal_Shiv show_-Oct 26.pd | 1 |
| **Total** | **211** |

Scanned documents contribute 0 rows: Adwise (160 Hindi dubbed), Dubuzz Event, and Etisalat. Their title lists are images only; they remain `NOT_MEASURED` until OCR is performed.

## 5. Value discipline and counts

- Master cells: 10,128 total; 1,614 measured (15.9%); 8,514 `NOT_MEASURED` (84.1%).
- `yes` = 412; `no` = 12 (all in `Subtitling`: 11 RDC rows + 1 Siddharth row whose source states 'Not permitted'); `type_of_rights` empty = 211.
- No other binary column carries a `no`; every other unsourced cell is `NOT_MEASURED`.

## 6. Data-quality notes and anomalies

- **RDC row 70 (Kshatriya):** the table detector dropped the row; title, dates, language, subtitling, territory and cast were recovered from the p19 text layer and recorded in `Comments`.
- **Kable row 8:** title split across pp.15-16 (`SOHRE YAN DA PIND` + `AA GAYA`) and re-joined; the p16 fragment is noted in `Comments`.
- **Alpha Pictures:** p1 lists 23 titles with per-title fees (total USD 73,000); p23 lists 24. p23 is used as canonical (it is the schedule referenced by the terms); p1's two extra/missing entries are `TAM BROTHER` and `WANTED.`
- **Parimala & Co vs Mediacorp:** template twins — text similarity 0.9869 — but different contract numbers, dates and packages; each was read from its own p10 schedule (3 and 5 rows).
- **Lionsgate:** titles wrapped across lines on p23 and rows 14-15 sit on p24; titles were re-joined and checked against the p24 text.
- **RDC:** p17/p18 page-continuation fragments (territory tail, cast tail) were merged into the preceding row; the p15 header is split across four header rows and was excluded. Row 6 (Ichhadhari King Cobra) carries a non-Worldwide territory list (Bhutan, Nepal, Sri Lanka, Maldives, India & Pakistan), so `Territory | WW` is `NOT_MEASURED` rather than a bare `no`.
- **Corpus file count:** the samples folder holds 15 files; `List of attributes.docx` is not a PDF and was excluded, leaving the 14 PDFs listed above.

## 7. Engine and production integrity

- No engine file was modified: `decide.py`, `pipeline.py`, `extract.py`, schema/parse modules untouched; no production bundle, deploy, or external contact.
- All work is local and reversible; outputs are new files, not edits to the 26 Dec document-level CSV.

## 8. Blockers and next steps

1. **OCR blocker:** 3 unique scanned documents (Adwise 160, Dubuzz, Etisalat) have no text layer; 0 rows for ~75 pages. OCR is required before any title rows can be produced from them.
2. **`type_of_rights`:** awaiting Vinay's vocabulary; left empty by design.
3. **Draft status:** this is a non-gated extraction draft. Gate owners should review the 211 rows and the provenance columns before any downstream use.
4. **Not attempted:** per-language dubbing columns (Arabic–Vietnamese), IMDb, genre, synopsis, trailer links, and the 21-column platform grid beyond the explicit annexure fields — all `NOT_MEASURED`.
