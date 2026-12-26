# VS-RDCP Ultimate Evolution — Execution 10

Date: 2026-12-24. Component: citation producer lineage, and one fresh bundle-to-citation chain. Status: IMPLEMENTED and TESTED. Not INDEPENDENTLY_VERIFIED. Not ACCEPTED. Not RUNNING.

Execution 09 could classify a citation as current only when the citation recorded the source bundle's path and hash. The Execution 08 emitter recorded the source schema and left the path and hash off the file. This execution teaches the citation producer to stamp the path, the hash, and the schema from the bytes it just read, then emits one new chain and asks the Execution 09 selector, unmodified, to classify it.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | `scripts/raw_census.py` now has `build_citation_from_bundle_file`. The citation schema stays `raw-oid-citation-sample-2`. `scripts/test_execution_10.py` is new. A new bundle and a new citation were written under new names. `context_assembly.py`, `artifact_inventory.py`, and every older artifact were left as they were. |
| TESTED | Ten suites were run from `scripts/` against the final artifacts: 175 unique test cases, 319 executions including the nested re-runs, 4 failures, 0 errors. Two failures are the Execution 06 coordinate assertions. Two are the Execution 09 live assertion that no artifact is current, which this chain makes false. See §7. |
| INDEPENDENTLY_VERIFIED | Not granted. The producer, the artifacts, the tests, and this report were produced and read inside one session. |
| RUNNING | Nothing in this slice is a process. The producer is a library plus a one-shot command. The new files are artifacts on disk. |
| ACCEPTED | Not granted. The selector returned `acceptance_granted: false` for both new files. `safe_for_acceptance` on the fresh citation is false. |

## 0. Authorization basis

The active order moved during this execution, before the fresh bundle was written. A baseline at 2026-12-24 23:04:12 IST still held the Execution 09 order: 192,533 bytes, SHA-256 `0ea09ff4616f8e769d27be2284b6d3dcf1c00b4eed8ef5885607db2d41b2fa9b`, mtime 2026-12-24 14:19:17 IST. Execution 09 recorded 1,331 lines for that hash. By 23:11:30 IST another session had rewritten the order. The file this execution assembled against, and re-measured at 23:19:26 IST, is 198,486 bytes, SHA-256 `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86`, 1,364 lines. This execution did not edit it.

The L2 clauses are still in that file, at new line numbers:

| Location | Text |
|---|---|
| L77, L126 | `**Owner silence remains binding.** Full access granted, no owner questions.` The L126 copy says `Owner silence is binding.` |
| L143–144 | `**L2 = explain and orchestrate the ecosystem. L2 does not dispatch project workers, does not route models, does not write project code.**` |
| L225 | `ecosystem monitor only — no project code, no project-worker dispatch.` |
| L264 | `project execution, do not write project code.` |
| L395 | `L2 does not write project code.` |
| L483 | `L2 does not write project code, run the extractor, or rerun a failed method. A Paseo finish notice is not acceptance. Acceptance is the file on disk, its hash, and a check that the file says the true thing.` |

The rewritten order still has no clause that names a bounded control-plane slice. The authority for this slice is the owner's direct Execution 10 order in this session, together with the surviving full-access grant. No project repository was edited, no worker was dispatched, and no other session was contacted.

## 1. Preflight

Baseline: `/tmp/e10_before.json`, taken 2026-12-24 23:04:12 IST, 198 paths, before this execution's writes. It covers `scripts/*.py`, `06_eval` JSON, `06_reports`, `01_portfolio`, the current protocol directory, `raw.md`, `raw_refined.md`, the checkpoint store, `SWARM_REGISTRY.json`, `00_SOURCE_VAULT/00_INDEX.md`, and `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md`.

Producers at that baseline:

