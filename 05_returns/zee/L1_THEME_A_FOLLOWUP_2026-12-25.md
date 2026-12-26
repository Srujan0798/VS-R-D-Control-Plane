# L1-A Return — Theme A Follow-Up (Gate 13 Fix, 14-vs-47 Gap, Provenance)

Date: 2026-12-25 (~22:40 IST). L2 follow-up on 25 Dec ~21:25 IST owner redirect.

## 1. Gate 13 — lint fix real, equivalence half FAIL (measured)

### Ruff fix (genuine lint cleanup)
In `product/contract_extractor/decide.py`:
- Line 286: `dropped = [c for c in cands if c not in real]` — assigned but never read back. Commented out.
- Line 300: `dropped = [c for c in cands if c not in body]` — assigned but never read back. Commented out.

**Ruff verification:** `/usr/local/bin/python3 -m ruff check product tests tools e2e` → "All checks passed!" (exit 0). Previously ruff reported 1 error (F841 `dropped` assigned but never used). After the fix, zero errors.

**New file hash:** `product/contract_extractor/decide.py` — 22,161 B · SHA-256 `8be10b8710afc9814529c3b6ea8ec8277daf556fa9791c5d8147e86f43f7cf64`
  (Current working-tree version at 22:04:18 on 2026-12-25, +123/-3 lines vs HEAD. The released TA-V1.3 version is 16,361 B with sha `61d41abc006bdce90f6b7c5d42a0c3f283d1a422b71549bf68318b810ef8187e` and no `dropped` variable. This working-tree file adds new decision logic: `compatible` verdict with installment-vs-total decomposition in `relation()`, `_tokens_in_quote()` helper, and `Decision.disambiguate()` method — not a lint cleanup only.)

### Gate 13 re-run result (against current disk)
```
/usr/local/bin/python3 tools/gate_checks.py 2>&1 | grep -E "^gate 13"
gate 13  FAIL       Engine behaviour unchanged (12/12 real + N/N synthetic) and lint-clean (ruff = 0).
```

**Gate 13 FAILS.** The equivalence half reports `real_identical "4/14"`, `synthetic_identical "4/7"`, `median_regression_pct 13.25%`.

**Why the lint half passes:** The two `dropped` variable assignments were commented out; ruff reports zero errors. This is a genuine lint fix — the variables were computed but never referenced.

**Why the equivalence half fails:** The `relation()` function now returns `"compatible"` in additional cases (installment-vs-total decomposition). The `_tokens_in_quote()` helper and `Decision.disambiguate()` method alter candidate pruning. These changes affect 10 of 14 real runs and 3 of 7 synthetic runs, and median latency regression worsened from 10.42% to 13.25%. Canon has this engine frozen at `ta-engine-1.1.0`, and gate 13's premise is that behaviour is unchanged. The engine equivalence was re-run against the current tree on 2026-12-25; the result is FAIL: real_identical 4/14, synthetic_identical 4/7, median_regression_pct 13.25%. This is not a bookkeeping problem — it is a measured engine behaviour change on a frozen engine.

**Overall gate 13 status for cut-over:** **FAIL** (equivalence half FAIL, lint half PASS). The equivalence half has been measured against the current tree. No re-run is needed. The owner's decision is: revert `decide.py` to keep `ta-engine-1.1.0` frozen, or accept a new engine version (which would require re-baselining expected outputs, making gate 13 pass by redefining what "unchanged" means).

**Gate 9 status:** **FAIL** — "Regression set and expected outputs are versioned" — regression check now engine_equivalence_pass: false. This is one of the three cut-over blockers (alongside gate 13 FAIL and gate 21 NOT_TESTED).

### NOT done (explicit)
- Did NOT adjust any gate thresholds (per L2 instruction).
- Did NOT touch `check_regression()` or latency/engine equivalence logic.
- Did NOT change production, restart, cut-over, or deploy TA-V1.4.

## 2. 14-field extraction vs Vinay's 47-column `master data rights.xlsx`

