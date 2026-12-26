# Owner dashboard — 20 Dec 2026

Written by L2 orchestrator `2a3aa31c` after a full disk census at 09:47–09:55 IST. Every status below is a disk measurement made this session, not a restatement of a prior report.

Prior dashboard `06_reports/2026-12-19_OWNER_DASHBOARD.md` is last verified 19 Dec 01:16 IST. It is 32 hours stale. This file supersedes it for current state; it does not delete it.

## The seven authorized workstreams

The 14:23 IST amendment of 18 Dec authorizes exactly seven active workstreams. Only RAG-RL and Vault Vision remain paused. Those two were not started and were not revived.

| # | Workstream | Measured state | Movable now? |
|---|---|---|---|
| 1 | **Theme A — Contract OCR** (ZEE) | L1 return written 19 Dec 02:05, `acceptance_state.overall` = PARTIAL, lane not complete | No — owner decision gate |
| 2 | **Theme B — Video Finder** (ZEE) | Bounded recovery accepted 18 Dec; remote unreachable | No — blocked on remote |
| 3 | **Second Brain** | Manifests corrected; verifiers reproduce PASS at exit 0 | No — needs independent verification |
| 4 | **Medical RX-05** | Comparison complete: **NO variant qualifies** | No — needs a new detector |
| 5 | **Medical Cell** | N4 scrub independently verified 20/20 PASS, 20 Dec 00:43 | No — complete at owner gates |
| 6 | **Medical Audio** | Readiness determined: NOT READY, correctly blocked | No — needs your consent |
| 7 | **mediaCell** | No file activity since 19 Dec 12:00 | No — rights missing |

## Swarm state at this wake

The previous push had already collapsed. Every agent from it was closed before this wake: the RX comparison retries, the RX OCR track, the Second Brain L1, the Medical Audio L1 and the Medical Cell L1. Two of them died on provider faults, not on the work — a Perplexity quota exhaustion and an ECONNRESET socket reset.

Four agents are live. The first attempt routed all four to `opencode/freellmapi/claude-sonnet-4-5` to avoid the exhausted Perplexity route. **All four died on `ECONNREFUSED: Unable to connect`.** That is a provider outage, not a work failure — none of them read a single file. They were relaunched on four *different* routes so a single outage cannot take the whole swarm down again.

| Agent | Lane | Route | Purpose |
|---|---|---|---|
| `be6b24df` | Medical RX-05 | `zai-coding-plan/glm-5.4` | Finish the 11-variant comparison: OCR, PII scan, ranking, candidate |
| `7a649c8a` | Second Brain | `opencode/deepseek-v4.1-flash-free` | Manifest fix and freeze verification |
| `459ae597` | Medical Audio | `opencode/iceman-free` | D-02 real-run readiness determination |
| `6e01921e` | Control plane | `opencode/nemotron-3.5-lightning-free` | Read-only raw source ingestion census |

**Correction to an earlier reading in this file:** the ingestion census agent `ff1a9132` was initially recorded here as having survived on the failing freellmapi route. It had not. It errored on the same `ECONNREFUSED` as the other three, and was relaunched as `6e01921e`. A status snapshot taken mid-flight is not a completion.

**Provider health is now a first-class risk on this machine.** Across the last three pushes, five distinct routes have failed: Perplexity (quota exhausted), freellmapi (ECONNREFUSED, now confirmed dead across four concurrent agents), plus earlier opencode free-tier routes that hit usage limits and forced route recovery. Every relaunched prompt now instructs the agent to write findings to disk early and often, so an interruption loses findings rather than the whole run.

Packets written before dispatch: `L2-RX-W3-COMPLETION-2026-12-20.json`, `L2-SECOND-BRAIN-2026-12-20.json`, `L2-MEDICAL-AUDIO-2026-12-20.json`, `L2-CP-INGESTION-CENSUS-2026-12-20.json`, all under `04_dispatch/outbox/`.

## Lane detail

### 4. Medical RX-05 — comparison complete, and the answer is that nothing qualifies

Landed this session after six agents burned on this comparison. I verified the deliverables, the decision block, and the ranking rule myself. The rule honoured the dispatch requirement exactly: **PII is a gate, never a weight**, and an unmeasured or blank page is not a pass.

**Verdict: NO_VARIANT_QUALIFIES.** `selected_candidate: null`. All eleven variants fail the G1 PII gate.

