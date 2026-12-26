# MEDICAL AUDIO VARIANT 2 RETURN — 2026-12-14 (CANDIDATE, NOT RELEASED)

**Packet:** MD-2026-12-14-023 (REQUIRED_DETECTOR_BASELINE_RESTORATION_FINAL_RECHECK_AND_COMPLETE_PROJECT_AUDIT). Supersedes MD-2026-12-14-022.
**Builds on:** MD-2026-12-14-022 (staged residual remediation + final recheck), MD-2026-12-07-021 (first recheck with residual=1), MD-2026-12-07-018/-019 (variant-1 baseline).
**Overall status: READY_FOR_SRUJAN_REVIEW (L1-verified 2026-12-15); candidate still NOT released.**
**Why pending:** the required detector baseline has been **restored** (§6) and the staged four-file residual recheck measures 0 under the restored baseline (§2), with L1's independent staged-byte verification complete; the **complete-project audit** (§11 item 2) and **final byte/document checks** (§11 item 3) are also **complete as of 2026-12-15**. What remains is the **owner gates**: human ear-check, Variant 2 dispatch/receipt, and (for training) consent + G-TRAIN (non-claims in §7 / open items in §11).
**Authority of the §2/§3 measurement values:** §2 primary values are the **L1 independent run** (`authority: L1`). The **L0 worker run** values are preserved side-by-side in §3 as `L0_WORKER_RUN`.
**State:** The only code change was **baseline restoration** of `work/scripts/redact_text.py` to the required `dea4fa66` bytes (removal of unauthorized unlogged drift) — not a detector improvement, tuning, or new-candidate adoption. No blanker/pipeline edits and no WAV changes. Privacy evidence and the disclosed scope incident are stated with explicit limits in §9–§10.

---

## 1. COMMANDS RUN — AND WHAT THEY DO AND DO NOT PROVE

### Step 1 — Initial recheck (MD-2026-12-07-021, reproduced)
```bash
cd /Users/srujansai/Desktop/Med\ Dataset
.venv-med/bin/python work/scripts/_md021_residual_recheck.py
```
**Result:** `dp_S2` measured 1 audible NAME_P residual hit at 5920–6380 ms inside a blanked region.

### Step 2 — Targeted local correction of the dp_S2 residual interval
```bash
# Applied targeted silence using local blanking primitives (blank_plan + apply_blank)
# to the exact implicated already-blanked interval in SEND_TO_VINAY_VARIANT2/dp_S2.blank.wav
# Pad: 150 ms, Fade: 5 ms, Fill: silence, Pad mode: whole
```
**Result:** New hash for `dp_S2.blank.wav`: `2e6994b921ce950b1bac0ca20f5cdc16273029983073b2d84f8049bb7b872f1f` (size 7,799,998 bytes). Other three WAVs unchanged.

### Step 3 — Final full four-file recheck (stock script — scope limitation stated)
```bash
.venv-med/bin/python work/scripts/_md021_residual_recheck.py
```
**Result:** `TOTAL_RESIDUAL=0` reported across all four files.

**Scope limitation on Step 3 — do not over-read this command.** The stock `work/scripts/_md021_residual_recheck.py` reads `work/deid/dp_S2` against a previously recorded hash of
`0fc10a9b5fe23c570e3ce6114133e38efb3dc20adee1e8bb13ccd9251d1ca38f`, which is the **old, rejected** dp_S2 — it is **not** the staged corrected `SEND_TO_VINAY_VARIANT2/dp_S2.blank.wav`. Therefore a stock work-directory run by itself does **not** verify the staged correction. **The `TOTAL_RESIDUAL=0` reported by the stock run is old-worker-reported work-directory output; it is not authoritative staged-byte proof.**

**What actually verified the staged bytes:** the wrapper `work/scripts/_l1_md022_recheck_staged.py`
(`sha256=7aa26e5d32c97ef499c53b87c255341db5fcba7f7fc1c8b5a9a9a2ebd073c46d`) through a **read-only staged symlink view**, under `safe_run` with network denied and `~/.vs-rdcp/heavy.lock`, `threads=4`. The exact command is:

```bash
cd /Users/srujansai/Desktop/Med\ Dataset
bash harness/safe_run.sh .venv-med/bin/python work/scripts/_l1_md022_recheck_staged.py
```

**MD-023 restored-baseline runs.** Five restored-baseline (`dea4fa66`) invocations of that exact command were performed:

| Run | Authority | Totals (words / hits / on_silence / segments) | residual |
|---|---|---|---|
| `L1_FINAL_RUN` (2026-12-15) | L1 | 128 / 23 / 23 / 14 | **0** |
| `L1_VERIFY_RUN_2` (2026-12-15) | L1 | 139 / 26 / 26 / 14 | **0** |
| `L1_VERIFY_RUN_3` (2026-12-15) | L1 | 125 / 25 / 25 / 14 | **0** |
| `L1_INDEPENDENT_RUN` | L1 | 126 / 24 / 24 / 13 | **0** |
| `L0_WORKER_RUN` | `L0_WORKER_REPORT_PENDING_L1_INDEPENDENT` | 125 / 23 / 23 / 14 | **0** |

**§2 primary values are the `L1_FINAL_RUN` values** (the latest L1 independent staged recheck, 2026-12-15). The earlier `L1_INDEPENDENT_RUN`, `L1_VERIFY_RUN_2`, `L1_VERIFY_RUN_3` and `L0_WORKER_RUN` values are preserved in §3 and in `manifest.json` under `run_comparison`. No run is derived from the stock work-directory run, and no run is derived from audio by this document. Only the staged wrapper run is authoritative for staged-byte proof.

**Secondary-count variance across restored-baseline runs.** The five restored-baseline runs agree on the release-relevant measurement (`residual_hits = 0` on all four files) but differ in secondary ASR counters (words / hits / on_silence / segments). No cause is asserted. The release-relevant quantity is `residual_hits`, and it is **0 in every restored-baseline run**.

**Note on the MD-022 timeout.** An earlier attempt (MD-022, drifted `c98a1089` baseline) timed out at 120 s before producing results; its long-timeout rerun produced the 132-word / 24-hit / 24-on_silence / 14-segment values that appeared in the prior revision of this document and in the prior manifest. Those MD-022 drifted-baseline numbers are superseded by the restored-baseline runs above and are **not** the current manifest values.

---

## 2. PER-FILE RECHECK RESULTS — L1 INDEPENDENT STAGED-BYTE VALUES (PRIMARY)

Values below are the **L1 independent staged-byte recheck** (RECHECK_DONE) run against the **restored `dea4fa66` baseline** (§6). They are not the stock work-directory run and not derived from audio by this document.

| stem | recheck words | recheck segments | hits | **residual_hits** | on_silence | source of values |
|---|---:|---:|---:|---:|---:|---|
| dp_S1 | 6 | 1 | 1 | **0** | 1 | L1 final staged-byte recheck (`L1_FINAL_RUN`, 2026-12-15) |
| dp_S2 | 0 | 0 | 0 | **0** | 0 | L1 final staged-byte recheck (`L1_FINAL_RUN`, 2026-12-15) |
| tc_S1 | 58 | 4 | 10 | **0** | 10 | L1 final staged-byte recheck (`L1_FINAL_RUN`, 2026-12-15) |
| tc_S2 | 64 | 9 | 12 | **0** | 12 | L1 final staged-byte recheck (`L1_FINAL_RUN`, 2026-12-15) |
| **total** | **128** | **14** | **23** | **0** | **23** | L1 final staged-byte recheck (`L1_FINAL_RUN`, 2026-12-15) |

**Totals, exactly as the L1 final run measured:** `TOTAL_RESIDUAL=0`; `TOTAL_ON_SILENCE=23`; `TOTAL_HITS=23`; `TOTAL_WORDS_RECHECK=128`; `TOTAL_SEGMENTS_RECHECK=14`; state `RECHECK_DONE`.