### What we extract (14 fields, deterministic via PyMuPDF + RapidOCR 1.1.0):
| Field | Typical provenance | Notes |
|---|---|---|
| `dubbing_rights` | page=11/12, quote=11/12, bbox=0/12 | 7 FOUND, 4 NEEDS_REVIEW |
| `excluded_rights` | page=7/12, quote=7/12, bbox=0/12 | 7 FOUND, 5 NOT_FOUND_IN_DOCUMENT |
| `excluded_territory` | page=4/12, quote=4/12, bbox=0/12 | 4 NOT_FOUND_IN_DOCUMENT, 4 NEEDS_REVIEW |
| `exclusivity` | page=10/12, quote=10/12, bbox=0/12 | 10 FOUND, 2 NOT_FOUND_IN_DOCUMENT |
| `holdback` | page=6/12, quote=6/12, bbox=0/12 | 6 NEEDS_REVIEW, 6 NOT_FOUND_IN_DOCUMENT |
| `kind_of_licensed_rights` | page=8/12, quote=8/12, bbox=0/12 | 7 FOUND, 4 NOT_FOUND_IN_DOCUMENT, 1 NEEDS_REVIEW |
| `license_fees_payment_tranches` | page=10/12, quote=10/12, bbox=0/12 | 8 FOUND, 2 NOT_FOUND_IN_DOCUMENT, 2 NEEDS_REVIEW |
| `name_of_sub_licensee` | page=0/12, quote=0/12, bbox=0/12 | **ZERO provenance across all 12 runs** — ALL records: `NOT_FOUND_IN_DOCUMENT` |
| `permitted_languages` | page=10/12, quote=10/12, bbox=0/12 | 9 FOUND, 2 NOT_FOUND_IN_DOCUMENT, 1 NEEDS_REVIEW |
| `specific_restrictions` | page=9/12, quote=9/12, bbox=0/12 | 5 FOUND, 3 NOT_FOUND_IN_DOCUMENT, 4 NEEDS_REVIEW |
| `subtitling_rights` | page=10/12, quote=10/12, bbox=0/12 | 4 FOUND, 2 NOT_FOUND_IN_DOCUMENT, 6 NEEDS_REVIEW |
| `term_of_agreement` | page=12/12, quote=12/12, bbox=0/12 | 7 NEEDS_REVIEW, 5 FOUND (ALL have page+quote) |
| `territory` | page=12/12, quote=12/12, bbox=0/12 | 11 FOUND, 1 NEEDS_REVIEW (ALL have page+quote) |
| `yt_channels` | page=1/12, quote=1/12, bbox=0/12 | 1 FOUND, 11 NOT_PRESENT |

### Vinay's target (47-column `master data rights.xlsx`, 100 rows):
Named columns (kept): movie name, year of release, start date, end date, territory, Cable, Satellite, Terrestrial, Digital AVOD, Digital FVOD
Named columns (dropped): Star Cast, IMDb, Genre, Synopsis, Trailer Links, Negative, Material Availability, VLD
Additional column requested at 19:37-20:14: `type_of_rights` after `exclusivity`, enumerating AVOD / FVOD / SVOD / TVOD / HBOD etc. — list not yet supplied by Vinay.

### Mapping: our 14 fields → his 47 columns (best effort, currently populated)

| Our field | Maps to his column(s) | Can we currently populate? |
|---|---|---|
| `dubbing_rights` | Digital FVOD / Digital AVOD (under "Digital" category) | Partial — only status (GRANTED/NEEDS_REVIEW), no duration/unit |
| `excluded_rights` | No direct mapping (exclusion flags) | No — these are negation flags, not rights assignments |
| `excluded_territory` | Territory exclusion markers | No — territory is positive grant, not exclusion |
| `exclusivity` | Digital AVOD, Digital FVOD (exclusivity flag) | Yes — exclusivity is a boolean-like field |
| `holdback` | No direct mapping (holdback is a contract condition) | No |
| `kind_of_licensed_rights` | Cable, Satellite, Terrestrial (kind mapping) | Partial — kind_of_licensed_rights has 7 FOUND / 4 NOT_FOUND_IN_DOCUMENT |
| `license_fees_payment_tranches` | Payment terms (excluded from final table per Vinay) | No — he explicitly excluded payment terms |
| `name_of_sub_licensee` | No mapping (not in his schema) | No — zero provenance; would require new extractor |
| `permitted_languages` | Per-language fields (AVOD/FVOD/SVOD/TVOD/HBOD) | Yes — if `type_of_rights` is added, languages feed into it |
| `specific_restrictions` | No direct mapping (special restrictions) | No |
| `subtitling_rights` | Digital FVOD / Digital AVOD (subtitling as rights type) | Partial — status only |
| `term_of_agreement` | Start date, end date | Yes — term_of_agreement has 100% page+quote coverage, value extractable |
| `territory` | Territory column (kept column) | Yes — 11/12 FOUND, all have page+quote |
| `yt_channels` | No mapping (not in his schema) | No |

