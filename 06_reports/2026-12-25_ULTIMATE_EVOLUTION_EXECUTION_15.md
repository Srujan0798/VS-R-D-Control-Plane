# VS-RDCP Ultimate Evolution — Execution 15

Date of the order: 2026-12-25. Measurements in this file were taken on 2026-12-25. Component: immutable source snapshot and race-safe generation of one context bundle and one citation sample. Status: IMPLEMENTED and TESTED. INDEPENDENTLY_VERIFIED is withheld. ACCEPTED is withheld. RUNNING is withheld.

This slice adds one orchestrator, `scripts/immutable_source_snapshot.py`. It copies the inputs the standard producers open into a private snapshot, checks every staged hash, runs `context_assembly.py` and `raw_census.py` with that snapshot as `--root`, and checks the staged hashes again. The citation is built from the bundle that snapshot produced. The producers and the selector were not edited. A matching staged snapshot is traceability of this run. It is not a reproducible build.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | `run_immutable_generation` captures the assembly inputs, stages them under `06_eval/source_snapshots/e15/<id>/`, verifies the staged hashes, calls the standard commands on that root, verifies the staged hashes after the bundle and after the citation, and sets `current_designation` to `CURRENT` only when those checks match, the citation binds that bundle, and both files classify CURRENT against the snapshot root. The live run on 2026-12-25 did that. The pair in §4 is the result. |
| TESTED | Fifteen suite files were run from `scripts/` on 2026-12-25. Their logs finished between 11:22:55 and 11:24:44 IST. 234 unique test cases, 390 executions including the nested re-runs, 0 failures, 0 errors. See §6. |
| INDEPENDENTLY_VERIFIED | Withheld. The orchestrator, the tests, the live snapshot, the regression, and this report were produced and read inside one session. |
| RUNNING | Withheld. Nothing in this slice is a process. The suites are one-shot commands. No service was started. |
| ACCEPTED | Withheld. `acceptance_granted` is false. `safe_for_acceptance` is false. `require_acceptance_safe=True` raises. The bundle's checks are not all PASS. CURRENT does not grant acceptance. |

## 0. Authorization basis

The active order was not edited and was not re-read. At 11:20:59 IST, and again at 11:27:00 IST, `01_portfolio/L2_ACTIVE_ORDER.md` was 198,486 bytes, SHA-256 `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86`, mtime 2026-12-24 23:11:30 IST. That is the same file Execution 14 measured. The anchor resolver was not re-run. No candidate was selected. `WITHHELD_ORDER_RANGE` stays `(720, 738)`. Lines 720–738 were not printed.

Authority for this slice is the owner's direct Execution 15 order in this session. A prior execution does not authorize this one. No project repository was edited, no worker was dispatched, and no other session was contacted. Execution 16 was not started.

## 1. Preflight

The gate measurement was taken at 11:20:59 IST, immediately before the live command. Drift against the expected eight-row map was empty. The same eight hashes had already matched at 11:19:07 IST. The source-vault index at 11:20:59 was 22,146 bytes, SHA-256 `91af4b2abd79df6ceff9bd8734221aba4f497bcbfcc93292dae188d8b6312d08`. These are the Execution 14 seal values for `raw.md` and the index, which had already moved during Execution 14. This slice did not write either file.

| Path | Status | Bytes | SHA-256 | mtime |
|---|---|---:|---|---|
| `01_portfolio/L2_ACTIVE_ORDER.md` | PRESENT | 198,486 | `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86` | 2026-12-24 23:11:30 |
| `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | BLOCKED | absent | none | absent |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | PRESENT | 6,576 | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` | 2026-12-15 20:58:29 |
| `raw.md` | PRESENT | 7,602,163 | `6936f339f06dda26814b4a16d5b9ef8eee0eb587eeed07c055df65d708d70def` | 2026-12-25 10:39:35 |
| `scripts/execution_gate.py` | PRESENT | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | 2026-12-17 11:23:09 |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | PRESENT | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | 2026-12-02 10:29:22 |
| `01_portfolio/portfolio_state.yaml` | PRESENT | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | 2026-12-14 15:52:29 |
| `06_reports/2026-12-18_NIGHT_SEND_PACK.md` | EXPECTED_ABSENT | absent | none | absent |
| `00_SOURCE_VAULT/00_INDEX.md` | staged, not a lineage row | 22,146 | `91af4b2abd79df6ceff9bd8734221aba4f497bcbfcc93292dae188d8b6312d08` | 2026-12-25 10:40:38 |

