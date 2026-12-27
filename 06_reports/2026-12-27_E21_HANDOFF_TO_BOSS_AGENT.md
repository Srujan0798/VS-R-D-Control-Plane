# E21 HANDOFF — for the boss agent

**From:** E21 clone execution (2026-12-27)
**Full evidence:** `06_reports/2026-12-27_ULTIMATE_EVOLUTION_EXECUTION_21.md` — 37,615 B, SHA-256 `13c7dd0997d5d5e12bd36560fa06278d30978c56bdf54604155910525e377675`
**Status:** E21 complete. **STOPPED at protocol §10 — owner decision required.** E22 was not started.
**Re-verified live:** 2026-12-27 21:38 IST (numbers below are current as of that check)

---

## 1. Situation in one line

The two acceptance FAILs are **not** the same kind of problem: one is a report error, the other is a real gate defect — and separately, **the control plane currently has no CURRENT artifact at all.**

---

## 2. What is broken right now

**No CURRENT bundle or citation exists.** `select_current(kind="bundle")` refuses:

```
no current bundle artifact exists (…e06 STALE; …e07 STALE; …e10 STALE;
…e13 STALE; …e14 STALE; live_sample.json HISTORICAL)
```

Cause: source drift after E14 was emitted. `L2_ACTIVE_ORDER.md` 96,483 → 214,532 B; `raw.md` 7,288,637 → 7,803,267 B; `project_registry.yaml` 7,929 → 39,599 B.

**The existing suite fails in live:** 251 tests, 238 pass, **11 failures + 2 errors**, every one traced to the missing CURRENT pair.

**4 of 8 evidence claims no longer match** (registry unchanged, no `supersedes` line):

| Claim | Recorded | Live now | Measurement |
|---|---|---|---|
| `snap-01_portfolio-L2_ACTIVE_ORDER.md` | 96,483 B | 214,532 B | STALE |
| `snap-01_portfolio-project_registry.yaml` | 7,929 B | 39,599 B | STALE |
| `snap-raw.md` | 7,288,637 B | 7,803,267 B | STALE |
| `snap-05_returns-zee-L1_THEME_B_RAMP_HOLD_2026-12-17.md` | 687 B | file gone | ABSENT |

---

## 3. What E21 proved

1. **`contradiction-detection` FAIL is legitimate, not a defect.** The reason quoted in E18/E19/E20 — *"CURRENT but safe_for_acceptance is false"* — **exists in no source artifact**. The real evidence is three genuine source disagreements (2,148 vs 2,168 entries; 2 vs 3 paused lanes; 0/14 Hack7 gate vs "adopted" claim). Contract-locked by `test_execution_07.py::test_successful_check_with_findings_is_fail`.
2. **CURRENT ≠ acceptance-safe, by design.** A CURRENT bundle with `safe_for_acceptance=false` was produced; `select_current(require_acceptance_safe=True)` refuses it. Statuses are not conflated.
3. **Two real producer defects in claim supersession** — the registry's own "supersession is a new line" rule cannot work:
   - resolution walks only the `claim_log_root_id` chain → **1 of 4** superseded claims recognised;
   - the gate counts superseded claims as unmatched → **verdict is invariant to supersession**.
   - Isolated proof: P1 fixes recognition to 4/4 but the check still FAILs; **P1+P2 → `evidence-claim-measurement` PASS** (all 12 claims still visible).

---

## 4. Decisions needed from the owner

| # | Decision | Effect | Risk |
|---|---|---|---|
| **1** | Authorize **P1** (1-line supersession-graph fix) | 1/4 → 4/4 recognition | Low; **inert** until #3 |
| **2** | Authorize **P2** (gate honours supersession) | `evidence-claim-measurement` → PASS | **Changes the acceptance criterion** — this is why E21 stopped |
| **3** | Authorize appending **4 supersession lines** to live `claims.jsonl` | Records current state, append-only | Validated: accepted, prefix preserved, duplicate-id + unknown-parent refused |

**All three are needed together.** #3 alone changes nothing.

⚠️ **Flag for #2:** with P2 alone, a registry where *every* claim is superseded would PASS with **zero current claims**. Decide whether the check must also require ≥1 current claim.

---

## 5. If authorized — ordered work

1. **Re-emit the CURRENT pair.** Highest priority: it is what breaks 13 tests and every `select_current` consumer.
2. Apply decisions 1–3 (or an owner-chosen subset), with an explicit test for the "all claims superseded" edge case.
3. Re-run the full suite **including** `test_acceptance_gates_g0_g10.py` — it was **NOT_RUN** in E21 because it hardcodes the live root and writes to live `04_dispatch/`. Run it only against a clone with `ROOT` redirected.
4. Leave `contradiction-detection` FAIL unless the owner rules separately on the three source disagreements — that is a source-content decision, not a gate decision.

⚠️ **Re-emission will go stale again.** Live sources drifted twice in 8 hours (13:53 → 21:38). Freeze sources first, or re-emit immediately before use.

---

## 6. Hard constraints for whoever picks this up

- Acceptance **FALSE**, reproducible build **FALSE**, seal **PENDING**, no promotion — all unchanged by E21.
- **No correction was applied to live.** E21 wrote only to `/tmp/e21-work/`.
- Do **not** rewrite E18/E19/E20 reports — §6 forbids it; the correction lives in the E21 report.
- Do **not** delete or overwrite historical claim lines. Supersession is append-only.
- Do **not** start E22 without explicit owner authorization.

---

## 7. Evidence pointers

| Item | Location |
|---|---|
| E21 report | `06_reports/2026-12-27_ULTIMATE_EVOLUTION_EXECUTION_21.md` |
| Clone | `/tmp/e21-work/e21clone` (rsync of live working tree, `.git` excluded) |
| Patch P1 | `/tmp/e21-work/patched/p1/context_assembly.py` — `e8c5cdcf4ffc38cc…` |
| Patch P1+P2 | `/tmp/e21-work/patched/p1+p2/context_assembly.py` — `d78fd210252c7cd4…` |
| Unpatched producer | `scripts/context_assembly.py` — `08c639fd6ac53ad22…` (unchanged) |
| Suite log | `/tmp/e21-work/suite_pristine.txt` |
