# VS-RDCP Ultimate Evolution — Execution 16

Date of the order: 2026-12-25. Measurements in this file were taken on 2026-12-25. Component: hermetic producer snapshot and deterministic generation of one context bundle and one citation sample. Status: IMPLEMENTED and TESTED. INDEPENDENTLY_VERIFIED is withheld. ACCEPTED is withheld. RUNNING is withheld.

This slice adds `scripts/hermetic_producer_snapshot.py` and `scripts/e16_invoke.py`. The orchestrator copies the assembly inputs and the closed producer set into one snapshot, copies those staged bytes to a witness tree, and runs both producers only from the staged entry point. One declared stamp and one declared environment are passed to both trees. The producers and the selector stayed at the hashes below. A byte-identical pair under that declared stamp is a determinism measurement. `reproducible_build_proven` stays false. `traceability_is_not_reproducibility` stays true.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | `run_hermetic_generation` captures the assembly inputs and the five producer files, stages them under `06_eval/source_snapshots/e16/<id>/`, verifies the staged hashes, runs the staged entry point for the bundle and the citation, copies the frozen stage to a witness tree before either producer runs, and sets `current_designation` to `CURRENT` only when the staged hashes match, the producer binding matches, the citation binds, the witness bytes match, and both files classify CURRENT against the snapshot root. The live run on 2026-12-25 did that. The pair in §4 is the result. |
| TESTED | Sixteen suite files were run from `scripts/` on 2026-12-25, after the live snapshot existed. Their logs finished between 12:04:00 and 12:05:53 IST. 251 unique test cases, 407 executions including the nested re-runs, 0 failures, 0 errors. See §6. |
| INDEPENDENTLY_VERIFIED | Withheld. The orchestrator, the invoker, the tests, the live snapshot, the regression, and this report were produced and read inside one session. |
| RUNNING | Withheld. Nothing in this slice is a process. The suites are one-shot commands. No service was started. |
| ACCEPTED | Withheld. `acceptance_granted` is false. `safe_for_acceptance` is false. `require_acceptance_safe=True` raises. The bundle's checks are not all PASS. CURRENT does not grant acceptance. |

## 0. Authorization basis

The active order was re-read at the top and was not edited. At the live-command gate, and again at 12:06:37 IST, `01_portfolio/L2_ACTIVE_ORDER.md` was 198,486 bytes, SHA-256 `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86`, mtime 2026-12-24 23:11:30 IST. That is the same file Execution 15 measured. The top of the file states that §0f governs. This slice did not dispatch workers, route models, write project code, or impersonate Srujan. The anchor resolver was not re-run. No candidate was selected. `WITHHELD_ORDER_RANGE` stays `(720, 738)`. Lines 720–738 were not printed.

Authority for this slice is the owner's direct Execution 16 order in this session. A prior execution does not authorize this one. No project repository was edited, no worker was dispatched, and no other session was contacted. Execution 17 was not started.

## 1. Preflight

The gate measurement was taken immediately before the live command that stamped `2026-12-25T12:02:41+05:30`. The same eight hashes were read again at 12:06:37 IST. Drift against the expected eight-row map was empty at both reads. The source-vault index at both reads was 22,146 bytes, SHA-256 `91af4b2abd79df6ceff9bd8734221aba4f497bcbfcc93292dae188d8b6312d08`. These are the Execution 15 seal values for `raw.md` and the index. This slice did not write either file.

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

At that gate, these outputs were absent: `06_eval/source_snapshots/e16/`, `06_eval/source_snapshots/e16_generation_result.json`, `06_reports/2026-12-25_ULTIMATE_EVOLUTION_EXECUTION_16.md`, and `06_eval/drift_refusals`. The Execution 14 pair was still the single CURRENT pair in the live inventory. Its bytes are in §7. `safe_for_acceptance` on that pair was false. The Execution 15 pair remained under its own snapshot and was absent from the live globs.

The concerns file was not opened. The night-send path was not created. No Hack7 box was checked.

`01_portfolio/CURRENT_LIVE_STATE.md` is not a lineage row. The Execution 15 report recorded 435,059 bytes, SHA-256 `55484bfc81782a94e6be8e9deeafb57054801eb6497c29c5235053832a780612`. This slice's gate read and the 12:06:37 read both measured 437,621 bytes, SHA-256 `21e5a733e2c9225826c734fb47384aae45e6fbcb52b66a91870a94dbc2abb74e`, mtime 2026-12-25 11:57:02 IST. This slice did not write that file.

