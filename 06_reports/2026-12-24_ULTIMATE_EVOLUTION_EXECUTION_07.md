# VS-RDCP Ultimate Evolution — Execution 07

Date: 2026-12-24. Component: check-state reporting, blocked-evidence handling and acceptance-state integrity in Context Assembly. Status: IMPLEMENTED and TESTED. Not INDEPENDENTLY_VERIFIED. Not ACCEPTED. Not RUNNING.

Execution 06 made `no-agent-send` ambiguous, which stopped the two stakeholder omission checks. The output still reported `omissions: 0`, which reads as a clean result. This execution audits the whole status path and makes every check state explicit, so a consumer cannot mistake a check that passed, a check that found nothing, a check that did not run, and a check blocked by missing or ambiguous evidence.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | `scripts/context_assembly.py` carries the seven check reports, the count guard, the textless-evidence rule, the unevaluated-pair capture and the exclusion accounting. `scripts/test_execution_07.py` is new. `scripts/test_execution_06.py` was updated for the schema change. No other code file was touched. |
| TESTED | Seven suites were run from `scripts/` against the final code state: 118 tests, 0 failures, 0 errors, all exit 0. |
| INDEPENDENTLY_VERIFIED | Not granted. Everything here was produced, run and read inside one session and one execution chain. No reviewer outside that chain has read the code, the tests or this report. |
| RUNNING | Nothing in this slice is a process. The assembly and the census are libraries plus one-shot commands. |
| ACCEPTED | Not granted. A measurement is not owner acceptance, clinical acceptance or a release. |

## 0. Authorization basis

The active order is byte-identical to the one Execution 06 measured: 187,983 bytes, SHA-256 `b90b9583cf041a4a24e52d82b20cd19a501a0e9a50a50c67ffaa135ccb56b2de`, mtime 2026-12-24 01:19:12. The clauses that govern L2 are unchanged:

| Order location | Text |
|---|---|
| L52–53, §0d (newest, governs) | `**L2 = explain and orchestrate the ecosystem. L2 does not dispatch project workers, does not route models, does not write project code.**` |
| L133–134 | `L2 = mentor + ecosystem monitor only — no project code, no project-worker dispatch.` |
| L171–173 | `**Do not** dispatch project workers, do not run project execution, do not write project code.` |
| L304, §0a | `L2's job = (a) train Srujan ... + (b) monitor L1s in parallel. Nothing else. L2 does not write project code.` — §0a is marked `SUPERSEDED — 21 Dec 2026 ~21:00 IST (history only, do not execute)` |
| L392 | `L2 does not write project code, run the extractor, or rerun a failed method.` |
| L35–36 | `**Owner silence is binding.** Full access granted, no owner questions. L2 contacts the owner only when something is directly sellable / revenue-ready or a lakhs-crores contract is actionable.` |

The order prohibits **project** code, project-worker dispatch and project execution. It contains no clause authorizing bounded control-plane work in this control plane and no clause prohibiting it. **This execution rests on the owner's direct Execution 07 order in this session**, read with the order's full-access grant and its project-scoped prohibition. The gap is recorded, not hidden: if the owner wants the active order file to govern these slices, the file needs an explicit clause, and this session must not edit it.

## 1. Fresh baseline

Measured 2026-12-24 between 02:15 and 02:16 IST, before any edit.

