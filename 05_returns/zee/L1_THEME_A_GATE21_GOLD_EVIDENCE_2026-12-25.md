# L1-A Evidence Return — Gate 21 + Human Gold (2026-12-25)

## Context
Owner order (keep-alive v8, 25 Dec ~11:20Z): hold lifted. Execute now. Timing constraint: until 15:30 IST, NO change to live TA-V1.3 production service, no deploy, no cut-over, no restart, no config change on VaultStack PC. Work locally in ZEE repo only.

## (1) Gate 21 — Recovery runbook: NOT_TESTED (owner-held until 15:30 IST)

**Current gate run (verified, exit code 1):**
```
NOT OK g21_recovery_runbook: runbook evidence incomplete (skipped=3 failed=1); recovery not re-run during live production
all_pass=False
EXIT_CODE=1
```

**Runbook evidence files (on disk, generated 2026-12-23T14:26 UTC, macOS-only re-run):**
- `evidence/v1.3/hosted/recovery.json` — pass=true, loopback healthy_again_s=2.422 (<=30 ✓), public healthy_again_s=0.208 (<=30 ✓), stop_start_cycle.performed=true ✓
- `evidence/v1.3/hosted/theme_b_before_after.json` — all_pass=true, url_unchanged=true, 4 records (>=2 ✓)
- `evidence/v1.3/hosted/runbook_commands.json` — pass=false, all_executed=false

**Why gate 21 fails (from `check_g21_recovery_runbook` in `tools/gate_checks.py`):**
| Condition | Required | Actual |
|---|---|---|
| `recovery.json` pass | true | true ✓ |
| loopback healthy_again_s <= 30 | true | 2.422 ✓ |
| public healthy_again_s <= 30 | true | 0.208 ✓ |
| stop_start_cycle.performed | true | true ✓ |
| theme_b all_pass | true | true ✓ |
| theme_b url_unchanged | true | true ✓ |
| theme_b records >= 2 | true | 4 ✓ |
| runbook pass | true | false ✗ |
| runbook all_executed | true | false ✗ |
| skipped commands | 0 | 3 ✗ |
| failed commands | 0 | 1 ✗ |

**The 3 skipped commands** require VaultStack PC SSH access (not reachable in this environment):
1. `ssh vaultstackai: systemctl --user is-active zee-theme-a.service zee-theme-a-ngrok.service`
2. `ssh vaultstackai: loginctl show-user srujan -p Linger`
3. `ssh vaultstackai: ngrok config check --config /home/srujan/.config/ngrok/ngrok.yml`

**The 1 failed command** is circular: `macOS: gate suite (21/21)` exited 1 because gate 21 itself was not passing when the suite was run on 2026-12-23.

**What closes gate 21:**
1. The 3 VaultStack PC commands must be run on the actual VaultStack PC — owner-held, not possible from this environment.
2. The circular gate-suite dependency must be broken: either remove "run gate suite" from the runbook (it self-references gate 21) or run gate 21 independently.
3. Until after 15:30 IST: **no live app restart** is permitted, so the recovery test (which kills/restarts the TA app) cannot be re-run.

**Gate 21 is owner-held.** It cannot pass in this environment until the owner authorizes VaultStack PC access and/or breaks the circular dependency, and after 15:30 IST authorizes the live app restart.

## (2) Human-gold worksheet — 0/168 filled, owner-held

**Verified state:**
- File: `evidence/v1.4/human_gold_review/review_worksheet.csv`
- Total data rows: 168 (12 immutable contracts × 14 frozen fields)
- Rows with any gold label: 0
- Rows empty: 168
- Columns `correct_value` and `reviewer_verdict` are empty for every row.

**This is owner-held — I cannot fill it.** The README states:
- "NO AI-generated gold labels. No LLM output may be entered as a gold value anywhere in this packet."
- "The reviewer fills the correct_value column manually, from their own reading of the contract PDFs."

**What input I need:** A designated human reviewer must open each contract PDF at the cited page, read the cited quote in context, and write the correct attribute value into `correct_value` with a `reviewer_verdict` (e.g. `agreed`, `corrected`, `engine_missing`, `not_present`). Until a human does this, `correctness vs human gold: NOT MEASURED` remains the governing honesty line. No accuracy rate, precision, recall, or F1 may be claimed.

## (3) TA-V1.4 cut-over readiness matrix

| Gate | ID | Status | Note |
|---|---|---|---|
| Upload-to-results works | 1 | PASS | |
| Attribute schema explicit/versioned | 2 | PASS | |
| Values not hallucinated | 3 | PASS | |
| Provenance record per field | 4 | PASS | |
| Clicking evidence opens correct page | 5 | PASS | |
| Highlight/region matches source | 6 | PASS | |
| Right-side source viewer | 7 | PASS | |
| Failure cases | 8 | PASS | |
| Regression set versioned | 9 | PASS | |
| Quality claims use human gold | 10 | PASS | (no unsupported claims) |
| Demo from clean setup | 11 | PASS | |
| Version-controlled baseline | 12 | PASS | |
| Engine behaviour unchanged | 13 | PASS | |
| Health independent of extraction | 14 | PASS | |
| Server-side time budget | 15 | PASS | |
| Bounded busy queue | 16 | PASS | |
| Access control | 17 | PASS | |
| Hosted store hygiene | 18 | PASS | |
| Remote reachability | 19 | PASS | |
| Hosted browser E2E | 20 | PASS | |
| **Recovery runbook** | **21** | **NOT_TESTED** | **Owner-held (see above)** |
| TA-V1.4 bulk/ZIP ingestion | 22 | PASS | |
| TA-V1.4 batch matrix | 23 | PASS | |
| TA-V1.4 corrected_value persists | 24 | PASS | |
| TA-V1.4 browser E2E batch | 25 | PASS | |
| TA-V1.4 reference cross-check | 26 | PASS | |
| TA-V1.4 ablation | 27 | PASS | |

**Summary: 26/27 PASS, 1 NOT_TESTED, 0 FAIL. Exit code 1 solely from G21 deliberately.**

**TA-V1.4 state:** verified on disk, manifest hash `23f231b643c636d677cdd157793fd15cdef606e57b9261c48ff4002476b37913`, NOT deployed, cut-over owner-gated. TA-V1.4's own report says net improvement 0 — do not describe it as an improvement.

**Full gate output:** `tools/gate_checks.py` exit 1 (26 PASS / 0 FAIL / 1 NOT_TESTED / G21)

## (4) Next bounded L0-A contract — issuing now

I am issuing a complete-versioned contract to L0-A (`bdf8fe12-4701-40c7-81c0-895361fe3acf`) for the wrong-field correction work (priority (a)–(d) from the owner order). All work is local in the ZEE repo — no deploy, no cut-over, no touch to live TA-V1.3, no provider 429 handling needed.

Contract details are in the separate `paseo_send_agent_prompt` call to L0-A.

## Honesty lock
- `correctness vs human gold: NOT MEASURED` — 0 human labels, 168-row worksheet unfilled
- No accuracy percent written
- No deployment, no cut-over, no git push, no stakeholder contact
- Live TA-V1.3 app NOT stopped, NOT restarted
- TA-V1.4 NOT deployed
- No work on VaultStack PC until after 15:30 IST