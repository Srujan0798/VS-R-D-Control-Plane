# HACK7 + MODEL-AGNOSTIC HARNESS — CONTINUOUS EVOLUTION CONTRACT
## 2026-12-27 | Always-on parallel systems lane

## Purpose
Evolve the owner's Hack7/harness into a portable, auditable agent operating system that can adopt the best verified methods, skills, plugins, tools, models, memory and orchestration patterns without becoming a frozen “30 plugins” list or a vendor-locked prompt. It should make agents reliably execute work, preserve owner intent, coordinate projects, test their own claims, and improve commercial/product outcomes. The term Hack7 is owner-defined; preserve the existing source meaning and map all named modules to evidence rather than inventing an assumed expansion.

## Core architecture (capability contracts, not vendor branding)
1. **Owner-intent ingestion:** raw text, concern, emotional urgency, call/chat, stakeholder need, attachments, and prior decision captured with source ID/date. Keep verbatim source and normalized representation side by side.
2. **Intent & priority graph:** concern → objective → customer/user → constraints → acceptance criteria → task → dependency → evidence → decision. Preserve contradictions, repeats, emotional intensity, and urgency; deduplicate only as linked duplicates, never erase repeated owner concerns.
3. **Model-agnostic cognition router:** choose model/tool based on task, benchmark, privacy, cost, context, latency, licensing, local GPU availability, and reliability. Provider adapters are replaceable; routing and memory are not coupled to a specific model.
4. **Memory vertebrae:** portable source/decision/project/task/eval memory; Git-backed append-only history, provenance, retrieval, semantic graph and compaction rules. Separate stable memory, active working state, raw source archive, ephemeral scratch, and sensitive data. Never treat summaries as full source.
5. **Control plane / hierarchy:** L2 owner proxy sets priorities and resolves conflicts; L1 owns outcomes/project contracts; L0 coordinates execution and dependencies; workers specialize in implementation/research/evaluation/review. Assignments have unique IDs, owner, scope, expected artifact, test, deadline/priority, dependencies and escalation condition.
6. **Orchestration & agent reach:** parallel dispatch, queue, work stealing where safe, resource quotas, dependency DAG, checkpointing, retries, timeouts, cancellation, and idempotency. Agents should operate across available project contexts only with granted access; don't claim access beyond the runtime.
7. **Tool/skill/plugin registry:** discover, inspect, version, permission, license/security review, sandbox, evaluate, and register capabilities. Prefer tested, task-relevant skills/plugins; no blind mass install. Record input/output contract, secrets policy, dependencies, cost, failure modes, and rollback.
8. **Execution environment:** isolated workspace/container, approved filesystem/network/SSH/GPU access, branch/worktree discipline, artifact storage, environment manifests, secrets manager, and audit log. Safe default: no production write or external message without explicit authorization.
9. **Evaluation & verifier layer:** task-level acceptance tests, source-citation checks, unit/integration/e2e tests, regression suites, model evals, independent reviewer, claim-evidence alignment, and anti-hallucination gates.
10. **Self-improvement loop:** observe failures → classify root cause → research candidate fix → create small change → run regression/ablation/security tests → independent review → integrate behind version/flag → monitor → rollback if regression. No self-modification directly into production without gates.
11. **Commercial/value layer:** product milestone → demo/pilot → user feedback → reliability/quality/cost proof → customer acceptance → value and ROI evidence → next deliverable/contract discussion. Never promise revenue, contract size, or customer success as guaranteed.
12. **Human control and observability:** live task map, blockers, source ledger, model/tool usage, run logs, resource budget, decisions, eval results, artifact paths, and stop/rollback controls.

## Hack7 evolution backlog (map to the owner's existing seven hacks/modules)
Do not rename or redefine owner-defined Hack7 elements until the original sources are inspected. For each existing hack/module create a row with: exact source label; intended mechanism; current implementation; evidence/path; maturity; dependencies; security/privacy/license risk; benchmark; gap; next patch; owner. Then evolve across:
- intent preservation and emotion/urgency-aware priority
- autonomous decomposition and clarification policy
- cross-project context and source provenance
- memory portability/model agnosticism
- agent hierarchy, swarm scheduling and duplicate-work prevention
- skill/plugin discovery and safe integration
- tool reach and secure environment access
- reasoning/math/paradox/verification capability where measurable
- research-to-implementation conversion
- continuous evaluation, regression and self-repair
- project/product pipeline and commercialization loop
- observability, interruption recovery, and truthful status reporting

## Research cadence and output requirements
- **Daily:** current task blockers, recent model/tool/skill/plugin updates, product failure signals, quick experiments. Only integrate urgent/high-value findings.
- **Weekly:** scan public sources/GitHub/release notes/community use cases; compare 3–5 high-fit candidates; run benchmarks; submit tested upgrade or evidence-based rejection.
- **Monthly:** architecture review, model-agnostic portability check, security/license audit, skill/plugin pruning, memory/continuity audit, performance/cost and customer-value review.
- Research window should include last 30 days when owner asks; include older seminal methods only if they are essential context. Record source/date/version/license and explain why it matters.
- Every research task outputs: problem/use case; primary sources; candidate methods; fit/gap; runnable experiment; measured result; risks; integration patch/PR or rejection; regression evidence; next research question. A link list or summary alone is not completion.

## Candidate integration gate
`DISCOVERED → SOURCE/CLAIM VERIFIED → LICENSE/SECURITY REVIEW → FIT ANALYSIS → REPRODUCIBLE BENCHMARK → SANDBOX PROTOTYPE → REGRESSION + PRIVACY TEST → REVIEW → VERSIONED INTEGRATION → MONITOR/ROLLBACK`
Any failure blocks promotion. Keep API keys, footage, client documents, PHI/PII and customer data out of third-party APIs unless approved and contractually/policy permitted. Prefer local inference for confidential material where feasible; document trade-offs.

## Required live checks
- Confirm whether Hexam harness, Hack7 modules, plugins, skills, agent runtime, model router, memory/Git system, GPU access, SSH, and project workspaces exist in the actual environment. Find exact paths/versions and test each capability safely.
- Do not state “we have this harness” based on owner mention alone. Mark `source-mentioned / runtime-unverified` until command/path/behavior is confirmed.
- For each claimed agent: task ID, session/process ID, worktree, last heartbeat, artifact, test output, and next action. No fake swarm.
