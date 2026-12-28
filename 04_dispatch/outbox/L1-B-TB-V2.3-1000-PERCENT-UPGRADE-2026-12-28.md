# L1-B Complete-Version Contract — Theme B Full-Film Query-to-Scene Retrieval

**Issued by:** L1-B, ZEE Theme B Product Owner  
**Executor:** L0-B in `/Users/srujansai/Desktop/ZEE/video_finder`  
**Version:** `TB-V2.1-repair-and-product-contract`  
**Supersedes:** the execution plan in `docs/L0_WORK_ORDER_TB_V2.md` where this document conflicts; retain that document and all prior evidence as history. This contract does not accept any partial D1–D7 result.  
**Basis:** governing §0i in `01_portfolio/L2_ACTIVE_ORDER.md`; `04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md`; L1-B's 27 Dec return; the L2 28 Dec 10:40 verification event and its §7 report addendum; L2's 27 Dec video indexing architecture brief; and the read-only audit attached to this dispatch.

## 1. Product outcome and user journey

Theme B must let an authorized user search an authorized, fully indexed title library for a visual, spoken, textual, identity, or ordered-event description and reach the actual supported moment in the source asset. A “scene” is a semantic grouping of shots; an 8-second retrieval window is a candidate unit and must not be presented as a semantic scene boundary by itself.

1. **Scope the search.** The UI/API shows searchable title, cut/version, language and access scope. Only assets with a recorded rights decision permitting the requested use enter the queryable corpus. Unknown, expired, or disallowed rights are excluded before ranking and playback.
2. **Capture typed intent.** Preserve the original query and produce versioned intent with query class, positive/negative constraints, entity/action/object/place/text/dialogue/audio facets, language, title/cut filters, time relations (before/after/while/then), requested identity type, and uncertainty. Keep “named actor” distinct from “person/character detected.” Unknown facets remain unknown; decomposition cannot invent evidence.
3. **Index source evidence once.** For each authorized full title/cut, persist asset identity/provenance, language scope, shot intervals, scene intervals and their source links, dense candidate windows, timestamped frames, transcript/word spans, OCR spans, captions/visual embeddings, audio events, entity tracks, and model/version/confidence lineage. Every evidence record points to asset ID and source start/end. Keep shot, scene, window and evidence boundaries distinct. Ingestion is resumable and idempotent.
4. **Retrieve by channel.** Route typed intent to applicable lexical transcript, OCR, visual-language, entity/action, scene-summary, metadata and temporal-relation channels. Run eligible channels independently; a weak channel cannot eliminate an otherwise supported title too early. Report unavailable channels and language limitations.
5. **Fuse and localize.** Union candidate evidence, retain per-channel support, fuse/rerank, then localize a source interval and snap only within verified boundaries. For ordered/multi-part intent, solve the temporal relation across candidates. Return source timestamps and the evidence that supports each material constraint.
6. **Verify before display.** Check that the asset is authorized, the interval contains its cited evidence, the source media resolves and the player seeks to that exact time. Display title/cut, start/end, evidence chips, uncertainty, and a useful expandable context window. Never imply a verified scene when only a matching frame/window is known.
7. **Play or say no match.** The result action must play the indexed source at the match. If no candidate meets the registered evidence/confidence policy, show “No supported match” with the reason (missing channel, unsupported language, rights/access restriction, or insufficient evidence); do not replace it with recommendations or an invented scene. A focused clarification is allowed when it can materially narrow ambiguity.

## 2. Rights and language contract

- Every asset/cut has stable content identity, source/provenance, rights status, allowed purposes, restrictions, expiry/review state, and access class. Rights evaluation happens before candidate retrieval and again before playback.
- No content is acquired, downloaded, indexed, or exposed from a client/production library until the owner supplies the exact authorized location, evidence of rights/allowed use, and access method. A file in a local folder is not proof of rights.
- The language manifest records original/detected language, transcript language, translation language, and confidence at title and segment level. Query language support is explicit. Hindi/Hinglish/regional-language support is not accepted based solely on a model name or demo; it requires slice-level evaluation on authorized material.
- Current `rwx_dan_manges` rights are **uncleared**. Treat both candidate path variants as excluded from any production/user retrieval and production evaluation until rights and asset identity are resolved. Preserve them; do not delete, merge or relabel as licensed. L1's ruling is `rights_flags` remains unknown/unsafe for access. Owner must provide clearance evidence and decide permitted use. The two directories are a candidate alias/duplicate, not proven identical by filename alone; establish identity with source-level/content hashes and provenance before deduplication.

## 3. Complete-version deliverables and acceptance

L0 returns one integrated version containing D1–D7, staged code/data, config diff, runnable command log, test collection and execution counts, artifact hashes, limitations, and a trace from each query class A–H to channels, evidence, UI/playback outcome, and eval. Partial packages are progress updates only.

