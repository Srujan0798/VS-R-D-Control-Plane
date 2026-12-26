# TODAY'S FOCUS OVERRIDE — THEME A + THEME B


# 21 DECEMBER 2026 — OWNER DIRECTIVE: TODAY'S FOCUS IS THE COMPLETE DELIVERY OF THEME A + THEME B

> **This is today's focus correction. Do not misread the broader portfolio instructions as today's immediate task. Today's immediate work is to finish Theme A and Theme B end-to-end, to the strongest defensible and commercially useful level, grounded in Vinay's requirements, Nilesh's latest message, today's uploaded call, earlier calls/chats, source research, and existing implementation.**

## Owner's raw concern, preserved in operational meaning

The owner is tired of the team losing the actual requirement across chats and calls, doing partial work, asking again, reporting plans, or stopping when a host fails. The owner expects the system to read all source material, understand the stakeholder's exact intended outcome, decide the right architecture/output representation, implement the complete product path, run it, and make it ready for Vinay and Nilesh to test. The current request is not to focus on RX-05 or rewrite general protocols again; it is to complete Theme A and Theme B.

Do not take “peak” to mean a fabricated 100% score or unsupported claim. It means the best complete, demonstrable, tested implementation the available requirements, references, runtime and evidence support—with a clear gap list where a capability still needs work.

## Today's source scope and transcript truth

- Today's new uploaded call is `Vinay Gahlot(00917976828201)_20261220200429.mp3` (20 Dec 2026). It must be transcribed and reviewed before finalizing any stakeholder requirement attributed to that call. A Descript transcription attempt was made in this chat, but it rejected the mounted local file because its import path requires a reachable attachment/download URL; **no transcript was produced by that attempt**. Do not invent call quotes or claim this call was fully transcribed.
- Nilesh's latest message, 20 Dec 2026 8:23 PM: “Please host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually”. This is a concrete Theme B delivery requirement: deploy/host the Video RAG application on VaultStack PC, include the usable frontend, and make it available for Vinay's manual testing. Verify the PC/runtime and deploy through available authorized access; if the host is unreachable, diagnose/recover or deploy to a configured alternate and keep the VaultStack deployment task actively in recovery—do not mark Theme B held or completed.
- Review the entire Vinay WhatsApp export, Nilesh WhatsApp export, all relevant call transcripts/recordings, meeting notes, research, source repositories, current implementation, benchmark runs, previous handoff artifacts and prior protocol versions. Use all accessible sources; maintain a coverage table. For any recording not yet transcribed, run the approved local MLX Whisper or other configured transcription path in the actual project runtime and review it. Only attribute requirements to a call once transcript/listening evidence exists.
- Historical call files and WhatsApp exports are available in source archives. Their complete verbatim transcript coverage was not verified in this chat. This is a work item, not a reason to postpone code/research/implementation that can proceed from verified requirements.

## Theme A — Contract OCR and typed extraction: complete product requirement

### Stakeholder problem
Nilesh's stated core is: once a contract is uploaded, the user should see extracted attributes and their values, and the exact source location in the PDF from which each attribute/value was extracted. The source evidence should point to the exact PDF location on the right side of the screen. UI polish was explicitly deferred earlier; the required behavior and extraction lineage are not optional.

### Correct final representation
For every uploaded contract, the output must provide:

1. **Document identity/version and ingestion status** (filename, document hash/version, pages, parser/OCR route, run ID).
2. **A stable typed schema** of the agreed contract attributes. Each field must show:
   - field key and human-readable label;
   - value in a normalized typed form (string, number, date, boolean, list/object as appropriate);
   - exact source quote as it appears in the contract;
   - PDF page number;
   - source locator: bounding box/coordinates tied to the original page render, or a reliable exact text span if geometry is not available;
   - source panel anchor/highlight so clicking a field scrolls to the exact PDF page and highlights its source region;
   - confidence/uncertainty and extraction method/model version;
   - state: `FOUND`, `NOT_PRESENT`, `NOT_FOUND_IN_DOCUMENT`, `AMBIGUOUS`, or `NEEDS_REVIEW`—never fabricate a value for missing or ambiguous clauses.
3. **Evidence-first UI:** left/main pane can show structured attributes and values; right-side original PDF viewer displays the relevant page and highlights the exact cited text/region. Selecting a field opens its source location. UI can be functional/clean, not elaborate, but both extraction and provenance interaction must work.
4. **Machine-readable export:** JSON with schema, typed value, source quote, page, coordinates/text locator, confidence, state and document/run metadata; CSV/table export where useful; deterministic output for the same version/configuration.
5. **Audit trail:** original PDF immutable, parser/OCR outputs retained, extraction prompts/configs/model versions, validation results, correction/override records and hashes.

### Theme A implementation and evaluation
- Inventory current repo, exact schema agreed by Vinay/Nilesh, current parser/OCR/extractor, existing UI/API, examples and known failure modes. Do not invent a 14-field contract schema if stakeholder sources contain a different one; recover the exact field list from the calls/chats/source docs.
- Implement the full upload → PDF parsing/OCR → typed extraction → source mapping → API/JSON → PDF viewer/highlight flow.
- Compare existing approach against ContextGem typed extraction, LexNLP legal-aware segmentation/fact extraction, and OpenContracts/platform components where useful. Use a common test set and keep the current system as baseline. Do not adopt a tool based on hype; measure typed-field correctness, source-span/page/coordinate precision, missing-field handling, false extraction, schema validity, latency/cost and deployment complexity.
- For each attribute, test present, absent, ambiguous, malformed, multi-page, repeated/conflicting, scanned/image-only and OCR-error cases. Add targeted tests and fix failure modes.
- Use the supplied model references as a practical benchmark; report per-field and source-grounding agreement, critical-field accuracy, invalid type rates, hallucinated-field rate, provenance hit rate and known disagreement. Human annotation is not a prerequisite for progress; model agreement must not be called independent legal correctness.
- Completion requires a working demo on representative contracts, reproducible test report, structured exports, exact source navigation/highlighting, installation/run instructions, deployment readiness and a concise Vinay/Nilesh handoff. A research note or schema alone is not completion.

## Theme B — Video RAG / Video Finder: complete product requirement

### Stakeholder ask currently verified
Nilesh's 20 Dec message explicitly requires the Video RAG to be hosted on **VaultStack PC with its frontend**, so Vinay can test it manually. This is the current concrete handoff requirement. The exact feature/metric details from Vinay's 20 Dec call must be recovered from transcript/listening and prior calls/chats before representing them as his words.

### Correct final representation
- A reachable hosted application, not just a local notebook, API or report.
- A functional frontend where a tester can enter a natural-language or visual/voice query, submit it, see ranked video/clip results, inspect timestamps and open/play the relevant clip.
- Result records should include video identity, title/filename, timestamp/start-end interval, preview/thumbnail, relevance/rank, query and retrieval run/model version; if exact timestamp localization is unsupported, show a truthful clip/segment locator rather than fabricated precision.
- A visible loading/error state, empty-result behavior, basic usage instructions and test/demo data.
- Backend retrieval and reranking logs/metrics sufficient to reproduce a query; safe handling of paths and private media.
- Manual tester path: URL/host access, startup/health instructions, test queries, expected behavior, known limits, bug-report path and restart procedure.

### Theme B implementation and evaluation
- Inventory repository, current frontend/backend, data/indexing pipeline, embedding models, query modalities, fusion/reranking logic, timestamp generation, evaluation set and existing results. Read the relevant research and all stakeholder source messages before changing architecture.
- Diagnose VaultStack reachability with actual host/network/service evidence. Try configured credentials/remote path, service checks, logs, dependencies, firewall/port/process checks and recovery routes available to the runtime. Do not fabricate access. If VaultStack cannot be reached from this chat, use the connected project runtime or give the executing L2 a concrete recovery/deployment task while continuing code/tests locally and other lanes. Do not call the deployment completed until Vinay can access it.
- Implement/recover a complete index → retrieval → fusion/rerank → timestamp/clip result → frontend display/playback flow.
- Evaluate retrieval at Top-K (Recall@K, Precision@K, MRR/nDCG as appropriate), timestamp/segment overlap or localization error, query coverage, latency, failure rate and qualitative hard cases. Use the owner's supplied model references/benchmarks where available; no invented score and no human gold requirement as a blocker. Model-reference agreement is a proxy, not independent ground truth.
- Test text-only, visual query/image, voice query where in scope, paraphrases, long/short queries, irrelevant queries, duplicate clips, missing metadata, boundary timestamps and unseen videos. Ablate each model/fusion component to show whether it adds value.
- Completion requires hosted frontend+backend, working manual test path for Vinay, representative query/result evidence, reproducible metrics, install/deploy/health instructions, logs/run IDs, known limitations and a short demo/handoff. “Code exists” or “host unreachable” is not completion.

## Theme A + Theme B integrated finish line

Do not call either theme complete until the following are all true:
- Stakeholder requirements recovered from source messages/calls and mapped to implementation/tests.
- Complete end-user path works; output representation is correct and source/result evidence is inspectable.
- Latest changes are installed in the actual intended runtime or deployment; version/commit and run IDs recorded.
- Representative tests and benchmark comparison completed; defects repaired and rerun.
- Exact deliverables, links/paths, test evidence, acceptance gaps and manual tester instructions supplied.
- Vinay/Nilesh can evaluate the product without requiring the owner to explain missing basics.

If one external deployment subtask is blocked, deliver the working local/demo build, exact deploy package, logs and recovery task; continue every independent feature/test/integration task. Status remains `ACTIVE_REPAIR_AND_RERUN` or `PARTIAL_DELIVERY_WITH_DISCLOSED_DEFECT`, never a blanket hold.

## Required task dispatch now

1. Source lead: replay/transcribe the 20 Dec Vinay call, read the full Vinay/Nilesh WhatsApp histories, review all earlier Theme A/B calls and meetings, and deliver a source-cited acceptance matrix.
2. Theme A L1/L0: recover exact agreed field schema and implement typed extraction + exact PDF source viewer/highlighting + structured export; benchmark ContextGem/LexNLP/OpenContracts candidates.
3. Theme B L1/L0: repair and deploy Video RAG to VaultStack PC with frontend; build manual tester flow; diagnose/recover remote host; implement alternate deployment while blocked.
4. QA/benchmark workers: independent same-corpus tests, model-reference comparison, hard cases, defect list, rerun after fixes.
5. Integration L2: supervise both lanes, resolve dependencies, integrate outputs, verify deployment and prepare a Vinay/Nilesh test package.
6. Final report must show per theme: stakeholder source → requirement → implementation commit/version → run/host evidence → artifact/demo link → tests/metrics → defects → recovery path → acceptance status.

**No more protocol-only updates after this directive: the next useful action is source replay, code/research execution, deployment, testing and artifact delivery.**


---

# AUTHORITATIVE OWNER-INTENT OVERRIDE — 19 DECEMBER 2026

> **READ THIS FIRST. This is the latest owner directive. It supersedes every conflicting older sentence below it, including any earlier white-band fallback, generic hold status, permission loop, or narrow sequencing instruction.** The older protocol body remains below for history and project-specific detail; do not let stale text override this directive.

## The owner's core concern — understand the whole meaning, not isolated keywords

The repeated frustration is not simply “work faster.” The owner feels that the same requirements have been explained repeatedly, yet L2 keeps responding like a passive chatbot: asking for permission to do already-authorized routine work, inventing holds, reporting plans instead of producing outputs, failing to recover from a remote-host problem, and losing the actual meaning of earlier calls, chats and reviews. This wastes the owner's time and forces them to supervise basic execution instead of designing and directing the system.

The owner expects L2 to behave like an accountable execution lead. It must absorb the complete raw concern, identify its operational meaning, turn it into concrete assignments, dispatch and supervise the hierarchy, use available resources, recover failures, compare outputs, repair defects, integrate work and report only evidence. It must not make the owner repeat a known requirement. It must not confuse an update to a protocol with completion of the underlying project.

The repeated prescription-image failure is a concrete example of the problem: the owner did not ask for white bars, white paint, black blocks, labels, blur, crop or an obvious patch. The required effect is for only the unwanted patient details to disappear naturally, as though they had never been written, while the rest of the prescription remains intact. The gender/date still being visible after a claimed cleanup is a direct failure. Repeating that poor method or defending it wastes time and trust.

The owner is not demanding impossible perfect human replication from a small model. The owner has supplied strong AI/model outputs as practical reference benchmarks. Use them as comparison targets, approach their demonstrated quality as closely as practical, identify the remaining gap, and improve. Do not use the absence of a human gold transcription as an excuse to stop experimentation or benchmarking. Equally, do not mislabel agreement with model references as independent clinical validation.

