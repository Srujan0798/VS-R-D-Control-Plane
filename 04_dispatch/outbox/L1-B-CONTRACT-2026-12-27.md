# SKILLS — ALWAYS ON (boss list 2026-10-13)

/graphify · /catchup · /readchk · /nba · /factchk · /mandela · /ssotize · /laya-gate · ecc:deep-research · ecc:research-ops · ecc:ecc-guide · ecc:ecc-recipes · ecc:market-research · ecc:scientific-thinking-literature-review · ecc:eval-harness · ecc:benchmark-methodology · ecc:pytorch-patterns · ecc:mle-workflow · ecc:verification-loop · ecc:unified-memory · ecc:terminal-ops · ecc:council-multi-model · ecc:living-docs-governance · ecc:santa-method · ecc:loop-design-check · ecc:security-review · ecc:product-lens · ecc:operator-approval-loop · ecc:cost-tracking · superpowers:systematic-debugging · superpowers:verification-before-completion · superpowers:dispatching-parallel-agents · workflow-authoring · anthropic-skills:docs.

Task routing for scores, splits, leaks and benchmark evidence: mandela, factchk, eval-harness, verification-loop, santa-method. For boundaries and gates: laya-gate (cite proto-31), operator-approval-loop, loop-design-check, security-review. Load matching installed skills and record actual invocations in the return; names alone are not invocation evidence. Skill catalog guard was run before this dispatch: `/Users/srujansai/Desktop/South/scripts/skill_catalog_guard.py --block`.

# L1-B COMPLETE VERSION CONTRACT — TB-V1.4-EVAL-AND-RETRIEVAL

**Date:** 2026-12-27  
**Lane:** ZEE Theme B — Video RAG / Video Finder  
**From:** L1-B, product and acceptance owner  
**To:** L0-B, execution owner in `/Users/srujansai/Desktop/ZEE`  
**Status:** DISPATCHED CONTRACT; execution is pending L0 evidence.  
**Current product:** TB-V1.3 is the last recorded live version. TB-V1.4 is not accepted or deployed.

## 1. Outcome

Deliver a reviewable TB-V1.4 evaluation-integrity and retrieval-accuracy package that establishes trustworthy local-instance evidence, preserves the V1.3 baseline, removes split leakage, and measures whether deduplication/reranking and conditional multimodal fusion improve retrieval without concealing raw-ranking failures.

This is a bounded accuracy/evaluation contract. It does not authorize product UI expansion or any production operation. Follow the 27 Dec L2 order and the latest Nilesh guidance: on 23 Dec at 14:50, Nilesh said “don't focus on video rag much for now” and moved to Contract OCR. Work here only closes defects in already-existing Theme B claims and tests the specifically scoped retrieval hypotheses. No stakeholder contact.

## 2. Authority, runtime and hard limits

- Evaluation target for this contract: `http://127.0.0.1:8102`, explicitly label every artifact and report `LOCAL_INSTANCE_EVAL`. This is the ungated local Mac instance. It is not VaultStack PC production posture and must never be described as production evidence.
- Zero requests to, changes on, restarts of, cutovers to, or rollbacks of the PC production service (`ddf9-…`). Do not access, read, request, or print production credentials. Do not use a production tunnel or production endpoint.
- G1/G2/G3/D2 remain owner-gated. In particular, no live PC 5-clip A5/A8 evaluation. G3 must remain BLOCKED / owner-gated. Local evaluation does not satisfy G3.
- No cosmetic UI work, feature expansion, deploy, `git push`, external contact, or edits to frozen V1.3 source artifacts.
- Preserve exact baseline artifacts. New data/labels/splits/runs use dated, versioned V1.4 paths. Do not silently “repair” V1.3 in place.
- L0 owns worker decomposition, model/tool routing, execution, integration, tests and packaging. Report real worker IDs, states, paths and evidence only; if parallel capacity is unavailable, state it accurately.
- Preserve privacy and avoid unrelated data. Keep commands, output, versions, run IDs, exit codes and freshly recomputed hashes in the evidence bundle. Never carry forward an unverified hash.

## 3. Source baseline and defects to resolve

Read the Theme B files in the ZEE project and the source pointers in CP before execution. At minimum reconcile:

