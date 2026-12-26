# VS-RDCP Ultimate Evolution — Execution 09

Date: 2026-12-24. Component: artifact freshness, lineage and stale-output selection for Context Assembly and citation artifacts. Status: IMPLEMENTED and TESTED. Not INDEPENDENTLY_VERIFIED. Not ACCEPTED. Not RUNNING.

Execution 08 fixed the consumer and preserved every older artifact. This execution asks the question that follows: how would anyone know which artifact to use? The answer, measured rather than assumed, is that **no artifact currently on disk can be established as current**, and the newest-looking one is the least provable.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | `scripts/artifact_inventory.py` is new: a read-only inventory with a fail-closed selector. `scripts/test_execution_09.py` is new. **No existing file was modified** — not `context_assembly.py`, not `raw_census.py`, not any artifact, not any test. |
| TESTED | Nine suites were run from `scripts/` against the final state: 160 unique test cases, 2 failures, 0 errors. Both failures are in `test_execution_06.py` and are caused by the active order being rewritten at 14:19 IST, before this execution's first write. See §7. |
| INDEPENDENTLY_VERIFIED | Not granted. Everything here was produced, run and read inside one session and one execution chain. |
| RUNNING | Nothing in this slice is a process. The inventory is a library plus a one-shot command. |
| ACCEPTED | Not granted. Selecting an artifact is not owner acceptance. |

## 0. Authorization basis

The active order is **not** the one Executions 06–08 measured. It was rewritten at 14:19:17 IST and now measures 192,533 bytes, SHA-256 `0ea09ff4616f8e769d27be2284b6d3dcf1c00b4eed8ef5885607db2d41b2fa9b`, 1,331 lines. The earlier order was 187,983 bytes, `b90b9583cf041a4a24e52d82b20cd19a501a0e9a50a50c67ffaa135ccb56b2de`, 1,273 lines.

The L2 clauses survive the rewrite, at shifted line numbers:

| New location | Text |
|---|---|
| L44–45, L93–94 | `**Owner silence remains binding.** Full access granted, no owner questions. L2 contacts the owner only when something is directly sellable / revenue-ready or a lakhs-crores contract is actionable.` |
| L110–111 | `**L2 = explain and orchestrate the ecosystem. L2 does not dispatch project workers, does not route models, does not write project code.**` |
| L191–192 | `L2 = mentor + ecosystem monitor only — no project code, no project-worker dispatch.` |
| L230–231 | `project execution, do not write project code.` |
| L362 | `L2's job = (a) train Srujan ... + (b) monitor L1s in parallel. Nothing else. L2 does not write project code.` |
| L450 | `L2 does not write project code, run the extractor, or rerun a failed method. A Paseo finish notice is not acceptance. Acceptance is the file on disk, its hash, and a check that the file says the true thing.` |

The order still prohibits **project** code, project-worker dispatch and project execution, and still contains no clause authorizing or prohibiting bounded control-plane work. This execution rests on the owner's direct Execution 09 order, read with the full-access grant and the project-scoped prohibition. The gap is recorded again, not hidden.

## 1. What changed since Execution 08

Three things moved under this execution, none of them by this session:

1. **The active order was rewritten** at 14:19:17 IST (see §0).
2. `06_reports/2026-12-24_DUPLICATE_CENSUS_READONLY.md` was created at 15:22:43 by another session. Its scope is `02_memory` and `00_SOURCE_VAULT`; it is unrelated to Context Assembly artifacts.
3. `00_governance/CURRENT_PROTOCOLS_2026-12-23/09_TRANSCRIPT_SOURCE_CANONICAL_2026-12-24.md` was created at 16:22:59, during this execution's preflight. It records a transcript-corpus resolution and states a standing rule this execution independently adopts: *"A record is verified only when its body hash equals the source hash. 'Present' is not 'verified'."*

Another session is therefore actively writing in this control plane. Nothing it wrote was modified, moved or deleted here.

## 2. Artifact inventory and classification

Ten artifacts exist: three Context Assembly bundles and seven citation samples. Each was read and classified from its own recorded content. Full hashes are given so the inventory can be re-verified independently.

