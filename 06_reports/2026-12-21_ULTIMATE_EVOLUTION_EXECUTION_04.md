# VS-RDCP Ultimate Evolution — Execution 04

Date: 2026-12-23. Component: body-free temporal provenance on O-ID citations, and a hash-only fence integrity audit across O, A and S. Status: IMPLEMENTED and TESTED. Not INDEPENDENTLY_VERIFIED. Not ACCEPTED. Not RUNNING. The same session wrote the code, the tests and this report.

Status of this document:

| Word | What it means here |
| --- | --- |
| IMPLEMENTED | `scripts/raw_census.py`, `scripts/context_assembly.py` and `scripts/test_execution_04.py` exist on disk with the temporal metadata and the O/A/S fence audit. |
| TESTED | Four suites were run from `scripts/` this turn. Three exited 0. `test_raw_census.py` exited 1 on one pre-existing live failure that was reproduced on the untouched baseline before any code was written. |
| VERIFIED | SHA-256 and byte measurements taken in this execution, or read directly from a named file in this execution. |
| INDEPENDENTLY_VERIFIED | Not granted. No second reviewer read the code, the tests, or this report. |
| RUNNING | Nothing in this slice is a process. The census is a library plus a one-shot command. |
| ACCEPTED | Not granted. A measurement is not owner acceptance, clinical acceptance, or a release. |

Execution 01 remains `06_reports/2026-12-18_ULTIMATE_EVOLUTION_EXECUTION_01.md`, 32,466 bytes, SHA-256 `7b1b476bc11a3a12082cd7e15839708b8e1c3a32c58e087af7e14baecf745130`. Execution 02 remains `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_02.md`, 21,816 bytes, SHA-256 `39500574934cd39e4116ba4e9fd6da39b7d73097b8bc2f23be6d72b829060f94`. Execution 03 remains `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_03.md`, 22,358 bytes, SHA-256 `e3b68f80418545068cd313067f7b172988553de07be52fa0505aa2e57bdfe2df`. All three were re-hashed this turn and are unchanged. Their stored sizes for `raw.md` and the active order are historical snapshots and are superseded by the fresh measurements below.

The active order does not name Execution 04. Nothing in it cancels this control-plane slice. This execution did not edit the active order and did not start a paused lane.

This session did not message an agent, did not contact Vinay, Nilesh or Harshil, did not edit `raw.md`, `raw_refined.md`, `L2_ACTIVE_ORDER.md`, `portfolio_state.yaml`, `TASK_CHECKPOINT_STORE.json`, the claim log, the source archive, the Hack7 gate, medical pages, crops, masks, OCR text or attachments, did not start RAG-RL, Vault Vision, OCR, Theme B, MediaCell or the medical lane, and did not check a Hack7 box.

## 1. Fresh baseline and source sizes

Measured 2026-12-23 between 21:50 and 21:53 IST, before the final test runs and the final artifact emit.

`raw.md` is **not** the file Execution 03 measured. That was checked before any code was written.

| Reading | Bytes | SHA-256 |
|---|---:|---|
| Execution 03 report, section 1 | 7,305,892 | `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a` |
| Live file at this baseline | 7,553,796 | `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595` |

The first 7,305,892 bytes of the live file hash to `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a`. **The Execution 03 prefix is byte-intact and the growth is a pure append of 247,904 bytes.** The Execution 03 audit of that prefix therefore still stands for that prefix. The append added 100 strict O headings, `O-1053` through `O-1152`. `raw.md` mtime is 2026-12-22 23:49:27 and was not modified by this execution.

