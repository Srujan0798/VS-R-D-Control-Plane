# VS-RDCP Ultimate Evolution — Execution 11

Date of the order: 2026-12-24. Measurements in this file were taken on 2026-12-25. Component: live regression truth, revalidation of the Execution 10 chain, and drift-safe tests for the withheld-order coordinate. Status: IMPLEMENTED and TESTED. Not INDEPENDENTLY_VERIFIED. Not ACCEPTED. Not RUNNING.

Execution 09's live suite still asserted that no artifact on disk could be current. Execution 10 then produced one current bundle and one current citation, so that assertion failed for a real reason. Execution 06's two live assertions still required line 720 to be a candidate of "No agent sends", and the current order does not have that line among the candidates. This execution replaces those assertions with the contract the producers already implement. It does not change the producers, the active order, or any artifact.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | `scripts/test_execution_09.py` now tests the live Execution 10 chain by schema, check metadata, and hash-verified lineage, and it still refuses acceptance. `scripts/test_execution_06.py` now tests the recorded withheld range, the candidate-set shape, and the refusal to emit text, including a synthetic in-memory probe. `scripts/test_execution_11.py` is new and does not re-run older suites. No producer was edited. No artifact was overwritten. |
| TESTED | Eleven suites were run from `scripts/` on 2026-12-25 between 00:49:17 and 00:51:11 IST. 183 unique test cases, 327 executions including the nested re-runs, 0 failures, 0 errors. See §6. |
| INDEPENDENTLY_VERIFIED | Not granted. The test edits, the runs, and this report were produced and read inside one session. |
| RUNNING | Nothing in this slice is a process. The suites are one-shot commands. |
| ACCEPTED | Not granted. The selector returned `acceptance_granted: false` for the Execution 10 bundle and citation. `safe_for_acceptance` on that citation is false. |

## 0. Authorization basis

The active order was not edited. At the preflight, 2026-12-25 00:43:45 IST, and again at 00:51:37 IST, `01_portfolio/L2_ACTIVE_ORDER.md` was 198,486 bytes, SHA-256 `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86`, mtime 2026-12-24 23:11:30 IST, 1,364 lines. That is the same file Execution 10 assembled against. The L2 clauses Execution 10 quoted from that hash therefore still sit where Execution 10 recorded them: L77 and L126, L143–144, L225, L264, L395, and L483. This execution did not re-read those lines and did not re-derive them.

The order still has no clause that names a bounded control-plane slice. The authority for this slice is the owner's direct Execution 11 order in this session. No project repository was edited, no worker was dispatched, and no other session was contacted.

## 1. Preflight

Baseline: `/tmp/e11_preflight.json`, taken 2026-12-25 00:43:45 IST, 24 paths, before this execution's writes. `scripts/` is not git-tracked. Integrity is SHA-256.

