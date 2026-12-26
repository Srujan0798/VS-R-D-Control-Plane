# VS-RDCP Ultimate Evolution — Execution 06

Date: 2026-12-24. Component: uniqueness-aware anchored-slice resolution, ambiguity handling and anchor evidence integrity in Context Assembly. Status: IMPLEMENTED and TESTED. Not INDEPENDENTLY_VERIFIED. Not ACCEPTED. Not RUNNING.

Execution 05 measured one anchor (`No agent sends`) matching 24 lines while the resolver selected the first occurrence. This execution makes anchor resolution uniqueness-aware and fail-closed: every candidate line is recorded, a single match resolves on its own, more than one match resolves only under an explicit policy with a reason, and a selection that cannot be established produces no text at all.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | `scripts/context_assembly.py` carries the new resolver, the policy guards, the protected-range guard and the anchor provenance pass-through. `scripts/test_execution_06.py` is new. No other code file was touched. |
| TESTED | Six suites were run from `scripts/` against the final code state: 101 tests, 0 failures, 0 errors, all exit 0. |
| INDEPENDENTLY_VERIFIED | Not granted. Everything here was produced, run and read inside one session and one execution chain. No reviewer outside that chain has read the code, the tests or this report. |
| RUNNING | Nothing in this slice is a process. The assembly and the census are libraries plus one-shot commands. |
| ACCEPTED | Not granted. A measurement is not owner acceptance, clinical acceptance or a release. |

## 0. Authorization basis

The order's preflight requires confirming that a bounded control-plane implementation remains explicitly authorized by the current owner order, and requires stopping if authorization is unclear. What the active order actually says, measured in this run:

| Order location | Text |
|---|---|
| L52–53, §0d (newest, governs) | `**L2 = explain and orchestrate the ecosystem. L2 does not dispatch project workers, does not route models, does not write project code.**` |
| L133–134 | `L2 = mentor + ecosystem monitor only — no project code, no project-worker dispatch.` |
| L171–173 | `Do not dispatch project workers, do not run project execution, do not write project code.` |
| L304, §0a | `L2's job = (a) train Srujan ... + (b) monitor L1s in parallel. Nothing else. L2 does not write project code.` — §0a is marked `SUPERSEDED — 21 Dec 2026 ~21:00 IST (history only, do not execute)` |
| L392 | `L2 does not write project code, run the extractor, or rerun a failed method.` |
| L35–36 | `**Owner silence is binding.** Full access granted, no owner questions. L2 contacts the owner only when something is directly sellable / revenue-ready or a lakhs-crores contract is actionable.` |
| L40–41 | `**Owner order, 23 Dec 2026 ~21:55 IST, full access granted, no owner questions until something is directly sellable or a lakhs/crores contract is actionable.**` |

The active order prohibits L2 from writing **project code**, dispatching project workers and running project execution. It contains no clause that authorizes bounded control-plane work inside this control plane, and no clause that prohibits it. This slice writes control-plane code in L2's own workspace, touches no project repository, runs no project worker and dispatches nothing.

**The authorization this execution rests on is the owner's direct Execution 06 order in this session**, read together with the order's full-access grant and its project-scoped prohibition. That is an explicit owner instruction, not an inference from silence. The gap is recorded rather than hidden: if the owner wants the active order file to govern these slices, the file needs an explicit clause, and this session must not edit it. Execution 04 and both Execution 05 runs flagged the same tension; the owner continued to order the slices.

## 1. Fresh baseline

Measured 2026-12-24 between 01:59 and 02:01 IST, before any edit.

