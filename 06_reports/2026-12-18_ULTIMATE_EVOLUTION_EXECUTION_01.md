# VS-RDCP Ultimate Evolution — Execution 01

Context intelligence and evidence intelligence. Reconciliation plus the first safe slice.

Status of this document:

| Word | What it means here |
| --- | --- |
| DESIGN | The ten-component reconciliation and the data models in sections 3–7. A design is not an installed service. |
| IMPLEMENTED | `scripts/evidence_claims.py` and `scripts/test_evidence_claims.py` exist on disk. |
| TESTED | `python3 test_evidence_claims.py` from `scripts/` ran 11 tests and exited 0. |
| VERIFIED | SHA-256 measurements taken in this execution and stored, or read directly from a named file in this execution. |
| RUNNING | Nothing in this slice is a process. The module is a library and a one-shot command. |
| ACCEPTED | Not granted. Byte measurement is not owner acceptance, clinical acceptance, or a release. |

This session did not message an agent, did not contact Vinay, Nilesh, or Harshil, did not edit `raw.md`, `L2_ACTIVE_ORDER.md`, `portfolio_state.yaml`, `project_registry.yaml`, `TASK_CHECKPOINT_STORE.json`, medical pages, zips, or the night pack, and did not start a paused lane.

## 1. Fresh baseline and evidence

Measured immediately before this report, 18 Dec 2026:

`01_portfolio/L2_ACTIVE_ORDER.md` is 96,483 bytes, mtime 2026-12-18 11:21:59, SHA-256 `d715c3b6184ad47c083604eb482f192a182f720a9988937e971d76e258e3c757`, 562 lines. The same digest was measured again after the tail was read. The tail through "Hollow box count, 18 Dec 2026 11:21 IST" was read in this execution. The middle of the file, before line 500, was not opened in this execution. Because the digest matches the bytes, the tail that was read is the tail of that digest.

Tail that governs this slice:

- The owner stated he held only RAG-RL and Vault Vision, and that stopping the other lanes wasted the night. That correction stands. RAG-RL and Vault Vision stay paused.
- The 11:11 morning file still records MediaCell as OWNER_HOLD and Theme B as BLOCKED. Those words are that file as written at 11:11.
- Send stays forbidden. MediaCell rights stay MISSING 10/10. Theme B has no holdout. Medical release stays blocked. The six Theme A FAIL verdicts stand. 42/42 stays separate from 131/168.
- No OCR was started by this execution. MED-V6-GEOM was not rerun. Checkbox constants were not moved.

`raw.md` is 7,288,637 bytes, mtime 2026-12-17 17:01:32, SHA-256 `ad3ad1885facdae9d1a522fd502702d8cf7638833aaeb85dcbd5746cdf7a3546`. Unchanged from the reconstruction measurement.

`06_reports/2026-12-18_MORNING_STATUS.md` is 1,742 bytes, mtime 2026-12-18 11:11:52, SHA-256 `fc23fc2019e99b97231a5b11a403c93a5cd123bbf09051b67e4913aca87f48bc`. The active order says no lane is VERIFIED_COMPLETE and the overnight loop stops on that write. This execution did not rewrite it.

`01_portfolio/CURRENT_LIVE_STATE.md` is 324,723 bytes, mtime 2026-12-18 01:24:27, SHA-256 `734bcdda073a66b9e3c8ca7336fc793922cce672f7f7cd18f43b91a6cf487e1a`. The header says last refreshed 2026-12-18T01:24:24+05:30. This execution opened the first 30 lines. The rest of that projection was not opened. The 11:21 active order is newer than that header, so the projection is STALE as a current-order document. Sentences inside it stay the file's own report.

`01_portfolio/portfolio_state.yaml` is 13,734 bytes, SHA-256 `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d`. `last_updated` is `2026-12-14T10:00:00+05:30`. STALE against the 18 Dec order. Its `hack7_status` says RAG-RL and Medical Dataset are `reviewed-core-0.1.0-independent-adapter-adopted`. That sentence is the file's claim. It conflicts with the unchecked portfolio gate below. This execution did not rewrite the yaml.

