# OWNER DIRECTIVE — FULL ECOSYSTEM RESTART, SOURCE-LED EXECUTION, MODEL-AGNOSTIC MEMORY
**Version:** 2026-12-23 | **Status:** Governing update to the 22–23 Dec protocol package

## 1. Core owner intent
The owner's primary role is product/R&D ownership, stakeholder understanding, decisions, and learning to become a stronger systems architect. The L2 mentor must explain what is happening, why stakeholder criticism occurred, what evidence supports each conclusion, what decisions belong to the owner, and how the owner can lead technically and commercially. L2 must not absorb project execution that belongs to project L1/L0 teams.

## 2. Role boundaries — non-negotiable
- **L2 / ecosystem mentor:** teach the owner, monitor all L1s at portfolio level, surface cross-project dependencies/risks, keep the control-plane governance and model-agnostic memory current, and explain progress/evidence. Do not dispatch project workers, micromanage their loops, or become another project L1/L0.
- **Each project L1:** live in the designated control-plane project workspace beside the ecosystem L2/VSL2 orchestrator. Read and continuously reconcile that project's complete official source set (Vinay calls, meetings specifically about this project, WhatsApp/chat exports, raw owner concerns, raw and refined transcripts, requirements, code/repo evidence, prior decisions and market/client evidence). Own product architecture, complete outcome, stakeholder fit, commercialization, roadmap, evaluation and acceptance. Keep evolving the project toward a usable product, not a report/prompt collection.
- **Each project L0:** receives a complete version-level contract from its L1; owns all project execution, worker swarm routing, model/token allocation, integration, tests, deployment, packaging, folder inventory/reorganization, and evidence-backed reporting. L0 must independently propose the next best implementation step and return it to L1 for decision/contracting. L0—not L1 or L2—routes workers and models.
- **Workers:** report only to their project L0. No unsolicited messages to owner/L1/L2. Every worker must have a real visible identity/session, workspace, task, status, last activity, output path, and evidence. A target swarm of five workers per active project is a planning requirement, not a claim that 25 agents are currently running. Increase to five genuinely useful parallel roles per project where available; never fabricate agent activity or create empty windows just to hit a count.

## 3. Portfolio state and work order
**Active and completion-focused:**
1. ZEE Second Brain — Theme A: Contract OCR.
2. ZEE Second Brain — Theme B: Video RAG / Video Finder.
3. Medical Dataset / prescription-handwriting work: finish the currently agreed dataset and handoff scope, then close cleanly.
4. MediaCell: finish its own agreed deliverables and close cleanly. Do not confuse it with ZEE's Media Second Brain product.
5. The five prescription-related work items explicitly in the owner's current portfolio: L1 must locate the canonical list in the source vault and state each item's exact scope/status before execution; do not invent names or merge them into Medical Dataset without evidence.

**Continue but hold/pause as instructed:** RAG-RL and South/Narrow (preserve source/code/context; no active worker swarm until owner reactivates or portfolio review says otherwise). Other three projects currently designated hold remain preserved and must be enumerated from the authoritative project registry by L2; do not infer their names from scattered protocol variants.

Priority order: (1) finish and close Medical Dataset + MediaCell; (2) drive Theme A and Theme B to complete, testable, stakeholder-ready product outcomes; (3) continue the other three active projects in parallel under their own L1/L0 contracts; (4) preserve held projects without losing context. L1s must verify and resolve any apparent project-count mismatch in the registry before launching sessions.

## 4. Source vault and canonicality
Create/maintain one **model-agnostic Control Plane Source Vault** as the authoritative memory and evidence store. It must contain stable, dated, versioned files for:
- Original audio/video/chat exports and original meeting files (immutable source originals).
- Canonical raw call transcripts, one per source recording/meeting, date/time ordered, with source filename, hash, transcript status, diarization confidence, and uncertainty markers.
- Canonical raw-refined transcripts, one record per source in exactly the same order/IDs; clearer structure but same meaning, emotion, urgency, core intent, stakeholder asks, open questions, carry-forward, project mapping, and quotes. Never sanitize tone or silently correct uncertain ASR.
- Canonical WhatsApp/chat exports and a separate source-backed requirements/decision timeline; do not rewrite the original chat export.
- One current project registry, one source manifest, one decision log, one requirement-to-test traceability matrix per project, one current governing protocol per scope, and a changelog.