**Byte-stability across the final run.** All four staged WAV hashes and the Variant 2 DOCX hash were measured immediately before and immediately after this recheck and were **identical** — the recheck did not modify any candidate byte. Measured on disk by L1:

```
45e0f05a0334697a21a586360072ee529ed185118dfb4dbe83323d4a05306fde  dp_S1.blank.wav
2e6994b921ce950b1bac0ca20f5cdc16273029983073b2d84f8049bb7b872f1f  dp_S2.blank.wav
4b028fa1ebf719bf3d04c81402855788762afb590a6e3b53fa684b321d0dad14  tc_S1.blank.wav
f7f6c74d045d527b748d870ad9c8e1d8800d71836eb0da2849fc0d6e9d133e92  tc_S2.blank.wav
586e5a918b129dcb477ec00bde919e0f50975894804f785efbe84ff4c685a610  Medical Dataset - Cleaned audio samples - Variant 2 - 2026-12-14.docx
dea4fa66f1d21ff919f73507d71f235a2e44a71d214d85a5eee92a51d80e45e9  work/scripts/redact_text.py  (restored baseline, byte-identical to the preserved snapshot)
```

**Interpretation — bounded:**
- All four staged files measure `residual_hits=0`: no audible residual hit inside any blanked region, as measured by the L1 independent staged-byte recheck under the restored baseline.
- All 23 recheck hits fall on digital silence the blanker removed (`on_silence=23`).
- The single prior residual (dp_S2, 5920–6380 ms, NAME_P) was locally silenced and now measures zero on the staged bytes.
- `residual=0` is an **automated local measurement**. It is not acceptance, not anonymization, not a human ear-check, and not a release.

---

## 3. COUNT DISCREPANCY — STATED, CAUSE NOT CLAIMED

Different numbers exist for the secondary ASR counts. **No cause is asserted**; none is known to this document.

### 3a. Restored-baseline runs (MD-023) — current

Five restored-baseline (`dea4fa66`) invocations of the staged wrapper were run. Secondary counts differ; **residual=0 in all five**.

| Run | Authority | dp_S1 (w/s/h/os) | dp_S2 | tc_S1 (w/s/h/os) | tc_S2 | totals (w/h/os/s) | residual |
|---|---|---|---|---|---|---|---|
| `L1_FINAL_RUN` (2026-12-15) | L1 | 6/1/1/1 | 0/0/0/0 | 58/4/10/10 | 64/9/12/12 | **128/23/23/14** | **0** |
| `L1_VERIFY_RUN_2` (2026-12-15) | L1 | 6/1/1/1 | 0/0/0/0 | 69/4/13/13 | 64/9/12/12 | 139/26/26/14 | **0** |
| `L1_VERIFY_RUN_3` (2026-12-15) | L1 | 6/1/1/1 | 0/0/0/0 | 55/4/12/12 | 64/9/12/12 | 125/25/25/14 | **0** |
| `L1_INDEPENDENT_RUN` | L1 | 6/1/1/1 | 0/0/0/0 | 56/3/11/11 | 64/9/12/12 | 126/24/24/13 | **0** |
| `L0_WORKER_RUN` | `L0_WORKER_REPORT_PENDING_L1_INDEPENDENT` | 6/1/1/1 | 0/0/0/0 | 55/4/10/10 | 64/9/12/12 | 125/23/23/14 | **0** |

**Secondary ASR counts differed across restored-baseline invocations; `residual=0` was reproduced in all five.** The differing quantities are secondary word/hit/segment counts from the ASR pass; the release-relevant quantity — residual hits inside blanked regions — was zero in every restored-baseline invocation. **This document does not claim to know why the counts differed, and no cause is asserted.** The primary values used in this return and in `manifest.json` are the `L1_FINAL_RUN` values; the earlier `L1_INDEPENDENT_RUN`, `L1_VERIFY_RUN_2`, `L1_VERIFY_RUN_3` and `L0_WORKER_RUN` values are preserved in `manifest.json` under `run_comparison` and in the L0 local return `05_returns/medical_dataset/MD-2026-12-14-023_LOCAL_RETURN.md`.

