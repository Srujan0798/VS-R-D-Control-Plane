# SPAN EXECUTION PROTOCOL — THEME A + THEME B

**Execution window:** Monday, 21 December 2026, through the owner's evening target.  
**Primary outcome:** Two separate working release candidates that Vinay/Nilesh can inspect and test, with a transparent pass/fail record.

## 1. Current command

This span is an execution window, not a research-only plan. Use the first-priority protocol and L2 Master Contract as governing documents. Theme A and Theme B run concurrently. Do not put one theme behind the other unless a real shared-resource conflict requires serialization.

## 2. Work stages and deliverables

### Stage 0 — immediate dispatch and source coverage

**Owners:** L2 + shared source worker; L1-A and L1-B work in parallel.

Deliver:
- source inventory of all Team A/B calls/chats/charts/ZIPs and existing transcripts since 14 December;
- seven attached call files reconciled by hash, with missing/partial transcripts identified;
- newest 20 December Vinay call transcribed locally and reviewed, if no verified transcript already exists;
- Vinay/Nilesh source-to-requirement matrix, separating verbatim, owner instruction, observation, measurement and inference;
- current repository/branch/commit/runtime inventory for A and B.

Do not wait for this entire stage to finish before running independent baseline builds and tests from already verified requirements.

### Stage 1 — reproduce the known baseline and establish runtime truth

**Theme A:** reproduce the inherited bounded acceptance, direct/scanned route, extraction output, provenance and UI path. Check the source dataset, 168-slot result, current code version and test harness rather than relying only on the old log.

**Theme B:** reproduce the last valid baseline and identify the status of the prior NO-GO experiment. Inventory media/index, backend, frontend, retrieval models, fusion/reranker, timestamp logic, API, ports and deployment state. Freeze the baseline before changes.

Each L1 provides L2 with commit, run ID, input hash, output hash, command, metrics, failing cases and current runtime health.

### Stage 2 — implementation and repair, in parallel

**Theme A critical path:** upload PDF → parse/OCR → typed field extraction → evidence/page/box mapping → structured JSON → result selection → exact page/region on right-side PDF viewer. Add CSV export and audit trail if they do not destabilize the critical user flow.

**Theme B critical path:** media ingestion/index → query → retrieval/fusion/reranking → segment/timestamp output → frontend results → preview/playback. In parallel prepare the VaultStack deployment package and verify host reachability.

Each change must target a measured or reproducible defect. Preserve the known-good baseline and revert any change that degrades the frozen tests without a compensating, measured benefit.

### Stage 3 — independent quality, security and demo tests

Run separate QA for each theme. Include normal, edge, failure and adversarial inputs. Do not let the implementation worker self-certify its own output.

For Theme A, verify exact PDF source selection/highlighting, missing/ambiguous fields, direct and scanned PDFs, tables, repeated values, multi-page clauses, OCR errors, type validity and document-version auditability.

For Theme B, verify relevant retrieval, top-K ranking, clip identity, timestamp/segment accuracy, no-result behavior, duplicate clips, unseen items, frontend/backend integration and actual playback. Test the same frozen query set before/after changes.

For both, test prompt injection in untrusted documents/transcripts/metadata, path traversal, upload validation, access control, logging hygiene, tool permissions and failure recovery.

### Stage 4 — VaultStack deployment and release candidate

Theme B is not ready for Vinay's requested manual test until the frontend and backend are hosted on VaultStack PC and the manual path is verified. Record host identity/alias, port, process, health response, frontend URL/location, backend connection, dataset/index availability, access-control state and restart instructions. Do not publish credentials in the artifact pack.

If VaultStack is not reachable, keep the deployment task in `BLOCKED_WITH_RECOVERY`, continue local integration and package a reproducible fallback deployment. Do not label the VaultStack deployment complete. L2 must record the actual failure evidence and assigned recovery owner.

Theme A also needs a runnable demo path on the agreed runtime: sample upload, extraction, right-side PDF evidence navigation and export.

### Stage 5 — independent release gate and stakeholder pack

L1s submit their release candidates and evidence to L2. L2 independently checks the critical user flows, source traceability, tests, live health and known limits. Release status is set separately for each theme.

Prepare a small stakeholder pack containing:
- what the product does (plain language);
- demo path or hosted endpoint, as actually verified;
- sample input and test steps;
- representative correct outputs and evidence;
- measured results and test set definition;
- known defects/limits and recovery status;
- exact owner contact/decision needed only if a real blocker remains.

Do not send external messages automatically.

## 3. Checkpoint rhythm

- First checkpoint: after initial source matrix, repo/runtime inventory and baseline reproduction.
- Subsequent checkpoints: L1 → L2 every 15 minutes while active, or immediately after a material pass/fail/blocker.
- Worker task checkpoint: on artifact creation, failed test, resource wait, context/tool limit or handoff to another worker.
- Release freeze: by the owner's evening target, stop adding speculative features; focus on fixing release-blocking defects, running final QA and recording the exact release candidate.

## 4. Stop/reassign rules

Stop or reassign a worker when it repeats an experiment without a new hypothesis, returns only narrative status, duplicates another worker's work, waits on an irrelevant dependency, or consumes shared resources without progress. Save its checkpoint and evidence before replacement.

No task is considered complete because it has run continuously. It is complete only when its artifact and acceptance test are recorded.

## 5. Scope exclusions for this span

- No Medical RX-05 or prescription image work in these two execution trees.
- No MediaCell output work.
- No Vault Vision or RAG-RL reactivation.
- No Second Brain integration work unless required to preserve an interface boundary for A/B.
- No cosmetic UI redesign. Build only the functional surface necessary to satisfy exact provenance and manual testability.
- No unbounded comparison of models or frameworks. Research is accepted only when it changes a concrete decision or produces a comparative measurement.

## 6. End-of-span status

Report Theme A and Theme B separately as `COMPLETED_VERIFIED`, `PARTIAL_DELIVERY_WITH_DISCLOSED_DEFECTS`, `ACTIVE_REPAIR`, or `BLOCKED_WITH_RECOVERY`. A full completion claim requires every applicable gate in file 03, including deployment/manual testing where required. An incomplete gate must have a named owner and concrete recovery task.

## 7. 20 December call-specific execution correction

Use the prior recovered transcript digest before making design choices:

- Theme A: make OCR results clearer and faithfully tied to the contract source. Preserve attribute/value grounding and exact PDF provenance. Treat the call's approximate “90%” wording as unvalidated context until the denominator, corpus, metric and grading procedure are recovered.
- Theme B: Vinay said the existing Video Finder was working well and wanted a demo of the work already built. Freeze and reproduce that baseline first. Prioritize demo reliability, full flow, and known-defect closure; do not replace the stack without an evidenced benefit.
- Keep other developers' independent work separate; share status and compare after both implementations are reviewable.
- Do not pull prescription-redaction into either theme's worker queue.

The 20 Dec MP3 has a prior ASR recovery record to approximately 9:47 of 9:51, but the complete transcript file must still be located and hash-verified. Current Descript retry was blocked by insufficient media minutes; local project ASR is the continuation route.