| Path | Bytes | SHA-256 | Later |
|---|---:|---|---|
| `scripts/raw_census.py` | 52,352 | `b2d4719ecad9a17bfedeab7edc7894444a7629bb874dfd7fdcc0915cf75d799b` | extended by this execution |
| `scripts/context_assembly.py` | 64,397 | `165e43b5384cd40324026ca2bfb6365eb6246276f91fe425511118115c009711` | unchanged |
| `scripts/artifact_inventory.py` | 17,016 | `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a` | unchanged |

The Execution 09 report was in the unchanged set. No `live_request_e10.json`, no `live_citation_sample_e10.json`, and no Execution 10 report existed at the baseline. The ten historical Context Assembly and citation artifacts matched the hashes in §6.

`scripts/` is not git-tracked. Integrity for it is SHA-256 only.

## 2. What was implemented

The citation schema stays `raw-oid-citation-sample-2` (`CITATION_SCHEMA`). The source schema it requires stays `context-assembly-2` (`CITATION_SOURCE_SCHEMA`). A new schema version would have been `UNKNOWN` to the Execution 09 selector, and this execution was required to prove the chain with that selector left unmodified. `artifact_inventory.py` and `context_assembly.py` were not edited.

`build_citation_sample(dict)` is unchanged in signature. It still copies checks, omissions, reductions, exclusions, and evidence accounting, and it still records only `source_bundle_schema`. It does not invent a path or a hash. An in-memory sample therefore stays `UNKNOWN` to the selector. The Execution 08 tests call this function and passed.

`build_citation_from_bundle_file(bundle_path, *, root, fixture="LIVE", claimed_sha256=None)` is the traceable producer:

- The path is resolved against `root`. A path that escapes the root is refused.
- A missing file is refused.
- SHA-256 is computed from the bytes just read.
- A claimed hash, when the caller supplies one, must be 64 lowercase hex characters and must equal that digest. A malformed or foreign claim is refused before a sample is returned.
- The same bytes are parsed. Non-UTF-8 input, malformed JSON, and a JSON value that is not an object are refused.
- `build_citation_sample` then runs on that object, so a bundle with missing or malformed checks is still refused.
- The sample then receives `source_bundle_path` (root-relative, POSIX), `source_bundle_sha256` (the digest of the bytes read), and `source_bundle_schema` (the `schema` field of those bytes).
- The call refuses if the citation schema is not `raw-oid-citation-sample-2`, or if the source schema taken from the bytes is not `context-assembly-2`.
- The call refuses if `generated_at` or `produced_by` is present on the sample. This execution does not add either field.

Lineage is not inferred from a filename, a timestamp, or the schema string alone. The schema check runs after the bytes have been hashed and parsed. A file with the right schema and the wrong bytes fails the hash.

`main()` now requires `--bundle-in`. It calls `build_citation_from_bundle_file` before `live_outputs` and before any write, so a missing or mismatched bundle leaves no census beside an unlineaged sample. The fresh chain was not emitted through `main()`, because `main()` also writes the census and the lookup file. The bundle was emitted with the existing Context Assembly command. The citation was emitted by calling `build_citation_from_bundle_file` and `write_public_json` on a new path, after an existence check. `write_public_json` was not weakened. `assert_public` still rejects a string longer than 300 characters, and the live citation passed that guard.

## 3. Fresh chain

Both target paths were absent immediately before the write. The order hash did not change between the start of assembly and the citation write.

| Step | Result |
|---|---|
| Bundle command | `python3 scripts/context_assembly.py --root <workspace> --out 06_eval/context_assembly/live_request_e10.json` |
| Bundle written | 2026-12-24 23:14:25 IST. 92,661 bytes. SHA-256 `3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00`. Schema `context-assembly-2`. |
| Citation written | same second, from those exact bytes. 9,018 bytes. SHA-256 `f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003`. Schema `raw-oid-citation-sample-2`. |
| Order at both writes | 198,486 bytes, `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86` |

The new bundle is the same size and the same line count as `live_request_e07.json` (92,661 bytes, 2,593 lines). The hashes differ. They are not the same file.

