# 2026-12-17 - L2 owner-concern index draft return

Worker: L2 memory-indexing worker (SubQ Savant). Work was read-only on `raw.md`, backups and source databases; the only writes are the three requested deliverables plus internal working files under `02_memory/knowledge/_l2_staging/` and `scripts/l2_owner_index/`.

## Result

- Rows written: **1040** (`O-0001`-`O-1040`), no gaps, no duplicate owner IDs.
- Distinct texts: 678; duplicate-text groups: 166 covering 528 rows (all kept, each row indexed separately).
- Text hash validation: 1040/1040 rows re-hashed from the parsed text and matched the sha256 stated in `raw.md`.
- Semantic mapping: 8 batch files, 678 distinct texts mapped, every hash exactly once (`validate_mappings.py`: all checks passed).
- Low-confidence rows: 178 owner rows (70 distinct texts), flagged with `L2 verify with owner:` actions, not guessed.
- Index sha256: `f77c7676a8c85ccc33c4c0ad9135cafa3acb603081d6df89d86569061787e68d`
- Source `raw.md` sha256: `ad3ad1885facdae9d1a522fd502702d8cf7638833aaeb85dcbd5746cdf7a3546`

## Exact commands

```
python3 scripts/l2_owner_index/parse_raw.py
python3 scripts/l2_owner_index/build_batches.py
python3 scripts/l2_owner_index/refined_crossref.py
python3 scripts/l2_owner_index/validate_mappings.py
python3 scripts/l2_owner_index/assemble_index.py
python3 scripts/l2_owner_index/validate_index.py
```

## Counts

| dimension | counts |
|---|---|
| status | active: 553, completed: 33, conflicting: 1, superseded: 2, unresolved: 451 |
| confidence | high: 643, low: 178, medium: 219 |
| concern family | ambiguous: 121, cleanup_canonical: 53, commercial: 5, evals_rl: 1, execution_delegation: 287, harness_hack7: 7, maya_muni: 14, media_cell: 9, medical_dataset: 60, memory_ingestion: 138, meta_instruction: 67, p05_second_brain: 66, p05_zee_theme_b: 1, paseo_orchestration: 22, privacy_boundaries: 4, provider_config: 48, rag_rl: 45, vault_vision: 11, vinay_relationship: 81 |
| affected project | CROSS-PROJECT: 352, HARNESS-PROVIDERS: 50, MAYA-MUNI: 14, MEDIACELL: 25, MEDICAL: 88, P05-SECOND-BRAIN: 93, P05-ZEE-A: 26, P05-ZEE-B: 24, PERSONAL: 8, RAG-RL: 72, UNROUTED: 174, VAULT-VISION: 27, VS-RDCP: 246 |

## Low-confidence rows (flagged for L2, not guessed)

O-0006, O-0010, O-0017, O-0022, O-0035, O-0037, O-0038, O-0039, O-0040, O-0046, O-0047, O-0048, O-0076, O-0099, O-0100, O-0113, O-0114, O-0123, O-0124, O-0125, O-0128, O-0129, O-0175, O-0194, O-0195, O-0212, O-0213, O-0226, O-0227, O-0242, O-0243, O-0244, O-0245, O-0256, O-0259, O-0265, O-0268, O-0271, O-0275, O-0276, O-0279, O-0285, O-0290, O-0291, O-0298, O-0299, O-0301, O-0306, O-0307, O-0318, O-0319, O-0323, O-0324, O-0338, O-0339, O-0340, O-0341, O-0343, O-0357, O-0364, O-0365, O-0366, O-0368, O-0375, O-0378, O-0421, O-0472, O-0474, O-0507, O-0508, O-0509, O-0510, O-0522, O-0523, O-0524, O-0525, O-0526, O-0554, O-0556, O-0558, O-0559, O-0560, O-0561, O-0562, O-0572, O-0577, O-0579, O-0585, O-0594, O-0600, O-0608, O-0645, O-0655, O-0656, O-0657, O-0658, O-0659, O-0660, O-0661, O-0662, O-0663, O-0665, O-0666, O-0667, O-0668, O-0669, O-0670, O-0674, O-0680, O-0682, O-0708, O-0716, O-0725, O-0734, O-0735, O-0746, O-0765, O-0766, O-0772, O-0779, O-0780, O-0781, O-0782, O-0783, O-0784, O-0785, O-0786, O-0795, O-0803, O-0806, O-0831, O-0832, O-0835, O-0836, O-0854, O-0859, O-0885, O-0889, O-0890, O-0901, O-0907, O-0913, O-0920, O-0922, O-0927, O-0928, O-0929, O-0930, O-0931, O-0932, O-0933, O-0934, O-0935, O-0936, O-0937, O-0938, O-0939, O-0940, O-0941, O-0942, O-0943, O-0947, O-0948, O-0949, O-0950, O-0951, O-0952, O-0953, O-0954, O-0958, O-0959, O-0965, O-0974, O-0993, O-0999, O-1006, O-1021, O-1037

## Unmapped rows

None. Every owner ID `O-0001`-`O-1040` has exactly one row.

## Coverage caveats

- `raw_refined.md` references 589 owner IDs; 589 of the 1040 indexed rows have a refined reference. The remaining 451 rows are indexed here from `raw.md` directly. This is a guide cross-check only - **no refined-index integration is claimed**; L2 must independently verify and integrate this draft.
- `raw.md` was only read: its sha256 is unchanged (`ad3ad1885facdae9d1a522fd502702d8cf7638833aaeb85dcbd5746cdf7a3546`). `raw_refined.md` was also only read by this worker; it changed on disk at 17:07 during this run (concurrent L2-orchestrator Rev 3 update, 318,463 -> 321,054 bytes), so the guide cross-check reflects the current on-disk version.
- Long entries were mapped from their full text (mapping workers were instructed to read every entry in full), not from a keyword filter; primary concerns summarize the owner's ask and the raw entry remains the retrieval target. Where the mapping could not determine meaning with confidence, the row carries `confidence: low` and a `L2 verify with owner:` action instead of a guess.
- Status reflects what the entry itself states or clearly implies, with two documented cross-entry adjudications (see `O-0996` and `O-1013` in `_l2_staging/adjudications.json`). It does not claim any task was completed from an agent summary; absence of closure evidence defaults to `unresolved`.
- Validation: `validate_index.py` re-parsed `raw.md` independently and recomputed all 1,040 text hashes; result `PASS: 1040 rows, every text hash recomputed from raw.md and matched, all required fields present`.
- Internal working state (not a deliverable, not canonical): `02_memory/knowledge/_l2_staging/` and `scripts/l2_owner_index/`.

## Deliverables

- `02_memory/knowledge/OWNER_CONCERN_INDEX_2026-12-17.jsonl` (1487364 bytes, sha256 `f77c7676a8c85ccc33c4c0ad9135cafa3acb603081d6df89d86569061787e68d`)
- `02_memory/knowledge/OWNER_CONCERN_COVERAGE_2026-12-17.json`
- `06_reports/2026-12-17_OWNER_CONCERN_INDEX_RETURN.md`

