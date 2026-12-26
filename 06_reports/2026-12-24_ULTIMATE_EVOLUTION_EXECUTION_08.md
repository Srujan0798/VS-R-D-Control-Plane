# VS-RDCP Ultimate Evolution — Execution 08

Date: 2026-12-24. Component: schema-2 consumer compatibility and fail-closed integration at the Context Assembly boundary. Status: IMPLEMENTED and TESTED. Not INDEPENDENTLY_VERIFIED. Not ACCEPTED. Not RUNNING.

Execution 07 changed the Context Assembly output contract. Execution 08 audits every consumer of that output and closes the one place where a bundle whose checks never ran was still published as a clean result.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | `scripts/raw_census.py` now carries `build_citation_sample`, a fail-closed schema-2 consumer, and `main()` calls it. `scripts/test_execution_08.py` is new. No other code file was touched, and `scripts/context_assembly.py` was not modified. |
| TESTED | Eight suites were run from `scripts/` against the final code state: 144 unique test cases, 0 failures, 0 errors, all exit 0. |
| INDEPENDENTLY_VERIFIED | Not granted. Everything here was produced, run and read inside one session and one execution chain. No reviewer outside that chain has read the code, the tests or this report. |
| RUNNING | Nothing in this slice is a process. The consumer is a library function plus one-shot commands. |
| ACCEPTED | Not granted. A measurement is not owner acceptance, clinical acceptance or a release. |

## 0. Authorization basis

The active order is byte-identical to the one Executions 06 and 07 measured: 187,983 bytes, SHA-256 `b90b9583cf041a4a24e52d82b20cd19a501a0e9a50a50c67ffaa135ccb56b2de`, mtime 2026-12-24 01:19:12, 1,273 lines. The L2 clauses are unchanged: L52–53 §0d, L133–134, L171–173, L304 (superseded §0a), L392 and the L35–36 full-access grant.

The order prohibits **project** code, project-worker dispatch and project execution. It contains no clause authorizing bounded control-plane work and no clause prohibiting it. This execution rests on the owner's direct Execution 08 order in this session, read with the order's full-access grant and its project-scoped prohibition. The gap is recorded, not hidden.

## 1. What was audited and how

Searched for every reader of the module, of the emitted artifacts, and of the bundle's key names: `context_assembly`, `context-assembly`, `Context Assembly`, `live_request`, `live_sample`, `06_eval/context_assembly`, `06_eval`, `omissions`, `reductions`, `current_truth`, `check_summary`, `safe_for_acceptance`, `checks_are_not_acceptance`, `excluded_from_current_truth`, `citation_out`, `current_truth_ids`.

Scope of the content search: `scripts/`, `06_eval/`, `06_reports/`, `01_portfolio/`, `00_governance/`, `07_templates/`, `08_prompts/`, `09_hack7_adaptation/`, `02_memory/`, `00_SOURCE_VAULT/`, `04_dispatch/`, `05_returns/`, `.claude/`, `.agents/`, `.ecc/`, and the code files under `00_raw_collection/` and `_archive_2026-12-23/`.

Not content-searched, by design: the prose of `00_raw_collection/`, `07_training/`, `research_notes/`, `_originals_received_2026-12-03/` (also git-ignored) and `_archive_2026-12-23/`, because those directories may hold medical pages, OCR text, crops, masks or attachments. No medical file was opened. A name-level check shows `07_training` and `research_notes` contain no code files; the code files that do exist under `00_raw_collection/` and `_archive_2026-12-23/` were searched and contain no reference to the module, its artifacts or its keys.

Two apparent hits were false positives: `01_portfolio/CURRENT_LIVE_STATE.md`, `01_portfolio/L2_ACTIVE_ORDER.md`, `04_dispatch/delivery_log.jsonl`, `04_dispatch/outbox/L0-THEME-A-SPAN-NEXT-2026-12-18.md` and three `05_returns/zee/` files matched only because `check_summary` occurs inside `recheck_summary.json`, an unrelated Theme A artifact.