### Dependency boundary

The closed set was established by reading the import lines. `context_assembly.py` imports `evidence_claims` and loads `l2_owner_index/parse_raw.py` from `Path(__file__).parent`. `raw_census.py` loads the same `parse_raw.py` by file path under a second module object. `evidence_claims.py` and `parse_raw.py` import the standard library only. Neither producer reads `os.environ`. `artifact_inventory.py` classifies after the run. It is hashed before and after and is not placed on the producer path. Unimported siblings under `scripts/l2_owner_index/` and `__pycache__` are outside the set. The boundary did not require a producer refactor, so this slice did not stop.

| Path | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `scripts/context_assembly.py` | producer | 71,597 | `08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a` |
| `scripts/raw_census.py` | producer | 58,016 | `35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28` |
| `scripts/evidence_claims.py` | producer dependency | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` |
| `scripts/l2_owner_index/parse_raw.py` | producer dependency | 4,236 | `06104b3c088dcbbe6b92d31998d3d93fc60f85c23b318d672bf7b29f6d587307` |
| `scripts/e16_invoke.py` | staged entry point | 10,528 | `de6acf9d6e2c2218a78bb46d25467890fd1d21ddd69d0161e607067165127a45` |
| `scripts/artifact_inventory.py` | post-run selector, not staged | 17,016 | `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a` |

The producers load `parse_raw.py` by file path and do not register those module objects under a stable `sys.modules` name. The staged entry point checks the file each producer actually bound, `context_assembly.parse_entries` and `raw_census._PARSE_RAW`, against the staged `parse_raw.py`.

## 2. Hermetic snapshot

`run_hermetic_generation` reads each assembly input and each code file twice. A disagreement refuses with `concurrent_source_change` and creates no snapshot. A missing code hash refuses with `missing_producer_dependency` and creates no snapshot. It then copies the bytes into `06_eval/source_snapshots/e16/<first 16 hex of the manifest sha256>/`, sets each staged input and each staged code file to mode `0444`, and hashes the copy. The snapshot id for this run is `3967ea87754c9cae`. The manifest SHA-256 is `3967ea87754c9caeefe67ae5b9af7b6cd52460518c995b0b7e97419a3412b465`.

The witness tree is `06_eval/source_snapshots/e16/3967ea87754c9cae-rerun/`. It is copied from the frozen staged bytes before either producer runs. It is not a second read of the live files. The witness is the determinism proof. `witness_is_not_a_second_live_current` is true. The live inventory does not see either tree.

The staged entry point runs with cwd `snapshot/scripts/` and a scrubbed environment. `PYTHONPATH` is absent. `PYTHONHASHSEED` is `0` and is set before the interpreter starts. Isolated mode was not used, because it would drop that seed. The entry point refuses the live `scripts/` directory on `sys.path`, an empty path entry, or any loaded module whose file sits in that directory or is an unmanifested file under the stage. It calls `emit_traced_bundle(root, generated_at=stamp)` and `build_traced_citation_from_bundle_file(..., generated_at=stamp)`. The stamp is one value captured by the parent and passed to both trees. Child success stdout must be `E16_STATUS ok python=3.14.3`. That stdout was not stored. A refusal token is stored only when it matches `^[a-z0-9_]+$`.

`current_designation` is `CURRENT` only when the staged hashes match before the producers, after the bundle, and after the citation on both trees; both commands return 0 on both trees; the lineage comparison matches; the producer path, producer hash, stamp, and `traceability_is_not_reproducibility` match the declaration; the citation binds; the four artifact pairs are byte-identical; the live producer hashes and the selector hash are unchanged; both files classify CURRENT against the snapshot root; and snapshot selection returns one bundle and one citation. Any other result is `REFUSED`. A selector-CURRENT file on a refused run is moved to `snapshot/06_eval/drift_refusals/`, which is outside both inventory globs. A refusal before a producer returns deletes the partial snapshot. `acceptance_granted` stays false. `reproducible_build_proven` stays false. `deterministic_bytes_observed` records whether the two trees matched. `traceability_is_not_reproducibility` stays true.

The live inventory globs stay non-recursive and unchanged. The Execution 16 pair is not copied into `06_eval/context_assembly/` or `06_eval/raw_census/` at the live root. `live_inventory_promotion` is `not_performed`. CURRENT for this pair is a designation against the snapshot root.

### Runtime capture

| Field | Value |
|---|---|
| Python | 3.14.3, CPython, `3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)]` |
| `generated_at` | `2026-12-25T12:02:41+05:30` |
| Configuration | none |
| `PYTHONPATH` | absent |
| `PYTHONHASHSEED` | `0` |
| `PYTHONNOUSERSITE` | `1` |
| `PYTHONSAFEPATH` | `1` |
| `PYTHONDONTWRITEBYTECODE` | `1` |
| `LC_ALL` | `C` |
| `LANG` | `C` |
| `PATH` | `/usr/bin:/bin` |
| `code_root_is_control_plane_scripts` | true |
| Producers ran from | staged snapshot |

### Live command

Working directory: `scripts/`. Command: `python3 hermetic_producer_snapshot.py --root "/Users/srujansai/Desktop/VS R&D CP" --result-out "/Users/srujansai/Desktop/VS R&D CP/06_eval/source_snapshots/e16_generation_result.json" --expect-lineage /tmp/e16_expect_lineage.json --challenge-staged-writes`.

The command printed `designation=CURRENT reason=None snapshot=06_eval/source_snapshots/e16/3967ea87754c9cae` and exited 0. Child producer stdout was not printed. The result JSON is 12,630 bytes, SHA-256 `04ac990e72a9de1916047e292614b489ea534c34b1a23bc4c57df04dab08f10d`, mtime 2026-12-25 12:03:31 IST. It has no statement, census-body, or raw-slice field.

### Staged inputs

Every staged file with a hash matched the live file after the copy. Mode on each staged input and each staged code file is `0444`. The absent rows were not copied.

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
| `scripts/context_assembly.py` | producer | 71,597 | `08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a` |
| `scripts/raw_census.py` | producer | 58,016 | `35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28` |
| `scripts/evidence_claims.py` | producer dependency | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` |
| `scripts/l2_owner_index/parse_raw.py` | producer dependency | 4,236 | `06104b3c088dcbbe6b92d31998d3d93fc60f85c23b318d672bf7b29f6d587307` |
| `scripts/e16_invoke.py` | staged entry point | 10,528 | `de6acf9d6e2c2218a78bb46d25467890fd1d21ddd69d0161e607067165127a45` |