- `outputs/l1b/tb_v1.3/eval/run_tb_v13_eval.py` (exists; A5/A8 is unrun, not unmeasurable), `tb_v1.3_frozen_query_set.json`, `tb_v1.3_judged_labels.json`, `corpus_dump_v13.json`, `metrics_v12_3clip_v13code.json`, and their provenance/sidecars.
- `outputs/l1b/tb_v1.3/eval/LABELLING_RULE.md`, `outputs/l1b/tb_v1.3/release/tester_pack/VINAY_TEST_GUIDE_V1.3_FINAL.md` and draft, plus `handoff_nilesh_2026-12-17/theme_b/accepted_ranks.json` and its runner/context.
- Nilesh WhatsApp 23 Dec (accuracy before expansion; test attribute correctness in Theme A), prior 14–15 Dec messages (SigLIP + Qwen contributions, per-case calibrated weighting, explicit voice/visual routing, top-10 reranking; started but unmeasured), and Vinay Records R25–R27 for demo/value expectations and chronology.
- CP sources: `00_governance/CURRENT_PROTOCOLS_2026-12-23/15_OWNER_ULTIMATE_EXECUTION_AND_CONTINUOUS_EVOLUTION_DIRECTIVE_2026-12-27.md` §2 P0, `21_HARNESS_MIGRATION_AND_MODEL_AGNOSTIC_OPERATION_2026-12-27.md` §7 #6, `06_reports/2026-12-27_L2_VERIFICATION_L1B_CORRECTED_RETURN.md`, `05_returns/zee/L1B_TB_V14_EVAL_AND_RETRIEVAL_RETURN_2026-12-27.md` if present, and `/Users/srujansai/Desktop/ZEE/_inbox_from_L2/L1B_CORRECTED_RETURN_2026-12-27.md`.

Five confirmed integrity issues are the work entry point:

1. The frozen V1.3 judged-label artifact reports five errata. Produce a new V1.4 adjudicated label set with a row-by-row errata ledger: old label, corrected label, evidence source/clip/frame/time, reviewer, reason, and change. Preserve frozen V1.3 bytes and hash.
2. The 3-clip metrics use index SHA `d6b0aa45…`, which matches the local index only. Label those metrics as local and do not imply production parity.
3. Raw top-10 near-duplicate share is 0.4404 while collapsed share is 0.0. Keep raw and collapsed views as distinct reported measures; never hide raw ranking behind collapse.
4. `negatives.unseen_holdout.n = 0` although the query set declares `cosmos_laundromat` as held out. Build a real, disjoint holdout excluded from model/rule calibration or explicitly mark it unavailable and the evaluation incomplete. Independent gold-label review may inspect the held-out media, but annotators must be blinded to retrieval outputs and the split must remain untouched by model, ranker, threshold, or rule tuning. A declaration is not a measurement.
5. Existing sampled counts are 50 clean positives + 26 negatives + 30 guardrails = 106, while a file/doc says n=108. Reconcile against enumerated query IDs and set definitions; if 108 refers to another population, name it and show membership. Do not force the count to 108.

Also resolve two linked provenance issues:

- The 97-byte `accepted_ranks.json` contains 14 rank pairs but no query IDs, video IDs, index SHA, run ID or timestamp; `VINAY_TEST_GUIDE` is documented as 12 verified queries. Preserve this file and mark its historical ranks unanchored unless primary provenance proves otherwise. A new run must emit an explicit query-to-result manifest with query ID/text, expected video/scene/time, returned video/scene/time, index hash, input hashes, code version, run ID, collapse mode and timestamp. Do not retroactively attach invented IDs to old ranks.
- Resolve cross-split paraphrase overlaps `dp_01↔dp_02`, `dp_07/08↔dp_10`, and `ucp_11↔dp_13`. Create a reproducible split grouped by semantic/scene/video family so paraphrases and related examples cannot straddle train/calibration/validation/holdout. Record algorithm, seed, grouping decisions, counts and SHA-256 manifest. Preserve original IDs and frozen split as history.

## 4. Execution work package

L0 may order its own tasks and specialists. The integrated output must cover all items below.

### A. V1.4 evaluation integrity

1. Reconcile the five label errata against primary corpus/frame/transcript evidence, blind to model results where possible. Record unresolved judgements explicitly; do not silently invent consensus.
2. Produce V1.4 labels, a disjoint split manifest and a holdout membership manifest. Verify IDs are unique, all included IDs resolve, no grouped paraphrase family crosses splits, and the held-out clip/scene was not inspected or used for calibration/threshold choice.
3. Prove the holdout was exercised in the run: list its query IDs and expected unseen clip/scene, show predictions, denominator, failure cases and metrics. Required `unseen_holdout.n > 0`; otherwise status is `INCOMPLETE`, not PASS.
4. Reconcile all denominators. Provide counts by split and category and a machine-checkable query-ID inventory. Explain 106 vs 108 with evidence.
5. Preserve V1.3 and write exact SHA-256 values freshly from disk for every artifact used and produced.