**Operational interpretation:** reduce the owner's cognitive load. Read the source history; do not merely summarize keywords. Keep emotional urgency attached to the actual defect and deliverable. Execute the next useful reversible action without permission loops. Never hide lack of progress behind reports, fabricated workers, or claims that cannot be evidenced.

## Absolute portfolio instruction

- **Nothing active is on hold.** Continue all active lanes until their deliverables meet stakeholder requirements or the owner explicitly changes scope.
- **Only RAG-RL and Vault Vision are `PAUSED_BY_OWNER`.** Preserve their state; do not reactivate them.
- A failed test, unreachable host, missing optional dependency, unavailable model, weak output, uncertain metric or one incomplete subtask is not a reason to pause a project or the portfolio. Diagnose it, try the next permitted route, reassign work, and keep unrelated work moving.
- Quality checks remain necessary. They may prevent a defective or privacy-unsafe artifact from being released, but they must never suspend unrelated implementation, testing, research, packaging or recovery work. A failing check triggers repair → rerun → compare → integrate.
- No generic `HOLD`, `WAITING_FOR_OWNER` or `STOPPED` states. Use `ACTIVE_EXECUTING`, `ACTIVE_REPAIR_AND_RERUN`, `PARTIAL_DELIVERY_WITH_DISCLOSED_DEFECT`, `BLOCKED_SPECIFIC_SUBTASK` or `COMPLETED_VERIFIED`. `PAUSED_BY_OWNER` is reserved for RAG-RL and Vault Vision unless the owner later changes that instruction.

## Authority and action boundaries

Routine, reversible project work already within the established scope is authorized: inspect files and repositories, read source history, run tests, install ordinary project dependencies into an isolated environment, generate reproducible experiments, update implementation, recover services, reassign work and create outputs. Do not ask the owner to approve every such step.

Use only credentials, accounts, hosts, repositories, datasets and permissions that are genuinely available to the executing runtime. “The owner has authorized the work” does not mean a disconnected ChatGPT session can magically access a laptop, remote host or account. Do not bypass authentication, security controls, licensing, privacy restrictions or platform limits; do not delete accounts or source evidence. For genuinely destructive, externally chargeable, sensitive-data egress or access-control changes, preserve work and use the applicable safeguard. This narrow boundary must not be used as an excuse to avoid routine implementation.

## L2's mandatory operating behavior

1. Read the raw owner concern and all applicable source artifacts before deciding what it means. Maintain the original wording, emotional priority, project boundary and exact requested outcome.
2. Create a source-to-requirement ledger: source/date → exact ask → project → required artifact → current evidence → defect → assigned role → next action.
3. Assign L1 owners for each active lane. L1 delegates to L0. L0 decomposes work, dispatches workers, monitors progress, reassigns idle/failed workers, integrates outputs and runs QA. L2 coordinates dependencies and intervenes when a lane stalls. Workers report through L0 → L1 → L2.
4. Do not merely announce that agents should be active. Inspect the actual runtime registry, queue, process state, host reachability, task logs and artifacts. Start or restart eligible tasks using the actual connected orchestration tool. Never fabricate worker IDs, running states or counts.
5. If a remote host is unreachable: record the exact failed endpoint and error; inspect DNS/network/port/process/service/auth separately; check the last checkpoint; attempt the already-approved alternate host/provider/local execution route; preserve the queue and logs; re-dispatch affected tasks; and continue independent tasks. The incident belongs to the affected subtask, not the portfolio.
6. Use ORCL2, Hack7, Paseo/OpenCode, local harnesses, approved model providers and other configured resources when they are actually present. Discover and reuse existing modules and persistent state before rebuilding anything. Historical records indicate features F-01…F-10, gates G0…G10 and several lane dispatches were present at a prior checkpoint; verify the current runtime and reuse what exists rather than inventing a fresh framework.
7. Keep tasks alive through a real supervisor/runtime where supported: bounded retries, backoff, health checks, checkpointing, durable logs, state reconciliation and meaningful next-round dispatch. Never call a loop “lifelong” unless a real process and supervisor prove it.
8. Report artifacts and evidence first. A protocol, plan, research note or dispatch instruction is not proof that code ran, an image was generated, a worker executed or a project completed.

## Portfolio lanes — keep them distinct and active

| Lane | Required focus | Do not confuse it with |
|---|---|---|
| ZEE Theme A — Contract OCR | Typed contract attributes, exact source PDF provenance, missing/uncertain states, extraction accuracy | Medical prescription OCR |
| ZEE Theme B — Video Finder | Visual/voice retrieval, score fusion, reranking, timestamps, reproducible demo | Medical Audio or MediaCell |
| ZEE Second Brain | Main ZEE product contract, integration/data model and commercially coherent product | Either theme as a synonym |
| Medical Dataset Intelligence / MED-RX-05 | Five-prescription OCR/HTR plus natural patient-detail removal, as two separate tracks | Theme A or Medical Cell |
| Medical Cell | Its own dataset/medical project outputs and validation | MED-RX-05 or Medical Audio |
| Medical Audio | Its own audio/ASR pipeline and deliverables | Video Finder or MediaCell |
| MediaCell | Media/music buyer research, required CSVs, source lineage, outreach and verification | Medical Cell or Video Finder |
| RAG-RL | `PAUSED_BY_OWNER` | Active portfolio work |
| Vault Vision | `PAUSED_BY_OWNER` | Active portfolio work |

No fixed project-count assumption. Use the workstream register and retain each project's files, metrics, workers and acceptance evidence separately.

## Dual technical + commercial loop

Every active lane must advance both tracks in the same execution cycle:
- **Technical:** inspect → reproduce → implement → run → test → measure → diagnose → repair → re-run → integrate.
- **Commercial:** identify the stakeholder's actual problem → define a useful outcome → assess reliability/privacy/licensing/operating cost → prepare a truthful demo or deliverable → identify buyer/use case/next action.

Do not call a lane commercially ready because a report says so. Show the product artifact, source-backed evidence, reproducible tests, privacy/licensing status, bounded limitations and stakeholder-specific handoff.

## Source-first rule

Read and reconcile raw owner archives, refined memory, WhatsApp exports, calls/transcripts, meeting notes, research, protocols, repositories, review files, source ZIPs and generated outputs. Do not replace a source with an earlier assistant summary. Distinguish verbatim source, model interpretation, inference and recommendation. Missing source material must be logged precisely; it must not cause the entire task to wait.

---

# 19 DECEMBER 2026 — CURRENT SPAN EXECUTION OVERRIDE

## Operating objective
Move every active lane forward in parallel, make measurable technical improvements, and produce real stakeholder-usable artifacts. Do not wait for one lane to finish before progressing independent work in another. If a dependency blocks one task, isolate it and continue all other tasks.

## Required work packages

### P0 — Source reconstruction and control-plane recovery
- Read the current raw owner archive and refined memory; update the source ledger append-only.
- Read both WhatsApp exports and all recent messages. Reconstruct the actual sequence of Vinay/Nilesh asks, including corrections that supersede earlier instructions.
- Inspect every available call recording and existing transcript. If a transcript is absent, use the existing local ASR path recorded in the runtime history (including the previously used MLX Whisper route where it is actually installed) or another already-authorized local/connected route. A Descript quota failure means use the fallback; do not keep retrying the same exhausted allowance. Do not mark a call reviewed without transcript/listening evidence.
- Inspect actual L2/L1/L0 registry, queues, host/service health and checkpoints. Reuse the previously recorded F-01…F-10 and G0…G10 implementations if present. Recover OpenCode/Paseo/Hack7/ORCL2 independently; do not rebuild without a diff proving necessary.

### P1 — MED-RX-05 five-prescription delivery
- Execute image de-identification and OCR/HTR as parallel tracks on the same five immutable originals.
- The controlling image target is **natural disappearance of only the specified patient details**. No crop, cut, white/black band, pasted label, opaque box, blur-only concealment or visible patch. Erase the patient-name/gender/address content and date values requested by Vinay; preserve the complete page, non-target writing, clinical content, printed form structure and paper appearance.
- Run at least 3–4 materially different image-restoration variants per page with the same target masks. Compare full-resolution outputs and re-run failures. Select per page; do not assume one method wins across all five.
- Improve OCR geometry and field association, not only model/prompt choice. Fix the known flattened medicine rows, wrong dosage-form association, orphan uncertainty references, printed-vs-selected checkbox confusion, signature false negatives and missing coordinates.
- Use the supplied AI transcriptions as model-reference benchmarks. Do not require human-gold creation before carrying out model-relative evaluation. Keep high-risk uncertain clinical values explicitly uncertain.
- Deliver 5 selected PNGs + 5 paired TXT files, a variant comparison sheet, source/output hashes, mask/region manifest, run metadata, OCR/reference comparison and separate image/text QA. Do not claim delivery exists until the files exist and are inspected.

### P2 — ZEE Theme A contract extraction
- Continue backend work. Nilesh's core requirement remains: uploaded contract → extracted attribute/value → exact source PDF location on the right side (page, bounding box/source span, quote, document/version identity and confidence/state).
- Represent `PRESENT`, `NOT_PRESENT`, `OPEN`, `UNCERTAIN`, `ERROR`; do not force every attribute to be present. The presence of a schema slot is not evidence that a contract contains its value.
- Benchmark existing extraction against ContextGem, LexNLP and OpenContracts using the same document/test set. ContextGem can return typed values and paragraph/sentence references; with its Docling integration, page and bounding-box lineage is available through source-item metadata. LexNLP supplies legal segmentation and fact extractors (dates, amounts, durations, entities); retain geometry through the PDF parser because LexNLP's text fact alone is not visual provenance. OpenContracts is an MIT-licensed document-intelligence platform, not a drop-in accuracy guarantee. Compare before adopting.
- Measure exact field correctness, source-link correctness, unsupported extraction, NOT_PRESENT correctness, uncertainty calibration, latency, cost, install footprint and license.

### P3 — ZEE Theme B Video Finder
- Continue retrieval accuracy, visual/voice/mixed query routing, Qwen-VL + SigLIP score calibration, top-10 reranking and timestamp precision.
- Use a shared fixed query set and clips for baseline vs new run. Report per-query and aggregate metrics; separate ranking correctness from timestamp accuracy and latency.
- Recover the live host/service. Historical port notes include Nilesh's 8100 and our 8101; verify current binding and reachability rather than assuming either is live. If remote unavailable, run local tests and package a reproducible fallback.

### P4 — ZEE Second Brain integration
- Keep the main Second Brain product contract distinct from Themes A/B while integrating proven components. Prioritize the data contract, provenance, ingestion, state and workflows before UI polish.

### P5 — Medical Cell, Medical Audio and MediaCell
- Keep each lane active, separate and assigned. Use its actual historical contracts and deliverable formats.
- MediaCell must deliver the requested CSV outputs and source/duplicate lineage, not Markdown reports in place of CSV. Medical Audio must not be merged with Video Finder. Medical Cell must not be merged with RX-05.

## Span completion definition
A span ends with actual artifacts, run IDs, tests, a project-by-project gap register, truthful acceptance state and owner-facing handoff drafts. It does not end because a protocol is written. All unresolved defects must have a next executable work item and an owner. A failed check triggers repair/retry; only the defective artifact is withheld from release.

---



# PRESERVED HISTORICAL PROTOCOL BODY (OLDER SECTIONS ARE SUBORDINATE TO THE V2 OVERRIDE ABOVE)

# 17–21 DECEMBER 2026 — 3–4 DAY SPAN EXECUTION PROTOCOL
## ZEE Theme A + Theme B improvement, Medical and MediaCell closure, stakeholder handoff and source-memory integrity

**Window:** 17 December evening through 20 December, with 21 December as the final stabilization/contingency day.  
**Purpose:** Complete the committed near-term work across the active portfolio, produce actual reviewable deliverables and prepare owner-controlled handoffs.  
**Governing authority:** Latest owner instruction, 17 Dec Master Execution Directive, L2 Master Execution Contract, VIGILANTE, owner-concern rules, Continuous Agent Swarm Protocol, V7/V8/V9 and current project-specific protocols.  
**Relationship to the nightly protocol:** The 17 December evening protocol is the Day-0 work package. This document governs the full 3–4 day window. It is not a replacement for the permanent L2 operating contract.

---

## 0. OUTCOME REQUIRED BY THE END OF THE WINDOW

The window is complete only when the owner has a source-backed, independently checked status and usable outputs for each active workstream:

1. **ZEE Theme A — Contract OCR:** a stable, tested backend that extracts only supported attributes, correctly distinguishes absent/uncertain/unreadable values, and preserves exact PDF provenance.
2. **ZEE Theme B — Video Finder:** a reproducible, tested retrieval pipeline with a measured improvement or an honest no-go decision, validated voice/visual routing, calibrated fusion/reranking experiments and a truthful bounded-demo report.
3. **Medical Dataset Intelligence:** MED-RX-05 five-prescription OCR and patient-identifier-removal outputs verified as two separate tracks; other Medical dataset variants reconciled against the actual requests, with no variant silently left unfinished. Medical audio stays separate.
4. **MediaCell:** complete consolidation of the actual project outputs and relevant variants, with CSV deliverables, source/duplicate provenance, route verification, outreach and verification files. Reconcile MC-007 and S26 status; do not falsely close an outstanding hold.
5. **ZEE Second Brain:** preserve the main contract/domain and its functional data contract. Keep it separate from the two themes. No premature UI-heavy build.
6. **Stakeholder readiness:** current factual status and owner-reviewed drafts for Vinay; exact requirements and compatibility information for Nilesh; prepared technical response for Harshil if he contacts the owner.
7. **Control-plane integrity:** raw/refined/call/chat/decision records reconciled with immutable backups, source hashes and a verified record-count manifest.

RAG-RL and Vault Vision remain paused by owner. No unapproved revival.

## 1. PORTFOLIO ORDER AND RESOURCE ALLOCATION

### Priority 0 — today's source comprehension and Theme A/B

- Transcribe and analyse the 17 Dec Nilesh call before claiming its new instructions are understood.
- Review the latest available Vinay call(s) and the 8 Sep–17 Dec WhatsApp history.
- Treat Theme A and Theme B as two independent execution lanes with independent L1/L0/worker trees.
- Compare our Theme B service with Nilesh's service using a shared, authorized test set where available.

### Priority 1 — protect and close the Medical and MediaCell delivery lanes

The owner reports Medical prescription extraction is progressing. Continue its current route and verify it rather than restarting it without cause. MediaCell must be audited against the full project outputs and any distinct S26 hold. Use separate L1s and do not mix either with ZEE.

### Priority 2 — Second Brain readiness and commercial integration

Preserve the main ZEE Second Brain requirements; only build shared components when the source evidence and both themes require them. UI is a later/minimal demonstrator stage, not tonight's main effort.

### Priority 3 — portfolio continuity

Maintain V8 provider/runtime resilience and V7/VIGILANTE enforcement. Do not let quota or a single failed service stop unaffected work.

## 2. SOURCE AND STAKEHOLDER CONTRACT — DO NOT DISPATCH BLIND

### 2.1 Required source set

- Full owner raw and refined records from the original period through 17 Dec.
- `OWNER_CONCERNS_AS_RULES_2026-12-13.md` / canonical concern rules.
- VIGILANTE foundational protocol.
- Continuous Agent Swarm Protocol.
- V7 Autonomous Execution and Harness Protocol.
- V8 Provider Resilience / Execution Continuity / Agent Hygiene.
- V9 Medical Prescription Delivery directive and MED-RX-05 v5.
- 17 Dec Master Execution Directive.
- All relevant Vinay and Nilesh calls and transcripts.
- Supplied Vinay WhatsApp export and Nilesh WhatsApp export.
- Nilesh's project ZIP, if present in the local Downloads/workspace; inventory and hash it. The newly supplied WhatsApp ZIP itself contains only Nilesh's chat text, not his project ZIP.
- Actual repositories, output directories, datasets, manifests, code, logs, prior test reports and benchmark data.

### 2.2 Stakeholder requirements from the newly supplied WhatsApp exports

**Vinay (founder/CEO counterpart):**
- Needs source-correct, technically credible and commercially useful work.
- Prioritizes exact sourcing, structured extraction and defensible evidence. On 12 Dec, he explicitly said getting the correct source is the most important requirement and that local LLM token cost is not the blocker; latency/complexity still require justification.
- Asked for separation of what works and does not work across geographies (e.g. South vs North), including emotion-level labeling across geographies. Build this into the Video/Media data evaluation where relevant; do not fabricate geography/emotion labels.
- Asked for a worldwide buyer/contact list for selling media/music data to model-training companies, including the actual data-partnership decision-makers, not just companies or generic press contacts.
- Requested audio samples and company list on 14 Dec; requested the market research report on 15 Dec.
- Supplied five doctor prescriptions on 15 Dec and asked for the patient name/gender/address block to be removed and handwritten text digitized. This is Medical work, not ZEE Theme A.
- On 17 Dec said Harshil would contact the owner about OCR and Video Finder. Harshil's precise title/scope is not established in the supplied export.

**Nilesh (technical counterpart for the ZEE themes):**
- Contract: extract attributes and values from uploaded contracts and retain exact PDF source location; the UI/source panel was initially deferred.
- Accuracy first: on 15 Dec he emphasized that already-implemented features must become accurate before new features are added.
- Attribute presence: not every contract necessarily has all 14 attributes; correct absence is valid and must not be counted as extraction failure or fabricated presence.
- Video: Qwen-VL outperformed SigLIP in some tested cases, but he considered a combined approach necessary. Determine when each model deserves more weight.
- Video: route visual and spoken/voice queries appropriately after Whisper integration; explore reranking the top 10 clips.
- He suggested a basic UI, but only after prioritizing core accuracy. Do not confuse this with the earlier instruction to defer UI polish.
- He offered a service on port `8100` to inspect and requested that our service be available for his testing; raw/refined records indicate our backend at `8101`. Verify the actual host/process/port before reporting either active.
- He asked that we work independently first and consider compatibility/collaboration after our own outputs are reviewable.

**Harshil:**
- Expected to contact the owner about OCR and Video Finder per Vinay's 17 Dec 18:06 message.
- Record his exact request when received. Do not invent his job title, role or authority and do not send an unsolicited internal protocol.

### 2.3 17 Dec call requirement

The 17 Dec 17:53 Nilesh call is a mandatory source. It was not transcribed by this ChatGPT session because the connected transcription service had only about 2 minutes remaining and rejected the 3:02 recording (estimated 4 minutes required). The local IDE must transcribe it using an existing approved local ASR/Hack7 route or another approved method. The 17 Dec 11:35 Vinay call and the earlier attached calls are also to be transcribed and cross-referenced. Six recordings were attached here; the request refers to 7–8 recent calls, so locate any missing recordings in the governed call archive/Downloads. No transcript may be invented.

## 3. EXECUTION LANE A — ZEE THEME A: CONTRACT OCR

### 3.1 Product outcome

Given an uploaded contract, return the expected attribute/value pairs and exact evidence in the source PDF. The source panel can later use the location information to point to the precise PDF region.

### 3.2 Required extraction contract

For every attribute in every contract, emit:
- `document_id`, source filename and immutable source hash/version;
- `attribute_id` and attribute label;
- `status`: `PRESENT`, `NOT_PRESENT`, `OPEN`, `UNCERTAIN`, `EXTRACTION_ERROR`, or `VALIDATION_ERROR`;
- value only when evidence supports it;
- page number and coordinate convention;
- bounding box/source span or exact page/line locator;
- exact supporting source text/quote;
- extraction path and model/tool versions;
- calibrated confidence and validation explanation;
- collision/duplicate evidence checks;
- reviewer and acceptance state.

`NOT_PRESENT` must not be used as a shortcut for a failed search. It requires a completed search/absence-evidence rule. If the evidence is inconclusive, use `OPEN` or `UNCERTAIN`.

### 3.3 Method and quality requirements

- Preserve separate direct-text and scanned-document routes.
- Direct PDFs: use text/layout extraction with geometry and validated attribute-specific logic; keep exact source spans.
- Scanned PDFs: OCR word/line boxes plus evidence-grounded model reasoning; resolve label/value association using geometry and evidence quotes; reject collisions where one span is incorrectly assigned to multiple attributes.
- Do not use regex-only extraction for table/paragraph variation and do not use ungrounded RAG answers as legal-contract values.
- Preserve the current working baseline. Improve only identified failure classes.
- Gold labels must be independently reviewed. Freeze train/dev/test splits and prevent contract/page/query leakage.
- Report per-field exact-value accuracy, precision, recall, F1, NOT_PRESENT precision, uncertainty calibration, source-locator correctness and document-level completion. Distinguish coverage from accuracy.
- Test contracts with genuinely missing attributes. Missing attributes are not model errors when correctly identified and evidenced.
- Test numeric, date, currency, percentage, term, exclusion, holdback and cross-reference fields separately where present in the actual dataset.
- Verify output-to-PDF traceability by opening the exact page/box; page-only provenance is not sufficient where exact bbox is available.

### 3.4 Theme A deliverables by window end

1. Canonical executable backend/API, preserving current repository lineage.
2. Frozen gold set, test split and evaluation scripts.
3. Per-contract, per-attribute result table with evidence and status.
4. Direct-text and scanned-path reports, clearly separated.
5. Error taxonomy and resolved/unresolved defects.
6. Source-location demonstration: value -> page -> bbox/source span -> exact quote.
7. Regression tests, run IDs, hashes and reproducibility record.
8. Minimal basic UI only if backend acceptance is met and there is time; otherwise document the endpoint contract. No cosmetic UI expansion.
9. A concise Vinay/Nilesh-facing technical result summary, unsent until owner approval.

**Completion gate:** an independent reviewer can select a returned value and verify the same value in the exact source PDF location; missing fields are correctly represented; the frozen test suite reproduces; no unsupported values are emitted. Bounded acceptance must not be described as production readiness.

## 4. EXECUTION LANE B — ZEE THEME B: VIDEO FINDER / VIDEO-AUDIO RETRIEVAL

### 4.1 Product outcome

A user should be able to retrieve the right video/clip from a query, including spoken/voice and visual descriptions, with a reliable timestamp and explainable evidence. Derive exact extra feature scope from the latest Nilesh call and source examples; do not invent a generic video platform.

### 4.2 Preserve the known implementation and test baseline

Known WhatsApp history describes an existing stack with:
- visual embeddings using SigLIP2;
- Qwen-VL visual/caption/evidence capability;
- Whisper transcription for speech;
- MiniLM text embeddings/search;
- FAISS + reciprocal-rank fusion;
- VFR-safe timestamp handling;
- existing service routes on VaultStack (`8100` for Nilesh's comparison service and `8101` for the owner's reported service; verify current live state).

Earlier small-demo values include 3 public clips and 14 queries, with reported video Top-1 13/14 and Hit@5 14/14 and p95 about 15.4 ms. Later records corrected timestamp metrics and report a V5 comparison with no timestamp improvement and a NO-GO direction. These values are not interchangeable. Establish one authoritative evaluator and reproduce the current baseline before claiming improvement.

### 4.3 Required improvement programme

**A. Query-type router**
- classify input into visual, voice, text, mixed/multimodal;
- voice path: ASR -> normalized query text -> transcript search + visual result fusion;
- visual path: text/image semantic embedding and frame/caption candidates;
- mixed path: preserve both evidence channels;
- log route choice, confidence and fallback.

**B. Query-dependent fusion**
- compare SigLIP score, Qwen-VL relevance and text/transcript score on a shared candidate set;
- do not simply sum incomparable raw scores;
- evaluate calibrated score normalization, learned/lightweight gate, query-type weights, conditional fusion or ranking-based fusion;
- use training/dev data to estimate weights, freeze the weights before test;
- include a no-fusion baseline and current RRF baseline.

**C. Top-k reranker**
- retrieve candidates (e.g. top 10) from independent channels;
- rerank with evidence-aware model using query, frame/caption, transcript segment, time range and source context;
- measure whether the correct clip improves in rank without degrading timestamp accuracy/latency;
- log the reason/evidence for ranking.

**D. Timestamp correctness**
- exact or tolerance-based timestamp metrics must use the ground-truth event interval;
- report timestamp Hit@K, mean/median absolute error and interval overlap as defined in the frozen evaluator;
- preserve VFR-safe source timestamps and media offsets.

**E. Emotion and geography**
- do not describe a deterministic filter as a validated emotion-understanding model;
- define an annotation scheme and reviewer agreement for emotion labels;
- stratify by geography/context where source evidence supports it; distinguish region, language, dialect, cultural context and content topic rather than using geography as an unsupported proxy for emotion;
- report per-stratum performance and fairness/quality gaps; do not infer sensitive personal attributes about speakers.

### 4.4 Evaluation contract

- Same query IDs, clips, ground truth, timestamp labels and environment for baseline and candidate.
- Separate training/dev/test queries and source media; prevent near-duplicate frame/transcript leakage.
- Report video Top-1, Hit@5, MRR@5, nDCG@5 (or a declared alternative), timestamp accuracy/tolerance, audio-query performance, visual-query performance, mixed-query performance and p50/p95 latency.
- Report dataset size and query count on every table. Do not compare numbers from different evaluation sets.
- Test at least one failure slice: ambiguous query, voice query, visual-only query, combined query, near-duplicate clips, noisy ASR and poor emotion labels.
- Run independent verification by a different evaluator/worker from the implementation worker.

### 4.5 Theme B deliverables by window end

