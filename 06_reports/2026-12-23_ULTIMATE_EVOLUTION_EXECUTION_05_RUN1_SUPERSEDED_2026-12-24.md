# VS-RDCP Ultimate Evolution — Execution 05

Date: 2026-12-23. Component: content-addressed active-order pointer, and Context Assembly source-path integrity. Status: IMPLEMENTED and TESTED. Not INDEPENDENTLY_VERIFIED. Not ACCEPTED. Not RUNNING. The same session wrote the code, the tests and this report.

Status of this document:

| Word | What it means here |
| --- | --- |
| DESIGN | The resolver and the pointer discovery were designed before the edits in sections 4 and 5. |
| IMPLEMENTED | `scripts/raw_census.py`, `scripts/context_assembly.py`, `scripts/test_raw_census.py` and `scripts/test_execution_05.py` exist on disk with the changes described below. |
| TESTED | Five suites were run from `scripts/` this turn: 78 tests, 0 failures, all exit 0. |
| VERIFIED | SHA-256 and byte measurements taken in this execution, or read directly from a named file in this execution. |
| INDEPENDENTLY_VERIFIED | Not granted. No second reviewer read the code, the tests, or this report. |
| RUNNING | Nothing in this slice is a process. The census is a library plus a one-shot command. |
| ACCEPTED | Not granted. A measurement is not owner acceptance, clinical acceptance, or a release. |

Execution 01 remains `06_reports/2026-12-18_ULTIMATE_EVOLUTION_EXECUTION_01.md`, 32,466 bytes, SHA-256 `7b1b476bc11a3a12082cd7e15839708b8e1c3a32c58e087af7e14baecf745130`. Execution 02 remains `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_02.md`, 21,816 bytes, SHA-256 `39500574934cd39e4116ba4e9fd6da39b7d73097b8bc2f23be6d72b829060f94`. Execution 03 remains `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_03.md`, 22,358 bytes, SHA-256 `e3b68f80418545068cd313067f7b172988553de07be52fa0505aa2e57bdfe2df`. Execution 04 remains `06_reports/2026-12-21_ULTIMATE_EVOLUTION_EXECUTION_04.md`, 37,627 bytes, SHA-256 `33da2dd9da0d710de228b9cd419984cab272eadb1c5a999267f03a9a19406ca3`. All four were re-hashed this turn against the baseline and are unchanged.

The active order does not name Execution 05. Nothing in it cancels this control-plane slice. This execution did not edit the active order and did not start a paused lane.

This session did not message an agent, did not contact Vinay, Nilesh or Harshil, did not edit `raw.md`, `raw_refined.md`, `L2_ACTIVE_ORDER.md`, `portfolio_state.yaml`, `TASK_CHECKPOINT_STORE.json`, the claim log, the source archive, the Hack7 gate, medical pages, crops, masks, OCR text or attachments, did not start RAG-RL, Vault Vision, OCR, Theme B, MediaCell or the medical lane, and did not check a Hack7 box.

## 1. Fresh baseline and source sizes

Measured 2026-12-23 between 22:12 and 22:23 IST, before the final artifact emit and re-measured after it.

| Path | Bytes | SHA-256 | Reading |
|---|---:|---|---|
| `raw.md` | 7,553,796 | `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595` | Read-only source. Unchanged by this execution. Same size and hash as Execution 04 recorded. |
| `01_portfolio/L2_ACTIVE_ORDER.md` | 185,441 | `beab293bc83e5eb38044ac09fb8ca530ed215847d825d485a94f09746282ed44` | 1,240 lines. Present at the ordered path. **Not written by this execution.** It changed from Execution 04's 177,919 bytes before this run started, written by another session. |
| `raw_refined.md` | 334,535 | `a472d8c1dee790f2afa5089da2acf2c7836f913449ab4ddcd6fbc405f52bb482` | Hashed only. Treated as synthesis. Body not opened. |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | 6,576 | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` | Unchanged. |
| `01_portfolio/portfolio_state.yaml` | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | Unchanged. Bytes still match the Execution 01 snapshot. |
| `04_dispatch/TASK_CHECKPOINT_STORE.json` | 53,837 | `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3` | Hashed only. Contents not loaded. |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | Eight historical lines. Not appended. Not rewritten. |
| `scripts/evidence_claims.py` | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` | Reused. Not edited. |
| `scripts/execution_gate.py` | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | Not edited. Not run. |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | 14 open boxes, 0 checked. Not edited. |
| `scripts/l2_owner_index/parse_raw.py` | 4,236 | `06104b3c088dcbbe6b92d31998d3d93fc60f85c23b318d672bf7b29f6d587307` | Rule reused. **Not modified.** `main()` not run. |

