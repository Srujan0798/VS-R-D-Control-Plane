# VINAY VAULT — OWNER ULTIMATE EXECUTION + CONTINUOUS EVOLUTION DIRECTIVE

**Revision:** 2026-12-27 | **Authority:** Owner's latest directive + source-backed prior decisions  
**Purpose:** Supersede fragmented, repetitive, plan-only instructions with one enforceable execution contract. Preserve earlier protocols and raw sources as history; this file is the current operational override where it is more recent or explicit.

## 0. OWNER'S ACTUAL COMPLAINT — MUST NOT BE SUMMARIZED AWAY

The owner reports that agents repeatedly skip the hard work, revisit already-settled decisions, underuse Hack7 and its wider skill/plugin ecosystem, fail to evolve the control plane/memory/harness, and produce protocols or status prose instead of tested products. He expects the entire source corpus—raw owner concerns, refined records, calls, transcripts, stakeholder chats, MDs, ZIPs, code, reviews, datasets, and prior decisions—to be read and operationally used. His expectation is not “install 30 skills”; it is to continuously research, test, integrate, measure, and evolve the full operating system for agent execution while actual product work proceeds in parallel.

**Failure mode to eliminate:** L1/L0/worker reports that a task was “considered,” “planned,” “researched,” “delegated,” or “improved” without a changed artifact, reproducible run, test evidence, and acceptance status.

## 1. SOURCE TRUTH, CONTINUITY, AND DECISION RECONSTRUCTION

L2 must maintain a versioned source/decision graph across:
- Owner raw inputs (`raw.md`, alternates, backups, refined indexes, latest appended concerns).
- Vinay and Nilesh WhatsApp exports, group messages, call audio, full transcripts and refined call indexes.
- All four current project MDs/protocols and prior versioned protocol packages.
- Stakeholder-supplied ZIPs, PDFs, datasets, repos, scripts, model reviews, benchmark reports, screenshots and outputs.
- Project-specific raw/refined records, decision ledger, requirements, code commits, test results, open blockers and owner acceptance.

Rules:
1. Preserve originals, hashes, source IDs, dates, authorship, and provenance. Never silently overwrite or discard an earlier decision.
2. Distinguish owner words, stakeholder words, agent-generated material, inferred interpretation, and verified engineering facts.
3. Resolve conflicts chronologically and by authority: explicit latest owner directive > latest stakeholder requirement within their scope > earlier approved decision > agent inference.
4. Every requirement maps to source, project lane, acceptance test, owner, artifact, status, and downstream stakeholder value.
5. Missing files, unavailable transcripts, uncertain names/model identifiers, or partial source coverage are registered as gaps—not filled by invention.
6. Every new session/model/L1 receives the current concise decision graph plus pointers to full primary sources. Summaries are navigational aids, never substitutes for source reads on critical requirements.
7. L1s must independently read relevant full source corpus for their project and challenge L2 summaries against originals. L0s then read the relevant source-backed contract and project files in their workspace.

## 2. THREE ACTIVE PRODUCT LANES — KEEP THEM DISTINCT

### P0 — ZEE Theme B: Video RAG / Video Finder

**Priority:** first product delivery, unless owner changes it.  
**Outcome:** a demonstrable video retrieval workflow that answers real visual, dialogue/audio, semantic, scene, and time-based queries with correct clips, useful timestamps, measurable latency, and a usable hosted/live demo. Build from the current repo and actual stakeholder requirements—not a generic “video AI” wishlist.

Required execution:
- Inventory and run the current code, indexes, data, models, UI/API, GPU/runtime, metrics, hosted state, and known failure reports. Preserve the baseline and identify the actual current blockers.
- Reconstruct query types, expected response schema, source/timestamp traceability, media constraints, demo workflow and acceptance criteria from Vinay/Nilesh calls, chats, group messages, ZIPs, and examples.
- Evaluate retrieval accuracy, timestamp precision, latency, recall/top-k, transcript alignment, visual/audio query routing, reranking, and user review separately. No blended score that hides a weak dimension.
- Nilesh's prior source-backed concerns: Qwen-VL vs SigLIP contribution should be measured and fused conditionally; visual and spoken query routing must be explicit; evaluate top-10 reranking; accuracy precedes feature/UI expansion. Verify prior ports/hosting live before claiming them.
- Vinay's acceptance: demo on his own system where requested; measured retrieval speed; source-backed result; owner can explain architecture, method, code changes, failures, and next improvements; notify him only with a truthful concise update and posted artifact.

