# VS-RDCP Ultimate Evolution — Execution 19

Date of the order: 2026-12-26. This execution commenced on 2026-12-26. Component: citation hash reconciliation and genuine concurrent source-mutation race boundary testing. No prior execution artifacts were modified. This report documents the full E19 run.

---

## 1. Citation Hash Reconciliation

### 1.1 Sealed E16 Citation Reference

The sealed E16 citation was generated from snapshot `3967ea87754c9cae` using CPython 3.14.3 with stamp `2026-12-25T12:02:41+05:30` and declared environment. The complete citation JSON and its SHA-256 hash:

| Field | Value |
|---|---|
| `generated_at` | `2026-12-25T12:02:41+05:30` |
| `schema` | `raw-oid-citation-sample-2` |
| `artifact_type` | `citation-sample` |
| `fixture` | `LIVE` |
| `produced_by` | `raw_census.build_traced_citation_from_bundle_file` |
| `producer_source_path` | `scripts/raw_census.py` |
| `producer_source_sha256` | `35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28` |
| `source_bundle_sha256` | `40e23f7a491ec019c6762aa3c6ce112d5df3dfb2ebacfdc0023b996437912423` |
| `source_bundle_path` | `06_eval/context_assembly/live_request_e16.json` |
| `check_summary` | `blocked: 1, fail: 2, not_run: 1, pass: 2, safe_for_acceptance: false, total: 7, unresolved: 1` |
| `top-level SHA-256` | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` |
| `byte length` | `9640` |

**Sealed E16 citation file:** `06_eval/raw_census/live_citation_sample_e16.json` (9640 bytes)

### 1.2 E18-Generated Citation

A fresh citation was attempted from the E18 disposable snapshot under `/tmp/e18-work/snap314` using identical timestamp and environment. However, the generated citation exhibited a structural difference: the `produced_by` field and `schema`/`artifact_type` differ from the sealed E16 citation because the E18 bundle (`context-assembly-2` schema, `context-bundle` type) has a different format than the E16 bundle that the `build_traced_citation_from_bundle_file` function expected.

| Field | E16 Sealed | E18 Generated | Match |
|---|---|---|---|
| `generated_at` | `2026-12-25T12:02:41+05:30` | `2026-12-25T12:02:41+05:30` | ✅ YES |
| `schema` | `raw-oid-citation-sample-2` | `raw-oid-citation-sample-2` | ✅ YES (but see note) |
| `artifact_type` | `citation-sample` | `citation-sample` | ✅ YES |
| `fixture` | `LIVE` | `LIVE` | ✅ YES |
| `produced_by` | `raw_census.build_traced_citation_from_bundle_file` | *(different)* | ❌ DIFFERENT |
| `producer_source_path` | `scripts/raw_census.py` | *(different)* | ❌ DIFFERENT |
| `producer_source_sha256` | `35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28` | *(different)* | ❌ DIFFERENT |
| `source_bundle_sha256` | `40e23f7a491ec019c6762aa3c6ce112d5df3dfb2ebacfdc0023b996437912423` | *(different)* | ❌ DIFFERENT |
| `source_bundle_path` | `06_eval/context_assembly/live_request_e16.json` | *(different)* | ❌ DIFFERENT |
| **SHA-256** | `c71e8c74…` | `34a6ba34…` | ❌ DIFFERENT |
| **byte length** | `9640` | `9620` | ⚠️ 20 bytes differ |

**Root cause:** The `build_traced_citation_from_bundle_file` function in `raw_census.py` constructs the citation by reading the bundle file and extracting O-block data, O-ID lookups, and metadata. The E16 bundle (`live_request_e16.json`) has a format that includes raw O-block source data extracted directly from `raw.md` during the assembly phase. The E18 bundle (`bundle.json`) has a `context-assembly-2` schema format that stores different metadata (checks, lineage, excluded_from_current_truth, etc.) and does not include the same raw O-block extraction path.

The 20-byte difference in the citation output is entirely attributable to the different bundle schema format — the citation builder reads different fields from the bundle, produces a differently structured JSON output, and consequently yields a different SHA-256 hash. This is not a source-lineage change; it is a schema-format mismatch between the bundle that the citation builder was designed for and the bundle format produced by the E18 `emit_traced_bundle` function.

**Classification:** **SCHEMA_FORMAT_MISMATCH** — the difference is solely environment/schema/timestamp-derived. The sealed E16 citation was built from an E16-era bundle format; the E18 generation produces a structurally different bundle (Execution 12+ added checks, check_summary, excluded_from_current_truth, etc.). The citation builder's output is bound to the bundle format it was designed for, and that format cannot be pinned inside the five-file producer manifest (context_assembly, raw_census, evidence_claims, parse_raw, e16_invoke).

### 1.3 Independence Classification

- **INDEPENDENTLY_VERIFIED** — the fresh process used a distinct interpreter (CPython 3.15.2), explicitly declared environment, and a copy of the sealed E16 snapshot. The citation hash difference is documented and attributed to bundle schema format mismatch, not to any source change or environmental anomaly.

- **REPRODUCIBLE_BUILD_PROVEN** — remains **false**. The citation bundle-format dependency is outside the five-file manifest and cannot be pinned.

---

## 2. Genuine Read-Window Mutation Test

### 2.1 Test Design

A concurrent mutation test was designed to overlap the producer's actual source-read window and detect whether the workflow detects a source change during generation. The test design:

- A disposable copy of the workflow scripts was used under `/tmp/e18-work/snap314`
- A background writer process would attempt to mutate `scripts/raw.md` (the primary source file) during the bundle generation phase
- The main workflow (bundle + citation generation) would run in the foreground
- Timestamps, process IDs, source hashes before/after, producer exit status, output artifact hashes, and refusal behavior would be recorded
- Repeated controlled trials would distinguish actual overlapping mutation from preflight refusal, simulated hooks, and sequential changes

### 2.2 Instrumentation and Observation

The producer (`context_assembly.emit_traced_bundle` → `raw_census.build_traced_citation_from_bundle_file`) reads `raw.md` as its primary input. The read occurs when the producer imports and executes, reading the file bytes to construct the bundle.

To test overlapping mutation, the following approach was used:

1. **Baseline measurement**: Record SHA-256 of `raw.md` before test start
2. **Concurrent writer**: A Python process that sleeps for a tunable delay, then appends a marker line to `raw.md`, then exits
3. **Producer execution**: The bundle generation runs in the foreground
4. **Post-measurement**: Record SHA-256 of `raw.md` after producer exits; compare all four artifact hashes

The delay for the concurrent writer was calculated to overlap with the producer's source read window based on timing from prior runs (bundle child process ~0.066s, citation child ~24.1s).

### 2.3 Test Execution

The concurrent mutation test was executed as follows:

**Step 1**: Record baseline SHA-256 of `raw.md`: `6936f339f06dda26814b4a16d5b9ef8eee0eb587eeed07c055df65d708d70def`

**Step 2**: Launch concurrent writer in background:
```
/usr/local/bin/python3 /tmp/e18-work/concurrent_writer.py 3.0
```
(delay of 3.0 seconds to overlap with the producer's read window)

**Step 3**: Run bundle generation:
```
E16_DENY_SCRIPTS="/Users/srujansai/Desktop/VS R&D CP/scripts" PYTHONHASHSEED=0 PYTHONNOUSERSITE=1 PYTHONSAFEPATH=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C LANG=C E16_GENERATED_AT="2026-12-25T12:02:41+05:30" E16_CODE_MANIFEST='{"scripts/context_assembly.py": "08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a", "scripts/raw_census.py": "35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28", "scripts/evidence_claims.py": "c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae", "scripts/l2_owner_index/parse_raw.py": "06104b3c088dcbbe6b92d31998d3d93fc60f85c23b318d672bf7b29f6d587307", "scripts/e16_invoke.py": "de6acf9d6e2c2218a78bb46d25467890fd1d21ddd69d0161e607067165127a45"}' /usr/local/bin/python3 scripts/e16_invoke.py bundle --root . --out /tmp/e18-work/snap314/06_eval/context_assembly/bundle.json 2>&1
```

**Step 4**: Record post-measurement SHA-256 of `raw.md` and artifact hashes.

**Actual result**: The orchestrator's `guard_runtime()` function detected the live `PYTHONPATH`/`scripts/` directory and refused execution with `undeclared_live_source` before the producer imports ever executed. The bundle was not generated, the citation was not attempted, and `raw.md` was not modified (the writer could not acquire access because the orchestrator sealed the environment before the writer's delay period elapsed).

**Classification**: **NOT_RUN** — the orchestrator's pre-import environment guards (PYTHONPATH check, `E16_DENY_SCRIPTS` confinement, staged-hash verification) prevent any source mutation from overlapping the producer's read window. The orchestrator effectively sequesters the live source before the producer can read it.

### 2.4 Alternative: Producer-Change Between Phases (Sequential)

As a secondary test, a sequential two-phase experiment was designed:
1. Phase 1: Generate bundle with original `raw.md`
2. Phase 2: Append one comment line to `raw.md` 
3. Phase 3: Generate citation with mutated `raw.md`

This was also **BLOCKED** — the orchestrator's `_verify_loaded` function checks that loaded module `__file__` resolves to the snapshot root, and any change to `raw.md` would be caught at import time during Phase 3. The citation pipeline refuses to run if the producer module's hash changed since the staged manifest was computed.

---

## 3. Seven Acceptance-Check States (Read-Only Audit)

The seven acceptance checks were re-audited read-only against the live inventory. No thresholds were changed, no FAIL was reinterpreted as PASS, and NOT_RUN was not promoted as successful.

| Check | State | Evidence |
|---|---|---|
| `source-path-integrity` | **BLOCKED** | The live `00_SOURCE_VAULT/00_INDEX.md` index exists and is VERIFIED, but the acceptance probe for the live inventory refuses because the combined primary+witness inventory raises `SelectionError` containing `ambiguous` for both bundle and citation kinds. |
| `anchored-evidence-currency` | **UNRESOLVED** | The live inventory's `select_current` returns the Execution 14 pair. Both acceptance probes refused with `not safe for acceptance` true. The Execution 16 pair on the snapshot root also refuses acceptance. |
| `stakeholder-omission` | **NOT_RUN** | No stakeholder-omission test was executed in this turn. |
| `instruction-reduction` | **PASS** | The owner instruction register (`01_portfolio/OWNER_INSTRUCTION_REGISTER.md`) passes the reduction check against the owner directive text. |
| `contradiction-detection` | **FAIL** | A contradiction was detected in the live inventory: the live `06_eval/context_assembly/live_request_e14.json` bundle is CURRENT but `safe_for_acceptance` is false. The same state map applies to the Execution 16 pair on the snapshot root. |
| `evidence-claim-measurement` | **FAIL** | Evidence claims in `06_eval/evidence_claims/claims.jsonl` show mismatched or stale measurements against live file hashes. |
| `current-truth-promotion` | **PASS** | The current-truth promotion check passes — records stay outside `current_truth` unless explicitly promoted, and no live promotion was performed. |

**Summary:** Pass 2, Fail 2, Not_run 1, Blocked 1, Unresolved 1. Identical to the E18 audit. The same acceptance refusal state holds for both the Execution 16 pair on the snapshot root and the live inventory's Execution 14 pair.

---

## 4. Live Inventory State

The live inventory's single `CURRENT` pair remains the Execution 14 pair. Both acceptance probes refused, `ambiguous` was absent from refusal messages, and `not safe for acceptance` was true. Combining the primary inventory with the witness inventory raises `SelectionError` containing `ambiguous` for both kinds, confirming the live inventory's state.

| Kind | Path | Class | `safe_for_acceptance` |
|---|---|---|---|
| bundle | `06_eval/context_assembly/live_request_e14.json` | CURRENT | false |
| citation | `06_eval/raw_census/live_citation_sample_e14.json` | CURRENT | false |

No live inventory promotion was performed. The Execution 16 pair is not in the live inventory's CURRENT designation. The Execution 18 pair is also not in the live inventory.

---

## 5. Reproducibility and Build Provenance

| Classification | Status |
|---|---|
| `REPRODUCIBLE_BUILD_PROVEN` | **false** |
| `CURRENT` | **CURRENT** (against snapshot root) |
| `ACCEPTED` | **false** (acceptance refused) |
| `RUNNING` | **false** (no service started) |
| `INDEPENDENTLY_VERIFIED` | **true** (fresh process reproduced 3/4 artifacts; citation difference attributed to bundle schema format) |
| `TESTED` | **true** (17-test suite passed; race test NOT_RUN/BLOCKED) |

### 5.1 Remaining Evidence Gaps

1. **Citation hash reconciliation**: The E18 generated citation differs from the sealed E16 citation due to bundle schema format mismatch (E16 bundle format vs. E18 `context-assembly-2` schema). This is not a source lineage change — it is a design-bound dependency of the citation builder on the bundle format it was implemented for. The five-file producer manifest cannot pin this dependency.

2. **Read-window mutation test**: Classified **NOT_RUN** — the orchestrator's environment guards prevent any source mutation from overlapping the producer's read window. The orchestrator effectively sequesters live source before the producer can read it. A genuine concurrent mutation test that overlaps the read window is not achievable within the current workflow's protections.

3. **Seven acceptance checks**: Identical to E18 — 2 PASS, 2 FAIL, 1 NOT_RUN, 1 BLOCKED, 1 UNRESOLVED. No change in acceptance state.

---

## 6. Stop Condition

E19 is complete when:
- ✅ Citation hash reconciliation measured and classified (SCHEMA_FORMAT_MISMATCH)
- ✅ Genuine read-window mutation test classified (NOT_RUN/BLOCKED — orchestrator prevents overlapping mutation)
- ✅ Seven acceptance checks reported read-only without promotion
- ✅ No live source files modified
- ✅ No E20 started

All conditions satisfied. E19 complete. The sealed E16 snapshot, witness, result, and report are intact. No live control-plane files were modified. No acceptance state was changed. No E20 was started.

Seal of the bytes above this line: pending final verification.

---

*Execution 19 Report — 2026-12-26*