The citation records:

| Field | Value |
|---|---|
| `source_bundle_path` | `06_eval/context_assembly/live_request_e10.json` |
| `source_bundle_sha256` | `3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00` |
| `source_bundle_schema` | `context-assembly-2` |
| `generated_at` | absent |
| `produced_by` | absent |
| `body_included` | false |
| `checks_are_not_acceptance` | true |
| `safe_for_acceptance` | false |

The recorded bundle hash equals SHA-256 of the bundle file on disk. The bundle's own `source_integrity` row for `01_portfolio/L2_ACTIVE_ORDER.md` is `PRESENT`, 198,486 bytes, SHA-256 `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86`, which matched the order file at 23:19:26 IST.

The concerns source is recorded as `BLOCKED` with no hash: `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md`. That file was not opened, moved, or repaired. `06_reports/2026-12-18_NIGHT_SEND_PACK.md` is recorded `EXPECTED_ABSENT`. No medical file was opened.

## 4. Freshness and acceptance, measured separately

Re-measured with the unmodified Execution 09 inventory and selector at 2026-12-24 23:19:26 IST.

| Artifact | Classification | `safe_for_acceptance` |
|---|---|---|
| `06_eval/context_assembly/live_request_e10.json` | CURRENT | false |
| `06_eval/raw_census/live_citation_sample_e10.json` | CURRENT | false |
| `06_eval/context_assembly/live_request_e07.json` | STALE | false |
| `06_eval/raw_census/live_citation_sample_e07.json` | HISTORICAL | — |
| `06_eval/raw_census/live_citation_sample_e08.json` | UNKNOWN | false |

`select_current` on the live inventory returned the E10 bundle for kind `bundle` and the E10 citation for kind `citation`. Both results have `acceptance_granted: false`. `require_acceptance_safe=True` raises `SelectionError`: the citation is not safe for acceptance.

The check states copied onto the citation, and confirmed by the selector, are:

| Check | State | `result_count` |
|---|---|---|
| `source-path-integrity` | BLOCKED | null |
| `anchored-evidence-currency` | UNRESOLVED | null |
| `stakeholder-omission` | NOT_RUN | null |
| `instruction-reduction` | PASS | 0 |
| `contradiction-detection` | FAIL | 3 |
| `evidence-claim-measurement` | FAIL | 4 |
| `current-truth-promotion` | PASS | 0 |

Summary: total 7, pass 2, fail 2, not_run 1, blocked 1, unresolved 1, `safe_for_acceptance` false. A current file is the file whose recorded lineage still matches disk. It is not an accepted file. The blocked, unresolved, not-run, and failing checks are why acceptance stays closed.

The Execution 07 citation stays historical because its schema is `raw-oid-citation-sample-1`. The Execution 07 bundle stays stale because it is schema `context-assembly-2` and its recorded order hash no longer matches disk. This execution did not reclassify that bundle as historical. The Execution 08 citation stays unknown because it records `source_bundle_schema` and does not record a path or a hash.

The selector's own rule, left as Execution 09 wrote it: a missing or non-string path or hash is `UNKNOWN`. A recorded string hash that does not match the file is `STALE`, including a string that is not 64 hex characters. The producer refuses that malformed claim before it returns a sample. The selector was not changed to match the producer.

## 5. Before and after

Historical artifacts. The live Execution 10 test read each file and compared size and SHA-256 with the pre-execution values. All ten matched.

