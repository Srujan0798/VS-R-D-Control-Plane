# L1-A Return — Theme A Protocol-Drop Acknowledgment + L2 Verification

**Lane:** ZEE Theme A (Contract OCR) — directive `15_…2026-12-27` §2 **P1**
**Return from:** L1-A `0bb2c9ae` (recovery) · **Received:** 2026-12-27 01:41 IST
**Trigger:** L2 bounded request `9a3ba4e8-03c2-4963-8461-b9d491912e2f` (protocol drop + Nilesh contract-testing instruction + `type_of_rights` question)
**Verified by:** VS-L2-ORCHESTRATOR against disk, 2026-12-27 01:4x IST
**Overall status:** `SOURCE_RECONSTRUCTED` / `TESTED` — **not** `ACCEPTED`, not `STAKEHOLDER_REVIEW_READY`

---

## 1. L2 verification verdict

| L1-A claim | Verdict | L2 evidence |
|---|---|---|
| `type_of_rights` has no source; blocked on Vinay | **CONFIRMED** | Workbook has **47 headers / 100 data rows**; `type_of_rights` appears **nowhere** in its 324 shared strings. Draft CSV column 48 `type_of_rights` is empty on **211/211** rows |
| Draft CSV is 211 rows × 51 cols | **CONFIRMED** | Read directly; tail columns are `… VLD, type_of_rights, provenance_source, provenance_page, provenance_quoted_span` |
| Scorecard baseline 9 contracts / 126 slots / 101 found / 80.2% | **CONFIRMED** | `direct_text_recovery_results_v2.scorecard.json`: `total_contracts 9`, `total_slots 126`, `total_found 101`, `hit_rate_pct 80.2` |
| 3 hallucination-risk entries (TVOD / Picture / India) | **CONFIRMED** | `hallucination_risk_count 3`; entries are `kind_of_licensed_rights=TVOD`, `name_of_sub_licensee=Picture`, `excluded_territory=India`, each with an evidence preview identical to the value |
| Per-attribute hit rates (holdback 33.3%, yt_channels 22.2%, name_of_sub_licensee 55.6%, excluded_rights 66.7%, excluded_territory 77.8%, dubbing/subtitling/specific_restrictions 88.9%) | **CONFIRMED** | All 14 attributes present in `per_attribute` and match exactly |
| Row 85 Kshatriya — `Subtitling=yes` unsupported by cited span | **CONFIRMED** | CSV data row 85 (file line 86): `Subtitling='yes'`, `Dubbing='NOT_MEASURED'`, span `row 70: Kshatriya \| Hindi \| yes \| Worldwide \| NOT_MEASURED \| 22-Sept-26 \| 21-Sept-29`, page 19. The span carries no Subtitling value |
| Row 139 Baal Shiv — `Dubbing=yes` unsupported by cited span | **CONFIRMED** | CSV data row 139 (file line 140): `Dubbing='yes'`, `Subtitling='no'`, span `Title of the Licensed Content: Baal Shiv; 215 episodes; INR 12,90,000`, pages 2,5. Span never mentions dubbing |
| No human gold labels exist; correctness vs gold NOT MEASURED | **CONFIRMED** | `human_gold_review/review_worksheet.csv` reviewer/gold columns are unfilled — see §4 |
| ZEE drop `MANIFEST.sha256` has **31 entries** | **CORRECTED — false** | The ZEE drop manifest has **7 entries** (7 protocol/source files; the folder holds 9 files including the manifest and receipt). 31 was the *control-plane governance* manifest count before `19_` was added; it is now 32 |
| "provenance compliance claimed 100/101" | **CORRECTED** | Scorecard states `provenance_total_found 101`, `provenance_pass 101`, `provenance_compliance_pct 100.0`, `provenance_failures []` — i.e. **101/101 with zero failures**, not 100/101 |
| Gate / test results (26/27 PASS with G21 NOT_TESTED, 150/150 release files, upload-guard pytest exit 0) | **NOT RE-VERIFIED THIS TURN** | These match 24 Dec canon. L1-A supplied no run IDs, timestamps or command output in this return, so they are treated as **inherited claims**, not fresh runs |
| Comments field for Baal Shiv says "dubbing in Odia; subtitling not permitted" | **NOT VERIFIED BY L2** | L2 confirmed the span mismatch but did not read that contract's Comments cell |

## 2. Material finding the scorecard conceals

The direct-text scorecard reports **100% provenance compliance (101/101 pass, zero failures)**, while the title-level draft CSV contains **at least two rows where the cited provenance span does not support the claimed value** (rows 85 and 139 above).

These are different artifacts measured by different checks, so both statements are true — but the practical consequence matters: **"100% provenance compliance" must not be read as "the evidence is correct."** The scorecard's provenance gate verifies that a span exists and is well-formed; it does not verify that the span supports the value. Per directive §2 P1, coverage and accuracy must be reported separately, and this is exactly that split.

Supporting detail: `bbox_quality` shows all 101 boxes as `absolute_pts` with 0 missing, 0 malformed, 0 out-of-range — geometry is clean. The failure is semantic, not geometric.

## 3. The verified failure class behind Nilesh's complaint

Nilesh, 23/12/26 2:52–2:53 pm: *"in contract one it seems good but we have to do more and more testing… As for some it is still not getting correct while for most it is giving correct ones."*

Two distinct, now-named failure classes:

1. **Fragmentary tokens accepted as complete values** — `TVOD` as the full `kind_of_licensed_rights` value, `Picture` as `name_of_sub_licensee`, `India` as `excluded_territory`. In all three the evidence preview is identical to the value, i.e. the extractor captured a token, not an attribute value.
2. **Provenance that does not support the value** — rows 85 and 139, where a `yes` is asserted against a span that either belongs to a different column or never mentions the attribute.

Weakest attributes by hit rate: `yt_channels` 22.2%, `holdback` 33.3%, `name_of_sub_licensee` 55.6%, `excluded_rights` 66.7%, `excluded_territory` 77.8%.

## 4. What is explicitly NOT claimed

- **No accuracy, precision, recall or F1 figure exists.** The human-gold worksheet has no filled reviewer verdicts, so correctness against gold is `NOT MEASURED`.
- `type_of_rights` remains **BLOCKED** on Vinay's vocabulary. No value was inferred.
- **No deployment.** TA-V1.3 is live; TA-V1.4 is verified on disk and not deployed. No cut-over, restart or rollback was authorized or performed.
- Engine files (`decide.py`, `pipeline.py`, `extract.py`) remain frozen per the owner override.
- The scanned-PDF OCR path (Adwise / Dubuzz / Etisalat) was interrupted by a token limit and is **IN PROGRESS**, not complete.

## 5. Next actions

| Action | Owner | Gate |
|---|---|---|
| Re-anchor provenance spans for rows 85 (Subtitling) and 139 (Dubbing) | L1-A / L0-A | Evidence span must support the value |
| Fix fragmentary-value extraction (TVOD / Picture / India) | L0-A | Token must not be accepted as a complete attribute value |
| Supply `type_of_rights` vocabulary | **Vinay, via Srujan** | Stakeholder-sourced; L2 and L1 will not invent it |
| Human gold labels for the review worksheet | Srujan / reviewer | Required before any accuracy claim |

**L2 note:** the `type_of_rights` answer also corrects an assumption L2 itself put into the request. L2 suggested the workbook's rights columns (Cable, Satellite, Digital AVOD/FVOD/SVOD/TVOD, IP Rights, …) might be the authoritative vocabulary. L1-A checked the source and established they are not — the column simply does not exist there. That is the source-read obligation in `11_…2026-12-25` working as intended.