| variant | G1 | strong identity hits | G2 readability |
|---|---|---|---|
| V2 | FAIL | 42 | FAIL |
| IMAGES_ATTEMPT2 | FAIL | 44 | PASS |
| DEEP_INPAINT | FAIL | 54 | PASS |
| INPAINT_NS | FAIL | 42 | PASS |
| BLENDED_WHITE | FAIL | 14 | FAIL |
| NATURAL_REMOVAL | FAIL | 30 | FAIL |
| V1 | FAIL | 56 | FAIL |
| V4 | FAIL | 56 | FAIL |
| REF_MATCH | FAIL | 43 | PASS |
| GAN_TEXTURE | FAIL | 10 | FAIL |
| V3 | FAIL (unmeasured) | — | FAIL |

BLENDED_WHITE came closest — the only variant that removed the name on every measured page — but it still leaks alias and entry on three pages. The benchmark values come from a visual read of the *original* JPGs, so a match is not circular: a model cannot invent a specific 9-digit entry number.

### Correction to what L2 reported earlier today

**I told you visual scoring was "genuinely complete" and gave you a leaderboard with V2 leading at 50.18. That framing was misleading.**

`visual_scores.json` is intact and complete *as a file*. But it graded every variant against the V4 boxes, while the variants' actual masks overlap those boxes at IoU 0.002–0.28. Measured: V2 `[0.2, 0.005, 0.006, 0.279, 0.139]`, V3 `~0.002`, V4 `0.0`, IMAGES_ATTEMPT2 `~0.02`, BLENDED_WHITE `0.035–0.12`, and five variants unmeasured. **That ordering is not evidence of redaction quality.** The completeness claim was accurate; my interpretive framing was not.

### Root cause — the detection step is structurally broken

This is the finding that matters, and it is not a tuning problem.

Hard-filling the confirmed boxes on the **original** and OCRing still returns `id.alias`, `id.entry` and `id.name` as present, with age, gender, mrn, name and phone carrying real values. Measured on RX-01, RX-03 and RX-05. **The identity ink lies outside the detected boxes, so no inpainting applied to those boxes can ever remove it.**

Both VLM detectors in use emit a schematic lattice — x in [10,100] with exact 20-unit y-steps — rather than ink localisation. And the most aggressive existing candidate, `dil6_rad9`, is 0/5 pages clean, so re-selecting parameters cannot rescue the sweep.

**Consequence: the entire 11-variant approach fails at its foundation.** Further sweeping of these variants is wasted effort. The correct next step is to replace the detector, then gate any new box set with T2 (hard-fill → OCR → zero benchmark values on 5/5) **before** inpainting — the gate every prior check lacked. `diag_mask_geometry.py` already implements it. RX-02 additionally needs a documented per-page fallback; it loops to the `num_ctx` cap on four variants.

Instrument validation held: the synthetic control fires all nine fields and ignores placeholders, and the known-residue control fires 56 hits with name, age, gender, mrn and address validated. Hosted-output leak audit found zero occurrences of any reference identity value across 27 files. All OCR stayed on `127.0.0.1:11434` loopback, asserted before every call. All 55 pages accounted for — 39 reused from the dead agents' run **only after verifying input-hash equals the current PNG**, 11 run fresh.

V3's systematic unreadability, V2's scorer insensitivity (1/5/0 on 64/64), V2's failed residue-probe control (4/5), and RX-05's absent VISIT_DATE all carried forward as disclosures rather than smoothed away.

Acceptance record: `05_returns/medical/L2_RX_W3_COMPARISON_ACCEPTANCE_2026-12-20.json`.

### 3. Second Brain — manifests corrected, but an integrity claim does not hold up

Landed this session. Three earlier L1s had died on this lane; the fourth succeeded. I re-ran both verifiers myself rather than accepting the finish notice, and the numbers hold:

- `ARTIFACT_MANIFEST.json` — 46,639 B, 191 files, SHA-256 `1836bb5d98ae39d00156f8f45036e4f65d9f486b4a474272f479dd978c4ad84c`
- `FREEZE_MANIFEST.json` — 47,498 B, 192 files, SHA-256 `bd9047b50803ba52e4a95c66f7eabe5471d808add8adf8f982ef278f1e4ee4df`
- `verify_pre_freeze.py` → exit 0, `problem_count: 0`, PASS, 191 files
- `verify_freeze.py` → exit 0, `problem_count: 0`, PASS, 192 files, aggregate `34bbc2c5…`

The initial state was exit 1 on both with exactly 4 unlisted files and zero hash/bytes/mtime mismatches among listed entries. The dashboard's claim of 4 unlisted was confirmed by census, not assumed. The EVIDENCE_REGISTER mtime mismatch is a manifest-ordering artifact, not content corruption — its SHA-256 `95104b8b…` never changed.

**But the W5 "independent verification" claim does not survive inspection.** `W5_INDEPENDENT_REVIEW.final.json` asserts `verdict: PASS`, `all_gates_pass: true`, `independent_verification_completed: true`, with `reviewed_at` `2026-12-18T20:16:44.000Z`. Its actual mtime is `2026-12-18T20:36:13Z`. A file cannot be the product of a review that concluded twenty minutes before the file existed. It also records a passing verifier run, while the pre-correction disk state returned exit 1 — and that very file was one of the four unlisted artifacts.