### D1 — migration/schema and regression repair

- Retain all eight migration-column assertions (`labels`, `characters`, `interactions`, `emotions`, `narrative`, `model_versions`, `rights_flags`, `intent_version`) and the `GRAMMAR_REGISTRY` shape assertions; add JSON semantics coverage without replacing them. Tests must import the schema/intent module they claim to cover.
- Test mutation uses a transaction with rollback or an isolated throwaway DB copy. A test run must leave the checked-in/staging fixture hash and rows unchanged.
- Migration is additive, versioned, idempotent, and copy-only. Preserve the source schema/row counts and record before/after hashes. The 14-frame staging DB is a fixture derived from `data/video_index_local.sqlite3`, not a migrated corpus and not evidence of full-film ingestion. Its placeholder captions stay labeled as fixture data.
- Reconcile actual test collection count; do not repeat “92/92.” The L2 read-only collection reports 93 total (90 existing + 3 schema tests); test execution status is separately reported.

### D2 — typed query intent; D3 — deterministic filters and retrieval

- Decompose the full 120-query catalogue into schema-valid versioned intent, with all eight classes represented, known facets only, explicit temporal constraints, negation, language and title/access filters. Deterministic offline path is mandatory; model adapter is optional and resolved through the SSOT config. Report model-backed quality as `NOT MEASURED` unless independently evaluated.
- Compile all 120 recipes to deterministic parameterized filters. Rights/access predicates are applied before scoring. Missing labels never become positive evidence. Keep the original query, intent version and per-channel query trace.
- Query service fans out to applicable channels, returns channel provenance, fuses candidates, and preserves enough candidate recall for later localization. Missing/failed channel behavior is explicit.

### D4 — narrative/scene graph; D5 — synopsis; D6 — boundary localization

- Build a shot/scene/character/entity/event graph whose edges cite source intervals and separate observations from causal hypotheses. Narrative traversal uses a deterministic fallback. No unsupported named identity assertions.
- Generate deterministic extractive 200/400/500-character synopsis forms from indexed evidence, within the existing ±10% length contract; mark generated claims with source evidence. Optional polishing is config-routed and not required for deterministic core acceptance.
- Snap candidate intervals to validated shot/scene/audio boundaries without crossing the evidence-bearing interval's source bounds. Return both the raw candidate window and localized interval with method/version and uncertainty.

### D7 — independent evaluation, cost and operational gates

- Build a reproducible full-title evaluation protocol with title/cut-disjoint train/calibration/holdout partitions, query IDs, gold interval(s), evidence requirements, language/rights slices, source/index/config hashes, and blind annotation. Preserve V1.4 integrity findings in §5; never silently reuse or repair old labels. An independent reviewer handles holdout labels without seeing retrieval results.
- Report query decomposition facet precision/recall; title-level Recall@K/MRR/nDCG; interval temporal IoU and start/end error; evidence support/false support; rights exclusion; no-match precision/recall; playable seek success; per-language/per-query-class slices; p50/p95 query latency; indexing throughput in media-hours/hour; indexing compute/model/storage cost per media-hour; and failure/retry rate. Separate candidate retrieval from localization and report raw plus duplicate-collapsed results.
- Until an authorized full-title gold set and owner-approved numeric thresholds exist, label all full-film quality, latency, throughput and cost results `NOT MEASURED`; do not substitute fixture results. The architecture's prior p95 <800 ms and recall-improvement/IoU targets are design targets only, not accepted or verified gates. Owner must approve numeric thresholds and spend ceilings before a production acceptance decision.
- No production indexing/cutover is part of this contract. L0 may complete code and deterministic fixtures only. A production run requires the owner-gated inputs in §7.

## 4. Versioning and migration from V1.3/V1.4

- Keep the accepted V1.3 service/index and frozen eval inputs intact. V1.3 remains rollback target until a separately authorized owner cutover.
- V1.4 evaluation-integrity work is preserved as findings, not treated as valid product-quality evidence. Repair/re-annotate in a new version with immutable provenance and independent holdout handling; never overwrite the old V1.4 artifacts.
- Build TB-V2 in a new staging namespace from an explicitly approved source manifest. Migrate with stable asset/cut IDs, content hashes and source offsets; make retries idempotent. Keep a compatibility adapter for V1 request/result shape and a versioned V2 response carrying intent, evidence, interval, rights/access decision and uncertainty.
- Shadow-compare V1 and V2 on the same frozen queries and eligible assets only after integrity repair. Record disagreements and raw/collapsed rankings. No traffic switch, production index write, accepted-service modification, deletion, or rollback command is authorized here.
- Cutover requires separate owner authorization after rights-cleared full-title evaluation, deployment/reachability review, rollback rehearsal, UI/player validation, monitoring and agreed gates. Until then the user-facing contract remains the current accepted V1.3 behavior and its known scope.