At that gate, these outputs were absent: `06_eval/source_snapshots/e15/`, `06_eval/source_snapshots/e15_generation_result.json`, `06_reports/2026-12-25_ULTIMATE_EVOLUTION_EXECUTION_15.md`, and `06_eval/drift_refusals`. The Execution 14 pair was still the single CURRENT pair in the live inventory. Its bytes are in §7. `safe_for_acceptance` on that pair was false.

The concerns file was not opened. The night-send path was not created. No Hack7 box was checked.

### Producer surface

Both producers already accept `--root` and refuse a write whose parent is outside that root. `context_assembly.py` is 71,597 bytes, SHA-256 `08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a`. `raw_census.py` is 58,016 bytes, SHA-256 `35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28`. The selector `scripts/artifact_inventory.py` is 17,016 bytes, SHA-256 `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a`. The Execution 14 orchestrator `scripts/source_snapshot_generation.py` is 21,457 bytes, SHA-256 `0657e16ba7aca184b8ccf6d6560ac1ea37a9292f203676b7219c00cd551cab78`. None of those four files was edited. Staging did not require a producer refactor. Passing the snapshot directory as `--root` is sufficient. That is why this slice did not stop for an architectural blocker.

## 2. Immutable snapshot

`run_immutable_generation` reads each assembly input twice. A disagreement refuses with `concurrent_source_change` and creates no snapshot. It then copies the bytes into `06_eval/source_snapshots/e15/<first 16 hex of the manifest sha256>/`, sets each staged input to mode `0444`, and hashes the copy. The snapshot id for this run is `ee633234abd0cf7d`. The manifest SHA-256 is `ee633234abd0cf7dc3bbe922950769dce2f8c5296b75b2a7f7120245a547e31b`.

The copy includes the six PRESENT lineage files, the source-vault index, `06_eval/evidence_claims/claims.jsonl`, and the claim-evidence files that exist. Absent paths stay absent: the concerns file, the 18 December night-send pack, and `05_returns/zee/L1_THEME_B_RAMP_HOLD_2026-12-17.md`. A path that is absolute, contains `..`, or resolves outside the root is refused. Duplicate paths are copied once.

The standard commands then run with cwd `scripts/` and `--root` equal to the snapshot. They read and write only inside that directory. After the bundle, and again after the citation, every staged hash is compared with the capture. The citation must bind the snapshot-relative bundle path, schema `context-assembly-2`, and the bundle's SHA-256. Both producer files are hashed before the commands and after them. A mismatch refuses `producer_changed_during_run`.

`current_designation` is `CURRENT` only when the staged hashes match before the producers, after the bundle, and after the citation; both commands return 0; the lineage comparison matches; the citation binds; the producer hashes are unchanged; both files classify CURRENT against the snapshot root; and snapshot selection returns one bundle and one citation. Any other result is `REFUSED`. A selector-CURRENT file on a refused run is moved to `snapshot/06_eval/drift_refusals/`, which is outside both inventory globs. A refusal before a producer returns deletes the partial snapshot. `acceptance_granted` stays false. `reproducible_build_proven` stays false. `traceability_is_not_reproducibility` stays true.

The live inventory globs stay non-recursive and unchanged. The Execution 15 pair is not copied into `06_eval/context_assembly/` or `06_eval/raw_census/` at the live root. `live_inventory_promotion` is `not_performed`. Putting the pair in those globs would create two CURRENT candidates beside the Execution 14 pair and would fail the unedited Execution 14 uniqueness assertion. CURRENT for this pair is a designation against the snapshot root.

### Live command

Working directory: `scripts/`. Command: `python3 immutable_source_snapshot.py --root "/Users/srujansai/Desktop/VS R&D CP" --result-out "/Users/srujansai/Desktop/VS R&D CP/06_eval/source_snapshots/e15_generation_result.json" --expect-lineage /tmp/e15_expect_lineage.json --challenge-staged-writes`.

The command printed `designation=CURRENT reason=None snapshot=06_eval/source_snapshots/e15/ee633234abd0cf7d` and exited 0. Child producer stdout was not printed. The result JSON is 6,772 bytes, SHA-256 `dac509aba99181f62aa46adbf3d8448bfecf267fb551c99e2316027d85da2869`, mtime 2026-12-25 11:21:35 IST. It has no statement, census-body, or raw-slice field.