| Path | Bytes | SHA-256 | mtime |
|---|---:|---|---|
| `01_portfolio/L2_ACTIVE_ORDER.md` | 198,486 | `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86` | 2026-12-24 23:11:30 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/10_OPERATIVE_PROTOCOL_SET_2026-12-24.md` | 4,995 | `8b4334089baab1b7512db28a0ddc6b735fc1af4d8d309fb53686ddce65772524` | 2026-12-24 23:10:03 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/11_SOURCE_FILE_MAP_2026-12-24.md` | 12,492 | `44ec9f961b3cac251681c30e0ca3003e6ef77624b58f878ab8d8478ffe78d953` | 2026-12-24 23:10:03 |
| `01_portfolio/CURRENT_LIVE_STATE.md` | 431,318 | `b974a85f304d0d89547c54778c6dbf0849f4ad80b48b12d7b0b69ff44d1883c5` | 2026-12-24 23:11:30 |
| `01_portfolio/project_registry.yaml` | 14,727 | `c6f21c1b7f404cdc525466a6be78c5277a1853e7c70c7e269847e119f67ad408` | 2026-12-24 23:11:30 |
| `01_portfolio/portfolio_state.yaml` | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | 2026-12-14 15:52:29 |
| `00_SOURCE_VAULT/00_INDEX.md` | 16,968 | `0baa28468bff5494b0d755c0b48546c39c18bf728149a21b0371c442bf251a3b` | 2026-12-24 23:10:03 |
| `04_dispatch/TASK_CHECKPOINT_STORE.json` | 53,837 | `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3` | 2026-12-17 17:50:28 |
| `04_dispatch/SWARM_REGISTRY.json` | 15,193 | `81ea150e3d7422147438457f880c7e363f183e123a6d47ce4cd5385d26c4837e` | 2026-12-15 00:48:10 |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | 2026-12-18 11:39:59 |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | 2026-12-02 10:29:22 |
| `scripts/execution_gate.py` | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | 2026-12-17 11:23:09 |
| `scripts/context_assembly.py` | 64,397 | `165e43b5384cd40324026ca2bfb6365eb6246276f91fe425511118115c009711` | 2026-12-24 02:21:35 |
| `scripts/artifact_inventory.py` | 17,016 | `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a` | 2026-12-24 16:25:32 |
| `scripts/raw_census.py` | 55,571 | `91a263e400ad24bb37fd665e57d2b6be8b7eb5157a2523ffa7f37eba5892c829` | 2026-12-24 23:09:18 |
| `scripts/test_execution_06.py` | 20,350 | `7b9fba917d1a474941b5b446f1cb1bb25fea47e919962373fcdb0a74c5bcd0c7` | 2026-12-24 02:20:40 |
| `scripts/test_execution_09.py` | 22,822 | `ce88d240bdc5882d715bf10b833f63017dd94d4625ce1431aae0cfdefedb2ab7` | 2026-12-24 16:27:47 |
| `scripts/test_execution_10.py` | 19,244 | `7f174a4f257346a7c3148966adeef4f5b693779093e44d22c628ea27cb886ae8` | 2026-12-24 23:10:28 |
| `06_eval/context_assembly/live_request_e10.json` | 92,661 | `3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00` | 2026-12-24 23:14:25 |
| `06_eval/raw_census/live_citation_sample_e10.json` | 9,018 | `f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003` | 2026-12-24 23:14:25 |
| `06_eval/context_assembly/live_request_e07.json` | 92,661 | `7f1675618f3974f113ad4d8e0d75806c3aceecfbc575473211e45f2e15aef017` | 2026-12-24 02:23:02 |
| `06_eval/raw_census/live_citation_sample_e08.json` | 10,788 | `2de62fda6642fa7f997ad6f44ebed870668cc9931a42d8f9d8854eca55b9e7a2` | 2026-12-24 10:46:19 |
| `06_reports/2026-12-24_ULTIMATE_EVOLUTION_EXECUTION_10.md` | 23,712 | `53249358448c86a1fc707ce484380b66e18dbb12d836fbd70717e7abe7cad8c7` | 2026-12-24 23:21:38 |
| `raw.md` | 7,553,796 | `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595` | 2026-12-22 23:49:27 |

At that same preflight the unmodified selector classified `live_request_e10.json` and `live_citation_sample_e10.json` as the only CURRENT bundle and the only CURRENT citation. `acceptance_granted` was false on both. The citation's `source_bundle_sha256` matched an independent hash of the bundle file. Every recorded source row that carries a hash matched disk. The concerns row was BLOCKED with no hash. The night-send pack was EXPECTED_ABSENT. No race was present at 00:43:45 IST.

`resolve_anchor` on `No agent sends` with the default unique policy and the recorded range `(720, 738)` returned status AMBIGUOUS, method `unresolved_ambiguous`, 24 candidate line numbers, text null, `line_start` null. None of the 24 lines falls inside 720–738. Line 720 is absent. The eighth candidate is 811. The candidate numbers were 508, 582, 644, 676, 740, 770, 792, 811, 824, 837, 842, 851, 856, 872, 878, 886, 892, 900, 906, 930, 937, 969, 976, 1152. No order line was printed.

`scripts/test_execution_11.py` and this report did not exist at the preflight.

## 2. Exact test changes

Producers were not edited. `context_assembly.py`, `artifact_inventory.py`, and `raw_census.py` keep the preflight hashes in §1. `WITHHELD_ORDER_RANGE` is still `(720, 738)`. No artifact was overwritten, renamed, relocated, or deleted.

### Execution 09

