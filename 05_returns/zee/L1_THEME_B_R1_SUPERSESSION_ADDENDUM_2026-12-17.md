# L1 Theme B R1 Supersession Addendum

- **Task:** `ZEE-B-R1-SIDECAR-ADDENDUM-01`
- **Packet:** `L1-ZEE-THEME-B-2026-12-17-R1-SIDECAR-ADDENDUM-001`
- **Accountable L1:** `d73e9585-7b58-455f-a28b-8d029e7a03a9` (replaces `86136f54-b8aa-4f2b-a4f7-1c1db6f41876`)
- **Replacement L0:** `ZEE-B-L0-R2` (`56e9f75b-8173-4752-88cb-7d65bb1a9e7c`, `antigravity/gemini-4-hydrogen`; replaces failed `be3deaf9-3163-4038-a4a0-02de5aa00a60`)
- **Independent Final Verifier:** `W3R3` (`c801c45a-04f3-49d5-b4c5-fc390638bf42`, `claude/claude-opus-5-5`)
- **Verdict:** **`CLOSED_BY_INDEPENDENT_SUPERSESSION_SIDECAR`**
- **Scope:** Append-only R1 documentation supersession for **external metric naming only**. Preserves the original 22/24 return, original machine verification JSON, supersession sidecar, and both superseded artifacts byte-identical.

---

## 1. Bounded Outcome

- **R1 Status:** **`CLOSED_BY_INDEPENDENT_SUPERSESSION_SIDECAR`** (resolves historical failures `R1-01` and `R1-02` via the external supersession sidecar without mutating either superseded artifact).
- **Separate / Unchanged Workstreams:**
  - **Registry re-pin (`ZEE-B-NEXT-COMPAT`):** Separate L2-owner action, `UNEXECUTED_PENDING_SEPARATE_L2_OWNER_ACTION` (`41/44` match in `04_dispatch/EXECUTION_EVIDENCE_REGISTRY.json`, SHA-256 `9dc0dcfc6a517a9d66499604cc8a426c9d6f69e51933bf03f4ba2b947551462b`).
  - **Method adoption:** `NOT_AUTHORIZED`.
  - **Holdout & Rev-3 run readiness:** `CONSUMED_AND_BLOCKED` — new untouched, non-overlapping, route-labelled, independently adjudicated holdout (`n>=14`, `>=7` dialogue-intent, `>=7` visual-intent) and train-only route-intent supplement required; Rev-3 package preparation is `PREPARATION_READY` (`PREPARATION_ONLY_BLOCKED`), while Rev-3 execution remains `BLOCKED` on gates `G1`–`G7`.
  - **Sealed V5 baseline:** `15/15 PASS / NO-GO — preserve baseline` (not rerun).
  - **Second Brain:** **`ON HOLD`** (no activation, integration, migration, or readiness claim).

---

## 2. Dispatch-Cited Hashes and Preserved Historical Return

All five dispatch-cited hashes and the preserved original L1 return hash were freshly recomputed on disk and match exactly:

| Artifact | Path | Bytes | SHA-256 |
|---|---|---:|---|
| Supersession sidecar | `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/ZEE_B_PRE_CORRECTION_SUPERSESSION_SIDECAR_2026-12-17.json` | 5157 | `716b703cf32e8a883586377309935dc58d065c0bea12c8a4281d461987b1e52b` |
| Authoritative metric correction | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/THEME_B_METRIC_CORRECTION_2026-12-15.json` | 1727 | `abe87d74becfb6275e5fce858ad07c60a2b28f72c3fad9e9c2c1577595854c86` |
| Remote eval artifact (superseded) | `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/hosting_verification/eval_theme_b_180_remote.json` | 43138 | `1a23b88d59bcf7f01954cd8eb9133ad1e6c9dd3ad9ae3cf72db2f9b0cf09a26c` |
| Draft return WIP (superseded) | `/Users/srujansai/Desktop/ZEE/video_finder/docs/THEME_B_RETURN_FINAL_draft_wip.md` | 20160 | `94d1aa389b64cc88bb7e5508d734a002fc8c9423a1b8aa4bdb3b0086842ed613` |
| Original machine verification | `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/l1_review/NEXT_ROUND_L1_VERIFICATION.json` | 9022 | `c1724dad79286ebc8a3cf73244b87b201d318159325228cffa7b8db48bb7b7dd` |
| Original L1 return (preserved) | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1_THEME_B_NEXT_STAGE_CONTRACT_RETURN_2026-12-17.md` | 8345 | `5d5d925aeeaa4b7707445ef827a98b39914658811fd1e6c96bab7fe696284085` |

