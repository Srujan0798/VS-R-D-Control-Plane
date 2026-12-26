# VS-RDCP Ultimate Evolution — Execution 03

Date: 2026-12-19. Component: read-only raw source census and exact O-ID retrieval. Status label: IMPLEMENTED and TESTED. A live census, five live lookups, and one citation sample were produced and hashed. Same-session tests are not an independent verification. A measurement is not acceptance.

Execution 01 remains `06_reports/2026-12-18_ULTIMATE_EVOLUTION_EXECUTION_01.md`, 32,466 bytes, SHA-256 `7b1b476bc11a3a12082cd7e15839708b8e1c3a32c58e087af7e14baecf745130`. Execution 02 remains `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_02.md`, 21,816 bytes, SHA-256 `39500574934cd39e4116ba4e9fd6da39b7d73097b8bc2f23be6d72b829060f94`. Both files match the pre-implementation baseline. The Execution 02 live sample `06_eval/context_assembly/live_sample.json` is unchanged at 79,416 bytes, SHA-256 `62a2dd67f7c275431cf1f3d32b5f289ddf280ca223eac9d528736bd8a43890f2`.

The active order does not name Execution 03. Its header is "Updated 18 Dec 2026 14:31 IST". Its newest section remains the 19 Dec 2026 Vinay white-band alternative. This execution did not start that lane, did not send anything, and did not edit the order.

## 1. Fresh baseline

Protected files were hashed before implementation and stored at `/tmp/e3_before.txt`. They were hashed again this turn, after the census artifacts and after the test rerun, and before this report existed. Every protected path matched the baseline except `scripts/context_assembly.py`, which this execution extended.

| Path | Bytes | SHA-256 | Reading |
|---|---:|---|---|
| `raw.md` | 7,305,892 | `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a` | Unchanged. Matches pointer line 712. |
| `01_portfolio/L2_ACTIVE_ORDER.md` | 119,569 | `97d48672b9b0403587454399cc590503fe1093052f63b4832f2b3c4ac2301044` | Unchanged. 739 lines. |
| `raw_refined.md` | 325,335 | `593b1c2f899afded87082271bb984ecd6aac0578369ba74c1ce07bde4c44a54d` | Hashed only. Treated as synthesis. Body not opened. |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | 6,576 | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` | Unchanged. |
| `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | 20,423 | `d7781be7269d5cee286eadce796c4feb9f02d1c7a32a4c9b752da6364d94f5d0` | Unchanged. |
| `01_portfolio/portfolio_state.yaml` | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | Bytes still match Execution 01. |
| `04_dispatch/TASK_CHECKPOINT_STORE.json` | 53,837 | `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3` | Hashed only. Contents not loaded. |
| `02_memory/sources/owner_directives/2026-12-15/raw_source_archive_2026-12-10.md` | 5,262,066 | `436024773cac3e1088e6d96213cdfa585979c13e3f6e81925311c934b74d8513` | Archive present. Not rewritten and not duplicated. |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | Eight historical lines. Not appended. |
| `scripts/evidence_claims.py` | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` | Not edited. Not re-run against the live log. |
| `scripts/test_evidence_claims.py` | 6,574 | `e927a26a01793fe208aac2bef76869e51fd53ddfe8ded97adf60c631b7e90238` | Not edited. Not re-run this execution. |
| `scripts/l2_owner_index/parse_raw.py` | 4,236 | `06104b3c088dcbbe6b92d31998d3d93fc60f85c23b318d672bf7b29f6d587307` | Heading rule reused. `main()` not run. |
| `scripts/l2_owner_index/assemble_index.py` | 16,163 | `83661bce0921123a12f167d47f8a082e23d52d7db976a2c3f00731c6d359713b` | Not run. |
| `scripts/l2_owner_index/refined_crossref.py` | 1,164 | `7d26605f442cf8b1f957a8f055d9401ecabeeb0c12d1e410f6ba7c05809e2262` | Not run. |
| `scripts/l2_owner_index/validate_index.py` | 4,209 | `4fa30ce8a548dde19b6903feb0cb1678f997e201feba6087282675d78db75c4e` | Not run. |
| `scripts/execution_gate.py` | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | Not edited. |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | 14 open boxes, 0 checked. |
| `scripts/test_context_assembly.py` | 15,798 | `521f71131715a235a1bbda0cc9c87db946f249f0c5c6d311ce3b44fed436865b` | Unchanged. Re-run this turn. |
| `scripts/context_assembly.py` | 31,650 | `e51b3593b83394aa1a653b58211af85071e4be52abfc1a79d99d138f2029ad0e` | Extended. Baseline was 27,993 bytes, `f78069e0d04834b7ce6efd06f54be6cc8bd26f10173064f672a67c521d6f1cc2`. |

`06_reports/2026-12-18_NIGHT_SEND_PACK.md` remains absent. It was not created.

## 2. Exact source structure inspected

`scripts/l2_owner_index/parse_raw.py` line 15 defines the strict record heading:

`^## ([OAS])-(\d{4})\s*$`