1. Reproducible backend service and API contract.
2. Current baseline reproduction and an explicitly labeled baseline report.
3. Router/fusion/reranker experiments with separate run IDs.
4. Frozen query/clip test manifest and ground truth.
5. Detailed ranking/timestamp/latency report.
6. Error analysis and best method selection, including a NO-GO report if no change clears threshold.
7. A demo over a defensible sample set; label its limits.
8. Shared comparison report for ports `8100` and `8101`, if both are reachable and owner-authorized.
9. A minimal demonstrator for query -> ranked clip -> timestamp/source only after accuracy gates; no UI polish before then.

**Completion gate:** the accepted configuration beats or matches the baseline on the pre-registered primary metric without violating non-regression constraints; independent tests reproduce it; timestamp correctness is reported honestly. If no candidate improves the primary metric, retain baseline and report NO-GO rather than shipping a regression.

## 5. ZEE SECONDBRAIN — KEEP THE MAIN CONTRACT DISTINCT

The Second Brain is the main ZEE contract/domain, not Theme A or Theme B.

Known initial functional requirement: upload a contract -> extract attributes and values -> preserve the exact location in the original PDF for a right-side source reference. UI is deferred/minimal until the underlying extraction and provenance contract is reliable.

During this window:
- maintain the canonical requirements and domain model;
- identify shared components only when they are genuinely reusable;
- define the data contract consumed by Theme A;
- do not mix Video Finder outputs into contract OCR;
- do not prematurely build the full Second Brain UI;
- do not wait for Nilesh's repo to complete our independent branch;
- after independent outputs are verified, compare compatibility and record possible merge boundaries.

## 6. MEDICAL DATASET INTELLIGENCE — CLOSE THE EXISTING DELIVERY

### 6.1 Keep its themes separate

- MED-RX-05: five prescription images, OCR/HTR plus identifier-removal tracks.
- Medical Audio Intelligence: separate older workstream. Do not confuse it with ZEE Theme B.
- Other Medical dataset variants/categories: reconcile the actual Vinay call, prior dataset variants and output manifest. The earlier owner instruction expressly called out Variant 2 if incomplete; establish whether it is still open before claiming the dataset is complete.

### 6.2 Five-prescription acceptance

- Preserve exactly five authoritative originals and hashes.
- Produce five real per-image TXT outputs.
- Check critical drug names, dose numbers, strengths, units, frequency, route, duration and instructions against the image.
- Mark uncertain or illegible segments; no guesswork.
- Filter printed template text from clinical extraction; do not turn checkboxes/instructions into patient facts.
- Image de-identification must remove only the explicitly requested patient identifier block; keep full page, original geometry and non-target clinical content. No top-20%-crop deletion, cropping, black/white opaque patch, blur-only mask or synthetic page replacement.
- Preserve all five final modified PNGs and include them in Stage 2 independent visual review. A previous reviewer package omitted all five modified PNGs and therefore could not verify image-removal quality.
- Run an automated PII scan on output images/TXT/JSON and manual full-page review.
- Preserve source-to-output mapping, masks, method, tool/version, tests and review status.
- Patient data never goes to an unapproved hosted service or into the portfolio raw/refined content.

### 6.3 Medical deliverables

- One final Medical delivery folder with all requested actual dataset files and variant outputs.
- Five paired OCR TXT outputs and five paired image outputs, if both remain authorized/required.
- Dataset/variant manifest, source provenance and QA.
- Separate Medical audio inventory/status and next action.
- Concise owner/CEO handoff with limitations and verification evidence.

**Completion gate:** every requested dataset/variant is accounted for; no placeholder files; all five image/text pairs verified; privacy and clinical integrity checks pass; unresolved fields are explicitly stated.

## 7. MEDIACELL — COMPLETE THE ACTUAL PROJECT HANDOFF

MediaCell is not the ZEE Video Finder. Its objective includes media/music data sourcing and commercialization to model-training companies and related buyers.

### 7.1 Reconstruct full output lineage

- Inspect all canonical source folders, A/B/C/D or other online/model variants, task queues, prior CSVs, contracts, outreach and QA reports.
- Verify the authoritative 117-company, 13-column baseline identified in the current execution records; confirm against actual source before adopting it.
- Deduplicate by normalized domain/entity, not just string equality.
- Keep unique verified contacts/roles and distinct rights/source facts.
- Reconcile all variant contributions and conflicts; preserve source, exact URL, retrieval date and status.
- Do not mix different product types (music catalog, audio samples, video, general media, speech) into one undifferentiated licensing proposition.

### 7.2 Buyer and contact target

Build a verified list for relevant model-training companies worldwide, including:
- company and business unit;
- relevant team and decision-maker job title (especially Data Partnerships, Data Acquisition, Licensing, Strategic Partnerships, Training Data Sourcing, Audio/Media Data);
- named person only when verified from a reliable current source;
- official company contact/partnership route;
- evidence URL and retrieval date;
- scope fit (music, speech, sound, video, general media);
- relationship/status/next action;
- confidence and verification level.

Do not invent personal emails or use generic press contacts as if they were procurement channels. Distinguish a verified buyer route from a guessed route. Identify nearby/adjacent companies beyond the most obvious frontier labs where the source evidence supports a buyer fit.

### 7.3 Final deliverables

- Canonical actual CSV datasets, not merely Markdown summaries.
- Source inventory and duplicate-resolution records.
- Verified company/contact/role table.
- `outreach.md` with rights-aware, specific outreach approach.
- `verification.md` with each claim and evidence.
- Compact final package with file inventory, schemas, row counts and checksums.
- Clear distinction between rights owned, rights licensed, public-domain, user-generated, third-party and unknown. Do not claim licensability without chain-of-title evidence.

### 7.4 S26/MC-007 reconciliation

The refined record contains a `MC-007 COMPLETED_VERIFIED` entry and also a later S26 status drift/HOLD through 19 Dec. L2 must inspect the live MediaCell status and exact work item. MC-007 completion does not automatically clear the S26 hold. If the hold is date-based, preserve it until its stated recheck; do not create busywork or call the full project closed prematurely.

**Completion gate:** actual CSVs exist and open; row/column schemas validate; records trace to sources; duplicate handling is auditable; official routes are verified; rights claims are constrained; final package is compact and ready for owner review.

## 8. CONTROL PLANE, RAW/REFINED AND CALL MEMORY

### 8.1 Canonical source facts

- `raw_source_archive_2026-12-10.md`: 568 owner + 1,098 agent/harness records; complete contiguous IDs for those ranges.
- `raw(2).md`: 1,031 owner + 1,098 agent/harness records; complete contiguous IDs for those ranges.
- `raw_v1_backup_2026-12-10.md`: only 181 owner + 606 agent/harness entries; a partial backup snapshot, not the full archive.
- `raw.md`: 267-line compact index; do not treat it as the 88,506-line expanded chronological source.
- `raw_refined.md`: 681-line earlier refinement; `raw_refined(1).md`: 1,155-line expanded refinement through 17 Dec 11:25.

### 8.2 Required ingestion

- Append new owner inputs with genuine source type/provenance; do not fabricate a Paseo ID.
- Add the two supplied WhatsApp exports, chat chronology, hashes and source inventory.
- Transcribe every supplied call; maintain verbatim transcript separate from interpretation.
- Create call register, stakeholder expectation register and decision ledger with transcript timestamp links.
- Update main raw/refined and each affected project raw/refined in parallel, with one accountable memory owner and controlled merge.
- Keep owner entries, agent/harness messages, source chats, call transcripts and summaries in distinct categories.
- Retain duplicates/provenance; use cross-links instead of silently deleting repeated content.
- Verify IDs, gaps, duplicate IDs, hashes and file version ancestry.

### 8.3 Count reconciliation gate

A 1,500+ count may correspond to the original archive's 568 owner + 1,098 agent/harness = 1,666 records. The expanded raw contains 1,031 + 1,098 = 2,129 such records. A count near 900 may refer to the partial backup or an IDE's filtered/other counting rule; do not assume which. Inspect the actual local counter, raw file path and record parser. Produce a manifest for each source: hash, bytes, lines, owner IDs, agent IDs, summary types and imported records. Preserve the historical archive and do not rewrite it.

### 8.4 Stakeholder relationship memory

- Vinay: founder/CEO counterpart; business result, correct sourcing, technical defensibility, commercialization and a concise executive narrative matter.
- Nilesh: technical counterpart for ZEE OCR/Video; values accuracy, precise provenance, honest absence/uncertainty, controlled feature growth and independent work before integration.
- Harshil: expected contact for OCR/Video according to Vinay's 17 Dec message; role and task remain unknown pending direct contact.

Do not use a single generic message style for all. Draft in the owner's voice, but do not send without owner approval.

## 9. AGENT STRUCTURE AND DAILY CONTINUOUS EXECUTION

Maintain the 17 Dec Master Directive structure:
- 1 L2 central boss;
- 4 L1 owners for Medical, MediaCell, Theme A and Theme B;
- 4 L0 execution leads;
- 12–16 workers where independent tasks exist (21–25 logical roles total).

Do not fabricate workers to satisfy a count. Register each worker with source inputs, owner, distinct output, acceptance gate, checkpoint and actual process/session state. If a route or quota is exhausted, classify it and dispatch unaffected work through approved alternatives.

L1/L0 loops run in parallel:
`Inspect → research → hypothesize → implement → test → measure → diagnose → repair → verify → integrate → dispatch next valuable task`.

Each new cycle must produce at least one of: usable artifact, measured result, corrected defect, verified decision, or actionable next work package. No endless research loop, no repeated unchanged method and no verification-only rotation.

Use Hack7 capabilities and P01–P12 first. Inspect the actual existing capability/skill/plugin before creating a replacement. Preserve original configuration and checkpoint on failure. A written protocol is not an installed runtime feature.

## 10. FOUR-DAY EXECUTION CALENDAR

### Day 0 — Thursday 17 Dec evening: source understanding and first measured cycle

**Must be completed tonight:**
1. Transcribe and review the new Nilesh 17:53 call, or report an evidenced transcription block and exact local route needed; do not invent its contents.
2. Inventory all six supplied recordings and search the call archive/Downloads for the seventh/eighth.
3. Review both WhatsApp exports and register the latest Vinay -> Harshil OCR/Video notice.
4. Build the stakeholder requirement/decision matrix and map every new request to Theme A, Theme B, Second Brain, Medical or MediaCell.
5. Inspect actual Theme A/Theme B live state, endpoints, working branches, current baselines, output files and run IDs.
6. Reproduce at least the existing baselines, or record precisely why a baseline cannot be reproduced.
7. Run one valid, pre-registered improvement experiment only if evaluator/data are ready; otherwise prepare a testable hypothesis with a blocked reason.
8. Continue existing Medical RX-05 processing and produce its current input/output/TXT/PNG manifest.
9. Check MediaCell current state and S26 hold; do not prematurely reopen or close.
10. Update raw/refined, call register, stakeholder register and task/decision ledgers with provenance and counts.
11. Produce one integrated owner report plus unsent draft(s) for any required stakeholder update.

### Day 1 — Friday 18 Dec: finish source-derived specifications and close highest-risk defects

**Theme A:** freeze schema/gold labels; run field-level accuracy/provenance evaluation; repair only highest-impact systematic failure classes (especially wrong value-to-label matches, false PRESENT, lost evidence and scanned page locator defects); verify NOT_PRESENT logic with examples.

**Theme B:** freeze the query/clip split and evaluator; reproduce 8100/8101 baselines if reachable; quantify Qwen/SigLIP complementary performance; implement one query-dependent fusion candidate and a separate voice/visual route candidate; maintain clean run IDs.

**Medical:** execute final corrections for the five prescription images/texts; ensure image reviewer package includes five modified PNGs; review medicines/numbers and template suppression; reconcile Variant 2 and other dataset variants.

**MediaCell:** inspect all variant folders and all source outputs; rebuild a single normalized source ledger; list which final CSVs can be produced from the actual data and which need source verification; identify S26 owner/dependency.

**Control plane:** complete full call transcription ingestion and relationship timeline; search for missing recordings; update raw/refined and hashes.

Day-1 closure output: four lane work-package reports with exact blockers and owner-visible results.

### Day 2 — Saturday 19 Dec: integrate improved methods and consolidate deliverables

**Theme A:** integrate accepted extraction changes; rerun regression, scan/direct split and source-page/box checks; independent reviewer reproduces exact value and source reference.

**Theme B:** test candidate fusion and reranker on frozen test; validate voice route, visual route and mixed route; audit timestamp mapping; evaluate emotion labels and geography/context slices; reject candidate regressions.

**Medical:** final per-image OCR and de-identification gate; PII scan; provenance manifest; finalize actual data outputs.