- `NEXT_ROUND_L1_VERIFICATION.json` remains preserved unedited: verdict `ACCEPT_WITH_DISCLOSURES`, `24` checks, `22` PASS, `2` FAIL (`R1-01`, `R1-02`), historical R1 status `OPEN`.
- The 22 original PASS checks are carried forward as dated evidence; this append-only addendum resolves `R1-01` and `R1-02` via the external sidecar rather than rewriting the old return or old JSON to 24/24.

---

## 3. Sidecar Hash-Chain & Corrected Metric Names

- **Sidecar semantics:** Three distinct 64-hex hashes appear in the sidecar and all resolve cleanly (`0` dangling): `superseding_authority.sha256` (`abe87d74...`) points to the correction JSON; each `superseded_artifacts[*].sha256_at_sidecar_creation` (`1a23b88d...`, `94d1aa38...`) names its artifact; each `superseded_by_sha256` points to the correction JSON (`abe87d74...`); `bytes_modified_by_this_sidecar=false`; `restored_to_original_bytes=true`.
- **Corrected metric names (exact rationals over `N=14` accepted queries, ±10s tolerance, 1-based rank or `null`, reciprocal rank truncated at `k`):**
  - **Timestamp literal:** Hit@5 = `11/14` (**`0.7857`**), MRR@5 = `2/3` (**`0.6667`**), Hit@10 = `13/14` (**`0.9286`**), MRR@10 = `101/147` (**`0.6871`**), Top-1 = `4/7` (`0.5714`).
  - **Video literal:** Hit@5 = `14/14` (**`1.0`**), MRR@5 = `33/35` (**`0.9429`**), Top-1 = `13/14` (`0.9286`).
  - **Label rule:** **`0.9286` and `0.6871` are timestamp Hit@10 and MRR@10 only and must never be restated as Hit@5 or MRR@5.**

---

## 4. Worker-Cell Status Disclosure

| Role | Agent ID | Provider / Model | Status | Artifact / Note |
|---|---|---|---|---|
| W1 (sidecar/hash-chain) | `67d589fd-5468-48a3-ae76-7e3c85105b75` | `claude/claude-opus-5-5` | `COMPLETE` | `W1_SIDECAR_HASHCHAIN_VERIFICATION.json` (`3522776a...`); L0-applied conclusion disclosed; checks independently re-derived |
| W2 (registry/readiness) | `956bda98-697e-4d0c-b0c6-255ff51fa17f` | `antigravity/gemini-4-hydrogen` | `COMPLETE` | `W2_REGISTRY_HOLDOUT_READINESS.json` (`b154d7f4...`) |
| W3 (initial verifier) | `67f47160-9b9a-4a47-8b64-096f37eb5efd` | `minimax-code/m:minimax:MiniMax-M4:v:thinking` | `COMPLETE_INITIAL_R1_PASS` | `W3_INDEPENDENT_R1_VERDICT.json` (`ad0a9e1e...`); predates final package |
| **W3R2 (final verifier attempt)** | `6a0b2c69-11b1-4d85-9a3a-eb09eef6e27c` | `minimax-code/m:minimax:MiniMax-M4:v:thinking` | **`ERROR_NO_VERDICT`** | **MiniMax token-plan 2056 before any verdict file was written; not cited as a verdict** |
| W4 (Rev-3 package) | `d97f5730-dc62-4c05-b173-c57f31769a33` | `copilot/auto` | `COMPLETE` | `REV3_PACKAGE_MANIFEST.json` (`1d490477...`), `W4_REV3_PACKAGE_EVIDENCE.json` (`b7b07035...`) |
| W3R3 (final independent verifier) | `c801c45a-04f3-49d5-b4c5-fc390638bf42` | `claude/claude-opus-5-5` | `COMPLETE` | `W3R3_INDEPENDENT_FINAL_VERDICT.json` (`b46199b5...`) — R1 `PASS`, Rev-3 prep `PREPARATION_READY` / run `BLOCKED` |