**New group-message research track (candidates, not mandatory blind installs):**
- Shot boundaries: TransNetV2 vs PySceneDetect, measured on our footage and scene types.
- Speech: WhisperX word timestamps/speaker labels; test Hindi and relevant regional audio before relying on it.
- Scene reasoning: verify the exact model/release/name/licence/VRAM claim for the proposed Qwen MoE model before use; test semantic scene ranking, emotion/stakes/spoiler tags only if they help the product contract.
- Timeline: OpenTimelineIO adapters/export if editor-facing timeline handoff is an actual use case.
- Trailer research: VideoAgent, FunClip, Trailer-Generation-Framework as references; audit dependency/key requirements, privacy, reproducibility, and repo-specific limitations before integration.
- Screener protection: VideoSeal and FFmpeg burn-in as a separate security capability; test robustness to re-encoding/screen capture and report limitations. Do not conflate watermarking with retrieval.
- For every candidate: source/repo/version/license, architecture fit, dependencies, local/cloud data exposure, GPU/VRAM/RAM, runtime, quality metrics, reproducibility, integration cost, security, and rollback. Run a small benchmark before adoption.

### P1 — ZEE Theme A: Contract OCR / Attribute Extraction

**Priority:** second product delivery; work in parallel with Video RAG.  
**Outcome:** upload a contract and return a structured attribute/value/status table with exact source evidence and PDF provenance so a human can verify each value quickly.

For each field, produce: document ID/hash/version, attribute ID/name, status (`PRESENT`, `NOT_PRESENT`, `OPEN`, `UNCERTAIN`, `EXTRACTION_ERROR`, `VALIDATION_ERROR`), supported value, exact quote, page, bounding box/source span, coordinate convention, extraction route/model/version, confidence, validation explanation, collision checks, and reviewer status.

Method and QA:
- Keep direct-text PDF extraction/layout geometry separate from scanned-document OCR route.
- Direct PDFs: text/layout extraction and geometry-preserving field logic; evidence span must map to the original PDF.
- Scans: OCR word/line boxes, layout/label-value association, model reasoning grounded in exact quoted evidence; reject geometry/evidence collisions.
- Missing attributes are legitimate. Do not fabricate values or label failed/incomplete search as `NOT_PRESENT`; uncertain search becomes `OPEN`/`UNCERTAIN`.
- Accuracy first; avoid regex-only, ungrounded RAG answers, or cosmetic UI expansion before the extraction/provenance gates.
- Test the actual supplied dataset, including genuinely missing fields and hard/failing samples. Freeze reviewed gold labels and split data to avoid leakage.
- Report per-field exact match, precision/recall/F1, `NOT_PRESENT` precision, uncertainty calibration, provenance correctness, document-level completion, runtime and latency. Separate coverage from accuracy.
- Deliver a reviewable table/CSV/JSON and PDF source trace; verify that clicking/opening evidence reaches the right page and region.
- Study Vinay's shared contract-verification tool and group/call requirements; record what was learned and what was actually integrated.

### P2 — MED-RX-05: Exactly Five Prescription Images

**This is a distinct medical lane—not ZEE Contract OCR.** Scope is five authorized originals RX-01 through RX-05. It has two independent mandatory tracks:

**Track A — OCR/HTR:** faithfully transcribe the handwritten prescription. Preserve medicine, strength, dose, units, frequency, route, duration, quantity, instructions, symbols, layout and uncertainty. Never guess unreadable clinical content. Generate five paired current text files, one per original, and verify identity/pairing.

**Track B — natural localized PII erasure:** remove only the specifically designated patient name/date/address/other approved personal details so the writing itself disappears as if erased, while the complete prescription page remains natural. The target is not a black/white bar, paint, blur, pixelation, sticker, crop, cut-out, or generated lookalike. Reconstruct only the minimal masked target area and preserve page texture, paper tone, lighting, shadows, ruling, page edges, layout, and all non-target writing/clinical information.

Technical truth and QA:
- Target ink pixels necessarily change; do not claim every pixel remains identical. Preserve decoded source pixels outside the approved target mask wherever possible; record diff, mask coverage and any changed halo.
- Identify exact target masks from approved PII detection; use handwriting/text recognition plus semantic classification to distinguish patient identifiers from doctor, medicine, dosage, clinical notes, and other wanted text. Model “understanding” must be tested, not assumed.
- Research and compare appropriate local-capable text/handwriting detection, segmentation, and image restoration/inpainting models; check actual model names, licenses, GPU/RAM fit, privacy, inference cost, and quality. Inpainting means reconstructing background after removing selected writing—not painting a solid cover or erasing an entire block.
- Compare against the prior bad outputs and model reviews. Do not repeat the old 20%/blur/paint approach or reset to a basic non-AI redaction method.
- For each of five images, independently inspect original, mask, result, diff and neighboring text. Check residual target strokes, mask spill, lost clinical content, unnatural texture, repeated patterns, hallucinated writing, color/lighting mismatch, crop/resize/rotation, and page completeness.
- OCR before/after is a preservation check for non-target text, not proof of image quality. Image-erasure visual QA and prescription OCR QA have separate acceptance gates.
- Deliver five originals, five latest TXT outputs, five latest redacted images, masks, manifests, per-image visual QA, model/pipeline versions, and independent reviewer findings. No “complete” claim without all five pass/fail records.