An earlier invocation was started from the workspace root, before `scripts/` was the working directory. Python exited 2 because the module path was not there. It created no snapshot and no result file.

### Staged inputs

Every staged file with a hash matched the live file after the copy. Mode on each staged input is `0444`. The absent rows were not copied.

| Path | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `01_portfolio/L2_ACTIVE_ORDER.md` | lineage | 198,486 | `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86` |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | lineage | 6,576 | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` |
| `raw.md` | lineage | 7,602,163 | `6936f339f06dda26814b4a16d5b9ef8eee0eb587eeed07c055df65d708d70def` |
| `scripts/execution_gate.py` | lineage | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | lineage | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` |
| `01_portfolio/portfolio_state.yaml` | lineage | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` |
| `00_SOURCE_VAULT/00_INDEX.md` | relocation index | 22,146 | `91af4b2abd79df6ceff9bd8734221aba4f497bcbfcc93292dae188d8b6312d08` |
| `06_eval/evidence_claims/claims.jsonl` | claims | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` |
| `01_portfolio/project_registry.yaml` | claim evidence | 16,637 | `bfccab3618a38cb6cb3b07c80b603a571aec746ada27cb36567da843d0387936` |
| `06_reports/2026-12-18_MORNING_STATUS.md` | claim evidence | 1,742 | `fc23fc2019e99b97231a5b11a403c93a5cd123bbf09051b67e4913aca87f48bc` |
| `06_reports/2026-12-17_NIGHT_SEND_PACK.md` | claim evidence | 1,802 | `44d5767ae694fec855e27664f8960dce04dd07607fe3503863e881bee7335b1b` |

`staged_hash_before_producers`, `staged_hash_after_bundle`, and `staged_hash_after_citation` are each `match`. The bundle's eight `input_lineage` rows equal the capture, including the two null hashes for BLOCKED and EXPECTED_ABSENT. Producer hashes before and after:

| File | SHA-256 |
|---|---|
| `context_assembly.py` | `08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a` |
| `raw_census.py` | `35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28` |

`scripts/l2_owner_index/parse_raw.py` is loaded by the live census script. It was not staged. At the post-generation measurement and again at 11:27:00 IST it was 4,236 bytes, SHA-256 `06104b3c088dcbbe6b92d31998d3d93fc60f85c23b318d672bf7b29f6d587307`, mtime 2026-12-17 17:23:16 IST. The before/after producer check does not cover that file. See §8.

### Concurrent appender on the staged copies

`--challenge-staged-writes` started a second thread that tried to append to every staged input while the bundle command ran, and again while the citation command ran. The recorded total across both phases is `PermissionError` 36,498, `other` 0, `wrote` 0. The staged hashes still matched after both commands. This is a genuine concurrent write attempt against the snapshot copies during the live producers. It is not a write to the control-plane `raw.md`. The control-plane `raw.md` was only read and hashed.

## 3. Inventory and selector

The selector was not edited. Inventory discovery is still the two non-recursive globs: `06_eval/context_assembly/*.json` and `06_eval/raw_census/live_citation_sample*.json`. Extra keys are recorded and are not classification inputs. `safe_for_acceptance` is true only when every check is PASS. Zero CURRENT candidates, or more than one CURRENT candidate without exactly one of `expected_sha256` or `expected_path`, raises `SelectionError`. The freshness source remains recorded content and lineage. Filename, listing order, and mtime are not used.

At 11:27:00 IST the live inventory had one CURRENT bundle, `06_eval/context_assembly/live_request_e14.json`, and one CURRENT citation, `06_eval/raw_census/live_citation_sample_e14.json`. Both have `safe_for_acceptance` false. The Execution 15 names are absent from that inventory. Execution 06, 07, 10, and 13 bundles are STALE. `live_sample.json` and the schema-1 citations are HISTORICAL. `live_citation_sample_e08.json` is UNKNOWN. The Execution 12 bundle stays under `06_eval/context_assembly/e12/`, outside the bundle glob. `e12_citation_sample.json` stays outside the citation glob.