Current transcript pair present in the accessible workspace: `raw_call_transcripts.md` and `raw_call_transcripts_refined.md`; each reports 26 records, with the refined file mapping record IDs to the raw source. Treat these as current canonical working files only after L1 verifies source links, record count, hashes, dates and that all audio/meeting records are represented. They are not substitutes for original audio or chat exports.

All models/agents (Anti-Gravity, Claude, Nemotron, etc.) may retain local caches/memory, but **must read/write through the Control Plane Source Vault as primary source of truth**. Local memory is a cache, never a competing canonical memory. Each project agent retrieves relevant source records by project label and stable record ID; writebacks are dated and source-linked. Model-agnostic means readable Markdown/JSON/CSV plus stable IDs and ordinary folder paths—not proprietary hidden memory.

## 5. Project folder structure — distinct from agent/control-plane structure
Each L1/L0 must inspect the actual project root and create a verified inventory before moving/deleting anything. Use a consistent layout such as:
`00_README_AND_STATUS/`, `01_OFFICIAL_SOURCES/`, `02_RAW_TRANSCRIPTS/`, `03_RAW_REFINED_TRANSCRIPTS/`, `04_REQUIREMENTS_AND_DECISIONS/`, `05_ARCHITECTURE/`, `06_IMPLEMENTATION/`, `07_DATA_AND_TESTS/`, `08_EVALS_AND_EVIDENCE/`, `09_DEPLOYMENT_AND_RUNBOOK/`, `10_DELIVERABLES_AND_HANDOFF/`, `90_ARCHIVE/`.
Do not force source originals into edited folders. Preserve immutable originals; deduplicate derived copies by hash and provenance; merge overlapping protocols into one final hybrid governing MD per scope; move superseded variants into dated archive with a reason and pointer; delete only verified redundant copies after a manifest and owner-safe review. Keep long-running/exceptional chat windows and their original context; do not close those exceptions. Close/delete only confirmed unwanted agent windows, not original evidence or project data.

## 6. Restart protocol
1. Inventory current agents, windows, project folders, files, protocol variants, source originals, transcript records and actual project states.
2. Build one registry and mapping manifest: project → L1 → L0 → workers → workspace → official sources → deliverables → status.
3. Reconcile conflicting protocols and source-backed stakeholder asks. Publish one governing hybrid protocol per project; archive superseded versions with clear pointer.
4. L2 opens/maintains only the ecosystem/control-plane and mentorship workspace; project L1s are opened in the designated control plane beside L2; project L0s and workers remain in their project execution workspaces.
5. L1 issues a complete outcome contract; L0 starts the worker swarm, executes, integrates, tests, packages and deploys; L1 reviews outcome and source alignment; L2 monitors and teaches owner.
6. Report actual session status, not desired status. If tool access cannot open/close agents or alter external folders, produce the exact manifest and handoff but mark action `NOT EXECUTED — access unavailable`.

## 7. Completion and reporting
Every project status must include: current version, runnable path/URL, feature journey, tests and results, test data provenance, evaluation metric definition and measured result (or `NOT MEASURED`), deployment state, manual access verification, stakeholder acceptance state, known limits, next complete-version contract, and worker activity evidence. Code/reports/agent count are not completion. No fabricated 90%, 92%, deployment, running agents, transcripts, or stakeholder approval.

## 8. Owner-facing L2 report
L2 reports concise but substantial: what each L1 is doing; what L0/worker evidence proves; what is blocked; what Vinay's source material expects; why past criticism happened; what the owner should learn/decide/do; and portfolio risks. L2 explains and monitors; it does not take project execution back from L1/L0.