`01_portfolio/project_registry.yaml` is 7,929 bytes, SHA-256 `ac6ee21d2b9ba6478341a6ddac3a0a57f9bfe6d108f2dbbe3f1e537b917a54ba`. It still names a 3 Dec 2026 live alias and older agent ids. Those ids are REGISTERED in that file. This execution did not bind any id to a process.

Hack7 portfolio gate `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` is 1,404 bytes, SHA-256 `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd`. The unit test read it: 14 open checkboxes, 0 checked. SPECIFIED_ONLY.

South `harness/hack7/VERSION` and `harness/hack7/core/VERSION` are each 6 bytes, mtime 2026-12-03 22:52:50, SHA-256 `297b50f08386d3521f8fdaf2f78eb8d9d0acdf452d2e61596905fba37208c792`. The unit test read the harness VERSION as `0.1.2`. The core files are IMPLEMENTED as files. The portfolio adoption gate did not pass.

Archive `02_memory/sources/owner_directives/2026-12-15/raw_source_archive_2026-12-10.md` is present, 5,262,066 bytes. This execution checked size and presence. It did not recompute that file's SHA-256.

`04_dispatch/TASK_CHECKPOINT_STORE.json` is present, 53,837 bytes. Not opened. Not written.

`06_reports/2026-12-17_NIGHT_SEND_PACK.md` is 1,802 bytes, SHA-256 `44d5767ae694fec855e27664f8960dce04dd07607fe3503863e881bee7335b1b`. Not rewritten. `06_reports/2026-12-18_NIGHT_SEND_PACK.md` was not created.

Theme B return `05_returns/zee/L1_THEME_B_RAMP_HOLD_2026-12-17.md` is 687 bytes, SHA-256 `e7fac9f2ddc6366de9611b31e75ea5b3f418c04480ba42cd0f5afa3bd3734cae`. The reconstruction's earlier 326-byte digest is history.

A filename search under the control plane for `orcl2`, `orc-l2`, and `orcl` returned 0 paths. There is no OrcL2 product file in this control plane.

Process census, port check, and a second reviewer were not repeated. Q9 stays partial: the same session wrote this report.

## 2. Existing architecture and exact paths

The control plane is a file governance system. The role in `Agents.md` and `Claude.md` is `VS-PORTFOLIO-ORCHESTRATOR`. It classifies, records, routes, and checks. It does not implement project code.

Hierarchy that is actually in the files:

- `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` states owner, then L2, then L1 bosses, then L0 leads, then workers.
- `scripts/execution_gate.py` encodes report targets `worker -> l0`, `l0 -> l1`, `l1 -> l2`, `l2 -> owner`.
- `01_portfolio/project_registry.yaml` names `VS-PORTFOLIO-ORCHESTRATOR` and project L1/L0 session names. Its statuses are older than the 18 Dec order.
- South `harness/hack7/ARCHITECTURE.md` exists (9,052 bytes). This execution did not re-read that body. A prior reconstruction recorded a different numbering axis in that file. That sentence stays REPORTED_ONLY until the body is opened again.

Hack7 files located this execution, sizes in bytes:

| Path | Bytes |
| --- | --- |
| `09_hack7_adaptation/HACK7_MASTER_SPEC.md` | 16,375 |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 |
| `/Users/srujansai/Desktop/South/harness/hack7/VERSION` | 6 |
| `/Users/srujansai/Desktop/South/harness/hack7/core/modes/council.py` | 7,038 |
| `/Users/srujansai/Desktop/South/harness/hack7/core/loop/loop_runner.py` | 6,442 |
| `/Users/srujansai/Desktop/South/harness/hack7/core/graph/dag.py` | 5,314 |
| `/Users/srujansai/Desktop/South/harness/hack7/core/f8_state/event_log.py` | 5,764 |
| `/Users/srujansai/Desktop/South/harness/hack7/core/f9_control/task_fsm.py` | 2,859 |
| `/Users/srujansai/Desktop/South/harness/hack7/core/gates/run_gate.py` | 7,692 |
| `/Users/srujansai/Desktop/South/harness/hack7/core/gates/check_layers.py` | 8,102 |

Those core files were located. They were not executed. `run_gate.py` was not run. The portfolio checklist stays unchecked, so the core stays in South.

Reusable mechanisms read this execution, and not executed against live state:

- `scripts/task_checkpoint_store.py`. Class `TaskCheckpointStore`. Default store `04_dispatch/TASK_CHECKPOINT_STORE.json`. Schema `vs_rdcp_task_checkpoint_store_v1` with keys `roles`, `tasks`, `decisions`, `repair_tasks`. Methods: `load`, `register_role`, `register_task`, `save_checkpoint`, `replace_session`, `recover_from_checkpoint`, `add_repair_task`, `record_decision`. Writes are an atomic replace of the whole JSON. `record_decision` appends an item and then rewrites the file. It has no supersession field and no duplicate-id refusal in the method body that was read.
- `scripts/execution_gate.py`. Function `validate_dispatch(...)`. On failure it calls `store.add_repair_task` and appends to `04_dispatch/runtime_health_events.jsonl`. Default store is the live checkpoint store. `PAUSED_OR_HELD_LANES` in that file is `rag_rl`, `vault_vision`, `p05_second_brain`. That set is the code as written. The 11:21 owner correction is newer text. This execution did not change the gate.
- `scripts/audit_source_chain.py`. Functions `sha_short`, `exists`, `mark`. Not executed.
- `scripts/l2_owner_index/`. `parse_raw.py` (`parse_entries`), `assemble_index.py`, `build_batches.py`, `refined_crossref.py`, `validate_index.py`, `validate_mappings.py`, `spotcheck.py`. Not executed.
- `scripts/test_acceptance_gates_g0_g10.py` exists (15,637 bytes). Not executed.
- `02_memory/events/` is a directory of 173 files.
- `01_portfolio/VINAY_LEDGER.md` is 23,960 bytes. Opened through the Vault Vision table header. It is a markdown ledger of Vinay's asks from 8 Sep to 7 Dec, with status owned by the project return.
- `06_eval/` already held `INDEPENDENT_C_FINAL_REVIEW_V2.json` and `INDEPENDENT_C_FINAL_REVIEW_V2.md`. Left untouched.
- Root `reports/` is an empty directory. Reports for this execution go in `06_reports/`.

## 3. Component reconciliation table

| # | Component | Existing path | Status now | Preserve | Extend later | Genuinely new |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Owner Intent Registry | `01_portfolio/OWNER_INSTRUCTION_REGISTER.md`; `raw.md`; `00_governance/STANDING_ORDERS.md`; `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md`; `L2_ACTIVE_ORDER.md` | DESIGN. The register is an index dated 15 Dec. The active order is the newer owner file. | Bytes of raw, the register, standing orders, and the active order. | Point claim ids at those paths. Check required phrases with `instruction_reduced`. | A queryable intent store. Not built. |
| 2 | Stakeholder event and commitment ledger | `01_portfolio/VINAY_LEDGER.md`; `02_memory/events/` | DESIGN. Markdown plus event files. | The ledger and the event files. | A structured commitment row that cites the ledger line. | A Nilesh or Harshil ledger. Not created. No contact. |
| 3 | Decision ledger with supersession | `TaskCheckpointStore.record_decision` rewrites `TASK_CHECKPOINT_STORE.json`. Events and returns already accumulate. | DESIGN for the portfolio ledger. The new claims log is IMPLEMENTED for evidence claims only. | The checkpoint JSON. Do not call `record_decision` from this slice. | Leave decisions in the checkpoint store until an owner approves a migration. | Append-only supersession for evidence claims, in `claims.jsonl`. |
| 4 | Context assembly engine | `scripts/l2_owner_index/*.py`; `raw.md`; `raw_refined.md` (321,054 bytes, not re-hashed this turn); the 10 Dec archive | DESIGN. Scripts exist. Not run. | Raw and the archive. Do not duplicate raw. | A read-only assembler that returns paths and hashes. | The engine. Not built. `instruction_reduced` and `dispatch_omits` are predicates only. |
| 5 | Project portfolio intelligence | `portfolio_state.yaml`; `project_registry.yaml`; `CURRENT_LIVE_STATE.md` | DESIGN. All three are older than the 11:21 order. | The files as historical projections. | Derive a new projection from verified claims after the owner accepts the claim log. | An automatic rewrite of portfolio state. Not done. |
| 6 | Task and execution state | `scripts/task_checkpoint_store.py`; `04_dispatch/TASK_CHECKPOINT_STORE.json`; `scripts/execution_gate.py`; `04_dispatch/outbox/` | DESIGN plus existing code. The live store was not opened and the gate was not run. | The store and the outbox. | Provenance fields on a task, in a new store, after tests. | A second task store. Not created. |
| 7 | Artifact and evidence registry | New: `scripts/evidence_claims.py`. Nearby and unused this turn: `scripts/audit_source_chain.py`. | IMPLEMENTED and TESTED. Eight file measurements are VERIFIED byte claims. | Source archives. The log is append-only. | More paths, new claim ids, after a fresh measurement. | The JSONL claim log. |
| 8 | Independent verification and acceptance | `execution_gate.py`; `test_acceptance_gates_g0_g10.py`; morning status; returns under `05_returns/` | DESIGN. `acceptance_conflict` is IMPLEMENTED as a pure function and TESTED. It is not wired into the gate. | Gate scripts and returns. | Call the predicate before any future status line says ACCEPTED. | A wired acceptance service. Not built. |
| 9 | OrcL2 orchestration integration | No path with that name. Live hierarchy is section 2. | DESIGN. Label only. | The L2/L1/L0 files and `validate_dispatch` targets. | Document the South axis when `ARCHITECTURE.md` is re-read. | An OrcL2 API or product. Not created. |
| 10 | Hack7 execution integration | South core 0.1.2 files in section 2. Portfolio gate unchecked. | Core files IMPLEMENTED on disk. Portfolio gate SPECIFIED_ONLY. Adoption into other projects is not authorized. | South core, the gate file, and the rule that RAG-RL and Medical wait for the gate. | After the gate is actually checked by a run of `run_gate.py` and the checklist, and after an owner order. | A copy of the core into another project. Not done. |