| Path | Bytes | SHA-256 | Reading |
|---|---:|---|---|
| `raw.md` | 7,553,796 | `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595` | Read-only source. Unchanged by this execution. |
| `raw_refined.md` | 334,535 | `a472d8c1dee790f2afa5089da2acf2c7836f913449ab4ddcd6fbc405f52bb482` | Hashed only. Treated as synthesis. Body not opened. |
| `01_portfolio/L2_ACTIVE_ORDER.md` | 177,919 | `14811ac21127b468d9b127fc9982fc25fe0cc93301a6785a58bf30cc0fb6e632` | 1,154 lines. **Written by another session, three times, during this run.** See section 12. |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | 6,576 | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` | Unchanged. |
| `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | — | — | **Absent at the ordered path.** Relocated, byte-identical. Section 11. |
| `01_portfolio/portfolio_state.yaml` | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | Unchanged. Bytes still match the Execution 01 snapshot. |
| `04_dispatch/TASK_CHECKPOINT_STORE.json` | 53,837 | `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3` | Hashed only. Contents not loaded. |
| Source archive `raw_source_archive_2026-12-10.md` | — | — | **Absent at the ordered path.** Relocated, byte-identical. Section 11. |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | Eight historical lines. Not appended. Not rewritten. |
| `scripts/evidence_claims.py` | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` | Reused. Not edited. Re-tested this turn. |
| `scripts/test_evidence_claims.py` | 6,574 | `e927a26a01793fe208aac2bef76869e51fd53ddfe8ded97adf60c631b7e90238` | Re-run this turn: 11 tests, OK, 0.002s. |
| `scripts/execution_gate.py` | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | Not edited. Not run. |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | 14 open boxes, 0 checked. Not edited. |
| `scripts/l2_owner_index/parse_raw.py` | 4,236 | `06104b3c088dcbbe6b92d31998d3d93fc60f85c23b318d672bf7b29f6d587307` | Rule reused. **Not modified.** `main()` not run. |
| `06_eval/context_assembly/live_sample.json` | 79,416 | `62a2dd67f7c275431cf1f3d32b5f289ddf280ca223eac9d528736bd8a43890f2` | Execution 02 historical sample. Not rewritten. |
| `06_eval/raw_census/live_census.json` | 6,243 | `e08b136ed46d482a567ddf9dad7b5786faa130f5a71fb932da466bcbc1ee2afe` | Execution 03 artifact. Not rewritten. |
| `06_eval/raw_census/live_lookups.json` | 6,832 | `d4a6bf455bac2729e760c5693e9ad8b9fbac1b5cfc5a83f8f1878f25eb5a9b12` | Execution 03 artifact. Not rewritten. |
| `06_eval/raw_census/live_citation_sample.json` | 3,763 | `1c75e0eb75d284cef9ba2a762a1db8346dc02901f74f68a27ed17bf95cbae754` | Execution 03 artifact. Not rewritten. |
| `scripts/raw_census.py` | 30,116 | `708cbdb9cd150155a0e19310fc6e22fe7d75cda190dd72659827e244f8cebdc9` | Baseline before this execution. |
| `scripts/context_assembly.py` | 31,650 | `e51b3593b83394aa1a653b58211af85071e4be52abfc1a79d99d138f2029ad0e` | Baseline before this execution. |
| `scripts/test_raw_census.py` | 17,389 | `2f7eb289a021a40ff66a8a6fac61e1c5a22898d9dcbc2ceaf4db149b28fd04ad` | Baseline before this execution. |
| `scripts/test_context_assembly.py` | 15,798 | `521f71131715a235a1bbda0cc9c87db946f249f0c5c6d311ce3b44fed436865b` | Unchanged. Re-run this turn. |

A byte MATCH against the claim log is a measurement. It is not acceptance.

## 2. Exact files inspected

Read in full for this execution:

- `06_reports/2026-12-18_ULTIMATE_EVOLUTION_EXECUTION_01.md`, all 370 lines. Read in two passes.
- `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_02.md`, all 261 lines.
- `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_03.md`, all 222 lines.
- `scripts/l2_owner_index/parse_raw.py`, whole file. `parse_entries` and `HEADER_RE` were used. `main()` was not run.
- `scripts/raw_census.py`, whole file, before and after the change.
- `scripts/context_assembly.py`, whole file, before and after the change.
- `scripts/test_raw_census.py`, whole file, before and after the change.
- `scripts/test_context_assembly.py`, whole file.
- `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md`.
- `00_governance/CURRENT_PROTOCOLS_2026-12-23/00_GOVERNING_FINAL_OPERATING_CONTRACT.md`.
- `00_governance/CURRENT_PROTOCOLS_2026-12-23/05_L2_OWNER_TRAINING_AND_L1_MONITORING.md`.
- `00_SOURCE_VAULT/00_INDEX.md`.
- `06_reports/2026-12-23_2051_RESTART_EXECUTION_REPORT.md`.

Read in bounded slices:

- `01_portfolio/L2_ACTIVE_ORDER.md`, the first 80 lines, line 712, line 849, line 936, and the tail through line 1,101. The body between was not opened.
- `raw.md`, one O-record block, one A-record block and one S-record block, inspected by **line shape only** — fence markers, label prefixes and line lengths. No record body text was printed, copied or stored.
- `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` at its relocated path, hashed and not opened.

Hashed and not opened: `raw_refined.md`, `04_dispatch/TASK_CHECKPOINT_STORE.json`, the 10 Dec raw source archive, `01_portfolio/portfolio_state.yaml`, `scripts/execution_gate.py`, `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md`, `06_eval/evidence_claims/claims.jsonl`, `scripts/evidence_claims.py`.

Read by a live agent inventory, not by file: the Paseo agent list for this directory, to identify this session and the other L2 session writing to the same control plane.

Medical pages, crops, masks, OCR text and prescription attachments were not opened. No A or S record body was read into any output.

## 3. Existing components reused

| Component | Reuse | Why it cannot do this slice |
|---|---|---|
| `parse_raw.parse_entries` | **Called**, on a synthetic slice containing only the cited heading and its block. | It returns the record body, and it skips A and S entirely. The body is dropped inside `_temporal_from_block` before that function returns. `parse_raw.main()` writes `02_memory/knowledge/_l2_staging/parsed_owner_entries.json` and was not run. `parse_raw.py` was not modified. |
| `parse_raw.HEADER_RE` | Loaded from the module and used for every heading scan. | It is a pattern only. It carries no fence or hash logic. |
| `raw_census._body_fingerprint` | Called unchanged for O, A and S. | It returns `embedded_text_sha256_match: None` whenever `fence_count != 1`, which cannot distinguish an absent embedded hash from one that could not be checked. That gap is what this slice adds. |
| `raw_census.census_from_scan` | Extended in place. | Its fence audit loop was O-only. |
| `raw_census.lookup_oid` | Extended in place. | It carried no temporal field. |
| `raw_census.assert_public` | Called on every emitted artifact. | It refuses body field names, owner-body tripwires, strings over 300 characters and any `body_included` that is not false. It raises rather than redacting. |
| `raw_census.write_public_json` | The only writer used. | It refuses any path outside `06_eval/raw_census/` and any file name starting with `raw`. |
| `context_assembly.record_from_oid_lookup` | Extended in place. | It hardcoded `temporal_status: "UNCLASSIFIED"`. |
| `context_assembly._statement_from_record` | Extended in place. | Its `oid_citation` had no temporal field. |
| `assemble_index.py`, `refined_crossref.py`, `validate_index.py`, `build_batches.py`, `validate_mappings.py`, `spotcheck.py` | Not called. | They write 17 Dec index deliverables and assert a frozen id range. |
| `evidence_claims.py` | Not called for appends. | The claim log stays at eight historical lines. |

No second index, no second claim log and no second copy of `raw.md` was created.

## 4. Temporal metadata interface and parsing rule

`scripts/raw_census.py` now exposes a `temporal` object on every O-ID lookup. `scripts/context_assembly.py` carries it into `oid_citation` and into the statement's `temporal_status`.

**The value comes from `parse_entries`.** `raw_census` loads `parse_raw.parse_entries` and calls it on a synthetic slice containing only the cited heading and its block. The record body that `parse_entries` returns is dropped inside `_temporal_from_block` before the function returns. `parse_raw.py` itself was not modified.

`parse_entries` recognises three timestamp forms, in this precedence:

1. `^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} IST)\s*$` — basis `per_turn`
2. `^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?[+-]\d{2}:\d{2})\s*$` — basis `per_turn_iso`
3. `^(per-turn time unavailable; exported at (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} IST);.*)$` — basis `source_anchor_export`

**Detectors, not deciders.** `raw_census` also carries line-anchored mirrors of those three rules. They never decide the value. They count candidate lines, so that a second timestamp line, or a timestamp-like line that fails the rule, is reported instead of being silently resolved to the first match. A test asserts the detectors and `parse_entries` agree on every fixture record. The mirrors are compiled without `re.M`: a leading `\s*` under MULTILINE can start a match on a blank line and drift the offset. An earlier build of this execution had exactly that defect, it inflated the malformed count on a clean per-turn record, and it was corrected before any artifact was emitted.

**Fields on `temporal`:** `schema` (`raw-oid-temporal-1`), `status`, `reason`, `timestamp`, `basis`, `timestamp_note`, `is_per_turn_event_time`, `rule_source`, `derived_from`, `inferred`, `per_turn_candidate_count`, `anchor_candidate_count`, `malformed_candidate_count`, `ambiguous`, `body_included` (false).

| Status | When |
|---|---|
| `PARSED_PER_TURN` | a per-turn timestamp line is present and parsed |
| `PARSED_SOURCE_ANCHOR_EXPORT` | the source-anchor export line is present and parsed; **not** a per-turn event time |
| `UNKNOWN` | no timestamp line in the cited record |
| `UNCLASSIFIED` | more than one timestamp line, or a timestamp-like line that failed the parse rule |

Nothing is taken from file modification time, a neighbouring record, the current date, or synthesis. `inferred` is false and `derived_from` is `cited_record_block_only` on every row. A known timestamp does not promote a record: lookup status is unchanged, `not_current_truth` stays true, `current_truth` stays empty. `authority_status` and `conflict_status` stay `UNCLASSIFIED`.

A lookup carrying no `temporal` object still yields `temporal_status: UNCLASSIFIED` and `oid_citation.temporal: null`, so an older lookup dict is not broken by the extension. A record whose anchor note contains a body tripwire is refused by the public-JSON check rather than emitted.

## 5. O/A/S fence audit counts

Artifact `live_census_e04.json`, schema `raw-census-1`, fixture `LIVE`.

Heading census of live `raw.md`: **1,152 O + 1,098 A + 18 S = 2,268 strict records**, 2,268 unique ids, 0 gaps, 0 duplicate ids, 0 malformed O/A/S headings, 91,192 lines, 7,553,796 bytes. `entry_count_definitive` is true. Unrecognized level-2 headings 1,027, deeper or unspaced hash lines 415, mid-line hash marks 175; heading text withheld in all three.

Fence integrity, hash only, no body stored:

| Type | Records | One fence | Missing fence | Multiple fences | Embedded match | Embedded mismatch | Embedded absent | Present but unverifiable | Hash line absent | Ambiguous records |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| O | 1,152 | 1,152 | 0 | 0 | 1,152 | 0 | 0 | 0 | 0 | 0 |
| A | 1,098 | 0 | 1,098 | 0 | 0 | 0 | 1,098 | 1,098 | 0 | 1,098 |
| S | 18 | 0 | 18 | 0 | 0 | 0 | 18 | 18 | 0 | 18 |

**This is the substantive finding of the execution.** Every one of the 1,098 A records and 18 S records carries an embedded `text sha256 after any marked redaction:` line, and **none of them has a fenced body**. The `~~~~text` fence convention is used by O records only. The embedded hash is therefore present and cannot be checked, because there is no body boundary to hash.

That case is reported separately and was not resolved by guessing. Reconstructing an A or S body boundary would mean normalising or reconstructing source text before hashing, which the order forbids. The census records it as `embedded_present_unverifiable`, distinct from `embedded_hash_line_absent`. On every type, `embedded_absent` equals the two new keys added together, and `ambiguous_records` equals `missing_fence` plus `multiple_fences`. The six Execution 03 keys keep their original meaning and their original O values, and `o_fence_audit` still points at the O row.

A and S structure was inspected by line shape only. No A or S body text was read into any output, and no A or S body sample appears in any artifact.

## 6. Live timestamp coverage and unresolved cases

Artifact `live_temporal_coverage_e04.json`, schema `raw-oid-temporal-coverage-1`, fixture `LIVE`.

Every strict O heading in live `raw.md` was scanned: **1,152 O records**.

| Status | Records |
|---|---:|
| `PARSED_PER_TURN` | 1,131 |
| `PARSED_SOURCE_ANCHOR_EXPORT` | 21 |
| `UNKNOWN` | 0 |
| `UNCLASSIFIED` | 0 |

| Basis | Records |
|---|---:|
| `per_turn` | 1,123 |
| `per_turn_iso` | 8 |
| `source_anchor_export` | 21 |

Malformed candidate lines 0. Records carrying a malformed candidate 0. Ambiguous records 0. Records with both a per-turn timestamp and an anchor line 0.

**Unresolved cases: none in the live file.** The order asked for missing and malformed timestamp samples if present. They are not present. Those paths are covered by synthetic fixtures only, in `scripts/test_execution_04.py`.

The 21 `source_anchor_export` records state in their own text that the per-turn time is unavailable. Their timestamp is the export time, not an event time. `is_per_turn_event_time` is false on all 21 and `status` is `PARSED_SOURCE_ANCHOR_EXPORT`, so the two kinds cannot be confused.

## 7. Body-free provenance samples

`live_lookups_e04.json`, schema `raw-oid-lookup-set-1`, five requested ids, every row `body_included: false`:

| Requested id | Status | Lines | Sequence | Body bytes | `stated_text_sha256` | Embedded match | Temporal status | Timestamp |
|---|---|---|---:|---:|---|---|---|---|
| `O-0001` | FOUND | 53–70 | 1 | 130 | `c18cce04d40d66cb…` | true | `PARSED_PER_TURN` | `2026-11-17 08:18:15 IST` |
| `O-1032` | FOUND | 88,511–88,527 | 1,032 | 800 | `f5776ee47e10a5a4…` | true | `PARSED_PER_TURN` | `2026-12-17 11:48:43 IST` |
| `O-1152` | FOUND | 91,180–91,192 | 1,152 | 4,584 | `e684e2b69e21b950…` | true | `PARSED_PER_TURN` | `2026-12-22 23:48:25 IST` |
| `O-1153` | MISSING | none | none | none | null | null | `UNKNOWN` | null |
| `O-12` | MALFORMED | none | none | none | null | null | `UNKNOWN` | null |

All five carry source path `raw.md`, source size 7,553,796 and source SHA-256 `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595`. The `O-0001` and `O-1032` body hashes match the values Execution 03 recorded, which is expected: those records sit inside the unchanged prefix.

`live_citation_sample_e04.json`, schema `raw-oid-citation-sample-1`:

| Statement id | Status | Not current truth | Authority | Temporal | Conflict |
|---|---|---|---|---|---|
| `cite-O-0001` | CITED | true | UNCLASSIFIED | `PARSED_PER_TURN` | UNCLASSIFIED |
| `cite-O-1032` | CITED | true | UNCLASSIFIED | `PARSED_PER_TURN` | UNCLASSIFIED |
| `cite-O-1152` | CITED | true | UNCLASSIFIED | `PARSED_PER_TURN` | UNCLASSIFIED |
| `cite-O-1153` | MISSING | true | UNCLASSIFIED | `UNKNOWN` | UNCLASSIFIED |
| `cite-O-12` | MALFORMED | true | UNCLASSIFIED | `UNKNOWN` | UNCLASSIFIED |

`current_truth_ids` is empty. Every citation keeps source path, source hash, O-ID, line range and the exact fenced-body SHA-256, and now also carries the body-free `temporal` object.

`live_provenance_e04.json`, schema `raw-provenance-record-1`: source `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595` at 7,553,796 bytes, Execution 03 prior snapshot at 7,305,892 bytes, `prior_prefix_still_intact: true`, `appended_bytes: 247904`. Seventeen protected paths listed, all seventeen present.

## 8. Tests and actual execution results

All commands run from `scripts/`, Python 3.15.2 (main, Oct 25 2026, 16:57:51) [Clang 21.0.3.34.2]. No package was installed.

| Command | Tests | Time | Result | Exit |
|---|---:|---:|---|---:|
| `python3 test_execution_04.py -v` | 28 | 12.100s | OK | 0 |
| `python3 test_raw_census.py -v` | 13 | 4.089s | FAILED (failures=1) | 1 |
| `python3 test_context_assembly.py -v` | 14 | 0.001s | OK | 0 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 |

`test_evidence_claims.py` is the Execution 01 registry. It still passes at 11 tests, as it did in Execution 02.

The 28 Execution 04 tests:

| # | Test | Fixture | Result |
|---:|---|---|---|
| 1 | `test_timestamp_present_and_valid` | SYNTHETIC | `PARSED_PER_TURN` on `O-0001` at `2026-01-01 00:00:00 IST`; `per_turn_iso` on `O-0006`. `inferred` false. |
| 2 | `test_source_anchor_export_is_not_a_per_turn_time` | SYNTHETIC | `PARSED_SOURCE_ANCHOR_EXPORT`, `is_per_turn_event_time` false, note retained. |
| 3 | `test_timestamp_absent_stays_unknown` | SYNTHETIC | `UNKNOWN`, timestamp null, zero candidates. |
| 4 | `test_timestamp_malformed_stays_unclassified` | SYNTHETIC | `UNCLASSIFIED`, timestamp null, one malformed candidate. |
| 5 | `test_ambiguous_timestamp_stays_unclassified` | SYNTHETIC | `UNCLASSIFIED`, `ambiguous` true, two per-turn candidates. |
| 6 | `test_timestamp_is_derived_from_the_cited_record_only` | SYNTHETIC | `O-0002` stays `UNKNOWN` next to a timestamped neighbour. Changing the neighbour's value changes only the neighbour. |
| 7 | `test_temporal_metadata_does_not_leak_the_record_body` | SYNTHETIC | Body strings and the fence marker absent from the serialized lookup. No forbidden key on `temporal`. |
| 8 | `test_detectors_agree_with_parse_entries` | SYNTHETIC | For every O record, a parsed status carries `parse_entries`' own timestamp and basis. |
| 9 | `test_tripwire_timestamp_note_is_refused_not_emitted` | SYNTHETIC | `CensusError` raised. The note is refused, not redacted. |
| 10 | `test_citation_keeps_original_provenance_and_adds_temporal` | SYNTHETIC | Path, source hash, O-ID, line range and `stated_text_sha256` all preserved; `temporal` added; `body_included` false. |
| 11 | `test_known_timestamp_does_not_promote_the_record` | SYNTHETIC | Status `CITED`, `not_current_truth` true, `current_truth` empty. |
| 12 | `test_authority_and_conflict_stay_unclassified` | SYNTHETIC | Both `UNCLASSIFIED`. Project scope unclassified. |
| 13 | `test_citation_without_temporal_stays_unclassified` | SYNTHETIC | `temporal_status` `UNCLASSIFIED`, `oid_citation.temporal` null, still outside current truth. |
| 14 | `test_citation_still_refuses_a_body` | SYNTHETIC | `AssemblyError` on a leaked body. |
| 15 | `test_fence_audit_covers_o_a_and_s` | SYNTHETIC | Records 6 / 5 / 1. |
| 16 | `test_missing_fences_are_counted` | SYNTHETIC | A: 2 missing, 2 one-fence, 1 multiple. |
| 17 | `test_multiple_fences_are_counted` | SYNTHETIC | 1 multiple, 3 ambiguous. |
| 18 | `test_embedded_hash_match_mismatch_and_absent` | SYNTHETIC | A: 1 match, 1 mismatch, 3 absent = 1 present-unverifiable + 2 hash-line-absent. |
| 19 | `test_audit_invariants_hold_for_every_type` | SYNTHETIC | All three invariants hold on O, A and S. |
| 20 | `test_o_audit_keeps_the_execution_03_keys` | SYNTHETIC | `o_fence_audit` equals `fence_audit["O"]`; all six original keys present. |
| 21 | `test_fence_audit_emits_no_body` | SYNTHETIC | No body string and no fence marker in the serialized census. |
| 22 | `test_source_hash_invalidates_old_provenance_after_mutation` | SYNTHETIC temp file | After mutation, source hash and `stated_text_sha256` both change; the new body text is absent from the lookup; no second file is created. |
| 23 | `test_no_body_text_in_public_json` | SYNTHETIC temp root | Written JSON contains no body string and no fence marker. |
| 24 | `test_execution_01_and_02_behaviour_still_holds` | loads `test_context_assembly.py` | 14 tests run, zero failures, zero errors. |
| 25 | `test_execution_03_synthetic_census_and_lookup_still_holds` | loads `SyntheticCensusTests` | 12 tests run, zero failures, zero errors. |
| 26 | `test_live_fence_audit_derives_from_live_headings` | LIVE | Every count recomputed from `HEADER_RE` over `raw.md`; no hardcoded total. |
| 27 | `test_live_temporal_coverage_matches_live_o_count` | LIVE | Coverage total equals the live O heading count. |
| 28 | `test_live_lookup_temporal_is_body_free` | LIVE | `O-0001` temporal is one of the four statuses, `inferred` false, no body key, no fence marker. |

Tests 24 and 25 are real regression runs: `test_execution_04.py` loads the Execution 01/02 and Execution 03 suites and executes them inside its own run. The Execution 01/02 and Execution 03 behaviour checks are executed, not asserted by comment.

**The single failure is pre-existing and was not caused by this execution.** It was reproduced on the untouched baseline before any code was written, with the identical message:

```text
FAIL: test_live_heading_census_and_lookups (__main__.LiveCensusTests.test_live_heading_census_and_lookups)
AssertionError: 'unparsed' != 'parsed'
```

Root cause: `raw_census.live_outputs` and `test_raw_census.py` both read the active-order pointer sentence at a hardcoded line 712. The active order was rewritten on 2026-12-23 19:50 IST. Line 712 is now blank and the pointer sentence has since moved twice more, to line 849 and then to line 936. The pointer claim therefore parses as `unparsed` and compares as `UNRESOLVED`. The Execution 03 report recorded that pointer as `AGREES`; that reading is no longer reproducible against the current order.

This execution did **not** change that test's assertions and did **not** change the hardcoded line-712 logic. Weakening or relocating that assertion would have hidden a real drift signal. The failure is reported as measured.

Not run: `execution_gate.py`, `test_acceptance_gates_g0_g10.py`, `audit_source_chain.py`, the remaining `l2_owner_index` scripts, South `run_gate.py`, medical verifiers, OCR, and any dispatch.

## 9. Live artifact paths, sizes and SHA-256

All under `06_eval/raw_census/`, all written through `write_public_json`, all `body_included: false`. Emitted 2026-12-23 at 21:52 IST.

| Path | Bytes | SHA-256 |
|---|---:|---|
| `live_census_e04.json` | 7,001 | `e102d41f5f3d173be52f30f37ae8c5deaf25025678fbd6bf78ab58e121720567` |
| `live_lookups_e04.json` | 12,196 | `47dd8bf1f293926921cecfada8cffa4c02230bd2a86f3a81017382f33d846df6` |
| `live_citation_sample_e04.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `live_temporal_coverage_e04.json` | 4,536 | `916c99aab2e2b3dba6e7b24b9e7495c57a958197055a518efb5d1438708557f5` |
| `live_provenance_e04.json` | 4,036 | `b56f07e8e75bb06d1cfc2221493119579c867486bd57d7bebd84c6a10306b146` |