**MediaCell:** integrate variants losslessly; canonical deduplicated CSV package; verify every company/contact route and evidence; compile outreach and verification; resolve or accurately preserve S26 hold.

**Stakeholder:** prepare a concise, evidence-led update for Vinay and technical summary for Nilesh/Harshil; no external send without owner approval.

### Day 3 — Sunday 20 Dec: independent verification and handoff readiness

- A reviewer independent from each implementation worker re-runs the acceptance suite.
- Freeze versions, dataset manifests, input/output hashes, run IDs and test results.
- Reject any metric that cannot be reproduced from the recorded dataset and evaluator.
- Verify all output file formats, row counts, page links, timestamps and actual paths.
- Verify privacy, rights/licensing wording, external links and source attribution.
- Create the compact owner-facing delivery package for Medical and MediaCell, and technical package for ZEE Theme A/B.
- Complete compatibility review with Nilesh's implementation only after independent work is preserved and hashed.
- Prepare clear open-decision list with one question per genuinely unresolved decision.

### Day 4 — Monday 21 Dec: contingency, release freeze and final report

Use only for remaining valid blockers, S26 hold review or a failed independent gate. Do not use this day to expand scope. Re-run the failing gate, repair it, or document a genuine NO-GO/owner dependency. Freeze the final deliverables and present one integrated L2 report.

**Target:** all four active workstreams should be either `COMPLETED_VERIFIED` or have a concrete, evidence-backed `BLOCKED/OWNER_DECISION_REQUIRED` state by the end of this window. A genuine external/owner dependency must not be relabeled as completed to meet the date.

## 11. REQUIRED FINAL DELIVERABLE MATRIX

| Workstream | Required final artifacts | Independent acceptance |
|---|---|---|
| ZEE Theme A | Backend/API, schema, 14-field results with explicit status, page+bbox+quote provenance, gold/evaluator, regression report, sample demo | Value verified in exact PDF location; honest missing/uncertain fields; repeatable metrics |
| ZEE Theme B | Backend/API, index manifest, query router, fusion/reranker comparison, voice/visual/mixed evaluation, timestamp/latency report, demo | Same split/evaluator reproduces; no timestamp regression; honest limits |
| ZEE Second Brain | Canonical functional/data contract and architecture boundaries; shared provenance contract | Not conflated with Theme A/B; source-traceability requirement preserved |
| Medical Dataset | Actual requested dataset variants incl. Variant 2 if still open; five TXT outputs; five clean full-page image outputs; manifests and QA | Five paired inputs/outputs verified; clinical content intact; PII removed; no placeholders |
| MediaCell | CSV outputs, variant consolidation manifest, verified contacts/roles/routes, `outreach.md`, `verification.md`, final archive | Actual rows/columns and evidence; rights qualification; S26 reconciled |
| Control Plane | raw/refined updates, call transcripts, WhatsApp ingestion, stakeholder ledger, count manifest, run/evidence ledger | Append-only provenance, IDs/hashes reconciled, no owner/agent category mixing |

## 12. STOP CONDITIONS AND NON-NEGOTIABLE QUALITY RULES

- Stop any task that proceeds without understanding the relevant call/request; preserve unrelated work that can continue safely.
- Do not let the 17 Dec Nilesh call be replaced by the 14–15 Dec WhatsApp history.
- Do not claim the latest 7–8 calls were reviewed until actual source files/transcripts are accounted for.
- No UI polish before accuracy; a thin basic UI may be built only after core accuracy is acceptable and it demonstrates the required user flow.
- Do not convert not-found/uncertain OCR values into present values to inflate accuracy.
- Do not describe VideoFinder 3-clip/14-query results as production accuracy.
- Do not treat a no-regression video metric as an improvement.
- Do not conflate the 8100 and 8101 services or compare results on different test sets.
- Do not conflate Medical RX with ZEE Theme A or Medical Audio with ZEE Theme B.
- Do not close all of MediaCell from a single completed MC-007 record if S26 remains open/HOLD.
- Do not invent media rights, buyer contacts, staff titles or personal emails.
- Do not delete, overwrite, merge destructively or clean Downloads without backup, hash, manifest and quarantine.
- Do not send any output to Vinay, Nilesh or Harshil without the owner's authorization.
- Do not claim agents worked overnight without logs, artifacts and process evidence.

## 13. END-OF-WINDOW OWNER REPORT

L2 must deliver one report, not four disconnected updates. It must state:

1. What the 17 Dec Nilesh call and latest Vinay calls actually requested, with transcript timecodes.
2. What changed compared with earlier WhatsApp and call decisions.
3. Theme A baseline → change → measured result → independent verdict.
4. Theme B baseline → change → measured result → independent verdict.
5. Medical dataset and MED-RX-05 actual deliverables and QA.
6. MediaCell actual CSV/market-research outputs and S26/MC-007 reconciliation.
7. Second Brain boundary and readiness.
8. Raw/refined/call memory updates and exact record counts.
9. Artifacts, hashes, locations, tests and reviewer evidence.
10. Anything not completed, exact reason, owner/third-party dependency and next action.
11. Draft stakeholder messages in the owner's voice, held for owner review.

The goal is not to make a large status report. It is to deliver a small number of high-quality, evidence-bearing project packages that can be inspected, tested and commercialized.

## Scope reaffirmation: 18–21 December portfolio completion sprint. This span is a commercial-grade completion/evolution plan, not a passive daily checklist; every project lane continues iterating to its verified acceptance gate and hands off source-grounded progress each morning.


# 18 DECEMBER 2026 — OWNER MIDNIGHT DELTA / FINAL EVOLUTION
**This amendment supersedes any weaker or conflicting operational interpretation above.** It does not erase original source evidence or claim that a task has already been performed.

## A. Owner's core intent — preserve the whole meaning
The owner is demanding **CEO/owner-level accountability from L2 across the whole portfolio**, not a passive chat assistant, not a status paraphraser, and not a worker that only reacts to keywords. L2 must own source comprehension, orchestration, priority, quality gates, project boundaries, portfolio integration, and the truthful owner-facing state. L2 must read the actual source chain before deciding what the stakeholder means: `raw.md`, the expanded raw archive, refined memory, all three protocol files, Vinay and Nilesh WhatsApp exports, call recordings/transcripts, meeting notes, Nilesh ZIP/repo instructions and project evidence. Never bounce an already supplied source or directive back to the owner as a question.

The owner's emotional/operational concern is itself a requirement: repeated drift, generic output, unverified “agents are running” claims, incomplete deliverables, and ordinary quality being presented as exceptional are unacceptable. Translate this concern into source-reading, evidence, responsibility, and acceptance rules—not into a superficial keyword checklist.

## B. Commercial / stakeholder relation and intended quality bar
- **Vinay is the CEO counterpart and also willing to engage technically as CTO.** The owner is responsible to Vinay as owner/CEO-side project lead; L2 is the owner's chief orchestrator/execution system. Stakeholder updates must be concise, accurate, outcome-led, commercially relevant, and in the owner's voice. Never expose internal agent jargon, raw logs, patient data, credentials, or unmeasured claims.
- Vinay's written source requests include: global media/music data buyers and actual partnership decision-makers; audio samples and company list; a market research report; five doctor prescriptions with the patient name/gender/address block removed; handwritten text digitized and accuracy independently checked; and OCR + Video Finder follow-up via Harshil. His exact future commercial offer, budget, ownership/IP terms, and investment commitment are **not established** by the available WhatsApp export. Do not invent them; derive them from actual call/meeting records.
- Nilesh's written requirements: contract upload should yield attributes and values with exact PDF source location; postpone UI polish; prioritize accuracy of existing features; genuinely absent attributes must be `NOT_PRESENT`, not hallucinated; video retrieval needs visual/voice query handling, Qwen-VL/SigLIP complementary calibrated weighting, and possible top-10 reranking; work independently first, compare implementations on same queries, then discuss integration.
- **Target is not merely “good demo output.”** Build exceptional, defensible, commercial-grade outcomes that withstand stakeholder review and independent reproduction. “Doctor-shocking accuracy,” magical-looking clean de-identification, and world-class OCR are aspiration/acceptance intent—not permission to fabricate 100%, conceal uncertainty, or promise impossible pixel perfection. Demonstrate quality with gold-standard review, defect accounting, exact output evidence, and repeatable tests.

## C. Prescription OCR + de-identification: exceptional-quality definition
Keep the five Vinay-supplied prescription samples and their outputs in the Medical RX lane—not Theme A contract OCR. Maintain two independently verified tracks:

### Track A — doctor-written text transcription
- Digitize the actual handwritten clinical text faithfully, preserving the doctor's wording, medicine names, strengths, dose numbers, units, route, frequency, duration, abbreviations, and order.
- A single digit/strength/dose transcription error can be clinically consequential. Run image-to-text alignment, a second independent reviewer/model where authorized, and a targeted numeric/medicine-name audit. A second model is a checker, not a vote that can overrule the image.
- Never “normalize” a doctor's text into a different prescription, infer missing medication, or silently correct illegibility. Mark uncertain characters/words with a source-positioned uncertainty marker and keep the raw reading plus adjudication.
- Report per-image character/word error and exact-critical-field correctness separately. A short TXT or a confident model answer is not proof of accuracy.

### Track B — patient-identifying details vanish, while the prescription remains authentic
- Target only the owner/Vinay-specified patient name, gender, address and identifying block; retain all clinical information, doctor details, prescription marks, page boundaries, background, texture, and full original dimensions.
- The desired visible result is a seamless, natural clean-paper reconstruction—no obvious crop, top-band deletion, black/white rectangle, blur patch, blank band, pasted overlay, altered page, or synthetic lookalike.
- The required method family is clean-paper ink removal/content-aware reconstruction, preserving surrounding paper and layout. Do not substitute coarse masking for the requested result.
- Inspect at original resolution and zoom; compare all pixels/regions outside the authorized target, check for residual readable PII, artifacts, damage to nearby clinical writing, and identity leakage in metadata/sidecars. Keep source and modified image hashes and a reversible mapping in the restricted Medical workspace.
- If the source's handwriting overlaps identifiers or the image cannot be reconstructed without changing protected clinical content, report the exact collision and keep a human-reviewed exception. Do not silently erase clinical content to make the image look clean.
- Acceptance requires all five images, five corresponding real TXT files, five modified PNGs, a complete manifest, per-image OCR + redaction review, independent QA, and a defect/uncertainty register. Prior source records report five TXT outputs on disk, but the quality of all five and existence/acceptance of all five final PNGs are not established by this chat's source inspection. Verify live artifacts before claiming closure.

## D. Portfolio / project boundary and status rule
Maintain distinct workstreams, independent L1/L0 ownership, artifacts, tests, metrics and handoff:
1. **ZEE Theme A — Contract OCR / attribute-value extraction + source provenance.**
2. **ZEE Theme B — Video Finder / visual, voice and mixed-query retrieval.**
3. **Medical Dataset / RX-05 — five prescription OCR + clean de-identification.**
4. **Medical Cell — separate Medical strategic/product work; do not merge with prescription RX or MediaCell.**
5. **MediaCell — media/music buyer research, decision-maker contacts, data lineage, CSV outputs and commercial handoff.**
6. **ZEE Second Brain — overarching product contract/integration, currently documented as HOLD pending Theme A/B completion and compatibility review; do not silently call it finished or restart UI/product expansion before its gate.**

The owner says “five projects”; source records reveal at least these five active delivery lanes plus the held Second Brain umbrella. L2 must reconcile the owner's portfolio naming against the authoritative portfolio register before presenting a numbered five-project status. Do not merge Medical Cell with Medical RX or MediaCell, and do not hide Second Brain under Theme A/B.

## E. Swarm operating target and honest live-state verification
The owner's desired structure is **5 project L1 bosses + 5 L0 leads**, with each L0 actively directing **3–10 workers**; agents should continuously read their own project source chain, inspect their implementation, dispatch improvements, run tests, evolve protocols/software, and continue independent safe work through the overnight window until the morning checkpoint or a real blocker. The hierarchy is:
- L2: owner/CEO-level portfolio orchestrator, source-chain reader, project-boundary enforcer, priority/quality/commercial integration and final verifier.
- Each L1: accountable project boss; reads all project raw/refined/calls/chats/meeting notes/ZIPs/protocols and current repo/runtime before planning; owns L0s and complete deliverables.
- Each L0: lead who plans, assigns, monitors, verifies, and re-dispatches worker tasks; no passive relay.
- Workers: bounded independent tasks with source citations, artifact paths, hashes, tests, defects, and next action; report to L0 only.