| Path | Bytes | SHA-256 | Reading |
|---|---:|---|---|
| `raw.md` | 7,553,796 | `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595` | Read-only source. Unchanged. |
| `raw_refined.md` | 334,535 | `a472d8c1dee790f2afa5089da2acf2c7836f913449ab4ddcd6fbc405f52bb482` | Hashed only. Synthesis. Body not opened. |
| `01_portfolio/L2_ACTIVE_ORDER.md` | 187,983 | `b90b9583cf041a4a24e52d82b20cd19a501a0e9a50a50c67ffaa135ccb56b2de` | 1,273 lines. Unchanged. |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | 6,576 | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` | Unchanged. |
| `01_portfolio/portfolio_state.yaml` | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | Unchanged. |
| `01_portfolio/project_registry.yaml` | 14,564 | `687c341e980db99c9ac416195a2537afffa04c6bbcd306aa6fb39d7fad1a7720` | Unchanged. |
| `04_dispatch/TASK_CHECKPOINT_STORE.json` | 53,837 | `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3` | Hashed only. Contents not loaded. |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | Eight lines. Not appended, not rewritten. |
| `00_SOURCE_VAULT/00_INDEX.md` | 16,180 | `5f2b13282c75e58dd1d8cb8c83bfab7e63b6074a28711d6799f1fed7176c5ea8` | The only relocation authority. Unchanged. |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00_GOVERNING_FINAL_OPERATING_CONTRACT.md` | 8,891 | `3d13ea9ad1824ef6458d8ac9878af25b0fbf411977d61162ad2a95846d1dac7b` | Read in full. Unchanged. |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` | 9,062 | `269b90fe6f577edfe2d41afd49519c6d9f5fafa32837b214f96cea40759ac508` | Read in full. Unchanged. |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | Unchanged. No box checked. |
| `scripts/context_assembly.py` | 48,453 | `9628055b824651be1ad1727cee28b255d1ff7fcc52a0c5b6dcd79dd46e541f79` | **Changed by this execution.** |
| `scripts/raw_census.py` | 44,252 | `60a0cf4d191d01ef98bad8b81839df2b5b97d30e9fc0461b95097806c4ea2202` | Unchanged. |
| `scripts/evidence_claims.py` | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` | Unchanged. |
| `scripts/execution_gate.py` | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | Not edited, not run. |
| `scripts/l2_owner_index/parse_raw.py` | 4,236 | `06104b3c088dcbbe6b92d31998d3d93fc60f85c23b318d672bf7b29f6d587307` | Hashed, not opened. |
| `scripts/test_context_assembly.py` | 15,798 | `521f71131715a235a1bbda0cc9c87db946f249f0c5c6d311ce3b44fed436865b` | Executed. Unchanged. |
| `scripts/test_raw_census.py` | 18,323 | `e75c767181741dab52982f3eb2b9ad2a7f7454adf94eb22b8ba3d99b7befdb01` | Executed. Unchanged. |
| `scripts/test_execution_04.py` | 21,268 | `41e8f4fdd6f171b7a732d7f91978bc3478d48607b4a4f564a2b7001d1dc441a6` | Executed. Unchanged. |
| `scripts/test_execution_05.py` | 10,047 | `f297d98f2387fc5a6875f0bcb2ca61b8ba49b4b2a4490ec90341fd3565346653` | Executed. Unchanged. |
| `scripts/test_execution_06.py` | 19,936 | `76a7e7195d8c00bdbace9fc6aa49ee6bfa7821039e92fbc7ed127f5bf3002641` | **Changed by this execution** — one assertion updated for the schema change. |
| `scripts/test_evidence_claims.py` | 6,574 | `e927a26a01793fe208aac2bef76869e51fd53ddfe8ded97adf60c631b7e90238` | Executed. Unchanged. |
| `06_reports/2026-12-18_ULTIMATE_EVOLUTION_EXECUTION_01.md` | 32,466 | `7b1b476bc11a3a12082cd7e15839708b8e1c3a32c58e087af7e14baecf745130` | Unchanged. |
| `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_02.md` | 21,816 | `39500574934cd39e4116ba4e9fd6da39b7d73097b8bc2f23be6d72b829060f94` | Unchanged. |
| `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_03.md` | 22,358 | `e3b68f80418545068cd313067f7b172988553de07be52fa0505aa2e57bdfe2df` | Unchanged. |
| `06_reports/2026-12-21_ULTIMATE_EVOLUTION_EXECUTION_04.md` | 37,627 | `33da2dd9da0d710de228b9cd419984cab272eadb1c5a999267f03a9a19406ca3` | Unchanged. |
| `06_reports/2026-12-23_ULTIMATE_EVOLUTION_EXECUTION_05.md` | 35,989 | `8e4092d7b06dca24320a1fa1eba8f9a936b707d462ece1a03190dc741df53589` | Unchanged. |
| `06_reports/2026-12-23_ULTIMATE_EVOLUTION_EXECUTION_05_RUN1_SUPERSEDED_2026-12-24.md` | 25,255 | `ffeb95200769b89b225ac4eb26ac14ec5e9d177b7959ef22fd9c6ee6702a98c9` | Unchanged. |
| `06_reports/2026-12-24_ULTIMATE_EVOLUTION_EXECUTION_06.md` | 29,242 | `9a111148927a613f14609dec1fd106f043164d89e075346d9cfcdff02c67327e` | Unchanged. |
| `06_eval/context_assembly/live_sample.json` | 79,416 | `62a2dd67f7c275431cf1f3d32b5f289ddf280ca223eac9d528736bd8a43890f2` | Execution 02 live sample. Not overwritten. |
| `06_eval/context_assembly/live_request_e06.json` | 85,463 | `f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe` | Execution 06 artifact. Not overwritten. |