Four of the five re-emitted byte-identical to the first emit, which is the expected result for a deterministic writer against an unchanged source. Only `live_provenance_e04.json` changed, because it records the active-order hash and the active order changed between the two emits.

The three Execution 03 artifacts are untouched at 6,243 / 6,832 / 3,763 bytes with their original hashes. `06_eval/raw_census/` holds eight files: the three historical ones and these five. No file name starts with `raw`, so the writer's raw-copy refusal was not triggered. No source archive was duplicated and `raw.md` was not rewritten.

## 10. Exact files created and modified

Created:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `scripts/test_execution_04.py` | 21,268 | `41e8f4fdd6f171b7a732d7f91978bc3478d48607b4a4f564a2b7001d1dc441a6` |
| `06_eval/raw_census/live_census_e04.json` | 7,001 | `e102d41f5f3d173be52f30f37ae8c5deaf25025678fbd6bf78ab58e121720567` |
| `06_eval/raw_census/live_lookups_e04.json` | 12,196 | `47dd8bf1f293926921cecfada8cffa4c02230bd2a86f3a81017382f33d846df6` |
| `06_eval/raw_census/live_citation_sample_e04.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `06_eval/raw_census/live_temporal_coverage_e04.json` | 4,536 | `916c99aab2e2b3dba6e7b24b9e7495c57a958197055a518efb5d1438708557f5` |
| `06_eval/raw_census/live_provenance_e04.json` | 4,036 | `b56f07e8e75bb06d1cfc2221493119579c867486bd57d7bebd84c6a10306b146` |
| `06_reports/2026-12-21_ULTIMATE_EVOLUTION_EXECUTION_04.md` | this file | measured after write; see the seal under section 13 |

Modified:

| Path | Before | After |
|---|---|---|
| `scripts/raw_census.py` | 30,116 / `708cbdb9cd150155a0e19310fc6e22fe7d75cda190dd72659827e244f8cebdc9` | 42,418 / `5bf4c1ecdc91f9af78c090818f49eaf8a58895b5d5c8063b59ed99b34bd8fdeb` |
| `scripts/context_assembly.py` | 31,650 / `e51b3593b83394aa1a653b58211af85071e4be52abfc1a79d99d138f2029ad0e` | 32,347 / `fe53b63b3c2773576677c7eae6f22a522e869ec55ffcbd2967df907f42ff2cde` |
| `scripts/test_raw_census.py` | 17,389 / `2f7eb289a021a40ff66a8a6fac61e1c5a22898d9dcbc2ceaf4db149b28fd04ad` | 17,689 / `2d9cc52357b2bb3c1cae4f92e9ae34c45f00023145ce0b207446d2a8e3f89f43` |

`scripts/test_raw_census.py` changed by exactly one assertion. Execution 03 asserted `row["temporal_status"] == "UNCLASSIFIED"`. Execution 04 mandates that temporal status be set when a timestamp line is present and parsed, and the Execution 03 fixture record carries `2026-01-01 00:00:00 IST`. That assertion now reads `PARSED_PER_TURN`. The adjacent `authority_status` and `conflict_status` assertions still read `UNCLASSIFIED` and were not touched. No other line of that file changed.

Rollback, if the owner rejects the slice: delete the five `*_e04.json` artifacts and `scripts/test_execution_04.py`, and revert the three modified files to the hashes above. The measured source files are unchanged either way.

## 11. Proof that protected source files were unchanged

A SHA-256 and byte size were taken for the protected set before implementation, and again after the final artifact emit and the final test runs.

Unchanged: `raw.md` 7,553,796 `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595`; `raw_refined.md` 334,535 `a472d8c1…`; `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` 6,576 `038b215b…`; `01_portfolio/portfolio_state.yaml` 13,734 `fec172b4…`; `04_dispatch/TASK_CHECKPOINT_STORE.json` 53,837 `8efd0f43…`; `06_eval/evidence_claims/claims.jsonl` 2,738 `36928c40…`; `scripts/evidence_claims.py` 12,191 `c71e8c74…`; `scripts/test_evidence_claims.py` 6,574 `e927a26a…`; `scripts/execution_gate.py` 6,768 `6c41e3b4…`; `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` 1,404 `a24b1eef…`; `scripts/l2_owner_index/parse_raw.py` 4,236 `06104b3c…`; `scripts/test_context_assembly.py` 15,798 `521f7113…`; Execution 01 32,466 `7b1b476b…`; Execution 02 21,816 `39500574…`; Execution 03 22,358 `e3b68f80…`; the Execution 02 live sample 79,416 `62a2dd67…`; and all three Execution 03 live artifacts.

Changed by this execution: `scripts/raw_census.py`, `scripts/context_assembly.py`, `scripts/test_raw_census.py`. Nothing else was written.

The Hack7 gate still reads 14 open boxes and 0 checked. No box was checked and no portfolio adoption claim was changed. No evidence claim was appended or rewritten.

**Two protected paths are absent at the ordered locations. Both were relocated before this execution started and both are byte-identical to what Execution 03 recorded.**

| Ordered path | Relocated to | Bytes | SHA-256 | Matches E03 |
|---|---|---:|---|---|
| `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | `00_governance/ARCHIVE/OLD_PROTOCOLS_2026-12-23/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | 20,423 | `d7781be7269d5cee286eadce796c4feb9f02d1c7a32a4c9b752da6364d94f5d0` | yes |
| `02_memory/sources/owner_directives/2026-12-15/raw_source_archive_2026-12-10.md` | `_archive_2026-12-23/root_cleanup_2026-12-23/02_memory_sources_owner_directives_2026-12-15/raw_source_archive_2026-12-10.md` | 5,262,066 | `436024773cac3e1088e6d96213cdfa585979c13e3f6e81925311c934b74d8513` | yes |

Neither file was moved, copied or opened by this execution. The relocation is part of the 2026-12-23 protocol reorganisation that the active order itself describes. Consequence worth recording: `scripts/context_assembly.py` `build_live_request` still reads the ordered concerns path and would now fail on a live run. That function was not exercised and was not modified.

## 12. Limitations and unresolved conflicts

- **The active order was written by another session three times during this run.** At the first baseline it was 169,279 bytes / `9d892725eae39b15804f11c6a464391308ff51813de60081fbb8d4c9ebe14795`, 1,067 lines. At 20:42:13 it became 172,031 bytes / `1d0701e3651dc33f5c54cd6f5ffcf5a05e6b87528faf1e4a2d17e2b7f5a1e79b`. At this final baseline it is 177,919 bytes / `14811ac21127b468d9b127fc9982fc25fe0cc93301a6785a58bf30cc0fb6e632`, 1,154 lines. This execution did not write to it. The appended text concerns VaultStack PC, Theme A and Theme B. A live agent inventory shows this session is `d2b0e11f`, an isolated L2 clone, and that a separate `VS-L2-ORCHESTRATOR` session is the active writer of the order. Two writers exist in this control plane.
- **The active-order pointer claim is UNRESOLVED.** Line 712 no longer holds the pointer sentence. The sentence moved to 849, then to 936. `raw_census.live_outputs` hardcodes line 712. This is the cause of the single failing test and it will keep failing while the order is edited.
- **A and S embedded hashes are unverifiable.** 1,116 records carry an embedded hash and no fenced body. Not resolved by inventing a body boundary.
- **The raw preamble still disagrees with the heading census.** It claims 2,148 entries, 1,032 O, last id `O-1032`. Measured: 2,268 entries, 1,152 O, last id `O-1152`. 120 O ids exist after the claimed last id. Neither text was rewritten.
- **The Execution 03 corroboration is no longer reproducible.** Its `AGREES` reading of the active-order pointer depended on line 712 of a file that has since been rewritten three times.
- **Temporal coverage is O-records only.** A and S records were not given temporal metadata; the order scoped temporal metadata to the O-ID citation interface.
- **A malformed timestamp-like line does not block a record that also has a valid one.** The count is still reported. The live file has zero such lines, so the choice is not exercised live.
- **An anchor note containing a body tripwire fails the whole emit** rather than being redacted. The live file has none. This is a refuse-rather-than-leak choice, not a silent fallback.
- `scripts/execution_gate.py` was not edited and not run. The Hack7 gate still holds 14 open boxes and 0 checked. `portfolio_state.yaml` was not edited.
- Claim-log snapshots for the active order and `raw.md` still store older sizes. The claim log was not appended.
- The active-order body between the first 80 lines and the tail was not opened, so this report does not assert anything about it.
- Tests and live artifacts were produced in this session. There is no second reviewer. Q9 stays partial.
- The census, the lookup and the temporal coverage are a library plus a one-shot CLI, not a resident service. A full live emit takes about 30 seconds because each lookup rescans the 7.5 MB source.
- **Scope note.** The governing protocol pack `00_governance/CURRENT_PROTOCOLS_2026-12-23/` describes L2 as mentor and ecosystem monitor and says L2 must not run project execution or write project code. This execution was a direct owner order for a bounded control-plane implementation. It touched no project repository, ran no project worker, and dispatched nothing. If the owner wants that protocol to govern these slices instead, that is a scope decision this report does not make.

## 13. Evidence-backed recommendation for Execution 05

**Primary: make the active-order pointer claim content-addressed instead of line-addressed.**

Evidence. `raw_census.live_outputs` reads `order_lines[711]` and `test_raw_census.py` reads `splitlines()[711]`. The pointer sentence moved from line 712 to 849 on 2026-12-23 19:50, and to 936 by 21:50. The active order was appended twice more by another session inside this single run. The measured result is `parse_status: unparsed`, `status: UNRESOLVED`, and one failing live test. A fixed line index cannot stay correct against a file that another writer is editing.

Bounded scope. Locate the pointer sentence by scanning the order with the existing `POINTER_RE` and record the matched line number in the claim. Keep `parse_pointer_claim` and `compare_claim` unchanged. Keep `forced_agreement` false and `sources_edited` false. If no line matches, keep the current `unparsed` / `UNRESOLVED` behaviour rather than inventing a claim. Update the live test to assert against the derived line number, not a constant. This is read-only, touches no protected file, and does not weaken the drift signal — it makes the signal follow the sentence instead of a coordinate.

Secondary, needing an owner decision rather than an agent guess: the A and S fence convention. 1,116 records carry an embedded `text sha256 after any marked redaction:` line and no fenced body, so their stated hashes cannot be checked. Either the append scripts start fencing A and S bodies the way O bodies are fenced, or the owner states the A/S body delimiter. Until one of those happens, `embedded_present_unverifiable` is the honest terminal state and should not be engineered away.

Not recommended now: appending superseding claim lines for `raw.md` or the active order, editing `execution_gate.py`, checking Hack7 boxes, or starting any paused lane. Leave RAG-RL, Vault Vision, OCR, Theme B, MediaCell and the medical lane unstarted.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.

Seal of the bytes above this line: 37503 bytes, SHA-256 `132986e62178c4f5e92248acc9feb2d446af07e8cada2604038e6141cfa8146b`.
