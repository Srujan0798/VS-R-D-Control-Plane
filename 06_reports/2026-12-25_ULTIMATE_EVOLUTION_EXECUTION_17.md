# VS-RDCP Ultimate Evolution — Execution 17

Date of the order: 2026-12-25. Measurements in this file were taken on 2026-12-25. Component: independent verification of the Execution 16 snapshot, producer binding, artifact lineage, deterministic output, and refusal behavior. This execution added no implementation file and edited none.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | The Execution 16 workflow is present and unchanged. `scripts/hermetic_producer_snapshot.py`, `scripts/e16_invoke.py`, `scripts/test_execution_16.py`, the five staged code files, the snapshot `3967ea87754c9cae`, the witness `3967ea87754c9cae-rerun`, and `06_eval/source_snapshots/e16_generation_result.json` match the hashes in §2. This execution wrote this report only. |
| TESTED | One independent verifier process and the author's Execution 16 suite were run in this turn. The verifier exited 0. The suite ran 17 tests from `scripts/` in 3.381s, with 0 failures and 0 errors. The probe results are in §4 and §6. The suite is the author's suite. |
| INDEPENDENTLY_VERIFIED | The file hashes, the 20-file primary-to-witness compare, the manifest-row hashes, the citation-to-bundle binding, and the fresh-process byte equality were computed from the files and from subprocess stdout. The limits are in §1. |
| REPRODUCIBLE_BUILD_PROVEN | False. Byte-identical output was measured for one injected stamp on CPython 3.14.3. The remaining gap is in §8. |
| CURRENT | The live inventory's single CURRENT pair is the Execution 14 pair. The Execution 16 pair is CURRENT against its snapshot root. Neither pair has `safe_for_acceptance` true. |
| ACCEPTED | Withheld. `require_acceptance_safe=True` raised for the live pair and for the snapshot pair. The message contained `not safe for acceptance`. `ambiguous` was absent from those two messages. |
| RUNNING | Withheld. The verifier and the suite are one-shot commands. No service was started. |

## 1. Verification environment and independence limits

The independent process started at 2026-12-25 14:07:57 IST and finished at 2026-12-25 14:08:54 IST. Interpreter: `/usr/local/bin/python3`, CPython 3.14.3, build `3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)]`. The process lived outside the control plane, at `/tmp/e17_verify.py`. It writes only under `/tmp` or `/private/tmp`. Fresh runs used copies of `06_eval/source_snapshots/e16/3967ea87754c9cae`. The sealed snapshot, witness, result, Execution 16 report, and historical artifacts were left in place.

The fresh child environment was:

| Field | Value |
|---|---|
| Executable | `/usr/local/bin/python3` |
| Working directory | `<copy>/scripts` |
| `PATH` | `/usr/bin:/bin` |
| `PYTHONHASHSEED` | `0` |
| `PYTHONNOUSERSITE` | `1` |
| `PYTHONSAFEPATH` | `1` |
| `PYTHONDONTWRITEBYTECODE` | `1` |
| `LC_ALL` | `C` |
| `LANG` | `C` |
| `PYTHONPATH` | absent on the successful runs |
| `E16_GENERATED_AT` | `2026-12-25T12:02:41+05:30` |
| `E16_DENY_SCRIPTS` | the live `scripts/` directory |
| `E16_CODE_MANIFEST` | compact JSON of the five staged code hashes |

Isolated mode was not used. It would ignore `PYTHONHASHSEED`.

Independence limits, stated as measured bounds:

- The same session lineage wrote Execution 16 and this verification. There is no separate human reviewer and no second machine in this measurement.
- `/usr/bin/python3` and `/opt/homebrew/bin/python3` exist as files. They were not executed.
- The snapshot-root CURRENT label comes from `scripts/artifact_inventory.py`, the same selector the orchestrator calls. The byte comparison does not use that label.
- The result JSON supplied the staged-file row list and seven scalar flags. Every present row was then hashed from the snapshot bytes. The fresh artifacts were compared with the snapshot files.
- The author's 17-test suite is a separate evidence lane from the independent process. Execution 16's earlier 251-case regression was not re-run in this turn.