`test_no_live_artifact_is_selected_as_current` expected `select_current` to raise for both kinds. That assertion described the disk before Execution 10. It was replaced, in the same class and without adding a method, by `test_the_live_current_chain_is_selected_by_lineage_and_not_accepted`.

The replacement requires both of these paths to be present and classified CURRENT:

- `06_eval/context_assembly/live_request_e10.json`, schema `context-assembly-2`
- `06_eval/raw_census/live_citation_sample_e10.json`, schema `raw-oid-citation-sample-2`

It hashes the bundle file itself and requires the citation's `source_bundle_path`, `source_bundle_sha256`, and `source_bundle_schema` to match that file and `context-assembly-2`. It requires check metadata, `checks_are_not_acceptance: true`, and no `generated_at` or `produced_by`. `select_current` must return those two paths. `acceptance_granted` must be false. When `safe_for_acceptance` is not true, `require_acceptance_safe=True` must raise. If a later chain were safe for acceptance, the same test would still require `acceptance_granted` false. Currency is not acceptance.

The method count stays 16. These tests were left as they were: historical citations, the Execution 08 citation as UNKNOWN, the conditional stale check on `live_request_e07.json`, the synthetic rejections of historical, stale, unknown, malformed, and ambiguous candidates, and the no-mutation watch.

The suite fails closed if the Execution 10 chain is no longer CURRENT. It was not rewritten to expect STALE.

### Execution 06

Both live methods stayed in place. The assertions that pinned line 720 were removed. The recorded policy was not updated, and no candidate was promoted.

`test_live_protected_range_is_recorded_and_enforced` now requires `WITHHELD_ORDER_RANGE == (720, 738)`, the live `no-agent-send` provenance to record that same range, policy `unique`, and a candidate count that matches the candidate list, with first and last lines taken from that list. If the anchor is not LOCATED, the record must carry no text, no matched-text hash, and no `line_start`. The failure text does not include the record body. If it is LOCATED, the chosen span must not touch 720–738. The withheld record `pointer-medical-tail-withheld` must have null text, `citation_only` true, and the span `(720, 738)`.

`test_live_policy_cannot_pull_withheld_text` discovers candidates with the default unique policy and does not choose one. A non-unique result must stay AMBIGUOUS, ANCHOR_NOT_FOUND, or UNRESOLVED, with no text. Any live candidate whose line is inside 720–738 must, under an explicit index policy, return UNRESOLVED / `unresolved_protected_range` with no text, no hash, and no line. The current candidate set has no such line, so that loop is empty and would not by itself prove the guard. The test therefore copies the order lines in memory, overwrites line 720 with the synthetic string `No agent sends synthetic range probe`, and resolves `policy="line"`, `line=720`. That call must refuse. The original line is not asserted and is not printed. The file on disk is not written.

A safe repair was possible. The two failures were not preserved, because the replacement asserts the guard's recorded policy, the candidate-set shape, and the refusal, and it does not decide which live line is the owner's anchor.

### Execution 11

`scripts/test_execution_11.py` is a new suite of 8 tests. It does not import or re-run E01–E10. Synthetic cases use `tempfile.TemporaryDirectory`. Live cases only read.

| Test | What it requires |
|---|---|
| `test_live_e10_chain_is_current_by_lineage_and_not_accepted` | Independent hashes of the bundle and the citation; citation path, hash, and schema match the bundle; both CURRENT; selector returns them; acceptance false. If the order or the bundle hash changes during the test, the test fails and does not treat the earlier classification as stable. |
| `test_live_source_rows_match_disk_without_opening_unhashed_sources` | Every recorded source hash matches disk. Rows without a hash must be BLOCKED or EXPECTED_ABSENT. The concerns path stays BLOCKED with no hash and is not read. The night-send pack stays absent. An order-hash change during the test is a race failure. |
| `test_source_byte_change_classifies_the_citation_stale` | A temporary bundle and citation start CURRENT. After `source.md` bytes change, the bundle and the citation are STALE and selection raises. |
| `test_bundle_byte_change_classifies_the_citation_stale` | Appending a byte to the bundle file after citation classifies the citation STALE. |
| `test_missing_lineage_is_unknown` | A sample with no path or hash, and a sample whose hash is null, are UNKNOWN. Selection raises. |
| `test_malformed_lineage_is_not_current` | A non-hex hash and a 64-zero hash are STALE. A non-string path is UNKNOWN. None of them is CURRENT. |
| `test_unsafe_checks_are_current_without_acceptance` | A bundle with one PASS check downgraded to NOT_RUN can be CURRENT, and so can its citation. `acceptance_granted` is false. `require_acceptance_safe=True` raises. |
| `test_multiple_current_candidates_are_refused` | Two current bundles and two current citations raise SelectionError containing `ambiguous`. A schema-1 citation beside them stays HISTORICAL. An explicit single-path policy may name one synthetic citation and still returns `acceptance_granted` false. A policy that sets both path and hash is refused. |