## 2. Consumer inventory and classification

| # | Consumer | Source location | Classification | Basis |
|---|---|---|---|---|
| 1 | Citation sample emitter (production) | `scripts/raw_census.py`, `main()` → `build_citation_sample` (L1126–L1318) | was **UNSAFE_FAIL_OPEN**, now fail-closed | Published `current_truth_ids` with no check state, no safe flag and no version gate. Fixed in §5. |
| 2 | Execution 01/02 suite | `scripts/test_context_assembly.py` | COMPATIBLE | 14/14. Asserts only on keys whose checks ran in its fixtures; a null would raise rather than read as zero. Never reads `checks`. |
| 3 | Execution 03 census suite | `scripts/test_raw_census.py` | COMPATIBLE | 13/13. Reads `cited_owner_records`, `current_truth` and citation provenance only. |
| 4 | Execution 04 suite | `scripts/test_execution_04.py` | COMPATIBLE | 28/28. Asserts `current_truth == []` and citation fields. |
| 5 | Execution 05 suite | `scripts/test_execution_05.py` | COMPATIBLE | 12/12. Reads `blocked_sources` and statement status. |
| 6 | Execution 06 suite | `scripts/test_execution_06.py` | COMPATIBLE | 23/23. Its one schema assertion was updated in Execution 07. |
| 7 | Execution 07 suite | `scripts/test_execution_07.py` | COMPATIBLE | 17/17. Schema-2 native; asserts `result["schema"]`. |
| 8 | Producer CLI | `scripts/context_assembly.py` `--out` | not a consumer | Writes the bundle; refuses any path outside `06_eval/context_assembly`. |
| 9 | Bundle artifacts on disk | `06_eval/context_assembly/live_request_e07.json`, `live_request_e06.json`, `live_sample.json` | **NOT_FOUND** (no code reader) | No script reads these paths. The only reference is the protected-path hash list in `raw_census.py`. |
| 10 | Citation artifacts on disk | `06_eval/raw_census/live_citation_sample*.json` | **NOT_FOUND** (no code reader) | Written by consumer 1; read by no code. |
| 11 | Schema-1 artifact | `06_eval/context_assembly/live_sample.json` (79,416 B, `62a2dd67…`) | UNRESOLVED | Measured: `schema = context-assembly-1`, no `checks`, `omissions` and `reductions` are lists. No code reads it; a human or a later session could. Not modified. |
| 12 | Execution reports | `06_reports/*` | COMPATIBLE (historical) | Executions 01–06 describe schema-1 behaviour. Historical records; not rewritten. |
| 13 | Workspace agent instructions | `.claude/skills/`, `.agents/skills/`, `.ecc/memory/` | **NOT_FOUND** | No reference to the module, the artifacts or the keys. |
| 14 | Governance, portfolio, templates, prompts | `00_governance/`, `01_portfolio/`, `07_templates/`, `08_prompts/` | **NOT_FOUND** | No reference beyond the `recheck_summary.json` false positives. |
| 15 | All other workspace code | `scripts/*` outside the assembly family, `00_raw_collection/**/*.py`, `_archive_2026-12-23/**/*.py` | **NOT_FOUND** (verified non-consumers) | None references the module, the emitted artifacts or the bundle keys. `scripts/evidence_claims.py` is a producer-side dependency that reads the claim log, not a bundle reader. |
| 16 | External readers | other sessions, L0 project leads, the dispatch pipeline, humans | UNRESOLVED | Not discoverable from this isolated clone. No cross-session contact is authorized in this order, and none was attempted. |

No consumer fell into NOT_EXECUTED: every consumer found inside this workspace was executed. The consumers that could not be executed are external, and are therefore UNRESOLVED rather than NOT_EXECUTED. `scripts/test_evidence_claims.py` appears in the regression run in §7 but is not a bundle consumer: it neither imports the module nor reads any bundle key.

## 3. Schema and version assumptions found