A recognized record is a line that matches that rule. `parse_entries` keeps only kind `O` and returns the fenced body. Its `main()` writes `02_memory/knowledge/_l2_staging/parsed_owner_entries.json`. This execution did not call `main()`, `assemble_index.py`, `refined_crossref.main()`, or `validate_index.py`.

The live preamble, lines 1–12, was read again this turn. Its own arithmetic is consistent:

- Line 5: Part I, 568 entries, `O-0001`–`O-0568`.
- Line 6: Part II, 1,098 entries, `A-0001`–`A-1098`.
- Line 7: Part III, 18 entries, `S-0001`–`S-0018`.
- Line 8: Part IV, 464 entries, `O-0569`–`O-1032`. Cumulative sentence: 2,148 entries, 1,032 owner-typed `O-0001`–`O-1032`, plus 1,098 A and 18 S.

568 + 1,098 + 18 = 1,684. 568 + 464 = 1,032. 1,032 + 1,098 + 18 = 2,148. The census parser extracts only that cumulative sentence. The part bullets above are from the direct read, not from extra JSON fields. The preamble also says the 1,684 Dec 10 entries remain above line 62,395 and in the archive. This execution did not re-audit that line boundary as a separate proof. The last S heading is at line 62,385.

Pointer line 712, re-read this turn, says raw owner memory was append-only updated through `O-1052`: 1,052 O + 1,098 A + 18 S = 2,168 entries, 7,305,892 bytes, SHA-256 `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a`. Lines 720–738 were not copied.

The heading census walks the file in order. A headings begin at line 28,493. S headings run from line 62,181 through line 62,385. Later O headings continue after that block: `O-1032` starts at line 88,511 and `O-1052` starts at line 89,469. The file ends at line 89,481 on `O-1052`.

Lines that start with a hash mark and are not strict O/A/S headings are counted and their text is withheld. This execution found 1,027 unrecognized level-2 headings, 415 deeper or unspaced hash lines, and 175 mid-line hash marks. 1,052 + 1,098 + 18 + 1,027 + 415 = 3,610 lines that start with a hash mark. The 175 mid-line marks were counted and not read as text.

## 3. Census implementation and actual live counts

`scripts/raw_census.py` is read-only. It counts each strict heading once with the parser's `HEADER_RE`. Heading count and unique-id count are reported separately. Gaps are missing integers between the numeric minimum and maximum. Duplicate ids are listed apart from gaps. A malformed heading is a line that looks like an O/A/S id and fails the strict four-digit rule. Malformed headings are not added into the O, A, or S counts.

Public JSON is allowed only as a `.json` file directly under `{root}/06_eval/raw_census`, and the writer refuses a name that starts with `raw`. The public check rejects body field names, requires `body_included: false`, and rejects owner-body tripwires. Fixture values are `LIVE` or `SYNTHETIC`.