The 55-path baseline is stored for the integrity proof in §9. It includes all eighteen pre-existing `06_eval/raw_census/*.json` artifacts.

## 2. Preflight: what was read

Read in full in this session and re-verified by hash in this run, so the bytes read are the bytes now: the active order (all 1,273 lines, ten overlapping passes), Execution 01 (370 lines), Execution 02 (261), Execution 03 (226), Execution 04 (363), both Execution 05 reports (267 and 325), Execution 06 (301), `scripts/raw_census.py` (1,174), `scripts/evidence_claims.py` (295), `scripts/test_execution_05.py` (222), `scripts/test_execution_06.py` (428), `00_SOURCE_VAULT/00_INDEX.md` (163), the governing contract and the 00A owner directive/restart delta.

Read in this run, in full or in the audited regions: `scripts/context_assembly.py` (statement construction, status selection, relevance, contradiction pairing, reduction and omission checks, claim findings, the result builder), the active order's L2 role clauses, and `scripts/test_execution_07.py`.

Executed but not read in full: `scripts/test_context_assembly.py`, `scripts/test_raw_census.py`, `scripts/test_execution_04.py`, `scripts/test_evidence_claims.py`.

Hashed and not opened: `raw_refined.md`, `04_dispatch/TASK_CHECKPOINT_STORE.json`, `01_portfolio/portfolio_state.yaml`, `01_portfolio/project_registry.yaml`, `scripts/execution_gate.py`, `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md`, `06_eval/evidence_claims/claims.jsonl`, `scripts/l2_owner_index/parse_raw.py`, `06_eval/context_assembly/live_sample.json`.

Medical pages, crops, masks, OCR text and prescription attachments were not opened. No A or S record body was read into any output. The withheld order range was not read.

## 3. Status-propagation audit findings

The audited path is: source resolution → record relevance → statement construction → status selection → contradiction pairing → reduction check → omission check → claim measurement → bucket construction → current-truth selection → output.

1. **Omission check reported a misleading zero.** `omissions` was initialised to `[]` and only filled when `dispatch_text` was a string. With the Execution 06 ambiguity, two stakeholder requirements went unchecked and the output said `omissions: 0`. A second instance of the same class: with `dispatch_text` present but no `stakeholder_requirements`, the list was also `[]`. **Confirmed and fixed.**
2. **Reduction check had the same shape.** `reductions` was `[]` when no `candidate_text` was supplied, which reads as "no reduction found". Live the candidate text is present, so this was latent. **Fixed.**
3. **Contradiction pairs could be dropped silently.** A pair whose declaring record was not visible was filtered out of `contradictions` with no trace, and a pair whose side carried no text was still reported as `CONTRADICTED` even though it could not be shown. Pairs whose counter-record was absent from the request were correctly marked `UNKNOWN`. **Fixed: dropped and unshowable pairs now land in `contradictions_unevaluated`.**
4. **Current-truth selection had no accounting.** `current_truth` was a filtered list; live, 14 statements were excluded with no stated reason anywhere in the output. **Fixed: `excluded_from_current_truth` carries the statement id, the status and a reason.**
5. **A textless statement could be promoted into current truth.** `_status_for` returned `CURRENT` for any record with no status hint, a non-missing provenance and no contradiction, including a citation-only record with no text. Live, `raw-file-citation` (text `None`, citation only) sat in `current_truth`. The module's own docstring says existence of a record does not put it in current truth, and the order forbids inferring current truth from file presence. **Confirmed and fixed: a statement with no text is `CITED` and never current truth.**
6. **`NOT_CURRENT` did not contain `BLOCKED`.** A record carrying `status_hint: BLOCKED` would have been computed as current truth. **Fixed.**
7. **`existence_is_not_current_truth` never affected `not_current_truth`.** O-ID citations were safe only because their status hint (`CITED`) happened to be in `NOT_CURRENT`. **Recorded; the new promotion check now guards the property instead of relying on the hint.**
8. **Claim findings bypass statement construction.** `_claim_findings` appends statements directly, so the textless rule does not apply to them. Every claim row carries text, verified live; the promotion check covers the gap.
9. **No check reported whether it ran.** A consumer had lists and counts only. There was no way to distinguish "checked and clean" from "never checked", "blocked" or "unresolved". **Fixed: seven checks with explicit states.**

