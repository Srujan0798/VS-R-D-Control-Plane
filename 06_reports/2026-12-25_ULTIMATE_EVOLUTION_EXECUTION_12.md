# VS-RDCP Ultimate Evolution — Execution 12

Date of the order: 2026-12-25. Measurements in this file were taken on 2026-12-25. Component: producer provenance metadata and artifact lineage for newly generated context bundles and citation samples. Status: IMPLEMENTED and TESTED. Not INDEPENDENTLY_VERIFIED. Not ACCEPTED. Not RUNNING.

This slice stamps artifacts that the new entry points emit. It leaves `assemble()`, `build_citation_sample()`, and `build_citation_from_bundle_file()` unstamped, leaves the selector's classification rules untouched, and writes the new pair under filenames the live inventory globs do not return. Execution 10 and the historical artifacts keep the bytes measured before this slice.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | `context_assembly.emit_traced_bundle` and `raw_census.build_traced_citation_from_bundle_file` record the provenance fields in §2 on artifacts they emit. The two Execution 12 files in §4 were produced by those functions at 09:29:36 IST. `scripts/test_execution_12.py` exercises the contract. The selector file was not edited. |
| TESTED | Twelve suite files were run from `scripts/` on 2026-12-25. Their logs finished between 09:29:55 and 09:33:02 IST. 196 unique test cases, 340 executions including the nested re-runs, 4 failures, 0 errors. The 4 failures are the inherited Execution 10 currency assertions, already failing at 09:25:00 IST, before either producer was edited. See §6. |
| INDEPENDENTLY_VERIFIED | Not granted. The producer edits, the runs, the artifacts, and this report were produced and read inside one session. |
| RUNNING | Nothing in this slice is a process. The suites are one-shot commands. No service was started. |
| ACCEPTED | Not granted. `acceptance_granted` is false. `safe_for_acceptance` is false. `require_acceptance_safe=True` raises. Provenance fields are not an acceptance input. |

## 0. Authorization basis

The active order was not edited. At the preflight, 2026-12-25 09:23:55 IST, at the 09:33:02 IST snapshot, and again at 09:36:15 IST, `01_portfolio/L2_ACTIVE_ORDER.md` was 198,486 bytes, SHA-256 `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86`, mtime 2026-12-24 23:11:30 IST, 1,364 lines. That is the same file Execution 10 assembled against and Execution 11 revalidated. The L2 clauses Execution 11 recorded from that hash therefore still sit where Execution 11 recorded them: L77 and L126, L143–144, L225, L264, L395, and L483. This execution did not re-read those lines and did not re-derive them.

The order file has no clause that names this slice. The authority for this slice is the owner's direct Execution 12 order in this session. No project repository was edited, no worker was dispatched, and no other session was contacted.

## 1. Preflight