## 4. Final implementation design

The operating rule is one append-only claim line per measurement. A later fact is a new line with `supersedes` set to the earlier `claim_id`. The earlier line stays. A repeated `claim_id` is refused. After each append, the new file bytes must start with the previous bytes.

Labels allowed on a claim are the reconstruction set plus `STALE`, `CONTRADICTED`, `REDUCED`, `OMITTED`, and `NOT_ACCEPTED`. Measurement results are `MATCH`, `STALE`, `CONTRADICTED`, `ABSENT`, and `UNMEASURED`. A measurement is not acceptance. `acceptance_conflict` returns true only when a report says `ACCEPTED` and the verification release is any other string.

This slice implements component 7 and the predicates that components 1, 2, and 8 need. Components 1–6 and 8–10 stay DESIGN. The predicates are not connected to `validate_dispatch`, the checkpoint store, or portfolio yaml.

Per component, the implementation approach, acceptance test, risk, and rollback:

1. Owner intent. Approach: keep the register and raw as the text; store a claim that names the path, the hash, and any required phrase that a shorter form dropped. Test: `test_keyword_reduction_does_not_replace_the_owner_sentence`. Risk: a phrase list that is itself a reduction. Rollback: stop using the predicate. The register stays.
2. Stakeholder ledger. Approach: cite `VINAY_LEDGER.md` by path. Do not copy chat text into the claim log. Test: `test_dispatch_that_drops_the_metric_split_is_omitted` uses the frozen 42/42 versus 131/168 requirement. Risk: treating a ledger row as a new commitment. Rollback: delete the claim line's future use. The ledger stays.
3. Decision supersession. Approach: use `claims.jsonl` for evidence supersession. Leave `record_decision` unused. Test: `test_later_measurement_supersedes_without_erasing_the_earlier_line`. Risk: two writers appending at once can fail the prefix check. Rollback: stop the second writer. The first lines remain.
4. Context assembly. Approach: next execution reads `l2_owner_index` and returns citations. It does not copy `raw.md`. Test: specified, not written yet. Risk: a second raw file. Rollback: delete the assembler output if it duplicates raw.
5. Portfolio intelligence. Approach: a future projection is generated beside `portfolio_state.yaml` and does not replace it until the owner accepts it. Test: specified. The current yaml remains the 14 Dec projection. Risk: a reader treating the old yaml as 18 Dec truth. Rollback: leave the yaml untouched, which is the current state.
6. Task state. Approach: do not open the live checkpoint store from the claim module. Test: the unit tests use temporary directories. Risk: calling `validate_dispatch` with the default store would append a repair task and a health event. Rollback: this execution did not call it.
7. Evidence registry. Approach: the module and the one snapshot below. Test: the 11 tests plus the snapshot command's exit 0. Risk: a second snapshot with the same ids raises `ClaimError`. That refusal is the preservation behavior. Rollback: delete `scripts/evidence_claims.py`, `scripts/test_evidence_claims.py`, and `06_eval/evidence_claims/claims.jsonl`.
8. Verification and acceptance. Approach: `acceptance_conflict` stays a function until a separate order wires it in front of status lines. Test: `test_blocked_release_is_not_accepted`. Risk: a status file that says ACCEPTED without calling the function. Rollback: the function has no live caller, so removing the function does not change dispatch.
9. OrcL2. Approach: keep using the L2/L1/L0 files. Do not add a product name. Test: the filename search returned 0. Risk: a future document inventing an API. Rollback: delete that document if it appears. None was written.
10. Hack7. Approach: record core 0.1.2 as files present and the portfolio gate as unchecked. Do not copy the core. Test: `test_hack7_core_is_not_an_accepted_gate`, which reads the live gate and the live VERSION. Risk: a later edit checks a box without a gate run. Rollback: restore the gate file from its current hash `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd`. This execution did not edit it.