Absent and not copied: the concerns file, the 18 December night-send pack, and `05_returns/zee/L1_THEME_B_RAMP_HOLD_2026-12-17.md`.

### Concurrent appender on the staged copies

`race_test_type` on the live result is `concurrent_append_lock`. A second thread tried to append to the staged files while the bundle process ran, and again while the citation process ran. The recorded total is `PermissionError` 54,304, `other` 0, `wrote` 0. Designation stayed CURRENT. The challenger wrote staged snapshot files only. It did not write the control-plane `raw.md` or the live producer files. A fixture test is not live-source race protection. The recorded limitation string is that sentence.

## 3. Inventory and selector

The selector was not edited. Inventory discovery is still the two non-recursive globs: `06_eval/context_assembly/*.json` and `06_eval/raw_census/live_citation_sample*.json`. Extra keys are recorded and are not classification inputs. `safe_for_acceptance` is true only when every check is PASS. Zero CURRENT candidates, or more than one CURRENT candidate without exactly one of `expected_sha256` or `expected_path`, raises `SelectionError`. The freshness source remains recorded content and lineage. Filename, listing order, and mtime are not used.

After the live command, the live inventory had one CURRENT bundle, `06_eval/context_assembly/live_request_e14.json`, and one CURRENT citation, `06_eval/raw_census/live_citation_sample_e14.json`. Both have `safe_for_acceptance` false. The Execution 15 names and the Execution 16 names are absent from that inventory. Execution 06, 07, 10, and 13 bundles are STALE. `live_sample.json` and the schema-1 citations are HISTORICAL. `live_citation_sample_e08.json` is UNKNOWN. The Execution 12 bundle stays under `06_eval/context_assembly/e12/`, outside the bundle glob. `e12_citation_sample.json` stays outside the citation glob.

Against the snapshot root, the inventory has one CURRENT bundle and one CURRENT citation, the Execution 16 pair. `select_current` returns those two paths. `require_acceptance_safe=True` raises for the bundle. The exception text contains `not safe for acceptance`. It does not contain `ambiguous`. `acceptance_probe` on the live result is `refused`. The witness tree was not inventoried together with the primary tree.