Live artifact: `06_eval/raw_census/live_census.json`, schema `raw-census-1`, fixture `LIVE`, 6,243 bytes, SHA-256 `e08b136ed46d482a567ddf9dad7b5786faa130f5a71fb932da466bcbc1ee2afe`.

| Type | Headings | Unique ids | First id | First line | Last id | Last line | Gaps | Duplicates |
|---|---:|---:|---|---:|---|---:|---:|---:|
| O | 1,052 | 1,052 | `O-0001` | 53 | `O-1052` | 89,469 | 0 | 0 |
| A | 1,098 | 1,098 | `A-0001` | 28,493 | `A-1098` | 62,157 | 0 | 0 |
| S | 18 | 18 | `S-0001` | 62,181 | `S-0018` | 62,385 | 0 | 0 |

Recognized records: 2,168. Unique ids: 2,168. File line count: 89,481. Source bytes: 7,305,892. Source SHA-256: `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a`. `entry_count_definitive` is true. `strict_heading_count_definitive` is true. File order matches numeric ends for O, A, and S. `duplicate_ids` is empty. `malformed_record_headings` is empty. `copies_created` is empty. `writes_sources` is false. `measurement_is_not_acceptance` is true.

O fence audit, hash only, no body stored: one fence 1,052, missing 0, multiple 0, embedded match 1,052, embedded mismatch 0, embedded absent 0. A and S fences were not hashed.

Unrecognized level-2 sample line numbers, text withheld: 17, 962, 970, 978, 993, 1001, 1014, 1045.

## 4. Reconciliation of prior count claims

The two claims were compared with the heading census. Agreement was not forced. Neither source was edited. `forced_agreement` is false and `sources_edited` is false on both comparisons.

Raw preamble cumulative sentence: status `DISAGREES`.

| Field | Claimed | Measured | Status |
|---|---|---|---|
| total | 2,148 | 2,168 | DISAGREES |
| O count | 1,032 | 1,052 | DISAGREES |
| O last id | `O-1032` | `O-1052` | DISAGREES |
| O first id | `O-0001` | `O-0001` | AGREES |
| A count | 1,098 | 1,098 | AGREES |
| A first / last | `A-0001` / `A-1098` | same | AGREES |
| S count | 18 | 18 | AGREES |
| S first / last | `S-0001` / `S-0018` | same | AGREES |

Observed O ids after the claimed last id: 20 headings, `O-1033` through `O-1052`. The difference is those 20 headings. 2,168 − 2,148 = 20. The preamble's part bullets agree with its own cumulative sentence and disagree with the heading census on the same O count and total.

Active-order pointer line 712: status `AGREES` on every field the sentence states: O count 1,052, O last id `O-1052`, A count 1,098, S count 18, total 2,168, byte size 7,305,892, and the SHA-256 above. Extra O ids after the claimed last id: 0. The pointer sentence does not state A or S first ids, so those were not invented onto the comparison.

The disagreement remains visible. The preamble was not rewritten. The pointer was not rewritten. The heading census is the measured count for this file hash.

## 5. Exact O-ID lookup interface

`lookup` is O-ID only. A request must match `O-` plus four digits. The result schema is `raw-oid-lookup-1`. Default output sets `body_included: false` and does not include the fence body. No new body-export flag was added.

Returned fields: `requested_id`, `exists`, `status`, `source_path`, `source_sha256`, `source_byte_size`, `line_start`, `line_end`, `heading_text`, `record_type`, `stated_text_sha256`, `stated_text_bytes`, `sequence_position`, `sequence_in_file`, `sequence_reliable`, `fence_count`, `embedded_text_sha256_match`, `reason`, and per-occurrence rows for duplicates.

`stated_text_sha256` is the SHA-256 of the exact fenced body when that heading has exactly one fence. The body string is discarded after the hash. Zero fences or more than one fence on a unique heading yields status `AMBIGUOUS`, `exists` true, and `stated_text_sha256` null. A unique heading keeps `sequence_reliable` true even when the fence is ambiguous. Sequence position is 1-based among O headings. Sequence in file is 1-based among all strict headings.