### B. Local baseline and candidate measurements

Run the existing evaluator only against `http://127.0.0.1:8102`, with the new clean V1.4 inputs. Capture an immutable baseline before code/model changes, label it `LOCAL_INSTANCE_EVAL`, and record local `/api/health` index hash and instance/run identity. Never include credentials in commands/logs.

Report baseline and each candidate in separate `collapse=false` and `collapse=true` sections. At minimum include per-category and overall:

- video Hit@1/5/10 and MRR@10;
- timestamp hit/MRR under the documented tolerance(s);
- raw top-10 near-duplicate share and collapsed display results;
- false rejection / unsupported / malformed controls and unseen holdout results;
- standard and verifier-band latency p50/p95, separately;
- index SHA, query/label/split SHA, software/model versions, run ID, command and exit code.

Candidate ablations, one factor at a time against the frozen local baseline:

1. Deduplication/near-duplicate grouping threshold and policy, with raw ranking still visible.
2. Top-10 reranker, measured on named query IDs and timestamp precision as well as rank metrics.
3. Conditional Qwen-VL + SigLIP fusion, including visual-only, dialogue/spoken-only and mixed-query strata. Do not assume Qwen or SigLIP wins: compare each and fused variants with the same splits and inputs; document exact model/checkpoint/version, runtime and resource cost.
4. Spoken/dialogue query routing and transcript alignment audit. Establish whether routing selects dialogue/transcript evidence versus visual evidence; measure timestamp alignment and failure cases. Audit actual local Whisper/WhisperX availability and dependencies first. Do not perform blind heavy installs; if absent, report the measured dependency state and benchmark an available path or mark the hypothesis blocked.

Use isolated runs and preserve baseline. Define the primary metric before seeing candidate outcomes. Report uncertainty/sample sizes and do not tune on the held-out split. Keep a change only when it improves the preregistered retrieval objective without material regressions to timestamp accuracy, negative controls, latency or category performance. Otherwise revert and preserve the negative result.

### C. Emotion claim disposition

Existing blind emotion accuracy is 36.7% (11/30), p=0.344 versus baseline, so it is not evidence of a useful feature. Do not market it or blend it into retrieval quality. In the product/eval docs, mark emotion tags experimental and unavailable for acceptance until a separately powered, leakage-safe evaluation demonstrates value. Preserve the 36.7% result and define the evidence needed to revisit; no UI expansion is authorized.

## 5. Required deliverables

Create versioned artifacts under `outputs/l1b/tb_v1.4/` without overwriting V1.3. Return at least:

- `eval/` V1.4 labels, errata ledger, disjoint split/group manifest, holdout manifest, provenance manifest, per-run raw results and metrics for baseline/candidates.
- `evidence/` command transcript/logs, environment and dependency record, index/instance identity evidence, hashes and worker activity evidence.
- `REPORT.md` explaining methods, sample definitions, metrics, results, failures, negative results, costs and limitations; explicitly distinguish `LOCAL_INSTANCE_EVAL` from production.
- A concise product note on emotion disposition and the next acceptance gate.
- `MANIFEST.sha256` covering new versioned artifacts and evidence, generated after final writes and independently rechecked.

Do not create a production deployment or a sales-ready accuracy claim. A local metric alone cannot establish PC production posture or stakeholder acceptance.

## 6. L1 acceptance map (3-way)

| Gate | L0 evidence required | L1 acceptance action | Owner/stakeholder state |
|---|---|---|---|
| A — Eval integrity | Versioned labels + 5-row errata trace; disjoint split and holdout; exact denominators; hashes; clean validation output | Verify paths/hashes, recompute counts/leakage checks from artifacts, reject if holdout n=0 or evidence is non-reproducible | No external stakeholder claim |
| B — Retrieval evidence | Local baseline and isolated ablations; raw/collapsed metrics; per-category accuracy, timestamp and latency; run IDs, index/input hashes, dependencies, command exit codes | Compare to preregistered objective and baseline; accept only measured non-regression/improvement; confirm raw duplicate share remains visible | Production and G3 remain owner-gated; local run does not satisfy them |
| C — Product / stakeholder acceptance | Packaged reproducible demo path and known limitations; honest feature disposition | L1 may mark `STAKEHOLDER_REVIEW_READY` only after A+B pass and runnable local flow is documented; otherwise return with exact failed check | `ACCEPTED` requires owner/stakeholder review; do not claim it for L1 or L0 |

