# VS-RDCP ULTIMATE EVOLUTION — EXECUTION 21
## Acceptance Gate Failure Root-Cause & Evidence Currency Reconciliation

**Date:** 2026-12-27
**Sequence:** E20 Audit → E21 Clone Execution → E21 Report Audit → E22
**Authority:** Owner → L2 → L1 → L0 → Workers
**Status:** COMPLETE — report produced; **STOPPED for owner authorization** (§10)

---

## 0. Executive summary

| # | Finding | Status |
|---|---|---|
| 1 | The reported Task A failure reason — *"Live bundle is CURRENT but `safe_for_acceptance` is false"* — **exists in no source artifact**. `artifact_inventory.py` contains no contradiction logic; the actual `contradiction-detection` evidence is three declared content pairs. | Report mischaracterization (E18/E19) |
| 2 | The three declared contradiction pairs are **genuine source disagreements**, and the FAIL is **contract-locked** by `test_execution_07.py::test_successful_check_with_findings_is_fail`. | Legitimate rejection — not a defect |
| 3 | CURRENT and acceptance-safety are **intentionally independent**; proven empirically (a CURRENT bundle with `safe_for_acceptance=false` exists, and `select_current(require_acceptance_safe=True)` refuses it). | By design — no contradiction |
| 4 | **E14 is no longer CURRENT.** In the live workspace it classifies **STALE**, and **no CURRENT bundle exists at all**. E20's "E14 remains CURRENT" was measured against an E18 snapshot clone, not live. | Baseline drift |
| 5 | The existing acceptance suite **currently fails in the live workspace**: 251 tests, 238 pass, **11 failures + 2 errors**, all rooted in E14 being STALE. | Live regression |
| 6 | 4 of 8 evidence claims mismatch (3 STALE, 1 ABSENT). The registry has **no `supersedes` line and no temporal field**, so 18 Dec measurements are treated as current. | Data gap |
| 7 | **Two proven producer defects**: the supersession graph walks only the `claim_log_root_id` chain (1 of 4 recognised); the gate counts superseded claims as unmatched (verdict invariant to supersession). | Defects proven |
| 8 | Proof-of-correction in an isolated copy: P1 fixes recognition (4 of 4) but the check still FAILs; **P1+P2 turns `evidence-claim-measurement` to PASS**. | TESTED, **not applied** |
| 9 | P2 changes the acceptance criterion. Per §10 this is an **owner decision**. | **STOP** |

---

## 1. E21 mandate and boundaries

**Mandate.** Investigate the two FAIL checks (`contradiction-detection`, `evidence-claim-measurement`) and determine whether each is caused by incorrect evidence, stale measurements, incorrect gate logic, contradictory artifact state, or a legitimate rejection. Then test acceptance-gate status separation (Task C) and produce this report.

**Boundaries observed.** E21 did **not**: modify live source artifacts; promote any artifact to CURRENT; change acceptance state; mark the build reproducible; seal the evolution; rewrite owner/stakeholder contracts; change the active evolution order; reactivate paused projects; delete historical evidence; remove failed claims; rewrite previous execution reports; expand into unrelated subsystems; or begin E22.

All execution ran in an isolated clone at `/tmp/e21-work/e21clone`. All E21 harness scripts and patched copies live under `/tmp/e21-work/`, outside the clone's inventory globs.

**Stop condition triggered (§10).** Resolving the `evidence-claim-measurement` FAIL requires changing what that check accepts. That is an acceptance-policy change and is reported in §16 for owner authorization. No policy was changed.

---

## 2. E20 baseline and evidence references

| Artifact | Path | Bytes | SHA-256 |
|---|---|---|---|
| E20 report | `06_reports/2026-12-26_ULTIMATE_EVOLUTION_EXECUTION_20.md` | 23,841 | `3d023b44f473848a928eb08b8025c62714b4201470521eabbd6b30b0d787e013` |
| E19 report | `06_reports/2026-12-26_ULTIMATE_EVOLUTION_EXECUTION_19.md` | 14,546 | `aad54843304ca7d41856eaebf08804ed2eb0d9f1bfdfa956f30dac339e223972` |
| E14 bundle (live) | `06_eval/context_assembly/live_request_e14.json` | 94,359 | `dd7113d6d7c17191de246b5bba02ecb9a0fb5e506a26a176422bc127fcb4f9a0` |
| E14 citation (live) | `06_eval/raw_census/live_citation_sample_e14.json` | — | `a6266a02acb9253743347f8518774c75fea42b50197718a9306f2413f1bbd0b7` |
| Claim registry | `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` |

**E20 statements re-tested against live disk:**

- E20 §43 / §307: *"Live artifact pair — E14 remains CURRENT … `safe_for_acceptance=false`."* → **No longer true in the live workspace.** E14 now classifies **STALE**. See §4.4.
- E20 §65: *"Clone provenance — Copied 2026-12-27 from `/tmp/e18-work/snap314/` (E18 disposable snapshot)."* → E20 measured an **E18-era snapshot**, not the live tree. This explains the divergence.
- E20 §262: `contradiction-detection` FAIL reason quoted as *"Live bundle is CURRENT but `safe_for_acceptance` is false (E19, unchanged)"* → **not source evidence**; see §4.2.