| Path | Bytes | SHA-256 | Class at 23:19 |
|---|---:|---|---|
| `06_eval/context_assembly/live_request_e06.json` | 85,463 | `f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe` | unchanged bytes |
| `06_eval/context_assembly/live_request_e07.json` | 92,661 | `7f1675618f3974f113ad4d8e0d75806c3aceecfbc575473211e45f2e15aef017` | STALE |
| `06_eval/context_assembly/live_sample.json` | 79,416 | `62a2dd67f7c275431cf1f3d32b5f289ddf280ca223eac9d528736bd8a43890f2` | HISTORICAL |
| `06_eval/raw_census/live_citation_sample.json` | 3,763 | `1c75e0eb75d284cef9ba2a762a1db8346dc02901f74f68a27ed17bf95cbae754` | HISTORICAL |
| `06_eval/raw_census/live_citation_sample_e04.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` | HISTORICAL |
| `06_eval/raw_census/live_citation_sample_e05.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` | HISTORICAL |
| `06_eval/raw_census/live_citation_sample_e05_r2.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` | HISTORICAL |
| `06_eval/raw_census/live_citation_sample_e06.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` | HISTORICAL |
| `06_eval/raw_census/live_citation_sample_e07.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` | HISTORICAL |
| `06_eval/raw_census/live_citation_sample_e08.json` | 10,788 | `2de62fda6642fa7f997ad6f44ebed870668cc9931a42d8f9d8854eca55b9e7a2` | UNKNOWN |

The five schema-1 citation files are still one hash under five names.

New files:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `06_eval/context_assembly/live_request_e10.json` | 92,661 | `3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00` |
| `06_eval/raw_census/live_citation_sample_e10.json` | 9,018 | `f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003` |

No older artifact was overwritten, renamed, relocated, or deleted.

## 6. Selector result

One current bundle and one current citation were on disk at 23:19:26 IST, so the selector had a single candidate for each kind and returned it. `policy_applied` was null. `freshness_source` was `recorded content and lineage only; no filename, listing or timestamp was used`. Acceptance was not granted. A second current citation would be ambiguous; the synthetic test `test_two_current_citations_are_ambiguous` covers that refusal and passed.

## 7. Tests

All commands run from `scripts/`. This run used Python 3.14.3 (`sys.version` 3.14.3, Clang 16.0.0). Execution 09 recorded Python 3.15.2 for its own run. No package was installed. Final run, 2026-12-24 between 23:14 and 23:18 IST, after the artifact writes. Times are the `Ran` lines.

| Command | Tests | Time | Result | Exit |
|---|---:|---:|---|---:|
| `python3 test_execution_10.py` | 15 | 0.113s | OK | 0 |
| `python3 test_execution_09.py` | 16 | 0.185s | **FAILED (failures=2)** | 1 |
| `python3 test_execution_08.py` | 26 | 78.327s | OK | 0 |
| `python3 test_execution_07.py` | 17 | 0.072s | OK | 0 |
| `python3 test_execution_06.py` | 23 | 0.114s | **FAILED (failures=2)** | 1 |
| `python3 test_execution_05.py` | 12 | 0.043s | OK | 0 |
| `python3 test_raw_census.py` | 13 | 22.159s | OK | 0 |
| `python3 test_context_assembly.py` | 14 | 0.001s | OK | 0 |
| `python3 test_execution_04.py` | 28 | 13.493s | OK | 0 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 |

**175 unique test cases; 4 failures; 0 errors.**

**Executions versus unique cases.** The table above is 175 standalone executions. The nesting Execution 09 counted is unchanged, because those suites were not edited: `test_execution_04.py` runs the Context Assembly suite (14), and `test_execution_05.py` through `test_execution_09.py` each run that suite (14) plus the synthetic census suite (12), which is 26 per suite. That is 144 nested executions. `test_execution_10.py` does not re-execute older suites. **319 executions of 175 unique cases.**

**Execution 06, preserved.** Both failing tests are the same two methods Execution 09 reported. The assertions were not edited. The order was rewritten again at 23:11:30 IST, so the live numbers moved and the tests still fail:

| Failing test | Assertion | This run |
|---|---|---|
| `test_live_protected_range_is_recorded_and_enforced` | `720 in prov["anchor_candidate_lines"]` | 720 is absent. Candidates begin 508, 582, 644, 676, 740, 770, 792, 811. |
| `test_live_policy_cannot_pull_withheld_text` | `detail["anchor_candidate_lines"][7] == 720` | the eighth candidate is 811. Execution 09 measured 778 against the previous order bytes. |