## 4. What was implemented

**Check states.** `CHECK_STATES` is a closed set: `PASS`, `FAIL`, `NOT_RUN`, `BLOCKED`, `UNRESOLVED`.

| State | Meaning |
|---|---|
| `PASS` | the check executed and found no findings |
| `FAIL` | the check executed and found at least one finding |
| `NOT_RUN` | the check did not execute: its evidence was absent, ambiguous, or there was nothing to examine |
| `BLOCKED` | the check could not execute because a required source is blocked or a protected range refused to emit text |
| `UNRESOLVED` | the check executed against evidence that is stale, unresolved or unevaluable, so no verdict is established |

**Count discipline, enforced in code.** `_check` raises `AssemblyError` if a check that reached a verdict has no `result_count`, and raises if a check without a verdict reports one. A zero can therefore never stand in for "did not run". `safe_for_acceptance` is true only for `PASS`. The bundle carries `checks_are_not_acceptance: true`.

**Seven checks**, each with `check_id`, `purpose`, `state`, `result_count`, `items_checked`, `evidence`, `reason` and `safe_for_acceptance`: `source-path-integrity`, `anchored-evidence-currency`, `stakeholder-omission`, `instruction-reduction`, `contradiction-detection`, `evidence-claim-measurement`, `current-truth-promotion`.

**Evidence integrity.** `contradictions_unevaluated` records every declared pair that could not be evaluated, with the reason. `excluded_from_current_truth` records every excluded statement with its status and a reason from `EXCLUSION_REASONS`. The omission check now consumes `dispatch_anchor`, so it can say why it did not run: ambiguous anchor, protected range, or a policy that selected no candidate.

**Schema migration, `context-assembly-1` → `context-assembly-2`.** Additive keys: `checks`, `check_summary`, `checks_are_not_acceptance`, `contradictions_unevaluated`, `excluded_from_current_truth`. Breaking changes, both required by this order: `omissions` and `reductions` are `null` when their check did not run, and a textless citation no longer appears in `current_truth`. A consumer of schema 1 must handle `null` and must read `checks` for the state.

**Not done, by order.** No anchor policy was selected for the 24 `No agent sends` candidates. The concerns source was not restored. The withheld range, the A/S fence convention and the missing claim-log entry were not touched.

## 5. Before and after, live

| Measure | Before (Execution 06) | After (Execution 07) |
|---|---|---|
| `schema` | `context-assembly-1` | `context-assembly-2` |
| `omissions` | `[]` — two requirements unchecked | `null`, with `stakeholder-omission` = `NOT_RUN` |
| `reductions` | 1 entry | 1 entry, unchanged |
| `contradictions` | 3 | 3, unchanged |
| `contradictions_unevaluated` | absent | `[]` |
| `current_truth` | 12 | **11** |
| `excluded_from_current_truth` | absent | 15 entries, each with a reason |
| `checks` / `check_summary` | absent | 7 checks, summary below |
| `raw-file-citation` | `CURRENT`, inside current truth, text `None` | `CITED`, excluded with a reason |
| `BLOCKED` in `NOT_CURRENT` | no | yes |

## 6. Live Context Assembly sample

Measured 2026-12-24 02:23 IST against the current active order.

