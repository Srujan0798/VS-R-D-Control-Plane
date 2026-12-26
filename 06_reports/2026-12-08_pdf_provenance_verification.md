# RAG-RL original-PDF provenance and upload verification — 8 December 2026

## Current owner decision

Upload only:

`/Users/srujansai/Desktop/RAGRL/SEND_TO_VINAY/RAGRL - Company Data and Evaluation Results - 2026-12-08/01_original_filing_PDFs_we_hold/`

Do **not** upload the whole parent folder. Its separate `02_shareholding_filings_as_published_by_NSE/` directory contains 26 XML files, which are not the requested PDF evidence.

## Where each source actually resides

| Evidence | Canonical project location | Count / provenance |
|---|---|---|
| Vinay-supplied Reliance `new` PDFs | `/Users/srujansai/Desktop/RAGRL/private/datasets/issuers-20261203/Reliance Industries Limited/new/` | **242 PDFs, 255,835,347 bytes.** Project record identifies the Reliance room as Vinay's Drive share. |
| Other 12 companies' source filing PDFs | `/Users/srujansai/Desktop/RAGRL/private/datasets/issuers-20261203/<Company>/` | **3,158 PDFs.** Pre-existing before RR-023. Their original downloader/date is not proven by an on-disk download log; folder structure/filenames match public exchange filings. Do not claim the recent lead downloaded them. |
| Annual-report key-source PDFs | `/Users/srujansai/Desktop/RAGRL/private/datasets/issuers-20261203/key-sources/` | **24 PDFs**, two per non-Reliance benchmark company. |
| Recent direct online acquisition | `private/tmp/rr024/acquisition_manifest.json` and the RR-024 evidence | **26 NSE shareholding XML filings**, latest two quarters. These are authentic NSE originals but are excluded from the PDF upload subfolder. |
| Reliance demo sample | `/Users/srujansai/Desktop/RAGRL/private/diligence-sample/sample due diligence data/` | **11 PDFs.** Zero exact-hash overlap with the PDF upload candidate. |

**Important wording:** the 3,158 non-Reliance PDFs are project-held source files, not AI-generated documents and not files downloaded by the recent lead line. The 3,182-PDF upload candidate comprises those 3,158 plus the 24 annual reports. It is wrong to describe it as 3,182 company-room PDFs *plus* another 24.

## End-to-end comparison results

Commands used Python `pathlib` and `hashlib.sha256` over the actual files, `shasum -a 256 -c MANIFEST.sha256` from the renamed package root, `pdfinfo` over every staged PDF, and `pdftotext` on a Coal India financial-results sample.

| Check | Result |
|---|---:|
| Original source PDFs across all 13 companies + key-sources | 3,424 |
| Vinay `Reliance.../new` PDFs | 242 |
| Other 12 company-room PDFs | 3,158 |
| Annual-report key-source PDFs | 24 |
| Staged PDF files in upload candidate | 3,182 |
| Staged PDFs missing from original source | **0** |
| Staged hash mismatches against original source | **0** |
| Non-Reliance source PDFs omitted from candidate | **0** |
| Exact hash matches between Vinay's 242 `new` PDFs and **all 3,227 files in the parent package** | **0** |
| Exact hash matches between the 11 Reliance demo PDFs and candidate | **0** |
| Symlinks in candidate/parent | **0** |
| `pdfinfo` failures across all 3,182 candidate PDFs | **0** |
| Manifest rows passing from the correct renamed package root | **3,222/3,222** |

The parent has only two Reliance-named paths: `RELIANCE_2026-06-30.xml` and `RELIANCE_2026-09-30.xml` under the NSE directory. They are recent NSE acquisitions, not Vinay's `new` PDFs, and are outside the approved PDF upload subfolder.

## Repetition inside the source set — not hidden

- Candidate PDFs: **3,182 files / 3,065 unique SHA-256 values**.
- **90 duplicate-content groups**, producing **117 extra repeated copies** beyond the unique files.
- These repetitions already exist in the original source directories, often because the same exchange filing appears under both board-meeting/financial-results/company-update categories or was posted with multiple exchange timestamps.
- They are not hash mismatches with Vinay's `new` set and were not created by repackaging. They were preserved rather than silently deleted.

## Content sanity

A Coal India financial-results PDF opens as a 23-page A4 document with Company Secretariat letterhead and a filing dated 7 May 2025. It is a real filing, not a script or AI-generated substitute. Every staged PDF passed `pdfinfo` parsing.

## Remaining external action

Srujan personally uploads the named `01_original_filing_PDFs_we_hold` subfolder and sends the Drive link. No agent uploads or messages Vinay. No send of this PDF set had been reported when this verification was written.