Two protected paths remain absent at their ordered locations, both byte-identical to Execution 03's record when hashed at their relocated paths (read-only hash, body not opened):

| Ordered path | Only copy found | Bytes | SHA-256 | Matches E03 |
|---|---|---:|---|---|
| `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | `_archive_2026-12-23/protocols_retired_2026-12-23/ARCHIVE/OLD_PROTOCOLS_2026-12-23/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | 20,423 | `d7781be7269d5cee286eadce796c4feb9f02d1c7a32a4c9b752da6364d94f5d0` | yes |
| `02_memory/sources/owner_directives/2026-12-15/raw_source_archive_2026-12-10.md` | `_archive_2026-12-23/root_cleanup_2026-12-23/02_memory_sources_owner_directives_2026-12-15/raw_source_archive_2026-12-10.md` | 5,262,066 | `436024773cac3e1088e6d96213cdfa585979c13e3f6e81925311c934b74d8513` | yes |

Neither file was moved, copied or opened. The archive copy is **not** used as a source: section 5 records why.

A byte MATCH against the claim log is a measurement. It is not acceptance.

## 2. Exact files inspected

Read in full for this execution:

- `06_reports/2026-12-18_ULTIMATE_EVOLUTION_EXECUTION_01.md`, all 370 lines.
- `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_02.md`, all 261 lines.
- `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_03.md`, all 226 lines.
- `06_reports/2026-12-21_ULTIMATE_EVOLUTION_EXECUTION_04.md`, all 363 lines.
- `scripts/raw_census.py`, whole file, before and after the change.
- `scripts/context_assembly.py`, whole file, before and after the change.
- `scripts/test_raw_census.py`, whole file, before and after the change.
- `scripts/test_context_assembly.py`, whole file.
- `scripts/evidence_claims.py`, whole file.
- `00_SOURCE_VAULT/00_INDEX.md`, all 162 lines. Used as the only relocation authority.
- `00_governance/CURRENT_PROTOCOLS_2026-12-23/00_GOVERNING_FINAL_OPERATING_CONTRACT.md`, all 87 lines.
- `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md`, all 54 lines.

Read in bounded slices:

- `01_portfolio/L2_ACTIVE_ORDER.md`: the first 60 lines, the tail, and the region around the pointer. The body between was not opened.
- `raw.md`, lines 5–8 through the existing request builder. No O-block body was copied.

Hashed and not opened: `raw_refined.md`, `04_dispatch/TASK_CHECKPOINT_STORE.json`, `01_portfolio/portfolio_state.yaml`, `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md`, `06_eval/evidence_claims/claims.jsonl`, and the relocated source archive.

Medical pages, crops, masks, OCR text and prescription attachments were not opened. Lines 720–738 of the active order were not read; the request still cites them as a withheld range, with `line_range_verified: false`.

## 3. Existing components reused

| Component | Reuse | Why it cannot do this slice alone |
|---|---|---|
| `raw_census.POINTER_RE` | Scanned over every active-order line. | It is a pattern only. It carries no line discovery. |
| `raw_census.parse_pointer_claim` | Called unchanged on the one matched line. | It parses a supplied line. It cannot find that line after the file is rewritten. **Behaviour unchanged.** |
| `raw_census.compare_claim` | Called unchanged. | It compares a claim with the measured census. It cannot detect that the claim came from the wrong line. **Behaviour unchanged.** |
| `context_assembly.slice_lines` | Still used for files whose bytes are unchanged. | It raises on a missing file. It has no relocation authority. |
| `context_assembly.assemble` | Extended to carry `source_integrity` and `blocked_sources` into the result. | It had no source-status section. |
| `evidence_claims.sha256_file` | Called by the resolver and the tests. | It measures a file. It does not classify a path. |
| `raw_census.write_public_json` | The only writer used for the live artifacts. | It refuses any path outside `06_eval/raw_census/` and any name starting with `raw`. |

No second index, no second claim log and no second copy of `raw.md` was created.