No production check was downgraded to make a test pass. The unsafe-check case builds a temporary bundle and asks the unmodified selector to keep currency and refuse acceptance.

## 3. Lineage revalidation

Re-measured at 2026-12-25 00:51:37 IST, after the regression run.

| File | Bytes | SHA-256 | Classification | safe_for_acceptance |
|---|---:|---|---|---|
| `06_eval/context_assembly/live_request_e10.json` | 92,661 | `3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00` | CURRENT | false |
| `06_eval/raw_census/live_citation_sample_e10.json` | 9,018 | `f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003` | CURRENT | false |

The citation records `source_bundle_path` `06_eval/context_assembly/live_request_e10.json`, `source_bundle_sha256` equal to the bundle file hash above, and `source_bundle_schema` `context-assembly-2`. Schema of the citation is `raw-oid-citation-sample-2`. Neither file records `generated_at` or `produced_by`.

`select_current` returned those two paths. `acceptance_granted` was false. `checks_are_not_acceptance` was true. `policy_applied` was null.

Source-integrity rows on the bundle, compared with disk at 00:51:37 IST. Mismatches: none. The order hash was still `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86`.

| Recorded path | Status | Hash checked |
|---|---|---|
| `01_portfolio/L2_ACTIVE_ORDER.md` | PRESENT | matches disk |
| `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | BLOCKED | no hash recorded; file not opened |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | PRESENT | matches disk |
| `raw.md` | PRESENT | matches disk |
| `scripts/execution_gate.py` | PRESENT | matches disk |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | PRESENT | matches disk |
| `01_portfolio/portfolio_state.yaml` | PRESENT | matches disk |
| `06_reports/2026-12-18_NIGHT_SEND_PACK.md` | EXPECTED_ABSENT | file absent; no hash recorded |

No race touched the order or any hashed source between the preflight and this re-measure. Currentness of this chain is claimed for that interval only.

## 4. Freshness versus acceptance

CURRENT means the recorded schema, the check metadata, and the lineage hashes agree with disk. It does not mean the checks passed, and it does not mean the owner accepted the artifact.

The Execution 10 citation's check states, read back at 00:51:37 IST:

| Check | State |
|---|---|
| `source-path-integrity` | BLOCKED |
| `anchored-evidence-currency` | UNRESOLVED |
| `stakeholder-omission` | NOT_RUN |
| `instruction-reduction` | PASS |
| `contradiction-detection` | FAIL |
| `evidence-claim-measurement` | FAIL |
| `current-truth-promotion` | PASS |

Summary: total 7, pass 2, fail 2, not_run 1, blocked 1, unresolved 1, `safe_for_acceptance` false.

The BLOCKED check is the concerns source. That file was not opened, moved, or repaired. The night-send pack remains an expected absence.

## 5. Mutation and stale-lineage results

All eight Execution 11 tests passed in the run in §6, including the six temporary-fixture cases. The live chain was not mutated. The fixture results are:

| Case | Classification | Selection |
|---|---|---|
| Source bytes changed after a current citation | bundle STALE, citation STALE | raises for both kinds |
| Bundle bytes changed after citation | citation STALE | raises for citation |
| Missing path and hash, or a null hash | UNKNOWN | raises |
| Non-matching hash string, including a non-hex string | STALE | raises |
| Non-string bundle path | UNKNOWN | raises |
| Unsafe checks on a current chain | CURRENT | returns the citation, `acceptance_granted` false, `require_acceptance_safe` raises |
| Two current bundles and two current citations, plus one schema-1 citation | the two pairs CURRENT, the old citation HISTORICAL | raises as ambiguous unless one explicit path policy is given |

## 6. Regression

Python: 3.14.3 (`sys.version` `3.14.3 (v3.14.3:323c59a5e34, Feb 3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)]`). No package was installed. Working directory: `scripts/`. Each command was `python3 <file>`, stdout and stderr saved under `/tmp/e11_tests/`. The `Ran` lines below are those logs. Exit code was 0 for every suite.

| Command | Tests | Time | Result | Exit | Log finished (IST) |
|---|---:|---:|---|---:|---|
| `python3 test_execution_10.py` | 15 | 0.134s | OK | 0 | 00:49:18 |
| `python3 test_execution_09.py` | 16 | 0.170s | OK | 0 | 00:49:18 |
| `python3 test_execution_08.py` | 26 | 77.498s | OK | 0 | 00:50:35 |
| `python3 test_execution_07.py` | 17 | 0.066s | OK | 0 | 00:50:35 |
| `python3 test_execution_06.py` | 23 | 0.105s | OK | 0 | 00:50:36 |
| `python3 test_execution_05.py` | 12 | 0.040s | OK | 0 | 00:50:36 |
| `python3 test_raw_census.py` | 13 | 21.748s | OK | 0 | 00:50:57 |
| `python3 test_context_assembly.py` | 14 | 0.001s | OK | 0 | 00:50:58 |
| `python3 test_execution_04.py` | 28 | 13.188s | OK | 0 | 00:51:11 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 | 00:51:11 |
| `python3 test_execution_11.py` | 8 | 0.044s | OK | 0 | 00:51:11 |

**183 unique test cases; 0 failures; 0 errors.**

The unique count is the sum of those eleven `testsRun` values, each suite file counted once: 15+16+26+17+23+12+13+14+28+11+8.

**Executions versus unique cases.** Replacing a method does not change `testsRun`. `test_execution_04.py` still runs the Context Assembly suite (14). `test_execution_05.py` through `test_execution_09.py` still each run that suite (14) plus the synthetic census suite (12), which is 26 per suite. That is 14 + 130 = 144 nested executions. `test_execution_10.py` and `test_execution_11.py` do not re-execute older suites. **327 executions of 183 unique cases.**

An earlier run of only `test_execution_06.py`, `test_execution_09.py`, and `test_execution_11.py` also exited 0. It is not added to the counts above. The table is the full run.

Not run: `execution_gate.py`, `test_acceptance_gates_g0_g10.py`, South `run_gate.py`, medical verifiers, OCR, and any dispatch. Execution 12 was not started.

## 7. Protected-file integrity

The 24-path baseline was compared again at 2026-12-25 00:51:37 IST.

**21 unchanged. 0 removed. 3 changed. 2 created by this execution, one of which is this report and was written after the comparison.**

Changed by this execution:

| Path | Before | After |
|---|---|---|
| `scripts/test_execution_06.py` | 20,350 bytes, `7b9fba917d1a474941b5b446f1cb1bb25fea47e919962373fcdb0a74c5bcd0c7` | 24,411 bytes, 511 lines, `f32c1e490c1490f614a012df5444ccc2997739c98f3abd7d5c5af757fea6c8cd` |
| `scripts/test_execution_09.py` | 22,822 bytes, `ce88d240bdc5882d715bf10b833f63017dd94d4625ce1431aae0cfdefedb2ab7` | 25,312 bytes, 531 lines, `c477dd75fe21f9de60da9171b84e78b77c21ecec53e08498d2ed8a1ff2ed969d` |

Created by this execution:

| Path | Bytes | Lines | SHA-256 |
|---|---:|---:|---|
| `scripts/test_execution_11.py` | 17,549 | 376 | `f88e60c7bd31524c5f9de04c198f259a48c5a414ae0f2aed227e5d9e5de3560e` |
| `06_reports/2026-12-24_ULTIMATE_EVOLUTION_EXECUTION_11.md` | this file | — | measured after write; see the seal below |

Changed by another session, not overwritten and not reverted:

| Path | When | Before | After |
|---|---|---|---|
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/10_OPERATIVE_PROTOCOL_SET_2026-12-24.md` | 2026-12-25 00:47:43 IST | 4,995 / `8b4334089baab1b7512db28a0ddc6b735fc1af4d8d309fb53686ddce65772524` | 6,160 / `105663d2d0170abd14f669ed54eafd8b4c890cd5819ddf79f7d1097044b37404`, 64 lines |