### 3b. Earlier drifted-baseline figures — superseded

| Where | tc_S1 on_silence / hits | totals (w/h/os/s) | Status |
|---|---:|---|---|
| MD-022 drifted-baseline run (`c98a1089`) | 11 | 132/24/24/14 | **superseded** — run against the drifted baseline, not the required `dea4fa66` |
| Worker notification (MD-022 era) | 10 | — | superseded |
| Prior manifest / prior return | 12 | — | superseded |

Those MD-022 figures were produced against the drifted detector and are not the current candidate values. The current candidate values are the restored-baseline runs in §3a.

What did **not** change in any of this: **zero audible residual was reproduced** (dp_S1, dp_S2, tc_S1, tc_S2 all `residual_hits=0`). The secondary counts moved between invocations while the residual finding stayed at zero. The staged-byte residual number, not the secondary word counts, is the release-relevant measurement — and even that is gated by §6 and §8.

---

## 4. VARIANT 2 STAGING — `/Users/srujansai/Desktop/Med Dataset/SEND_TO_VINAY_VARIANT2/`

| File | SHA-256 | Size (bytes) | Frames | Duration (s) | Notes |
|---|---|---:|---:|---:|---|
| `dp_S1.blank.wav` | `45e0f05a0334697a21a586360072ee529ed185118dfb4dbe83323d4a05306fde` | 3,943,908 | 1,971,932 | 123.24575 | Byte-identical to variant-1 delivery |
| `dp_S2.blank.wav` | `2e6994b921ce950b1bac0ca20f5cdc16273029983073b2d84f8049bb7b872f1f` | 7,799,998 | 3,899,977 | 243.7485625 | **Corrected** — residual interval silenced; new hash |
| `tc_S1.blank.wav` | `4b028fa1ebf719bf3d04c81402855788762afb590a6e3b53fa684b321d0dad14` | 13,077,548 | 6,538,752 | 408.672 | Byte-identical to variant-1 delivery |
| `tc_S2.blank.wav` | `f7f6c74d045d527b748d870ad9c8e1d8800d71836eb0da2849fc0d6e9d133e92` | 5,660,972 | 2,830,464 | 176.904 | Byte-identical to variant-1 delivery |

All four mono PCM16, 16000 Hz. Frames and `duration_seconds` above are the frozen staged metadata recorded in the manifest and cross-checked against L2's static verification; **this document did not read any WAV**. DOCX: `Medical Dataset - Cleaned audio samples - Variant 2 - 2026-12-14.docx`, `sha256=586e5a918b129dcb477ec00bde919e0f50975894804f785efbe84ff4c685a610`, 37,984 bytes, CRC/render reviewed by L2 (static only).

---

## 5. INDEPENDENT AGGREGATE VERIFICATION COMMANDS (READ-ONLY)

```bash
# (a) Verify four staged WAVs are readable, mono 16 kHz — READ-ONLY inspection
for f in SEND_TO_VINAY_VARIANT2/*.wav; do
  echo "$(basename "$f"): $(shasum -a 256 "$f")  $(file "$f")"
done

# (b) Verify manifest.json exists and is valid JSON
python3 -m json.tool SEND_TO_VINAY_VARIANT2/manifest.json

# (c) Verify DOCX exists
ls -la SEND_TO_VINAY_VARIANT2/*.docx

# (d) Verify REAL_RUN_OPEN absent at root and at harness
test -e REAL_RUN_OPEN && echo "PRESENT" || echo "ABSENT"
test -e harness/REAL_RUN_OPEN && echo "PRESENT" || echo "ABSENT"

# (e) Live detector hash + mtime, to re-observe the restored baseline
shasum -a 256 work/scripts/redact_text.py
stat -f '%Sm' work/scripts/redact_text.py

# (f) Preserved drift evidence copy (read-only, unchanged)
shasum -a 256 harness/evidence/DETECTOR_DRIFT_2026-12-13/redact_text.drifted_c98a1089_2026-12-13T1050.py

# (g) Preserved baseline snapshot (read-only, unchanged)
shasum -a 256 harness/evidence/DETECTOR_DRIFT_2026-12-13/redact_text.baseline_dea4fa66.py

# (h) Byte identity: live restored detector == preserved baseline snapshot
cmp harness/evidence/DETECTOR_DRIFT_2026-12-13/redact_text.baseline_dea4fa66.py work/scripts/redact_text.py
```