- Replacement L0 (`56e9f75b-8173-4752-88cb-7d65bb1a9e7c`) froze the final package in `FINAL_PACKAGE_FREEZE.json` (`854d6bd08bdf10306856d2debe1f7fa28fc1ae682dad3949fa59a118e5c22773`, `19843` B) after confirming all corrected-package writers stopped.

---

## 5. Safe Local Rev-3 Acceptance Tests (`REV3_ACCEPTANCE_TESTS.json`)

- `AT-01-FROZEN-EVALUATOR`: `PASS` (`literal_metrics.py=f19901a9...`, `accepted_ranks.json=e9964b34...`)
- `AT-02-SIDECAR`: `PASS` (`716b703c...`)
- `AT-03-SEALED-V5`: `PASS` (`1e9f4047...`)
- `AT-04-ACCEPTED-INDEX`: `PASS` (local baseline metadata `d6b0aa45...`, no network/DB open)
- `AT-05-FREEZE-LIST-COMPLETENESS`: `PASS_AS_BLOCKED_CONFIRMATION` (all 7 freeze fields `null`; `rev3_run_ready=false`)
- `AT-06-MANIFEST-ONLY-CONSUMED-IDS`: `PASS` (`['ho001', 'ho002', 'ho005', 'ho007', 'ho008', 'ho009', 'ho010']`, freeze manifests only)
- `AT-07-ACCEPTED-14`: `PASS` (`14 14`)

---

## 6. Carried Disclosures

1. **`DUAL-PATH-SAME-BYTES` (MEDIUM):** The `94d1aa38...` byte set exists at both `video_finder/docs/THEME_B_RETURN_FINAL_draft_wip.md` and `05_returns/zee/THEME_B_RETURN_2026-12-14.md` (`ZEE-B-RETURN-14`); corrected external metric naming applies to that identical byte set under both paths without editing either file.
2. **`FROZEN_INPUTS_HASH_MISMATCH` (LOW):** Current `FROZEN_INPUTS.json` is `d01f11ca...` (`5001` B); W4 `computed_sha256s` and `REV3_SOURCE_INPUTS.json` retain the earlier `34eef1e9...` (`4626` B) citation. `FINAL_PACKAGE_FREEZE.json` is authoritative; `21` `payload_files`, `15` `included_products`, and `22` `final_package_hashes` all match current bytes (`0` mismatches).
3. **`W4-CONSUMED-HOLDOUT-METADATA-PARSE` (MEDIUM):** Truthfully disclosed in `W4_REV3_PACKAGE_EVIDENCE.json`; no V4/V5 evaluation occurred, no private holdout content was copied, future `G3_DISJOINTNESS` is manifest-only, and this is not a holdout-readiness PASS.
4. **`INHERITED-REPRODUCTION-COMMAND-HAZARD` (MEDIUM):** Inherited `commands_to_reproduce` in `W1_IO_CONTRACT_AND_CAPABILITIES.json` / `NEXT_ROUND_COMPATIBILITY_CONTRACT.json` include service start/8101 query commands and are not authorized R1 or Rev-3-preparation commands.
5. **`SHM-MTIME-DRIFT-AND-BASELINE-LIMIT` (LOW) & `MTIME-NOT-RESTORED` (LOW):** Dec-15 SHM baseline has size (`32768` B) and mtime only (no content hash); SHM content hash `fd4c9fda...` matches only the later prior-L1/W3 record while mtime drifted (`19:02` -> `11:49:45` -> `17:07:53`), and W3R3 performed no new SSH probe. Local mtimes on the two superseded artifacts reflect the reverted in-place-marker episode while content matches independent pre-addendum witnesses.
6. **Additional informational disclosures:** `FROZEN-METHOD-DIVERGENCE` (local `frozen_method.py` `8543c87b...` != sealed remote `d5c5d0e1...`), `ATTEMPT-01-WITNESS-LIMIT` (`superseded_attempt_01/` preserved without pre-move hash manifest), `W3R3-COUNT-WORDING-CORRECTION` (`21` `payload_files` / `22` `final_package_hashes` across `23` regular files), and `PROVIDER-AND-EVIDENCE-INDEPENDENCE-LIMITS` (W3R3 shares Claude family with W1; prior W3 shares MiniMax family with initial L0).