Against the snapshot root, the inventory has one CURRENT bundle and one CURRENT citation, the Execution 15 pair. `select_current` returns those two paths. `require_acceptance_safe=True` raises for both kinds. The exception text contains `not safe for acceptance`. It does not contain `ambiguous`. `acceptance_probe` on the live result is `refused`.

A second CURRENT candidate is still refused. `test_two_current_candidates_stay_ambiguous` builds two snapshot pairs and asserts that combining their records makes `select_current` raise `SelectionError` containing `ambiguous` for both kinds.

## 4. New artifacts

Paths below are relative to the snapshot root `06_eval/source_snapshots/e15/ee633234abd0cf7d/` unless noted. Schemas were not bumped.

| Path | Bytes | SHA-256 | Schema | Classification |
|---|---:|---|---|---|
| `06_eval/context_assembly/live_request_e15.json` | 94,394 | `0993cfe180e3e702c192ed37fe6098298d699ca2ba547d33dd8b27741f3f1ab0` | `context-assembly-2` | CURRENT |
| `06_eval/raw_census/live_citation_sample_e15.json` | 9,675 | `7196c4105ad6ca3873d45dcdda39b65cae6347a9ca43ad37417d0bd77e586f79` | `raw-oid-citation-sample-2` | CURRENT |
| `06_eval/raw_census/e15_census.json` | 8,970 | `591ebc458a3e1c8b9b7dd7dee12fcbb610f44d8d5fb1f8f7cc53cf6c7d92df28` | census side file | outside the citation glob |
| `06_eval/raw_census/e15_lookups.json` | 11,974 | `36ea70ecf800a00cc5a21956ea636d9d80f70da3fc2b58b5b06f35034dbd8a24` | lookups side file | outside the citation glob |
| `06_eval/source_snapshots/e15_generation_result.json` (live root) | 6,772 | `dac509aba99181f62aa46adbf3d8448bfecf267fb551c99e2316027d85da2869` | result record | outside both globs |

The bundle mtime is 2026-12-25 11:21:11 IST. `generated_at` is `2026-12-25T11:21:11+05:30`. `artifact_type` is `context-bundle`. `produced_by` is `context_assembly.emit_traced_bundle`. `producer_source_sha256` equals the live `context_assembly.py` hash. `traceability_is_not_reproducibility` is true. The statements list has 26 entries. Their text is not copied here. Bundle return code 0.

The citation mtime is 2026-12-25 11:21:35 IST. `artifact_type` is `citation-sample`. `produced_by` is `raw_census.build_traced_citation_from_bundle_file`. `producer_source_sha256` equals the live `raw_census.py` hash. `source_bundle_path` is `06_eval/context_assembly/live_request_e15.json`. `source_bundle_schema` is `context-assembly-2`. `source_bundle_sha256` equals the bundle hash above. `citation_binds` is true. Citation return code 0.

Check states on the snapshot bundle, re-inspected at 11:27:00 IST, and the same seven states on the snapshot citation:

| Check | State |
|---|---|
| `source-path-integrity` | BLOCKED |
| `anchored-evidence-currency` | UNRESOLVED |
| `stakeholder-omission` | NOT_RUN |
| `instruction-reduction` | PASS |
| `contradiction-detection` | FAIL |
| `evidence-claim-measurement` | FAIL |
| `current-truth-promotion` | PASS |

Seven checks: pass 2, fail 2, not_run 1, blocked 1, unresolved 1. `safe_for_acceptance` is false. `acceptance_granted` is false. The same seven states and the same counts were re-inspected on the live Execution 14 bundle and citation at 11:27:00 IST.

The census and lookups files are byte-identical to `e14_census.json` and `e14_lookups.json` because the staged `raw.md` hash is the Execution 14 seal hash. They are separate paths. The live Execution 14 files were not overwritten. Their hashes are in §7. The bundle is 94,394 bytes. The Execution 14 bundle is 94,359 bytes. The difference is the new `generated_at` and the snapshot lineage binding. Two runs from the same snapshot would still differ by the clock. This run does not prove a reproducible build.

Output mode on the four producer files is `0644`. The producers created them. The staged inputs stayed `0444`.

## 5. Race tests

The tests separate a same-thread hook from a second thread. The live control-plane `raw.md` was not the target of either.