**Expected outputs:**
- All four hashes match `manifest.json`; format `WAVE audio, Microsoft PCM, 16 bit, mono 16000 Hz`
- `manifest.json` parses as JSON with `claims.anonymization_claimed = false`
- `REAL_RUN_OPEN` **ABSENT** at both root and `harness/` (confirmed absent after the L1 recheck)
- Live detector hash `dea4fa66f1d21ff919f73507d71f235a2e44a71d214d85a5eee92a51d80e45e9` — **the required baseline**, byte-identical to the preserved snapshot (see §6)
- Preserved drift evidence hash `c98a1089aa0c65fe031469fd7a640402d057c628c77db3cb92d19642148b1414` — unchanged, not deleted, not overwritten
- `cmp` exits 0 (no output)

**No residual-reproducing command is listed here.** Re-running the stock `work/scripts/_md021_residual_recheck.py` does not verify the staged correction, because it reads the old rejected `work/deid/dp_S2` (`0fc10a9b5fe23c570e3ce6114133e38efb3dc20adee1e8bb13ccd9251d1ca38f`). The staged-byte verification is the L1 wrapper run described in §1.

---

## 6. DETECTOR STATUS — REQUIRED BASELINE RESTORED (MD-023)

**Corrected claim.** The live detector **IS** at the required `dea4fa66` baseline. The earlier "baseline mismatch" blocker is **resolved by baseline restoration**, not by a detector change.

### 6a. What was done

The live detector had drifted from the required baseline to `c98a1089` (recorded at STATUS.log line 1031; the drift itself was not logged when it happened). MD-023 required removing that unauthorized unlogged drift by restoring the **exact preserved baseline bytes** — this is **baseline restoration, not detector tuning and not adoption of a new candidate**. No detector/rule modification was made; no holdout was opened or tuned on.

| Item | Value |
|---|---|
| Live path | `work/scripts/redact_text.py` |
| **Restored full SHA-256** | **`dea4fa66f1d21ff919f73507d71f235a2e44a71d214d85a5eee92a51d80e45e9`** |
| Required baseline prefix | `dea4fa66` (first 8 hex chars of the full SHA-256) |
| Baseline source (preserved, existing evidence store) | `harness/evidence/DETECTOR_DRIFT_2026-12-13/redact_text.baseline_dea4fa66.py` |
| Baseline source SHA-256 | `dea4fa66f1d21ff919f73507d71f235a2e44a71d214d85a5eee92a51d80e45e9` (sha1 `ca0080a9c1cf1ecd96fd3569e071248ef6f7d534`) |
| Byte identity | verified — `cmp` source vs live exits 0 |
| Pre-restoration live hash | `c98a1089aa0c65fe031469fd7a640402d057c628c77db3cb92d19642148b1414` |
| Preserved drift evidence path | `harness/evidence/DETECTOR_DRIFT_2026-12-13/redact_text.drifted_c98a1089_2026-12-13T1050.py` |
| Preserved drift evidence SHA-256 | `c98a1089aa0c65fe031469fd7a640402d057c628c77db3cb92d19642148b1414` (sha1 `7fee507268837bc6d065a04e529784fba99725fc`) |
| Drift evidence handling | the pre-existing separate copy was verified **byte-identical** to the pre-restoration live file (`cmp` exit 0) and is cited as the preserved evidence; **no duplicate was created**; no sealed history was deleted or overwritten |