A missing four-digit O-ID is `MISSING`, `exists` false, with the source file hash still present and no invented body hash. A request that is not four digits, such as `O-12`, is `MALFORMED`. Duplicate strict headings are `DUPLICATE`: the top-level body hash stays null, `sequence_reliable` is false, and each occurrence keeps its own line range and hash. The live file has no duplicate ids; the duplicate case is covered by the synthetic fixture.

## 6. Tests and results

Tests live in `scripts/test_raw_census.py`. Synthetic fixtures are marked `SYNTHETIC` and use a harmless body sentence. Live measurements are marked `LIVE` and are derived with `HEADER_RE` rather than hardcoded 1,052 / 1,098 / 18.

A command launched from the control-plane root failed because the test file is under `scripts/`:

`python3 test_raw_census.py` exit 2. `python3 test_context_assembly.py` exit 2.

Rerun from `scripts/`, Python 3.14, this turn:

`python3 test_raw_census.py -v` — 13 tests, 19.174s, OK, exit 0.

- `test_count_comes_from_headings`
- `test_preamble_count_disagreement`
- `test_pointer_count_disagreement`
- `test_duplicate_oid_stays_split`
- `test_missing_oid`
- `test_exact_line_range_and_body_hash`
- `test_lookup_is_stable_and_hides_the_body`
- `test_mutation_changes_hash_and_invalidates_old_provenance`
- `test_malformed_heading_detection`
- `test_gap_is_separate_from_duplicates`
- `test_context_assembly_preserves_oid_provenance`
- `test_no_source_archive_or_second_raw_copy`
- `test_live_heading_census_and_lookups`

`python3 test_context_assembly.py -v` — 14 tests, 0.001s, OK, exit 0. The Execution 02 cases still pass, including the project-boundary check and `test_unrelated_claim_is_not_marked_superseded`.

An earlier emit in this execution exited 1 because a citation row still carried a null `text` key, which the public-JSON check rejects by field name. The writer then stored a narrower citation row that omits that key and raises if `text` is a non-empty string. The three JSON files hashed in this report are that later emit. They were not rewritten by the test rerun.

## 7. Live lookup samples without record bodies

Artifact: `06_eval/raw_census/live_lookups.json`, schema `raw-oid-lookup-set-1`, fixture `LIVE`, 6,832 bytes, SHA-256 `d4a6bf455bac2729e760c5693e9ad8b9fbac1b5cfc5a83f8f1878f25eb5a9b12`. Every row has `body_included: false`. No fence body is stored.

| Requested id | Status | Exists | Lines | Sequence | Body bytes | `stated_text_sha256` | Embedded match |
|---|---|---|---|---:|---:|---|---|
| `O-0001` | FOUND | true | 53–70 | 1 | 130 | `c18cce04d40d66cbe476f8be40309c896dd4b39f75b7414e1debfd0bf29264ce` | true |
| `O-1032` | FOUND | true | 88,511–88,527 | 1,032 | 800 | `f5776ee47e10a5a4e06d673cfb71e771934d756429cedc5533fdc4cde6573727` | true |
| `O-1052` | FOUND | true | 89,469–89,481 | 1,052 | 3,903 | `7cce034506592ced71a58c18981e6b1d4451cd907e71e79542cf57ca4e56df48` | true |
| `O-1053` | MISSING | false | none | none | none | null | null |
| `O-12` | MALFORMED | false | none | none | none | null | null |

`O-1032` is sequence 1,032 among O headings and sequence 2,148 among all strict headings. `O-1052` is sequence 1,052 among O headings and sequence 2,168 among all strict headings. All five rows carry source path `raw.md`, source size 7,305,892, and source SHA-256 `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a`. Heading text for the three found rows is the strict heading line only (`## O-0001`, `## O-1032`, `## O-1052`).