| Path | Bytes | SHA-256 | Reading |
|---|---:|---|---|
| `raw.md` | 7,553,796 | `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595` | Read-only source. Unchanged. Same file E04 and E05 measured. |
| `raw_refined.md` | 334,535 | `a472d8c1dee790f2afa5089da2acf2c7836f913449ab4ddcd6fbc405f52bb482` | Hashed only. Synthesis. Body not opened. |
| `01_portfolio/L2_ACTIVE_ORDER.md` | 187,983 | `b90b9583cf041a4a24e52d82b20cd19a501a0e9a50a50c67ffaa135ccb56b2de` | 1,273 lines, mtime 2026-12-24 01:19:12. Unchanged. |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | 6,576 | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` | Unchanged. |
| `01_portfolio/portfolio_state.yaml` | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | Unchanged. |
| `01_portfolio/project_registry.yaml` | 14,564 | `687c341e980db99c9ac416195a2537afffa04c6bbcd306aa6fb39d7fad1a7720` | Unchanged. Not in the E05 baseline; added here because the order protects it. |
| `04_dispatch/TASK_CHECKPOINT_STORE.json` | 53,837 | `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3` | Hashed only. Contents not loaded. |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | Eight lines. Not appended, not rewritten. |
| `00_SOURCE_VAULT/00_INDEX.md` | 16,180 | `5f2b13282c75e58dd1d8cb8c83bfab7e63b6074a28711d6799f1fed7176c5ea8` | The only relocation authority. Unchanged. |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | Unchanged. No box checked. |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00_GOVERNING_FINAL_OPERATING_CONTRACT.md` | 8,891 | `3d13ea9ad1824ef6458d8ac9878af25b0fbf411977d61162ad2a95846d1dac7b` | Read in full. Unchanged. |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` | 9,062 | `269b90fe6f577edfe2d41afd49519c6d9f5fafa32837b214f96cea40759ac508` | Read in full. Unchanged. |
| `scripts/context_assembly.py` | 40,685 | `0d230f3fa2da945c7e464be888d39194354406d4c9a8f6945adec031402ac686` | **The only file this execution changed.** |
| `scripts/raw_census.py` | 44,252 | `60a0cf4d191d01ef98bad8b81839df2b5b97d30e9fc0461b95097806c4ea2202` | Read in full earlier in this session. Unchanged by this execution. |
| `scripts/evidence_claims.py` | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` | Unchanged. |
| `scripts/execution_gate.py` | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | Not edited, not run. |
| `scripts/l2_owner_index/parse_raw.py` | 4,236 | `06104b3c088dcbbe6b92d31998d3d93fc60f85c23b318d672bf7b29f6d587307` | Hashed, not opened. |
| `scripts/test_context_assembly.py` | 15,798 | `521f71131715a235a1bbda0cc9c87db946f249f0c5c6d311ce3b44fed436865b` | Executed. Unchanged. |
| `scripts/test_raw_census.py` | 18,323 | `e75c767181741dab52982f3eb2b9ad2a7f7454adf94eb22b8ba3d99b7befdb01` | Executed. Unchanged. |
| `scripts/test_execution_04.py` | 21,268 | `41e8f4fdd6f171b7a732d7f91978bc3478d48607b4a4f564a2b7001d1dc441a6` | Executed. Unchanged. |
| `scripts/test_execution_05.py` | 10,047 | `f297d98f2387fc5a6875f0bcb2ca61b8ba49b4b2a4490ec90341fd3565346653` | Read in full earlier in this session. Executed. Unchanged. |
| `scripts/test_evidence_claims.py` | 6,574 | `e927a26a01793fe208aac2bef76869e51fd53ddfe8ded97adf60c631b7e90238` | Executed. Unchanged. |
| `06_reports/2026-12-18_ULTIMATE_EVOLUTION_EXECUTION_01.md` | 32,466 | `7b1b476bc11a3a12082cd7e15839708b8e1c3a32c58e087af7e14baecf745130` | Unchanged. |
| `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_02.md` | 21,816 | `39500574934cd39e4116ba4e9fd6da39b7d73097b8bc2f23be6d72b829060f94` | Unchanged. |
| `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_03.md` | 22,358 | `e3b68f80418545068cd313067f7b172988553de07be52fa0505aa2e57bdfe2df` | Unchanged. |
| `06_reports/2026-12-21_ULTIMATE_EVOLUTION_EXECUTION_04.md` | 37,627 | `33da2dd9da0d710de228b9cd419984cab272eadb1c5a999267f03a9a19406ca3` | Unchanged. |
| `06_reports/2026-12-23_ULTIMATE_EVOLUTION_EXECUTION_05.md` | 35,989 | `8e4092d7b06dca24320a1fa1eba8f9a936b707d462ece1a03190dc741df53589` | Second run of Execution 05. Unchanged. |
| `06_reports/2026-12-23_ULTIMATE_EVOLUTION_EXECUTION_05_RUN1_SUPERSEDED_2026-12-24.md` | 25,255 | `ffeb95200769b89b225ac4eb26ac14ec5e9d177b7959ef22fd9c6ee6702a98c9` | First run of Execution 05. Unchanged. |
| `06_eval/context_assembly/live_sample.json` | 79,416 | `62a2dd67f7c275431cf1f3d32b5f289ddf280ca223eac9d528736bd8a43890f2` | Execution 02 live sample. Not overwritten; E06 wrote a new file instead. |

