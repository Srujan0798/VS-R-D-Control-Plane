# VS-RDCP Ultimate Evolution — Execution 14

Date of the order: 2026-12-25. Measurements in this file were taken on 2026-12-25. Component: source-drift-safe generation and evidence-pair consistency for one context bundle and one citation sample. Status: IMPLEMENTED and TESTED. INDEPENDENTLY_VERIFIED is withheld. ACCEPTED is withheld. RUNNING is withheld.

This slice adds one orchestrator, `scripts/source_snapshot_generation.py`, that calls the existing standard commands between source snapshots. It writes a new Execution 14 pair. It leaves the Execution 10, Execution 12, and Execution 13 artifact bytes in place. The two producers and the selector were not edited. A matching source snapshot is traceability of the eight lineage rows across this run. It is not a reproducible build.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | `run_drift_safe_generation` captures the eight-row snapshot, calls `context_assembly.py` and `raw_census.py`, checks the snapshot after the bundle, after the gap before the citation, and after the citation, and sets `current_designation` to `CURRENT` only when those snapshots match and the citation binds that bundle. The live run on 2026-12-25 did that. The pair in §4 is the result. |
| TESTED | Fourteen suite files were run from `scripts/` on 2026-12-25. Their logs finished between 10:41:49 and 10:43:45 IST. 220 unique test cases, 376 executions including the nested re-runs, 0 failures, 0 errors. See §6. |
| INDEPENDENTLY_VERIFIED | Withheld. The orchestrator, the tests, the live pair, the regression, and this report were produced and read inside one session. |
| RUNNING | Withheld. Nothing in this slice is a process. The suites are one-shot commands. No service was started. |
| ACCEPTED | Withheld. `acceptance_granted` is false. `safe_for_acceptance` is false. `require_acceptance_safe=True` raises. The bundle's checks are not all PASS. CURRENT does not grant acceptance. |

## 0. Authorization basis

The active order was not edited and was not re-read. At the preflight and again at 10:45:21 IST, `01_portfolio/L2_ACTIVE_ORDER.md` was 198,486 bytes, SHA-256 `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86`, mtime 2026-12-24 23:11:30 IST. That is the same file Execution 13 measured. The anchor resolver was not re-run. No candidate was selected. `WITHHELD_ORDER_RANGE` stays `(720, 738)`. Lines 720–738 were not printed.

Authority for this slice is the owner's direct Execution 14 order in this session. A prior execution does not authorize this one. No project repository was edited, no worker was dispatched, and no other session was contacted.

## 1. Preflight

Baseline: `/tmp/e14_preflight.json`, 58 rows, taken before this execution's writes. The table below is that baseline for the paths this slice watched. A later comparison is in §7.