That rewrite landed after the preflight and before the regression command. This execution read the new text once, after the tests, to see whether it changed this slice. It records a 25 Dec restoration of root transcript names and restates that L2 does not route workers. It is not a recorded source of the Execution 10 bundle. The bundle's hashed sources still matched disk, so the chain stayed CURRENT. This execution did not hash the transcript files named in that rewrite and does not adopt those byte claims. The file was not edited back.

Unchanged, among the paths this order protects: the active order, `CURRENT_LIVE_STATE.md`, `project_registry.yaml`, `portfolio_state.yaml`, the source-file map, `00_SOURCE_VAULT/00_INDEX.md`, the checkpoint store, `SWARM_REGISTRY.json`, `claims.jsonl`, the Hack7 gate, `execution_gate.py`, `raw.md`, both producers' neighbors `context_assembly.py` and `artifact_inventory.py`, `raw_census.py`, `test_execution_10.py`, `test_execution_08.py`, `live_request_e10.json`, `live_citation_sample_e10.json`, `live_request_e07.json`, `live_request_e06.json` (85,463 bytes, `f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe`), `live_citation_sample_e08.json`, and the sealed Execution 10 report (`53249358448c86a1fc707ce484380b66e18dbb12d836fbd70717e7abe7cad8c7`). The Execution 10 suite's preserved-byte test passed, so the ten historical artifacts it locks kept those bytes. No claim line was appended. No Hack7 box was checked. The concerns path was not written. No project repository was touched.