The files were not edited. They are now bound with measured hashes, and the discrepancy is escalated rather than reconciled away. **Consequence: this lane's claim of completed independent verification cannot be relied on as evidenced.** What exists now is a reproducible self-verification of a corrected state — a weaker and different claim.

The lane's own capability limits are recorded: it can do synthetic contract validation, compatibility fixtures, retrieval boundaries and deterministic local tests. It **cannot** do real-data runtime processing, live OCR/ASR/video integration, holdout scoring, UI or deployment, or rights clearance.

Acceptance record: `05_returns/p05_media_second_brain/L2_SECOND_BRAIN_MANIFEST_CORRECTION_ACCEPTANCE_2026-12-20.json`.

### 6. Medical Audio — correctly blocked, with two real evidence gaps

Landed this session. I re-ran every load-bearing check myself. All three confirmed: `REAL_RUN_OPEN` absent (exit 1, no matches anywhere), gap-fix test fails at exit 1, and `classify_hits_real` genuinely does not exist in `corrected_validator.py`.

**The block is honest.** `harness/REAL_RUN_OPEN` does not exist, and per W3 status the boss creates it only after W3.4 activation, virgin-set final gate, owner consent, and code review. None of those are evidenced as satisfied. `real_measurement_driver.py` has never produced a real measurement because it correctly refuses while the gate is absent. Real-file cleanliness remains **UNMEASURED**.

**The dashboard's Variant 2 claim was imprecise.** "0/5 outputs" is not quite right. `dp_S1_V2` holds one 3,943,908-byte WAV — but it is byte-identical to V1 and carries a 0-byte sidecar. Four other output directories are empty. Distinct new V2 outputs from an authorized run: **zero**. The substance of the claim survives; the precision does not.

**Gap 1 — the true-positive residual control is not green.** All five fixtures in the accepted 7-test suite expect `residual==0`. The fixture named `residual_positive` actually expects `res_outside=1`, not `residual=1` — the name misleads. The only genuine `residual==1` control is the newer gap-fix test, and it **fails at exit 1** on a wrong numeric expectation: the hit `[1100,1400]` inside `[1000,1500]` overlaps 300ms, but the test asserts 400. The validator's classification is correct; the expectation is wrong. Consequence: D-02's true-positive residual detection is not currently demonstrated green on disk. The accepted 7/7 covers separation cases only. Neither the L1 nor I repaired it — modifying test files needs authorization.

**Gap 2 — V3 report has a non-runnable example.** Section 6 calls `cv.classify_hits_real(...)`, which does not exist. Not corrected, because silently editing an accepted record is forbidden.

**One side effect, disclosed and assessed.** Re-running the 7-test and child-review scripts overwrote their own JSON outputs (both now mtime Dec 20 09:54). I verified the substance did not change: `test_d02_validator.py` still exits 0 with ALL TESTS PASSED, and the child review still reads `all_passed=true`, verdict `PARTIAL (unchanged), RELEASE BLOCKED (unchanged)`. The control-plane acceptance record is byte-untouched — 1,195 B, mtime Dec 19 01:07, SHA-256 `df7e3a61…`.

No anonymization, de-identification, privacy-cleanliness or release claim is made. Automated QC is not anonymization.

Acceptance record: `05_returns/medical/L2_MEDICAL_AUDIO_D02_READINESS_ACCEPTANCE_2026-12-20.json`.

### 1. Theme A — Contract OCR

`L1_RETURN.json` states `PARTIAL — lane NOT complete; no COMPLETED_VERIFIED claimed`. The W4 defect ledger carries D1–D11; D1–D5 are fixed in v3, D6–D11 remain open. Route blockers are recorded in the return.

`W4_VALUE_CHANGE_ADJUDICATION.json` is waiting on you. It asks you to decide two value changes — `subLicensee` and `saina_play` — and states their impact on the W4 UN hold. The three Theme A packets on disk (`W4_VALUE_CHANGE_ADJUDICATION.json`, `W2_W3_INSTALL_REQUEST.json`, `L0_R2_RESUMPTION_PLAN.json`) are complete; they are blocked on your decision, not on work.

### 5. Medical Cell — done, holding at your gates

Independently verified this session: 20/20 checks PASS. Manifest 21/21 bound entries, zero strays, zero prohibited references in the redacted payload including the regenerated pyc, round-trip integrity 5/5, accepted states byte-verified unchanged.