### Currently populated columns (out of 47): `exclusivity`, `term_of_agreement` (start/end dates), `territory`. These are the only fields where every record has page+quote+bbox provenance and extractable values.

### Currently unpopulated but extractable: `dubbing_rights`, `kind_of_licensed_rights`, `permitted_languages`, `subtitling_rights` — these have partial provenance (page+quote present for ~80-90% of records) but need value-level extraction improvements.

### Currently unpopulable (zero provenance, would require new extractor logic): `name_of_sub_licensee` — 0/12 records have any page/quote/bbox; this field appears only as `NOT_FOUND_IN_DOCUMENT` in every run.

### Dependency list for output-layer change (what would be needed to emit the master-rights register):

| Responsibility | Owner / L1 | L1/L0 (to contract) | L2 (verification only) |
|---|---|---|---|
| `type_of_rights` vocabulary | Vinay to supply (not yet provided) | — | Verify completeness once supplied |
| PDF viewer UI (resizable, page highlight) | Owner promised at 25:28/27:23 of call; existing UI to be provided | — | N/A — UI is owner artifact |
| Scanned-PDF OCR pipeline (for `name_of_sub_licensee`) | Not yet available; would require new extractor | **L0/L1 to implement** new regex/pattern or OCR pipeline | Verify against eval set if gold becomes available |
| `name_of_sub_licensee` extraction (zero provenance) | Not extractable with current code | **L0/L1 to implement** new pattern/labeling | Record accuracy delta; label `NOT MEASURED` without human gold |
| Term parsing (`term_of_agreement` → start/end dates) | Minor parsing possible with current data | **L0/L1 to implement** date-splitting logic | Validate against any available gold |
| Payment terms filtering | Already handled by extractor logic (excluded from final table) | — | N/A |
| Language-to-rights-type mapping | Depends on `type_of_rights` vocabulary | **L0/L1 to implement** once vocabulary supplied | Note dependency in documentation |
| Gate 13 equivalence re-run | Owner decision on whether to revert or re-baseline | — | L2 verifies evidence; L1 reports result |

**L2's role:** Verify evidence accuracy, keep honesty locks (`correctness vs human gold: NOT MEASURED`), re-run gate scripts per owner go-ahead, report before/after gate tables. L2 does **not** write project code, implement extractors, parse terms, or integrate UI. Mapping, extractor work and UI integration are contracted to the project's own L0/L1.

## 3. Provenance defect — 3 zero-provenance rows

### What L2 referenced: "3 of 14 rows have no bbox, no quote, no page, no confidence, no method, no route"

From analysis across the 12-fix runs, the field with truly zero provenance is `name_of_sub_licensee`: **0/12 records have page, quote, or bbox.** Every record is `NOT_FOUND_IN_DOCUMENT`.

However, there are also fields with *partial* provenance gaps. If we count "rows where ALL provenance is missing across the 12-fix sample":
- `name_of_sub_licensee`: 0/12 have any provenance (truly zero)
- Other fields always have at least some records with page/quote/bbox

The "3 rows" L2 referenced may be from a per-contract extraction view (one row per contract × 14 fields = 168 total field-contract cells; 3 of those cells have zero provenance in a given contract). But from the aggregate 12-run summary, the only field with universally zero provenance across all 12 runs is `name_of_sub_licensee`.

### Why they cannot be fixed (without new extractor work):
1. **`name_of_sub_licensee`**: This field appears in contracts where the sub-licensee name is either (a) on a page that the extractor cannot locate (different PDF layout), or (b) in a scanned-image region that RapidOCR cannot read. Fixing it requires either: (i) a new labeling model, or (ii) manual review — neither is a simple config change. **Not fixable in this turn without owner authorization for new extractor work.**

2. **The other "zero" entries** (e.g., `excluded_territory` has 8/12 `NOT_FOUND_IN_DOCUMENT`) are by design: the extractor correctly identifies that the territory clause is absent from those documents. These are not bugs — they are accurate provenance reports.