| Test | Kind | What it holds |
|---|---|---|
| `test_staged_hashes_match_the_capture` | fixture, no race | Staged hashes equal the capture. `live_inventory_promotion` is `not_performed`. |
| `test_simulated_live_edit_during_producer_does_not_change_staged_bytes` | simulated | The hook appends to the fixture's live `raw.md` in the test thread after staging and before the producer returns. The staged hash and the recorded lineage stay on the original bytes. Designation stays CURRENT. |
| `test_simulated_edit_after_bundle_and_before_citation_keeps_the_binding` | simulated | The hook appends to the fixture's live `raw.md` in the gap between the two commands. The citation binds the staged bundle. Designation stays CURRENT. |
| `test_concurrent_write_to_live_source_during_producer_process` | genuine concurrent, fixture only | A second thread appends to the fixture's live `raw.md` while the bundle invoker sleeps 0.3s and then runs `context_assembly.py --root <snapshot>`. The test requires `writes > 0` and a larger live file. The staged hash and the recorded lineage stay on the pre-write bytes. Designation stays CURRENT. This does not write the control-plane `raw.md`. |
| `test_staged_write_during_producer_is_rejected` | genuine concurrent, fixture staged file | A second thread tries to append to the staged inputs during the producer. The test requires `PermissionError > 0` and `wrote == 0`. Designation stays CURRENT. |
| `test_staged_mismatch_refuses_current_and_skips_the_producers` | fixture | A staged-byte change before the producer refuses `staged_hash_mismatch`, calls the bundle invoker 0 times, deletes the snapshot, and does not classify CURRENT. |
| `test_missing_staged_input_refuses_current` | fixture | A removed staged input refuses `missing_staged_input`. `bundle_returncode` is null. |
| `test_citation_must_bind_the_exact_bundle` | fixture | Tampering `source_bundle_sha256` after the citation refuses `binding`. `citation_binds` is false. The would-be CURRENT file is quarantined. The snapshot inventory has no CURRENT row. |
| `test_two_current_candidates_stay_ambiguous` | fixture | Two CURRENT pairs make `select_current` raise with `ambiguous` for both kinds. |
| `test_acceptance_refusal_stays_intact` | fixture | `acceptance_granted` is false, `safe_for_acceptance` is false, `acceptance_probe` is `refused`, and `require_acceptance_safe=True` raises with `not safe for acceptance`. |
| `test_pair_stays_outside_the_live_inventory_and_a_second_snapshot_is_refused` | fixture | The pair stays outside the live globs. A result path inside the live bundle directory raises `SnapshotError` and creates no file. A second run on the same snapshot refuses `snapshot_exists`. |
| `test_preflight_mismatch_refuses_before_staging` | fixture | An expected-lineage mismatch refuses before the snapshot directory exists. |
| `test_historical_artifacts_and_producers_keep_their_bytes` | live files, read only | The pinned Execution 06, 07, 10, 12, 13, and 14 sizes and hashes match disk, as do the selector, both producers, and the Execution 14 orchestrator. |
| `test_live_e14_pair_remains_the_single_current_pair` | live inventory, read only | The live inventory still selects only the Execution 14 pair. Both are not acceptance-safe. The Execution 15 names are absent. |

The live run's appender in §2 is the same staged-file challenger as `test_staged_write_during_producer_is_rejected`, pointed at the real snapshot while the real producers ran. It is a genuine concurrent attempt. It is not an interleaved write into the control-plane `raw.md`, because the producers read the staged copy.

## 6. Regression

Python: 3.14.3 (`sys.version` `3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)]`). No package was installed. Working directory: `scripts/`. Logs: `/tmp/e15_tests/`. The shell printed `/Users/srujansai/.profile: line 1: /Users/srujansai/.cargo/env: No such file or directory` before Python started. That line is environment noise. It is not a test result.

There is no `test_execution_01.py`, `test_execution_02.py`, or `test_execution_03.py`. Those names were not invoked. Execution 01 through Execution 03 behavior remains inside the later suites. Execution 15 does not re-execute older suites inside its own file. An earlier 14-test run of `test_execution_15`, before the live pair existed, is not in this count. The official count is the run below, after the live snapshot existed.