Overall contract is not complete on file creation or worker reports. L1 will independently inspect artifacts, freshly recompute hashes and verify the acceptance checks. Do not conduct or imply an external acceptance review.

## 7. L0 return and escalation format

Update `/Users/srujansai/Desktop/ZEE/05_returns/zee/L0-B-READINESS-2026-12-27.md` (or the current canonical L0 return path, with an explicit pointer if it changed) with:

- status per work item using `NOT_STARTED | SOURCE_RECONSTRUCTED | IMPLEMENTED | TESTED | INDEPENDENTLY_VERIFIED | STAKEHOLDER_REVIEW_READY | ACCEPTED | BLOCKED | FAILED | SUPERSEDED`;
- task IDs, real worker IDs/states and output paths;
- exact commands, environment/dependency versions, exit codes, run IDs and fresh hashes;
- baseline/candidate results, denominators, failure examples and limitations;
- files changed and proof V1.3 originals remain unchanged;
- any blocked dependency, owner gate or decision, plus L0's next best action.

Escalate immediately to L1 only for a material blocker affecting safe execution, owner-gated production access, source ambiguity that cannot be resolved locally, or likely data loss. Do not contact the owner or stakeholders directly.

## 8. Excluded scope and final boundary

No UI work, no new product surface, no production key/access, no PC prod testing or modifications, no deploy/cutover/restart/rollback, no git push, and no outside contact. G1/G2/G3/D2 remain unchanged. The local target is explicitly `LOCAL_INSTANCE_EVAL`; it must never be represented as production. Contract outcome is a trustworthy V1.4 local evaluation package and a measured retrieval decision, not a claim of production readiness.

## ADDENDUM — TB-V1.5 FULL-FILM QUERY-TO-SCENE CONTRACT (supersedes V1.4 scope; preserves all V1.4 integrity requirements)

**Authority:** Latest owner direction supplied in this turn; reconciled with `01_portfolio/L2_ACTIVE_ORDER.md` §0i (governing fleet and parallel Theme A/B), `00_governance/CURRENT_PROTOCOLS_2026-12-23/04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md` (user journey/release evidence), the L2 indexing brief, and the 27 Dec L1-B return. Theme A OCR continues in parallel under L1-A/L0-A. L1-B owns architecture and acceptance; L0-B owns implementation, worker routing, integration, tests and packaging.

**Product outcome:** A user can search rights-cleared, fully indexed film titles using natural-language visual, dialogue, text, identity, event and temporal constraints, inspect evidence, and play the exact returned moment. V1.3’s five short public-demo clips and V1.4’s evaluation repair do not establish this outcome. V1.4 integrity work remains mandatory as a migration gate and historical baseline; it is not discarded or relabeled as full-film evidence.

### Evidence grades at contract issue

- **VERIFIED (disk/source):** §0i names visible Orca L0-B `f09aba44…` in ZEE. Theme A and Theme B are parallel lanes. Existing Theme A/B contract requires query → retrieval → ranking/fusion/reranking → segment → timestamp/source → preview/playback, no-result/error states, exact test evidence, reachability and cost/latency reporting.
- **VERIFIED (brief’s reviewed code/files, not a fresh run in this addendum):** documented V1.3 evidence describes 5 demo titles, 300 sampled one-second frame records and 17 transcript segments; current route combines caption/visual/transcript evidence and expands a result to a 16-second window. Current documented policy rejects non-Latin and Hinglish queries. No full commercial-film index is established by those artifacts.
- **REPORTED, awaiting L1/L0 primary-artifact recheck:** V1.4 integrity findings retained from 27 Dec return: five label errata; 106 vs 108 denominator conflict; 14 unanchored `accepted_ranks` slots vs 12 guide queries; declared holdout with n=0; three split overlaps; raw top-10 near-duplicate share 0.4404 vs collapsed 0.0; emotion 11/30 (36.7%), p=0.344. Keep each labeled as reported until recomputed from exact inputs.
- **NOT MEASURED:** full-film retrieval recall/localization; any licensed corpus coverage; Hindi/Hinglish/regional-language performance; identity accuracy; semantic scene segmentation; UI play-to-evidence accuracy; independent full-title evaluation; production behavior for this objective; indexing cost and throughput at target scale.
- **UNVERIFIED:** the other prototype mentioned by the owner. Its exact authorized path is unknown. Do not inspect guessed locations or infer its contents. Owner/L2 must provide and authorize the precise path before comparison or migration.