## 3. CONTINUOUS HACK7 + CONTROL-PLANE + MEMORY EVOLUTION (PARALLEL, NEVER A PRODUCT BLOCKER)

The harness/control plane is a live product in its own right. Do not freeze it at a 30-skill list or only use whatever was installed historically.

### Daily/weekly/monthly research and integration loop
- Daily: inspect current high-signal releases, skills, plugins, agent runtimes, model/tool updates, evaluation methods and repos relevant to current tasks. Record date, source, version and why it matters.
- Weekly: review top/high-traction GitHub repos and plugin/skill ecosystem updates across relevant platforms; run a short-list evaluation and update the capability registry.
- Monthly/last-30-days: broader ecosystem review, architecture comparison, deprecation/security/licensing review, capability gap analysis, and upgrade plan.
- Continuously test relevant named methods from owner sources: reverse engineering, agent reach, mathematical/paradox reasoning, RSI/self-improvement, Graphify, Obsidian, Gary Brain, memory vertebrae, model-agnostic harnessing, evaluation/benchmarking, and other explicitly named tools. Resolve unclear names against the owner's actual installed/source files; do not guess what an acronym means.
- Research/integration workers run in parallel with product workers. They may not stop Video RAG, Contract OCR, or MED-RX delivery to produce another harness report.

### Adoption policy
Every skill/plugin/repo/model gets a capability card:
`name | exact source | version/date | license | task fit | inputs/outputs | invocation path | local/cloud | privacy/security | resource cost | benchmark | failure modes | integration status | owner | rollback`.

Adopt only after:
1. source/repo/version and license are checked;
2. security/privacy and dependency audit are complete;
3. a bounded task benchmark beats or complements the baseline;
4. the integration is callable by the actual runtime, not just listed in an MD;
5. tests, docs, telemetry, rollback and owner approval for material changes exist.

### Hack7 evolution gates
- **H7-0 Inventory:** current modules, 30+ listed skills, other installed skills/plugins, source files, runtime hooks, actual invocation logs and dead/unwired capabilities.
- **H7-1 Coverage:** map every approved skill/tool to task types and test when it should be selected; prevent irrelevant skill stuffing.
- **H7-2 Routing:** automatic capability selection with explicit rationale, fallback and failure recovery.
- **H7-3 Evals:** task-level regression suite, independent verifier, baseline and before/after metrics; model cannot be sole judge of its own result.
- **H7-4 Memory:** model-agnostic persistent decision/intent graph with raw provenance, current truth, project isolation, versioning, checkpoints, errors, acceptance, and source pointers.
- **H7-5 Orchestration:** L2 -> five L1s -> project L0s -> task-specific worker teams; parallelism with clear dependencies, no duplicate unowned work, workers report to L0, L0 to L1, L1 to L2, only L2 owner-facing status.
- **H7-6 Reliability:** retries, checkpoint/recovery, context compaction with source links, runtime/provider fallbacks, task idempotency, observability, and no silent drop.
- **H7-7 Self-improvement:** propose changes, benchmark, independent review, controlled integration, rollback; never self-modify critical rules or silently broaden permissions.
- **H7-8 CEO/commercial bridge:** owner intent -> stakeholder need -> measurable product requirement -> executable contract -> tested output -> stakeholder acceptance -> value proof -> commercial next step.

## 4. CONTROL PLANE AND AGENT RESPONSIBILITY

- **L2 Oracle:** source/decision authority, priority arbitration, architecture, cross-project dependencies, quality gates, harness evolution, risk, owner report and commercialization bridge. Must not pretend to have run local tools or dispatched agents when it has not.
- **Five L1s:** independently source-read their assigned lane, maintain a project brain, continuously convert owner/stakeholder intent into versioned executable contracts, review L0 evidence, and proactively escalate contradictions/blockers.
- **Each project L0:** operate in its own workspace/repo, inspect official files and code, assign real workers, integrate changes, run tests, correct failures and produce an acceptance bundle. Worker count is not proof of execution; use at least five specialist workers where runtime/workload genuinely supports parallel work, otherwise state the actual capacity and keep execution accountable.
- **Workers:** produce bounded artifact-level outputs with source, method, result, test, and failure details. No untracked parallel tasks.
- **Owner:** receives concise truth, demo, code/evidence, delta, blockers, and decision needed—not a long agent log dump.

## 5. EXECUTION LOOP — NO SKIPPING, NO PLAN-ONLY COMPLETION