## 8. Context Assembly integration

`scripts/context_assembly.py` accepts `oid_lookups` on the assemble request. `record_from_oid_lookup` maps FOUND to CITED, MISSING to MISSING, DUPLICATE to DUPLICATE, MALFORMED to MALFORMED, and AMBIGUOUS to AMBIGUOUS. The record kind is `SOURCE_EVIDENCE`, the role is `fact`, the text is null, and `existence_is_not_current_truth` is true. Authority, temporal status, and conflict stay `UNCLASSIFIED`. Project scope stays unclassified.

`CITED`, `MISSING`, `DUPLICATE`, `MALFORMED`, and `AMBIGUOUS` are in `NOT_CURRENT`, so a cited O-record stays out of `current_truth`. The statement stores `oid_citation` as source path, source hash, O-ID, line range, `stated_text_sha256`, and `body_included: false`. A lookup that carries a non-empty body raises `AssemblyError`. A duplicate `cite-{id}` raises `AssemblyError`.

Live citation sample: `06_eval/raw_census/live_citation_sample.json`, schema `raw-oid-citation-sample-1`, 3,763 bytes, SHA-256 `1c75e0eb75d284cef9ba2a762a1db8346dc02901f74f68a27ed17bf95cbae754`. `current_truth_ids` is empty. The five statement ids are `cite-O-0001`, `cite-O-1032`, and `cite-O-1052` with status CITED, `cite-O-1053` with status MISSING, and `cite-O-12` with status MALFORMED. Each has `not_current_truth` true. Existence of the record is not current truth.

The Execution 02 live sample was not rewritten. `records_from_owner_log` was not called on live `raw.md`.

## 9. Protected-file integrity proof

Comparison of the fresh hashes in section 1 with `/tmp/e3_before.txt`, taken after the code and the three JSON artifacts and after the exit-0 test rerun, before this report file existed:

Changed: `scripts/context_assembly.py` only, from 27,993 bytes / `f78069e0d04834b7ce6efd06f54be6cc8bd26f10173064f672a67c521d6f1cc2` to 31,650 bytes / `e51b3593b83394aa1a653b58211af85071e4be52abfc1a79d99d138f2029ad0e`.

Unchanged: `raw.md`, `raw_refined.md`, `01_portfolio/L2_ACTIVE_ORDER.md`, `01_portfolio/OWNER_INSTRUCTION_REGISTER.md`, `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md`, `01_portfolio/portfolio_state.yaml`, `04_dispatch/TASK_CHECKPOINT_STORE.json`, the 2026-12-10 source archive, `06_eval/evidence_claims/claims.jsonl`, `scripts/evidence_claims.py`, `scripts/test_evidence_claims.py`, `scripts/l2_owner_index/parse_raw.py`, `assemble_index.py`, `refined_crossref.py`, `validate_index.py`, `scripts/execution_gate.py`, the Hack7 gate, both prior execution reports, `scripts/test_context_assembly.py`, and `06_eval/context_assembly/live_sample.json`.

`06_eval/raw_census/` contains exactly `live_census.json`, `live_lookups.json`, and `live_citation_sample.json`. The census writer did not create a second `raw.md` and did not rewrite the source archive. Other `raw.md` paths already exist under `00_raw_collection/`, `02_memory/sources/owner_directives/2026-12-15/`, and `research_notes/intention_review/`. This execution did not open or rewrite them. The medical collection path was not opened.

## 10. Exact files created or modified