| Path | Bytes | SHA-256 | mtime |
|---|---:|---|---|
| `01_portfolio/L2_ACTIVE_ORDER.md` | 198,486 | `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86` | 2026-12-24 23:11:30 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` | 9,062 | `269b90fe6f577edfe2d41afd49519c6d9f5fafa32837b214f96cea40759ac508` | 2026-12-23 09:08:50 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00_GOVERNING_FINAL_OPERATING_CONTRACT.md` | 8,891 | `3d13ea9ad1824ef6458d8ac9878af25b0fbf411977d61162ad2a95846d1dac7b` | 2026-12-23 09:08:50 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` | 2,949 | `52fbc209d8bc633650f4cb7dbd3ad2c624314da78c3922ad7555403a70404efb` | 2026-12-24 11:16:46 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/10_OPERATIVE_PROTOCOL_SET_2026-12-24.md` | 7,879 | `b514914ac4d178809fe89606157a9a447b5476b0248e209336c0fa27ac292314` | 2026-12-25 02:28:21 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/11_SOURCE_FILE_MAP_2026-12-24.md` | 12,492 | `44ec9f961b3cac251681c30e0ca3003e6ef77624b58f878ab8d8478ffe78d953` | 2026-12-24 23:10:03 |
| `01_portfolio/CURRENT_LIVE_STATE.md` | 435,059 | `55484bfc81782a94e6be8e9deeafb57054801eb6497c29c5235053832a780612` | 2026-12-25 05:36:08 |
| `01_portfolio/project_registry.yaml` | 16,637 | `bfccab3618a38cb6cb3b07c80b603a571aec746ada27cb36567da843d0387936` | 2026-12-25 05:36:08 |
| `01_portfolio/portfolio_state.yaml` | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | 2026-12-14 15:52:29 |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | 6,576 | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` | present at preflight |
| `00_SOURCE_VAULT/00_INDEX.md` | 20,487 | `1dd245ca4a45f200abf3e47a6836fdd081a6f4fea6437e002e6c8ad3a5c08d78` | 2026-12-25 10:19:14 |
| `04_dispatch/TASK_CHECKPOINT_STORE.json` | 53,837 | `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3` | 2026-12-17 17:50:28 |
| `04_dispatch/SWARM_REGISTRY.json` | 15,193 | `81ea150e3d7422147438457f880c7e363f183e123a6d47ce4cd5385d26c4837e` | 2026-12-15 00:48:10 |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | 2026-12-18 11:39:59 |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | 2026-12-02 10:29:22 |
| `scripts/execution_gate.py` | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | 2026-12-17 11:23:09 |
| `scripts/artifact_inventory.py` | 17,016 | `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a` | 2026-12-24 16:25:32 |
| `scripts/context_assembly.py` | 71,597 | `08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a` | 2026-12-25 10:02:10 |
| `scripts/raw_census.py` | 58,016 | `35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28` | 2026-12-25 10:02:10 |
| `raw.md` | 7,598,411 | `f6777eaa7759fe7ac027869b58eefa631fa5d41006ac2cf7faedbe8fd5d692a6` | 2026-12-25 10:17:16 |
| `06_eval/context_assembly/live_request_e13.json` | 94,359 | `5ab1efc9c197d1ad10af87edee034a415eac7776090a52737a5efa528edadeda` | 2026-12-25 10:05:32 |
| `06_eval/raw_census/live_citation_sample_e13.json` | 9,640 | `d9716b764ee14d76e632a40c8f805a499b69a66bfab9e1db8ce2f9c6dd0bc34a` | 2026-12-25 10:05:57 |
| `06_eval/context_assembly/live_request_e10.json` | 92,661 | `3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00` | 2026-12-24 23:14:25 |
| `06_eval/raw_census/live_citation_sample_e10.json` | 9,018 | `f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003` | 2026-12-24 23:14:25 |
| `06_eval/context_assembly/e12/live_request_e12.json` | 94,359 | `9de37472309526687d04dd997edc328d1041cf716daea9c86d433fdb5781b88a` | 2026-12-25 09:29:36 |
| `06_eval/raw_census/e12_citation_sample.json` | 9,648 | `ce390a684510d0ba37853b8ef59b0a4b40607936a3d73fdfaa3b0a62957d654f` | 2026-12-25 09:29:36 |

`scripts/source_snapshot_generation.py`, `scripts/test_execution_14.py`, the Execution 14 outputs in §4, and this report did not exist at the preflight. `scripts/drift_safe_generation.py` was absent and is still absent. The concerns path `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` was absent. `06_reports/2026-12-18_NIGHT_SEND_PACK.md` was absent. Neither file was opened.

The Execution 13 pair was already STALE at the preflight. Its recorded `raw.md` hash is the older Execution 13 emission hash. Disk at the preflight was `f6777eaa7759fe7ac027869b58eefa631fa5d41006ac2cf7faedbe8fd5d692a6`. The Execution 13 bytes above were preserved. They still match at 10:45:21 IST.

### Source drift before generation

At 10:39 IST, immediately before the live command, `raw.md` was no longer the preflight file. A two-second size and mtime check was stable.

| When | Bytes | SHA-256 | mtime |
|---|---:|---|---|
| Preflight | 7,598,411 | `f6777eaa7759fe7ac027869b58eefa631fa5d41006ac2cf7faedbe8fd5d692a6` | 2026-12-25 10:17:16 |
| Stable check, then the generation snapshot | 7,602,163 | `6936f339f06dda26814b4a16d5b9ef8eee0eb587eeed07c055df65d708d70def` | 2026-12-25 10:39:35 |
| After the regression, 10:45:21 IST | 7,602,163 | `6936f339f06dda26814b4a16d5b9ef8eee0eb587eeed07c055df65d708d70def` | 2026-12-25 10:39:35 |

The delta from the preflight file is 3,752 bytes. This slice did not open `raw.md`, did not print it, and did not write it. The generation snapshot used the 10:39:35 bytes. Concerns stayed BLOCKED. The order hash stayed the same. The Execution 14 destinations were absent. The live command was started once.