| Check | State | Result count | Items checked | Evidence rows | Reason |
|---|---|---:|---:|---:|---|
| `source-path-integrity` | **BLOCKED** | `null` | 8 | 1 | 1 ordered source(s) could not be resolved |
| `anchored-evidence-currency` | **UNRESOLVED** | `null` | 6 | 2 | anchored evidence is stale, unresolved or ambiguous, so a downstream verdict is not established |
| `stakeholder-omission` | **NOT_RUN** | `null` | `null` | 1 | dispatch evidence is unavailable: unresolved_ambiguous; 24 candidate line(s) recorded |
| `instruction-reduction` | PASS | 0 | 1 | 1 | — |
| `contradiction-detection` | FAIL | 3 | 3 | 3 | declared pairs disagree |
| `evidence-claim-measurement` | FAIL | 4 | 8 | 8 | at least one stored claim no longer matches the live file |
| `current-truth-promotion` | PASS | 0 | 26 | 0 | — |

`check_summary`: total 7, pass 2, fail 2, not_run 1, blocked 1, unresolved 1, `safe_for_acceptance: false`.

Bundle: 26 statements, 11 in `current_truth`, 15 in `excluded_from_current_truth`, `omissions: null`, `reductions` 1 entry, 3 contradictions, 0 unevaluated pairs, 1 blocked source (the concerns file). No statement in current truth is blocked, ambiguous, unresolved, textless or backed by a missing source, and the promotion check confirms it with 0 violations over 26 statements.

## 7. Tests

All commands run from `scripts/`, Python 3.15.2 (main, Oct 25 2026, 16:57:51) [Clang 21.0.0 (clang-2100.3.34.2)]. No package was installed. Final run, 2026-12-24 02:24 IST, after all writes:

| Command | Tests | Time | Result | Exit |
|---|---:|---:|---|---:|
| `python3 test_execution_07.py` | 17 | 0.070s | OK | 0 |
| `python3 test_execution_06.py` | 23 | 0.104s | OK | 0 |
| `python3 test_execution_05.py` | 12 | 0.040s | OK | 0 |
| `python3 test_raw_census.py` | 13 | 20.006s | OK | 0 |
| `python3 test_context_assembly.py` | 14 | 0.001s | OK | 0 |
| `python3 test_execution_04.py` | 28 | 12.238s | OK | 0 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 |

**118 tests, 0 failures, 0 errors.** `test_execution_07.py` also loads and executes the Execution 01/02 Context Assembly suite (14 tests) and the Execution 03 synthetic census suite (12 tests) inside its own run.

Coverage of the ordered cases:

| Ordered case | Test | Result |
|---|---|---|
| Successful check, zero findings | `test_successful_check_with_zero_findings_is_pass` | OK |
| Successful check, findings | `test_successful_check_with_findings_is_fail` | OK |
| Cannot run, ambiguous evidence | `test_check_that_cannot_run_due_to_ambiguous_evidence_is_not_run` | OK |
| Blocked by a missing source | `test_check_blocked_by_a_missing_source_is_blocked` | OK |
| Stale or unresolved evidence | `test_check_with_stale_or_unresolved_evidence_is_unresolved` (three shapes) | OK |
| No false PASS or zero for NOT_RUN | `test_not_run_check_never_reports_a_zero_or_a_pass`, `test_check_builder_refuses_a_count_without_a_verdict` | OK |
| No promotion into current truth | `test_blocked_and_ambiguous_statements_are_not_promoted`, `test_textless_statement_is_never_current_truth`, `test_live_bundle_promotes_nothing_without_evidence` | OK |
| Evidence references preserved | `test_evidence_references_are_preserved_through_the_output`, `test_live_check_evidence_references_resolve` | OK |
| Execution 01–06 regressions | `test_prior_execution_suites_still_pass`, plus the six other suite runs above | OK |
| No protected-source mutation | `test_live_request_does_not_mutate_sources` | OK |

**Two fixture corrections, disclosed.** The first run of the new suite exited 1 with two failures in 17. Both were errors in this session's own fixtures, not in the code: the synthetic records were not relevance-included, so `anchored-evidence-currency` correctly reported `NOT_RUN` and the exclusion accounting was correctly empty. The fixtures now force inclusion, and the promotion test was strengthened to require that the blocked and ambiguous statements are actually present in the bundle before asserting they are absent from current truth. **No production code was changed to make a test pass.** The final run above is 17/17 with exit 0.