## 5. Canonical data models

Claim line, one JSON object per line. The object has no date field. Time of write is the file mtime until a later claim adds a timestamp on a new line.

```json
{
  "claim_id": "string, unique in the file",
  "statement": "string",
  "label": "one of LABELS",
  "supersedes": "optional earlier claim_id",
  "evidence_path": "optional path relative to the control plane or absolute",
  "evidence_bytes": "optional integer",
  "evidence_sha256": "optional hex",
  "claimed_missing": "optional boolean"
}
```

Snapshot lines written by this execution use `claim_id` `snap-` plus the relative path with slashes replaced by hyphens, `statement` `measured bytes of <path>`, `label` `VERIFIED` when the file exists, and `evidence_bytes` plus `evidence_sha256`. A missing snapshot path would be `label` `CONTRADICTED` and `claimed_missing` true. All eight snapshot paths existed.

Measurement function result is one of `MATCH`, `STALE`, `CONTRADICTED`, `ABSENT`, `UNMEASURED`. Rules in the code:

- `claimed_missing` true and the file exists: `CONTRADICTED`.
- `claimed_missing` true and the file is absent: `MATCH`.
- File absent and the claim did not say missing: `ABSENT`.
- Stored sha differs from the live sha, or stored size differs from the live size: `STALE`.
- A stored sha or size agrees: `MATCH`.
- No sha and no size were stored: `UNMEASURED`.

Limit of `MATCH`: a claim that stores only a size, and the live size agrees, returns `MATCH` even though the bytes could differ. The snapshot lines store both size and sha. Callers that need content identity must store `evidence_sha256`.

`TaskCheckpointStore` remains a different model: one rewritten JSON document, schema `vs_rdcp_task_checkpoint_store_v1`. This slice does not read or write it.

## 6. Interface contracts

`scripts/evidence_claims.py`, stdlib only:

- `sha256_file(path) -> (size, hex)`
- `append_claim(store, record) -> record`. Requires `claim_id`, `statement`, `label`. Refuses a repeated id. Refuses `supersedes` when that id is absent. Refuses a prefix change.
- `load_claims(store) -> list`
- `resolve_current(claims, claim_id) -> dict`. Later child wins when two lines supersede the same parent. A cycle raises `ClaimError`.
- `measure_file_claim(claim, live_exists, live_sha256, live_size) -> str`
- `instruction_reduced(original, stored, required_phrases) -> bool`
- `dispatch_omits(requirement, dispatch_text) -> bool`
- `acceptance_conflict(verification_release, reported_label) -> bool`
- `historical_fixtures() -> list` of nine frozen dicts. These are strings. They are not a live re-measurement.
- `snapshot_paths(root, relative_paths) -> list`
- CLI: `python3 evidence_claims.py` with optional `--root` and `--out`. Default out is `06_eval/evidence_claims/claims.jsonl`. Default paths are the eight non-patient files in `SAFE_SNAPSHOT_PATHS`.