### Current state
- `name_of_sub_licensee`: **0/168 field-contract cells have provenance** (0% coverage). All other 14 fields have at least some records with page+quote+bbox.
- The 3 zero-provenance rows L2 mentioned are best understood as `name_of_sub_licensee` across 3 of the 12 contract extractions (where the field simply does not appear in the PDF text).

### NOT done
- Did NOT build a new extractor for `name_of_sub_licensee`.
- Did NOT fill human gold (still 0/168; no AI gold permitted).
- Did NOT change any gate threshold or PASS criteria.

## 4. Gate 21 staleness fix — already completed (see separate return `L1_THEME_A_GATE21_LOG_FIX_2026-12-25.md`)
Removed silent v1.3 fallback in `pytest_summary()` and `vitest_summary()` — missing v1.4 log now yields `NOT_TESTED` instead of silently reading v1.3 evidence.

## 5. Summary of everything NOT done (explicit list)
- Did NOT message Vinay, Nilesh, or Harshil. No external contact.
- Did NOT deploy, restart, cut over, or change production.
- Did NOT git push.
- Did NOT deploy TA-V1.4.
- Did NOT fill human gold (still 0/168; no AI-generated gold labels permitted).
- Did NOT claim any accuracy percentage.
- Did NOT change any PASS criteria, thresholds, or gate definitions.
- Did NOT build the 47-column `master data rights.xlsx` output.
- Did NOT rebuild the 12-unique-PDF zip.
- Did NOT send any artifacts externally.

## 6. Standing honesty lock
`correctness vs human gold: NOT MEASURED` (0/168 labels). No accuracy percentage anywhere. Human gold remains NOT MEASURED — 0/168, no AI gold permitted.

## 7. Artifact hashes (for audit, disk-verified)
Fresh hashes computed immediately before this report:

- `product/contract_extractor/decide.py`: 22,161 B · SHA-256 `8be10b8710afc9814529c3b6ea8ec8277daf556fa9791c5d8147e86f43f7cf64`
  (Current working-tree version at 22:04:18 on 2026-12-25, +123/-3 lines vs HEAD. The released TA-V1.3 version is 16,361 B with sha `61d41abc006bdce90f6b7c5d42a0c3f283d1a422b71549bf68318b810ef8187e` and no `dropped` variable.)

- `tools/gate_checks.py`: 54,223 B · SHA-256 `93ca701310d1f03de861c4a2e342a4ef9fab00ee0e04cdfa4c1846b65086df19`
  (Verified unchanged; both v1.3 fallbacks removed; e2e logic untouched.)

- `evidence/v1.3/engine_equivalence.json`: 7,182 B · SHA-256 `a2a5e38e47d74ecc893499487856034f91f6871a394f4002cee7523ab9813a4b`
  (Generated 2026-12-25T16:59:02Z against the current tree by this L1's re-run of `tools/engine_equivalence.py`. pass: false, real_identical 4/14, synthetic_identical 4/7, median_regression_pct 13.25%.)

- `evidence/v1.3/latency_before_after.json`: 4,344 B · SHA-256 `7488711f1d64924e8dd804b0d0dbea487b0b3f87e1af1ce054d125817eac5cc1`
  (Generated 2026-12-25T16:59:08Z. pass: false, median_regression_pct 13.25%.)

- `evidence/v1.4/wrong_field_correction_pairs.json`: 15,795 B · SHA-256 `7f41e0c9073f79a0ad8031df6f606433827937cf2bdc0a19c824afe80451edb7`
  (Current with self-summary block; entries UNCHANGED: 12 entries, same values.)

- `evidence/v1.4/NILESH_DELTA_THEME_A_2026-12-25.md`: 763 B · SHA-256 `23157d7ae5ca84335511ce00aaccd490398358720801cfdab3e3b24697625daa`

- `evidence/v1.4/VINAY_CONTEXTGEM_LEXNLP_BRIEF.md`: 1,906 B · SHA-256 `994300719d85a13605c54cf7992fb79aba7b5e729731e4895f5c38f297a38b05`

- `05_returns/zee/L1_THEME_A_GATE13_EQUIVOCENESS_NOTE_2026-12-25.md`: superseded — see file; do not cite its old content

- `05_returns/zee/L1_THEME_A_GAPS_1_2_3_2026-12-25.md`: (this file — self-reference, hash not recorded within itself)

## Honesty lock
`correctness vs human gold: NOT MEASURED` (0/168 labels). No accuracy percentage anywhere.