For each task:
1. Source read + requirement extraction + acceptance test.
2. Inspect current code/output and prior baseline.
3. Define one measurable failure/hypothesis and expected delta.
4. Dispatch independent implementation/research/review tasks with task IDs and dependencies.
5. Change code/data/config/model or produce the requested artifact.
6. Run reproducible tests; preserve commands, environment, versions, seeds, logs and artifact hashes.
7. Independent reviewer checks output against source and acceptance criteria.
8. Correct failed cases; rerun; record residual limitations.
9. Update source/decision graph, project brain, protocol delta, changelog, harness capability registry, and owner-facing status.
10. Continue next highest-value task automatically unless owner input, external dependency, safety, or a genuine blocker requires a pause.

**Completion status vocabulary:** `NOT_STARTED`, `SOURCE_RECONSTRUCTED`, `IMPLEMENTED`, `TESTED`, `INDEPENDENTLY_VERIFIED`, `STAKEHOLDER_REVIEW_READY`, `ACCEPTED`, `BLOCKED`, `FAILED`, `SUPERSEDED`. “Research complete,” “agent says done,” or “ZIP sent” are not acceptance states.

Every update must show:
- prior baseline and exact delta;
- changed files/commit/artifact hashes;
- test dataset and command/run ID;
- metrics before/after and failures;
- reviewer verdict and unresolved risk;
- what stakeholder requirement it satisfies;
- what owner can personally explain/demo;
- next action, accountable agent, due/trigger and dependency.

Do not present a delayed resend of an old ZIP as new progress. Do not repeat previously reported metrics as current without rerunning or identifying them as historical claims.

## 6. CEO / CLIENT ACCEPTANCE AND COMMERCIALIZATION

For each product, define the value proposition and measurable buyer/user problem, but do not invent revenue or acceptance. Produce:
- demo-ready artifact and concise product narrative;
- architecture and data-flow explanation;
- source/evidence trace and reproducible tests;
- benchmark with hard cases and limitations;
- deployment/hosting state verified live;
- security, privacy, licensing and operational cost assessment;
- stakeholder-specific acceptance checklist and open questions;
- practical next step toward pilot, paid evaluation, deployment, or partnership.

The owner must understand the core implementation well enough to explain it and answer technical questions. AI-generated summaries are not a substitute for the owner's teach-back or code review.

## 7. IMMEDIATE EXECUTION ORDER

1. **Video RAG:** inspect current repo/runtime and exact group-message stack proposals; run baseline, identify one demonstrable retrieval/timestamp/latency failure, benchmark candidate method(s), implement and host the best justified improvement, prepare live demo and source-backed report.
2. **Contract OCR:** reconcile latest Vinay calls/group chats and Nilesh requests, inspect actual contract ZIP/dataset/code, rerun baseline, verify field-level accuracy/provenance, fix highest-impact failure class, prepare source-traceable table/CSV/JSON and review bundle.
3. **MED-RX-05:** inventory all five originals, prior images, masks, OCR TXT files, local models/reviews; audit the current broken black/white/blur outputs; execute natural erasure and OCR in separate tracks; report per-image visual QA and OCR QA. This lane may progress in parallel but must not be falsely marked done or allowed to displace current stakeholder priorities without owner decision.
4. **Control plane/Hack7:** in parallel, inventory live runtime vs written protocol, map skills/plugins to real invocation paths, implement one high-value routing/memory/eval/recovery improvement, benchmark it on a real product task, and publish a capability delta—not merely a research list.
5. **Source ingestion:** incorporate the latest group message, four updated MDs, new calls/transcripts, raw owner concerns, and any new ZIPs into the canonical source vault with hashes, source IDs, decision deltas and project routing as they arrive. Until supplied/verified, label them `EXPECTED_INPUT`, not “read and integrated.”

## 8. OWNER-FACING REPORT FORMAT

Only report:
1. **What changed in the actual product/harness?**
2. **What can be opened, run, demoed, or reviewed now?**
3. **What was measured, against which baseline?**
4. **What failed and what was corrected?**
5. **Which Vinay/Nilesh/owner requirement is now met?**
6. **What remains open, and who is executing it next?**
7. **What is the next CEO/client acceptance or commercialization step?**

No false completion, no unsupported “production-ready,” no invented dispatch, no skipped source review, no unverified current metrics, no protocol-only substitute for implementation.

## 9. ACKNOWLEDGMENT REQUIRED FROM L2/L1/L0

Each must return a short source-backed mapping:
- I read these source files and versions.
- I own this lane and acceptance gate.
- I inspected this repo/runtime/baseline.
- These actual tasks and workers are active (with task IDs), or these exact runtime limits prevent dispatch.
- These artifacts/tests will prove completion.
- These harness/skill capabilities are actually invoked—not merely listed.
- These gaps remain and are explicitly not claimed complete.

**This directive changes the operating standard. It does not itself prove that external agents have executed.** Execution is complete only when their artifacts, logs, tests, and independent acceptance evidence are returned.