1. **The production consumer assumed nothing about the version and published a bare result.** `raw_census.main()` called `assemble()` and read `cited_owner_records` and `current_truth` directly. It never read `citation["schema"]`, never read `checks` or `check_summary`, and never read `safe_for_acceptance`. A schema-1 bundle and a schema-2 bundle would have produced the same artifact shape, so a version change was silently absorbed.
2. **It dropped the accounting Execution 07 added.** `excluded_from_current_truth`, the per-check evidence and reasons, the null `omissions` and the null `reductions` were all discarded.
3. **It published current truth without validating it.** `current_truth_ids` was a straight projection of `citation["current_truth"]`. Nothing on the consumer side checked status, text, provenance or the `not_current_truth` flag.
4. **The test consumers assume arrays only where their fixtures supply evidence.** `test_context_assembly.py` asserts `len(result["reductions"]) == 1` and `result["omissions"][0]["omitted"]`. Those fixtures supply `candidate_text`, `dispatch_text` and `stakeholder_requirements`, so the checks run and the lists exist. The assumption is fixture-dependent, not structural: a null would raise `TypeError`, which is a crash rather than a false clean result, so this is a latent break and not a fail-open.
5. **No test consumer reads `checks`.** The Execution 01–06 suites predate check states. That is missing coverage, not a defect; Execution 08 adds it at the consumer boundary.

## 4. Compatibility and fail-open risks

The one real fail-open risk was measured, not argued. On the live citation path the bundle reports:

| Check | State | Result count |
|---|---|---|
| `source-path-integrity` | NOT_RUN | `null` |
| `anchored-evidence-currency` | NOT_RUN | `null` |
| `stakeholder-omission` | NOT_RUN | `null` |
| `instruction-reduction` | NOT_RUN | `null` |
| `contradiction-detection` | PASS | 0 |
| `evidence-claim-measurement` | NOT_RUN | `null` |
| `current-truth-promotion` | PASS | 0 |

`check_summary` is `total 7, pass 2, not_run 5, safe_for_acceptance false`, and `omissions` and `reductions` are both `null`.

The artifact that consumer published from exactly that bundle, `06_eval/raw_census/live_citation_sample_e07.json` (7,118 bytes, `5b14e7fc…`), carried six keys: `schema` (`raw-oid-citation-sample-1`), `fixture`, `body_included`, `measurement_is_not_acceptance`, `current_truth_ids` (`[]`) and `cited_owner_records` (5 rows). It carried no checks, no summary, no safe flag, no exclusion accounting and no record of which bundle version produced it.

So a reader of that artifact saw an empty current-truth list and five clean-looking citation rows, with no way to learn that five of seven checks never ran and that the bundle was not safe for acceptance. That is precisely the conversion this order forbids: unavailable evidence presented as a clean result. `measurement_is_not_acceptance: true` was present but insufficient, because it says nothing about whether the checks ran.

## 5. What was implemented

Only the consumer changed. `scripts/context_assembly.py` was not modified, and no producer behaviour was altered.

`build_citation_sample(citation, *, fixture="LIVE")` in `scripts/raw_census.py` now refuses rather than reinterprets:

| Guard | Behaviour |
|---|---|
| Version gate | Refuses any bundle whose `schema` is not `context-assembly-2`, and any bundle with no `schema`. A schema-1 input is rejected, never silently reinterpreted. |
| Acceptance flag | Refuses a bundle that does not state `checks_are_not_acceptance: true`. |
| Checks present | Refuses a bundle with no `checks`, an empty `checks` list, or a check row that is not an object. |
| Check shape | Every row must carry `check_id`, a non-empty `purpose`, a state inside `CHECK_STATES`, and a list `evidence`. |
| Count discipline | A check that reached a verdict must report an integer `result_count`; a check without a verdict must not report one. A zero can never stand in for "did not run". |
| Per-check safety | `safe_for_acceptance` must equal `state == "PASS"`. |
| Summary agreement | `check_summary` counts must match the checks exactly, and `safe_for_acceptance` must equal "every check passed". A FAIL check therefore cannot be promoted to acceptance, and a consumer cannot raise the flag. |
| Required keys | `omissions`, `reductions`, `excluded_from_current_truth`, `current_truth` and `cited_owner_records` must be present; `omissions` and `reductions` must be null or a list. |
| Promotion guard | Refuses to publish a current-truth row that is BLOCKED, AMBIGUOUS or UNRESOLVED, that is flagged `not_current_truth`, that has no text, that has no `statement_id`, or whose provenance is missing. |
| Accounting consistency | Refuses a bundle in which one statement is both current truth and excluded. |
| Citation evidence | Every cited row must keep its `oid_citation`; a row carrying a record body is still refused. |