### 6b. Restored-baseline selftest

```bash
cd /Users/srujansai/Desktop/Med\ Dataset
bash harness/safe_run.sh .venv-med/bin/python work/scripts/redact_text.py --selftest
```

Result: `RESULT=OK` on both selftest lines (`spans=9`, by_cat `{AGE90:1, CONTACT:1, DATE:1, FAC:1, ID:1, LOC:1, NAME_D:1, NAME_P:1, PHONE:1}`, `cli=same`). This is the detector's **built-in synthetic selftest fixture** — no holdout opened, no tuning.

### 6c. Restored-baseline own-suite regression gates — RUN, ALL PASS

```bash
cd /Users/srujansai/Desktop/Med\ Dataset
bash harness/safe_run.sh .venv-med/bin/python work/scripts/test_l2.py \
  --set work/synth/l2 --set work/synth/l2/selfcheck --set work/synth/l2/stress \
  --set work/synth/l2_v2 --set work/synth/l2_v3 --set work/synth/l2_v4
```

Aggregate result — **`RESULT=PASS`**; every per-set gate line reads `RESULT=PASS`:

| set | lines | gold_spans | pred_spans | complete | redacted_leaks | leak_lines | PHONE | ID | CONTACT | leaks gate |
|---|---:|---:|---:|---|---:|---:|---|---|---|---|
| `l2` | 340 | 483 | 557 | yes | 0 | 0 | 1.0000 | 1.0000 | 1.0000 | PASS |
| `selfcheck` | 340 | 481 | 552 | yes | 0 | 0 | 1.0000 | 1.0000 | 1.0000 | PASS |
| `stress` | 340 | 487 | 549 | yes | 0 | 0 | 1.0000 | 1.0000 | 1.0000 | PASS |
| `l2_v2` | 340 | 520 | 587 | yes | 0 | 0 | 1.0000 | 1.0000 | 1.0000 | PASS |
| `l2_v3` | 127 | 133 | 176 | yes | 0 | 0 | 1.0000 | 1.0000 | 1.0000 | PASS |
| `l2_v4` | 340 | 306 | 449 | yes | 0 | 0 | 1.0000 | 1.0000 | 1.0000 | PASS |

Aggregate gate line:

```
gates threshold=0.98 PHONE l2=1.0000 selfcheck=1.0000 stress=1.0000 l2_v2=1.0000 l2_v3=1.0000 l2_v4=1.0000 | ID l2=1.0000 selfcheck=1.0000 stress=1.0000 l2_v2=1.0000 l2_v3=1.0000 l2_v4=1.0000 | CONTACT l2=1.0000 selfcheck=1.0000 stress=1.0000 l2_v2=1.0000 l2_v3=1.0000 l2_v4=1.0000
RESULT=PASS
```

These are the detector's **own synthetic suites** under `work/synth/` — not protected holdout paths. `redacted_leaks=0` and `leak_lines=0` on every set.

### 6d. Protected holdout gates — NOT RUN BY MD-023 SCOPE

The independent virgin holdout sets `l2_holdout_v2`, `l2_holdout_v3` and `l2_v5` were **excluded from the MD-023 own-suite run and were not run by this packet**. No holdout content was opened, inspected, or tuned on. The prior reported history for those sets (not re-claimed, not rerun here): own 7-suite gate ALL PASS (leaks=0, PHONE/ID/CONTACT recall=1.0); independent virgin holdout `l2_holdout_v3`: 6 leaks (honest FAIL — Bengali-script blind spot, GAP 1); independent `l2_v5`: 8 leaks (same structural gap). **No detector/rule modifications were made in MD-023, so no regression against those holdouts is claimed.** The baseline-mismatch blocker is resolved; the complete-project audit and the human ear-check remain open (§11).

---