A second CURRENT candidate is still refused. `test_two_current_candidates_stay_ambiguous` builds two snapshot pairs and asserts that combining their records makes `select_current` raise `SelectionError` containing `ambiguous` for both kinds.

## 4. New artifacts

Paths below are relative to the snapshot root `06_eval/source_snapshots/e16/3967ea87754c9cae/` unless noted. The witness copies are byte-identical. Schemas were not bumped.

| Path | Bytes | SHA-256 | Schema | Classification |
|---|---:|---|---|---|
| `06_eval/context_assembly/live_request_e16.json` | 94,359 | `40e23f7a491ec019c6762aa3c6ce112d5df3dfb2ebacfdc0023b996437912423` | `context-assembly-2` | CURRENT |
| `06_eval/raw_census/live_citation_sample_e16.json` | 9,640 | `7992ffb0a2ffd0b205a98c580790e96a4f662350a519a8d47184ec53e7a84f3b` | `raw-oid-citation-sample-2` | CURRENT |
| `06_eval/raw_census/e16_census.json` | 8,970 | `591ebc458a3e1c8b9b7dd7dee12fcbb610f44d8d5fb1f8f7cc53cf6c7d92df28` | census side file | outside the citation glob |
| `06_eval/raw_census/e16_lookups.json` | 11,974 | `36ea70ecf800a00cc5a21956ea636d9d80f70da3fc2b58b5b06f35034dbd8a24` | lookups side file | outside the citation glob |
| `06_eval/source_snapshots/e16_generation_result.json` (live root) | 12,630 | `04ac990e72a9de1916047e292614b489ea534c34b1a23bc4c57df04dab08f10d` | result record | outside both globs |

Witness SHA-256 values equal the four artifact hashes above. `deterministic_bytes_observed` is true. `reproducible_build_proven` is false.

The bundle mtime is 2026-12-25 12:02:41 IST. `generated_at` is `2026-12-25T12:02:41+05:30`. `artifact_type` is `context-bundle`. `produced_by` is `context_assembly.emit_traced_bundle`. `producer_source_path` is `scripts/context_assembly.py`. `producer_source_sha256` equals the staged `context_assembly.py` hash. `traceability_is_not_reproducibility` is true. The statements list has 26 entries. Their text is not copied here. Bundle return code 0. Witness bundle return code 0.

The citation mtime is 2026-12-25 12:03:06 IST. `artifact_type` is `citation-sample`. `produced_by` is `raw_census.build_traced_citation_from_bundle_file`. `producer_source_path` is `scripts/raw_census.py`. `producer_source_sha256` equals the staged `raw_census.py` hash. `source_bundle_path` is `06_eval/context_assembly/live_request_e16.json`. `source_bundle_schema` is `context-assembly-2`. `source_bundle_sha256` equals the bundle hash above. `citation_binds` is true. Citation return code 0. Witness citation return code 0.

Check states on the snapshot bundle and the snapshot citation, re-inspected after the live command:

| Check | State |
|---|---|
| `source-path-integrity` | BLOCKED |
| `anchored-evidence-currency` | UNRESOLVED |
| `stakeholder-omission` | NOT_RUN |
| `instruction-reduction` | PASS |
| `contradiction-detection` | FAIL |
| `evidence-claim-measurement` | FAIL |
| `current-truth-promotion` | PASS |

Seven checks: pass 2, fail 2, not_run 1, blocked 1, unresolved 1. Reason count 0. `safe_for_acceptance` is false. `acceptance_granted` is false. The same seven states were on the live Execution 14 pair when the live inventory was read after this command.

The census and lookups files are byte-identical to the Execution 14 side files and to the Execution 15 snapshot side files because the staged `raw.md` hash is that same seal hash. They are separate paths. The live Execution 14 files were not overwritten. The Execution 16 bundle hash differs from the Execution 14 bundle hash `dd7113d6d7c17191de246b5bba02ecb9a0fb5e506a26a176422bc127fcb4f9a0` and from the Execution 15 bundle hash `0993cfe180e3e702c192ed37fe6098298d699ca2ba547d33dd8b27741f3f1ab0`. The citation hash differs from the Execution 14 citation hash `a6266a02acb9253743347f8518774c75fea42b50197718a9306f2413f1bbd0b7`.

Output mode on the four producer files is `0644`. The producers created them. The staged inputs stayed `0444`.

## 5. Race tests

The tests separate a same-thread hook from a second thread that overlaps the staged subprocess. The live control-plane `raw.md` and the live producer files were not the write targets.