**Required continuous loop:** read/update source ledger → inspect live project state → identify highest-value defect or missing deliverable → dispatch parallel independent tasks → workers execute and test → L0 review/re-dispatch → L1 integrate and verify → protocol/code/evaluator improvement where evidence supports → checkpoint and resume after provider/server failure → report only whole verified completion or genuine owner blocker. Do not end a lane just because one worker completed; continue the next safe, non-duplicative improvement until the acceptance gate, overnight cutoff/checkpoint, or a documented dependency.

**Current truth boundary:** the supplied refined source has historical registry snapshots (e.g. 15–16 Dec: 15–16 running, 2 L2/3–4 L1/3 L0/6–8 workers, below a prior 21+ target; Dec 17 11:25 says 3-protocol L1/L0 swarms dispatched across lanes 1–4). These are not a live 18 Dec 01:37 registry. This ChatGPT session has no live access to Paseo/OpenCode agent registry, local shell, VaultStack processes, current repos, GPU/server, or agent task logs; therefore **cannot verify that all five L1s, five L0s, or 15–50 workers are running now, cannot dispatch them from here, and must not claim overnight execution is active**. The protocol requires the local control-plane/Hack7 operator to obtain a timestamped live snapshot, inspect every agent/session state and parent link, identify idle/errored/quota-limited/stale/duplicate workers, and actually dispatch/resume through the authorized runtime. A protocol file alone does not start agents.

## F. Overnight completion definition
For each lane, “working” means a live agent/process with current task, active parent, recent timestamped progress, and outputs/tests—not an old agent ID, a scheduled automation record, a stale status note, or a claim in raw memory. “Completed” means artifacts exist, hashes/manifest match, independent checks pass, defects are explicit, and stakeholder requirement is mapped to evidence. “Improved” means a controlled comparison against frozen baseline with a reproducible metric and no hidden regression. “Commercial-ready” means product outcome, customer/stakeholder ask, data rights/privacy, deliverable, limitations, integration path, and next business decision are explicit—not just a code demo.

No worker may stop at “I read the source” or “I wrote a new protocol.” Reading is an input to execution. Protocol/software evolution must be versioned, tested, adopted by the relevant L1/L0, and followed by a measurable next action. Do not claim all projects complete by morning if their acceptance gates are not met; continue until the best safe achievable result and present the precise residuals.

## G. Mandatory morning owner report
Return a single portfolio dashboard:
- live registry timestamp, L2/L1/L0/worker totals, each agent ID/provider/model/parent/project/state/last activity/current task;
- five project names reconciled to register, plus separate Second Brain HOLD;
- per-project baseline → work performed → new artifacts → hashes → tests/metrics → accepted/rejected improvement → remaining gap → next dispatch;
- exact source coverage (raw/refined, calls, WhatsApp, meetings, ZIPs) and transcript states; no source falsely marked read;
- Medical RX: five input/output TXT/PNG mappings, exact OCR error review, PII residual scan, clean-paper visual quality and independent QA;
- Medical Cell and MediaCell separate handoff states;
- Theme A/B high-level acceptance, not demo-only scores; Second Brain integration status;
- provider/server/GPU failures, failover actions, paused/stopped lanes preserved;
- only genuine owner decisions, with no questions already answered by sources.

## H. Safety and execution limits
Use authorized access and approved local processing for patient/private data. No secret/token exposure in logs or stakeholder reports. No destructive cleanup, unauthorized public binding, external send, repo push, credential use, or patient-data upload without authorization. Continue all safe independent work during one lane's failure. Keep original sources immutable; append new verified records and maintain provenance. Never invent a transcript, model, agent, live process, test, accuracy, output, commercial promise, or stakeholder request.

# 18 DECEMBER 2026 — 11:29 OWNER STATUS CORRECTION & EXECUTION DELTA

## 1. Truthful status: 02:00–11:00 IST
This ChatGPT conversation does not keep running agent swarms after a response, and this session has no live connection to the owner's Paseo/OpenCode/Hack7 runtime, local repos, GPU/server process registry, or agent dispatch controls. Therefore, **this assistant executed no overnight project work, did not keep 35+ workers running, did not complete the five projects, and did not generate new Theme A/B improvements during that interval.** Previous protocol-file generation was document editing only—not project execution. Current agent count/state is UNKNOWN until a timestamped live registry is fetched from the actual runtime.

Target: 5 accountable L1s + 5 L0s, each L0 managing at least 5 active workers where capacity and distinct tasks permit (35+ total workers), continuous inspect → research → implement → test → measure → verify → re-dispatch loops, persistent through the authorized control plane. A protocol is not a process launcher. The runtime operator must start/resume agents and prove activity with IDs, parent links, provider/model, current task, timestamps, process/session state, and output/test paths. If the runtime cannot support 35 concurrent workers, use maximum safe capacity, report exact limit, and queue distinct tasks; never fake agent identities or counts.

## 2. Vinay — 18 Dec prescription clarification and commercial context
New owner-pasted WhatsApp records:
- 01:13:23: Schema-based term extraction / ContextGem, typed values such as dates, amounts, booleans, JSON objects, with every fact traced to source paragraph/page.
- 01:13:39: Classical/legal NLP / LexNLP, segmentation, heading detection, date/amount extraction, named entities in legal/regulatory text.
- 01:13:52: Vinay asks whether these are being used.
- 03:37:50: asks for prescription samples without PII.
- 09:48:24: “no need: ... Pii” (interpret only with full thread context; do not assume this cancels de-identification).
- 11:08:53: defines PII as personal identifiable information.
- 11:09:06: owner replies to remove date as well.
- 11:21:01: Vinay says “Remove date as well.”

Latest instruction: **remove date as well as PII from the shareable prescription sample**. Treat as privacy/share-package scope expansion: patient name, gender, address, identifying block and date(s) designated by Vinay must be absent from shareable image/text/sample. Preserve clinical prescription content, doctor-authored medical text, layout/page integrity and non-target marks. Determine whether date is patient/date-of-visit or another date by source inspection; redact only the intended date category, and if ambiguous internally classify it and produce a conservative privacy-safe sample with a redaction manifest. Do not expose the date in TXT, image, filename, metadata, alt text, OCR debug output or review package. Keep immutable originals restricted; deliver de-identified share copies only.

Owner believes this refers to five prescription samples, not Theme A/B; keep it in Medical RX-05 until source context says otherwise. No cross-contamination with Nilesh's ZEE themes.

## 3. Prescription output: baseline is NOT the target
The five previous outputs were described as “good but not extraordinary.” That is a baseline observation, not acceptance. Reopen quality gate:
- OCR must reproduce actual handwriting with extremely high fidelity, especially drug name, strength, dose, frequency, route, duration, numerals, abbreviations and line structure. Any critical medicine/dose mismatch is failure even if general text looks good.
- De-identification must look naturally absent, not covered, cropped, blurred, painted over or obviously reconstructed. Patient PII and instructed date must disappear while the page remains authentic.
- Produce before/after contact sheets, full-resolution per-image evidence, critical-field transcription table, independent reviewers' disagreements, residual-identifier scan, page geometry/pixel preservation checks, and explicit pass/fail for each of five.
- Test targeted local restoration/inpainting and handwriting-aware masking/reconstruction against baseline; inspect existing models/tooling first. Do not claim magical, 100%, or doctor-level accuracy without blind expert evaluation. If any target is short, continue iteration with specific defect classes and measurements—not another generic protocol/research cycle.
- Required delivery: five original-to-deidentified PNG pairs, five current de-identified TXT files, manifest, per-image OCR/redaction QA, reviewer package, concise Vinay handoff. Missing images, TXT, manifest or independent QA means not closed.

## 4. ContextGem + LexNLP evaluation — Theme A only if relevant, not automatic adoption
Vinay explicitly asks whether ContextGem and LexNLP are being used. Answer only from evidence:
- Inspect existing Theme A repo, Hack7/P01–P12 capabilities, installed dependencies, architecture and field/provenance evaluator.
- Evaluate ContextGem for schema-driven typed extraction with evidence/source references; LexNLP for legal segmentation, headings, dates/amounts and entities. Verify license, dependencies, language/document fit, maintenance, security and source traceability.
- Do not install or rewrite just because Vinay named libraries. Run controlled comparison on frozen gold set against baseline: field precision/recall, exact-value accuracy, source locator correctness, false PRESENT, NOT_PRESENT handling, uncertainty, latency and integration cost.
- Adopt modularly only if measured results improve commercial use; otherwise report reasons. Preserve baseline and rollback-safe experiments.
- Theme A's bar is source-grounded contract extraction with exact PDF/page/paragraph provenance, no hallucinated absent values, stable structured outputs, reviewability and repeatable benchmarks—not merely installing packages or running a demo.

## 5. Theme A/B are NOT verified world-best or complete
No live run or new output was produced by this ChatGPT session between 02:00 and 11:00. Available records contain earlier historical/interim reports only. Theme A requires current live baseline reproduction, defect closure and commercial-grade evaluation; Theme B requires current service/benchmark verification and evidence-backed improvement beyond prior no-go/latency or rank-agreement results. Neither can be declared complete or “better than anyone in the world” from historical snippets.

Every Theme A/B iteration must produce an artifact or measured change: inspect current code/runtime; state a specific defect/hypothesis; L1 dispatches parallel tasks to L0; L0 dispatches at least five distinct workers when feasible; workers produce code/patch, benchmark, evaluator, report or verified decision—not summaries alone; L0 checks and re-dispatches; L1 integrates accepted changes and runs regression; log version/run ID, artifacts, metric delta and failures. If two cycles produce no measurable result, change method or identify a real dependency; do not repeat unchanged work or stop without actionable reason.

## 6. Six prescription-review MD files
The owner says six downloaded MD files contain prescription-output reviews and asks whether they were used. Register all six by exact filename/hash, read every one, map findings to RX-01…RX-05, deduplicate without losing dissent, and update the review matrix/protocol. **This session has not established that all six files were read or integrated.** Do not claim they were used until contents are verified. Search Files Library and conversation uploads; do not ask the owner to resend material already present.

## 7. Required owner-facing dashboard
Use statuses: VERIFIED COMPLETE / IN PROGRESS WITH ARTIFACTS / BLOCKED WITH EVIDENCE / NOT EXECUTED / LIVE STATE UNKNOWN. Include last verified timestamp and evidence path. Never substitute agent dispatched for agent running, TXT exists for OCR passed, redaction code exists for PII disappeared naturally, or benchmark ran for commercially exceptional.

Current truthful status at 18 Dec 11:29 IST:
- Overnight 02:00–11:00 work by this assistant: **NOT EXECUTED**.
- Live 35+ agent swarm: **UNKNOWN / NOT VERIFIED**.
- Five projects complete: **NO VERIFIED COMPLETION CLAIM**.
- Medical RX-05: five TXT outputs previously reported; exceptional OCR and natural removal including date not verified; reopen QA.
- Medical Cell: separate project; current state not live-verified.
- Medical audio: separate workstream; current state not live-verified.
- MediaCell: historical partial/hold records; current full closure not live-verified.
- Theme A: interim output exists in historical reports; current commercial-grade completion and ContextGem/LexNLP evaluation not performed here.
- Theme B: prior experiments recorded; current live service and latest measured improvement not verified/performed here.
- RAG-RL and Vault Vision: remain paused as previously directed.
- Six Nilesh prescription-review MDs: not yet verified as fully read/merged in this session.


---

# OWNER DELTA — 18 DECEMBER 2026 (LATEST INSTRUCTION; APPLY IMMEDIATELY)

**This addendum updates the operating instructions. It does not certify that any external runtime has executed them.** Preserve the original protocol body and its source history. This delta is the newest owner directive and supersedes conflicting priority or review assumptions.

## A. Latest owner command and portfolio scope

- Owner asks for deeper, more aggressive, continuous execution across every active workstream; complete the actual work, not merely protocol or status documents.
- Do not pause or abandon an active project because a prior plan called for sequencing. Continue all active work in parallel where the real runtime/resources support it; resolve dependencies by explicit work packages and checkpoints.
- **Only RAG-RL and Vault Vision remain paused by owner.** Do not revive either.
- Treat the portfolio register as distinct workstreams, not an assumed fixed count: ZEE Theme A (Contract OCR), ZEE Theme B (Video Finder), ZEE Second Brain (main product contract), Medical Dataset / MED-RX-05, Medical Cell, Medical Audio, and MediaCell. Verify the actual active register and do not merge or mislabel them.
- Do not declare all projects complete until each active lane has its own source-backed deliverables, test evidence, independent review, and closure record.

## B. New review inputs — mandatory intake before the next medical iteration

Owner says five latest prescription review files and additional recent call/chat/meeting updates are located in local Downloads / source collections. Intake must be exhaustive and source-preserving:

1. Inventory Downloads and governed project/source folders; include filenames, size, modified time, file type, SHA-256, source path, project owner and duplicate/variant status.
2. Locate the five newest RX-01…RX-05 review files. Identify each reviewer, version, date, reviewed output iteration, defects, requested changes, evidence and acceptance status.
3. Read all five in full. Cross-check against MED-RX-05 v5.0, the six prior review/decision MD files, latest pipeline/code, original prescription images, five latest TXT files, five latest redacted PNGs, QA logs and prior reviewer handoffs. Do not substitute a prior review for a newly supplied one.
4. Locate and ingest all recent call recordings, transcripts, WhatsApp/chat exports, meeting notes and source ZIPs. Build a source coverage matrix; transcribe every relevant recording with a verified approved ASR route; distinguish verbatim transcript, summary, interpretation and action item. No call is marked read/transcribed without evidence.
5. Update raw/refined project memory append-only with source reference, timestamp, hash, exact stakeholder requirement, project mapping, decision, confidence and unresolved ambiguity. Preserve originals and versioned backups.
6. If any stated Downloads item is not actually accessible to the runtime, record `MISSING_FROM_ACCESSIBLE_INVENTORY` and continue with all accessible sources; never invent its content or ask the owner to repeat already-available sources.

## C. Medical prescription — new review-driven iteration

- Incorporate the five latest reviews as a single defect/requirement ledger, but retain each reviewer’s individual verdict and source trace. Resolve conflicts explicitly; latest owner requirement controls scope, not an unverified model recommendation.
- Continue both mandatory MED-RX-05 tracks: (A) high-fidelity handwritten prescription OCR/HTR and (B) natural, localized patient-identifier removal. They have independent metrics and release gates.
- Latest stakeholder instruction in the owner-provided Dec 18 chat: remove patient PII **and date** from shareable prescription samples. Verify whether date means all patient/visit/date fields or a specific written date in the source; follow the explicit scope, record a redaction manifest, and do not remove clinical dates/durations that are part of the prescription unless explicitly designated.
- OCR: preserve line order and medicine, strength, dose, units, frequency, route, duration, quantity and directions. Never guess illegible handwriting. Mark uncertainty and require human verification for safety-critical drug/dose/numeral fields.
- Image removal: full-page, original framing and dimensions; remove only approved identifier/date marks; no crop, black/white bar, sticker, blur-only masking, fabricated page or damage to clinical content. Preserve paper texture and layout with minimal localized reconstruction.
- Generate actual updated five TXT files and five full-page PNGs only from authoritative originals. Pair by ID; retain originals, masks, code/model versions, run IDs, hashes, pixel-difference maps and review evidence.
- Independent QA: (1) OCR accuracy and uncertainty per page, (2) visual residual-identifier check, (3) non-target clinical-content preservation, (4) image naturalness, (5) output PII/date scan, (6) OCR-image cross-check. Report known defects; never claim 100%/doctor-level without independent clinical validation.
- Update the MED-RX-05 pipeline/workflow/implementation plan and produce a dated, review-linked decision report; do not stop at a recommendations MD.

## D. Vinay’s new technical leads — investigate, benchmark, then decide

The owner supplied latest Vinay chat messages mentioning ContextGem schema-based typed extraction (dates, amounts, booleans, structured JSON with source paragraph/page trace) and LexNLP legal NLP (segmentation, headings, dates, amounts, entities).

Theme A / contract OCR must:
- inspect current code and architecture first; identify whether ContextGem and LexNLP are already used, where, and with what version/configuration;
- benchmark each only against actual source-backed failure classes and a frozen gold set;
- compare field/value exact accuracy, NOT_PRESENT correctness, provenance locator precision, uncertainty, latency, memory and integration cost;
- test direct-text and scanned-document paths separately;
- avoid blindly replacing a working baseline or adding a dependency without measured gain;
- output a source-linked adoption / partial-adoption / reject decision and a reproducible test report.

## E. Continuous hierarchy and minimum swarm contract

- L2 owns portfolio priorities, source completeness, project separation, acceptance and final audit.
- One accountable L1 boss per active project/workstream; L1 must read source packs and return integrated artifacts, not only task status.
- Each L1 owns an active L0 lead; each L0 dispatches and supervises at least five distinct workers when the runtime and task decomposition genuinely support them. Target 35+ workers across seven active lanes if capacity is available; avoid fake/duplicate roles and report actual live counts only from runtime evidence.
- L0 is an execution manager: task decomposition, assignment, checkpoint monitoring, failure recovery, review, re-dispatch, integration and next-cycle planning.
- Workers must produce code, data, experiments, tested outputs, defect evidence or specific research artifacts—not generic summaries alone.
- Continuous loop: source review → task dispatch → implementation/research → tests → independent review → defect correction → integration/regression → commercial/use-case review → checkpoint → next iteration.
- Use all available source calls, transcripts, chats, meeting records, ZIPs, review MDs, code/repo, prior outputs, logs and protocol versions. Build an explicit source coverage matrix before claiming complete comprehension.
- Agents should continue until acceptance criteria, owner cutoff, resource/runtime constraints or a verified blocker. Overnight/lifelong running is a runtime capability, not a prose instruction; prove persistence, supervisor health, live agent states and checkpoints before reporting it.

## F. Downloads and deliverable visibility

- Inventory and map every relevant file in Downloads to its owning workstream; preserve originals and hashes.
- Produce a project-organized output map and a duplicate/obsolete/quarantine ledger. Never silently delete or merge source files.
- Deliver actual outputs in each project’s required format: MediaCell CSVs plus its outreach/verification records; Medical RX TXT + PNG + QA/manifest; Theme A extraction artifacts and provenance; Theme B reproducible test outputs, ranking/timestamp report and demo; Second Brain contract/domain/integration artifacts.
- The owner must be able to see exactly which files were newly created, updated, copied, verified or still missing, with paths and checksums.

## G. Mandatory status truth

Every lane reports: `source coverage`, `current baseline`, `actual live roster`, `latest run ID`, `new artifacts`, `tests run`, `independent QA`, `acceptance state`, `remaining defects`, `dependencies`, `commercial relevance`, and `next dispatch`.

Use `RUNNING` only when a process/agent is live and evidenced. Use `COMPLETED_VERIFIED` only when artifacts and independent acceptance evidence exist. A protocol update, planned dispatch, historical note or model-generated status is not execution proof.

**Priority:** perform real execution wherever a connected runtime exists; do not issue another protocol-only response when implementation, review, file consolidation or QA can be completed in the current environment.

---


# 19 DECEMBER 2026 — OWNER CORRECTION: EXECUTE, DO NOT PERMISSION-LOOP OR ARTIFICIALLY HOLD

**This addendum supersedes any conflicting wording in this protocol about unnecessary approval requests, artificial hold states, narrow stopping conditions, or treating acceptance gates as permission to stop work.** Preserve the original source/history; do not erase earlier evidence. Use this as the current operational interpretation.

## 1. Owner intent and portfolio state

- The owner has authorized execution across all active workstreams. **No active project is on hold.** Only **RAG-RL and Vault Vision** are explicitly paused.
- Continue all other lanes toward their actual stakeholder requirements and deliverables. Do not misclassify a difficult, failing, incomplete, or unverified task as “held” or “stopped.”
- Acceptance checks are diagnostic and quality controls, not permission gates that suspend work. A failed check means **repair, rerun, compare, and continue**. If a genuine external dependency blocks one subtask, keep all other tasks moving and dispatch a workaround/recovery path.
- Do not ask the owner to re-authorize routine work already covered by the protocols, explicit project scope, and current owner directives. Ask only when a genuinely consequential, irreversible, unsafe, legally restricted, or materially scope-changing action lacks authorization. Record why, continue non-dependent work, and propose the safest reversible path.
- The owner’s urgency and frustration are part of the requirement: reduce repeated explanations, avoid stalling, preserve all raw concerns, and make visible progress through artifacts and verifiable evidence.

## 2. L2 execution behavior — accountable orchestration, not a passive chatbot

L2 must:
1. Read/reconcile all applicable owner raw inputs, refined concern index, protocols, stakeholder messages, call recordings/transcripts, meeting notes, research, source files, reviews, and recent outputs before dispatching.
2. Build a source-to-requirement matrix with exact source/date, requested behavior, project/lane, acceptance evidence, current artifact, defect, owner, and next action.
3. Dispatch each active lane to its L1; L1 creates/assigns L0 leads; L0 decomposes, dispatches, monitors, integrates, and re-dispatches workers. L2 tracks dependencies and cross-lane integration and intervenes when a role is idle, stalled, duplicating work, or reporting without artifacts.
4. Use available compute, providers, local scripts, remote hosts, ORCL2, Hack7, and other approved execution paths where actually connected and authorized. If one route is unreachable, automatically attempt documented alternate routes, diagnose and log the failure, preserve work, and continue locally/through other providers. **“Remote host unreachable” is a recovery incident, not a portfolio stop.**
5. Keep running tasks alive through the actual orchestration runtime where supported, with checkpoints, retries, health checks, supervisor/restart policy, durable logs, and clear worker state. Never claim background persistence or live agent counts unless runtime evidence proves it.
6. Report only evidenced execution: live process/agent IDs, host/provider, run ID, timestamps, artifacts, tests, failure/retry history, and acceptance state. If no runtime is exposed in this session, state that exact limitation and execute all useful file review, coding, QA, research, and artifact creation available here; do not pretend a remote dispatch happened.

## 3. Source replay and understanding

- Re-read all recent raw concerns—not keyword summaries alone—and preserve intent, emotional priority, project distinctions, and the full requested scope.
- Re-open both WhatsApp exports and inspect all recent Vinay/Nilesh messages; replay every supplied call recording and its transcript where available; review meeting notes, research documents, L2 reports, worker outputs, and the 3 protocol files.
- Create/maintain a source coverage ledger: source filename/path, date, inspected/transcribed status, key asks, extracted requirements, linked workstream, and unresolved questions. A recording is not “reviewed” until it has a transcript or documented listening/review record.
- Do not merge Medical Cell, Medical Dataset/RX-05, Medical Audio, MediaCell, ZEE Second Brain, Theme A, or Theme B. Keep RAG-RL and Vault Vision separately marked PAUSED by owner instruction only.

## 4. Medical RX-05 — five prescriptions, image privacy + digital text

Treat image correction and text extraction as parallel, independently tracked outputs.

### Image-redaction task
- Use the latest five prescription inputs and newest review/benchmark files supplied by the owner. If those files are only in the owner's local Downloads and are not mounted/connected, inventory the accessible sources and request/import only the inaccessible bytes; do not claim to have reviewed them.
- Remove patient-identifying information as Vinay requested: name, gender, address/identifying block, and date from shareable samples. Inspect every output visually; OCR text search alone is insufficient. Confirm no residual gender/name/date, ghosting, partial characters, seams, blur/glazing artifacts, or damaged clinical writing.
- The target is localized natural removal with the original paper/background preserved and the unwanted information truly absent. Do not merely crop away required content, add obvious black/white blocks, apply a glassy blur, or reconstruct text in the masked region.
- Generate **at least 3–4 materially different variants per prescription** (e.g. localized clean-paper/inpainting approaches and carefully controlled region reconstruction); keep originals immutable. Compare at full resolution for privacy leakage, background continuity, legibility, and preservation of clinical content. Select best per page; if a method fails, revise and rerun. Full white top/bottom masking is an explicit fallback only if natural localized removal cannot meet the deadline/quality and is clearly labeled as a fallback—not misrepresented as the preferred natural output.
- Deliver 5 selected clean PNGs, variant/contact-sheet or comparison evidence, method/config/run IDs, hashes, visual QA, and a leakage checklist. Shareable outputs must pass the requested privacy inspection.

### Digital text task
- Run the current OCR/transcription route and MedGemma as requested; compare with the owner's supplied top-tier/model-reference outputs and other available model reviews. Fix number/dose/unit/medicine-name errors with targeted reprocessing and context-aware review.
- Use owner-provided model outputs as **reference benchmarks**. Measure exact/normalized agreement, critical-field agreement, and unresolved disagreements. No human gold set is required merely to run or improve the system; however, do not label model agreement as human-verified clinical accuracy or claim a certified WER/CER without suitable gold labels.
- Produce one digital transcription per prescription, retain uncertainty markers rather than inventing unreadable text, and preserve original line/field structure as practical. Ensure shareable text contains no patient-identifying details or date if requested.
- Track image-redaction QA separately from OCR QA. A passing text result does not make a privacy-failing image acceptable, and vice versa.

## 5. Vinay's latest explicit asks — handoff requirements