The published artifact is versioned `raw-oid-citation-sample-2` and adds `source_bundle_schema`, `checks_are_not_acceptance`, `safe_for_acceptance`, `check_summary`, `checks` (with purpose, state, result count, items checked, evidence, reason and per-check safety), `omissions`, `reductions` and `excluded_from_current_truth`. States, counts, evidence, reasons and nulls are copied through unchanged; the consumer never converts a state it did not receive and never raises `safe_for_acceptance`.

**Migration.** `raw-oid-citation-sample-1` → `raw-oid-citation-sample-2` is additive except for the schema string. A reader of the old shape must read `checks` for the state and must treat `omissions` and `reductions` as possibly null. The pre-change artifact is preserved on disk, not overwritten.

**Disclosed interaction.** Because `omissions` and `reductions` are now published verbatim, a future bundle whose dispatch text or candidate text exceeds 300 characters or contains a withheld marker will make the census CLI refuse to write the artifact through `assert_public`. That is fail-closed, and it is a behaviour change for the writer.

## 6. Before and after

| Measure | Before | After |
|---|---|---|
| Citation artifact schema | `raw-oid-citation-sample-1` | `raw-oid-citation-sample-2` |
| Citation artifact keys | 6 | 14 |
| Citation artifact bytes | 7,118 | 10,788 |
| Source bundle version recorded | no | `context-assembly-2` |
| `safe_for_acceptance` published | absent | `false` |
| Check states published | absent | 7 rows, 5 of them NOT_RUN with null counts |
| `omissions` / `reductions` | dropped | published verbatim, both `null` |
| Exclusion accounting | dropped | 5 rows, each with a reason |
| Current truth validated before publication | no | yes |
| Schema-1 input | silently reinterpreted | refused |
| Live `current_truth_ids` | `[]` | `[]`, now with the state that explains it |

The live census and lookup artifacts are byte-identical to Execution 07's, which proves the change is confined to the citation path: `live_census_e08.json` equals `live_census_e07.json` (`ed7466b9…`) and `live_lookups_e08.json` equals `live_lookups_e07.json` (`47dd8bf1…`).

## 7. Tests

All commands run from `scripts/`, Python 3.15.2, no package installed. Final run, 2026-12-24 between 10:44 and 10:47 IST, after all writes.

| Command | Tests | Time | Result | Exit |
|---|---:|---:|---|---:|
| `python3 test_execution_08.py` | 26 | 74.267s | OK | 0 |
| `python3 test_execution_07.py` | 17 | 0.065s | OK | 0 |
| `python3 test_execution_06.py` | 23 | 0.103s | OK | 0 |
| `python3 test_execution_05.py` | 12 | 0.039s | OK | 0 |
| `python3 test_raw_census.py` | 13 | 20.624s | OK | 0 |
| `python3 test_context_assembly.py` | 14 | 0.001s | OK | 0 |
| `python3 test_execution_04.py` | 28 | 12.556s | OK | 0 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 |

**0 failures, 0 errors.**