Two non-blocking wording findings were recorded rather than silently fixed: N4W-1 (the pyc original sha is excluded by the continuation manifest's own `__pycache__` convention) and N4W-2 (the manifest self-labels "regenerated r4" but the preserved chain documents only r1 and r2). Neither affects integrity.

Gate state is honest and unchanged: `ear-check=false`, `anonymization_claimed=false`, `auto_release=false`, `release_blocked=true`. G-TRAIN closed (no consent record), G-PHI closed (no external send). **No further technical work is required on this lane.**

### 7. mediaCell

No file in the tree has changed since 19 Dec 12:00. Rights are 10/10 missing and the S26 external-delivery hold stands. Nothing can move without the rights records.

### 2. Theme B

Bounded recovery accepted. Remote unreachable, no independent dev labels, rev3 manifests absent, no local index, F3 weight conflict. Not dispatchable until the remote is reachable.

## Control plane findings

**Call ingestion is far behind.** `03_call_ingestion/processed/` holds 3 real manifests binding 8 files, against 524 files in `02_memory/sources/`. The backlog is **6 transcript files across 5 distinct calls** with no manifest, including the 17 Dec Nilesh 17:53 call (which exists as both `.txt` and `.json`). The 2026-12-07 Vinay call still sits unprocessed in `inbox/`.

The V1 census was rejected for two material defects — it undercounted the population as 480 instead of 524, and it omitted the per-file table entirely, leaving nothing auditable. The V2 correction is **accepted**. I verified 524 lines, zero parse errors, and a status tally of INGESTED 8 / NOT_INGESTED 130 / NOT_APPLICABLE 384 / UNVERIFIED 2 closing to 524. The apparent "3 vs 8 INGESTED" gap is not a contradiction: V1 counted manifests, V2 counts files, and the 3 manifests bind 8 files.

### Escalation CP-GIT-DIVERGENCE-001 — 12 raw sources are missing from disk

**This needs your decision.** Twelve files tracked in git are absent from disk, uncommitted. They were not migrated — I searched the whole source tree for each basename and all 12 are gone. The entire `vinay_shared/` directory does not exist on disk at all.

The missing set includes a **44.6 MB call recording** (`audio/Vinay-20261202T192507Z-1-001.zip`), eight owner-shared Google docs/slides/sheets from Sept–Nov, and three WhatsApp files.

All 12 are recoverable from git HEAD — I verified two directly. But I did **not** restore them. Restoring modifies the raw source tree, and the deletion may have been intentional.

One piece of evidence cuts against corruption: `SOURCES_SHA256.txt` is git-modified and validates perfectly against disk — 129 OK, 0 missing, 0 mismatch. The 12 files simply are not registered in it. That is consistent with a deliberate removal that was never committed, rather than a loss.

**Your call:** restore the 12 from git, or confirm the deletion was intentional and commit it so the divergence stops being invisible.

Two smaller open items: the 17 Dec manifest names two WhatsApp `extracted_txt` files but records no hash for them, so they are honestly marked UNVERIFIED rather than claimed as ingested. And `medical_snapshots/data` is a symlink pointing outside the control plane to `/Users/srujansai/Desktop/Med Dataset/work/scripts/data` — correctly untraversed for privacy, but its contents are unenumerated.

**`01_portfolio/portfolio_state.yaml` is stale.** It is dated 14 Dec and still describes medical_dataset and mediacell as `OPEN_PAUSED_NO_WORK`, and lists the P05 delivery as the top priority. That contradicts the 14:23 amendment of 18 Dec which authorized seven workstreams. It was not rewritten this session because updating canonical state is a provenance-bearing change and the corrected census is needed first.

**Schema fix made this session.** `04_dispatch/dispatch_packet.schema.json` restricted `target_project` to `rag_rl`, `medical_dataset`, `vault_vision` — a set that predates the owner's 14:23 amendment and cannot represent six of the seven authorized workstreams. The enum was extended to the authorized set plus `cross_project` and `unrouted`. This is a faithful reflection of the owner's protocol, not a new governance decision. Nothing else in the schema was touched.

## Risks and ambiguities

- **The RX lane has burned five agents on one comparison.** Two died on provider faults. If `b3eb295a` fails the same way, the ranking should be assembled from the completed visual scores plus whatever partial OCR and PII evidence exists, rather than launching a sixth full retry.
- **A measurement is not acceptance.** No lane is `COMPLETED_VERIFIED`. External sends remain blocked.
- **Do not sit on the Theme A decision.** The three packets are finished and are waiting on you specifically.
- The `execution_gate.py` line 19 still lists `rag_rl`, `vault_vision` and `p05_second_brain` while the active order pauses two of those. Both files stand as written; the gate was not edited.

## Nothing was sent

No external send, push, deployment, destructive deletion, dependency install, or hosted patient-content transfer occurred. G-PHI is intact. No stakeholder was contacted.