`validate_dispatch` and `TaskCheckpointStore` keep their existing signatures. This module does not import them.

## 7. Dependency graph

```text
raw.md
  owner register
    instruction_reduced
L2_ACTIVE_ORDER.md
  snapshot claim
VINAY_LEDGER.md
  dispatch_omits          (predicate only; ledger not parsed)
TaskCheckpointStore       (untouched; different file)
execution_gate            (untouched; not called)
evidence_claims.append_claim
  claims.jsonl
    resolve_current
    measure_file_claim
acceptance_conflict       (not wired to the gate)
South hack7 VERSION + gate file
  test_hack7_core_is_not_an_accepted_gate
```

The claim log depends on the filesystem and the hashlib module. It does not depend on a network, a model, or a running agent.

## 8. Historical failure fixtures and tests

The nine fixtures live in `historical_fixtures()`. Historical files were not edited to fit them. The unit test file asserts behavior. Where a test uses frozen strings, this section says so.

| Fixture | Original claim | Evidence used | Failure mode | Expected behavior | Test actually run |
| --- | --- | --- | --- | --- | --- |
| F-ADJ-12 | Theme A file rewritten to NEW_CORRECT 12 | Frozen hash `cd4db80f…` and counts 4 / 8 / 0. The adjudication file was not re-hashed in this execution. The active-order tail, whose digest was verified, cites that hash and those counts. | Agent claim versus adjudication counts | Keep the claim `REPORTED_ONLY`. Do not relabel the file. | `test_adjudication_claim_does_not_relabel_counts`. Compares two dicts. Does not open the markdown. |
| F-SYN-ORDER | 19:22 synthetic exit 0 is current | Frozen chain: 19:22 reported, 19:43 FAIL, 19:56 PASS sha `e18e93af…` and the words "not a release". The JSON files were not re-hashed this turn. | PASS claim versus later evidence, and an earlier line treated as current | Latest line supersedes. Earlier lines remain. PASS is not a release. | `test_later_measurement_supersedes_without_erasing_the_earlier_line` on a temp file. |
| F-ARCHIVE | Archive missing | Presence and size 5,262,066 checked this turn. SHA-256 of the archive was not recomputed. | Missing-file claim versus a file present deeper in the tree | Present file against `claimed_missing` measures `CONTRADICTED`. | `test_missing_claim_is_contradicted_when_the_file_is_present`. Uses arguments, not a fresh hash of the archive. |
| F-POINTER | Pointer is 15,762 bytes sha `8e78d111…` | Live file this turn is 96,483 bytes sha `d715c3b6…`. | Stale control-plane pointer | Sha or size mismatch measures `STALE`. The old claim stays. | `test_pointer_sha_mismatch_is_stale` compares the frozen old digest with the frozen 11:21 digest. The snapshot command measured the live file and stored `d715c3b6…`. |
| F-HACK7-GATE | Gate passed because the architecture is documented and core 0.1.2 exists | Gate text read by the test: 14 open, 0 checked. VERSION read by the test: `0.1.2`. | Specified capability versus adoption status | Core files can be IMPLEMENTED while the portfolio gate stays SPECIFIED_ONLY. | `test_hack7_core_is_not_an_accepted_gate`. This one reads the live files. |
| F-REGISTERED-AGENT | Registry medical L1 id is the live lead | Registry still contains `f445eaf5-2e64-451f-9477-0c672eec233e`. No process check this turn. | Registered id versus a verified running process | Label `REGISTERED`. Do not label `RUNNING` without a process that names that id. | `test_registered_id_is_not_running`. Asserts two fields of a dict. It does not inspect processes. |
| F-KEYWORDS | Stored form "redact" | Owner constraint text in the test: remove identifiers without cropping, a black or white patch, blur-only, or synthetic page replacement. | Owner instruction reduced to a keyword | A dropped required phrase is a reduction and does not replace the original. | `test_keyword_reduction_does_not_replace_the_owner_sentence`. |
| F-DISPATCH-OMIT | "send the zip" | Requirement in the test: keep 42/42 separate from 131/168. | Stakeholder or owner requirement omitted from dispatch | Omission is detected. Inclusion is not an omission. | `test_dispatch_that_drops_the_metric_split_is_omitted`. |
| F-FALSE-ACCEPT | Package reported ACCEPTED | Verification string in the test: `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`. The active-order tail uses that release string for the medical header return. | Completed artifact reported as accepted | `ACCEPTED` against any other release string conflicts. `BLOCKED` against a blocked release does not. | `test_blocked_release_is_not_accepted`. |