The source-vault index is not one of the eight lineage rows. At the preflight it was 20,487 bytes, SHA-256 `1dd245ca4a45f200abf3e47a6836fdd081a6f4fea6437e002e6c8ad3a5c08d78`, mtime 2026-12-25 10:19:14. At 10:45:21 IST it was 22,146 bytes, SHA-256 `91af4b2abd79df6ceff9bd8734221aba4f497bcbfcc93292dae188d8b6312d08`, mtime 2026-12-25 10:40:38. The concerns path was still absent, so that catalog edit did not make `build_live_request` open a concerns file. The eight-row comparison does not treat an index-only change as source drift.

### Anchor and concerns

This execution did not re-run the anchor resolver. The order bytes are the hash in the table above. `WITHHELD_ORDER_RANGE` stays `(720, 738)`. Lines 720–738 were not printed. The concerns source remains BLOCKED. The path is absent. It was not opened.

`05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` remains 2,949 bytes, SHA-256 `52fbc209d8bc633650f4cb7dbd3ad2c624314da78c3922ad7555403a70404efb`, mtime 2026-12-24 11:16:46. The operative protocol set was not used as authority for this slice.

## 2. Source-drift-safe generation

The new module is `scripts/source_snapshot_generation.py`, 548 lines, 21,457 bytes, SHA-256 `0657e16ba7aca184b8ccf6d6560ac1ea37a9292f203676b7219c00cd551cab78`, mtime 2026-12-25 10:36:30. The tests are `scripts/test_execution_14.py`, 557 lines, 25,131 bytes, SHA-256 `922f48ee89f8a73c7e68ac26c78180a318306393caa61f7d90634578694a30a1`, mtime 2026-12-25 10:39:53.

`LINEAGE_RELATIVE_PATHS` is the same eight paths `build_live_request` passes to `resolve_source_path`. The order path and the concerns path are the producer constants `SOURCE_ORDER_PATH` and `CONCERNS_PATH`. The other six paths are the quoted strings in that function. `capture_source_snapshot` keeps `{path, status, sha256}` only.

`run_drift_safe_generation` does the following, in order:

1. Refuses a destination outside the root, a protected historical path, or a destination that already exists. No command runs in those cases.
2. Captures snapshot S0.
3. Runs the bundle invoker. The default invoker is `python3 context_assembly.py --root --out`, with the working directory `scripts/`.
4. Captures the snapshot again. If it differs from S0, the citation command is not called. If the new bundle would classify CURRENT, that file is moved to `06_eval/drift_refusals/`, which is outside both inventory globs. A bundle the selector already calls STALE stays where it was written.
5. Compares the bundle's `input_lineage` with S0. Missing, malformed, unknown, or stale lineage refuses designation. A would-be CURRENT bundle is quarantined the same way.
6. Captures the snapshot again before the citation. If it differs from S0, the citation command is not called.
7. Runs the citation invoker. The default invoker is `python3 raw_census.py` with `--bundle-in` set to the bundle this run just wrote, plus the census, lookup, and citation destinations.
8. Captures the snapshot again. The citation must name that bundle path, schema `context-assembly-2`, and the bundle file's SHA-256, and its own `input_lineage` must be that one row. Schema of the citation stays `raw-oid-citation-sample-2`.
9. Sets `current_designation` to `CURRENT` only when every snapshot equals S0, the citation binds, both files classify CURRENT, and `select_current` returns exactly those two paths with no policy argument. `acceptance_granted` stays false. `require_acceptance_safe=True` is attempted and must raise. If that call is allowed, designation is refused.
10. If more than one CURRENT candidate exists, selection stays ambiguous and designation is refused. No implicit `expected_path` is applied.

The process exit code is 0 only when designation is CURRENT. A refusal exits 2. One live attempt was made. The same output paths were not reused.

The standard commands still write inside their own processes. A check cannot be inserted into the middle of `context_assembly.py` reading `raw.md` without editing that producer. The tested drift-during-bundle case is a fixture change after S0 and before the in-process producer returns. A byte race overlapping the producer's read of the live file was not instrumented. See §8.

