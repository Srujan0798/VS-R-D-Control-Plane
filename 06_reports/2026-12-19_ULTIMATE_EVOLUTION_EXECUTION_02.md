# VS-RDCP Ultimate Evolution — Execution 02

Date: 2026-12-19. Component: read-only Context Assembly Engine. Status: IMPLEMENTED and TESTED. A live sample was produced and hashed. This component is not ACCEPTED and not RUNNING. The same session wrote the engine and the tests, so the run is not INDEPENDENTLY_VERIFIED.

Execution 01 remains `06_reports/2026-12-18_ULTIMATE_EVOLUTION_EXECUTION_01.md`, 32,466 bytes, SHA-256 `7b1b476bc11a3a12082cd7e15839708b8e1c3a32c58e087af7e14baecf745130`. That file is unchanged. Its stored sizes for the active order (96,483 / `d715c3b6…`) and `raw.md` (7,288,637 / `ad3ad188…`) are a historical snapshot. Fresh measurements below supersede those two figures. The claim log was left as that snapshot. No claim line was rewritten.

The active order does not name Execution 02. Nothing in it cancels this control-plane slice. Its newest section is the 19 Dec 2026 Vinay white-band alternative. This execution did not start that lane.

## 1. Fresh baseline and hash measurements

Measured before implementation and again after the live sample. The protected set matched on the second pass.