Also run: `test_catalog_covers_the_nine_failure_modes` and `test_repeated_claim_id_is_refused`.

## 9. Smallest safe implementation slice

Priority A from the order: an evidence registry and claim status.

Chosen boundary:

- New append-only log at `06_eval/evidence_claims/claims.jsonl`.
- Eight non-patient control-plane files, hashed once.
- No edit to the checkpoint store, raw, the active order, portfolio yaml, medical trees, or zips.
- No second copy of raw. The snapshot stores the size and the sha, not the body.
- No medical page, crop, mask, or review path is in `SAFE_SNAPSHOT_PATHS`.

Priorities B through E stay DESIGN. B is the recommended next execution. C, D, and E wait on B and on an owner acceptance of this log.

## 10. Exact implementation steps and owners

Done in this execution, owner of the writes: this control-plane session.

1. Re-read the live active-order tail and re-hashed the file.
2. Confirmed the existing store, gate, register, ledger, index scripts, Hack7 paths, and the absence of an OrcL2 filename.
3. Wrote `scripts/evidence_claims.py` and `scripts/test_evidence_claims.py`.
4. Ran the unit tests. Result in section 12.
5. Ran `python3 evidence_claims.py` once. Eight claims appended.
6. Wrote this report.

Not done, and not assigned to a project lead:

- Wiring `acceptance_conflict` into `validate_dispatch`.
- Opening or migrating `TASK_CHECKPOINT_STORE.json`.
- Running `l2_owner_index` or `audit_source_chain.py`.
- Running South `run_gate.py` or checking the Hack7 boxes.
- Rewriting `portfolio_state.yaml` or `CURRENT_LIVE_STATE.md`.
- Starting RAG-RL, Vault Vision, Medical OCR, Theme B, or MediaCell send.
- Contacting Vinay, Nilesh, or Harshil.

Owner decision still required before any of those. This report does not grant it.

## 11. Files changed

Created:

- `scripts/evidence_claims.py`
- `scripts/test_evidence_claims.py`
- `06_eval/evidence_claims/claims.jsonl`
- `06_reports/2026-12-18_ULTIMATE_EVOLUTION_EXECUTION_01.md` (this file)

No other control-plane file, project file, zip, or source archive was written by this execution.

Rollback, if the owner rejects the slice: delete the three new artifacts other than this report, or delete all four. Deleting them restores the previous tree. The eight measured files are unchanged either way.

## 12. Tests actually run and their results

Command, from `scripts/`:

```text
python3 test_evidence_claims.py
```

Result:

```text
...........
----------------------------------------------------------------------
Ran 11 tests in 0.002s

OK
```

Exit code 0. Python was the framework build that the shell resolved as `python3`. No package was installed.

Command:

```text
python3 evidence_claims.py
```

Exit code 0. Eight lines printed, one per path, each `VERIFIED`, with the sizes and digests in section 13. A second run of that command against the same file will raise `ClaimError` on the first duplicate `claim_id`. That second run was not attempted.

Not run: `execution_gate.py`, `test_acceptance_gates_g0_g10.py`, `audit_source_chain.py`, `l2_owner_index` scripts, South `run_gate.py`, medical verifiers, V5, OCR, and any dispatch.

## 13. Artifacts and hashes