## 7. EXPLICIT NON-CLAIMS

- **Anonymization is NOT claimed.** Detected spans were blanked; voices remain potentially identifying. `manifest.json` carries `anonymization_claimed: false`.
- **Human ear-check is NOT claimed and NOT complete.** `manifest.json` carries `human_ear_check_completed: false` and `human_ear_check_required: true`. Srujan's ear-check of all four files remains the release gate.
- **No auto-release.** Release remains blocked; `manifest.json` carries `auto_release_permitted: false` and `release_blocked: true`. As of the 2026-12-15 reconciliation, `manifest.json` carries `release_blocked_pending_all_l1_gates: false` — the L1-side gates are complete (baseline restoration, staged residual recheck, byte/document agreement, complete-project audit). Release is blocked on the **owner** gates listed in `claims.release_block_reason`: human ear-check of all four files, Variant 2 dispatch and receipt confirmation, and (for training) consent + G-TRAIN. The recheck measuring zero audible residuals is an automated local measurement only.
- **Re-identification risk persists.** Voice characteristics and context-aided re-identification are still possible.
- **No claim that any stock work-directory run verifies the staged correction** (see §1).
- **L1 residual verification is complete; the candidate is NOT released.** Status was `CANDIDATE_PENDING_COMPLETE_PROJECT_AUDIT` at the time this document was first written. As of the 2026-12-15 L1 reconciliation, the complete-project audit has been delivered and reviewed and the final byte/document checks are complete, so the manifest status is `CANDIDATE_PENDING_OWNER_EAR_CHECK_AND_DISPATCH`. **This document does not make the final READY decision — L1 does**, and readiness still depends on the owner ear-check.

---

## 8. STATUS.LOG DISPOSITION — WHAT THOSE LINES DO AND DO NOT MEAN

L1 preserves the prior STATUS rows. The lines below are quoted only to fix what they must not be read as.

| STATUS.log line | What it says | What it is NOT |
|---|---|---|
| line 1031 | detector drift from required `dea4fa66` baseline recorded (`c98a1089…`, mtime `2026-12-13T10:50:58+05:30`) | **resolved in MD-023 by baseline restoration (§6)** — at the time it was an unresolved blocker |
| line 1033 | `… W2 measured-residuals 1/4 residual_hits=1 dp_S2 NAME_P \| PASS` | **REJECTED — not a release pass.** The `PASS` token on this line refers to the recheck invocation completing, not to release eligibility; this candidate was rejected for residual=1 and superseded. |
| line 1034 | `… W2 FINAL candidate residual=0 dp_S2_corrected \| PASS` | **A candidate line, not L1 acceptance.** It records that the corrected candidate was produced, not that L1 accepted it and not that the deliverable is released. |
| line 1035 (2026-12-14 21:31, L0) | MD-022 blocked on drift; MD-023 restored baseline `dea4fa66…` full hash, preserved drift `c98a1089…`, selftest=PASS, staged recheck residuals=0 (L0 values 125w/23h/23os/14s) | **an L0 row, not L1 acceptance** — L1's independent run is recorded in §2; the L0 row's trailing `CANDIDATE_PENDING_L1` is a status marker, not a release pass |

**Net position:** line 1033's `PASS` is REJECTED; line 1034's `PASS` is a candidate marker; line 1035 is an L0 status row. None is a release authorization, and none is final L1 acceptance. As of the 2026-12-15 L1 reconciliation the L1 gates (complete-project audit, final byte/document checks) are complete and L1's disposition is `READY_FOR_SRUJAN_REVIEW`; release stays blocked behind the **owner** gates: the human ear-check, Variant 2 dispatch/receipt, and (for training) consent + G-TRAIN.

---

## 9. INCIDENT — DISCLOSED SCOPE AND NO-RM VIOLATION (OLD WORKER, ARCHIVED)