| Command | Tests | Time | Result | Exit | Log finished (IST) |
|---|---:|---:|---|---:|---|
| `python3 -m unittest test_execution_15` | 14 | 1.658s | OK | 0 | 11:22:55 |
| `python3 -m unittest test_execution_14` | 13 | 0.113s | OK | 0 | 11:22:55 |
| `python3 -m unittest test_execution_13` | 11 | 0.129s | OK | 0 | 11:22:55 |
| `python3 -m unittest test_execution_12` | 13 | 0.060s | OK | 0 | 11:22:55 |
| `python3 -m unittest test_context_assembly` | 14 | 0.001s | OK | 0 | 11:22:55 |
| `python3 -m unittest test_raw_census` | 13 | 20.286s | OK | 0 | 11:23:16 |
| `python3 -m unittest test_execution_04` | 28 | 12.477s | OK | 0 | 11:23:28 |
| `python3 -m unittest test_execution_05` | 12 | 0.039s | OK | 0 | 11:23:28 |
| `python3 -m unittest test_execution_06` | 23 | 0.103s | OK | 0 | 11:23:29 |
| `python3 -m unittest test_execution_07` | 17 | 0.065s | OK | 0 | 11:23:29 |
| `python3 -m unittest test_execution_08` | 26 | 74.891s | OK | 0 | 11:24:44 |
| `python3 -m unittest test_execution_09` | 16 | 0.188s | OK | 0 | 11:24:44 |
| `python3 -m unittest test_execution_10` | 15 | 0.118s | OK | 0 | 11:24:44 |
| `python3 -m unittest test_execution_11` | 8 | 0.076s | OK | 0 | 11:24:44 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 | 11:24:44 |

234 unique test cases; 0 failures; 0 errors.

The unique count is the sum of those fifteen `testsRun` values, each suite file counted once: 14+13+11+13+14+13+28+12+23+17+26+16+15+8+11.

Executions versus unique cases. `test_execution_04.py` runs the Context Assembly suite (14) and `SyntheticCensusTests` (12). `test_execution_05.py` through `test_execution_09.py` each run that same pair, 26 per suite. That is 6 × 26 = 156 nested executions. `test_execution_10.py` through `test_execution_15.py` do not re-execute older suites. The parent suites that contain the nested runs exited 0, so those 156 nested executions passed. 390 executions of 234 unique cases. The Execution 14 report's 156 nested executions were left as sealed. This run measured the same parent `testsRun` values again for Execution 04 through Execution 14. This slice did not edit those suite files. No assertion in them was weakened.

Not run: `execution_gate.py` as a gate execution, South `run_gate.py`, medical verifiers, OCR, and any dispatch. Execution 16 was not started.

## 7. Protected-file integrity

Comparison time: 11:27:00 IST, after the regression and before this report existed. The eight lineage rows and the index match the 11:20:59 gate. The post-generation measurement, taken after the live command and before the regression, matched the same hashes for every path that both measurements covered.

Created by this slice:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `scripts/immutable_source_snapshot.py` | 27,448 | `b1bfaff90a9957ce17099c15bc170b0c2df2b5b8b95fc96e176162129047b02d` |
| `scripts/test_execution_15.py` | 21,813 | `8274b296289f0af735e0ad45b95508b7b4350cdf3975220c0bb2a07de822b807` |
| `06_eval/source_snapshots/e15/ee633234abd0cf7d/` | snapshot tree in §2 and §4 | manifest `ee633234abd0cf7dc3bbe922950769dce2f8c5296b75b2a7f7120245a547e31b` |
| `06_eval/source_snapshots/e15_generation_result.json` | 6,772 | `dac509aba99181f62aa46adbf3d8448bfecf267fb551c99e2316027d85da2869` |