| Test | Kind | What it holds |
|---|---|---|
| `test_missing_producer_dependency_refuses_before_a_snapshot` | fixture | A code root without `evidence_claims.py` refuses `missing_producer_dependency` before the snapshot exists. The live file's hash stays put. |
| `test_simulated_dependency_change_skips_the_producers` | simulated hook | The hook appends to the staged `evidence_claims.py` in this thread before the process starts. `bundle_returncode` is null. Refusal is `staged_hash_mismatch`. The snapshot is deleted. |
| `test_simulated_producer_change_between_bundle_and_citation` | simulated hook | The hook appends to the staged `context_assembly.py` after the bundle and before the citation. The citation is not attempted. Refusal is `staged_hash_mismatch`. The bundle does not stay CURRENT. |
| `test_parse_raw_changed_during_the_producer_process` | genuine concurrent, fixture subprocess | A second thread appends `# e16-race` to the staged `parse_raw.py` while the real invoker holds 0.6s after import. The marker lands. The live `parse_raw.py` hash stays put. Refusal is `staged_hash_mismatch`. The citation is not attempted. This does not claim the interpreter executed the new bytes. |
| `test_undeclared_live_source_does_not_satisfy_a_missing_module` | staged child, live file left in place | A stage missing `evidence_claims.py` refuses `missing_producer_dependency` and writes no bundle. The same command with `PYTHONPATH` set to the live `scripts/` directory refuses `undeclared_live_source`. |
| `test_same_snapshot_and_stamp_are_byte_identical` | fixture, two trees | The same stamp and the same declared environment produce equal bundle bytes and equal citation bytes. `deterministic_bytes_observed` is true. `reproducible_build_proven` is false. `producer_source_path` is `scripts/context_assembly.py`. |
| `test_citation_binding_mismatch_refuses_current` | simulated hook | Tampering `source_bundle_sha256` after the citation refuses `binding`. The would-be CURRENT file is quarantined. The snapshot inventory has no CURRENT row. |
| `test_producer_binding_mismatch_refuses_current` | simulated hook | Tampering `producer_source_sha256` after the bundle refuses `producer_binding`. The citation is not attempted. |
| `test_staged_source_and_producer_mismatches_skip_the_producers` | simulated hook | A staged `raw.md` change, and a separate staged producer change, each refuse `staged_hash_mismatch` with `bundle_returncode` null. The live producer hash stays put. |
| `test_two_current_candidates_stay_ambiguous` | fixture | Two CURRENT pairs make `select_current` raise with `ambiguous` for both kinds. |
| `test_acceptance_refusal_when_checks_are_not_all_pass` | fixture | `acceptance_granted` is false, `safe_for_acceptance` is false, `acceptance_probe` is `refused`, and `require_acceptance_safe=True` raises with `not safe for acceptance`. |
| `test_append_challenge_is_a_lock_test_and_does_not_write` | genuine concurrent, fixture staged file | A second thread tries to append to the mode-`0444` staged files during the producer. The test requires `PermissionError` > 0, `wrote` == 0, and `other` == 0. Designation stays CURRENT. This is a lock test. |
| `test_preflight_mismatch_and_a_second_snapshot_are_refused` | fixture | An expected-lineage mismatch refuses before the snapshot exists. A second run on the same snapshot refuses `snapshot_exists`. A result path inside the live bundle directory raises `SnapshotError` and creates no file. |
| `test_guard_refuses_the_live_scripts_directory` | unit | A path entry inside the live `scripts/` directory, or a set `PYTHONPATH`, returns `undeclared_live_source`. |
| `test_declared_environment_omits_pythonpath` | unit | The child environment carries the declared keys and omits `PYTHONPATH`. |
| `test_historical_artifacts_and_producer_bytes` | live files, read only | The pinned Execution 06, 14, and 15 sizes and hashes match disk, as do the selector, both producers, `evidence_claims.py`, `parse_raw.py`, both earlier orchestrators, and the Execution 15 report prefix. The concerns path and the live `06_eval/drift_refusals` directory are absent. |
| `test_live_inventory_keeps_the_e14_pair_only` | live inventory, read only | The live inventory still selects only the Execution 14 pair. Both are not acceptance-safe. The Execution 15 and Execution 16 names are absent. |

The live run's appender in §2 is the same staged-file challenger as `test_append_challenge_is_a_lock_test_and_does_not_write`, pointed at the real snapshot while the real producers ran. It is a genuine concurrent attempt against staged files. It is not an interleaved write into the control-plane `raw.md` or the live producer files. The `parse_raw.py` race above is a fixture subprocess test. It does not establish live-source race protection.