Provenance on the artifacts is still the Execution 12 contract, stamped by the producers: `generated_at`, `produced_by`, `producer_source_path`, `producer_source_sha256`, `artifact_type`, `artifact_schema`, `traceability_is_not_reproducibility` (true), and `input_lineage`. The orchestrator does not add a second stamp. `traceability_is_not_reproducibility` on the generation result is true. Snapshot equality, producer provenance, and a reproducible build are three different claims. This report makes the first two for this run. It does not make the third.

The live command, from `scripts/`, was:

`python3 source_snapshot_generation.py --root "/Users/srujansai/Desktop/VS R&D CP" --bundle-out ".../06_eval/context_assembly/live_request_e14.json" --census-out ".../06_eval/raw_census/e14_census.json" --lookups-out ".../06_eval/raw_census/e14_lookups.json" --citation-out ".../06_eval/raw_census/live_citation_sample_e14.json" --result-out ".../06_eval/source_snapshots/e14_generation_result.json"`

Stdout was one line: `designation=CURRENT reason=None snapshot_consistent=true`. Stderr was 0 bytes. The process exit code was 0. The child return codes recorded in the result are 0 and 0. Child stdout was captured inside the orchestrator and was not stored. The result file is outside both inventory globs.

## 3. Inventory and selector

`scripts/artifact_inventory.py` stays 17,016 bytes, SHA-256 `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a`. Its globs were not widened. Bundles remain `06_eval/context_assembly/*.json`. Citations remain `06_eval/raw_census/live_citation_sample*.json`. Both are non-recursive.

`live_request_e14.json` matches the bundle glob. `live_citation_sample_e14.json` matches the citation glob. `e14_census.json` and `e14_lookups.json` do not match the citation glob. The result JSON lives under `06_eval/source_snapshots/` and matches neither glob. The Execution 12 paths stay outside both globs.

After the live run, `inventory()` returned 16 records. The only CURRENT bundle was `live_request_e14.json`. The only CURRENT citation was `live_citation_sample_e14.json`.

| Kind | Classification | Path |
|---|---|---|
| bundle | STALE | `06_eval/context_assembly/live_request_e06.json` |
| bundle | STALE | `06_eval/context_assembly/live_request_e07.json` |
| bundle | STALE | `06_eval/context_assembly/live_request_e10.json` |
| bundle | STALE | `06_eval/context_assembly/live_request_e13.json` |
| bundle | CURRENT | `06_eval/context_assembly/live_request_e14.json` |
| bundle | HISTORICAL | `06_eval/context_assembly/live_sample.json` |
| citation | HISTORICAL | `06_eval/raw_census/live_citation_sample.json` |
| citation | HISTORICAL | `06_eval/raw_census/live_citation_sample_e04.json` |
| citation | HISTORICAL | `06_eval/raw_census/live_citation_sample_e05.json` |
| citation | HISTORICAL | `06_eval/raw_census/live_citation_sample_e05_r2.json` |
| citation | HISTORICAL | `06_eval/raw_census/live_citation_sample_e06.json` |
| citation | HISTORICAL | `06_eval/raw_census/live_citation_sample_e07.json` |
| citation | UNKNOWN | `06_eval/raw_census/live_citation_sample_e08.json` |
| citation | STALE | `06_eval/raw_census/live_citation_sample_e10.json` |
| citation | STALE | `06_eval/raw_census/live_citation_sample_e13.json` |
| citation | CURRENT | `06_eval/raw_census/live_citation_sample_e14.json` |

`select_current` with no policy returns those two CURRENT paths. `freshness_source` is `recorded content and lineage only; no filename, listing or timestamp was used`. `policy_applied` is null. `acceptance_granted` is false. `checks_are_not_acceptance` is true. `safe_for_acceptance` is false. `require_acceptance_safe=True` raises `SelectionError`.

A filename or a timestamp was not used as freshness. Two CURRENT candidates remain ambiguous unless the caller passes exactly one of `expected_path` or `expected_sha256`. That behavior is the existing selector. This slice did not change it. The synthetic test covers the ambiguous case on a temporary root. The live inventory had one CURRENT candidate for each kind, so no policy was required.

## 4. New artifacts

Emitted 2026-12-25. Destinations were absent before the command. No earlier artifact path was overwritten. `06_eval/drift_refusals/` was not created. `quarantined` is empty.