The 47-path baseline is stored for the integrity proof in §8. The thirteen pre-existing `06_eval/raw_census/*.json` artifacts are part of it.

## 2. Preflight: what was read

Read in full earlier in this session and re-verified by hash in this run, so the bytes read are the bytes now: the active order (all 1,273 lines, ten overlapping passes), Execution 01 (370 lines), Execution 02 (261), Execution 03 (226), Execution 04 (363), both Execution 05 reports (267 and 325), `scripts/raw_census.py` (1,174), `scripts/context_assembly.py` (1,049 as it stood before this execution), `scripts/test_execution_05.py` (222), `scripts/evidence_claims.py` (295), `00_SOURCE_VAULT/00_INDEX.md` (163), the governing contract and the 00A owner directive/restart delta.

Read again in this run, in full: `scripts/context_assembly.py` as edited, the active order's L2 role clauses at L28–77, L120–184 and L295–319, and `scripts/test_execution_06.py`.

Executed but not read in full: `scripts/test_context_assembly.py`, `scripts/test_raw_census.py`, `scripts/test_execution_04.py`, `scripts/test_evidence_claims.py`.

Hashed and not opened: `raw_refined.md`, `04_dispatch/TASK_CHECKPOINT_STORE.json`, `01_portfolio/portfolio_state.yaml`, `01_portfolio/project_registry.yaml`, `scripts/execution_gate.py`, `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md`, `06_eval/evidence_claims/claims.jsonl`, `scripts/l2_owner_index/parse_raw.py`, `06_eval/context_assembly/live_sample.json`.

Medical pages, crops, masks, OCR text and prescription attachments were not opened. No A or S record body was read into any output. The withheld order range was not read.

## 3. Implementation: anchor resolution before and after

**Before.** `_anchored_slice` compiled the pattern and returned the first line that matched, with the state `LOCATED` or `ANCHOR_NOT_FOUND`. It recorded no candidate set. `order_slice` put `anchor_status` into record provenance, but `_provenance` rebuilt a fixed key set and dropped it, so the anchor state never reached a statement. A repeated anchor silently cited the earliest occurrence.

**After.** A new `resolve_anchor(lines, pattern, span, *, policy="unique", index=None, line=None, reason=None, protected_ranges=())` does the work and returns a full detail record. `_anchored_slice` is now a thin wrapper over it and keeps its four-value return shape for its one caller.

Candidate capture, for every anchor:

- `anchor_candidate_lines` — every matching line number, in file order.
- `anchor_candidate_count`, `anchor_first_line`, `anchor_last_line`.
- `anchor_pattern`, `anchor_policy`, `anchor_policy_index`, `anchor_policy_line`, `anchor_policy_reason`.
- `anchor_protected_ranges` — the ranges the resolver refused to read from.
- `anchor_resolution_method`, `anchor_status`, `matched_text_sha256`, `matched_text_bytes`.

Resolution states:

| State | When | Text | Statement status |
|---|---|---|---|
| `LOCATED` | one match, or an explicit policy that selects one candidate | the slice | `CURRENT` unless contradicted |
| `AMBIGUOUS` | more than one match and no declared policy | none | `AMBIGUOUS` |
| `UNRESOLVED` | a declared policy selects no recorded candidate, or the selection touches a protected range | none | `UNRESOLVED` |
| `ANCHOR_NOT_FOUND` | no match at all | none | `STALE` |

Policies are a closed set, `unique`, `first`, `last`, `index`, `line`. `unique` is the default. The four explicit policies require a non-empty `reason` and raise `AssemblyError` without one; an unknown policy name also raises `AssemblyError`. A policy is therefore never implicit, and it is recorded in provenance with its reason.

`_anchored_slice` no longer has a first-match path. `order_slice` resolves through `resolve_anchor`, copies every anchor key into record provenance, and marks an unresolved record `citation_only` so the statement builder cannot overwrite the status when text is absent. `_provenance` now passes the anchor keys through, so anchor evidence reaches statements instead of being dropped.