## 4. Pointer claim repair

`scripts/raw_census.py` now exposes `locate_pointer_claim(order_text)`. `live_outputs` calls it instead of reading `order_lines[711]`.

Rule:

1. Read every line of the active order.
2. A line that matches the existing `POINTER_RE` is a strict candidate; its 1-based line number is recorded.
3. Exactly one strict candidate: `parse_pointer_claim` is called on that line with the discovered number. `forced_agreement` and `sources_edited` stay false through `compare_claim`.
4. More than one strict candidate: `parse_status` is `ambiguous`, `line_number` is null, and every candidate line number is listed. No line is chosen.
5. No strict candidate but a pointer-like line (the loose `POINTER_CANDIDATE_RE`): `parse_status` is `unparsed`, and the malformed candidate line numbers are listed. It is not parsed.
6. No candidate at all: `parse_status` is `unparsed`, `line_number` is null, reason `no O + A + S pointer sentence in the active order`.

`compare_claim` maps cases 4–6 to `UNRESOLVED` with `forced_agreement: false` and `sources_edited: false`. Mismatch detection is not weakened: an ambiguous or absent pointer can never compare as agreement.

Live result this turn: exactly one strict candidate, at **line 1022**. The sentence is the O-1052 claim. Against the live census it is `DISAGREES` on O count (1,052 vs 1,152), O last id (`O-1052` vs `O-1152`), total (2,168 vs 2,268), byte size (7,305,892 vs 7,553,796) and source SHA-256; A count and S count agree. `forced_agreement` and `sources_edited` are false. This is the drift signal working, not failing: the pointer sentence itself is stale data, and the code now reports that from the right line.

## 5. Context Assembly path integrity

`build_live_request` now classifies every source path with `resolve_source_path(root, relative)` before reading it.

Statuses:

| Status | Meaning |
|---|---|
| `PRESENT` | The ordered path is a file. Read it. |
| `RELOCATED` | The ordered path is absent and `00_SOURCE_VAULT/00_INDEX.md` names exactly one existing alternative. Read only that path. |
| `BLOCKED` | Absent with no authoritative mapping, or an ambiguous mapping. An archive copy is **never** read. |
| `EXPECTED_ABSENT` | A path this request deliberately records as missing. |

Only `00_SOURCE_VAULT/00_INDEX.md` is consulted. Archive trees are never scanned or read. A basename with two existing index candidates is `BLOCKED`, not resolved by preference.

Live inventory:

| Source | Status | Resolved path | Bytes | SHA-256 |
|---|---|---|---:|---|
| `01_portfolio/L2_ACTIVE_ORDER.md` | PRESENT | ordered path | 185,441 | `beab293b…` |
| `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | **BLOCKED** | none | — | — |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | PRESENT | ordered path | 6,576 | `038b215b…` |
| `raw.md` | PRESENT | ordered path | 7,553,796 | `b18a59d1…` |
| `scripts/execution_gate.py` | PRESENT | ordered path | 6,768 | `6c41e3b4…` |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | PRESENT | ordered path | 1,404 | `a24b1eef…` |
| `01_portfolio/portfolio_state.yaml` | PRESENT | ordered path | 13,734 | `fec172b4…` |
| `06_reports/2026-12-18_NIGHT_SEND_PACK.md` | EXPECTED_ABSENT | none | — | — |

The concerns file is the one blocked source. The index reports `NO_MAPPING`. An archive copy with the Execution 03 hash exists, but the index does not name it as canonical, so the resolver returns `BLOCKED`. The assembled result contains a statement `owner-concerns-source-blocked` with status `MISSING`, text null, `not_current_truth` true, and the ordered path in its provenance. The `source_integrity` rows are carried into the result, and `blocked_sources` lists the one blocked path. No archive content is used.

The request also re-anchors its active-order slices by content. The old fixed lines were all measurably stale: line 19 now holds the L2 role sentence, line 712 a Nilesh share-zip line, line 698 an OpenCode failover line. Discovered lines this turn:

| Record | Anchor | Line(s) |
|---|---|---:|
| `pointer-entry-count` | `POINTER_RE` | 1022 |
| `pointer-pause-19` | `only RAG-RL and Vault Vision stay paused` | 1008 |
| `pointer-how-l2` | `## How L2 works` | 357–359 |
| `pointer-pause-1620` | `## Current execution and evidence integrity, 18 Dec 2026 16:20 IST` | 1006 |
| `vinay-2205` | `let me know any blockers` | 1026 |
| `no-agent-send` | `No agent sends` | 384 |