Unchanged at 11:27:00 IST, matching the Execution 14 seal where that seal recorded them: the active order, `00A` (9,062 bytes, `269b90fe6f577edfe2d41afd49519c6d9f5fafa32837b214f96cea40759ac508`), the operating contract (8,891 bytes, `3d13ea9ad1824ef6458d8ac9878af25b0fbf411977d61162ad2a95846d1dac7b`), `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` (2,949 bytes, `52fbc209d8bc633650f4cb7dbd3ad2c624314da78c3922ad7555403a70404efb`, mtime 2026-12-24 11:16:46 IST), the operative protocol set (7,879 bytes, `b514914ac4d178809fe89606157a9a447b5476b0248e209336c0fa27ac292314`), the source-file map (12,492 bytes, `44ec9f961b3cac251681c30e0ca3003e6ef77624b58f878ab8d8478ffe78d953`), `CURRENT_LIVE_STATE.md` (435,059 bytes, `55484bfc81782a94e6be8e9deeafb57054801eb6497c29c5235053832a780612`), `project_registry.yaml` (16,637 bytes, `bfccab3618a38cb6cb3b07c80b603a571aec746ada27cb36567da843d0387936`), `portfolio_state.yaml`, the owner register, the checkpoint store (53,837 bytes, `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3`), `SWARM_REGISTRY.json` (15,193 bytes, `81ea150e3d7422147438457f880c7e363f183e123a6d47ce4cd5385d26c4837e`), `claims.jsonl` (2,738 bytes, `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1`), the Hack7 gate, `execution_gate.py`, the selector, `evidence_claims.py` (12,191 bytes, `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae`), `test_evidence_claims.py` (6,574 bytes, `e927a26a01793fe208aac2bef76869e51fd53ddfe8ded97adf60c631b7e90238`), both producers, `source_snapshot_generation.py`, `test_execution_14.py` (25,131 bytes, `922f48ee89f8a73c7e68ac26c78180a318306393caa61f7d90634578694a30a1`), `parse_raw.py`, `raw.md`, and the index.

Historical artifacts unchanged at 11:27:00 IST:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `06_eval/context_assembly/live_request_e06.json` | 85,463 | `f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe` |
| `06_eval/context_assembly/live_request_e07.json` | 92,661 | `7f1675618f3974f113ad4d8e0d75806c3aceecfbc575473211e45f2e15aef017` |
| `06_eval/context_assembly/live_request_e10.json` | 92,661 | `3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00` |
| `06_eval/context_assembly/e12/live_request_e12.json` | 94,359 | `9de37472309526687d04dd997edc328d1041cf716daea9c86d433fdb5781b88a` |
| `06_eval/context_assembly/live_request_e13.json` | 94,359 | `5ab1efc9c197d1ad10af87edee034a415eac7776090a52737a5efa528edadeda` |
| `06_eval/context_assembly/live_request_e14.json` | 94,359 | `dd7113d6d7c17191de246b5bba02ecb9a0fb5e506a26a176422bc127fcb4f9a0` |
| `06_eval/context_assembly/live_sample.json` | 79,416 | `62a2dd67f7c275431cf1f3d32b5f289ddf280ca223eac9d528736bd8a43890f2` |
| `06_eval/raw_census/live_citation_sample.json` | 3,763 | `1c75e0eb75d284cef9ba2a762a1db8346dc02901f74f68a27ed17bf95cbae754` |
| `06_eval/raw_census/live_citation_sample_e08.json` | 10,788 | `2de62fda6642fa7f997ad6f44ebed870668cc9931a42d8f9d8854eca55b9e7a2` |
| `06_eval/raw_census/live_citation_sample_e10.json` | 9,018 | `f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003` |
| `06_eval/raw_census/e12_citation_sample.json` | 9,648 | `ce390a684510d0ba37853b8ef59b0a4b40607936a3d73fdfaa3b0a62957d654f` |
| `06_eval/raw_census/live_citation_sample_e13.json` | 9,640 | `d9716b764ee14d76e632a40c8f805a499b69a66bfab9e1db8ce2f9c6dd0bc34a` |
| `06_eval/raw_census/live_citation_sample_e14.json` | 9,640 | `a6266a02acb9253743347f8518774c75fea42b50197718a9306f2413f1bbd0b7` |
| `06_eval/raw_census/e13_census.json` | 8,970 | `d352d9287bee1c14b5272d7e585d5a89445bfc0aa70d85037ae035bfafa19188` |
| `06_eval/raw_census/e13_lookups.json` | 11,974 | `e01ab036315e77f185c2d3bd861214b0677772a5a35e555ac346ddb26bed2b50` |
| `06_eval/raw_census/e14_census.json` | 8,970 | `591ebc458a3e1c8b9b7dd7dee12fcbb610f44d8d5fb1f8f7cc53cf6c7d92df28` |
| `06_eval/raw_census/e14_lookups.json` | 11,974 | `36ea70ecf800a00cc5a21956ea636d9d80f70da3fc2b58b5b06f35034dbd8a24` |
| `06_eval/source_snapshots/e14_generation_result.json` | 6,493 | `2e877ee9a989fa60efb05dc3a27e9b55d880f06b8049275ea35c73d9aa5b20d4` |