**Protected-range guard.** `WITHHELD_ORDER_RANGE = (720, 738)` is now a module constant, used both by the withheld record and by the resolver. If a selected line's span intersects a protected range, resolution returns `UNRESOLVED` with method `unresolved_protected_range` and emits no text. This closes a hole the policy mechanism would otherwise open: an explicit policy could otherwise pull text out of the range this control plane declares withheld. The guard is a floor, not a proof — see §10.

**Deliberately not changed.** `raw_census.py` is untouched: `locate_pointer_claim`, `parse_pointer_claim` and `compare_claim` keep their behaviour. The pointer record in `build_live_request` keeps its existing status mapping; it only gains candidate provenance, including `anchor_malformed_candidate_lines` and the matched-text hash.

## 4. Candidate counts and exact resolution behaviour, live

Measured against the current active order, 2026-12-24 02:07 IST.

| Record | Status | Candidates | First | Last | Method | Text |
|---|---|---:|---:|---:|---|---|
| `pointer-entry-count` | LOCATED | 1 | 1055 | 1055 | `content_addressed` | yes |
| `pointer-pause-19` | LOCATED | 1 | 1041 | 1041 | `unique_match` | yes |
| `pointer-how-l2` | LOCATED | 1 | 390 | 390 | `unique_match` | yes |
| `pointer-pause-1620` | LOCATED | 1 | 1039 | 1039 | `unique_match` | yes |
| `vinay-2205` | LOCATED | 1 | 1059 | 1059 | `unique_match` | yes |
| `no-agent-send` | **AMBIGUOUS** | **24** | 417 | 1061 | `unresolved_ambiguous` | **none** |

The 24 candidate lines for `No agent sends`:

```text
417, 491, 553, 585, 649, 679, 701, 720, 733, 746, 751, 760,
765, 781, 787, 795, 801, 809, 815, 839, 846, 878, 885, 1061
```

The five unique anchors resolve to exactly the lines Execution 05 reported, so no resolved evidence moved. The repeated anchor is now visible as an ambiguity instead of a silent choice, and the record carries all 24 locations with no text.

The pointer record's provenance now shows `anchor_candidate_lines: [1055]`, `anchor_malformed_candidate_lines: []`, `anchor_resolution_method: content_addressed`, `matched_text_sha256: cee43f5d97823c2512c210bbfcfa2c39b9dab009291f1cb278cce8fcfcd1d35f`, `matched_text_bytes: 432`.

**No policy was declared for the repeated anchor.** Establishing which of the 24 sentences is the intended governance statement is not something this execution may decide; §11 leaves it to the owner.

## 5. What changed in the assembled output

| Measure | Before (E05 run 2) | After (E06) | Note |
|---|---:|---:|---|
| Statements | 26 | 26 | unchanged |
| `current_truth` | 13 | **12** | `no-agent-send` is no longer current truth |
| `omissions` | 2 | **0** | the omission check can no longer run |
| `dispatch_text` | the line-417 sentence | `None` | no invented dispatch sentence |
| `blocked_sources` | 1 | 1 | the concerns file, unchanged |
| Contradictions | 3 | 3 | unchanged |
| `cited_owner_records` | 0 | 0 | this request carries no `oid_lookups` |

The two lost omissions are a consequence, not a regression to hide: the omission check compares stakeholder requirements against the anchored dispatch sentence, and that sentence can no longer be established. The check is now reported as not runnable rather than run against a historical line that may not be the intended one. Both stakeholder requirements are still in the request and still measurable the moment the owner declares a policy.

The three contradictions are unchanged: `raw-header-counts` against `pointer-entry-count`, `pointer-pause-19` against `gate-pause-set`, and `hack7-gate-open` against `portfolio-hack7-claim`.

## 6. Tests

All commands run from `scripts/`, Python 3.15.2 (main, Oct 25 2026, 16:57:51) [Clang 21.0.0 (clang-2100.3.34.2)]. No package was installed. Final run, 2026-12-24 02:08 IST, against the final code state:

| Command | Tests | Time | Result | Exit |
|---|---:|---:|---|---:|
| `python3 test_execution_06.py` | 23 | 0.109s | OK | 0 |
| `python3 test_execution_05.py` | 12 | 0.041s | OK | 0 |
| `python3 test_raw_census.py` | 13 | 20.541s | OK | 0 |
| `python3 test_context_assembly.py` | 14 | 0.001s | OK | 0 |
| `python3 test_execution_04.py` | 28 | 12.694s | OK | 0 |
| `python3 test_evidence_claims.py` | 11 | 0.001s | OK | 0 |

**101 tests, 0 failures, 0 errors.** `test_execution_06.py` also loads and executes the Execution 01/02 Context Assembly suite (14 tests) and the Execution 03 synthetic census suite (12 tests) inside its own run, so those regressions are executed rather than asserted by comment.

Coverage of the ordered cases:

| Ordered case | Test | Result |
|---|---|---|
| Unique anchor | `test_unique_anchor_resolves_without_a_policy` | OK |
| Repeated anchor, no explicit policy | `test_repeated_anchor_without_a_policy_is_ambiguous` | OK |
| Repeated anchor, explicit valid policy | `test_repeated_anchor_with_an_explicit_valid_policy` (first, last, index, line) | OK |
| Explicit policy selecting a nonexistent candidate | `test_policy_selecting_a_nonexistent_candidate_is_unresolved` (five misses) | OK |
| Missing anchor | `test_missing_anchor_is_not_found_and_invents_nothing` | OK |
| Anchor text changed | `test_anchor_text_changed_changes_the_candidate_set` | OK |
| Candidate movement after source rewrite | `test_candidate_lines_move_after_a_source_rewrite` | OK |
| Candidate provenance records all locations | `test_candidate_provenance_records_every_location`, `test_live_anchor_provenance_reaches_statements` | OK |
| No silent first-match fallback | `test_no_silent_first_match_fallback`, `test_live_repeated_anchor_is_not_silently_resolved` | OK |
| No source mutation | `test_live_request_does_not_mutate_sources` | OK |
| Existing regressions | `test_prior_execution_suites_still_pass`, plus the five suite runs above | OK |

Added beyond the ordered list, because the policy mechanism needed them: `test_explicit_policy_requires_a_reason`, `test_unknown_policy_is_refused`, `test_declared_policies_are_the_documented_set`, `test_span_is_clamped_to_the_end_of_the_source`, `test_selection_inside_a_protected_range_is_refused`, `test_live_protected_range_is_recorded_and_enforced`, `test_live_policy_cannot_pull_withheld_text`, `test_live_request_carries_no_invented_dispatch_text`, `test_live_pointer_behaviour_is_unchanged`.

**One test correction, disclosed.** The first full run of the new suite after the protected-range guard was added exited 1 with one failure in 23. The failure was in this session's own new assertion, not in the code: `test_live_policy_cannot_pull_withheld_text` probed candidate ordinal 7 and asserted it was line 720, but 720 is the 8th candidate and ordinal 7 is line 701. The assertion was corrected to ordinal 8. **No production code was changed to make a test pass.** The final run above is 23/23 with exit 0.

Not run: `execution_gate.py`, `test_acceptance_gates_g0_g10.py`, `audit_source_chain.py`, the remaining `l2_owner_index` scripts, South `run_gate.py`, medical verifiers, OCR, and any dispatch.

## 7. Fresh live artifacts

Emitted against the final code state, 2026-12-24 02:07 IST. New file names only; no pre-existing artifact was overwritten.