| Path | Bytes | SHA-256 | Reading |
|---|---:|---|---|
| `01_portfolio/L2_ACTIVE_ORDER.md` | 119,569 | `97d48672b9b0403587454399cc590503fe1093052f63b4832f2b3c4ac2301044` | Current pointer. 739 lines. mtime was already 2026-12-19 01:23:38 at the baseline. |
| `raw.md` | 7,305,892 | `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a` | Matches the pointer sentence at line 712. Body was not copied. |
| `raw_refined.md` | 325,335 | `593b1c2f899afded87082271bb984ecd6aac0578369ba74c1ce07bde4c44a54d` | Hashed only. Treated as synthesis. |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | 6,576 | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` | Register, built 2026-12-15. |
| `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | 20,423 | `d7781be7269d5cee286eadce796c4feb9f02d1c7a32a4c9b752da6364d94f5d0` | Concern rules. |
| `01_portfolio/portfolio_state.yaml` | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | Bytes still match the Execution 01 snapshot. |
| `04_dispatch/TASK_CHECKPOINT_STORE.json` | 53,837 | `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3` | Hashed only. Contents were not loaded. |
| `02_memory/sources/owner_directives/2026-12-15/raw_source_archive_2026-12-10.md` | 5,262,066 | `436024773cac3e1088e6d96213cdfa585979c13e3f6e81925311c934b74d8513` | Archive present. Not duplicated. |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | Eight historical claim lines. Unchanged. |
| `scripts/evidence_claims.py` | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` | Reused. Not edited. |
| `scripts/test_evidence_claims.py` | 6,574 | `e927a26a01793fe208aac2bef76869e51fd53ddfe8ded97adf60c631b7e90238` | Re-run this execution: 11 tests, OK, 0.003s. |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | 14 unchecked boxes, 0 checked. |
| `scripts/execution_gate.py` | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | Pause set still includes `p05_second_brain`. Not edited. |

`06_reports/2026-12-18_NIGHT_SEND_PACK.md` is absent. The engine reports that path as MISSING.

A byte MATCH against the claim log is a measurement. It is not acceptance. The fresh measurements of the active order and `raw.md` are also measurements, not acceptance.

## 2. Exact files inspected

Read in full for this execution:

- `01_portfolio/L2_ACTIVE_ORDER.md`, all 739 lines. Lines 1–250 and 540–739 were already in the working set. Lines 251–539 were read before any Execution 02 file was written. Lines 680–739 were read again before the live slices were chosen.
- `scripts/evidence_claims.py` functions `sha256_file`, `load_claims`, `resolve_current`, `measure_file_claim`, `instruction_reduced`, `dispatch_omits`.
- `scripts/l2_owner_index/parse_raw.py` (`parse_entries` only; `main()` was not run).
- `scripts/l2_owner_index/refined_crossref.py`.
- `06_eval/evidence_claims/claims.jsonl`.
- `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md`, lines 1–20, then a checkbox count over that span.

Read in bounded slices:

- `scripts/l2_owner_index/assemble_index.py`, loader and writer shape through the O-0001..O-1040 assertion.
- `scripts/l2_owner_index/validate_index.py`, the same frozen range.
- `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md`, header, R1, R2, R18 heading, and the opening quote at lines 7–8.
- `01_portfolio/OWNER_INSTRUCTION_REGISTER.md`, lines 1–50. Line 21 was used as synthesis.
- `raw.md`, lines 1–40 only. The preamble counts at lines 5–8 were cited. No O-block body from the live file was copied.
- `scripts/execution_gate.py`, line 19.
- `01_portfolio/portfolio_state.yaml`, the `hack7_status.rag_rl` line.

Hashed and not opened: `raw_refined.md`, `04_dispatch/TASK_CHECKPOINT_STORE.json`, the 10 Dec raw archive, `01_portfolio/project_registry.yaml` (bytes still match the Execution 01 snapshot; the body was not compared with the 16:20 L1 list).

`build_batches.py`, `validate_mappings.py`, and `spotcheck.py` were identified by function inventory. They were not executed. They write batch or check files for the 17 Dec index.

Medical pages, crops, masks, OCR text, and prescription attachments were not opened.

## 3. Existing components reused

| Component | Reuse | Why it cannot be the assembler |
|---|---|---|
| `parse_entries` | Called on synthetic O-blocks. | It returns O-records and has no query, project boundary, reduction check, or omission check. `parse_raw.main()` writes `02_memory/knowledge/_l2_staging/parsed_owner_entries.json` and assumes O-0001..O-1040. The live file now runs through O-1052 according to the pointer. `main()` was not run. |
| `assemble_index.py` | Not called. | It writes three dated 17 Dec deliverables and asserts the same frozen id range. |
| `refined_crossref.py` | Not called. | `main()` writes a heading map. Refined text is synthesis. |
| `validate_index.py` | Not called. | It checks the 17 Dec index against O-0001..O-1040. |
| `instruction_reduced` | Called for every candidate reduction. | Detects a lost required phrase. It does not retrieve context. |
| `dispatch_omits` | Called for every stakeholder requirement when dispatch text is present. | Detects an omitted requirement. It does not retrieve context. |
| `measure_file_claim`, `sha256_file`, `load_claims`, `resolve_current` | Called by the live request against the existing claim log. | They compare or follow claim lines. They do not assemble a context result. `append_claim` was not called. |

No second index and no second claim log were created.

## 4. Implementation and data model

New module: `scripts/context_assembly.py`. Schema: `context-assembly-1`.

`assemble(request)` is read-only. It returns a dict and writes nothing. `build_live_request(root)` reads the bounded slices in section 7 and fills measurements. The CLI accepts `--out` only under `06_eval/context_assembly/` and only for a `.json` file.

Request fields:

- `query` (required)
- `project` (optional). A record whose project is set to something else is excluded, including when its words overlap the query.
- `records`: `record_id`, `kind`, `role`, `text`, `project`, `concern_facet`, `contradicts`, `citation_only`, `status_hint`, `provenance`
- `required_phrases`, `candidate_text`
- `stakeholder_requirements`, `dispatch_text`
- `owner_log_text` (optional). Passed to `parse_entries`.
- `file_claims`, `claim_log`, `claim_log_root_id`, `claims_store`, `measure_root`

Kinds, kept distinct on every statement: `OWNER_STATED`, `STAKEHOLDER_STATED`, `SOURCE_EVIDENCE`, `SYNTHESIS`, `UNKNOWN`.

Roles: `instruction`, `concern`, `fact`, `event`, `synthesis`, `constraint`, `commitment`, `decision`, `unknown`.

Provenance on every statement: `path` or `missing`, `sha256`, `sha256_status` (`present`, `unknown`, or `missing`), `byte_size`, `line_start`, `line_end`, `section`.

Result fields: `statements`, `owner_instructions`, `concerns`, `facts_and_events`, `synthesis`, `constraints`, `stakeholder`, `contradictions`, `stale`, `missing`, `unknowns`, `reductions`, `omissions`, `excluded_by_boundary`, `current_truth`.

Rules the function enforces:

- `authority` is `raw_source`. `refined_is_not_authority` is true. A `SYNTHESIS` row stays labeled synthesis.
- `candidate_text` is checked with `instruction_reduced` and is never written over the owner row. `candidate_replaced_owner` is false.
- `dispatch_omits` records an omission. It does not insert the missing requirement into the dispatch.
- Two records that name each other both stay in `statements`. Neither is copied into `current_truth`.
- A claim whose fresh hash or size differs is `STALE`. A separate fresh-measure row carries the new hash. The stored claim text stays on the stale row. A MATCH is `CURRENT` only as a measurement, with `measurement_is_not_acceptance` true.
- `resolve_current` marks an ancestor superseded only along a real `supersedes` chain. Unrelated claim lines stay on their own measurement.
- `citation_only` keeps the path, line, and SHA-256, and leaves `text` empty. The source body is not copied into the result.
- A missing provenance with empty text becomes `MISSING` or `UNKNOWN`. A missing provenance that already carries text raises `AssemblyError`.
- Lines that this live request marked withheld (active-order lines 720–738) are cited by path, line range, and file hash. Their text is not copied.

## 5. Exact files created or modified

Created:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `scripts/context_assembly.py` | 27,993 | `f78069e0d04834b7ce6efd06f54be6cc8bd26f10173064f672a67c521d6f1cc2` |
| `scripts/test_context_assembly.py` | 15,798 | `521f71131715a235a1bbda0cc9c87db946f249f0c5c6d311ce3b44fed436865b` |
| `06_eval/context_assembly/live_sample.json` | 79,416 | `62a2dd67f7c275431cf1f3d32b5f289ddf280ca223eac9d528736bd8a43890f2` |
| `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_02.md` | this file | measured after write; see the seal under section 12 |

No existing report, claim log, raw file, register, active order, checkpoint store, portfolio YAML, or source archive was edited.

## 6. Tests and actual execution results

Command, from `scripts/`:

```
python3 test_context_assembly.py -v
```

Result: 14 tests, OK, 0.001s, exit 0.

| Test | Fixture | Result |
|---|---|---|
| 1. Owner wording preserved | SYNTHETIC | `owner-1` text equals the fixture string. `wording_preserved` true. |
| 2. Keyword reduction | SYNTHETIC candidate `send zip checklist` | `reduced` true. Lost phrase `Do not send the zip`. Owner row still holds the full sentence. |
| 3. Concern and objective | SYNTHETIC | Facets `emotional` and `practical` both present. |
| 4. Project boundary | SYNTHETIC `project=vault_vision` | `rag-note` is in `excluded_by_boundary`. Its sentence is absent from the JSON. `vision-note` remains. |
| 5. Stakeholder omission | SYNTHETIC | `dispatch_omits` true for `hold the external send until the owner approves`. The stakeholder row remains. |
| 6. Contradiction | SYNTHETIC counts 4 and 12 | Both sentences remain. Neither id is in `current_truth`. |
| 7. Stale claim | SYNTHETIC hashes `11…` vs `22…` | Stored claim `STALE`. Fresh row holds `22…`. Stored id is absent from `current_truth`. |
| 8. Raw cited, not copied | SYNTHETIC sentinel body | Sentinel string is absent from the JSON. Path, line 100, and stated-text SHA-256 remain. |
| 9. Missing source | SYNTHETIC absent path | Status `MISSING`. `text` is null. |
| 10. Provenance | SYNTHETIC | Every statement has a path or `missing`, and a `sha256_status`. |
| Extra. Synthesis stays synthesis | SYNTHETIC | Owner sentence unchanged. `refined_is_not_authority` true. |
| Extra. `parse_entries` | SYNTHETIC `O-0007` | Retrieved text is `Keep the synthetic owner sentence exactly.` Provenance section `O-0007`. |
| Extra. Invented text on a missing file | SYNTHETIC | `AssemblyError`. |
| Extra. Unrelated claim | SYNTHETIC supersession chain | Ancestor `SUPERSEDED`. Side claim stays `CURRENT` with measurement `MATCH`. |

Command:

```
python3 test_evidence_claims.py
```

Result: 11 tests, OK, 0.003s, exit 0. The Execution 01 registry still passes.

## 7. Live context assembly sample

Command:

```
python3 context_assembly.py --out "/Users/srujansai/Desktop/VS R&D CP/06_eval/context_assembly/live_sample.json"
```

Exit 0. 26 statements. Query: `owner concern raw authority pause boundary stakeholder blockers`. Project filter: `control_plane`.

Citations from that file:

- Owner quote, `OWNER_STATED`, concern facet `emotional`, status `CURRENT`. Source `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` lines 7–8, file SHA-256 `d7781be7269d5cee286eadce796c4feb9f02d1c7a32a4c9b752da6364d94f5d0`. Wording in the sample: "make my every concern as a rule and some instructions what all you to follow." The following line of the quote is kept in the sample. This file attributes the quote to Srujan. This run did not locate that sentence inside an O-block.
- R1, lines 12–16 of the same file, kind `SYNTHESIS`, facet `practical`. The rule prose is a formulated rule in that document.
- Register line 21, `01_portfolio/OWNER_INSTRUCTION_REGISTER.md`, kind `SYNTHESIS`: raw.md is verbatim and append-only, and raw_refined.md is the index. File SHA-256 `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e`.
- `raw.md` citation row: text empty, `citation_only` true, 7,305,892 bytes, SHA-256 `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a`.
- Active order line 712, status `UNRESOLVED`: the pointer states O-1052, 1,052 O + 1,098 A + 18 S, and the same raw hash. This engine did not recount headings.
- Active order lines 5–8 of `raw.md`, status `STALE`: the preamble still says O-0001–O-1032 and 2,148 entries. Both the preamble and line 712 stay visible. The pair is `CONTRADICTED`. Neither was edited.
- Active order line 19 and `scripts/execution_gate.py` line 19 are both visible and paired as `CONTRADICTED`. Line 19 records that only RAG-RL and Vault Vision remain paused. The gate still has `PAUSED_OR_HELD_LANES = {"rag_rl", "vault_vision", "p05_second_brain"}`.
- Active order line 698 restates the two-lane pause. It is a later sentence in the same file. It was not used to delete line 19 or the gate line.
- Stakeholder row is active order line 716, kind `STAKEHOLDER_STATED`. The recorded request includes "without date" and "let me know any blockers are there."
- Dispatch text used for the omission check is the no-send sentence at line 718. Both requirements are `omitted: true`. The stakeholder row was kept. Nothing was sent.
- Hack7 gate: `unchecked boxes 14; checked boxes 0`, status `CONTRADICTED` against portfolio line `hack7_status.rag_rl: reviewed-core-0.1.0-independent-adapter-adopted`, which is `STALE` as a current-adoption claim. The portfolio file's bytes still MATCH the Execution 01 snapshot.
- Lines 720–738 of the active order: status `PRESENT_WITHHELD`, text empty, file hash of the whole order retained. Those lines name identity fields. They were not copied into the sample. A scan of the sample found none of: gender, ALIAS, ENTRY NO, patient identity, phone.

Claim-log comparison inside the same sample:

| Claim | Stored | Fresh | Measurement |
|---|---|---|---|
| `snap-01_portfolio-L2_ACTIVE_ORDER.md` | 96,483 / `d715c3b6…` | 119,569 / `97d48672…` | STALE |
| `snap-raw.md` | 7,288,637 / `ad3ad188…` | 7,305,892 / `11366942…` | STALE |
| `portfolio_state.yaml` | 13,734 / `fec172b4…` | same | MATCH |
| `project_registry.yaml` | 7,929 / `ac6ee21d…` | same | MATCH |
| Hack7 gate | 1,404 / `a24b1eef…` | same | MATCH |
| Morning status 18 Dec | 1,742 / `fc23fc20…` | same | MATCH |
| Theme B ramp hold | 687 / `e7fac9f2…` | same | MATCH |
| Night pack 17 Dec | 1,802 / `44d5767a…` | same | MATCH |

The two STALE rows remain in the sample. Their fresh-measure siblings carry the new hashes and are marked `measurement_is_not_acceptance`.

## 8. Owner-intent and concern preservation

On the synthetic fixture, the full owner sentence survives a keyword candidate. `instruction_reduced` is true, and the owner row is still the original sentence.

On the live quote, the candidate `make concerns into rules` loses `every concern` and `what all you to follow`. `reduced` is true. `candidate_replaced_owner` is false. The quote row still holds the original two lines.

The emotional quote and the practical R1 / register rows are both in the sample. The register and R1 stay `SYNTHESIS`. They do not replace the quote, and they do not replace `raw.md`.

`parse_entries` preserved a synthetic O-block exactly. It was not pointed at the live `raw.md`, because that would load the whole owner log into the process for a citation the sample is required to keep as a reference.

## 9. Contradictions, stale records, and unknowns

Left visible on purpose:

- `raw.md` preamble counts versus pointer line 712. Preamble `STALE`. Pointer count `UNRESOLVED` until a heading recount exists.
- Execution 01 claim lines for the active order and `raw.md`, versus the fresh hashes. Old lines `STALE`.
- Gate pause set of three lanes versus the 14:23 / 16:20 sentences that leave only RAG-RL and Vault Vision paused. Both sides `CONTRADICTED` as a pair. The gate was not changed.
- Portfolio `hack7_status.rag_rl` adoption sentence versus 14 open and 0 checked boxes on the South gate. Adoption sentence `STALE`. Gate count `CONTRADICTED` as a pair. No box was checked.
- `06_reports/2026-12-18_NIGHT_SEND_PACK.md` is `MISSING`.
- Active-order lines 720–738 are `PRESENT_WITHHELD`.
- `raw_refined.md` was not opened, so no refined section was promoted to owner intent.
- `project_registry.yaml` bytes MATCH the 18 Dec snapshot. Whether its L1 ids match the 16:20 roster was not read, so that comparison is unknown.
- The checkpoint store was hashed and not parsed.

The engine does not choose a winner among these pairs.

## 10. Proof that protected source files were unchanged

A SHA-256 and byte size were taken for the protected set before the tests and the live sample, and again after `live_sample.json` was rewritten. The two lists were identical, including:

- `raw.md` 7,305,892 `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a`
- archive 5,262,066 `436024773cac3e1088e6d96213cdfa585979c13e3f6e81925311c934b74d8513`
- active order 119,569 `97d48672b9b0403587454399cc590503fe1093052f63b4832f2b3c4ac2301044`
- checkpoint store 53,837 `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3`
- claim log 2,738 `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1`
- Execution 01 report 32,466 `7b1b476bc11a3a12082cd7e15839708b8e1c3a32c58e087af7e14baecf745130`

`parse_raw.py`, `assemble_index.py`, `evidence_claims.py`, `execution_gate.py`, the register, the concerns file, portfolio YAML, and `raw_refined.md` were in the same unchanged set.

## 11. Remaining limitations

- The live sample cites `raw.md` by hash. It does not retrieve a live O-id. Heading counts in the preamble and at pointer line 712 were not recounted, so the 1,052 / 1,098 / 18 split stays pointer text.
- Retrieval is token overlap of length 4 or more, plus explicit anchors and contradiction partners. It is not a semantic index over the owner log.
- The owner quote used live is the concerns file's attributed blockquote, not an O-block located in `raw.md`.
- `raw_refined.md`, the checkpoint store, and the project-registry body were not read.
- Lines 720–738 were withheld. Their white-band instruction remains in the active order for the medical lane. This session did not open that packet or send anything.
- A MATCH or a fresh hash is not acceptance, not a release, and not a process census.
- Tests and the live run were executed in this session. There is no second reviewer.
- The engine is a library plus a one-shot CLI. It is not a resident service, so RUNNING would be the wrong label.

## 12. Recommended Execution 03

From the measurements in this run, the next safe slice is a read-only raw-log census that does not copy bodies:

1. Recount O, A, and S headings in `raw.md` and write only the counts, with the file hash, under a new `06_eval` directory. That resolves the UNRESOLVED pointer sentence at line 712 against the STALE preamble at lines 5–8, or it records a third figure if the recount disagrees with both.
2. Add a single-id lookup on top of `parse_entries` that, for one requested O-id, returns the line number and `stated_text_sha256` and does not put the body in the output. The synthetic O-0007 test already shows the parser preserves wording when a test asks for the body. The live path still lacks the citation-only form.
3. Leave `claims.jsonl` untouched unless the owner asks for new claim ids. If asked, append superseding lines for `snap-01_portfolio-L2_ACTIVE_ORDER.md` and `snap-raw.md` only. Do not rewrite the eight existing lines.
4. Leave `execution_gate.py` untouched until the owner decides whether `p05_second_brain` stays in `PAUSED_OR_HELD_LANES`. The 14:23 order and the gate both remain in force as files. This session does not pick one.
5. Leave the Hack7 gate unchecked. The measured count is 14 open and 0 checked.
6. Do not start the white-band lane, OCR, Theme B, MediaCell send, RAG-RL, or Vault Vision from that census.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.

Seal of the bytes above this line: 21691 bytes, SHA-256 `68f343a8107d27aaf38d4f69b984c4d64a9b44320e5fc6f6326e302098aee0e3`.