Reports unchanged: Execution 09 (23,488 bytes, `7c3ee7ef353efebd2a09cbec521fac8f4987a831875c1ac76e08e0baaa8afbfa`), Execution 10 (23,712 bytes, `53249358448c86a1fc707ce484380b66e18dbb12d836fbd70717e7abe7cad8c7`), Execution 11 (24,986 bytes, `60ba2a34ca7d742f326817e4f4bbaa5a33d6cf88b797acd67a40841565e2f18e`), Execution 12 (`06_reports/2026-12-25_ULTIMATE_EVOLUTION_EXECUTION_12.md`, 30,775 bytes, `cdc67cdc865372b831866161aae48c92429d70c01293af23c5d3cba458b26c49`), Execution 13 (36,909 bytes, `21d5becd286cbf77e8073d6bbe4c2eb858c15efab058f8ebb2372f2c8e064ba8`), Execution 14 (33,883 bytes, `0b6349761a39d92214e90557f48e59e77b74f92ef6c187ea71204b06c1b55c06`).

The concerns path was still absent. The 18 December night-send pack was still absent. `06_eval/drift_refusals` at the live root was still absent. No claim line was appended. No Hack7 box was checked. The operative protocol file was re-hashed and matches the hash above. Its prose was not adopted as authority. `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` remains the 2,949-byte file. No project repository was touched.

This report is the next file. Its hash is the seal below.

## 8. What remains unresolved

- The owner anchor was not re-measured and was not selected. The order bytes match the Execution 14 measurement. `WITHHELD_ORDER_RANGE` stays `(720, 738)`. Lines 720–738 were not printed.
- The concerns source remains BLOCKED. The path is absent. It was not opened, repaired, or moved.
- `raw.md` and the source-vault index did not move during this slice. They remain at the Execution 14 seal hashes. This slice did not write them. A later move of the live `raw.md` does not change the staged copy. The Execution 15 pair stays classified against that frozen snapshot. It was not promoted into the live inventory, so the live CURRENT pair remains the Execution 14 pair for as long as the live lineage hashes match that pair.
- The census and lookups bytes match the Execution 14 side files because the staged `raw.md` matches. That equality is content equality of separate paths. It is not a second write of the Execution 14 files.
- `generated_at` is part of the bundle. A second generation from the same snapshot would not be byte-identical. `reproducible_build_proven` is false. `traceability_is_not_reproducibility` is true. This report does not claim a reproducible build.
- The producer processes execute the live scripts. The snapshot does not contain a copy of `context_assembly.py`, `raw_census.py`, or `parse_raw.py`. The two producer files were hashed before and after this run and matched. A change that landed after the first hash and was restored before the second hash would not be visible. `parse_raw.py` is outside that pair of hashes. Its bytes were unchanged at the post-generation measurement and at 11:27:00 IST. That is not a mid-read hash of the module the census imported.
- The live appender proved that staged inputs at mode `0444` rejected concurrent appends during this run. It did not interleave a writer into the control-plane `raw.md`. The overlapping writer against a live source file is the fixture test in §5.
- CURRENT does not grant acceptance. The seven check states in §4 stand. `require_acceptance_safe=True` still raises.
- The Execution 10, 12, and 13 chains stay on the classifications the live inventory recorded at 11:27:00 IST. Their bytes were not rebuilt.
- Independent verification is withheld. See the status table.
- Acceptance is withheld. See the status table.
- Nothing is running. See the status table.
- External readers remain unresolved. This session did not contact other sessions.
- Authority for this slice is the direct Execution 15 order. The order file was not re-read to search it.

## 9. Stop condition

This bounded slice is complete. One immutable snapshot workflow stages the assembly inputs, runs the standard bundle command and the standard citation command on that snapshot only, and refuses CURRENT when a staged hash, the lineage, the binding, or the snapshot classification fails. The live run's three staged-hash checks matched. The new pair is CURRENT against the snapshot root and is absent from the live inventory. The live inventory's single CURRENT pair remains the Execution 14 pair. Acceptance remains refused. Execution 16 was not started.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.
Seal of the bytes above this line: 33726 bytes, SHA-256 `e728f2a38cc1ac8f3540ec4db17f51e2789f0dc55346a20faaa6fca4faabb4ec`.