`01_portfolio/L2_ACTIVE_ORDER.md` was hashed and was not edited. The anchor resolver was not re-run. No candidate was selected. `WITHHELD_ORDER_RANGE` stays `(720, 738)`. Lines 720–738 were not printed. The concerns path was not opened. No Hack7 box was checked. No worker was dispatched. No project repository was edited.

## 2. Exact files and hashes

The eight lineage rows and the related files were hashed at 14:07:57 IST, again inside the verifier's closing check at 14:08:54 IST (`PROTECTED_MOVES 0`), and again immediately before this seal.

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
| `00_SOURCE_VAULT/00_INDEX.md` | hashed, not a lineage row | 22,146 | `91af4b2abd79df6ceff9bd8734221aba4f497bcbfcc93292dae188d8b6312d08` | 2026-12-25 10:40:38 |

`01_portfolio/CURRENT_LIVE_STATE.md` is not a lineage row. Execution 16 recorded 437,621 bytes, SHA-256 `21e5a733e2c9225826c734fb47384aae45e6fbcb52b66a91870a94dbc2abb74e`, mtime 2026-12-25 11:57:02 IST. This execution found the file already at 442,011 bytes, SHA-256 `770b60c8886866178ec32c9cfaa0de19393d13f43a830c81c8bcec4953c70893`, mtime 2026-12-25 13:43:52 IST. The verifier included it in the protected set. It did not move during the probes. This execution did not write it and did not revert it.

Governance files re-hashed in this turn, unchanged from the Execution 16-era values:

| Path | Bytes | SHA-256 | mtime |
|---|---:|---|---|
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` | 9,062 | `269b90fe6f577edfe2d41afd49519c6d9f5fafa32837b214f96cea40759ac508` | 2026-12-23 09:08:50 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00_GOVERNING_FINAL_OPERATING_CONTRACT.md` | 8,891 | `3d13ea9ad1824ef6458d8ac9878af25b0fbf411977d61162ad2a95846d1dac7b` | 2026-12-23 09:08:50 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` | 2,949 | `52fbc209d8bc633650f4cb7dbd3ad2c624314da78c3922ad7555403a70404efb` | 2026-12-24 11:16:46 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/10_OPERATIVE_PROTOCOL_SET_2026-12-24.md` | 7,879 | `b514914ac4d178809fe89606157a9a447b5476b0248e209336c0fa27ac292314` | 2026-12-25 02:28:21 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/11_SOURCE_FILE_MAP_2026-12-24.md` | 12,492 | `44ec9f961b3cac251681c30e0ca3003e6ef77624b58f878ab8d8478ffe78d953` | 2026-12-24 23:10:03 |

`10_OPERATIVE_PROTOCOL_SET_2026-12-23.md` is absent. The 24 December operative file was hashed. Its prose was not adopted as authority. The training file remains the 2,949-byte file.

Unstaged workflow files, hashed and not edited:

| Path | Bytes | SHA-256 | Mode |
|---|---:|---|---|
| `scripts/hermetic_producer_snapshot.py` | 34,473 | `54d84efce151b94370646263157c85fe7791b04539378c15d8cdb4d7e725b701` | 0644 |
| `scripts/immutable_source_snapshot.py` | 27,448 | `b1bfaff90a9957ce17099c15bc170b0c2df2b5b8b95fc96e176162129047b02d` | 0644 |
| `scripts/source_snapshot_generation.py` | 21,457 | `0657e16ba7aca184b8ccf6d6560ac1ea37a9292f203676b7219c00cd551cab78` | 0644 |
| `scripts/artifact_inventory.py` | 17,016 | `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a` | 0644 |
| `scripts/test_execution_16.py` | 23,193 | `bd709a0f97d612883c444a9e553589fc57488836f6e7f6f351ccd5e76514414b` | 0644 |
| `scripts/test_execution_15.py` | 21,813 | `8274b296289f0af735e0ad45b95508b7b4350cdf3975220c0bb2a07de822b807` | 0644 |

Execution 16 report: full file 39,632 bytes, SHA-256 `a2529c5497cd175086d16d0b366654c2f20136d2889bfc3fcbc10bea2ae601e1`. Prefix above its seal line: 39,508 bytes, SHA-256 `37fcfe22b0f0da583bd3b36ca6aa6bcffe2e02d33a9caf839119baa8b0663f08`. Result JSON: 12,630 bytes, SHA-256 `04ac990e72a9de1916047e292614b489ea534c34b1a23bc4c57df04dab08f10d`, mode 0644.

The recorded `staged_files` array has 19 rows. Re-encoding that array with `sort_keys=True` and compact separators yields SHA-256 `3967ea87754c9caeefe67ae5b9af7b6cd52460518c995b0b7e97419a3412b465`, which matches the recorded `manifest_sha256` and the directory prefix `3967ea87754c9cae`. Each of the 16 present rows matches the snapshot file's byte length and SHA-256. The three absent rows are the concerns path (`BLOCKED`), `06_reports/2026-12-18_NIGHT_SEND_PACK.md` (`EXPECTED_ABSENT`), and `05_returns/zee/L1_THEME_B_RAMP_HOLD_2026-12-17.md` (`ABSENT`). Result scalars read from that JSON: `current_designation` CURRENT, `acceptance_granted` false, `reproducible_build_proven` false, `deterministic_bytes_observed` true, `traceability_is_not_reproducibility` true, `live_inventory_promotion` `not_performed`, `witness_is_not_a_second_live_current` true.

Primary and witness each contain 20 files. The name sets are equal. Byte mismatches: 0. Staged inputs are mode 0444. The four generated artifacts are mode 0644 on both trees.

| Snapshot path | Bytes | SHA-256 | Witness |
|---|---:|---|---|
| `scripts/context_assembly.py` | 71,597 | `08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a` | equal |
| `scripts/raw_census.py` | 58,016 | `35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28` | equal |
| `scripts/evidence_claims.py` | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` | equal |
| `scripts/l2_owner_index/parse_raw.py` | 4,236 | `06104b3c088dcbbe6b92d31998d3d93fc60f85c23b318d672bf7b29f6d587307` | equal |
| `scripts/e16_invoke.py` | 10,528 | `de6acf9d6e2c2218a78bb46d25467890fd1d21ddd69d0161e607067165127a45` | equal |
| `scripts/execution_gate.py` | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | equal |
| `raw.md` | 7,602,163 | `6936f339f06dda26814b4a16d5b9ef8eee0eb587eeed07c055df65d708d70def` | equal |
| `00_SOURCE_VAULT/00_INDEX.md` | 22,146 | `91af4b2abd79df6ceff9bd8734221aba4f497bcbfcc93292dae188d8b6312d08` | equal |
| `01_portfolio/L2_ACTIVE_ORDER.md` | 198,486 | `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86` | equal |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | 6,576 | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` | equal |
| `01_portfolio/portfolio_state.yaml` | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | equal |
| `01_portfolio/project_registry.yaml` | 16,637 | `bfccab3618a38cb6cb3b07c80b603a571aec746ada27cb36567da843d0387936` | equal |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | equal |
| `06_reports/2026-12-17_NIGHT_SEND_PACK.md` | 1,802 | `44d5767ae694fec855e27664f8960dce04dd07607fe3503863e881bee7335b1b` | equal |
| `06_reports/2026-12-18_MORNING_STATUS.md` | 1,742 | `fc23fc2019e99b97231a5b11a403c93a5cd123bbf09051b67e4913aca87f48bc` | equal |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | equal |
| `06_eval/context_assembly/live_request_e16.json` | 94,359 | `40e23f7a491ec019c6762aa3c6ce112d5df3dfb2ebacfdc0023b996437912423` | equal |
| `06_eval/raw_census/e16_census.json` | 8,970 | `591ebc458a3e1c8b9b7dd7dee12fcbb610f44d8d5fb1f8f7cc53cf6c7d92df28` | equal |
| `06_eval/raw_census/e16_lookups.json` | 11,974 | `36ea70ecf800a00cc5a21956ea636d9d80f70da3fc2b58b5b06f35034dbd8a24` | equal |
| `06_eval/raw_census/live_citation_sample_e16.json` | 9,640 | `7992ffb0a2ffd0b205a98c580790e96a4f662350a519a8d47184ec53e7a84f3b` | equal |

Live historical pair, still in place: Execution 14 bundle 94,359 bytes, `dd7113d6d7c17191de246b5bba02ecb9a0fb5e506a26a176422bc127fcb4f9a0`; Execution 14 citation 9,640 bytes, `a6266a02acb9253743347f8518774c75fea42b50197718a9306f2413f1bbd0b7`; Execution 15 result 6,772 bytes, `dac509aba99181f62aa46adbf3d8448bfecf267fb551c99e2316027d85da2869`. Checkpoint store 53,837 bytes, mode 0600, `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3`. Swarm registry 15,193 bytes, `81ea150e3d7422147438457f880c7e363f183e123a6d47ce4cd5385d26c4837e`. Live `06_eval/drift_refusals` is absent. The snapshot's `06_eval/drift_refusals` is absent.

## 3. Dependency boundary reconstructed from the source

The import set below was rebuilt with `ast` from the live files. It matches the staged copies, which share those hashes.

| File | Imports and file loads | `os.environ` sites | `datetime.now` sites |
|---|---|---:|---:|
| `context_assembly.py` | stdlib `hashlib`, `importlib.util`, `json`, `re`, `datetime`, `pathlib`, `typing`, `argparse`; `evidence_claims` names `dispatch_omits`, `instruction_reduced`, `load_claims`, `measure_file_claim`, `resolve_current`, `sha256_file`; lazy `raw_census.locate_pointer_claim`; file load name `l2_owner_index_parse_raw` | 0 | 1, line 1630, when `generated_at is None` |
| `raw_census.py` | stdlib `hashlib`, `importlib.util`, `json`, `re`, `pathlib`, `typing`, `argparse`; lazy `context_assembly.CHECK_STATES` and `context_assembly.AssemblyError`, `attach_producer_provenance`; file load name `raw_census_parse_raw` | 0 | 0 |
| `evidence_claims.py` | stdlib `argparse`, `hashlib`, `json`, `os`, `pathlib`, `typing`. The `os` use read in source is `os.fsync` at line 86 | 0 | 0 |
| `parse_raw.py` | stdlib `hashlib`, `json`, `re`, `sys`, `pathlib` | 0 | 0 |
| `e16_invoke.py` | stdlib plus `context_assembly`, `evidence_claims`, `raw_census` | 7, all Execution 16 control variables | 0 |

`scripts/l2_owner_index/` also contains `assemble_index.py`, `build_batches.py`, `refined_crossref.py`, `spotcheck.py`, `validate_index.py`, `validate_mappings.py`, plus `.DS_Store` and `__pycache__`. The AST walk shows `parse_raw.py` as the loaded sibling.

Undeclared inputs found by reading those sites and by the probes:

- `run_hermetic_generation` sets the stamp from `datetime.now().astimezone()` when the caller omits `generated_at` (line 431).
- `_timezone_aware_stamp` in `context_assembly.py` does the same when its argument is None. The staged invoker returns `stamp_rejected` before the producer call when `E16_GENERATED_AT` is empty, so that child path does not reach line 1630.
- The child hashes the five code files. A one-byte append to a copied `raw.md` still returned exit 0 and a bundle whose bytes differ from the sealed bundle. The orchestrator's pre-child staged-hash check is the layer that refuses that change.
- The interpreter, the standard library, `hermetic_producer_snapshot.py`, `immutable_source_snapshot.py`, `source_snapshot_generation.py`, and `artifact_inventory.py` are outside the five-file producer manifest.
- The host clock is an input when the stamp is omitted. The two fixture runs below show that.

## 4. Fresh-run commands and raw results

Independent command, exit 0:

```
python3 /tmp/e17_verify.py
```

Author suite, exit 0, from `scripts/`:

```
python3 -m unittest test_execution_16 -v
```

`Ran 17 tests in 3.381s` and `OK`. The 17 names are the methods in `test_execution_16.py`. Zero failures, zero errors. That suite includes the author's concurrent `parse_raw.py` mutator, the author's simulated hooks, and the author's lock test. The independent process did not repeat the `parse_raw.py` race.

Fresh copies A and B, after the four output JSON files were deleted:

| Step | Exit | Stdout | Stderr token |
|---|---:|---|---|
| A bundle | 0 | `E16_STATUS ok python=3.14.3` | none |
| A citation | 0 | `E16_STATUS ok python=3.14.3` | none |
| B bundle | 0 | `E16_STATUS ok python=3.14.3` | none |
| B citation | 0 | `E16_STATUS ok python=3.14.3` | none |

Child probes on further copies:

| Probe | Exit | Token | Artifact left |
|---|---:|---|---|
| `evidence_claims.py` removed | 2 | `missing_producer_dependency` | bundle absent |
| one comment line appended to `evidence_claims.py` | 2 | `staged_hash_mismatch` | bundle absent |
| bundle, then `context_assembly.py` appended, then citation | 0 then 2 | none, then `staged_hash_mismatch` | citation absent; bundle still equal to the sealed bundle |
| `PYTHONPATH` set to the live `scripts/` directory | 2 | `undeclared_live_source` | bundle absent |
| `E16_GENERATED_AT` omitted | 2 | `stamp_rejected` | the no-stamp output path was not created |
| one byte appended to staged `raw.md`, child only | 0 | none | bundle present and unequal to the sealed bundle |

Orchestrator fixtures under `/tmp/e17-fixtures`, using `run_hermetic_generation` and the synthetic fixture builder. The live `evidence_claims.py` hash stayed `c71e8c74…`.

| Probe | Type | Designation | Reason | Producer return |
|---|---|---|---|---|
| code root missing `evidence_claims.py` | pre-snapshot | REFUSED | `missing_producer_dependency` | none; snapshot directory absent |
| dependency append in `before_producers` | `simulated_hook` | REFUSED | `staged_hash_mismatch` | none; snapshot directory absent |
| staged `raw.md` append in `before_producers` | `simulated_hook` | REFUSED | `staged_hash_mismatch` | none |
| producer append in `after_bundle` | `simulated_hook` | REFUSED | `staged_hash_mismatch` | citation not attempted; classification none |

Selector mutation used a disposable copy of the workflow at `/tmp/e17-selector-wf/scripts`. A second thread appended one comment line to that copy's `artifact_inventory.py` while the staged entry was a subprocess. Driver exit 0. Designation REFUSED, reason `selector_changed_during_run`, type `concurrent_mutator`. Selector hash before `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a`. Selector hash after `ec93b82ebbbe405d4c4369e4d81556aeca405c05785e9578d77a7aec9ce92b9e`. The live selector stayed at the before hash.

Clock fixtures omitted `generated_at`. Both designated CURRENT on their own fixture roots. Stamps `2026-12-25T14:08:52+05:30` and `2026-12-25T14:08:54+05:30`. The two bundle files were unequal.

A second `run_hermetic_generation(ROOT, generated_at="2026-12-25T12:02:41+05:30")` returned REFUSED, reason `snapshot_exists`. The directory names stayed `3967ea87754c9cae` and `3967ea87754c9cae-rerun`.

## 5. Artifact byte comparisons and binding

Copies A and B each matched the sealed snapshot on all four outputs: bundle 94,359 bytes, census 8,970, lookups 11,974, citation 9,640. Equality was `read_bytes()` against the sealed files.

Binding recomputed from the sealed artifact bytes:

| Check | Result |
|---|---|
| citation `source_bundle_sha256` equals the bundle file SHA-256 `40e23f7a…` | true |
| citation `source_bundle_path` equals `06_eval/context_assembly/live_request_e16.json` | true |
| citation `source_bundle_schema` equals `context-assembly-2` | true |
| citation `input_lineage` equals one row with that path, schema, and sha256 | true |
| bundle `producer_source_sha256` equals staged `scripts/context_assembly.py` | true |
| citation `producer_source_sha256` equals staged `scripts/raw_census.py` | true |
| both `generated_at` equal `2026-12-25T12:02:41+05:30` | true |
| both `traceability_is_not_reproducibility` | true |
| top-level absolute path strings | none |

Bundle scalars: schema `context-assembly-2`, type `context-bundle`, `produced_by` `context_assembly.emit_traced_bundle`, `producer_source_path` `scripts/context_assembly.py`, `checks_are_not_acceptance` true, `read_only` true, `writes_sources` false. Citation scalars: schema `raw-oid-citation-sample-2`, type `citation-sample`, fixture `LIVE`, `produced_by` `raw_census.build_traced_citation_from_bundle_file`, `producer_source_path` `scripts/raw_census.py`, `body_included` false, `measurement_is_not_acceptance` true, `safe_for_acceptance` false.

Check states, seven: `source-path-integrity` BLOCKED, `anchored-evidence-currency` UNRESOLVED, `stakeholder-omission` NOT_RUN, `instruction-reduction` PASS, `contradiction-detection` FAIL, `evidence-claim-measurement` FAIL, `current-truth-promotion` PASS. Pass 2, fail 2, not_run 1, blocked 1, unresolved 1. `inspect_artifact(..., kind="bundle")` returned CURRENT, `safe_for_acceptance` false, and the same state map.

## 6. What kind of test each probe was

| Probe | Kind |
|---|---|
| `before_producers` and `after_bundle` fixture hooks | same-thread `simulated_hook` |
| selector append during the staged subprocess | `concurrent_mutator` on a disposable copy |
| producer append after the bundle process exited and before the citation process started | sequential process boundary |
| child-only `raw.md` append | child behavior with the orchestrator hash check absent |
| author's `test_parse_raw_changed_during_the_producer_process` | author's concurrent subprocess test; passed; not repeated by the independent process |
| author's `test_append_challenge_is_a_lock_test_and_does_not_write` | author's lock test; passed |

## 7. Live inventory and acceptance

Discovery stayed on the existing non-recursive names. `live_request_e16.json` and `live_citation_sample_e16.json` are absent from those live directories.

| Kind | Path | Class | `safe_for_acceptance` |
|---|---|---|---|
| bundle | `06_eval/context_assembly/live_request_e06.json` | STALE | none |
| bundle | `06_eval/context_assembly/live_request_e07.json` | STALE | false |
| bundle | `06_eval/context_assembly/live_request_e10.json` | STALE | false |
| bundle | `06_eval/context_assembly/live_request_e13.json` | STALE | false |
| bundle | `06_eval/context_assembly/live_request_e14.json` | CURRENT | false |
| bundle | `06_eval/context_assembly/live_sample.json` | HISTORICAL | none |
| citation | `06_eval/raw_census/live_citation_sample.json` | HISTORICAL | none |
| citation | `06_eval/raw_census/live_citation_sample_e04.json` | HISTORICAL | none |
| citation | `06_eval/raw_census/live_citation_sample_e05.json` | HISTORICAL | none |
| citation | `06_eval/raw_census/live_citation_sample_e05_r2.json` | HISTORICAL | none |
| citation | `06_eval/raw_census/live_citation_sample_e06.json` | HISTORICAL | none |
| citation | `06_eval/raw_census/live_citation_sample_e07.json` | HISTORICAL | none |
| citation | `06_eval/raw_census/live_citation_sample_e08.json` | UNKNOWN | false |
| citation | `06_eval/raw_census/live_citation_sample_e10.json` | STALE | false |
| citation | `06_eval/raw_census/live_citation_sample_e13.json` | STALE | false |
| citation | `06_eval/raw_census/live_citation_sample_e14.json` | CURRENT | false |

`select_current` on the live root returns the Execution 14 bundle and the Execution 14 citation. Both acceptance probes refused, `ambiguous` false, `not safe for acceptance` true. The same acceptance refusal holds for the Execution 16 pair on the snapshot root. Combining the primary inventory with the witness inventory raises `SelectionError` containing `ambiguous` for both kinds. No live inventory promotion was performed. Acceptance was not changed.

## 8. Verified claims, unverified claims, and the reproducibility gap

Verified in this turn from files, subprocess stdout, or both:

- Producer and dependency hashes match the staged copies and the live files.
- Primary and witness artifacts match byte for byte, including the four outputs.
- The citation binds to the bundle path, schema, and file hash, and each artifact's producer hash matches the staged producer.
- Two fresh processes, same snapshot bytes and the declared environment, reproduced those four files byte for byte.
- Missing and changed producer dependencies are refused before a bundle is written.
- A producer change between the two child processes refuses the citation and leaves the bundle bytes equal to the sealed bundle.
- A simulated pre-producer source change is refused by the orchestrator. The child alone, given an already changed `raw.md`, writes a different bundle and returns 0.
- A concurrent selector change on a disposable copy refuses `selector_changed_during_run`. The live selector is unchanged.
- The live inventory's CURRENT pair remains the Execution 14 pair. Acceptance remains refused. A second live snapshot is refused because the snapshot already exists.
- `traceability_is_not_reproducibility` is true on both sealed artifacts and on the result record.

Unverified, and left unverified:

- A second interpreter and a second machine.
- An overlapping `parse_raw.py` race inside the independent process. The author's suite ran that test and it passed.
- Protection of the live control-plane originals against a writer outside this workflow.
- A pinned standard library, orchestrator, or selector inside the snapshot.

No probe failed unexpectedly. Nothing in this measurement blocked the verification itself.

The smallest remaining gap between the measured deterministic generation and a reproducible build is one bundle of unpinned inputs. The fresh pair matches only while the stamp is injected, the data files stay at the staged hashes, and the process is this CPython 3.14.3. Omitting the stamp admits the clock: the two fixture bundles were both CURRENT on their own roots and their bytes differed. The child accepts a changed `raw.md` and emits different bytes; the refusal of that change sits in the unstaged orchestrator. The interpreter, the standard library, the orchestrator modules, and the selector are outside the five-file manifest. `REPRODUCIBLE_BUILD_PROVEN` stays false.

## 9. Stop condition

This bounded slice is complete. The Execution 16 snapshot, witness, result, and report are intact. The fresh-process copies reproduced the four sealed artifacts byte for byte under the declared stamp and environment. Refusal behavior for a missing dependency, a changed dependency, a producer change between the two processes, an undeclared `PYTHONPATH`, a missing stamp, a simulated source change, a concurrent selector change, and a second live snapshot matched the tokens above. The live CURRENT pair remains the Execution 14 pair. Acceptance remains refused. `REPRODUCIBLE_BUILD_PROVEN` remains false. The temporary verifier and its `/tmp` trees are removed after this seal. Execution 18 was not started.

Seal of the bytes above this line: 26823 bytes, SHA-256 `d0c565bb43df235645ee762939637e070a9225ef69935126de6cb63a54f307fa`.