---

## 7. Actual Commands and Checks Run

1. Recomputed all cited and package SHA-256 hashes:
```bash
shasum -a 256 \
  "/Users/srujansai/Desktop/ZEE/video_finder/next_stage/l1_review/NEXT_ROUND_L1_VERIFICATION_R1_ADDENDUM.json" \
  "/Users/srujansai/Desktop/ZEE/video_finder/next_stage/ZEE_B_PRE_CORRECTION_SUPERSESSION_SIDECAR_2026-12-17.json" \
  "/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/THEME_B_METRIC_CORRECTION_2026-12-15.json" \
  "/Users/srujansai/Desktop/ZEE/video_finder/next_stage/hosting_verification/eval_theme_b_180_remote.json" \
  "/Users/srujansai/Desktop/ZEE/video_finder/docs/THEME_B_RETURN_FINAL_draft_wip.md" \
  "/Users/srujansai/Desktop/ZEE/video_finder/next_stage/l1_review/NEXT_ROUND_L1_VERIFICATION.json" \
  "/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1_THEME_B_NEXT_STAGE_CONTRACT_RETURN_2026-12-17.md" \
  "/Users/srujansai/Desktop/ZEE/video_finder/next_stage/l1_review/r1_addendum_workers/FINAL_PACKAGE_FREEZE.json" \
  "/Users/srujansai/Desktop/ZEE/video_finder/next_stage/l1_review/r1_addendum_workers/w3r3/W3R3_INDEPENDENT_FINAL_VERDICT.json"
```
Observed exact matches: `0fc733a6...` (`NEXT_ROUND_L1_VERIFICATION_R1_ADDENDUM.json`), `716b703c...` (sidecar), `abe87d74...` (correction), `1a23b88d...` (remote eval), `94d1aa38...` (draft WIP), `c1724dad...` (old verification JSON), `5d5d925a...` (old L1 return), `854d6bd0...` (final freeze), `b46199b5...` (W3R3 JSON).

2. Verified `NEXT_ROUND_L1_VERIFICATION_R1_ADDENDUM.json` verdict field (`CLOSED_BY_INDEPENDENT_SUPERSESSION_SIDECAR`), `NEXT_ROUND_L1_VERIFICATION.json` (`ACCEPT_WITH_DISCLOSURES`, `24` checks, failing `['R1-01', 'R1-02']`), and exact rational metrics via `fractions.Fraction` over `accepted_ranks.json` (`k=5: ts_hit=11/14 (0.7857), ts_mrr=2/3 (0.6667), vid_hit=1 (1.0000), vid_mrr=33/35 (0.9429)`; `k=10: ts_hit=13/14 (0.9286), ts_mrr=101/147 (0.6871)`).

3. Ran frozen literal evaluator directly:
```bash
python3 /Users/srujansai/Desktop/ZEE/video_finder/next_stage/evaluator/literal_metrics.py /Users/srujansai/Desktop/ZEE/video_finder/next_stage/evaluator/accepted_ranks.json
```
Observed `video_level`: `hit_at_1=0.9285714285714286`, `hit_at_5=1.0`, `mrr_at_5=0.9428571428571428`; `timestamp_level`: `hit_at_1=0.5714285714285714`, `hit_at_5=0.7857142857142857`, `mrr_at_5=0.6666666666666667`, `hit_at_10=0.9285714285714286`, `mrr_at_10=0.6870748299319728`.