| Path | Bytes | SHA-256 | mtime |
|---|---:|---|---|
| `06_eval/context_assembly/live_request_e14.json` | 94,359 | `dd7113d6d7c17191de246b5bba02ecb9a0fb5e506a26a176422bc127fcb4f9a0` | 2026-12-25 10:40:52 |
| `06_eval/raw_census/live_citation_sample_e14.json` | 9,640 | `a6266a02acb9253743347f8518774c75fea42b50197718a9306f2413f1bbd0b7` | 2026-12-25 10:41:17 |
| `06_eval/raw_census/e14_census.json` | 8,970 | `591ebc458a3e1c8b9b7dd7dee12fcbb610f44d8d5fb1f8f7cc53cf6c7d92df28` | 2026-12-25 10:41:17 |
| `06_eval/raw_census/e14_lookups.json` | 11,974 | `36ea70ecf800a00cc5a21956ea636d9d80f70da3fc2b58b5b06f35034dbd8a24` | 2026-12-25 10:41:17 |
| `06_eval/source_snapshots/e14_generation_result.json` | 6,493 | `2e877ee9a989fa60efb05dc3a27e9b55d880f06b8049275ea35c73d9aa5b20d4` | 2026-12-25 10:41:17 |

Bundle provenance: schema `context-assembly-2`, `artifact_type` `context-bundle`, `produced_by` `context_assembly.emit_traced_bundle`, `producer_source_path` `scripts/context_assembly.py`, `producer_source_sha256` `08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a`, `generated_at` `2026-12-25T10:40:52+05:30`, `traceability_is_not_reproducibility` true. The statement count is 26. Statement text is not copied here. `input_lineage` is the eight-row snapshot in §5.

Citation provenance: schema `raw-oid-citation-sample-2`, `artifact_type` `citation-sample`, `produced_by` `raw_census.build_traced_citation_from_bundle_file`, `producer_source_path` `scripts/raw_census.py`, `producer_source_sha256` `35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28`, `generated_at` `2026-12-25T10:40:52+05:30`, `traceability_is_not_reproducibility` true. `source_bundle_path` is `06_eval/context_assembly/live_request_e14.json`. `source_bundle_schema` is `context-assembly-2`. `source_bundle_sha256` is `dd7113d6d7c17191de246b5bba02ecb9a0fb5e506a26a176422bc127fcb4f9a0`. `input_lineage` is that one row. The citation file's mtime is 10:41:17 because the producer stamps the sample before `live_outputs` reads `raw.md`. The stamp is not freshness.

The generation result records `current_designation` `CURRENT`, `snapshot_consistent` true, `bundle_lineage_comparison` `match`, `citation_binds` true, `bundle_returncode` 0, `citation_returncode` 0, `acceptance_probe` `refused`, `acceptance_granted` false, and `refusal_reason` null. `selection.bundle.selected_path` and `selection.citation.selected_path` are the two paths above.

Bundle check states, from `inspect_artifact` after the run:

| Check | State |
|---|---|
| source-path-integrity | BLOCKED |
| anchored-evidence-currency | UNRESOLVED |
| stakeholder-omission | NOT_RUN |
| instruction-reduction | PASS |
| contradiction-detection | FAIL |
| evidence-claim-measurement | FAIL |
| current-truth-promotion | PASS |

Seven checks: 2 PASS, 2 FAIL, 1 NOT_RUN, 1 BLOCKED, 1 UNRESOLVED. The citation carries the same check states. `safe_for_acceptance` is false on both. `checks_are_not_acceptance` is true. Classification is CURRENT because the recorded lineage matches disk and the citation binds a CURRENT parent. That classification does not accept the artifact.

## 5. Source snapshot consistency

All four snapshots in `e14_generation_result.json` are equal: before the bundle, after the bundle, before the citation, and after the citation. `snapshot_consistent` is true. The bundle's `input_lineage` equals that snapshot. A fresh snapshot taken after the run, while the regression was being prepared, equalled it as well. At 10:45:21 IST `raw.md` was still the hash in the fourth row.

| Path | Status | SHA-256 |
|---|---|---|
| `01_portfolio/L2_ACTIVE_ORDER.md` | PRESENT | `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86` |
| `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | BLOCKED | null |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | PRESENT | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` |
| `raw.md` | PRESENT | `6936f339f06dda26814b4a16d5b9ef8eee0eb587eeed07c055df65d708d70def` |
| `scripts/execution_gate.py` | PRESENT | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | PRESENT | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` |
| `01_portfolio/portfolio_state.yaml` | PRESENT | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` |
| `06_reports/2026-12-18_NIGHT_SEND_PACK.md` | EXPECTED_ABSENT | null |