**Executions versus unique cases.** The eight suites contain **144 unique test cases**. The table above is 144 standalone executions. Four suites also re-execute older suites inside their own runs, so the total number of test executions is larger than the number of unique cases: `test_execution_04.py` runs the Execution 01/02 Context Assembly suite (14), and `test_execution_05.py`, `test_execution_06.py`, `test_execution_07.py` and `test_execution_08.py` each run the Execution 01/02 suite (14) and the Execution 03 synthetic census suite (12), which is 26 per suite. That is 118 nested executions, so **262 executions of 144 unique cases**. The nested counts are the values those suites assert (`assertEqual(_run(...), 14)` and `12`), and those assertions passed.

Coverage of the ordered cases:

| Ordered case | Test | Result |
|---|---|---|
| Schema 2 bundle with `omissions: null` | `test_schema_2_null_omissions_is_published_as_null` | OK |
| Schema 2 bundle with `reductions: null` | `test_schema_2_null_reductions_is_published_as_null` | OK |
| NOT_RUN, BLOCKED, UNRESOLVED cannot become a zero-finding PASS | `test_not_run_blocked_and_unresolved_states_are_never_converted`, `test_no_check_is_published_as_pass_unless_the_bundle_says_pass`, `test_count_discipline_is_enforced_at_the_consumer` | OK |
| A FAIL check cannot be promoted to acceptance | `test_fail_check_cannot_be_promoted_to_acceptance` | OK |
| `safe_for_acceptance: false` cannot be overridden | `test_safe_for_acceptance_false_is_published_and_cannot_be_overridden` | OK |
| Missing `checks` or malformed schema is rejected | `test_bundle_without_checks_is_refused`, `test_malformed_check_row_is_refused`, `test_missing_schema_2_key_is_refused`, `test_checks_are_not_acceptance_must_be_true` | OK |
| Evidence references and reasons survive | `test_evidence_and_reasons_survive_the_consumer`, `test_exclusion_accounting_survives_the_consumer` | OK |
| Schema-1 input is rejected, not reinterpreted | `test_schema_1_bundle_is_refused_not_reinterpreted` | OK |
| No promotion without validating status and provenance | `test_unsafe_current_truth_row_is_refused`, `test_statement_cannot_be_both_current_and_excluded`, `test_current_truth_is_published_when_the_bundle_is_consistent` | OK |
| Execution 01–07 regressions intact | the seven other suite runs above, plus `test_prior_execution_suites_still_pass` | OK |
| No protected-source mutation | `test_live_build_does_not_mutate_sources` | OK |
| Live consumer is fail-closed and still public-safe | `test_live_citation_sample_is_fail_closed`, `test_live_citation_sample_passes_the_public_guard` | OK |

**Disclosure.** The new suite passed 26/26 on its first run. One correction was made before that run, to this session's own test and not to production code: the consumer does not publish a `text` key on cited rows, so the assertion was changed from reading `row["text"]` to asserting the key is absent. **No production code was changed to make a test pass.**

Not run: `execution_gate.py`, `test_acceptance_gates_g0_g10.py`, `audit_source_chain.py`, the remaining `l2_owner_index` scripts, South `run_gate.py`, medical verifiers, OCR, and any dispatch.

## 8. Exact files changed and created

Modified:

| Path | Before | After |
|---|---|---|
| `scripts/raw_census.py` | 44,252 / `60a0cf4d191d01ef98bad8b81839df2b5b97d30e9fc0461b95097806c4ea2202` (1,174 lines) | 52,352 / `b2d4719ecad9a17bfedeab7edc7894444a7629bb874dfd7fdcc0915cf75d799b` (1,338 lines) |

Created:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `scripts/test_execution_08.py` | 20,990 | `9a0b130df8a27ca716f7d70f0fbc8a22c1ae26e91d65b3023cd5667cf7208d5c` |
| `06_eval/raw_census/live_census_e08.json` | 8,970 | `ed7466b95ffc39dec7b57490c37036e01ecd9cd79d7b761b20d9b1c3afe09e4b` |
| `06_eval/raw_census/live_lookups_e08.json` | 12,196 | `47dd8bf1f293926921cecfada8cffa4c02230bd2a86f3a81017382f33d846df6` |
| `06_eval/raw_census/live_citation_sample_e08.json` | 10,788 | `2de62fda6642fa7f997ad6f44ebed870668cc9931a42d8f9d8854eca55b9e7a2` |
| `06_reports/2026-12-24_ULTIMATE_EVOLUTION_EXECUTION_08.md` | this file | measured after write; see the seal below |