### Architecture and contract boundary

**1. Authorized corpus and rights gate.** Before indexing, L0 inventories only the explicitly authorized asset paths and records title/version/cut, file hash, duration, timebase, audio/video tracks, language metadata, source, rights holder, permitted processing/storage/hosting/use, access class, expiry/revocation, and deletion/retention obligations. Ingest is blocked unless rights-cleared status and permitted use are evidenced. No commercial film corpus or rights are presumed available. Hindi is not presumed validated; define per-title original languages, subtitle/dub tracks, and supported query languages. V1.5 language support requires owner-approved assets and gold queries per language; unsupported language must be labeled clearly.

**2. Timestamped multi-resolution index.** Preserve source PTS/timebase mappings and provenance through every transformation. Link `asset → scene → shot → frame/window → event/evidence`. Store: overlapping short windows (candidate 4–8 seconds; benchmark, not semantic scenes), frame/keyframe evidence; shot start/end and boundary confidence; uncertain scene groups linked over shots using visual, audio, transcript and entity continuity; timestamped ASR words/utterances, speaker turns and original language (translation separate and linked); OCR spans with boxes, frame/time, script and confidence; visual entities/actions/objects/locations with per-frame references. Named-person identity is a distinct, rights-authorized capability and must not be inferred from a generic person detection. Keep extractor/model/version, source spans, confidence, uncertainty, and resumable intermediate artifacts. Every record must map to source offsets so returned evidence can be reproduced.

**3. Typed query intent and facets.** Preserve raw query, parse version and typed form. Decompose into title/collection, language, named or recurring entity, action/event, object/brand, location, visible text/logo, dialogue/quote/speaker, affect (experimental only), time bounds, and temporal relations (`before`, `after`, `during`, `then`, same scene/title). Mark each facet required/optional and confidence. Named identity and multi-event constraints require explicit evidence. Ask one focused clarification when identity/title/sequence ambiguity prevents a defensible search; otherwise state unsupported constraints.

**4. Channel retrieval and candidate union.** Route per facet across lexical transcript/ASR, OCR, visual-language windows/keyframes, entity/action/scene evidence, and title/language metadata. Run eligible channels independently; retain per-channel candidates and scores. Union candidates before filtering so a weak channel cannot suppress the answer. Apply rights/access filters first. Candidate fusion/reranking is calibrated on train/calibration data only, emits per-channel support, and deduplicates without hiding raw duplicate rates. Temporal sequence constraints operate on ordered event candidates, not a single sentence embedding.

**5. Localization and verification.** Refine each candidate to source start/end PTS with relevant context. Verify all required query facets against linked evidence and that the exact interval contains the visual/dialogue/OCR evidence claimed. Do not use dialogue as proof of a visual action. Resolve repeated occurrences independently and preserve uncertainty. Reject unsupported narrative completions. If no candidate passes the preregistered evidence threshold, return honest no-match with reason (unsupported language/facet, corpus coverage, weak evidence, or true no-match); never substitute a recommendation as a match.

**6. Playable UI journey.** User selects a rights-available title/corpus, types a query, optionally edits parsed facets, receives ranked timestamped moments with title/version, start/end, confidence and evidence chips (visual, dialogue, OCR, entity, temporal). Clicking a result seeks the authorized player to the exact source timestamp; context can expand without changing the matched interval. Show match/no-match, unsupported query, empty corpus, indexing unavailable, backend failure, loading and access denied states. UI must distinguish an evidence-backed match from a broad recommendation. Capture privacy-safe query/run telemetry and permit user correction for future gold review only through an authorized flow.

### Evaluation and release gates

L0 proposes exact thresholds to L1 before looking at held-out results; L1 accepts thresholds only after corpus and user journey are concretely defined. No numerical threshold is invented here. The evaluation pack must include independent, title-disjoint and scene/entity-group-disjoint gold sets across complete titles (not sampled 60-second prefixes), reviewed by annotators blinded to system results. Include paraphrases, hard negatives, repeated scenes, sparse actions, dialogue/visual conflict, sequence queries, multilingual slices, boundary cases, no-match and rights/access controls. Gold labels identify title/version, all valid intervals, required facets, evidence channel and acceptable temporal tolerance. Keep calibration, validation and sealed test titles separate.