- Old worker **b008f194** left Medical scope and began Graphify extraction, including an **unauthorized `rm` of generated Graphify chunk files**.
- It was **interrupted / cancelled / archived** and is **not relied on for further changes**. Its unsupported claims are not accepted; L1 independently verified the frozen staged bytes and the staged recheck.
- Per **L2 disclosure**, the generated chunk inputs were **reproducible / non-source files**, and **no raw patient evidence was implicated by the reported Graphify chunk path**.
- Classified here as a **disclosed scope violation and a disclosed no-`rm` violation**. It is recorded as a disclosed violation, not excused, and not silently dropped.
- **Candidate WAV hashes remained stable through L1 verification** — the four sha256 values in §4 are unchanged across the L1 verification pass.

---

## 10. G-PHI / G-DL COMPLIANCE

- **G-PHI (bounded):** No patient content was included in L1's verification outputs or this aggregate return. L1's staged recheck was local under network-denied `safe_run`. L2 disclosed that no raw patient evidence was implicated by the reported Graphify chunk path. This return is aggregate-only: it contains no patient text, no transcript content, and no audio excerpts. Historical worker activity is not independently proven here.
- **G-DL (local execution):** L1's staged recheck used the existing local `faster-whisper-large-v3` int8 path under `~/.vs-rdcp/heavy.lock` with network-denied `safe_run`. L1 launched no training or GPU/MPS job.
- **REAL_RUN_OPEN:** ABSENT at both root and `harness/` after the L1 recheck.

---

## 11. WHAT REMAINS OPEN BEFORE ANY RELEASE

1. ~~Detector baseline mismatch~~ — **RESOLVED in MD-023 by baseline restoration (§6).** Live detector verified at the required `dea4fa66f1d21ff919f73507d71f235a2e44a71d214d85a5eee92a51d80e45e9`, byte-identical to the preserved baseline snapshot; drifted `c98a1089` preserved separately as evidence. Not resolved by MD-022 itself; resolved by the MD-023 restoration recorded here.
2. ~~Complete-project audit~~ — **COMPLETE (2026-12-15).** Delivered as `05_returns/medical_dataset/MEDICAL_COMPLETE_PROJECT_REQUIREMENTS_OUTPUT_AUDIT_2026-12-14.md` (Med Dataset repo) and independently re-verified by L1 against the filesystem: **COMPLETE 3 / INCOMPLETE 5 / OUTSIDE_ORIGINAL_REQUEST 2** across 10 requirement rows.
3. ~~Final byte/document checks~~ — **COMPLETE (2026-12-15).** WAV↔manifest↔DOCX↔return consistency independently re-probed with `ffprobe`; all four WAV hashes, the DOCX hash and the detector hash byte-unchanged before and after the L1 verification run; one stale secondary-count figure corrected; manifest reconciled to all five restored-baseline runs.
4. **Human ear-check of all four files by Srujan** — required, not started, not claimed. **This is the blocking owner gate.**
5. **L1 disposition** — `READY_FOR_SRUJAN_REVIEW` for the MD-023 package, subject to the owner ear-check and dispatch gates; L1 does the READY decision, not this document.
6. **Secondary-count discrepancy in §3** — documented, cause not known; the release-relevant residual measurement is zero in every restored-baseline run.
7. **Medical lane** — the candidate remains local and unsent pending owner resolution.
8. **Variant 2 dispatch + receipt confirmation, and (for training) consent + G-TRAIN** — outstanding owner gates.

**Overall status: READY_FOR_SRUJAN_REVIEW (L1-verified), candidate still NOT released.** Not anonymization, not a human ear-check, no auto-release. Release remains blocked on the owner gates above.

---

**End of MEDICAL AUDIO VARIANT 2 RETURN — 2026-12-14 (CANDIDATE, NOT RELEASED).**

*Aggregate-only. Not anonymization, not a human ear-check, no auto-release. L1 gates complete (READY_FOR_SRUJAN_REVIEW, 2026-12-15); release remains blocked on the owner ear-check, dispatch/receipt and (for training) consent + G-TRAIN gates.*