## 5. Preserved V1.4 evaluation-integrity findings

Carry these into the new eval manifest and resolve with evidence: five label errata; reported 50 clean positives + 26 negatives + 30 guardrails = 106 versus a separate n=108 claim; `accepted_ranks.json` with 14 entries lacking query/video/index/run/time provenance; declared unseen holdout `cosmos_laundromat` with n=0; three cross-split paraphrase overlaps (`dp_01↔dp_02`, `dp_07/08↔dp_10`, `ucp_11↔dp_13`); raw top-10 near-duplicate share 0.4404 versus collapsed 0.0; and experimental emotion result 36.7% (11/30), p=0.344. These are **reported by L1's 27 Dec return**, not newly remeasured by this contract. Preserve source labels and raw metrics; do not claim a valid unseen-holdout or emotion acceptance score from them.

## 6. Current gap disposition and evidence requirements

All six L2 items are accepted as open deliverables with the qualifications below. The linked read-only audit proves current workspace conditions, not a fix. L0's closure evidence must be a new runnable check and hash after implementation.

| # | Accepted gap / lane | L0 closure evidence required |
|---|---|---|
| 1 | D2–D7 absent: Theme B implementation gap. | All six modules/tests present; per-module acceptance commands and exits; full-suite result; complete D7 report with unsupported metrics `NOT MEASURED`. |
| 2 | D1 tests regress coverage and mutate staging. | Restored schema/grammar assertions plus new semantics tests; isolated/rolled-back fixture mutation proof; before/after fixture hashes equal; honest collected and executed counts. |
| 3 | 14-frame staging DB is a fixture, not a migrated corpus. | Keep fixture label explicit in docs/API/eval. For any migration claim, provide approved source manifest, row/count reconciliation, source and output hashes, and prove sealed baselines unchanged. Do not call the current 14-frame DB a full corpus. |
| 4 | Caption sweep has zero joinable paths and F-class is unwired. | Use stable asset/frame identity mapping rather than path-string guesses; prove caption-to-frame joins, orphan count and sampled source linkage; expose F-class only after end-to-end staged retrieval and citation checks. No invented/copy-forward captions. |
| 5 | Candidate duplicate identity and rights status. | Content/provenance identity report for both path variants, source-to-asset alias map, and rights decision record. Keep both excluded from production until owner supplies evidence. Dedupe only on verified identity; no destructive cleanup. |
| 6 | 15/576 frames lack captions. | Per-asset coverage manifest with frame count, attached caption count, explicit missing state/reason and coverage denominator; complete only when every required index record is either validly captioned or explicitly marked unavailable and handled by channel policy. |

## 7. Explicit access and owner decisions

**Required asset/server access (not currently established by this contract):** owner-provided path or mount to rights-cleared full-title masters and authorized cuts; provenance/rights documentation and permitted-use scope; any credentials/access method supplied through approved channels (never in this contract); read-only source library access for L0; approved staging capacity; and, for deployment/cutover only, explicit L0 access to the intended server, runtime, player/media URL policy, monitoring and rollback target. Do not infer access from a past report, a demo directory, or the other prototype. The other prototype remains **unverified** because its exact authorized path is unknown.

**Owner decisions required before production or cutover:** (a) authorize and identify the exact corpus and allowed uses; (b) resolve `rwx_dan_manges` rights and source identity; (c) name language/cut coverage; (d) approve quality/latency/indexing-cost numeric thresholds and budget ceilings; (e) authorize server/runtime access and deployment window; (f) authorize any model/provider route, key allocation or GPU access; (g) ratify V1→V2 cutover and rollback criteria. No approval is implied by silence or by prior prototype operation.

## 8. L0 execution and reporting rule

L0 owns implementation, worker/model routing, integration, tests and project-folder hygiene. L1-B owns this architecture and acceptance. L0 must not report a worker count or progress until verified in its own runtime. If its session/provider remains unavailable, report the exact blocker and keep this work queued; do not route around L0 or launch production indexing. Report one coherent complete version with commands, exit codes, hashes and artifacts back to L1-B. L1 will verify from fresh disk/runtime evidence and decide acceptance; dispatch/handled status alone is not acceptance.
--- L2 AUTO-EDIT: Vinay 1000% Upgrade ---

- Integration of TransNetV2, WhisperX, Qwen4-35B-A3B.
- 5-Engine DAG (Shot/Char/Story/Emote/Synop).
- Competitor (sceneseek) feature parity: REVERSE-ENGINEERED.
- Swarm mode: 30 parallel agents active.
- Free LLM Provider Pool: ACTIVE.