## 6. Regression

Python: 3.14.3 (`sys.version` `3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)]`). No package was installed. Working directory: `scripts/`. Logs: `/tmp/e16_tests/`. The shell printed `/Users/srujansai/.profile: line 1: /Users/srujansai/.cargo/env: No such file or directory` before Python started. That line is environment noise. It is not a test result.

There is no `test_execution_01.py`, `test_execution_02.py`, or `test_execution_03.py`. Those names were not invoked. Execution 01 through Execution 03 behavior remains inside the later suites. Execution 16 does not re-execute older suites inside its own file. An earlier execution of `test_execution_16`, before the live pair existed, is not in this count. The official count is the run below, after the live snapshot existed.

| Command | Tests | Time | Result | Exit | Log finished (IST) |
|---|---:|---:|---|---:|---|
| `python3 -m unittest test_execution_16` | 17 | 3.018s | OK | 0 | 12:04:00 |
| `python3 -m unittest test_execution_15` | 14 | 1.669s | OK | 0 | 12:04:02 |
| `python3 -m unittest test_execution_14` | 13 | 0.114s | OK | 0 | 12:04:02 |
| `python3 -m unittest test_execution_13` | 11 | 0.132s | OK | 0 | 12:04:02 |
| `python3 -m unittest test_execution_12` | 13 | 0.063s | OK | 0 | 12:04:02 |
| `python3 -m unittest test_context_assembly` | 14 | 0.001s | OK | 0 | 12:04:02 |
| `python3 -m unittest test_raw_census` | 13 | 21.017s | OK | 0 | 12:04:23 |
| `python3 -m unittest test_execution_04` | 28 | 12.834s | OK | 0 | 12:04:36 |
| `python3 -m unittest test_execution_05` | 12 | 0.040s | OK | 0 | 12:04:36 |
| `python3 -m unittest test_execution_06` | 23 | 0.105s | OK | 0 | 12:04:36 |
| `python3 -m unittest test_execution_07` | 17 | 0.066s | OK | 0 | 12:04:36 |
| `python3 -m unittest test_execution_08` | 26 | 75.892s | OK | 0 | 12:05:52 |
| `python3 -m unittest test_execution_09` | 16 | 0.191s | OK | 0 | 12:05:53 |
| `python3 -m unittest test_execution_10` | 15 | 0.120s | OK | 0 | 12:05:53 |
| `python3 -m unittest test_execution_11` | 8 | 0.077s | OK | 0 | 12:05:53 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 | 12:05:53 |

251 unique test cases; 0 failures; 0 errors.

The unique count is the sum of those sixteen `testsRun` values, each suite file counted once: 17+14+13+11+13+14+13+28+12+23+17+26+16+15+8+11.

Executions versus unique cases. `test_execution_04.py` runs the Context Assembly suite (14) and `SyntheticCensusTests` (12). `test_execution_05.py` through `test_execution_09.py` each run that same pair, 26 per suite. That is 6 × 26 = 156 nested executions. `test_execution_10.py` through `test_execution_16.py` do not re-execute older suites. The parent suites that contain the nested runs exited 0, so those 156 nested executions passed. 407 executions of 251 unique cases. The Execution 15 report's 156 nested executions were left as sealed. This run measured the same parent `testsRun` values again for Execution 04 through Execution 15. This slice did not edit those suite files. No assertion in them was weakened.

Not run: `execution_gate.py` as a gate execution, South `run_gate.py`, medical verifiers, OCR, and any dispatch. Execution 17 was not started.

## 7. Protected-file integrity

Comparison time: 12:06:37 IST, after the regression and before this report existed. The eight lineage rows and the index match the live-command gate. The post-generation measurement matched the same hashes.

Created by this slice:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `scripts/hermetic_producer_snapshot.py` | 34,473 | `54d84efce151b94370646263157c85fe7791b04539378c15d8cdb4d7e725b701` |
| `scripts/e16_invoke.py` | 10,528 | `de6acf9d6e2c2218a78bb46d25467890fd1d21ddd69d0161e607067165127a45` |
| `scripts/test_execution_16.py` | 23,193 | `bd709a0f97d612883c444a9e553589fc57488836f6e7f6f351ccd5e76514414b` |
| `06_eval/source_snapshots/e16/3967ea87754c9cae/` | snapshot tree in §2 and §4 | manifest `3967ea87754c9caeefe67ae5b9af7b6cd52460518c995b0b7e97419a3412b465` |
| `06_eval/source_snapshots/e16/3967ea87754c9cae-rerun/` | witness tree, byte-identical artifacts | same four artifact hashes as §4 |
| `06_eval/source_snapshots/e16_generation_result.json` | 12,630 | `04ac990e72a9de1916047e292614b489ea534c34b1a23bc4c57df04dab08f10d` |