A missing anchor yields a `STALE` record with no text, not a guess. The last match rule is "first line in file order", and the line number is stored beside every slice.

## 6. Tests and actual execution results

All commands run from `scripts/`, Python 3.15.2. No package was installed.

| Command | Tests | Time | Result | Exit |
|---|---:|---:|---|---:|
| `python3 test_execution_05.py -v` | 12 | 0.046s | OK | 0 |
| `python3 test_raw_census.py` | 13 | 20.202s | OK | 0 |
| `python3 test_context_assembly.py` | 14 | 0.001s | OK | 0 |
| `python3 test_execution_04.py` | 28 | 12.405s | OK | 0 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 |

Total 78 tests, 0 failures, all exit 0. **`test_raw_census.py` passed this turn; in Execution 04 it failed on the hardcoded line 712.** The failure was fixed by discovering the line, not by weakening the assertion.

The 12 Execution 05 tests:

| # | Test | Fixture | Result |
|---:|---|---|---|
| 1 | `test_pointer_is_found_after_moving_across_lines` | SYNTHETIC | Pointer at line 3 and at line 37 both parsed; discovered numbers are 3 and 37. |
| 2 | `test_missing_pointer_stays_unresolved` | SYNTHETIC | `unparsed`, line null, comparison `UNRESOLVED`, no forced agreement. |
| 3 | `test_multiple_pointer_matches_are_ambiguous` | SYNTHETIC | Two matches → `ambiguous`, line null, candidates `[3, 8]`, comparison `UNRESOLVED`. |
| 4 | `test_pointer_text_changed_is_evidence_sensitive` | SYNTHETIC | Changed O count → `DISAGREES`; unchanged → `AGREES`. `forced_agreement` and `sources_edited` false in both. |
| 5 | `test_malformed_pointer_candidate_is_reported_not_parsed` | SYNTHETIC | `through \`O-12\`…` is listed as malformed candidate 4 and not parsed. |
| 6 | `test_parse_pointer_claim_behaviour_is_unchanged` | SYNTHETIC | Supplied line still parses; line number is passed through. |
| 7 | `test_live_pointer_is_located_by_content` | LIVE | The discovered line matches `POINTER_RE` and is one of its own candidates. |
| 8 | `test_missing_source_is_reported_and_stays_blocked` | LIVE | Concerns row `BLOCKED`, resolved path null, archive not used; statement `MISSING`, outside current truth. |
| 9 | `test_authoritative_relocation_only_when_index_supports_it` | SYNTHETIC temp root | No index → `BLOCKED`; one index candidate → `RELOCATED`; two → `BLOCKED`. |
| 10 | `test_archive_copy_does_not_silently_resolve` | SYNTHETIC temp root | An archive copy with no index mapping stays `BLOCKED`. |
| 11 | `test_live_request_does_not_mutate_sources` | LIVE | `raw.md`, register, portfolio YAML, Hack7 gate and gate script hash identically before and after a full request + assemble. |
| 12 | `test_prior_execution_suites_still_pass` | loads E02 and E03 suites | 14 + 12 tests executed inside the run, zero failures. |

Test 12 is a real regression run: it loads `test_context_assembly.py` and `test_raw_census.SyntheticCensusTests` and executes them. Test 7 proves the live pointer is found by content. Test 8 proves the blocked source does not fall back to the archive.

Not run: `execution_gate.py`, `test_acceptance_gates_g0_g10.py`, `audit_source_chain.py`, the remaining `l2_owner_index` scripts, South `run_gate.py`, medical verifiers, OCR, and any dispatch.

## 7. Live artifacts and samples

All under `06_eval/raw_census/`, written through `write_public_json`, all `body_included: false`. Emitted 2026-12-23 22:23 IST.