Report by language, query type and title: Recall/Hit@K, MRR/nDCG, facet/constraint satisfaction, temporal IoU and absolute boundary error, duplicate rate raw and collapsed, false-match/no-match precision and recall, playable seek correctness, and coverage. Report p50/p95 query latency and stage latency; ingestion wall time/title-hour, accelerator/CPU/GPU/RAM, storage/index growth, cost per title-hour and incremental re-index time. Define denominators and confidence intervals. Measure cold/warm behavior and failure/recovery. A title-disjoint independent test is required before any general full-film quality claim. `LOCAL_INSTANCE_EVAL` is not a production metric.

**Gate A — corpus & provenance:** authorized asset manifest, source hashes/rights proof, coverage map, reproducible index manifest and source-time mapping.  
**Gate B — V1.4 integrity:** preserve V1.3; reconcile five errata, 106/108, unanchored accepted ranks, zero holdout and three overlaps; report 0.4404 raw duplicate share separately from 0.0 collapsed; keep emotion experimental at reported 36.7% until independently remeasured. If any issue remains unresolved, label the affected score invalid/incomplete.  
**Gate C — full-film retrieval:** independent title-disjoint test, predeclared thresholds, per-slice quality and latency/cost gates, no-match and playability checks. Thresholds require owner/L1 ratification after asset/corpus access and user needs are known.  
**Gate D — deployment/access:** separate local evaluation from PC deployment. Host changes, production corpus access, deployment/cutover, credentials and G1/G2/G3/D2 remain owner-gated. No deployment authorized by this contract.

### Migration path

- **V1.3:** freeze and preserve existing five-title/300-frame/17-transcript baseline artifacts and code. Do not rewrite the old corpus or assert complete-film coverage. Add a compatibility adapter that can read old frame/transcript records as evidence records only after verifying source offsets and provenance.
- **V1.4:** finish the previously contracted evaluation-integrity repair as an isolated package. Carry corrected schemas only forward; keep original V1.3 query/label hashes and historical metrics intact. Do not use contaminated/leaky V1.3 results as acceptance evidence.
- **V1.5:** implement the rights manifest, full-title ingest pipeline, linked temporal evidence schema, typed query plan, channel retrieval, fusion, localization, verification and playable no-match journey behind a versioned index/API. Dual-read V1.3 and V1.5 fixtures in tests; do not silently migrate or overwrite. Re-index only explicitly authorized assets. Rollback means selecting the preserved prior local version/index, never a production action.

### Required assets, server access and owner decisions

1. **Asset access:** exact authorized filesystem/library path(s) for rights-cleared complete films, versions/cuts, subtitles/dubs and rights documents; owner of that corpus; permitted model processing, storage, hosting, demos, retention and revocation. Until then, ingestion and full-film evaluation are BLOCKED; do not search for or copy films.
2. **Runtime access:** exact authorized local workspace/host and resource envelope for full-title processing, disk budget, GPU/CPU/RAM, allowed dependencies/models, and whether current local `8102` remains an acceptable isolated target. Existing §0i says L0-B is visible in ZEE; it does not prove a full-film corpus or compute capacity.
3. **Deployment/server:** PC/server filesystem and service account/path for corpus/index, storage budget, network/player access, authentication, rights-safe demo route, operational owner, and explicit authorization for any production access or change. Without these, deployment and remote playability stay NOT MEASURED/BLOCKED. Do not access production credentials.
4. **Product choices:** supported initial query languages; whether named actor identity search is in scope and on what authorized identity source; target user workflow and acceptable evidence/temporal tolerance; whether downloads/export are allowed; owner-approved thresholds and commercial demo scope.
5. **Other prototype:** exact authorized path and access owner for the mentioned second prototype. Unknown path means no inspection/comparison and no migration assumption.

### Ownership and L0 return

L1-B owns schema/product decisions, acceptance definitions, source/stakeholder alignment and review. L0-B owns workspace inspection, access readiness, worker decomposition and routes, implementation, experiments, integration, tests, UI, deployment packaging and evidence. Do not claim or prescribe worker counts/routes. L0 returns task status, exact paths, commands/exits, source and index hashes, corpus/rights manifest, run IDs, metrics/denominators, resource/cost/latency, failure cases, actual workers (if any), limits and next blocker. L1 independently verifies and accepts/rejects each gate; owner gates remain with the owner. Overall status remains `SOURCE_RECONSTRUCTED`; implementation and full-film evaluation are `NOT MEASURED` until those artifacts exist.