Rollback, if the owner rejects this slice: delete the five created files and restore `scripts/raw_census.py` to 44,252 / `60a0cf4d…`. The pre-change citation artifact stays on disk either way, so nothing else needs reverting.

## 9. Protected-file integrity

A SHA-256 and byte size were taken for **195 paths** at 10:41:41 IST, before the first edit, and again at 10:46:29 IST, after the artifact emit. The set covers `scripts/`, `06_eval/`, `06_reports/`, `01_portfolio/`, `00_governance/`, `raw.md`, `raw_refined.md`, `04_dispatch/TASK_CHECKPOINT_STORE.json`, `00_SOURCE_VAULT/00_INDEX.md` and `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md`.

**194 unchanged. 1 changed. 0 removed. 4 created.** The single changed path is `scripts/raw_census.py`, the intended change.

Every file this order protects is unchanged, including `raw.md` (7,553,796 / `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595`), `raw_refined.md` (334,535 / `a472d8c1dee790f2afa5089da2acf2c7836f913449ab4ddcd6fbc405f52bb482`), the active order (187,983 / `b90b9583…`, mtime 01:19:12), the owner register, portfolio state, project registry, checkpoint store, claim log, source-vault index and the Hack7 acceptance gate. The Execution 07 report is unchanged at 27,816 bytes / `3fd561d2…`.

No source was moved, copied, duplicated or rewritten. No archive copy was read. No medical file was opened. No claim line was appended. No Hack7 box was checked. No project repository was touched, no worker was dispatched and no session was contacted.

`scripts/` is not git-tracked, so there is no byte-level diff proof for the code change. Integrity is proven by SHA-256 before and after only.

## 10. Remaining blockers and owner decisions

- **External consumers are UNRESOLVED.** Other sessions, L0 project leads, the dispatch pipeline and human readers of the artifacts cannot be enumerated from this clone, and no cross-session contact is authorized. If the owner wants that surface closed, it needs an explicit instruction to notify those sessions.
- **A schema-1 bundle remains on disk.** `06_eval/context_assembly/live_sample.json` is `context-assembly-1` with no `checks` and list-valued `omissions` and `reductions`. No code reads it. It was not modified, because it is an Execution 02 artifact and a protected-path entry.
- **The pre-change citation artifact remains on disk.** `live_citation_sample_e07.json` is the old six-key shape. It was preserved, not overwritten. A reader must prefer `live_citation_sample_e08.json`.
- **Version policy is reject, not upgrade.** The consumer refuses anything that is not `context-assembly-2`. A future schema 3 will fail closed here until the consumer is updated. Whether to add a version-routing path is an owner decision.
- **Writer behaviour changed.** Publishing `omissions` and `reductions` verbatim means a future bundle carrying long or withheld-marker dispatch text will make the census CLI refuse to write the artifact. That is fail-closed and disclosed, not silent.
- **The 24 `No agent sends` candidates** remain unselected, as ordered. The concerns source remains absent and `BLOCKED`. The withheld range 720–738, the A/S fence convention and claim line 7 were not touched.
- **Authorization clause.** The active order still has no clause authorizing or prohibiting bounded L2 control-plane slices. This execution rests on the owner's direct order.

## 11. Stop condition

This bounded slice is complete: every consumer of Context Assembly output in this workspace was inventoried and classified, the one consumer that converted unavailable evidence into a clean result now refuses rather than reinterprets, the producer was not modified, and the citation path's census and lookup outputs are byte-identical to Execution 07.

Execution 09 was not started. This report is returned for owner review.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.
Seal of the bytes above this line: 23449 bytes, SHA-256 `cbe65c26a2e56bec415951a01fb4ba5762c09f0fdb1861f6b1323d4c211bf295`.