Unchanged at 12:06:37 IST, matching the Execution 15 seal where that seal recorded them: the active order, `00A` (9,062 bytes, `269b90fe6f577edfe2d41afd49519c6d9f5fafa32837b214f96cea40759ac508`), the operating contract (8,891 bytes, `3d13ea9ad1824ef6458d8ac9878af25b0fbf411977d61162ad2a95846d1dac7b`), `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` (2,949 bytes, `52fbc209d8bc633650f4cb7dbd3ad2c624314da78c3922ad7555403a70404efb`, mtime 2026-12-24 11:16:46 IST), the operative protocol set (7,879 bytes, `b514914ac4d178809fe89606157a9a447b5476b0248e209336c0fa27ac292314`), the source-file map (12,492 bytes, `44ec9f961b3cac251681c30e0ca3003e6ef77624b58f878ab8d8478ffe78d953`), `project_registry.yaml` (16,637 bytes, `bfccab3618a38cb6cb3b07c80b603a571aec746ada27cb36567da843d0387936`), `portfolio_state.yaml`, the owner register, the checkpoint store (53,837 bytes, `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3`, mode `0600`), `SWARM_REGISTRY.json` (15,193 bytes, `81ea150e3d7422147438457f880c7e363f183e123a6d47ce4cd5385d26c4837e`), `claims.jsonl` (2,738 bytes, `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1`), the Hack7 gate, `execution_gate.py`, the selector, `evidence_claims.py`, `test_evidence_claims.py` (6,574 bytes, `e927a26a01793fe208aac2bef76869e51fd53ddfe8ded97adf60c631b7e90238`), both producers, `source_snapshot_generation.py` (21,457 bytes, `0657e16ba7aca184b8ccf6d6560ac1ea37a9292f203676b7219c00cd551cab78`), `immutable_source_snapshot.py` (27,448 bytes, `b1bfaff90a9957ce17099c15bc170b0c2df2b5b8b95fc96e176162129047b02d`), `test_execution_14.py` (25,131 bytes, `922f48ee89f8a73c7e68ac26c78180a318306393caa61f7d90634578694a30a1`), `test_execution_15.py` (21,813 bytes, `8274b296289f0af735e0ad45b95508b7b4350cdf3975220c0bb2a07de822b807`), `parse_raw.py`, `raw.md`, and the index.

`CURRENT_LIVE_STATE.md` differs from the Execution 15 record, as stated in §1. This slice did not write it.

Historical artifacts unchanged at 12:06:37 IST:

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
| `06_eval/source_snapshots/e15_generation_result.json` | 6,772 | `dac509aba99181f62aa46adbf3d8448bfecf267fb551c99e2316027d85da2869` |
| `06_eval/source_snapshots/e15/ee633234abd0cf7d/06_eval/context_assembly/live_request_e15.json` | 94,394 | `0993cfe180e3e702c192ed37fe6098298d699ca2ba547d33dd8b27741f3f1ab0` |
| `06_eval/source_snapshots/e15/ee633234abd0cf7d/06_eval/raw_census/live_citation_sample_e15.json` | 9,675 | `7196c4105ad6ca3873d45dcdda39b65cae6347a9ca43ad37417d0bd77e586f79` |
| `06_eval/source_snapshots/e15/ee633234abd0cf7d/06_eval/raw_census/e15_census.json` | 8,970 | `591ebc458a3e1c8b9b7dd7dee12fcbb610f44d8d5fb1f8f7cc53cf6c7d92df28` |
| `06_eval/source_snapshots/e15/ee633234abd0cf7d/06_eval/raw_census/e15_lookups.json` | 11,974 | `36ea70ecf800a00cc5a21956ea636d9d80f70da3fc2b58b5b06f35034dbd8a24` |