Post-run source hashes at 10:45:21 IST match this table for every hashed row. Concerns is still absent. The night-send pack is still absent. The index hash in §1 is outside this table.

## 6. Regression

Python: 3.14.3 (`sys.version` `3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)]`). No package was installed. Working directory: `scripts/`. Logs: `/tmp/e14_tests/`. The shell printed `/Users/srujansai/.profile: line 1: /Users/srujansai/.cargo/env: No such file or directory` before Python started. That line is environment noise. It is not a test result.

There is no `test_execution_01.py`, `test_execution_02.py`, or `test_execution_03.py`. Those names were not invoked. Execution 01 through Execution 03 behavior remains inside the later suites. Execution 14 does not re-execute older suites inside its own file.

| Command | Tests | Time | Result | Exit | Log finished (IST) |
|---|---:|---:|---|---:|---|
| `python3 -m unittest test_execution_14` | 13 | 0.121s | OK | 0 | 10:41:49 |
| `python3 -m unittest test_execution_13` | 11 | 0.137s | OK | 0 | 10:41:49 |
| `python3 -m unittest test_execution_12` | 13 | 0.107s | OK | 0 | 10:41:49 |
| `python3 -m unittest test_context_assembly` | 14 | 0.001s | OK | 0 | 10:41:49 |
| `python3 -m unittest test_raw_census` | 13 | 21.251s | OK | 0 | 10:42:11 |
| `python3 -m unittest test_execution_04` | 28 | 13.438s | OK | 0 | 10:42:24 |
| `python3 -m unittest test_execution_05` | 12 | 0.046s | OK | 0 | 10:42:24 |
| `python3 -m unittest test_execution_06` | 23 | 0.121s | OK | 0 | 10:42:24 |
| `python3 -m unittest test_execution_07` | 17 | 0.077s | OK | 0 | 10:42:25 |
| `python3 -m unittest test_execution_08` | 26 | 80.216s | OK | 0 | 10:43:45 |
| `python3 -m unittest test_execution_09` | 16 | 0.248s | OK | 0 | 10:43:45 |
| `python3 -m unittest test_execution_10` | 15 | 0.138s | OK | 0 | 10:43:45 |
| `python3 -m unittest test_execution_11` | 8 | 0.090s | OK | 0 | 10:43:45 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 | 10:43:45 |

220 unique test cases; 0 failures; 0 errors.

The unique count is the sum of those fourteen `testsRun` values, each suite file counted once: 13+11+13+14+13+28+12+23+17+26+16+15+8+11.

Executions versus unique cases. `test_execution_04.py` runs the Context Assembly suite (14) and `SyntheticCensusTests` (12). `test_execution_05.py` through `test_execution_09.py` each run that same pair, 26 per suite. That is 6 × 26 = 156 nested executions. `test_execution_10.py` through `test_execution_14.py` do not re-execute older suites. The parent suites that contain the nested runs exited 0, so those 156 nested executions passed. 376 executions of 220 unique cases. The Execution 13 report's 156 nested executions were left as sealed. This run measured the same nesting again because those suite files were not edited.

`SnapshotGenerationTests` (10) and `LivePairTests` (3) cover the required cases:

| Test | What it holds |
|---|---|
| `test_standard_cli_designates_one_pair_and_binds_the_citation` | In-process standard commands on a temporary root designate CURRENT when the snapshots match. The citation binds path, schema, and SHA-256. `acceptance_probe` is `refused`. |
| `test_drift_before_the_bundle_command_refuses_current` | A fixture source change after S0 and before the producer returns yields `bundle_stale`. The citation command is not called. A would-be CURRENT file is quarantined. Inventory has no CURRENT row. |
| `test_drift_between_bundle_and_citation_does_not_cite` | A change after the bundle and before the citation yields `between_stale`. The citation command is not called. The bundle stays in place and classifies STALE. |
| `test_drift_after_both_outputs_is_not_current` | A change after both outputs yields `citation_stale`. Both files classify STALE. `select_current` raises. |
| `test_existing_output_is_left_untouched` | An existing destination is refused before any command. Its bytes stay put. |
| `test_protected_destination_is_refused_before_a_command` | An Execution 13 destination raises `SnapshotError` before a command. |
| `test_default_cli_on_an_empty_root_writes_nothing` | The default subprocess on an empty root returns `bundle_command_failed` and writes nothing. |
| `test_lineage_shapes_refuse_designation` | Missing, malformed, and unknown lineage are named defects. A stale comparison refuses. A wrong recorded hash, an empty lineage, and an unknown status each refuse designation. |
| `test_two_current_candidates_stay_ambiguous` | Two CURRENT bundles raise `SelectionError` containing `ambiguous`. `expected_path` selects one. Acceptance stays refused. |
| `test_historical_e10_e12_and_e13_bytes_are_unchanged` | The pinned Execution 10, Execution 12, and Execution 13 sizes and hashes match disk, as do the selector and both producer hashes. |
| `test_e13_pair_stays_stale_when_its_recorded_source_has_moved` | Both Execution 13 artifacts classify STALE while a recorded hashed source differs from disk. |
| `test_live_e14_pair_is_the_single_current_pair_and_is_not_accepted` | The live pair is the single CURRENT inventory candidate, the citation binds, `input_lineage` equals a fresh snapshot, and `require_acceptance_safe=True` raises. |
| `test_snapshot_paths_match_the_producer` | The eight snapshot paths are the producer's paths. The order and concerns paths are matched through their constants. |