Created:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `scripts/raw_census.py` | 30,116 | `708cbdb9cd150155a0e19310fc6e22fe7d75cda190dd72659827e244f8cebdc9` |
| `scripts/test_raw_census.py` | 17,389 | `2f7eb289a021a40ff66a8a6fac61e1c5a22898d9dcbc2ceaf4db149b28fd04ad` |
| `06_eval/raw_census/live_census.json` | 6,243 | `e08b136ed46d482a567ddf9dad7b5786faa130f5a71fb932da466bcbc1ee2afe` |
| `06_eval/raw_census/live_lookups.json` | 6,832 | `d4a6bf455bac2729e760c5693e9ad8b9fbac1b5cfc5a83f8f1878f25eb5a9b12` |
| `06_eval/raw_census/live_citation_sample.json` | 3,763 | `1c75e0eb75d284cef9ba2a762a1db8346dc02901f74f68a27ed17bf95cbae754` |
| `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_03.md` | this file | measure after the write |

Modified:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `scripts/context_assembly.py` | 31,650 | `e51b3593b83394aa1a653b58211af85071e4be52abfc1a79d99d138f2029ad0e` |

Not modified: `raw.md`, the active order, the owner-instruction register, the claim log, the checkpoint store, portfolio YAML, the source archive, `parse_raw.py`, the index writers, `execution_gate.py`, the Hack7 gate, Execution 01, Execution 02, and the Execution 02 live sample.

## 11. Remaining limitations

- A and S headings are counted. Their fences were not hashed. The O fence audit covers all 1,052 O headings and is hash-only.
- The 1,027 unrecognized level-2 headings and 415 deeper or unspaced hash lines are counts. Heading text was withheld. The 175 mid-line hash marks were counted and not read as text.
- A cited O-record stays `UNCLASSIFIED` for authority, temporal status, and conflict. The timestamp line inside a record is not yet copied into `oid_citation`. Existence is not current truth.
- The preamble cumulative sentence disagrees with the heading census. Both texts were left as written.
- `scripts/execution_gate.py` line 19 still holds `rag_rl`, `vault_vision`, and `p05_second_brain`. The active order, lines 19 and the 14:23 set, pauses RAG-RL and Vault Vision. The gate was not edited. Both sides stay in force as files.
- The Hack7 gate still has 14 open boxes and 0 checked. `portfolio_state.yaml` line 41 still carries the earlier adoption string. The yaml bytes match Execution 01. That adoption string stays a stale reading of the unchecked gate. Boxes were not checked.
- Claim-log snapshots for the active order and `raw.md` still store the older sizes from Execution 01. Fresh hashes in this report are measurements. The log was not appended.
- `raw_refined.md`, the checkpoint store, and the project-registry body were not read.
- Lines 720–738 of the active order were withheld. No stakeholder was contacted. Nothing was sent.
- Paused lanes were not started: RAG-RL, Vault Vision, OCR, Theme B, MediaCell send, and the medical white-band lane.
- Medical pages, OCR text, crops, masks, and patient attachments were not opened.
- Tests and the live artifacts were produced in this session. There is no second reviewer.
- The census and the lookup are a library plus a one-shot CLI. They are not a resident service.

## 12. Evidence-backed recommendation for Execution 04

Do not start it from this report. Stay in the control plane. Leave `raw.md` and the active order unchanged. The heading census already resolves the count disagreement for this file hash: the pointer agrees, the preamble disagrees by the 20 observed headings `O-1033` through `O-1052`.

The next safe slice, from the gaps this run actually measured:

1. Attach body-free temporal metadata to an O-ID citation, using the timestamp line `parse_entries` already recognizes. Set temporal status only when that line is present. Leave authority and conflict `UNCLASSIFIED` unless a separate comparison says otherwise. Keep the record out of current truth.
2. Extend the hash-only fence audit from O to A and S. Store match counts, not bodies.
3. Leave `claims.jsonl`, `execution_gate.py`, and the Hack7 checkboxes unchanged until the owner asks. If asked, append superseding claim lines for the active order and `raw.md` only. Do not rewrite the eight existing lines.
4. Leave the white-band lane, OCR, Theme B, MediaCell send, RAG-RL, and Vault Vision unstarted.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.
Seal of the bytes above this line: 22234 bytes, SHA-256 `6eeec4eee01385fa7e065e2c50ba0509a1f99f2ec0a9bd00dd15c051834a8d8b`.