4. Verified dual-path byte identity and unchanged registry SHA-256:
```bash
cmp -s /Users/srujansai/Desktop/ZEE/video_finder/docs/THEME_B_RETURN_FINAL_draft_wip.md "/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/THEME_B_RETURN_2026-12-14.md" && echo "CMP_EXIT_0"
shasum -a 256 "/Users/srujansai/Desktop/VS R&D CP/04_dispatch/EXECUTION_EVIDENCE_REGISTRY.json"
```
Observed `CMP_EXIT_0` and `9dc0dcfc6a517a9d66499604cc8a426c9d6f69e51933bf03f4ba2b947551462b`.

5. Executed local `REV3_ACCEPTANCE_TESTS.json` (`AT-01`..`AT-07`) and verified `FINAL_PACKAGE_FREEZE.json` (`34/34` files, `0` mismatches) and W4 manifest/evidence maps (`21/21` `payload_files`, `15/15` `included_products`, `22/22` `final_package_hashes`).

---

## 8. Rev-3 source-backed package integration

Package root: `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/l1_review/r1_addendum_workers/w4_rev3_package/`  
Package state: **`PREPARATION_ONLY_BLOCKED`**; independent W3R3 package verdict **`PREPARATION_READY`**, which means the preparation artifacts are internally complete and verified, **not** that a Rev-3 run is ready.

| Package artifact | SHA-256 |
|---|---|
| `REV3_PACKAGE_MANIFEST.json` (18,780 B) | `1d49047738a481804e3a78084a08ad98d279561c6ca0f9f9ee7c1dcaa41defe7` |
| `REV3_SOURCE_INPUTS.json` | `bb1a72f53c324d53a7d3fe812d75caa1046af454729f1e75f6b41cbfc43e96d4` |
| `REV3_UNRESOLVED_GATES.json` | `0606dc9756c3b6eba0b9cad3c6d5ba07034ebb391ca8a06d8b254ccb17469e58` |
| `REV3_ACCEPTANCE_TESTS.json` | `d22e23c9a71093edf0f77e7afab6d1d487a3f451470666cb812d767b9b597423` |
| `REV3_NEXT_ACTIONS.json` | `67815298c88b862be987257eff2e1108d303fcc1d964814e45d2f0f30930a3a2` |
| `W4_REV3_PACKAGE_EVIDENCE.json` | `b7b07035438ec041dae37965263bf1def255766cfdd97519520de8b1032dfb49` |

The pre-registered future gate is carried forward without alteration: primary new-holdout timestamp literal MRR@5; minimum absolute improvement `0.0714285714`; no decrease in timestamp Hit@5, video Hit@5, or video MRR@5; exactly one frozen invocation with exit 0 and no retry; status `BLOCKED_UNTIL_REQUIRED_HASHES_AND_NEW_HOLDOUT_EXIST`.

### Source-readiness boundary

V4 and V5 contain the same seven consumed case IDs. V4 failed before retrieval; V5 was consumed once and remains sealed NO-GO. Neither may be reused. A future method phase requires:

- a genuinely new, non-overlapping holdout with `n>=14`, at least 7 dialogue-intent and 7 visual-intent cases, real audio/dialogue evidence where needed, and independent human adjudication;
- a train-only visual/dialogue/hybrid route-intent supplement over the approved 16-case split;
- manifest-only disjointness evidence, all seven freeze pins, a fresh hashable reranker, and verifier-only preflight before any one-shot run.

W2's nine remaining gates are: baseline regression **READY**; this R1 closeout **READY**; separate L2 registry/checkpoint re-pin **BLOCKED**; owner linkage/geography/adjudication/source decisions **OWNER_DECISION**; new holdout and route supplement **REQUIRES_NEW_DATA**; future H1/H2/H3 training and fresh reranker **BLOCKED**; seven-pin preflight **BLOCKED**; and one-shot evaluation **BLOCKED**.