| Path | Bytes | SHA-256 |
|---|---:|---|
| `06_eval/context_assembly/live_request_e06.json` | 85,463 | `f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe` |
| `06_eval/raw_census/live_census_e06.json` | 8,970 | `ed7466b95ffc39dec7b57490c37036e01ecd9cd79d7b761b20d9b1c3afe09e4b` |
| `06_eval/raw_census/live_lookups_e06.json` | 12,196 | `47dd8bf1f293926921cecfada8cffa4c02230bd2a86f3a81017382f33d846df6` |
| `06_eval/raw_census/live_citation_sample_e06.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `06_eval/raw_census/live_temporal_coverage_e06.json` | 4,536 | `916c99aab2e2b3dba6e7b24b9e7495c57a958197055a518efb5d1438708557f5` |
| `06_eval/raw_census/live_provenance_e06.json` | 4,036 | `a0f1322f4befaa9a8e5ff7516d6933ae09f64086c826fd2d1ce3d9bef13fc83e` |

`06_eval/context_assembly/live_request_e06.json` carries 26 statements and the full anchor provenance. Execution 02's `live_sample.json` was not overwritten.

**Pointer and census semantics are unchanged, and the artifacts prove it.** All five census artifacts emitted by this execution are **byte-identical** to the ones Execution 05's second run emitted:

| Artifact | E05 run 2 | E06 | Identical |
|---|---|---|---|
| `live_census` | `ed7466b9…` | `ed7466b9…` | yes |
| `live_lookups` | `47dd8bf1…` | `47dd8bf1…` | yes |
| `live_citation_sample` | `5b14e7fc…` | `5b14e7fc…` | yes |
| `live_temporal_coverage` | `916c99aa…` | `916c99aa…` | yes |
| `live_provenance` | `a0f1322f…` | `a0f1322f…` | yes |

The pointer discovery, the census comparison, the temporal coverage and the citation layer produce the same bytes as before the change. Live pointer state is unchanged: `parse_status: parsed`, `line_number: 1055`, one candidate, no malformed candidates, and the claim still compares `DISAGREES` because the order's sentence is stale data, not because of any code change.

## 8. Protected-file integrity, before and after

A SHA-256 and byte size were taken for 47 paths before the first edit and again at 02:09 IST, after the final test run and after the artifact re-emit.

**46 unchanged. 1 changed. 0 removed. 7 created.**

The single changed file is the one this execution was ordered to change:

| Path | Before | After |
|---|---|---|
| `scripts/context_assembly.py` | 40,685 / `0d230f3fa2da945c7e464be888d39194354406d4c9a8f6945adec031402ac686` | 48,453 / `9628055b824651be1ad1727cee28b255d1ff7fcc52a0c5b6dcd79dd46e541f79` |

Every file the order protects is unchanged:

| Protected path | Bytes | State |
|---|---:|---|
| `raw.md` | 7,553,796 | unchanged |
| `raw_refined.md` | 334,535 | unchanged |
| `01_portfolio/L2_ACTIVE_ORDER.md` | 187,983 | unchanged |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | 6,576 | unchanged |
| `01_portfolio/portfolio_state.yaml` | 13,734 | unchanged |
| `01_portfolio/project_registry.yaml` | 14,564 | unchanged |
| `04_dispatch/TASK_CHECKPOINT_STORE.json` | 53,837 | unchanged |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | unchanged |
| `00_SOURCE_VAULT/00_INDEX.md` | 16,180 | unchanged |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | unchanged |
| `06_eval/context_assembly/live_sample.json` | 79,416 | unchanged |

The active order did not change during this execution: 187,983 bytes, `b90b9583…`, mtime 2026-12-24 01:19:12, measured before and after. No source was moved, copied, duplicated or rewritten. No archive copy was read. No medical file was opened. No claim line was appended. No Hack7 box was checked. No project repository was touched and no worker was dispatched.

## 9. Exact files created and modified

Modified:

| Path | Before | After |
|---|---|---|
| `scripts/context_assembly.py` | 40,685 / `0d230f3f…` | 48,453 / `9628055b824651be1ad1727cee28b255d1ff7fcc52a0c5b6dcd79dd46e541f79` |

Created:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `scripts/test_execution_06.py` | 19,936 | `76a7e7195d8c00bdbace9fc6aa49ee6bfa7821039e92fbc7ed127f5bf3002641` |
| `06_eval/context_assembly/live_request_e06.json` | 85,463 | `f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe` |
| `06_eval/raw_census/live_census_e06.json` | 8,970 | `ed7466b95ffc39dec7b57490c37036e01ecd9cd79d7b761b20d9b1c3afe09e4b` |
| `06_eval/raw_census/live_lookups_e06.json` | 12,196 | `47dd8bf1f293926921cecfada8cffa4c02230bd2a86f3a81017382f33d846df6` |
| `06_eval/raw_census/live_citation_sample_e06.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `06_eval/raw_census/live_temporal_coverage_e06.json` | 4,536 | `916c99aab2e2b3dba6e7b24b9e7495c57a958197055a518efb5d1438708557f5` |
| `06_eval/raw_census/live_provenance_e06.json` | 4,036 | `a0f1322f4befaa9a8e5ff7516d6933ae09f64086c826fd2d1ce3d9bef13fc83e` |
| `06_reports/2026-12-24_ULTIMATE_EVOLUTION_EXECUTION_06.md` | this file | measured after write; see the seal below |

