# SPAN EXECUTION PROTOCOL — 2026-12-17 TO 2026-12-21
**Version:** Evidence-integrated update  
**Scope:** Multi-session execution across the stated span  
**Governing contract:** `L2_MASTER_EXECUTION_CONTRACT_2026-12-17.md`

## 1. Span objective

By the end of Dec 21, establish verified closure or an explicit owner-approved hold for the immediate Medical Dataset and MediaCell handoffs; complete source-grounded requirements/status reporting for Nilesh and Vinay; and move ZEE Theme A and Theme B forward through independent, supervised execution with reproducible evidence.

This is a multi-day horizon—not a daily checklist copied forward. Each session updates progress, dependencies, and next actions while preserving the span goal.

## 2. Workstreams and scope boundaries

### W1 — Medical Dataset handoff
- Finish prescription redaction and handwritten OCR fidelity work.
- Keep redaction preservation QA distinct from OCR transcription QA.
- Assemble output files, source/output mapping, method, QA, uncertainty/failure list, and handoff report.
- Mark complete only after files exist, are reviewed, and package inventory matches them.

### W2 — MediaCell handoff
- Consolidate the actual requested output, including CSV deliverables where specified.
- Validate schema, completeness, provenance, duplicates, and readability.
- Keep MediaCell distinct from Medical Dataset, Medical Cell, ZEE Second Brain, and ZEE Theme A/B.
- Once handoff readiness is verified, honor the relevant stop/hold instruction.

### W3 — Stakeholder source reconstruction and report
- Reconcile Nilesh/Vinay calls, transcripts, WhatsApp, ZIP, prior decisions, repo state, and owner directives.
- Preserve verbatim requirements separately from interpretation.
- Produce a report containing: what stakeholder asked for; our understanding/approach; current status; completed evidence; gaps/failures; deliverables to provide; dependencies; and recommended next steps.
- Include source references and timestamps when available.
- Do not make a stakeholder handoff claim from a partial or unverified source set.

### W4 — ZEE Theme A
- Maintain its own L1, L0, and workers.
- Advance document/contract attribute-value extraction and exact PDF provenance.
- Validate extracted values against source and location links against the source PDF.
- Focus backend accuracy/provenance before UI polish.
- Record measured test results and accepted/rejected cases.

### W5 — ZEE Theme B
- Maintain its own L1, L0, and workers.
- Derive scope from actual Nilesh/Vinay sources and ZIP; do not infer feature scope from the theme name.
- Continue independent research/implementation; Nilesh's repository or collaboration is not a blocking dependency.
- Separate baseline/demo results from proposed next-stage enhancements. Do not present proposed fusion/reranking/model ideas as proven improvements until tested on a valid held-out set.

### W6 — L2 workflow reliability and memory
- Use raw/refined project memory and current source records; keep new facts traceable.
- Repair recurring workflow failure modes: stale context, project conflation, bosses becoming passive, workers not reporting, planning instead of execution, unsupported completion claims, and loss of raw owner concerns.
- Maintain a clean session/agent inventory. Retain active L1/L0, verified productive workers, L2, and a small justified set of historical/context sessions. Do not delete sessions or source records merely because they look old; back up, classify, and verify retention first.

## 3. Milestone gates

### Gate A — Source and scope verified
- Latest available calls/transcripts, WhatsApp, ZIP, protocols, raw/refined memory, project outputs, and repo state inspected or listed as unavailable.
- Requirements mapped to project/workstream.
- Conflicts resolved by chronology and explicit correction; earlier decisions retained as history.
- Evidence labels used: owner directive, stakeholder verbatim, observed source, measured result, implementation record, inference, hypothesis, unknown.

### Gate B — Delegation and live execution
- Each active workstream has a named/identified L1 and L0, assigned workers, task packets, output paths, acceptance criteria, and reporting schedule.
- L1 actively supervises L0; L0 actively coordinates workers.
- Stalled/failed agent triggers bounded re-dispatch or failover, not silent termination.
- L2 performs coordination, review, cross-project integration, and accountability—not routine worker labor by default.

### Gate C — Artifact completion
- Required output artifacts exist and are readable.
- Tests/QA are recorded.
- Input/output provenance is preserved.
- Failures, uncertainties, limitations, and missing items are explicit.
- A report or protocol alone is not treated as project completion.

### Gate D — Handoff readiness
- Stakeholder request mapped to actual deliverable.
- Package inventory matches files.
- Verification evidence included.
- No unauthorized external communication or publication.
- Owner can inspect what is ready, what is not, and why.

### Gate E — Span close
- Every workstream is `VERIFIED_COMPLETE`, `PARTIAL`, `BLOCKED`, `OWNER_HOLD`, or `UNVERIFIED`.
- Each incomplete item has a reason, evidence, next action, and accountable agent.
- Span report carries forward to the next span/session without losing owner concerns or project boundaries.

## 4. Session rollover rule

At each session end:
1. Capture newly stated owner concerns and decisions in their raw meaning before normalizing.
2. Record source updates and what was actually read/processed.
3. Update workstream status from evidence, not recollection.
4. Reconcile Today protocol; update this Span protocol only for changes affecting its horizon, milestones, dependencies, or deliverables.
5. Update L2 Master only for durable, cross-project workflow or governance changes.
6. Produce next-session queue with exact task, owner, output, test, and dependency.
7. Keep completed, failed, superseded, and unverified work distinguishable.

## 5. Priorities and holds

- Immediate Medical Dataset and MediaCell work is completion/verification/handoff, not indefinite new research.
- ZEE Theme A and Theme B remain separate active workstreams.
- RAG-RL and Vault Vision remain stopped/paused as previously directed; do not revive from stale schedules.
- Do not stop Theme B or block Theme A/B on future collaboration.
- ZEE Second Brain core requirements/architecture remain separate from Theme A/B implementation details.
- Patient-sensitive content remains under appropriate local/authorized handling; G-PHI restrictions remain in force.

## 6. Span reporting cadence and format

Maintain a single evidence-linked ledger with:
`Workstream | Objective | Stakeholder/owner source | L1 | L0 | Workers | Current status | Outputs | Tests/QA | Blockers | Next action | Evidence path | Last updated`.

At every major checkpoint report:
- Verified progress since previous checkpoint.
- Artifacts produced and paths.
- Test/QA evidence and outcomes.
- New concerns or scope changes.
- Blockers and decision requests, only when truly necessary.
- Next dispatches and expected outputs.

## 7. Non-negotiable quality rules

- No fabricated call transcripts, source details, file paths, metrics, or test results.
- No premature “completed” status.
- No mixing similarly named projects.
- No losing owner concerns while compressing raw/refined memory.
- No deleting historical records without safe retention and backup.
- No endless protocol drafting in place of implementation.
- No claims of unattended overnight execution or global laptop access unless the runtime genuinely supports it.

**Span success is verified deliverables, traceable decisions, active hierarchy, and clear handoff—not activity volume or polished status language.**