### Next method and product actions

1. **Method — `A1-NEXT-METHOD`:** create and independently adjudicate the new route-labelled, non-overlapping holdout and train-only supplement before any H1/H2/H3 training, cross-validation, or evaluation. Done when sealed source/manifest hashes, provenance, disjointness, and every required freeze pin are independently verified.
2. **Product/demo — `A2-OFFLINE-PRODUCT-DEMO`:** assemble and verify a deterministic offline report over the sidecar, corrected names, accepted-14 ranks, and frozen evaluator. Done when the report and source hashes reproduce without network, live service, model, holdout-content, registry, external-send, or Second Brain action.

## 9. Registry remains a separate owner action

`EXECUTION_EVIDENCE_REGISTRY.json` remains SHA-256 **`9dc0dcfc6a517a9d66499604cc8a426c9d6f69e51933bf03f4ba2b947551462b`**, unchanged from the L1 pre-addendum baseline.

- Entry `ZEE-B-NEXT-COMPAT` still expects `79b9e3399b86f0b12f06956ca5e4d73c88e2d599ddf035a53bfc51b0b01e1f91` (355,597 B).
- Actual `NEXT_ROUND_COMPATIBILITY_CONTRACT.json` is `4f3234022837a47930e113954adc4fff6b8ceb954d1382701871b0a614b7ae3c` (362,556 B).
- The current full-registry reproduction is **41/44**, with mismatches `CP-RAW-MD`, `CP-RAW-REFINED`, and `ZEE-B-NEXT-COMPAT`. The last is the sole Theme-B mismatch.
- This current re-pin is **independent of future Rev-3 method readiness** and remains **unexecuted pending the separate L2-owner action**. No registry or checkpoint was mutated.

## 10. L1 independent verification result

The final L1 deterministic validator returned **14/14 PASS**:

- **34/34** frozen/preserved package files plus **6/6** protected dispatch sources — **40/40 byte sets, 0 mismatches**;
- **21/21** manifest `payload_files`, **15/15** `included_products`, and **22/22** evidence `final_package_hashes` matched current bytes;
- zero prospective consumed-private-holdout-access commands were found in Rev-3 gates, acceptance tests, or next actions;
- the historical `FROZEN_INPUTS` mismatch, inherited reproduction-command hazard, and exact **21/22** map counts were explicitly checked.

W3R3's `23/23` wording is therefore read only as an imprecise count of the 23 regular package files, not as the manifest map sizes. The L1 uses the exact **21/22** counts.

## 11. Boundary attestation and final disposition

For this R1 addendum and final verification: **zero V5/V4/frozen-method invocations; zero model/weights inference; zero reindex; zero service restart/mutation; zero 8100 probe; zero external sends; zero registry mutation/re-pin; no `rm`; no `git push`; no Second Brain activation; and no edits to the sidecar, correction, two superseded artifacts, original L1 return, or old verification JSON.** The final verifier used no new SSH or 8101/8100 probes. The earlier W4 consumed-holdout metadata parse is expressly disclosed in §6 and is not hidden by this attestation.

**Final disposition:** R1 is **CLOSED_BY_INDEPENDENT_SUPERSESSION_SIDECAR**. The original 22/24 return and both superseded artifacts are preserved byte-identically. Rev-3 preparation is packaged and independently accepted, but execution remains blocked on new source data, adjudication, freeze pins, and separate owner/L2 actions.

---

## 12. Output hashes

- **Companion machine verdict JSON:** `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/l1_review/NEXT_ROUND_L1_VERIFICATION_R1_ADDENDUM.json`
  - **SHA-256:** `0fc733a6033fc652cd2ed8fecc0e4cf640df72ac1b05838aadd343d022b11ef1`
- **Addendum payload bytes preceding `## 12. Output hashes`:**
  - **SHA-256:** `fe4b0eefa9ef3038f56d717187dc8dab21a3559232a2e6cc9ebb19540c96ce36`
- **Full addendum file SHA-256:** computed after write and reported in the completion receipt (avoids recursive self-reference inside this file).