`scripts/test_execution_06.py` changed by one assertion: `omissions` is now `null` with a `NOT_RUN` check instead of `[]`. That is the schema change this order required, not a weakening.

Not run: `execution_gate.py`, `test_acceptance_gates_g0_g10.py`, `audit_source_chain.py`, the remaining `l2_owner_index` scripts, South `run_gate.py`, medical verifiers, OCR, and any dispatch.

## 8. Fresh live artifacts

Emitted 2026-12-24 02:23 IST against the final code state. New file names only; no pre-existing artifact was overwritten.

| Path | Bytes | SHA-256 |
|---|---:|---|
| `06_eval/context_assembly/live_request_e07.json` | 92,661 | `7f1675618f3974f113ad4d8e0d75806c3aceecfbc575473211e45f2e15aef017` |
| `06_eval/raw_census/live_census_e07.json` | 8,970 | `ed7466b95ffc39dec7b57490c37036e01ecd9cd79d7b761b20d9b1c3afe09e4b` |
| `06_eval/raw_census/live_lookups_e07.json` | 12,196 | `47dd8bf1f293926921cecfada8cffa4c02230bd2a86f3a81017382f33d846df6` |
| `06_eval/raw_census/live_citation_sample_e07.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `06_eval/raw_census/live_temporal_coverage_e07.json` | 4,536 | `916c99aab2e2b3dba6e7b24b9e7495c57a958197055a518efb5d1438708557f5` |
| `06_eval/raw_census/live_provenance_e07.json` | 4,036 | `a0f1322f4befaa9a8e5ff7516d6933ae09f64086c826fd2d1ce3d9bef13fc83e` |

`live_request_e07.json` carries 26 statements, the seven checks, the check summary, the exclusion accounting and the unevaluated-pair list. Execution 02's `live_sample.json` and Execution 06's `live_request_e06.json` were not overwritten.

**Pointer, census, temporal and citation behaviour is unchanged, proven by bytes.** All five census artifacts are byte-identical to Execution 06's. The pointer still resolves at line 1055 with one candidate and no malformed candidates, and the claim still compares `DISAGREES` because the order's sentence is stale data.

## 9. Protected-file integrity

A SHA-256 and byte size were taken for 55 paths before the first edit and again at 02:23 IST, after the artifact emit.

**53 unchanged. 2 changed. 0 removed. 7 created.**

| Changed path | Before | After |
|---|---|---|
| `scripts/context_assembly.py` | 48,453 / `9628055b824651be1ad1727cee28b255d1ff7fcc52a0c5b6dcd79dd46e541f79` | 64,397 / `165e43b5384cd40324026ca2bfb6365eb6246276f91fe425511118115c009711` |
| `scripts/test_execution_06.py` | 19,936 / `76a7e7195d8c00bdbace9fc6aa49ee6bfa7821039e92fbc7ed127f5bf3002641` | 20,350 / `7b9fba917d1a474941b5b446f1cb1bb25fea47e919962373fcdb0a74c5bcd0c7` |

Every file the order protects is unchanged: `raw.md`, `raw_refined.md`, `01_portfolio/L2_ACTIVE_ORDER.md`, `01_portfolio/OWNER_INSTRUCTION_REGISTER.md`, `01_portfolio/portfolio_state.yaml`, `01_portfolio/project_registry.yaml`, `04_dispatch/TASK_CHECKPOINT_STORE.json`, `06_eval/evidence_claims/claims.jsonl`, `00_SOURCE_VAULT/00_INDEX.md`, `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md`. The active order did not change during this execution: 187,983 bytes, `b90b9583…`, mtime 2026-12-24 01:19:12.

No source was moved, copied, duplicated or rewritten. No archive copy was read. No medical file was opened. No claim line was appended. No Hack7 box was checked. No project repository was touched and no worker was dispatched.

## 10. Exact files created and modified

Modified:

| Path | Before | After |
|---|---|---|
| `scripts/context_assembly.py` | 48,453 / `9628055b…` | 64,397 / `165e43b5384cd40324026ca2bfb6365eb6246276f91fe425511118115c009711` |
| `scripts/test_execution_06.py` | 19,936 / `76a7e719…` | 20,350 / `7b9fba917d1a474941b5b446f1cb1bb25fea47e919962373fcdb0a74c5bcd0c7` |

Created:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `scripts/test_execution_07.py` | 20,070 | `de3f8fc50556496320d8f12e0e587175d885d6288659d197edfa2143b8073de6` |
| `06_eval/context_assembly/live_request_e07.json` | 92,661 | `7f1675618f3974f113ad4d8e0d75806c3aceecfbc575473211e45f2e15aef017` |
| `06_eval/raw_census/live_census_e07.json` | 8,970 | `ed7466b95ffc39dec7b57490c37036e01ecd9cd79d7b761b20d9b1c3afe09e4b` |
| `06_eval/raw_census/live_lookups_e07.json` | 12,196 | `47dd8bf1f293926921cecfada8cffa4c02230bd2a86f3a81017382f33d846df6` |
| `06_eval/raw_census/live_citation_sample_e07.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `06_eval/raw_census/live_temporal_coverage_e07.json` | 4,536 | `916c99aab2e2b3dba6e7b24b9e7495c57a958197055a518efb5d1438708557f5` |
| `06_eval/raw_census/live_provenance_e07.json` | 4,036 | `a0f1322f4befaa9a8e5ff7516d6933ae09f64086c826fd2d1ce3d9bef13fc83e` |
| `06_reports/2026-12-24_ULTIMATE_EVOLUTION_EXECUTION_07.md` | this file | measured after write; see the seal below |

