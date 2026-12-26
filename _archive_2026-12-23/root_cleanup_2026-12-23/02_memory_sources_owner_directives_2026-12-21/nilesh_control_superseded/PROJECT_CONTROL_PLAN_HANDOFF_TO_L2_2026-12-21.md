# PROJECT CONTROL PLAN — VINAY CALL + NILESH MESSAGE UPDATE
**Date:** 21 December 2026  
**Instruction to project-control L2:** Read this document together with the four updated full protocols in this package. Execute the control plan; do not answer with another summary or protocol-only status.

## 1. Reconcile sources before dispatch
Use the full Vinay call recording/transcript and Nilesh's messages as separate source records. The call ASR is imperfect (recovered to about 9:47/9:51), so do not manufacture wording from unclear passages. Maintain a source-to-requirement ledger with source, timestamp/message, exact ask, project mapping, interpretation, owner, acceptance evidence, status, and next action.

Nilesh source requirements:
- Contract upload should show extracted attributes and values, plus where each was extracted from; selecting an attribute should point to the exact PDF location on the right-hand side.
- Host Video RAG on VaultStack PC with frontend so Vinay can manually test.
- Nilesh also said UI polish is later; prioritize functional extraction and source locator over cosmetic frontend work.

Vinay call:
- Contract OCR output needs greater clarity and matching to the contract/source.
- Video Finder was described as working well; Vinay wants a demonstrable current build and demo.
- Existing separate development/code sharing boundaries should be respected; communicate updates, don't silently overwrite.
- Prescription selective redaction is discussed as a slower/lower-priority task, not a blocker to OCR and Video.
- Approximate “90%” language is not a defined benchmark; do not report it as validated accuracy.

## 2. Project separation
- ZEE Theme A = Contract OCR.
- ZEE Theme B = Video Finder/Video RAG.
- ZEE Second Brain = main product contract, distinct from Theme A/B.
- MED-RX-05 = five prescription OCR/HTR + patient identifier/date removal, two separate tracks; distinct from Theme A and Medical Cell.
- Medical Cell, Medical Audio, MediaCell remain separate.
- RAG-RL and Vault Vision remain owner-paused.

## 3. Immediate dispatch — Theme A
- L2: identify Theme A L1; establish source ledger, baseline and acceptance.
- L1: dispatch L0 for code/repository inspection, extraction implementation, source-location/provenance, and evaluation.
- L0: workers independently inspect current code, shared purpose-built tool, contract schema/source artifacts, then implement/test.
- Must demonstrate: upload PDF → extracted attribute/value → exact source page/span/quote/coordinates → select result and locate/highlight supporting text in PDF right side.
- Minimal functional UI only; defer visual polish.
- Preserve absent/unclear/unreadable states; no invented contract values.
- Test with representative contracts and report extraction correctness, evidence matching and locator accuracy.
- Deliver working code/runtime, sample outputs, source references, test logs, defect list, and demo steps.

## 4. Immediate dispatch — Theme B
- L2: identify Theme B L1, establish current working baseline and deployment status.
- L1/L0: split retrieval evaluation, demo preparation, frontend/backend integration, VaultStack deployment/recovery, and independent QA.
- Preserve baseline; no unnecessary rewrite.
- Test query → relevant video/segment → timestamp/evidence → repeatable result.
- Deploy backend and frontend to VaultStack PC for Vinay's manual test. Verify actual access and health; code copied to host is not deployment proof.
- If remote host fails, log failure, attempt approved recovery/alternate path, continue local test and packaging, and keep deployment subtask open.
- Keep separate developer implementations separate until explicit integration agreement; compare outputs and share updates.
- Deliver runbook, access path, test queries/results, run ID, runtime/host evidence, limitations, and next fixes.

## 5. MED-RX-05 handling
Continue its existing protocol in its own lane, lower priority for this immediate Theme A/B delivery. Keep OCR/HTR and natural patient-detail removal separate. Compare approximately 7–8 selective redaction approaches, preserving non-target clinical text and avoiding crude blur/white bands/visible patches. Benchmark target removal, text preservation, collateral damage and visual quality. No top-tier claims without measured references.

## 6. Project-control operating rules
- Use L1 → L0 → workers. L1 receives scope and acceptance from L2; L0 decomposes and dispatches workers; L2 tracks integration, blockers, evidence and stakeholder handoff.
- Continue independent work in parallel. A failing check means repair/rerun, not artificial hold.
- No permission loops for routine authorized work. Escalate only genuinely consequential/scope-changing/unsafe actions.
- If a host/provider/tool is unavailable, record the exact blocker and recover via available paths; do not let one blocked subtask stop unrelated work.
- Never fabricate agent counts, live process state, benchmark results, deployment, completion, or artifact paths.
- Report artifact-first: what changed, where it is, run ID, tests/metrics, QA, defects, dependencies, next dispatch.
- Create the actual outputs, not only another plan/report. Keep immutable baselines and source history.

## 7. Acceptance / closure
Theme A closes only after source-grounded extraction and exact PDF locator are demonstrable and tested.
Theme B closes only after repeatable retrieval and a real manual demo/deployment path for Vinay are verified.
MED-RX-05 remains independently governed and cannot be declared done from Theme A/B results.