| Path | Bytes | SHA-256 | mtime |
| --- | --- | --- | --- |
| `scripts/evidence_claims.py` | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` | 2026-12-18 11:35:19 |
| `scripts/test_evidence_claims.py` | 6,574 | `e927a26a01793fe208aac2bef76869e51fd53ddfe8ded97adf60c631b7e90238` | 2026-12-18 11:35:19 |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | 2026-12-18 11:39:59 |

Claim lines, in order:

| claim_id | bytes | SHA-256 |
| --- | --- | --- |
| `snap-01_portfolio-L2_ACTIVE_ORDER.md` | 96,483 | `d715c3b6184ad47c083604eb482f192a182f720a9988937e971d76e258e3c757` |
| `snap-01_portfolio-portfolio_state.yaml` | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` |
| `snap-01_portfolio-project_registry.yaml` | 7,929 | `ac6ee21d2b9ba6478341a6ddac3a0a57f9bfe6d108f2dbbe3f1e537b917a54ba` |
| `snap-raw.md` | 7,288,637 | `ad3ad1885facdae9d1a522fd502702d8cf7638833aaeb85dcbd5746cdf7a3546` |
| `snap-09_hack7_adaptation-SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` |
| `snap-06_reports-2026-12-18_MORNING_STATUS.md` | 1,742 | `fc23fc2019e99b97231a5b11a403c93a5cd123bbf09051b67e4913aca87f48bc` |
| `snap-05_returns-zee-L1_THEME_B_RAMP_HOLD_2026-12-17.md` | 687 | `e7fac9f2ddc6366de9611b31e75ea5b3f418c04480ba42cd0f5afa3bd3734cae` |
| `snap-06_reports-2026-12-17_NIGHT_SEND_PACK.md` | 1,802 | `44d5767ae694fec855e27664f8960dce04dd07607fe3503863e881bee7335b1b` |

This report's own hash is not inside the claim log. Hash the report after it is written if a later claim needs it. Adding that claim is a new line, not a rewrite.

## 14. Unverified claims and unresolved decisions

Unverified in this execution:

- Active-order body before line 500.
- `CURRENT_LIVE_STATE.md` after the first 30 lines. Its header time is verified. Its lane sentences are the projection's report.
- `raw_refined.md` hash. Size on disk is 321,054 bytes. SHA-256 was not recomputed.
- Archive SHA-256. Size and presence were checked.
- `POST_FREEZE_12_ADJUDICATION.md` bytes. The active order cites them. The file was not re-hashed here.
- Share zip, Theme A zip, Theme B zip, checkbox JSON, geometry manifest, downloads map, protocol receipt, medical returns, MediaCell ledger. Cited by the active order. Not re-hashed here, except the Theme B ramp return and the 17 Dec night pack, which were hashed.
- `TASK_CHECKPOINT_STORE.json` contents.
- South `ARCHITECTURE.md` body and South `run_gate.py` behavior.
- Overnight Hack7 jsonl named by the active order.
- Whether any registry UUID is a live process.
- Ports 8100 and 8101.
- G0–G10 script results.
- Reconstruction report hash on the Desktop. Not recomputed.
- Q9. Still partial. No second reviewer read this report.

Unresolved decisions, left for the owner:

- Whether this claim log is the evidence registry to keep.
- Whether a later execution may derive a new portfolio projection beside the 14 Dec yaml.
- Whether `execution_gate.py` pause set should be edited to match the 11:21 correction. The code and the correction currently differ. This execution did not pick one by editing code.
- Hack7 portfolio gate remains unchecked. Adoption stays unauthorized.
- Medical release, Theme B score, MediaCell send, and Theme A FAIL verdicts stay as the 11:21 order states them.
- Harshil's role was not established.

## 15. Recommended next execution task

Execution 02, slice B: a read-only context assembly over files that already exist.

Scope that stays safe:

- Read `scripts/l2_owner_index/` and cite `raw.md`, `raw_refined.md`, and `OWNER_INSTRUCTION_REGISTER.md` by path and hash.
- Use `instruction_reduced` on a frozen required-phrase list taken from the owner concerns file.
- Write citations and failures to a new file. Do not write a second `raw.md`.
- Do not open medical pages. Do not copy medical text into the control plane.
- Do not edit `portfolio_state.yaml`, the checkpoint store, or the active order.
- Do not start RAG-RL, Vault Vision, OCR, Theme B, or a MediaCell send.
- Do not contact Vinay, Nilesh, or Harshil.
- Do not check Hack7 boxes and do not copy the South core.

Stop condition: a temp-directory test shows a keyword reduction, a live run prints paths and hashes, and the raw archive's byte size is unchanged. That execution is not started by this report.
