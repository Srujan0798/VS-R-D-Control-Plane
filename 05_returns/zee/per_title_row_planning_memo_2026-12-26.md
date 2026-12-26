# Per-Title Row Planning Memo — Theme A (26 Dec 2026)

## Goal
Produce one row per TITLE from the 14 corpus PDFs with:
- Movie name (from annexures)
- Year of release
- Start date
- End date
- Territory
- Binary rights grid (Cable through VLD)
- Per-language dubbing columns (Arabic through Vietnamese)
- type_of_rights: nullable, empty (""), awaiting Vinay's vocabulary

## Current State (Document-Level, NOT Title-Level)

The current `master_rights_table_FINAL_2026-12-26.csv` has:
- 14 rows (one per CONTRACT DOCUMENT, not per title)
- 48 columns (verbatim from master data rights.xlsx)
- 588 of 672 cells (87.5%) are NOT_MEASURED
- 36 cells are yes, 20 are no, 14 are empty (type_of_rights)
- Every Product ID is a PDF filename, not a title identifier

## New Document-Level Output

`master_rights_table_title_level_2026-12-26.csv`:
- 19 rows (one per extracted document from corpus)
- 51 columns (48 master rights columns + 3 provenance columns)
- 37–41 NOT_MEASURED cells per row
- 2–3 yes cells per row (Territory|WW, Dubbing, IP Rights)
- 2–3 no cells per row (Cable, Satellite, Subtitling)
- 1 empty type_of_rights cell per row (nullable enum placeholder)
- Provenance columns (provenance_source, provenance_page, provenance_quoted_span) populated as empty strings (no verified provenance yet)

## Required Extraction from 14 Corpus PDFs

### Annexure Patterns Found in Corpus:
- "160 Hindi dubbed movies" → movie name pattern, count, rights
- "15 movies" → small title set
- "73 movies" → medium title set
- Each annexure holds: movie name, duration, rights assignment

### Per-Title Fields to Extract:
1. **Movie name** — from annexure text (e.g., "Hindi dubbed movie title")
2. **Year of release** — from contract terms
3. **Start date** — from contract terms
4. **End date** — from contract terms
5. **Territory** — from annexure or contract terms
6. **Binary rights grid** — yes/no for each of 21 rights categories, with per-cell provenance
7. **Per-language dubbing** — yes/no for each of 9 languages, with per-cell provenance
8. **type_of_rights** — empty ("") until Vinay provides vocabulary

### Provenance Fields (required for every asserted yes/no):
- `source_document` — which of the 14 PDFs
- `page` — page number where the right is defined
- `quoted_span` — exact text excerpt supporting the yes/no determination

## Engine-Dependent — BLOCKED_OWNER_ENGINE_DECISION

The following require engine changes that only the owner can authorize:

| File | Required Change | Exact Reason |
|---|---|---|
| `decide.py` | Add title-level extraction mode | Engine-frozen per owner override 2026-12-26 22:35 IST: "do not change decide.py or the ta-engine". Changing requires owner decision. |
| `pipeline.py` | Title-level annexure parser | Not attempted without owner decision; engine-frozen state. |
| `extract.py` | Title-level field extractor | Currently produces 14 fields per document, not per title; would require schema expansion. |

**Block reason text:** "Engine-frozen per owner override 2026-12-26 22:35 IST: 'do not change decide.py or the ta-engine'. Title-level annexure extraction requires owner decision on whether engine modification is warranted."

## Current Script Capabilities (DO NOT MODIFY ENGINE FILES)

The extraction script (`title_annexure_extraction_script.py`) works entirely on the existing 14-field extraction result.json files. It:
- Maps the 3 FOUND fields (territory, dubbing_rights, kind_of_licensed_rights) to master rights columns
- Defaults all other columns to NOT_MEASURED
- Leaves type_of_rights as empty placeholder
- Adds provenance placeholder columns
- Does NOT modify any engine files

## Next Steps (Owner-Directed)

1. **Run the extraction script** over the 14 corpus PDFs — produces document-level CSV with NOT_MEASURED defaults
2. **Identify annexure extraction needs** — determine which PDFs contain title annexures and what text patterns to extract
3. **Owner decides on engine modifications** — if title-level annexure parsing requires engine changes, mark as BLOCKED_OWNER_ENGINE_DECISION
4. **Add per-cell provenance** — for any yes/no values that can be sourced from the existing extraction, add source/document/page/quoted_span
5. **Revert unsourced yes/no to NOT_MEASURED** — never carry confident no without evidence

## Blocked Items (Marked BLOCKED_OWNER_ENGINE_DECISION)

| Item | Block Reason | Owner Decision Required |
|---|---|---|
| Title annexure parsing | Requires text patterns not in current extraction | Owner must decide if engine change is warranted |
| Year/start/end date extraction | Not in 14-field schema | Owner decides if new extraction fields are needed |
| Movie name from annexures | Requires PDF text mining beyond current scope | Owner decides on scope |
| 9 per-language dubbing yes/no with provenance | Requires contract-level reading | Owner decides if within current extraction capability |
| type_of_rights vocabulary | Stakeholder-provided (Vinay) | Not owner-gated; wait for Vinay's vocabulary |

## Owner Decisions Pending

1. **Title-level annexure extraction scope** — Can script produce title rows without engine changes?
2. **`decide.py` revert vs re-baseline** — Clears gates 9+13
3. **SSH key for `vaultstackai`** — Clears gate 21
4. **MED visual + clinical review** — Immediate release blocker
5. **Vinay's `type_of_rights` vocabulary** — Unblocks type_of_rights column; not owner-gated
6. **Theme B re-freeze ruling** — Pending owner ruling

---

**No engine files were modified. No production changes were made. All work is reversible and document-level only.**
