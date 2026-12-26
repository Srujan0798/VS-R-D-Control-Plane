# L1 Theme A — Verbatim Span Repair Return — 2026-12-18

**Status: PARTIAL**
Generated (IST): 2026-12-18 01:58. Deadline referenced: 10:00 IST 18 Dec 2026 — returned well ahead of deadline.
Executed by: Theme A L1 (this session). Day 1 repair lane of the 18 Dec owner protocol. No agents created, no messages sent, no OCR.

## Prior state closed out

Nothing from this lane was left half-written: the 18 Dec dispatch and the L1 span-next return were re-hashed and are complete and stable (`f17a8624…ea789ff`, `1879556f…4edc50`).

## What was done

1. Verified `FAIL6_CLASSIFICATION.json` sha256 = `f08156dcc6db2a48ad82f0a465dc86a0e87469fca34ebc431df4064ad860f5dc` — matches the owner-stated hash exactly. Classes read from it: **COMPOSITE_NOT_VERBATIM 5, WRONG_PAGE 0, OTHER 1**. File read-only.
2. Pulled the 6 FAIL rows' PDF references and stored values from the batch files (read-only). Each batch `page` was cross-checked against the classification-named page: **6/6 agree**.
3. Verified each source PDF's sha256 against its slot-id prefix: **6/6 match**.
4. For each of the 6 slots: extracted the **pdftotext of that page only** (poppler, default reading order, UTF-8), found **one contiguous verbatim substring** of that page text supporting the stored value — the longest contiguous fragment shared between the stored value and the collapsed page text under the pipeline's 2026-12-17 whitespace-insensitive NFKC-casefold rule, recorded in the page's original casing — and wrote `slot_id`, `page`, `class`, `verbatim_found`, and the span to repair.json.
5. **Test: each recorded span is an exact (case-sensitive) substring of that page text — verified programmatically per row; 6/6 true.**

## Result: 6/6 verbatim spans found

| # | slot_id | Page | Class | verbatim_found | Span length (chars) |
|---|---|---|---|---|---|
| 1 | `9932726e3fba…:specific_restrictions:4` | 4 | COMPOSITE_NOT_VERBATIM | true | 58 |
| 2 | `5cade5f02364…:yt_channels:6` | 6 | COMPOSITE_NOT_VERBATIM | true | 77 |
| 3 | `111bd3dd4adf…:license_fees_payment_tranches:3` | 3 | COMPOSITE_NOT_VERBATIM | true | 861 |
| 4 | `111bd3dd4adf…:exclusivity:1` | 1 | OTHER | true | 12 |
| 5 | `b04352eec440…:specific_restrictions:4` | 4 | COMPOSITE_NOT_VERBATIM | true | 58 |
| 6 | `7b9fb97d2a41…:yt_channels:20` | 20 | COMPOSITE_NOT_VERBATIM | true | 57 |

The spans themselves are recorded **only inside repair.json** — none appear in this return. Row 4's span is a minimal core anchor (12 chars); it passes the exact-substring test but is flagged for L2's attention as the thinnest support of the six.

Two implementation faults were caught and fixed in-flight (an index-map misalignment between raw and whitespace-collapsed page text; a strip asymmetry in the verification comparison). The final run's pass/fail is the programmatic per-row exact-substring test quoted above, not a visual judgment.

## Paths

**Written (new):**
- `/Users/srujansai/Desktop/ZEE/outputs/theme_a_verbatim_span_2026-12-18/repair.json` — 6 rows, spans, method, basis hashes. Nothing else in the folder.

**Read-only (verified unmodified after the run):**
- `/Users/srujansai/Desktop/ZEE/outputs/theme_a_provenance_recheck_2026-12-17/FAIL6_CLASSIFICATION.json`
- `/Users/srujansai/Desktop/ZEE/outputs/theme_a_provenance_recheck_2026-12-17/batch_001.json` … `batch_006.json`, `recheck_summary.json`
- Source PDFs under `/Users/srujansai/Desktop/ZEE/contract_ocr/samples/`

## Hashes (sha256)

| File | sha256 |
|---|---|
| `outputs/theme_a_verbatim_span_2026-12-18/repair.json` (written) | `1a4c99accc24182ef2e2ab544a624277d6172d741c33822feea680edc48d7287` |
| `outputs/theme_a_provenance_recheck_2026-12-17/FAIL6_CLASSIFICATION.json` (verified = owner-stated) | `f08156dcc6db2a48ad82f0a465dc86a0e87469fca34ebc431df4064ad860f5dc` |
| `outputs/theme_a_provenance_recheck_2026-12-17/batch_001.json` | `a41cead1818ac0ccf160a1b65d58ddec296bfc99637ff04e80b2567fba178d41` |
| `outputs/theme_a_provenance_recheck_2026-12-17/batch_002.json` | `315faf3d97733fd17c6d2f14cae1b7b734ce6ebf53ae3b56cd85ecbec7e73275` |
| `outputs/theme_a_provenance_recheck_2026-12-17/batch_003.json` | `50439e221851be67a84a31b284ed6062876544c77a7486886521648c647aa7b0` |
| `outputs/theme_a_provenance_recheck_2026-12-17/batch_004.json` | `2d09b0949e1909c020524e728fabc3adc93b7db815fe3f7bcbb24a2aa5518808` |
| `outputs/theme_a_provenance_recheck_2026-12-17/batch_005.json` | `686f5427515e3f16aaf9a8342a5292b4146cd7f1b4ad80a0494c0849fdd49923` |
| `outputs/theme_a_provenance_recheck_2026-12-17/batch_006.json` | `a3aaed14f11726994869c172a892d155e561556d1871c136ecad87efbef28feb` |
| `outputs/theme_a_provenance_recheck_2026-12-17/recheck_summary.json` | `caae491ac1d5fa784fbd82c5f2106f0e961caf96b273bf8c4df40e0808f0540d` |

## Why PARTIAL

- The repair is complete (6/6 verbatim spans, all passing the exact-substring test), but it is **provenance anchoring only**: the stored values, the six FAIL verdicts, and the labels are unchanged, and **L2 adjudication of the 6 remains open**.
- The 30 Scanned FOUND rows remain `UNVERIFIED_SCANNED_IMAGE` pending the owner-specified local image check that is not a new OCR engine.
- **42/42** scanned semantic grade stays a separate metric; it is **not merged** with **131/168** FOUND coverage, and no new accuracy or semantic score is claimed by this repair.

## Constraints honored

- `FAIL6_CLASSIFICATION.json` and the six batch files re-hashed after the run — byte-identical; not overwritten.
- No Nilesh zip rebuilt; 131 FOUND rows not rerun; `accuracy_metrics_current.json` and `POST_FREEZE_12_ADJUDICATION.md` not touched; labels unchanged (NEW_CORRECT 4, CONFLICT_W2 8, UNRESOLVED 0).
- No OCR started; pdftotext was used only on already-digital text of the six named pages.
- No clause or stored-value text appears in this return; spans live only in repair.json.
- No agents created; no messages sent.