Reports unchanged: Execution 09 (`06_reports/2026-12-24_ULTIMATE_EVOLUTION_EXECUTION_09.md`, 23,488 bytes, `7c3ee7ef353efebd2a09cbec521fac8f4987a831875c1ac76e08e0baaa8afbfa`), Execution 10 (23,712 bytes, `53249358448c86a1fc707ce484380b66e18dbb12d836fbd70717e7abe7cad8c7`), Execution 11 (24,986 bytes, `60ba2a34ca7d742f326817e4f4bbaa5a33d6cf88b797acd67a40841565e2f18e`), Execution 12 (`06_reports/2026-12-25_ULTIMATE_EVOLUTION_EXECUTION_12.md`, 30,775 bytes, `cdc67cdc865372b831866161aae48c92429d70c01293af23c5d3cba458b26c49`), Execution 13 (36,909 bytes, `21d5becd286cbf77e8073d6bbe4c2eb858c15efab058f8ebb2372f2c8e064ba8`), Execution 14 (33,883 bytes, `0b6349761a39d92214e90557f48e59e77b74f92ef6c187ea71204b06c1b55c06`), Execution 15 (33,850 bytes, `bbf6c7d5126ff7faccbfacc363c823ae4c064e5b2a1c64a26a9faff23d2b7339`; prefix above its seal line 33,726 bytes, `e728f2a38cc1ac8f3540ec4db17f51e2789f0dc55346a20faaa6fca4faabb4ec`).

The concerns path was still absent. The 18 December night-send pack was still absent. `06_eval/drift_refusals` at the live root was still absent. No claim line was appended. No Hack7 box was checked. The operative protocol file was re-hashed and matches the hash above. Its prose was not adopted as authority. `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` remains the 2,949-byte file. No project repository was touched.

This report is the next file. Its hash is the seal below.

## 8. What remains unresolved

- The owner anchor was not re-measured and was not selected. The order bytes match the Execution 15 measurement. `WITHHELD_ORDER_RANGE` stays `(720, 738)`. Lines 720–738 were not printed.
- The concerns source remains BLOCKED. The path is absent. It was not opened, repaired, or moved.
- `raw.md` and the source-vault index did not move during this slice. They remain at the Execution 15 seal hashes. This slice did not write them. A later move of the live `raw.md` does not change the staged copy. The Execution 16 pair stays classified against that frozen snapshot. It was not promoted into the live inventory, so the live CURRENT pair remains the Execution 14 pair for as long as the live lineage hashes match that pair.
- `CURRENT_LIVE_STATE.md` moved relative to the Execution 15 record. The two reads in this slice agree with each other. The file is not a lineage row. This slice did not write it and did not revert it.
- The census and lookups bytes match the Execution 14 and Execution 15 side files because the staged `raw.md` matches. That equality is content equality of separate paths. It is not a second write of those earlier files.
- `deterministic_bytes_observed` is true for this pair: one declared stamp, `PYTHONHASHSEED=0`, the declared environment, and two trees copied from one frozen stage before either producer ran. `reproducible_build_proven` is false. `traceability_is_not_reproducibility` is true on the artifacts and on the result. This measurement does not extend to an undeclared clock, a different hash seed, or a different machine.
- The selector is outside the staged producer set. It was hashed before and after the run, and the two hashes matched. A change refuses `selector_changed_during_run`. A later producer import of a module outside the five-file set would be an undeclared dependency. Today's import set is the five files in §1.
- The live appender and the fixture `parse_raw.py` race cover staged snapshot files. They do not establish that a writer outside this workflow cannot change the control-plane originals while a run is in progress. The fixture race does not claim that the child executed the mutated `parse_raw.py` bytes.
- CURRENT does not grant acceptance. The seven check states in §4 stand. `require_acceptance_safe=True` still raises.
- INDEPENDENTLY_VERIFIED, ACCEPTED, and RUNNING stay withheld, as the status table says.

## 9. Stop condition

This bounded slice is complete. One hermetic workflow stages the assembly inputs and the closed producer set, runs both producers from that snapshot with one declared stamp, and refuses CURRENT when a required dependency, a staged hash, the binding, the witness bytes, or the snapshot classification fails. The live run's staged-hash checks matched. The witness artifacts matched the primary artifacts byte for byte. The new pair is CURRENT against the snapshot root and is absent from the live inventory. The live inventory's single CURRENT pair remains the Execution 14 pair. Acceptance remains refused. Execution 17 was not started.

Seal of the bytes above this line: 39508 bytes, SHA-256 `37fcfe22b0f0da583bd3b36ca6aa6bcffe2e02d33a9caf839119baa8b0663f08`.