| Path | Bytes | SHA-256 |
|---|---:|---|
| `live_census_e05.json` | 8,970 | `e51c07dc0ddebc49bc6cdc580d2be357df9308209fa39b86937ebe9cd535ae6d` |
| `live_lookups_e05.json` | 12,196 | `47dd8bf1f293926921cecfada8cffa4c02230bd2a86f3a81017382f33d846df6` |
| `live_citation_sample_e05.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `live_temporal_coverage_e05.json` | 4,536 | `916c99aab2e2b3dba6e7b24b9e7495c57a958197055a518efb5d1438708557f5` |
| `live_provenance_e05.json` | 4,036 | `fc6ae8ad65b619b05b97ccb458a8fb8d2b6a6e772da1698eebd4a715ebb25e54` |

The lookups, citation sample and temporal coverage are byte-identical to Execution 04's. That is the expected result for a deterministic writer against unchanged inputs. The census changed because the pointer row now parses and carries its 120 `o_ids_after_claimed_last`. The provenance record changed because it stores the active-order hash.

Live census: 1,152 O + 1,098 A + 18 S = 2,268 records, 2,268 unique ids, 0 gaps, 0 duplicate ids, 0 malformed O/A/S headings, 91,192 lines. Source `raw.md`, 7,553,796 bytes, `b18a59d1…`.

Body-free pointer comparison in the census: line 1022, `DISAGREES`, `forced_agreement: false`, `sources_edited: false`, 120 O ids after the claimed last id.

## 8. Proof that protected source files were unchanged

A SHA-256 and byte size were taken for 29 paths before implementation (stored at `/tmp/e5_before.json`) and again after the final artifact emit and the final test runs.

Changed by this execution: exactly three files, all named in section 9 as this execution's edits. Nothing else changed.

Unchanged: `raw.md` 7,553,796 `b18a59d1…`; `raw_refined.md` 334,535 `a472d8c1…`; `01_portfolio/L2_ACTIVE_ORDER.md` 185,441 `beab293b…` (same hash at baseline and final check); `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` 6,576 `038b215b…`; `01_portfolio/portfolio_state.yaml` 13,734 `fec172b4…`; `04_dispatch/TASK_CHECKPOINT_STORE.json` 53,837 `8efd0f43…`; `06_eval/evidence_claims/claims.jsonl` 2,738 `36928c40…`; `scripts/evidence_claims.py` 12,191 `c71e8c74…`; `scripts/execution_gate.py` 6,768 `6c41e3b4…`; `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` 1,404 `a24b1eef…`; `scripts/l2_owner_index/parse_raw.py` 4,236 `06104b3c…`; all four prior execution reports; the Execution 02 live sample; and all five Execution 03 and five Execution 04 artifacts.

The Hack7 gate still reads 14 open boxes and 0 checked. No box was checked and no portfolio adoption claim was changed. No evidence claim was appended or rewritten. No medical file was opened. No paused project was started. No source was moved, copied or duplicated.

## 9. Exact files created and modified

Created:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `scripts/test_execution_05.py` | 10,047 | `f297d98f2387fc5a6875f0bcb2ca61b8ba49b4b2a4490ec90341fd3565346653` |
| `06_eval/raw_census/live_census_e05.json` | 8,970 | `e51c07dc0ddebc49bc6cdc580d2be357df9308209fa39b86937ebe9cd535ae6d` |
| `06_eval/raw_census/live_lookups_e05.json` | 12,196 | `47dd8bf1f293926921cecfada8cffa4c02230bd2a86f3a81017382f33d846df6` |
| `06_eval/raw_census/live_citation_sample_e05.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `06_eval/raw_census/live_temporal_coverage_e05.json` | 4,536 | `916c99aab2e2b3dba6e7b24b9e7495c57a958197055a518efb5d1438708557f5` |
| `06_eval/raw_census/live_provenance_e05.json` | 4,036 | `fc6ae8ad65b619b05b97ccb458a8fb8d2b6a6e772da1698eebd4a715ebb25e54` |
| `06_reports/2026-12-23_ULTIMATE_EVOLUTION_EXECUTION_05.md` | this file | measured after write; see the seal below |

Modified:

| Path | Before | After |
|---|---|---|
| `scripts/raw_census.py` | 42,418 / `5bf4c1ecdc91f9af78c090818f49eaf8a58895b5d5c8063b59ed99b34bd8fdeb` | 44,252 / `60a0cf4d191d01ef98bad8b81839df2b5b97d30e9fc0461b95097806c4ea2202` |
| `scripts/context_assembly.py` | 32,347 / `fe53b63b3c2773576677c7eae6f22a522e869ec55ffcbd2967df907f42ff2cde` | 40,685 / `0d230f3fa2da945c7e464be888d39194354406d4c9a8f6945adec031402ac686` |
| `scripts/test_raw_census.py` | 17,689 / `2d9cc52357b2bb3c1cae4f92e9ae34c45f00023145ce0b207446d2a8e3f89f43` | 18,323 / `e75c767181741dab52982f3eb2b9ad2a7f7454adf94eb22b8ba3d99b7befdb01` |