Rollback, if the owner rejects this slice: delete the eight created files and restore `scripts/context_assembly.py` to 48,453 / `9628055b…` and `scripts/test_execution_06.py` to 19,936 / `76a7e719…`. No source file, governance file, claim line or protected file was changed, so nothing else needs reverting.

## 11. Remaining owner decisions and blockers

- **Which of the 24 `No agent sends` sentences is authoritative.** Still unselected, as ordered. Until a policy with a reason is declared, `stakeholder-omission` reports `NOT_RUN` and the two requirements stay unchecked — which is now visible instead of looking like a clean zero.
- **Consumers of schema 1.** `omissions` and `reductions` can be `null`, and a textless citation no longer appears in `current_truth`. Any consumer reading the old shape must be updated; this report documents the migration.
- **The concerns source.** Still absent at the ordered path, still `BLOCKED`, archive copy still unread. `source-path-integrity` now reports that as `BLOCKED` with the row as evidence.
- **The withheld range 720–738.** Still a stale coordinate. Not repaired.
- **A/S fence convention.** 1,116 records still carry an embedded hash with no fenced body. Unchanged.
- **Claim line 7.** `05_returns/zee/L1_THEME_B_RAMP_HOLD_2026-12-17.md` still measures `ABSENT` with no copy in the control plane. Not superseded.
- **Authorization clause.** The active order still has no clause authorizing or prohibiting bounded L2 control-plane slices. This execution rests on the owner's direct order.
- **Stale evidence is reported, not fixed.** The pointer sentence still claims O-1052 / 2,168 / 7,305,892 bytes against a live O-1152 / 2,268 / 7,553,796, and the raw preamble still claims 2,148 entries. `evidence-claim-measurement` reports 4 unmatched claims and `anchored-evidence-currency` reports `UNRESOLVED`. Rewriting the underlying text is an edit to protected files.

## 12. Stop condition

This bounded slice is complete: every check reports an explicit state, a count exists only where a verdict exists, blocked and ambiguous and textless evidence cannot enter current truth, unevaluated contradiction pairs are recorded, and every excluded statement carries a reason. Pointer, census, temporal and citation behaviour is unchanged and proven by byte-identical artifacts.

Execution 08 was not started. This report is returned for owner review.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.

Seal of the bytes above this line: 27692 bytes, SHA-256 `6d64f50681ae6dca814ba38f14043ef192e0c9dacb4053f2d51033159cb1f5c0`.