| Path | Recorded schema | Bytes | SHA-256 | Classification |
|---|---|---:|---|---|
| `06_eval/context_assembly/live_request_e06.json` | `context-assembly-1` | 85,463 | `f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe` | **STALE** |
| `06_eval/context_assembly/live_request_e07.json` | `context-assembly-2` | 92,661 | `7f1675618f3974f113ad4d8e0d75806c3aceecfbc575473211e45f2e15aef017` | **STALE** |
| `06_eval/context_assembly/live_sample.json` | `context-assembly-1` | 79,416 | `62a2dd67f7c275431cf1f3d32b5f289ddf280ca223eac9d528736bd8a43890f2` | **HISTORICAL** |
| `06_eval/raw_census/live_citation_sample.json` | `raw-oid-citation-sample-1` | 3,763 | `1c75e0eb75d284cef9ba2a762a1db8346dc02901f74f68a27ed17bf95cbae754` | **HISTORICAL** |
| `06_eval/raw_census/live_citation_sample_e04.json` | `raw-oid-citation-sample-1` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` | **HISTORICAL** |
| `06_eval/raw_census/live_citation_sample_e05.json` | `raw-oid-citation-sample-1` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` | **HISTORICAL** |
| `06_eval/raw_census/live_citation_sample_e05_r2.json` | `raw-oid-citation-sample-1` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` | **HISTORICAL** |
| `06_eval/raw_census/live_citation_sample_e06.json` | `raw-oid-citation-sample-1` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` | **HISTORICAL** |
| `06_eval/raw_census/live_citation_sample_e07.json` | `raw-oid-citation-sample-1` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` | **HISTORICAL** |
| `06_eval/raw_census/live_citation_sample_e08.json` | `raw-oid-citation-sample-2` | 10,788 | `2de62fda6642fa7f997ad6f44ebed870668cc9931a42d8f9d8854eca55b9e7a2` | **UNKNOWN** |

Recorded metadata per artifact:

| Artifact | Source bundle path recorded | Source bundle schema | Generation time recorded | Check summary / safe flag |
|---|---|---|---|---|
| `live_request_e06.json` | n/a (it is a bundle) | n/a | none | no checks, no summary |
| `live_request_e07.json` | n/a (it is a bundle) | n/a | none | 7 checks, `safe_for_acceptance: false` |
| `live_sample.json` | n/a | n/a | none | no checks, no summary |
| six citation samples, `-1` | **not recorded** | **not recorded** | none | no checks, no summary |
| `live_citation_sample_e08.json` | **not recorded** | `context-assembly-2` | none | 7 checks, `safe_for_acceptance: false` |

Findings behind the classifications:

- **Both bundles are STALE.** Each records `01_portfolio/L2_ACTIVE_ORDER.md` with SHA-256 `b90b9583…`; the file on disk is now `0ea09ff4…`. That is a recorded lineage contradicted by disk, and no filename or timestamp would reveal it.
- **`live_sample.json` is HISTORICAL and has no lineage at all.** It records no `source_integrity` rows, so nothing about it can be verified beyond its schema.
- **Six citation samples are HISTORICAL** because they record `raw-oid-citation-sample-1`. None records which bundle produced it.
- **`live_citation_sample_e08.json` is UNKNOWN.** It is the newest artifact, it records `source_bundle_schema: context-assembly-2`, and it still cannot be verified, because it does not record the source bundle's path or hash. Its staleness is therefore **undetectable**: the bundle it was built from is itself stale, and the artifact does not say which bundle that was.
- **No artifact records a generation time.** `generated_at` and `produced_by` are absent everywhere. The only time signal available is the filesystem mtime, which this inventory records for information and never uses.
- **Five citation artifacts are byte-identical** (`5b14e7fc…`, 7,118 bytes) under five different names — `_e04`, `_e05`, `_e05_r2`, `_e06`, `_e07`. A reader selecting "the latest by filename" would choose `_e07`, which is a schema-1 artifact.

**Result: no artifact on disk can be established as current.** `select_current` refuses for both kinds, and says why.

## 3. Lineage and freshness findings

1. **Recorded lineage exists for the bundles and is already contradicted.** The `source_integrity` rows in `live_request_e06.json` and `live_request_e07.json` name eight sources each; seven still match disk and one — the active order — does not.
2. **The citation lineage gap makes staleness undetectable.** Execution 08 added `source_bundle_schema` to the citation artifact but not the source bundle's path or hash. Without them a citation cannot be tied to the bundle it came from, so a stale bundle silently produces a citation that looks current.
3. **No producer records generation time or producer identity.** Freshness therefore cannot be ordered at all; two artifacts with valid lineage would be indistinguishable, which is why the selector refuses on ambiguity instead of ordering them.
4. **The protected-range guard has drifted with the order.** The `no-agent-send` anchor is still `AMBIGUOUS` with 24 candidates, but every line number moved: `[475, 549, 611, 643, 707, 737, 759, 778, 791, 804, 809, 818, 823, 839, 845, 853, 859, 867, 873, 897, 904, 936, 943, 1119]`. The guard `WITHHELD_ORDER_RANGE = (720, 738)` now contains exactly one candidate, 737, and no longer contains 720 at all — the coordinate Execution 05 already flagged as stale. This is reported, not repaired.

## 4. Selector audit

**No selector exists in this workspace: NOT_FOUND.** Evidence:

- `scripts/context_assembly.py` writes only through an explicit `--out` path, refuses any destination outside `06_eval/context_assembly`, and requires a `.json` suffix. It never lists a directory and never picks a file.
- `scripts/raw_census.py` writes only through explicit `--census-out`, `--lookups-out`, `--citation-out`, `--temporal-out` and `--provenance-out` arguments. It never lists the artifact directory.
- No script selects an artifact by glob, listing, mtime or filename. The `glob`, `rglob`, `iterdir`, `sorted`, `max` and `st_mtime` uses found in `scripts/` belong to unrelated work: Paseo agent metadata, session exports, owner-index mapping files, and the census's own duplicate and gap counting. None of them touches `06_eval` artifacts.
- No governance file, portfolio file, template, prompt or workspace skill references these artifacts.

Two **naming** paths exist, neither of which selects anything, but both of which point at historical artifacts:

| Location | What it names | Assessment |
|---|---|---|
| `scripts/raw_census.py` L1079–1085 (protected-path list) | `06_eval/context_assembly/live_sample.json`, `06_eval/raw_census/live_census.json`, `live_lookups.json`, `live_citation_sample.json` | A hash list for the provenance record. It names the schema-1 bundle and the original citation sample, not the current artifacts. |
| `06_reports/2026-12-24_ULTIMATE_EVOLUTION_EXECUTION_08.md` §10 | "a reader must prefer `live_citation_sample_e08.json`" | A human instruction that is exactly the filename-based selection this order warns against. The selector replaces it with content-derived proof. |

The implicit-selection risks this order asked about are therefore real but **not implemented anywhere**: "latest by filename" would pick `_e07` (schema-1, and one of five identical files); "latest by timestamp" would pick whichever artifact was written last, which says nothing about its lineage; "existing file means usable" is false for all ten.

## 5. What was implemented

`scripts/artifact_inventory.py` — read-only, no runtime, no watcher, no schedule, and **not wired into any producer**. It writes nothing; the command prints to stdout and refuses in JSON when it cannot select.

Classification is computed from recorded content only. Severity order: `INVALID` > `STALE` > `HISTORICAL` > `UNKNOWN` > `CURRENT`, with every finding kept in `reasons`.

| Rule | Behaviour |
|---|---|
| Readability | Unreadable JSON or a non-object is `INVALID`. |
| Schema gate | The recorded schema must equal the expected one. An older known version is `HISTORICAL`; an unrecognised one is `UNKNOWN`. |
| Check metadata | For the expected schema, `checks` must be present and well-formed: known states from the producer's own `CHECK_STATES`, a purpose, a list `evidence`, count discipline (a verdict needs a count, a non-verdict must not have one), per-check `safe_for_acceptance` equal to `state == "PASS"`, a `check_summary` that agrees with the checks, and `checks_are_not_acceptance: true`. Any breach is `INVALID`. |
| Bundle lineage | Every recorded `source_integrity` hash must still match the file on disk. A missing file or a mismatched hash is `STALE`. No recorded hash at all is `UNKNOWN`. |
| Citation lineage | `source_bundle_path` and `source_bundle_sha256` must be recorded, must exist, and must match; the referenced bundle must itself classify `CURRENT`, otherwise the citation is `STALE`. A missing lineage is `UNKNOWN`. |
| Selection | Only `CURRENT` records are eligible, so a policy can never promote a historical, stale, unknown or invalid artifact. Two eligible records refuse as ambiguous unless an explicit `expected_sha256` or `expected_path` policy names exactly one. |
| No promotion | The result carries `safe_for_acceptance` verbatim, `checks_are_not_acceptance: true` and `acceptance_granted: false`. `require_acceptance_safe` refuses a candidate whose recorded flag is not true. |
| No timestamp | The filesystem mtime is recorded as `mtime_observed` with `mtime_is_not_a_freshness_signal: true`, and is never used to classify or to break a tie. |

Two behaviours worth stating plainly: a SHA-256 policy cannot disambiguate two byte-identical artifacts and the selector refuses rather than picking one; and the selector requires no generation timestamp, because a timestamp alone may not establish freshness.

## 6. Before and after

No artifact was modified, renamed, moved or deleted, as ordered. The before and after states of every artifact are identical; §2 gives the current bytes and hashes.

| Measure | Before | After |
|---|---|---|
| Selector in the workspace | none (NOT_FOUND) | opt-in, read-only, fail-closed |
| Freshness derived from | nothing — a reader would use a filename or a timestamp | recorded schema, check metadata and hash-verified lineage |
| Artifacts established as current | none | none |
| Artifacts modified | — | 0 |
| Existing code files modified | — | 0 |

## 7. Tests

All commands run from `scripts/`, Python 3.15.2, no package installed. Final run, 2026-12-24 between 16:27 and 16:30 IST, after all writes.

| Command | Tests | Time | Result | Exit |
|---|---:|---:|---|---:|
| `python3 test_execution_09.py` | 16 | 0.130s | OK | 0 |
| `python3 test_execution_08.py` | 26 | 75.954s | OK | 0 |
| `python3 test_execution_07.py` | 17 | 0.078s | OK | 0 |
| `python3 test_execution_06.py` | 23 | 0.121s | **FAILED (failures=2)** | 1 |
| `python3 test_execution_05.py` | 12 | 0.046s | OK | 0 |
| `python3 test_raw_census.py` | 13 | 21.602s | OK | 0 |
| `python3 test_context_assembly.py` | 14 | 0.001s | OK | 0 |
| `python3 test_execution_04.py` | 28 | 12.999s | OK | 0 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 |

**160 unique test cases; 2 failures; 0 errors.**

**Executions versus unique cases.** The nine suites contain 160 unique cases and the table above is 160 standalone executions. Six suites also re-execute older suites inside their own runs: `test_execution_04.py` runs the Execution 01/02 Context Assembly suite (14), and `test_execution_05.py`, `test_execution_06.py`, `test_execution_07.py`, `test_execution_08.py` and `test_execution_09.py` each run that suite (14) plus the Execution 03 synthetic census suite (12), which is 26 per suite. That is 144 nested executions, so **304 executions of 160 unique cases**.

**The two failures are not caused by this execution.** This execution modified no existing file: the 202-path baseline comparison in §9 shows 0 changed. Both failures are in `test_execution_06.py` and both assert order-derived coordinates:

| Failing test | Assertion | Actual |
|---|---|---|
| `test_live_protected_range_is_recorded_and_enforced` | `720 in prov["anchor_candidate_lines"]` | 720 is not a candidate; the order's line 720 is now blank |
| `test_live_policy_cannot_pull_withheld_text` | `detail["anchor_candidate_lines"][7] == 720` | the eighth candidate is now 778 |

The active order was rewritten at 14:19:17 IST; this execution's first write was at 16:25:32 IST. The assertions were not repaired: they encode the withheld-range coordinate that Execution 05 flagged as stale and Execution 07 deliberately left as an owner decision, and the order is a protected file. Repairing them would silently change what the guard protects.

Coverage of the ordered cases:

| Ordered case | Test | Result |
|---|---|---|
| Current schema-2 artifact accepted only when metadata and lineage validate | `test_current_schema_2_artifact_is_accepted_only_when_metadata_and_lineage_validate` | OK |
| Schema-1 historical artifact is not selected as current | `test_schema_1_historical_artifact_is_not_selected_as_current` | OK |
| Old E07 citation artifact is not selected over E08 | `test_live_artifacts_are_classified_from_recorded_content`, `test_no_live_artifact_is_selected_as_current` | OK |
| Missing or ambiguous lineage is rejected | `test_missing_or_ambiguous_lineage_is_rejected`, `test_a_citation_whose_source_bundle_is_not_current_is_rejected` | OK |
| Timestamp alone cannot establish freshness | `test_timestamp_alone_cannot_establish_freshness` | OK |
| Malformed, missing, blocked or unsafe check state cannot be promoted | `test_malformed_or_missing_check_state_cannot_be_promoted`, `test_blocked_and_unsafe_check_state_is_reported_and_never_upgraded` | OK |
| Two current candidates fail as ambiguous unless a policy exists | `test_two_current_candidates_fail_as_ambiguous_unless_a_policy_is_declared` | OK |
| Historical artifacts stay preserved and cannot silently become current | `test_a_historical_artifact_stays_historical_across_runs`, `test_inventory_and_selection_write_nothing` | OK |
| Execution 01–08 regression coverage intact | the eight other suite runs above | 7 suites OK, **E06 fails 2 live assertions** |
| No protected-source mutation | `test_live_inventory_does_not_mutate_anything` | OK |
| The command line refuses instead of guessing | `test_the_command_line_refuses_instead_of_guessing` | OK |

**Disclosure.** The new suite passed 16/16 after one correction to this session's own fixture: two synthetic bundles were byte-identical, so a SHA-256 policy correctly matched two files and refused. The second bundle is now genuinely different. **No production code was changed to make a test pass**, and the first run's error was a fixture defect, not a selector defect.

Not run: `execution_gate.py`, `test_acceptance_gates_g0_g10.py`, `audit_source_chain.py`, the remaining `l2_owner_index` scripts, South `run_gate.py`, medical verifiers, OCR, and any dispatch.

## 8. Exact files created and modified

Modified: **none.**

Created:

| Path | Bytes | Lines | SHA-256 |
|---|---:|---:|---|
| `scripts/artifact_inventory.py` | 17,016 | 413 | `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a` |
| `scripts/test_execution_09.py` | 22,822 | 488 | `ce88d240bdc5882d715bf10b833f63017dd94d4625ce1431aae0cfdefedb2ab7` |
| `06_reports/2026-12-24_ULTIMATE_EVOLUTION_EXECUTION_09.md` | this file | — | measured after write; see the seal below |

Rollback, if the owner rejects this slice: delete the three created files. No artifact, source, governance file, claim line or protected file was changed, so nothing else needs reverting.

## 9. Protected-file integrity

A SHA-256 and byte size were taken for **202 paths** at 16:24:40 IST, before the first write, and again at 16:29:16 IST, after the last one. The set covers `scripts/`, `06_eval/`, `06_reports/`, `01_portfolio/`, `00_governance/`, `raw.md`, `raw_refined.md`, `04_dispatch/TASK_CHECKPOINT_STORE.json`, `00_SOURCE_VAULT/00_INDEX.md` and `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md`.

**202 unchanged. 0 changed. 0 removed. 2 created.** The two created paths are the module and its test; this report was written after that measurement and is listed in §8.

Every file the order protects is unchanged. All ten Context Assembly and citation artifacts are unchanged, which the order requires: no historical artifact was deleted, rewritten, renamed or relocated. No medical file was opened. No claim line was appended. No Hack7 box was checked. No project repository was touched, no worker was dispatched and no session was contacted.

`scripts/` is not git-tracked, so there is no byte-level diff proof for code. Integrity is proven by SHA-256 before and after only.

## 10. Remaining blockers and owner decisions

- **No artifact is current, and re-emitting alone would not fix the citation.** Re-emitting a bundle now would record the new order hash and would classify `CURRENT`. The citation built from it would still be `UNKNOWN`, because the emitter does not record the source bundle's path or hash. Extending the Execution 08 citation emitter with `source_bundle_path` and `source_bundle_sha256` is an owner decision; this execution deliberately did not modify a producer.
- **The order rewrite broke two Execution 06 live assertions.** The withheld range 720–738 now contains exactly one candidate, 737, and no longer contains 720. Whether the guard's coordinate should be re-derived is an owner decision that Executions 05 and 07 already left open; the order itself is a protected file.
- **No producer records generation time or producer identity.** The selector does not require them, so with two valid artifacts it refuses as ambiguous rather than ordering them. Requiring `generated_at` and `produced_by` is an owner decision.
- **The five byte-identical citation artifacts remain on disk**, as ordered. They are the clearest demonstration of why filename selection is unsafe.
- **External readers remain UNRESOLVED.** Other sessions, L0 project leads and human readers cannot be enumerated from this clone, and no cross-session contact is authorized.
- **Another session is actively writing in this control plane.** Two files appeared during this execution's preflight. Nothing it wrote was touched, and its activity is outside this slice's scope.
- **Authorization clause.** The rewritten order still has no clause authorizing or prohibiting bounded L2 control-plane slices.

## 11. Stop condition

This bounded slice is complete: every Context Assembly and citation artifact was inventoried and classified from its own recorded content, the selector audit found no selector to repair and reported NOT_FOUND, an opt-in read-only fail-closed selector now exists and is tested, and no artifact, producer or test was modified.

Execution 10 was not started. This report is returned for owner review.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.
Seal of the bytes above this line: 23364 bytes, SHA-256 `518817fefd745b9e6ef8f748e81b0210b9115c283718d3ea071bd124c11eeb10`.