`test_raw_census.py` changed only in its live case: the docstring sentence, two imports, the pointer line lookup, and the pointer assertions. No synthetic assertion was changed.

Rollback, if the owner rejects the slice: delete the five `*_e05.json` artifacts and `scripts/test_execution_05.py`, and restore the three modified files to the hashes above. The measured source files are unchanged either way.

## 10. Limitations and remaining blockers

- **The concerns file has no authoritative live path.** Only an archive copy exists, byte-identical to Execution 03's `d7781be7…`. The source-vault index does not name it as canonical, so Context Assembly reports `BLOCKED` and cites the ordered path with no text. Restoring it, or declaring the archive copy canonical, is an owner decision. This execution did neither.
- **The pointer sentence is stale data.** It claims O-1052 / 2,168 / 7,305,892 bytes while the live file is O-1152 / 2,268 / 7,553,796. The code now reports that as `DISAGREES`; rewriting the sentence is an edit to the active order, which this execution was forbidden to make.
- **The active order is written by another session.** It changed from 177,919 to 185,441 bytes before this run. During this run it did not change. A later rewrite can move the pointer again; the code follows the content, and an ambiguous or absent pointer degrades to `UNRESOLVED` rather than a wrong claim.
- **Anchored slices use first match in file order.** Several anchors occur more than once in the order. The discovered line is stored, so the choice is visible, but the record may cite an older historical sentence rather than the newest one.
- **The withheld range 720–738 was not re-verified.** It is cited by path and whole-file hash with `line_range_verified: false`, because identity/medical content is out of bounds.
- **A and S embedded hashes remain unverifiable.** 1,116 records carry an embedded hash and no fenced body. That owner decision is still open and was not engineered away.
- **The raw preamble still disagrees with the census.** It claims 2,148 entries, 1,032 O, last id `O-1032`; measured 2,268 / 1,152 / `O-1152`. Neither text was rewritten.
- `scripts/execution_gate.py` was not edited and not run. The Hack7 gate still holds 14 open boxes and 0 checked. `portfolio_state.yaml` was not edited.
- The claim log was not appended. Claim-log snapshots for the active order and `raw.md` still store older sizes.
- Tests and live artifacts were produced in this session. There is no second reviewer. Q9 stays partial.
- The census is a library plus a one-shot CLI, not a resident service. A full live emit takes about 29 seconds because each lookup rescans the 7.5 MB source.
- **Scope note.** The governing protocol pack describes L2 as mentor and ecosystem monitor and says L2 must not run project execution or write project code. This execution was a direct owner order for a bounded control-plane implementation. It touched no project repository, ran no project worker and dispatched nothing. If the owner wants that protocol to govern these slices instead, that is a scope decision this report does not make.

## 11. Evidence-backed recommendation for Execution 06

Not started by this report.

1. **Owner decision, not an agent guess: the concerns source.** Either restore `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` from the verified archive copy, or add an explicit canonical mapping to `00_SOURCE_VAULT/00_INDEX.md`. Once either exists, `resolve_source_path` will return `PRESENT` or `RELOCATED` without any code change. Until then the blocked citation is the honest state.
2. **Owner decision: the A/S fence convention.** 1,116 records carry an embedded hash with no fenced body. Either the append scripts start fencing A/S bodies like O, or the owner states the A/S delimiter. Both are source-format decisions.
3. **Cheap safe follow-up:** give the anchored order slices explicit uniqueness rules (for example, prefer the last match for constraint sentences) and record both the first and last candidate line numbers. This execution already stores the chosen line, so the improvement is additive.
4. Leave `claims.jsonl`, `execution_gate.py`, the Hack7 boxes and every paused lane untouched until the owner asks.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.

Seal of the bytes above this line: 25131 bytes, SHA-256 `6114a2f283b3dc8219af548a499948f3c264c91ed81161dc48c8c4a2fab06e64`.