Rollback, if the owner rejects this slice: delete the eight created files and restore `scripts/context_assembly.py` to 40,685 / `0d230f3f…`. No source file, governance file, claim line or protected file was changed, so nothing else needs reverting. The measured source files are unchanged either way.

## 10. New ambiguity, stale evidence and source-path issues found

1. **The repeated anchor is now an open ambiguity, not a resolved citation.** `no-agent-send` reports 24 candidates with no text. This is the intended fail-closed outcome and it is a real loss of evidence until the owner declares a policy: the statement left `current_truth`, and the two stakeholder-omission checks no longer run.
2. **Two of the 24 candidates fall inside the declared withheld range.** Lines 720 and 733 are inside 720–738. Only their line numbers are recorded; no text from those lines is emitted, and the withheld record's text stays `null`. `test_live_policy_cannot_pull_withheld_text` proves that a policy pointing at candidate 8 (line 720) yields `UNRESOLVED` with no text.
3. **The guard protects a coordinate that Execution 05 measured as stale.** `WITHHELD_ORDER_RANGE` is the historical range, and E05 recorded that it no longer verifiably points at the identity-field sections. The guard is therefore a floor against emitting text from that range, not a proof that the range still covers what it was written for. A unique anchor that legitimately lands inside it would resolve to `UNRESOLVED` rather than emit text — fail-closed, and a known trade-off.
4. **No new source-path issue.** The concerns file is still `BLOCKED` with no archive fallback, the 18 Dec night pack is still `EXPECTED_ABSENT`, and claim line 7 (`05_returns/zee/L1_THEME_B_RAMP_HOLD_2026-12-17.md`) still measures `ABSENT` with no copy in the control plane. Nothing about those changed.
5. **Stale evidence is unchanged, not fixed.** The pointer sentence still claims O-1052 / 2,168 / 7,305,892 bytes against a live O-1152 / 2,268 / 7,553,796, and the raw preamble still claims 2,148 entries. Both are reported as `DISAGREES` / `STALE`. Rewriting them is an edit to protected files, which this order forbids.

## 11. Remaining blockers and owner decisions

- **Which of the 24 `No agent sends` sentences is authoritative.** Until the owner declares a policy with a reason, the anchor stays `AMBIGUOUS`, the statement stays out of `current_truth`, and the omission check does not run. Declaring `first`, `last`, `index` or `line` with a reason is a one-line change at the `order_slice` call and needs no code beyond what is now implemented. This execution did not choose, because choosing is the owner's call, not an agent inference.
- **The concerns source.** Still absent at the ordered path, still `BLOCKED`, archive copy still unread. Restore it or map it in `00_SOURCE_VAULT/00_INDEX.md`; neither was done here.
- **The withheld range 720–738.** Still a stale coordinate. Drop it or have someone with clearance re-anchor it. Not repaired here, by design.
- **A/S fence convention.** 1,116 records still carry an embedded hash with no fenced body. Unchanged and not engineered around.
- **Claim line 7.** Still measures `ABSENT` against a path with no copy anywhere in the control plane. Not superseded, not corrected.
- **Authorization clause.** The active order has no clause that authorizes or prohibits bounded L2 control-plane slices. This execution rests on the owner's direct order. If the file should govern, the owner must add the clause.
- **Scope note.** The governing pack describes L2 as mentor and ecosystem monitor and says L2 must not run project execution or write project code. This slice is control-plane code in L2's own workspace under a direct owner order. It touched no project repository, ran no project worker and dispatched nothing.

## 12. Stop condition

This bounded slice is complete: the resolver is uniqueness-aware, every candidate location is recorded, ambiguity and unresolvable policies produce no text, protected ranges cannot be read through a policy, and the existing pointer, census, temporal and evidence-claim behaviour is unchanged and proven by byte-identical artifacts.

Execution 07 was not started. This report is returned for owner review.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.

Seal of the bytes above this line: 29118 bytes, SHA-256 `ed343de4c10013de22b40de633920719e31efdfa23aa4486d8442b33546665f6`.