## 8. E06 coordinate decision

The owner anchor was not selected. `WITHHELD_ORDER_RANGE` was not edited. The withheld lines were not printed.

At 00:51:37 IST the live unique-policy result was still AMBIGUOUS / `unresolved_ambiguous`, 24 candidates, none inside 720–738, text null, `line_start` null, eighth candidate 811, line 720 absent. The tests now fail if the recorded constant moves off `(720, 738)`, if an unresolved anchor emits text, or if a chosen span touches that range. They do not freeze the candidate list, so a later edit of the order that moves the 24 lines does not by itself fail the suite. A later edit that places a real match inside 720–738 must be refused with no text. That refusal is what the synthetic line-720 probe already requires.

Which of the 24 lines is the owner's anchor remains an owner decision. Re-deriving 720–738 as a content coordinate also remains an owner decision. This execution only kept the recorded range and proved the guard refuses it.

## 9. Remaining blockers and owner decisions

- **Freshness is not acceptance.** The Execution 10 chain was still current at 00:51:37 IST. `safe_for_acceptance` is false. `acceptance_granted` is false. The concerns source remains BLOCKED and was not repaired.
- **The withheld coordinate is still an owner decision.** The guard is tested. The anchor is not chosen. See §8.
- **`generated_at` and `produced_by` stay off both Execution 10 files.** The selector does not require them. This execution did not add them.
- **The operative protocol set moved during this execution.** See §7. Its new transcript-byte claims were not checked here.
- **External readers remain unresolved.** This clone did not contact other sessions.
- **The order still has no explicit control-plane-slice clause.** This slice rests on the direct Execution 11 order.
- **Another session may rewrite the order after this seal.** If it does, the Execution 10 chain becomes STALE and this report's currentness claim stops at 00:51:37 IST. Do not rebuild the chain to chase the order inside this execution.

## 10. Stop condition

This bounded slice is complete. The regression suite agrees with the freshness contract, the Execution 10 lineage still matches disk, and a withheld-range drift is detectable without an owner decision. Older artifacts keep their bytes. Execution 12 was not started.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.
Seal of the bytes above this line: 24862 bytes, SHA-256 `d1d1c3495ad0ed0476af932852ec8ed58c0fca05189f2bb9b73f732516a9391f`.