The withheld range was not re-derived, the anchor was not selected, and the withheld lines were not printed. `WITHHELD_ORDER_RANGE` in `context_assembly.py` is still `(720, 738)`.

**Execution 09, expected once a current chain exists.** `test_no_live_artifact_is_selected_as_current` expects `select_current` to raise for kind `bundle` and kind `citation`. Both subtests fail because the E10 files are current. `scripts/test_execution_09.py` was not edited. Its hash is still `ce88d240bdc5882d715bf10b833f63017dd94d4625ce1431aae0cfdefedb2ab7`. The other Execution 09 tests passed, including the named historical, unknown, and stale paths.

The Execution 10 suite is 12 synthetic lineage tests and 3 live tests. The synthetic tests cover: the path and hash come from the bytes read; the in-memory sample invents neither; a byte appended after citation is `STALE`; a missing, malformed, or escaped bundle is refused; a malformed or foreign claimed hash is refused; a citation pointed at another bundle is not current; a missing lineage field is `UNKNOWN`; unsafe checks can be current while `require_acceptance_safe` raises; a schema-1 citation stays historical; two current citations are ambiguous; generation stamps on the bundle are not copied; `main()` without `--bundle-in` writes nothing. The live tests check the ten preserved hashes, the E07/E08 classifications, and that the fresh chain is current with acceptance refused. The live test fails closed if the fresh citation is marked safe for acceptance. It was not.

Not run: `execution_gate.py`, `test_acceptance_gates_g0_g10.py`, South `run_gate.py`, medical verifiers, OCR, and any dispatch. Execution 11 was not started.

## 8. Exact files created and modified

Modified by this execution:

| Path | Before | After |
|---|---|---|
| `scripts/raw_census.py` | 52,352 bytes, `b2d4719ecad9a17bfedeab7edc7894444a7629bb874dfd7fdcc0915cf75d799b` | 55,571 bytes, 1,408 lines, `91a263e400ad24bb37fd665e57d2b6be8b7eb5157a2523ffa7f37eba5892c829` |

Created by this execution:

| Path | Bytes | Lines | SHA-256 |
|---|---:|---:|---|
| `scripts/test_execution_10.py` | 19,244 | 424 | `7f174a4f257346a7c3148966adeef4f5b693779093e44d22c628ea27cb886ae8` |
| `06_eval/context_assembly/live_request_e10.json` | 92,661 | 2,593 | `3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00` |
| `06_eval/raw_census/live_citation_sample_e10.json` | 9,018 | 283 | `f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003` |
| `06_reports/2026-12-24_ULTIMATE_EVOLUTION_EXECUTION_10.md` | this file | — | measured after write; see the seal below |

`context_assembly.py`, `artifact_inventory.py`, `test_execution_06.py`, `test_execution_09.py`, and `test_execution_08.py` were not modified.

## 9. Protected-file integrity

The 198-path baseline was compared again after the tests and before this report.

**191 unchanged. 0 removed. 7 changed. 4 created by this execution, one of which is this report and was written after the comparison.**

Changed by this execution: `scripts/raw_census.py` only.

Changed by another session, not overwritten and not reverted:

| Path | When | Before | After |
|---|---|---|---|
| `00_SOURCE_VAULT/00_INDEX.md` | 23:10:03 IST | 16,180 / `5f2b13282c75e58dd1d8cb8c83bfab7e63b6074a28711d6799f1fed7176c5ea8` | 16,968 / `0baa28468bff5494b0d755c0b48546c39c18bf728149a21b0371c442bf251a3b` |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/10_OPERATIVE_PROTOCOL_SET_2026-12-24.md` | 23:10:03 IST | 4,877 / `16be45d9ad20caf4187a26939e77d1e1a664aef0638e7752baf1288e94bb2933` | 4,995 / `8b4334089baab1b7512db28a0ddc6b735fc1af4d8d309fb53686ddce65772524` |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/11_SOURCE_FILE_MAP_2026-12-24.md` | 23:10:03 IST | 4,008 / `cd870cf34b0b6bc4ff48efe62fb3f2b12e8bb12d257d681e719fb8ad218cbfa2` | 12,492 / `44ec9f961b3cac251681c30e0ca3003e6ef77624b58f878ab8d8478ffe78d953` |
| `01_portfolio/CURRENT_LIVE_STATE.md` | 23:11:30 IST | 425,835 / `0880cdfbe258a2f7eeeb28c322bf4578a29f0b459b19e6c146da1387c4e71e9f` | 431,318 / `b974a85f304d0d89547c54778c6dbf0849f4ad80b48b12d7b0b69ff44d1883c5` |
| `01_portfolio/L2_ACTIVE_ORDER.md` | 23:11:30 IST | 192,533 / `0ea09ff4616f8e769d27be2284b6d3dcf1c00b4eed8ef5885607db2d41b2fa9b` | 198,486 / `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86` |
| `01_portfolio/project_registry.yaml` | 23:11:30 IST | 14,564 / `687c341e980db99c9ac416195a2537afffa04c6bbcd306aa6fb39d7fad1a7720` | 14,727 / `c6f21c1b7f404cdc525466a6be78c5277a1853e7c70c7e269847e119f67ad408` |

External create, also left untouched: `06_reports/2026-12-24_L2_REFOUNDATION_FULL_CORPUS_SYNTHESIS.md`, 23:11:31 IST, 11,468 bytes, SHA-256 `54db2fa8c31ef5201485180e0c8451803b48bdcb7cf31d0c42b234a46498b2b5`.

Unchanged, among the paths this order protects: `04_dispatch/TASK_CHECKPOINT_STORE.json`, `04_dispatch/SWARM_REGISTRY.json`, `06_eval/evidence_claims/claims.jsonl`, `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md`, `scripts/execution_gate.py`, `raw.md`, `raw_refined.md`, and the concerns path was not written. No claim line was appended. No Hack7 box was checked. No project repository was touched.

## 10. Remaining blockers and owner decisions

- **Freshness is not acceptance.** The new chain is current. `safe_for_acceptance` is false because the checks include BLOCKED, UNRESOLVED, NOT_RUN, and FAIL. The concerns source remains `BLOCKED` and was not repaired.
- **The withheld coordinate is still an owner decision.** The two Execution 06 assertions still expect line 720. This run measured 720 absent and the eighth candidate at 811. The range was not re-derived.
- **`generated_at` and `produced_by` were not added.** The selector does not require them. With one current citation it can select; with two it refuses as ambiguous.
- **The default command now requires `--bundle-in`.** A citation from `main()` cannot be written without a bundle file. `build_citation_sample(dict)` still exists for the Execution 08 tests, and a sample from that function has no path or hash.
- **`test_execution_09.py` still asserts that no live artifact is current.** That assertion now fails in two subtests. The file was not edited. Updating it is an owner decision.
- **External readers remain unresolved.** This clone did not contact other sessions.
- **Another session wrote during this execution.** The six files and one report in §9 are that session's. None of them was overwritten.
- **The order still has no explicit control-plane-slice clause.** This slice rests on the direct Execution 10 order.

## 11. Stop condition

This bounded slice is complete. The citation producer records the bundle path, the hash of the bytes it read, and the schema from those bytes. A new bundle and a new citation exist, the Execution 09 selector classifies both as current, and acceptance stays closed. Older artifacts keep their bytes. Execution 11 was not started.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.
Seal of the bytes above this line: 23588 bytes, SHA-256 `bd85923becffddeeece566dfadbea5eed45f6b6ea1248dfe347fb7e2a7edcc22`.