An earlier run of the ten synthetic tests, before this path assertion matched the producer's double quotes, is not in the 13. The official Execution 14 count is the thirteen tests above, run after the live pair existed. Not run: `execution_gate.py` as a gate execution, South `run_gate.py`, medical verifiers, OCR, and any dispatch. Execution 15 was not started.

## 7. Protected-file integrity

Comparison: the 58 paths in `/tmp/e14_preflight.json`, checked after the regression and before this report existed. The paths this slice created, and the two concurrent source changes, are the deltas. Every other preflight row that was re-hashed matched.

Changed by this slice, created because they were absent at the preflight:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `scripts/source_snapshot_generation.py` | 21,457 | `0657e16ba7aca184b8ccf6d6560ac1ea37a9292f203676b7219c00cd551cab78` |
| `scripts/test_execution_14.py` | 25,131 | `922f48ee89f8a73c7e68ac26c78180a318306393caa61f7d90634578694a30a1` |
| `06_eval/context_assembly/live_request_e14.json` | 94,359 | `dd7113d6d7c17191de246b5bba02ecb9a0fb5e506a26a176422bc127fcb4f9a0` |
| `06_eval/raw_census/live_citation_sample_e14.json` | 9,640 | `a6266a02acb9253743347f8518774c75fea42b50197718a9306f2413f1bbd0b7` |
| `06_eval/raw_census/e14_census.json` | 8,970 | `591ebc458a3e1c8b9b7dd7dee12fcbb610f44d8d5fb1f8f7cc53cf6c7d92df28` |
| `06_eval/raw_census/e14_lookups.json` | 11,974 | `36ea70ecf800a00cc5a21956ea636d9d80f70da3fc2b58b5b06f35034dbd8a24` |
| `06_eval/source_snapshots/e14_generation_result.json` | 6,493 | `2e877ee9a989fa60efb05dc3a27e9b55d880f06b8049275ea35c73d9aa5b20d4` |

Concurrent files this slice did not write:

| Path | Preflight | At 10:45:21 IST |
|---|---|---|
| `raw.md` | 7,598,411 bytes, `f6777eaa7759fe7ac027869b58eefa631fa5d41006ac2cf7faedbe8fd5d692a6` | 7,602,163 bytes, `6936f339f06dda26814b4a16d5b9ef8eee0eb587eeed07c055df65d708d70def` |
| `00_SOURCE_VAULT/00_INDEX.md` | 20,487 bytes, `1dd245ca4a45f200abf3e47a6836fdd081a6f4fea6437e002e6c8ad3a5c08d78` | 22,146 bytes, `91af4b2abd79df6ceff9bd8734221aba4f497bcbfcc93292dae188d8b6312d08` |