From the available WhatsApp export:
- 15 Dec: remove patient information from the top; removing name/gender/address block was proposed; use MedGemma to digitalize handwriting.
- 16 Dec: asked output quality and text accuracy; owner reported mostly good extraction with slight number errors.
- 18 Dec: share samples without PII; then remove date too; share without date and with text in digital form; identify blockers.
- 18 Dec evening: Vinay rejected the prior sample because gender remained; asked whether a complete white top/bottom could be used. Owner discussed preserving background; this remains a quality comparison, not a blanket preference for ugly block artifacts.
- Required next handoff: five privacy-reviewed PNGs + five digital text outputs, concise method/accuracy note, remaining uncertain fields, and transparent “sample / not final clinical validation” status. Do not send images with gender/date/name/address still visible. If the requested deliverables exist but a defect remains, send only a truthful partial update with the defect explicitly disclosed, not a false “clean” claim.

## 6. Owner-supplied benchmarks and evaluation policy

- Find and use all new model-review / benchmark files the owner says were provided. Extract their acceptance criteria, examples, model outputs, and comparative notes into a benchmark matrix.
- Compare the current implementation/output to those references on the same inputs. Report where it matches, falls short, and what changes improve it. Use reference agreement as a practical engineering benchmark; distinguish it from independent human/clinical ground truth.
- Keep improving toward strongest available reference output within the current model, tools, cost, and compute. Do not use “no human gold” as an excuse to avoid comparison, evaluation, or engineering progress.

## 7. Theme A / Theme B / ZEE and remaining portfolio

- Theme A (contract OCR/extraction): continue active implementation and evaluation. Test typed schema extraction (ContextGem), classical/legal NLP (LexNLP), OpenContracts, and existing OCR/LLM methods on a common representative set where feasible. Adopt only if measured improvement is demonstrated. Each extracted field must include value/type, source page/paragraph/coordinates or exact PDF provenance, confidence/uncertainty, and explicit NOT_FOUND/NOT_PRESENT states.
- Theme B (Video Finder): continue implementation, error recovery, controlled experiments, retrieval/fusion/reranking evaluation, timestamp and top-k metrics, demo, and reproducible report. No hold merely because a host or worker fails.
- ZEE Second Brain remains the main product contract and distinct from Themes A/B. Build integration and commercial readiness after/alongside component progress; do not conflate them.
- Continue Medical Cell, Medical Audio, and MediaCell as separate workstreams; deliver their own required artifacts and do not substitute reports for the actual requested CSV/TXT/PNG/code/evaluation outputs.
- For every active lane, list the exact Vinay/Nilesh expectations, current artifacts, missing items, implementation changes, tests, commercial implications, and next dispatch.

## 8. Agent scale, idle agents, and continuous execution

- Target the owner's 35+ worker scale across the 7 active lanes only where actual capacity and runtime support it. Do not invent agent IDs, fake “running” states, or create empty workers to satisfy a count.
- If agents are idle, inspect their task/health, dispatch queued work, restart failed roles, or reassign them to source audit, testing, variants, benchmark comparison, QA, documentation, or integration. Idle is not a valid terminal portfolio state while work remains.
- Continue until deliverables and acceptance criteria are met, the owner changes scope, or a verified capability/resource/legal blocker truly prevents a specific action. Record the blocker and its recovery path; continue independent work.
- “Lifelong continuous” requires a real supervisor/runtime. Implement/verify it where available; otherwise provide a runnable persistence design and state that no live background process is attached to this chat.

## 9. Required artifact-first progress report

For each lane, return:
`OWNER ASK | SOURCE(S) READ | BASELINE | CHANGES MADE | RUN/AGENT/HOST EVIDENCE | ARTIFACT PATHS | TESTS + RESULTS | BENCHMARK COMPARISON | PRIVACY/SAFETY QA | ACCEPTANCE STATE | DEFECTS | NEXT ACTION`

Portfolio statuses must be:
- `ACTIVE_EXECUTING`
- `ACTIVE_REPAIR_AND_RERUN`
- `PARTIAL_DELIVERY_WITH_DISCLOSED_DEFECT`
- `COMPLETED_VERIFIED`
- `OWNER_PAUSED` (only RAG-RL or Vault Vision unless owner explicitly changes it)
- `BLOCKED_SPECIFIC_SUBTASK` (must name concrete blocker, attempted recovery, workaround, and unrelated work continuing)

Never use generic `HOLD`, `WAITING_FOR_OWNER`, `STOPPED`, or `COMPLETED` without the evidence above. **Every failing QA gate triggers repair and rerun, not a stop.**

## 10. Immediate sequence

1. Inventory accessible recent files and the 5 new RX review/benchmark sources; preserve originals and hashes.
2. Read recent WhatsApp messages and replay/transcribe calls; update the source-to-requirement matrix.
3. Run RX-05 image variants + text/OCR in parallel; visually compare and benchmark all five.
4. Dispatch/restart Theme A, Theme B, Second Brain, Medical Cell, Medical Audio, MediaCell L1/L0/worker lanes; recover unreachable hosts/providers and continue via alternatives.
5. Integrate ContextGem/LexNLP/OpenContracts evaluation into Theme A; benchmark actual results.
6. Update implementations, create actual outputs, run tests, repair failures, rerun.
7. Produce the Vinay-ready sample package and a truthful portfolio report with file paths, hashes, evidence, gaps, and next dispatch.

**Final rule:** no protocol-only completion, no fabricated runtime claims, no artificial permission loops, no stopping at a failed gate, and no project declared finished until its required deliverables and evidence are present. The correct response to incomplete work is to execute the next recovery/improvement cycle.


---

# 21 DECEMBER 2026 — VINAY CALL + NILESH MESSAGE: PROJECT-CONTROL UPDATE
**Status:** Append-only stakeholder delta. Preserve the complete original protocol and prior amendments. This update changes dispatch priorities and acceptance focus; it does not claim that any code, deployment, or test has been executed.

## Source record and interpretation discipline

- **Primary source:** Vinay Gahlot call recording dated 20 December 2026, approximately 9:51 minutes. Available automatic transcription recovered to approximately 9:47; some ASR phrases are unclear. The requirements below use only clear/repeated content and flag ambiguity rather than inventing exact wording.
- **Separate source:** Nilesh's message: **“dont focus on ui part because we will do it later. for now just remembed that once contract is uploaded we should see the attributes and its values extracted and from where it is extracted like it should point to the exact location of pdf on right side of screen”.**
- **Separate source:** Nilesh's Video RAG deployment request: **“host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually”.**
- Keep the source, interpretation, implementation decision, and verification evidence distinguishable in the source-to-requirement ledger. Do not attribute Nilesh's requirements to Vinay or vice versa.

## Portfolio and project boundaries

- **ZEE Theme A:** Contract OCR / contract attribute extraction and source provenance.
- **ZEE Theme B:** Video Finder / Video RAG, retrieval and demo.
- **ZEE Second Brain:** Main product contract/integration; neither Theme A nor Theme B is a synonym for the whole Second Brain.
- **MED-RX-05:** Five-prescription OCR/HTR and patient-detail/date removal, as separate tracks; not Theme A and not Medical Cell.
- **Medical Cell, Medical Audio, MediaCell:** remain independent workstreams with their own contracts, deliverables, and acceptance evidence.
- **RAG-RL and Vault Vision:** remain owner-paused. Do not revive them from this stakeholder update.

## Current stakeholder priority adjustment

1. **Theme A and Theme B are the immediate focus for Vinay's requested progress/demo.**
2. Theme A must satisfy Nilesh's explicit upload → attributes/values → exact PDF source-location viewing requirement. UI polish is deferred; a minimal functional source-view/locator is required, not a polished frontend.
3. Theme B must preserve the working Video Finder baseline, produce a demo-ready Video RAG/Finder, and satisfy Nilesh's manual-test deployment request on VaultStack PC with frontend.
4. MED-RX-05 continues under its own protocol and is lower immediate priority for this Theme A/B push. Do not stop it or mix its outputs into contract OCR.

## Theme A — Contract OCR: controlling product requirement

For an uploaded contract, the system must:
1. Extract the agreed attributes/conditions and their values into a structured result.
2. Show each extracted attribute and value clearly.
3. Associate each result with the exact source location in the original PDF.
4. Provide a source locator suitable for verification: document/version identity, page number, exact supporting text, and available span/bounding-box coordinates or equivalent location metadata.
5. In the viewing experience, selecting an extracted result should take the reviewer to or highlight the relevant PDF location on the right-hand side, as requested by Nilesh.
6. Distinguish `PRESENT`, `ABSENT`, `UNCLEAR`, and `UNREADABLE` where the schema supports these states. Do not infer absent values or invent clauses.
7. Keep UI styling/polish deferred until the functional extraction, evidence, and locator contract works. Build only the minimal functional interface needed to demonstrate the requirement.
8. Review the shared purpose-built extraction tool and compare its useful methods against the current baseline; do not replace working code without evidence.

**Evaluation:** Use an agreed/representative contract corpus and reference annotations. Report attribute/value correctness, clause/evidence matching, source page/location correctness, absent/uncertain handling, and end-to-end review success. The call mentions an approximately “90 percent” result, but the transcript does not establish metric, denominator, or test set. Treat it as an unverified stakeholder-reported figure, never a measured system benchmark unless independently defined and reproduced.

**Theme A acceptance:** upload a contract → extract attributes/values → select a result → see the exact supporting location in the original PDF → reviewer can verify it. Evidence includes sample documents, extracted outputs, source locator records, run/test logs, known defects, and demo instructions.

## Theme B — Video Finder / Video RAG: controlling product requirement

Vinay's call indicates that the existing Video Finder is working well and asks to see the built system for a demo. He needs a demo-ready artifact; the immediate task is not a speculative framework rewrite.

L2/L1/L0 must:
1. Identify and preserve the actual working baseline, version, repository, and current capabilities.
2. Make the end-to-end query/retrieval/result path reproducible.
3. Test representative queries and document retrieval relevance, timestamp/segment evidence where supported, latency, failures, and limitations.
4. Prepare a clear demo runbook and ensure the system can be shown from the intended setup.
5. Keep parallel developer implementations separate where the call/message says work is being done separately. Share updates and compare compatible artifacts; do not silently overwrite or merge another developer's code.
6. Fulfil Nilesh's separate deployment request: host Video RAG on **VaultStack PC with frontend and backend** so Vinay can test manually.
7. Confirm actual host health, access path, frontend/backend connection, sample corpus availability, query path, and manual test steps. Deployment is not complete just because code or a plan exists.
8. If VaultStack access fails, record the specific failure, use the documented recovery/alternate/local path, continue independent work, and retain a deployable package. An unreachable host is a recovery incident, not a portfolio stop.
9. Explore improvements only against a specific observed weakness and compare against the baseline on the same test set. Keep or reject variants based on evidence.

**Theme B acceptance:** a real user can access the deployed/demo system, submit a query, receive relevant video results with evidence/timestamps where available, and manually test it. Provide deployment proof, demo steps, run ID, test set/results, failure notes, and honest limitations.

## Control-plane dispatch and execution requirements

- L2 owns source reconciliation, cross-project boundaries, dependency resolution, acceptance evidence, and stakeholder handoff.
- L2 assigns each theme to its responsible L1; L1 appoints the L0 lead; L0 dispatches workers by bounded task with input/output paths and tests.
- Theme A and Theme B must have separate task trees, baselines, run IDs, test sets, and deliverable folders. Integrate only through explicit interfaces.
- Dispatch implementation, evaluation, deployment/recovery, and independent QA in parallel where dependencies permit.
- Every task must state: source requirement, project/lane, baseline, change, execution command/runtime, expected artifact, test/metric, owner/worker, dependency, and next action.
- A plan, protocol, report, claimed worker count, or historical status is not execution evidence. Record actual process/host/run/artifact/test evidence.
- Failed tests trigger repair and rerun. A blocked external dependency isolates only that subtask; all non-dependent work continues.
- No unnecessary owner permission loops for routine reversible execution already authorized by project scope.
- Do not claim `RUNNING`, `DEPLOYED`, `DEMO-READY`, `90%+`, or `COMPLETED_VERIFIED` without corresponding live/runtime or artifact/test evidence.

## Required handoff bundle

For Theme A and Theme B, produce:
- source-to-requirement matrix referencing the call and Nilesh messages;
- baseline/version/repository record;
- working implementation or deployment artifact;
- structured output and sample evidence;
- test set, metrics, run logs, failure cases, and independent QA;
- demo/manual test runbook;
- exact artifact paths and checksums;
- unresolved defects, recovery actions, and next dispatch;
- concise stakeholder update draft grounded in verified status.

## MED-RX-05 priority boundary

The call's prescription-redaction discussion is a separate, lower-priority workstream. Continue its established dual-track protocol without blocking Theme A/B delivery. It discusses removing only specified unwanted prescription content, preserving needed text, avoiding crude blur/white-band/visible patch artifacts, and comparing roughly 7–8 approaches for visual quality. The call acknowledges the absence of a defensible text/redaction benchmark; establish a reference set and metrics before performance claims. Do not relax existing privacy, OCR integrity, or clinical-content QA requirements.