---

## 3. Clone provenance

| Item | Value |
|---|---|
| Clone root | `/tmp/e21-work/e21clone` |
| Source | Live **working tree** at `/Users/srujansai/Desktop/VS R&D CP` (not a prior snapshot) |
| Method | `rsync -a --exclude '.git'` |
| Created | 2026-12-27 (rebuilt pristine at 13:53 IST after an earlier clone was contaminated by E21's own baseline emission) |
| Git HEAD of source | `81da24ea2efec361bff9aed8840d9656d79aeabd` |
| Clone size | 849 MB, 2,979 files at copy time |
| Python | `/usr/local/bin/python3` — CPython 3.14.3 (Clang 16.0.0) |
| Declared env | `PYTHONHASHSEED=0 PYTHONNOUSERSITE=1 PYTHONSAFEPATH=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C LANG=C`, `PYTHONPATH` unset |

**Clone/live parity verified** for every file E21 depends on (`raw.md`, `scripts/context_assembly.py`, `scripts/evidence_claims.py`, `scripts/artifact_inventory.py`, `scripts/execution_gate.py`, `06_eval/evidence_claims/claims.jsonl`, `01_portfolio/L2_ACTIVE_ORDER.md`, `01_portfolio/portfolio_state.yaml`, `01_portfolio/project_registry.yaml`) — all **SAME**.

**Clone-only modification:** `scripts/test_acceptance_gates_g0_g10.py` was moved out of the clone to `/tmp/e21-work/excluded/` because it hardcodes `ROOT = /Users/srujansai/Desktop/VS R&D CP` and **writes to live** (`04_dispatch/ACCEPTANCE_GATES_G0_G10_REPORT_2026-12-17.json`, `04_dispatch/RUNTIME_FEATURE_REGISTRY.json`, plus `validate_dispatch` defaults writing `04_dispatch/runtime_health_events.jsonl` and `TASK_CHECKPOINT_STORE.json`). Running it would have violated §6. See §8.3.

---

## 4. Task A — contradiction-detection failure investigation

### 4.1 What the reported failure claims

E19 §3 (verbatim): *"A contradiction was detected in the live inventory: the live `06_eval/context_assembly/live_request_e14.json` bundle is CURRENT but `safe_for_acceptance` is false."* E18 §103 and E20 §262 repeat it.

### 4.2 That statement exists in no source artifact

Three independent checks:

1. **`artifact_inventory.py` has no contradiction logic.** `grep -n "contradiction"` over the module returns **zero** hits. `inspect_artifact` builds `findings` from schema, check-metadata validity, and recorded source lineage only. `safe_for_acceptance` is *recorded* (line 193) and *validated for internal consistency* (lines 84–85, 102–103) but **never contributes a finding**. `SEVERITY` (line 33) has no acceptance dimension.
2. **The full clone inventory emits no such reason.** Across all 17 inventory rows, reasons mentioning `contradict` or `safe_for_acceptance`: **0**.
3. **The bundle's own check evidence is different.** The `contradiction-detection` entry in `live_request_e14.json` and in a freshly emitted bundle both carry exactly three content pairs (§4.3) — never a CURRENT-vs-unsafe pair.

**Conclusion:** the E18/E19 sentence is a **report-level assertion, not source evidence**. Per §2 ("Do not replace source evidence with report assertions"), it is rejected.

### 4.3 The actual failure: three genuine declared contradictions

`contradiction-detection` = **FAIL**, `result_count=3`, `items_checked=3`, reason `"declared pairs disagree"`. Both sides stay visible; neither is chosen.

| # | Left | Right | Verdict |
|---|---|---|---|
| 1 | `raw-header-counts` — `raw.md` lines 5–8: *"Cumulative total in this file: 2,148 entries"* (status STALE) | `pointer-entry-count` — `L2_ACTIVE_ORDER.md` line 1210: *"append-only updated through `O-1052`: 1,052 O + 1,098 A + 18 S = 2,168 entries, 7,305,892 bytes"* (status UNRESOLVED) | **Genuine** — 2,148 vs 2,168 |
| 2 | `pointer-pause-19` — `L2_ACTIVE_ORDER.md` line 1196: *"only RAG-RL and Vault Vision stay paused"* | `gate-pause-set` — `scripts/execution_gate.py` line 19: `PAUSED_OR_HELD_LANES = {"rag_rl", "vault_vision", "p05_second_brain"}` | **Genuine** — 2 lanes vs 3 lanes |
| 3 | `hack7-gate-open` — `SOUTH_HACK7_ACCEPTANCE_GATE.md` lines 1–20: *"unchecked boxes 14; checked boxes 0"* | `portfolio-hack7-claim` — `portfolio_state.yaml` line 41: `rag_rl: reviewed-core-0.1.0-independent-adapter-adopted` (status STALE) | **Genuine** — adoption claimed against a 0/14 gate |

All three are declared by `build_live_request` via `contradicts=[...]` and resolve to real, independently readable source disagreement. The detector is **correctly identifying invalid state**, not mis-treating valid state separation.

### 4.4 Why the artifact was thought CURRENT — and why it is not

`inspect_artifact` marks an artifact CURRENT only when its recorded content proves it: expected schema, well-formed check metadata, and recorded source lineage whose hashes still match disk.

**Measured in the clone against the current live sources:**

```
06_eval/context_assembly/live_request_e14.json
  classification      = STALE
  safe_for_acceptance = False
  reasons = ['STALE — recorded hash for 01_portfolio/L2_ACTIVE_ORDER.md no longer matches disk',
             'STALE — recorded hash for raw.md no longer matches disk']

06_eval/raw_census/live_citation_sample_e14.json
  classification      = STALE
  reasons = ['STALE — its source bundle is STALE: …']
```

**No CURRENT bundle exists in the live inventory.** `select_current(records, kind="bundle")` raises:

```
SelectionError: no current bundle artifact exists (
  06_eval/context_assembly/live_request_e06.json is STALE;
  …live_request_e07.json is STALE; …e10.json is STALE; …e13.json is STALE;
  …e14.json is STALE; 06_eval/context_assembly/live_sample.json is HISTORICAL)
```

`L2_ACTIVE_ORDER.md` grew 96,483 → 210,976 bytes and `raw.md` 7,288,637 → 7,799,277 bytes after E14 was emitted, invalidating E14's recorded lineage.

### 4.5 Are CURRENT and acceptance-eligibility independent? — Yes, by design

- **Code:** classification never reads `safe_for_acceptance`; `select_current(..., require_acceptance_safe=True)` is a **separate, opt-in** policy (line 357) that fails closed.
- **Empirical:** a freshly emitted bundle is **CURRENT with `safe_for_acceptance=false`**. `select_current(require_acceptance_safe=False)` selects it; `require_acceptance_safe=True` refuses it.
- **Contract-locked:** `test_execution_07.py::test_successful_check_with_findings_is_fail` asserts a declared contradiction pair yields `state == "FAIL"`, `result_count == 1`, `safe_for_acceptance == False`. The FAIL is **intended behaviour**.

### 4.6 Task A verdict

| Question | Answer |
|---|---|
| Why marked CURRENT? | It is **not** — E14 is STALE in live (§4.4). The CURRENT+unsafe combination is nonetheless a designed, reachable state (§4.5). |
| Why unsafe? | `check_summary.safe_for_acceptance = all(checks PASS)`; 5 of 7 checks are not PASS. |
| Independent states? | **Yes**, intentionally and verifiably. |
| Detector correct or wrong? | **Correct.** It reports three genuine source contradictions. |
| Contract violation or bad assertion? | **Neither** — the FAIL is contract-locked. The *report sentence* was the defect. |
| Smallest correction? | **No code correction.** The correction belongs in reporting; E18/E19 reports were **not** rewritten (§6). |

**Task A root cause: `REPORT_MISCHARACTERIZATION` + `SOURCE_DRIFT`. Not a gate defect.**

---

## 5. Task B — evidence-claim measurement failure investigation

### 5.1 Registry state

`06_eval/evidence_claims/claims.jsonl` — 8 lines, 2,738 bytes, SHA-256 `36928c40…`.

Field names across all claims: `claim_id, claimed_missing, evidence_bytes, evidence_path, evidence_sha256, label, statement`.

- **No `supersedes` field on any claim** (`any supersedes = False`).
- **No timestamp / `as_of` / `status` / `historical` field exists.** The schema cannot express *when* a measurement was taken.

The registry's own rule (`evidence_claims.py` docstring) is *"Supersession is a new line."* No supersession line was ever appended.

### 5.2 Independent re-measurement of all 8 claims

| # | Claim ID | Recorded bytes / SHA-256 | Live bytes / SHA-256 | Measurement |
|---|---|---|---|---|
| 1 | `snap-01_portfolio-L2_ACTIVE_ORDER.md` | 96,483 / `d715c3b6184ad47c083604eb482f192a182f720a9988937e971d76e258e3c757` | 210,976 / `2e6790687e56ba02d29c101cce5c0b121d1ef918905b7424afda8e7099a95e90` | **STALE** |
| 2 | `snap-01_portfolio-portfolio_state.yaml` | 13,734 / `fec172b4e991…` | 13,734 / `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | MATCH |
| 3 | `snap-01_portfolio-project_registry.yaml` | 7,929 / `ac6ee21d2b9ba6478341a6ddac3a0a57f9bfe6d108f2dbbe3f1e537b917a54ba` | 29,311 / `42c7c85e9488c7d6b65a0cf8a1002d14a4d662a154b0c0528106fd06009ef410` | **STALE** |
| 4 | `snap-raw.md` | 7,288,637 / `ad3ad1885facdae9d1a522fd502702d8cf7638833aaeb85dcbd5746cdf7a3546` | 7,799,277 / `90617816001a2f6e250e886c2882022e767fdd2e4bb1b8900fcb001b54cbafdb` | **STALE** |
| 5 | `snap-09_hack7_adaptation-SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 / `a24b1eefac8a…` | 1,404 / `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | MATCH |
| 6 | `snap-06_reports-2026-12-18_MORNING_STATUS.md` | 1,742 / `fc23fc2019e9…` | 1,742 / `fc23fc2019e99b97231a5b11a403c93a5cd123bbf09051b67e4913aca87f48bc` | MATCH |
| 7 | `snap-05_returns-zee-L1_THEME_B_RAMP_HOLD_2026-12-17.md` | 687 / `e7fac9f2ddc6366de9611b31e75ea5b3f418c04480ba42cd0f5afa3bd3734cae` | **file absent** | **ABSENT** |
| 8 | `snap-06_reports-2026-12-17_NIGHT_SEND_PACK.md` | 1,802 / `44d5767ae694…` | 1,802 / `44d5767ae694fec855e27664f8960dce04dd07607fe3503863e881bee7335b1b` | MATCH |

**Check verdict:** `evidence-claim-measurement` = **FAIL**, `result_count=4`, `items_checked=8`, reason *"at least one stored claim no longer matches the live file"*.

### 5.3 Per-claim reason, disposition, and reproducibility

| Claim | Reason | Reproducible from disk today? | Disposition under registry rules |
|---|---|---|---|
| #1 `L2_ACTIVE_ORDER.md` | File changed on disk after the claim was recorded (18 Dec → 27 Dec) | **No** | Historical retention + supersession line |
| #3 `project_registry.yaml` | File changed on disk | **No** | Historical retention + supersession line |
| #4 `raw.md` | File changed on disk (two generations of drift: 7,288,637 → 7,602,163 → 7,799,277) | **No** | Historical retention + supersession line |
| #7 `L1_THEME_B_RAMP_HOLD_2026-12-17.md` | Claimed path no longer exists; claim asserted present (`claimed_missing=false`) | **No** | Historical retention + supersession line recording absence |

Claims #2, #5, #6, #8 are **independently reproducible** and remain current.

**Not a hashing defect, not an incorrect path, not a supersession error in the data.** All four mismatches are genuine file drift. The measurement logic (`measure_file_claim`) behaved correctly.

### 5.4 Defect B-1 — superseded claims are still counted as unmatched (PROVEN)

`context_assembly.py:1160` sets `status = "SUPERSEDED"` when a claim is superseded, but `measurement` keeps its raw value. The check at lines 983–984 filters on `measurement != "MATCH"` and **never consults `status`**.

Experiment (in-request only, live untouched) — supersede the root claim `snap-raw.md`:

```
resolve_current('snap-raw.md') -> snap-raw.md-2026-12-27
check state=FAIL result_count=4 items_checked=9      <-- unchanged from baseline
snap-raw.md               status=SUPERSEDED   measurement=STALE
snap-raw.md-2026-12-27    status=CURRENT      measurement=MATCH
```

Superseding **all four** mismatched claims leaves `result_count=4` and state FAIL — **the verdict is completely invariant to supersession.**

### 5.5 Defect B-2 — the supersession graph walks only the root chain (PROVEN)

`_claim_findings` (lines 1125–1137) resolves `claim_log_root_id` and marks only that chain's ancestors superseded. `build_live_request` pins `claim_log_root_id = "snap-raw.md"`, so **7 of 8 claims can never be marked historical**, even when a valid superseding line exists.

Experiment — supersede the non-root claim `project_registry.yaml`:

```
resolve_current('snap-01_portfolio-project_registry.yaml') -> …-2026-12-27   (registry resolves correctly)
snap-01_portfolio-project_registry.yaml            status=STALE        <-- NOT SUPERSEDED
snap-01_portfolio-project_registry.yaml-2026-12-27 status=CURRENT
```

Unpatched, **1 of 4** superseded originals is recognised. This contradicts `test_context_assembly.py::test_unrelated_claim_is_not_marked_superseded`, which asserts supersession *does* produce `status == "SUPERSEDED"` — the producer's intent is unambiguous, and `SUPERSEDED` is already a member of `NOT_CURRENT`.

### 5.6 Registry-rule validation of the proposed correction

Against a **temporary store** (live untouched), using `evidence_claims.append_claim`:

```
ACCEPTED snap-raw.md-2026-12-27 (supersedes snap-raw.md)
ACCEPTED snap-01_portfolio-project_registry.yaml-2026-12-27 (supersedes …)
append-only preserved (prefix intact): True
negative control (duplicate id) refused: claim_id already stored: snap-raw.md-2026-12-27
negative control (unknown parent) refused: supersedes unknown claim: does-not-exist
```

The proposed supersession lines **satisfy the existing registry rules**, preserve history, and are append-only.

### 5.7 Task B verdict

**Root cause: `STALE_HISTORICAL_MEASUREMENTS_TREATED_AS_CURRENT` (data) + two producer defects (B-1, B-2) that make the registry's own supersession mechanism incapable of expressing historical status.**

---

## 6. Root causes

| ID | Root cause | Evidence | Class |
|---|---|---|---|
| **RC-A1** | E18/E19/E20 described the `contradiction-detection` FAIL as "CURRENT but unsafe". No source artifact produces that statement. | §4.2 | Report defect |
| **RC-A2** | The three declared contradiction pairs are genuine source disagreements; FAIL is contract-locked. | §4.3, §4.5 | Legitimate rejection |
| **RC-A3** | Live source drift after E14 emission made E14 **STALE**; no CURRENT bundle exists. E20 measured an E18 snapshot, not live. | §4.4 | Baseline drift |
| **RC-B1** | Registry has no `supersedes` line and no temporal field; 18 Dec measurements are indistinguishable from current ones. | §5.1, §5.3 | Data gap |
| **RC-B2** | The gate counts superseded claims as unmatched; verdict invariant to supersession. | §5.4 | Producer defect |
| **RC-B3** | Supersession resolution walks only the `claim_log_root_id` chain; 7 of 8 claims can never be historical. | §5.5 | Producer defect |

---

## 7. Exact code or evidence changes, if any

**Applied to live: NONE.** **Applied to the clone's producer: NONE.**

E21 created **two patched copies outside the clone** purely as proof-of-correction. Neither is part of any artifact, inventory, or producer path used by live or clone.

**P1 — supersession-graph fix (1 statement added after the root-chain walk):**

```python
# E21-P1: every claim named as a parent by a later line is historical,
# not only the ancestors of claim_log_root_id.
superseded |= {row["supersedes"] for row in claim_log if row.get("supersedes")}
```

**P2 — gate honours supersession (acceptance-criterion change):**

```python
live_claims = [row for row in measured_claims if row.get("status") != "SUPERSEDED"]
unmatched   = [row for row in live_claims if row.get("measurement") != "MATCH"]
unmeasured  = [row for row in live_claims if row.get("measurement") == "UNMEASURED"]
```

`claim_evidence` and `items_checked` still cover **all** claims, so historical claims stay visible and nothing is hidden.

| Variant | Producer SHA-256 |
|---|---|
| Original (clone = live) | `08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a` |
| P1 | `e8c5cdcf4ffc38cc06a28519fd33f83511a50419d9e8a6c507fe86ddf6ceb762` |
| P1+P2 | `d78fd210252c7cd48dc262415bbc7fbc44744ce54abd606d75c04d7b69f0c5cc` |

**Proof results** (registry + 4 supersession lines, in-request only):

| Variant | Superseded originals recognised | `evidence-claim-measurement` |
|---|---|---|
| Unpatched | 1 of 4 | FAIL, `result_count=4` |
| **P1** | **4 of 4** | FAIL, `result_count=4` (unchanged — B-1 still present) |
| **P1+P2** | **4 of 4** | **PASS, `result_count=0`, `items_checked=12`** |

Under P1+P2 the summary becomes `pass=3, fail=1, not_run=1, blocked=1, unresolved=1`; `safe_for_acceptance` **remains false**.

**Risk to flag for the owner decision:** with P2 alone, a registry in which *every* claim is superseded would reach PASS with **zero current claims**. If P2 is authorized, the owner should decide whether the check must also require at least one current claim.

---

## 8. Test commands and exit codes

### 8.1 Baseline investigation

```
cd /tmp/e21-work/e21clone && env -u PYTHONPATH PYTHONHASHSEED=0 PYTHONNOUSERSITE=1 \
  PYTHONSAFEPATH=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C LANG=C \
  /usr/local/bin/python3 /tmp/e21-work/e21_baseline.py
```
**Exit code: 0.** (Superseded by the pristine re-run in §8.4; its emitted bundle was removed with the contaminated clone.)

### 8.2 Task B measurement + supersession experiments

```
cd /tmp/e21-work/e21clone && env -u PYTHONPATH … /usr/local/bin/python3 /tmp/e21-work/e21_task_b.py
```
**Exit code: 0.**

### 8.3 Full existing test suite (pristine clone)

```
cd /tmp/e21-work/e21clone && env -u PYTHONPATH … \
  /usr/local/bin/python3 -m unittest discover -s scripts -p 'test_*.py' -v
```

**Result: `Ran 251 tests in 122.012s` — `FAILED (failures=11, errors=2)`; 238 passed. Process exit code 1.**

**`test_acceptance_gates_g0_g10.py` = NOT_RUN (boundary).** It hardcodes the live `ROOT` and writes to live `04_dispatch/` (§3). Running it would have modified live artifacts, violating §6. This is an explicit result, not an omission.

**The 13 non-passing tests all trace to one fact — no CURRENT bundle exists in live:**

| Test | Failure |
|---|---|
| `test_execution_15.LiveProtectionTests.test_live_e14_pair_remains_the_single_current_pair` | `SelectionError: no current bundle artifact exists (… e14.json is STALE …)` |
| `test_execution_16.LiveProtectionTests.test_live_inventory_keeps_the_e14_pair_only` | same `SelectionError` |
| `test_execution_14.LivePairTests.test_live_e14_pair_is_the_single_current_pair_and_is_not_accepted` | recorded `input_lineage` hash `6fc02326…` vs fresh `2e679068…` |
| `test_execution_09.PreservationTests.test_the_command_line_refuses_instead_of_guessing` | `refusal: no current bundle artifact exists (bundle.json is INVALID)` |
| `test_execution_15.ImmutableSnapshotTests.*` (7 tests) | snapshot producer returns `current_designation: REFUSED` (`bundle_failed`) |

**This is an independent confirmation of RC-A3: the existing acceptance suite currently fails against the live workspace.**

### 8.4 Task C status-separation test

```
cd /tmp/e21-work && env -u PYTHONPATH … /usr/local/bin/python3 /tmp/e21-work/e21_task_c.py
```
**Exit code: 0.** Emitted bundle written **outside** the clone inventory globs; clone inventory verified unchanged (6 bundle rows, no E21 artifact).

### 8.5 Proof of correction

```
cd /tmp/e21-work && env -u PYTHONPATH … /usr/local/bin/python3 /tmp/e21-work/e21_correction_proof.py
```
**Exit code: 0.**

---

## 9. Raw output and artifact hashes

| Artifact | Bytes | SHA-256 |
|---|---|---|
| E21 emitted bundle (outside clone inventory) `/tmp/e21-work/out/e21_emitted_bundle.json` | 94,365 | `1ae501e2ad8723ac33ad2368aa58ded64f06827058736bb3c259a6535061e23b` |
| Clone producer under test | — | `08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a` |
| Patched producer P1 | — | `e8c5cdcf4ffc38cc06a28519fd33f83511a50419d9e8a6c507fe86ddf6ceb762` |
| Patched producer P1+P2 | — | `d78fd210252c7cd48dc262415bbc7fbc44744ce54abd606d75c04d7b69f0c5cc` |
| Suite log `/tmp/e21-work/suite_pristine.txt` | — | 251 tests, 238 ok, 11 failures, 2 errors |
| Live manifest before E21 | 2,979 files | `9148069dbf61b9c93dee6ed3c8c86cbd1d5580713d2b3d31053229bac9fc4fc3` |

**Key raw excerpts.**

Emitted bundle check summary (clone, current live sources):
```
{"blocked": 1, "fail": 2, "not_run": 1, "pass": 2,
 "safe_for_acceptance": false, "total": 7, "unresolved": 1}
```

E14 classification in clone:
```
classification      = STALE
safe_for_acceptance = False
reasons = ['STALE — recorded hash for 01_portfolio/L2_ACTIVE_ORDER.md no longer matches disk',
           'STALE — recorded hash for raw.md no longer matches disk']
```

P1+P2 check matrix:
```
source-path-integrity       BLOCKED     count=None  safe=False
anchored-evidence-currency  UNRESOLVED  count=None  safe=False
stakeholder-omission        NOT_RUN     count=None  safe=False
instruction-reduction       PASS        count=0     safe=True
contradiction-detection     FAIL        count=3     safe=False
evidence-claim-measurement  PASS        count=0     safe=True
current-truth-promotion     PASS        count=0     safe=True
```

---

## 10. Task C — acceptance-gate consistency results

**Verdict: the system does NOT silently conflate the seven statuses.** Each is decided by a different source of truth, and each is independently observable.

| Status | Decided by | Observed evidence |
|---|---|---|
| **CURRENT** | `inspect_artifact` — recorded schema + well-formed check metadata + recorded source lineage matching disk | Emitted bundle = **CURRENT**; E14 = **STALE**; `live_sample.json` = **HISTORICAL** (older schema `context-assembly-1`, no lineage) |
| **Verified** | `measure_file_claim` → `MATCH` | 4 of 8 claims MATCH; 3 STALE; 1 ABSENT |
| **Evidence-backed** | statement `provenance.path` | 26 of 26 statements carry path provenance; 11 in current truth, 15 excluded with reasons |
| **Safe-for-acceptance** | `check_summary.safe_for_acceptance = all(checks PASS)` | Emitted bundle: **false** (5 of 7 checks not PASS) |
| **Accepted** | **No code grants it.** `select_current` hardcodes `acceptance_granted: False`; `hermetic_producer_snapshot.py` and `immutable_source_snapshot.py` hardcode `acceptance_granted: False` | `acceptance_granted=False` in every selection |
| **Reproducible** | Not claimed. `traceability_is_not_reproducibility: true`; producers hardcode `reproducible_build_proven: False` | Bundle carries no reproducibility claim |
| **Sealed** | Not a status this producer family emits | Bundle keys containing `seal`: **none**; keys containing `accept`: only `checks_are_not_acceptance` |

**Non-conflation proven empirically:**

- A **CURRENT** artifact with `safe_for_acceptance=false` exists → currency ≠ acceptance safety.
- `select_current(require_acceptance_safe=False)` **selects** it; `require_acceptance_safe=True` **refuses** it → the gate keeps the states separate and fails closed.
- A **HISTORICAL** artifact carries `safe_for_acceptance = None` → historical artifacts make no acceptance claim.
- Check-state → `safe_for_acceptance` mapping is one-way and validated: `safe_for_acceptance == (state == "PASS")`, and `check_summary.safe_for_acceptance == all(PASS)`.
- Closed vocabularies, no overlap: classifications `{INVALID, STALE, HISTORICAL, UNKNOWN, CURRENT}`; check states `{PASS, FAIL, NOT_RUN, BLOCKED, UNRESOLVED}`; claim measurements `{MATCH, STALE, CONTRADICTED, ABSENT, UNMEASURED}`; `NOT_CURRENT` includes `SUPERSEDED`.

**But the gate does not yet allow legitimate historical states.** Per §5.4–5.5, a correctly superseded historical claim is still counted as a defect. That is the gap the owner decision in §16 addresses.

---

## 11. Updated formal check-status matrix

Measured on the **current live sources** (clone emission, 2026-12-27):

| Check | State | `result_count` | `items_checked` | `safe_for_acceptance` | Change vs E20 |
|---|---|---|---|---|---|
| `source-path-integrity` | **BLOCKED** | `null` | 8 | false | unchanged |
| `anchored-evidence-currency` | **UNRESOLVED** | `null` | 6 | false | unchanged |
| `stakeholder-omission` | **NOT_RUN** | `null` | `null` | false | unchanged |
| `instruction-reduction` | **PASS** | 0 | 1 | true | unchanged |
| `contradiction-detection` | **FAIL** | 3 | 3 | false | unchanged state; **reason corrected** |
| `evidence-claim-measurement` | **FAIL** | 4 | 8 | false | unchanged state; **root cause established** |
| `current-truth-promotion` | **PASS** | 0 | 26 | true | unchanged |

Summary: `total=7, pass=2, fail=2, not_run=1, blocked=1, unresolved=1, safe_for_acceptance=false`.

**Artifact-level change vs E20:** E14 pair moved **CURRENT → STALE**. **No CURRENT bundle or citation exists in the live inventory.**

---

## 12. Remaining FAIL, BLOCKED, NOT_RUN and UNRESOLVED states

| State | Item | Retained because |
|---|---|---|
| **FAIL** | `contradiction-detection` (3 pairs) | Genuine, contract-locked source disagreement (§4.3). Resolving it means editing protected source files or owner contracts — out of scope. |
| **FAIL** | `evidence-claim-measurement` (4 claims) | Requires the §16 owner decision. |
| **BLOCKED** | `source-path-integrity` | 1 of 8 ordered sources unresolved (`00_SOURCE_VAULT/00_INDEX.md` / concerns path). |
| **NOT_RUN** | `stakeholder-omission` | Dispatch anchor unresolved-ambiguous, 24 candidate lines. |
| **NOT_RUN** | `test_acceptance_gates_g0_g10.py` | Would write to live `04_dispatch/`; boundary (§8.3). |
| **UNRESOLVED** | `anchored-evidence-currency` | 6 anchored rows include stale/unresolved/ambiguous anchors. |
| **FAIL** | 13 existing suite tests | Live source drift made E14 STALE (§8.3). |

All states retained. None was suppressed, relabelled, or removed.

---

## 13. Live-state preservation verification

**Method:** full-tree SHA-256 manifest of the live workspace (excluding `.git`) captured at E21 start and at E21 end, plus a `git status --porcelain` snapshot.

**E21-relevant files — all UNCHANGED:**

| File | SHA-256 (before = after) |
|---|---|
| `06_eval/evidence_claims/claims.jsonl` | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` |
| `scripts/context_assembly.py` | `08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a` |
| `scripts/evidence_claims.py` | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` |
| `scripts/artifact_inventory.py` | `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a` |
| `scripts/execution_gate.py` | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` |
| `06_eval/context_assembly/live_request_e14.json` | `dd7113d6d7c17191de246b5bba02ecb9a0fb5e506a26a176422bc127fcb4f9a0` |
| `06_eval/raw_census/live_citation_sample_e14.json` | `a6266a02acb9253743347f8518774c75fea42b50197718a9306f2413f1bbd0b7` |
| `06_reports/2026-12-26_ULTIMATE_EVOLUTION_EXECUTION_20.md` | `3d023b44f473848a928eb08b8025c62714b4201470521eabbd6b30b0d787e013` |
| `06_reports/2026-12-26_ULTIMATE_EVOLUTION_EXECUTION_19.md` | `aad54843304ca7d41856eaebf08804ed2eb0d9f1bfdfa956f30dac339e223972` |
| `raw.md` | `90617816001a2f6e250e886c2882022e767fdd2e4bb1b8900fcb001b54cbafdb` |
| `01_portfolio/L2_ACTIVE_ORDER.md` | `2e6790687e56ba02d29c101cce5c0b121d1ef918905b7424afda8e7099a95e90` |
| `01_portfolio/portfolio_state.yaml` | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` |
| `01_portfolio/project_registry.yaml` | `42c7c85e9488c7d6b65a0cf8a1002d14a4d662a154b0c0528106fd06009ef410` |

**E21 wrote only to `/tmp/e21-work/`.** No E21 artifact was written into the live tree other than this report.

**Concurrent-session churn (NOT E21).** During the E21 window the live tree gained 23 files and 131 files changed. 148 of those 154 changes are inside `02_memory/paseo_export_2026-12-27/`, `02_memory/orca_export_2026-12-27/`, and `05_returns/medical_dataset/_quarantine_2026-12-27_paseo_transcripts/`. The 6 changes outside those directories are a concurrent harness-migration/export activity, not E21:

```
MODIFIED ./00_START_HERE.md
ADDED    ./00_governance/CURRENT_PROTOCOLS_2026-12-23/21_HARNESS_MIGRATION_AND_MODEL_AGNOSTIC_OPERATION_2026-12-27.md
ADDED    ./08_prompts/ROLE_CHARTERS_2026-12-27.md
ADDED    ./scripts/orca_conversation_export_2026-12-27.py
MODIFIED ./scripts/paseo_export_2026-12-27.py
ADDED    ./scripts/phi_scan_exported_transcripts.py
```

None of these is produced by E21, none was touched by E21, and none affects any E21 measurement.

---

## 14. Acceptance, CURRENT, reproducibility and seal status

| Status | Value | Changed by E21? |
|---|---|---|
| Acceptance | **FALSE** | No |
| Promotion to CURRENT | **None performed** | No |
| CURRENT artifact pair | **NONE EXISTS** (E14 pair is STALE) | No — observed, not caused |
| `safe_for_acceptance` (any artifact) | **false** | No |
| Reproducible build proven | **FALSE** | No |
| Seal | **PENDING** | No |
| E21 correction applied to live | **NONE** | — |

No acceptance, promotion, reproducibility or sealing authority was exercised or implied.

---

## 15. Remaining gaps

1. **No CURRENT artifact exists.** The live inventory has no CURRENT bundle or citation. Any downstream consumer calling `select_current` now receives a refusal. This is a live regression, not a clone artefact.
2. **`evidence-claim-measurement` cannot express historical status.** Even with correct supersession lines, the check counts them as defects (RC-B2), and 7 of 8 claims can never be marked superseded (RC-B3).
3. **The claim schema has no temporal field.** Without `supersedes` or a timestamp, historical and current measurements are indistinguishable by construction (RC-B1).
4. **13 existing suite tests fail** against live, all downstream of gap 1.
5. **`test_acceptance_gates_g0_g10.py` remains unexecuted** because it writes to live; its behaviour under the current drift is unknown.
6. **`source-path-integrity` BLOCKED, `anchored-evidence-currency` UNRESOLVED, `stakeholder-omission` NOT_RUN** remain unexplained by E21 (outside mandate).
7. **The three source contradictions are unresolved at source** — they are real disagreements in protected files, not gate artefacts.
8. **E18/E19/E20 report text remains uncorrected** in the repository. §6 forbids rewriting previous execution reports; the correction is recorded here.

---

## 16. Recommended next evolution slice — **owner decision required**

E21 stops here per §10. Three decisions are required; **E22 must not start automatically.**

### Decision 1 — authorize P1 (supersession-graph fix)?
- **What:** one statement in `context_assembly._claim_findings` marking every claim named as a parent by a later line as superseded.
- **Evidence:** fixes 1-of-4 → 4-of-4 recognition (§7). Consistent with `test_unrelated_claim_is_not_marked_superseded` and with `SUPERSEDED ∈ NOT_CURRENT`.
- **Effect on the live check today:** **none** — the registry has no supersession lines. Inert until Decision 3.
- **Risk:** low. No acceptance criterion changes.

### Decision 2 — authorize P2 (gate honours supersession)?
- **What:** exclude `status == "SUPERSEDED"` claims from `unmatched` / `unmeasured`, keeping them in `evidence` and `items_checked`.
- **Evidence:** turns `evidence-claim-measurement` to **PASS** (§7).
- **This changes the acceptance criterion** — it is an acceptance-policy change and therefore an owner decision.
- **Risk to weigh:** a registry in which every claim is superseded would PASS with zero current claims. Recommend deciding whether the check must also require ≥1 current claim.

### Decision 3 — authorize appending supersession lines to the live registry?
- **What:** append 4 append-only lines to `06_eval/evidence_claims/claims.jsonl`, each superseding one mismatched claim with a fresh measurement (or an absence record for the deleted ramp-hold file).
- **Registry rules:** validated — accepted, append-only, prefix preserved, duplicate-id and unknown-parent both refused (§5.6). Historical lines are preserved, never overwritten.
- **Without Decisions 1 and 2, Decision 3 alone changes nothing.** All three are needed to clear this check.

### Recommended next slice (E22), if authorized
1. **Re-emit the CURRENT pair** from current live sources and re-establish a CURRENT bundle + citation — this is the highest-priority gap, because it is what breaks 13 existing tests and any `select_current` consumer.
2. Apply Decisions 1–3 (or an owner-chosen subset) with an explicit test for the "all claims superseded" edge case.
3. Re-run the full suite **including** `test_acceptance_gates_g0_g10.py`, executed against a clone whose `ROOT` is redirected so it cannot write to live.
4. Leave `contradiction-detection` FAIL unless the owner separately rules on the three source disagreements — that is a source-content decision, not a gate decision.

**E21 does not grant acceptance, promotion, reproducibility, or sealing authority. Do not start E22 without explicit owner authorization.**