Unchanged from the preflight through 10:45:21 IST: the active order, both protocol files in §1, `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md`, the operative protocol set, the source-file map, `CURRENT_LIVE_STATE.md`, `project_registry.yaml`, `portfolio_state.yaml`, the owner register, the checkpoint store, `SWARM_REGISTRY.json`, `claims.jsonl`, the Hack7 gate, `execution_gate.py`, `artifact_inventory.py`, `evidence_claims.py` (12,191 bytes, `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae`), `test_evidence_claims.py` (6,574 bytes, `e927a26a01793fe208aac2bef76869e51fd53ddfe8ded97adf60c631b7e90238`), both producers at the hashes in §1, the Execution 10 report (23,712 bytes, `53249358448c86a1fc707ce484380b66e18dbb12d836fbd70717e7abe7cad8c7`), the Execution 11 report (24,986 bytes, `60ba2a34ca7d742f326817e4f4bbaa5a33d6cf88b797acd67a40841565e2f18e`), the Execution 12 report (30,775 bytes, `cdc67cdc865372b831866161aae48c92429d70c01293af23c5d3cba458b26c49`), the Execution 13 report (36,909 bytes, `21d5becd286cbf77e8073d6bbe4c2eb858c15efab058f8ebb2372f2c8e064ba8`), both Execution 10 artifacts, both Execution 12 artifacts, both Execution 13 artifacts, `e13_census.json` (8,970 bytes, `d352d9287bee1c14b5272d7e585d5a89445bfc0aa70d85037ae035bfafa19188`), `e13_lookups.json` (11,974 bytes, `e01ab036315e77f185c2d3bd861214b0677772a5a35e555ac346ddb26bed2b50`), `live_request_e06.json` (85,463 bytes, `f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe`), `live_request_e07.json` (92,661 bytes, `7f1675618f3974f113ad4d8e0d75806c3aceecfbc575473211e45f2e15aef017`), `live_sample.json` (79,416 bytes, `62a2dd67f7c275431cf1f3d32b5f289ddf280ca223eac9d528736bd8a43890f2`), `live_citation_sample.json` (3,763 bytes, `1c75e0eb75d284cef9ba2a762a1db8346dc02901f74f68a27ed17bf95cbae754`), and `live_citation_sample_e08.json` (10,788 bytes, `2de62fda6642fa7f997ad6f44ebed870668cc9931a42d8f9d8854eca55b9e7a2`). The Execution 04 through Execution 09 test files were in the preflight and were not in the changed set. No claim line was appended. No Hack7 box was checked. The concerns path was still absent. The night-send pack was still absent. No project repository was touched.

This report is the next file. Its hash is the seal below.

## 8. What remains unresolved

- The owner anchor was not re-measured and was not selected. The order bytes match the Execution 13 measurement. `WITHHELD_ORDER_RANGE` stays `(720, 738)`. Lines 720–738 were not printed.
- The concerns source remains BLOCKED. The path is absent. It was not opened, repaired, or moved.
- `raw.md` moved after the preflight and before generation. The generation snapshot and the 10:45:21 measurement use the later hash. This slice did not write that file. A later move of `raw.md` would make this pair STALE under the existing selector. The files would stay as written.
- The source-vault index moved during the same window. It is not a lineage row. Concerns stayed absent, so the producer did not open a relocated concerns file. The index body was not read for this report.
- The Execution 10 chain and the Execution 12 chain stay STALE or outside the inventory, on the evidence already recorded. Their bytes were not rebuilt.
- The Execution 13 pair stays STALE. Its bytes were not rebuilt.
- CURRENT does not grant acceptance. The seven check states in §4 stand. Provenance does not change them. `require_acceptance_safe=True` still raises.
- A byte race that overlaps the live producer's own read of `raw.md` was not instrumented. The fixture tests change a temporary source around the command. The live run shows four equal snapshots. That is snapshot consistency for this run. It is not a test of an interleaved write into the 7,602,163-byte read, and it is not a reproducible build.
- The unstamped builders stay unstamped. The two standard commands still stamp. The orchestrator calls those commands.
- Independent verification is withheld. See the status table.
- Acceptance is withheld. See the status table.
- Nothing is running. See the status table.
- External readers remain unresolved. This session did not contact other sessions.
- Authority for this slice is the direct Execution 14 order. The order file was not re-read to search it.

## 9. Stop condition

This bounded slice is complete. One source-snapshot workflow calls the standard bundle command and the standard citation command, refuses CURRENT when the eight-row snapshot changes, and leaves earlier artifact bytes in place when it refuses. The live run's four snapshots matched. The new pair is the single CURRENT pair inside the existing inventory globs. Acceptance remains refused. Execution 15 was not started.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.
Seal of the bytes above this line: 33759 bytes, SHA-256 `50e3816d0d869d8b62dc965a9f856ac90856854b83da5a4e0bdd1a334071861b`.