Baseline: `/tmp/e12_preflight.json`, taken 2026-12-25 09:23:55 IST, before this execution's writes. `scripts/` integrity below is SHA-256 of file bytes.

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
| `00_SOURCE_VAULT/00_INDEX.md` | 17,799 | `52dfaf0160dc8a63a54f4c4662859168aa16b107b6a82a68a74b650afbc12eaf` | 2026-12-25 02:28:43 |
| `04_dispatch/TASK_CHECKPOINT_STORE.json` | 53,837 | `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3` | 2026-12-17 17:50:28 |
| `04_dispatch/SWARM_REGISTRY.json` | 15,193 | `81ea150e3d7422147438457f880c7e363f183e123a6d47ce4cd5385d26c4837e` | 2026-12-15 00:48:10 |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | 2026-12-18 11:39:59 |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | 2026-12-02 10:29:22 |
| `scripts/execution_gate.py` | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | 2026-12-17 11:23:09 |
| `scripts/context_assembly.py` | 64,397 | `165e43b5384cd40324026ca2bfb6365eb6246276f91fe425511118115c009711` | 2026-12-24 02:21:35 |
| `scripts/artifact_inventory.py` | 17,016 | `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a` | 2026-12-24 16:25:32 |
| `scripts/raw_census.py` | 55,571 | `91a263e400ad24bb37fd665e57d2b6be8b7eb5157a2523ffa7f37eba5892c829` | 2026-12-24 23:09:18 |
| `scripts/evidence_claims.py` | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` | 2026-12-18 11:35:19 |
| `06_eval/context_assembly/live_request_e10.json` | 92,661 | `3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00` | 2026-12-24 23:14:25 |
| `06_eval/raw_census/live_citation_sample_e10.json` | 9,018 | `f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003` | 2026-12-24 23:14:25 |
| `raw.md` | 7,568,092 | `52deca68aab3a7ad2d3e101d9554aaeb790d0031592e1db7e029cdc95bbef86f` | 2026-12-25 02:27:57 |

`scripts/test_execution_12.py`, `06_eval/context_assembly/e12/live_request_e12.json`, `06_eval/raw_census/e12_citation_sample.json`, and this report did not exist at the preflight. The concerns path `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` was absent. `06_reports/2026-12-18_NIGHT_SEND_PACK.md` was absent. Neither file was opened.

### Execution 10 chain at 09:23:55 IST

The unmodified selector classified `live_request_e10.json` as STALE. `reason_count` was 1. The first reason was that the recorded hash for `raw.md` no longer matches disk. Schema remains `context-assembly-2`. The file has no `generated_at` and no `produced_by`. Check summary: total 7, pass 2, fail 2, not_run 1, blocked 1, unresolved 1, `safe_for_acceptance` false. States: source-path-integrity BLOCKED, anchored-evidence-currency UNRESOLVED, stakeholder-omission NOT_RUN, instruction-reduction PASS, contradiction-detection FAIL, evidence-claim-measurement FAIL, current-truth-promotion PASS.

Of the eight recorded source rows, seven still agreed with disk: the order, the owner-instruction register, `execution_gate.py`, the Hack7 gate, and `portfolio_state.yaml` were PRESENT and matched; the concerns row was BLOCKED with no hash; the night-send row was EXPECTED_ABSENT with no hash. `raw.md` was PRESENT and did not match. The citation file's recorded bundle hash still matches the Execution 10 bundle file. The citation is STALE because its parent bundle is STALE. Schema `raw-oid-citation-sample-2`, source schema `context-assembly-2`, no generation stamp, `safe_for_acceptance` false.

`select_current` on the live inventory raised for both kinds. No CURRENT bundle and no CURRENT citation were inside the inventory globs. Execution 11 had classified this same pair as CURRENT when `raw.md` was 7,553,796 bytes, SHA-256 `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595`. The file is now 7,568,092 bytes. The delta is 14,296 bytes. This execution did not open `raw.md`, did not print it, and did not rebuild the Execution 10 pair.

A three-test baseline at 09:25:00 IST, log `/tmp/e12_baseline_live.txt`, ran in 0.043s and failed 3, errored 0, before either producer edit: Execution 09 line 462, Execution 10 line 409, and Execution 11 line 140, each `STALE` against an expected `CURRENT`.

### Anchor at 09:23:55 IST

`resolve_anchor` on `No agent sends` with the default unique policy and the recorded range `(720, 738)` returned status AMBIGUOUS, method `unresolved_ambiguous`, 24 candidate line numbers, text null, `line_start` null. None of the 24 lines falls inside 720–738. Line 720 is absent. The eighth candidate is 811. The candidate numbers were 508, 582, 644, 676, 740, 770, 792, 811, 824, 837, 842, 851, 856, 872, 878, 886, 892, 900, 906, 930, 937, 969, 976, 1152. No order line was printed. The order bytes are unchanged through 09:36:15 IST, and this execution did not edit the resolver. The candidate set above is the measurement of those bytes. No candidate was selected.

### Already moved before this slice

These paths differ from the bytes Execution 11 sealed. They were already at the hashes in the table above when this preflight ran. This execution did not revert them and did not adopt prose from them.

| Path | Execution 11 record | This preflight |
|---|---|---|
| `10_OPERATIVE_PROTOCOL_SET_2026-12-24.md` | 6,160 / `105663d2d0170abd14f669ed54eafd8b4c890cd5819ddf79f7d1097044b37404` at 00:47:43 IST | 7,879 / `b514914ac4d178809fe89606157a9a447b5476b0248e209336c0fa27ac292314`, mtime 02:28:21 IST |
| `01_portfolio/CURRENT_LIVE_STATE.md` | 431,318 / `b974a85f304d0d89547c54778c6dbf0849f4ad80b48b12d7b0b69ff44d1883c5` | 435,059 / `55484bfc81782a94e6be8e9deeafb57054801eb6497c29c5235053832a780612`, mtime 05:36:08 IST |
| `01_portfolio/project_registry.yaml` | 14,727 / `c6f21c1b7f404cdc525466a6be78c5277a1853e7c70c7e269847e119f67ad408` | 16,637 / `bfccab3618a38cb6cb3b07c80b603a571aec746ada27cb36567da843d0387936`, mtime 05:36:08 IST |
| `00_SOURCE_VAULT/00_INDEX.md` | 16,968 / `0baa28468bff5494b0d755c0b48546c39c18bf728149a21b0371c442bf251a3b` | 17,799 / `52dfaf0160dc8a63a54f4c4662859168aa16b107b6a82a68a74b650afbc12eaf`, mtime 02:28:43 IST |
| `raw.md` | 7,553,796 / `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595` | 7,568,092 / `52deca68aab3a7ad2d3e101d9554aaeb790d0031592e1db7e029cdc95bbef86f`, mtime 02:27:57 IST |

The protocol-set file's own text was not used as authority for this slice. Its measured hash is the row above. `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` was hashed at 2,949 bytes; its mtime is 2026-12-24 11:16:46. That measurement stands on its own.

## 2. Provenance contract

The contract is producer traceability. `producer_source_sha256` is the SHA-256 of the producer file bytes at stamp time. `traceability_is_not_reproducibility` is set true on every stamped artifact. The stamp does not pin the interpreter, a closure beyond the recorded lineage rows, or a rebuild recipe. A reproducible build was not demonstrated. A timestamp is not freshness, and a producer name is not a source hash.

Schemas stay `context-assembly-2` and `raw-oid-citation-sample-2`. A new schema would be UNKNOWN to the unmodified selector. The selector file is still `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a`. CURRENT, STALE, HISTORICAL, UNKNOWN, and acceptance keep the rules Execution 11 measured. No contract defect required a selector edit.

Fields added only by `attach_producer_provenance`, after the unstamped builder returns:

| Field | Rule |
|---|---|
| `generated_at` | Timezone-aware ISO-8601, `YYYY-MM-DDTHH:MM:SS` with optional fraction and either `Z` or a numeric offset. `datetime.now().astimezone().isoformat(timespec="seconds")` when the caller passes none. Naive, date-only, and time-only values raise `AssemblyError`. |
| `produced_by` | A dotted code path, hardcoded to the emitting function. `context_assembly.emit_traced_bundle` or `raw_census.build_traced_citation_from_bundle_file`. Running as `__main__` does not record `__main__`. |
| `producer_source_path` | Path of the producer file, relative to the workspace when the file is under the root, absolute otherwise. |
| `producer_source_sha256` | SHA-256 of that file at stamp time. Traceability of the file that ran. |
| `artifact_type` | `context-bundle` or `citation-sample`. |
| `artifact_schema` | Copy of the artifact's existing `schema`. |
| `traceability_is_not_reproducibility` | `true`. |
| `input_lineage` | For a bundle, `{path, status, sha256}` copied from `source_integrity`. PRESENT and RELOCATED require a 64-hex hash. BLOCKED and EXPECTED_ABSENT must have a null hash. Long `reason` strings are not copied. For a citation, one row `{path, schema, sha256}` of `source_bundle_path`, `source_bundle_schema`, and `source_bundle_sha256`. Relative path only. `..` and absolute paths are refused. |

A second stamp is refused when any of those fields is already present. `attach_producer_provenance` returns a shallow copy. `build_traced_citation_from_bundle_file` wraps `AssemblyError` as `CensusError`. `build_citation_from_bundle_file` still raises `CensusError` if `generated_at` or `produced_by` is present on the unstamped sample.

`context_assembly.main` now calls `emit_traced_bundle`. The write-path checks and the print line are unchanged. `raw_census.main` was not changed. It still writes an unstamped citation. The Execution 12 citation was not produced by `raw_census.main`.

## 3. Exact producer changes

| Path | Before | After |
|---|---|---|
| `scripts/context_assembly.py` | 64,397 bytes, `165e43b5384cd40324026ca2bfb6365eb6246276f91fe425511118115c009711` | 71,407 bytes, 1,781 lines, `f425227991b38c618c21266ac7b9c2a2cddf03c09a00a4825f2924801ab87f8c`, mtime 2026-12-25 09:27:36 |
| `scripts/raw_census.py` | 55,571 bytes, `91a263e400ad24bb37fd665e57d2b6be8b7eb5157a2523ffa7f37eba5892c829` | 56,945 bytes, 1,447 lines, `e1b333d549be72530a25a89a3385b925da28d254f202f2544f2c803192933c00`, mtime 2026-12-25 09:27:36 |

`scripts/artifact_inventory.py` stays 17,016 bytes, `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a`. `scripts/test_execution_06.py`, `test_execution_09.py`, `test_execution_10.py`, and `test_execution_11.py` were not edited. Their preflight hashes are unchanged at 09:33:02 IST and at 09:36:15 IST.

`scripts/test_execution_12.py` is new: 27,301 bytes, 593 lines, SHA-256 `6bd29dc33061d3278ea18ffa982908aa6e5a08773586e57cfdb9d650ba1acc67`, mtime 2026-12-25 09:29:19. It does not import or re-run older suites. It does not open the concerns file, does not print withheld lines, and does not print statement text.

| Test | What it requires |
|---|---|
| `test_new_bundle_carries_parseable_provenance_and_copied_lineage` | Timezone-aware stamp, producer fields, and lineage copied from source rows without the long reason. |
| `test_naive_or_date_only_timestamp_is_refused` | Naive and date-only stamps raise. A `Z` stamp is accepted. |
| `test_emit_traced_bundle_names_its_own_entry_point` | `produced_by` is `context_assembly.emit_traced_bundle`. The unit path patches the live request and `assemble`, so it does not open the concerns path or `raw.md`. |
| `test_traced_citation_records_the_bundle_path_schema_and_hash` | Citation path, schema, and hash equal the bundle file. The unstamped builder still omits stamps when the bundle itself has them. |
| `test_missing_or_malformed_lineage_fails_closed` | Missing lineage, a null hash on PRESENT, a hash on BLOCKED, a non-hex hash as STALE, a null path as UNKNOWN, and a missing file as `CensusError`. |
| `test_source_or_bundle_mutation_stays_stale_despite_a_later_stamp` | A changed source or a changed bundle file stays STALE when the stamp says 2099. |
| `test_two_current_candidates_stay_ambiguous` | Two CURRENT candidates with different timestamps stay ambiguous. An explicit path policy may name one and still returns `acceptance_granted` false. |
| `test_provenance_cannot_promote_failed_or_historical_artifacts` | FAIL checks can be CURRENT while `require_acceptance_safe` raises. A schema-1 artifact with provenance stays HISTORICAL. |
| `test_a_second_stamp_is_refused` | A second call raises. |
| `test_filenames_outside_the_inventory_globs_are_not_silent_current_winners` | The live inventory omits the Execution 12 names, `select_current` raises, and an explicit inspect can still say CURRENT. |
| `test_historical_and_e10_bytes_are_unchanged_and_unstamped` | Recorded sizes and hashes match, and those files lack provenance keys. |
| `test_e10_classification_follows_recorded_hashes` | STALE when any recorded source hash mismatches disk. CURRENT only when every recorded hash matches. The test does not hardcode a `raw.md` mismatch. |
| `test_live_e12_artifacts_match_their_entry_points_and_are_not_accepted` | Both live files match their entry points, schemas, types, and lineage, and acceptance is refused. |

## 4. New artifacts

Emitted at 2026-12-25 09:29:36 IST. Log `/tmp/e12_emit.json`. The emitter refused to continue if the concerns path existed or the night-send pack existed, snapshotted watched hashes, refused to write if a hashed source moved during assembly, and refused to overwrite an existing destination. Races: none. Execution 10 bytes unchanged: true. Live `inventory()` contains the Execution 12 paths: false.

| File | Bytes | SHA-256 | Producer |
|---|---:|---|---|
| `06_eval/context_assembly/e12/live_request_e12.json` | 94,359 | `9de37472309526687d04dd997edc328d1041cf716daea9c86d433fdb5781b88a` | `context_assembly.emit_traced_bundle` |
| `06_eval/raw_census/e12_citation_sample.json` | 9,648 | `ce390a684510d0ba37853b8ef59b0a4b40607936a3d73fdfaa3b0a62957d654f` | `raw_census.build_traced_citation_from_bundle_file` |

Both files record `generated_at` `2026-12-25T09:29:36+05:30`. The citation was written in the same second as the bundle. Ordering inside that second is not claimed. `traceability_is_not_reproducibility` is true on both.

Bundle: `artifact_type` `context-bundle`, `artifact_schema` and `schema` `context-assembly-2`, `producer_source_path` `scripts/context_assembly.py`, `producer_source_sha256` `f425227991b38c618c21266ac7b9c2a2cddf03c09a00a4825f2924801ab87f8c`. That digest equals the producer file at 09:33:02 IST and at 09:36:15 IST. Explicit inspect at emission: CURRENT, `reason_count` 0. Check summary matches the Execution 10 shape and is still not acceptance: total 7, pass 2, fail 2, not_run 1, blocked 1, unresolved 1, `safe_for_acceptance` false. The same seven states are on the file. `input_lineage` has eight rows: order PRESENT hashed; concerns BLOCKED unhashed; owner register PRESENT hashed; `raw.md` PRESENT hashed and matching the 7,568,092-byte file; `execution_gate.py` PRESENT hashed; Hack7 gate PRESENT hashed; `portfolio_state.yaml` PRESENT hashed; night-send EXPECTED_ABSENT unhashed. Every hashed row was compared with disk immediately before the write. The bundle body contains statement text and is not printed here.

Citation: `artifact_type` `citation-sample`, `artifact_schema` and `schema` `raw-oid-citation-sample-2`, `producer_source_path` `scripts/raw_census.py`, `producer_source_sha256` `e1b333d549be72530a25a89a3385b925da28d254f202f2544f2c803192933c00`. That digest equals the producer file at 09:33:02 IST and at 09:36:15 IST. `source_bundle_path` is `06_eval/context_assembly/e12/live_request_e12.json`. `source_bundle_schema` is `context-assembly-2`. `source_bundle_sha256` equals the bundle file hash above. `input_lineage` has that one row. Explicit inspect at emission: CURRENT, `reason_count` 0, `safe_for_acceptance` false. `select_current` on that citation view returned the path with `acceptance_granted` false and `checks_are_not_acceptance` true. `require_acceptance_safe=True` raised `SelectionError`.

The bundle path is under `06_eval/context_assembly/e12/`, outside the non-recursive glob `06_eval/context_assembly/*.json`. The citation name `e12_citation_sample.json` does not match `live_citation_sample*.json`. `write_public_json` requires the parent directory to be exactly `06_eval/raw_census`, so the citation was not placed in a subdirectory. The live inventory therefore still has no CURRENT artifact. An explicit inspect is how these two files are classified. They were not installed as a silent replacement for the Execution 10 pair.

At 09:33:02 IST the producer hashes inside both artifacts still equalled the producer files, and `raw.md` was still `52deca68aab3a7ad2d3e101d9554aaeb790d0031592e1db7e029cdc95bbef86f`. The lineage conditions measured at emission had not moved. The 09:33:02 snapshot recorded the provenance fields and the check states; it did not call `select_current` again.

## 5. Lineage, classification, and historical bytes

Execution 10, reconfirmed at 09:36:15 IST:

| File | Bytes | SHA-256 | Classification at 09:23:55 IST |
|---|---:|---|---|
| `06_eval/context_assembly/live_request_e10.json` | 92,661 | `3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00` | STALE, parent of the citation |
| `06_eval/raw_census/live_citation_sample_e10.json` | 9,018 | `f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003` | STALE because the parent is STALE |

Historical files, same bytes at the preflight and at 09:36:15 IST. The Execution 12 live test also required these hashes and required the files to lack `generated_at`, `produced_by`, `producer_source_sha256`, and `input_lineage`. That test passed.

| File | Bytes | SHA-256 |
|---|---:|---|
| `06_eval/context_assembly/live_request_e07.json` | 92,661 | `7f1675618f3974f113ad4d8e0d75806c3aceecfbc575473211e45f2e15aef017` |
| `06_eval/context_assembly/live_request_e06.json` | 85,463 | `f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe` |
| `06_eval/context_assembly/live_sample.json` | 79,416 | `62a2dd67f7c275431cf1f3d32b5f289ddf280ca223eac9d528736bd8a43890f2` |
| `06_eval/raw_census/live_citation_sample.json` | 3,763 | `1c75e0eb75d284cef9ba2a762a1db8346dc02901f74f68a27ed17bf95cbae754` |
| `live_citation_sample_e04.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `live_citation_sample_e05.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `live_citation_sample_e05_r2.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `live_citation_sample_e06.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `live_citation_sample_e07.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `06_eval/raw_census/live_citation_sample_e08.json` | 10,788 | `2de62fda6642fa7f997ad6f44ebed870668cc9931a42d8f9d8854eca55b9e7a2` |

The five identical 7,118-byte citations live in `06_eval/raw_census/` under the names in the table. No historical file was overwritten, deleted, renamed, or relocated. No provenance key was written back onto them.

## 6. Regression

Python: 3.14.3 (`sys.version` `3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)]`). No package was installed. Working directory: `scripts/`. Logs: `/tmp/e12_tests/`. The shell printed `/Users/srujansai/.profile: line 1: /Users/srujansai/.cargo/env: No such file or directory` before Python started. That line is environment noise. It is not a test result.

There is no `test_execution_01.py`, `test_execution_02.py`, or `test_execution_03.py`. Three `python3 -m unittest` invocations of those names each reported one loader error. They are excluded from the counts. Execution 01 through Execution 03 behavior remains inside the later suites, as Execution 11 counted it.

| Command | Tests | Time | Result | Exit | Log finished (IST) |
|---|---:|---:|---|---:|---|
| `python3 -m unittest test_execution_12` | 13 | 0.055s | OK | 0 | 09:29:55 |
| `python3 -m unittest test_context_assembly` | 14 | 0.001s | OK | 0 | 09:30:03 |
| `python3 -m unittest test_raw_census` | 13 | 21.325s | OK | 0 | 09:30:25 |
| `python3 -m unittest test_execution_04` | 28 | 13.116s | OK | 0 | 09:30:38 |
| `python3 -m unittest test_execution_05` | 12 | 0.044s | OK | 0 | 09:30:38 |
| `python3 -m unittest test_execution_06` | 23 | 0.110s | OK | 0 | 09:30:38 |
| `python3 -m unittest test_execution_07` | 17 | 0.068s | OK | 0 | 09:30:38 |
| `python3 -m unittest test_execution_08` | 26 | 78.242s | OK | 0 | 09:31:57 |
| `python3 -m unittest test_execution_09` | 16 | 0.165s | 1 failure | 1 | 09:31:57 |
| `python3 -m unittest test_execution_10` | 15 | 0.090s | 1 failure | 1 | 09:31:57 |
| `python3 -m unittest test_execution_11` | 8 | 0.040s | 2 failures | 1 | 09:31:57 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 | 09:33:02 |

**196 unique test cases; 4 failures; 0 errors.**

The unique count is the sum of those twelve `testsRun` values, each suite file counted once: 13+14+13+28+12+23+17+26+16+15+8+11.

**Executions versus unique cases.** `test_execution_04.py` still runs the Context Assembly suite (14). `test_execution_05.py` through `test_execution_09.py` still each run that suite (14) plus the synthetic census suite (12), which is 26 per suite. That is 14 + 130 = 144 nested executions. `test_execution_10.py`, `test_execution_11.py`, and `test_execution_12.py` do not re-execute older suites. The parent suites that contain the nested runs exited 0, so those 144 nested executions passed. **340 executions of 196 unique cases.**

The four failures, all `AssertionError: 'STALE' != 'CURRENT'`:

| Suite | Test | Line |
|---|---|---:|
| `test_execution_09.py` | `test_the_live_current_chain_is_selected_by_lineage_and_not_accepted` | 462 |
| `test_execution_10.py` | `test_fresh_chain_is_current_and_not_accepted` | 409 |
| `test_execution_11.py` | `test_live_e10_chain_is_current_by_lineage_and_not_accepted` | 140 |
| `test_execution_11.py` | `test_live_source_rows_match_disk_without_opening_unhashed_sources` | 174 |

The fourth assertion fails on the classification check before its hash loop. The cause is the `raw.md` byte change already measured at 09:23:55 IST. The same three currency assertions failed at 09:25:00 IST, before the producer edits. The tests were not weakened and were not rewritten to expect STALE. The Execution 10 artifacts were not rebuilt.

An earlier synthetic-only run of 10 Execution 12 tests is not added. Not run: `execution_gate.py`, South `run_gate.py`, medical verifiers, OCR, and any dispatch. Execution 13 was not started.

## 7. Protected-file integrity

Comparison: `/tmp/e12_final.json`, taken 2026-12-25 09:33:02 IST, against `/tmp/e12_preflight.json`. A further hash of the producers, the selector, the order, `raw.md`, the Execution 10 pair, the Execution 12 pair, the historical artifacts in §5, and the Execution 10 and Execution 11 reports at 09:36:15 IST matched that snapshot. This report was absent at 09:36:15 IST and is written after it.

Of the 29 paths in the 09:33:02 snapshot, 23 match the preflight byte-for-byte. Two are the producers in §3. Three were created by this execution and are in §3 and §4. `scripts/test_evidence_claims.py` was absent from the preflight key list. At 09:33:02 IST it was 6,574 bytes, SHA-256 `e927a26a01793fe208aac2bef76869e51fd53ddfe8ded97adf60c631b7e90238`, mtime 2026-12-18 11:35:19. It was not edited. This report is the fourth file created by this execution, and its hash is the seal below.

Unchanged from 09:23:55 IST through 09:33:02 IST: the active order, the operative protocol set, the source-file map, `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md`, `CURRENT_LIVE_STATE.md`, `project_registry.yaml`, `portfolio_state.yaml`, `00_SOURCE_VAULT/00_INDEX.md`, the checkpoint store, `SWARM_REGISTRY.json`, `claims.jsonl`, the Hack7 gate, `execution_gate.py`, `artifact_inventory.py`, the Execution 10 report (`53249358448c86a1fc707ce484380b66e18dbb12d836fbd70717e7abe7cad8c7`), the Execution 11 report (`60ba2a34ca7d742f326817e4f4bbaa5a33d6cf88b797acd67a40841565e2f18e`), both Execution 10 artifacts, `raw.md`, and `test_execution_06.py`, `test_execution_09.py`, `test_execution_10.py`, and `test_execution_11.py`. No claim line was appended. No Hack7 box was checked. The concerns path was still absent at 09:33:02 IST. The night-send pack was still absent. No project repository was touched.

The only protocol-directory file whose mtime is later than the Execution 11 seal is `10_OPERATIVE_PROTOCOL_SET_2026-12-24.md`, and that mtime is 02:28:21 IST, before this preflight. No further protocol-directory change occurred during this slice.

## 8. What remains unresolved

- **The owner anchor is unresolved.** The 24 candidates in §1 were measured. None was selected. `WITHHELD_ORDER_RANGE` stays `(720, 738)`. Lines 720–738 were not printed. Re-deriving that range remains an owner decision.
- **The concerns source remains BLOCKED.** The path is absent. It was not opened, repaired, or moved.
- **The Execution 10 chain is STALE** because `raw.md` changed before this slice. This execution did not rebuild it and did not edit the tests that still expect CURRENT.
- **The Execution 12 pair is current by explicit inspect and is not accepted.** Failed, blocked, unresolved, and not-run checks remain on the bundle. Provenance does not change that.
- **Producer hashes are traceability.** They are not a reproducible-build identifier. See §2.
- **Independent verification is not granted.** See the status table.
- **External readers remain unresolved.** This clone did not contact other sessions.
- **The order file has no clause naming this slice.** Authority is the direct Execution 12 order.
- **Files that moved before 09:23:55 IST stay where that preflight found them.** See §1. They were not reverted.

## 9. Stop condition

This bounded slice is complete. Newly emitted bundles and citations from the two traced entry points carry generation time, the emitting function, the producer file hash, the artifact type and schema, and the lineage hashes. The Execution 12 pair records those fields and sits outside the live inventory globs. Historical bytes, including Execution 10, are unchanged. The selector and the acceptance rule are unchanged. Execution 13 was not started.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.
Seal of the bytes above this line: 30651 bytes, SHA-256 `56463ccbbed466c1f1e1f6343ab17e30161855e9b2fd7b4519e98bd5e425595b`.
