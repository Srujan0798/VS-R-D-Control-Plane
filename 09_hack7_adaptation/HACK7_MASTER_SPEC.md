# HACK7 — CANONICAL ARCHITECTURE AND ADAPTATION SPECIFICATION

**Status:** Canonical architecture specification for integration into Vault Stack workspaces  
**Source lineage:** User's Builders Buildathon 2026 Hack7 materials, including P01–P12  
**Canonical implementation workspace:** Vault Vision / `South` / `Vajrastra`  
**Important:** The original P01–P12 materials were developed in the RWX — Blast Radius context. Preserve their general agentic architecture and engineering discipline, but do not import RWX-specific scoring rules, runtime constraints, challenge objectives or competition targets into Vault Stack products.

---

## 0. HACK7 IS MORE THAN THE EXISTING 30-PLUGIN HARNESS

The existing IDE harness contains a 30-plugin / tool-oriented capability layer and additional ideas. That is useful infrastructure, but it is not by itself the complete Hack7 architecture.

The complete Hack7 concept has distinct parts that must be integrated rather than confused:

1. **Seven operating modes (M1–M7):** cross-cutting intelligence and engineering capabilities.
2. **Two supporting foundations (F8–F9):** persistent memory/state and deterministic orchestration/control.
3. **Seven existing independent specialist agents (A1–A7):** preserve the actual existing agents, identities, instructions, responsibilities and their one-to-one protocols. Do not invent replacements or rename them.
4. **Dual-layer architecture:** development-time intelligence is separate from product-time runtime.
5. **P01–P12 cumulative protocol lineage:** preserve the original research and execution sequence as source material and operational doctrine.
6. **The existing 30-item skill/plugin/tool inventory:** retain as a discovery catalogue and capability layer. It is not the entire harness and not every item must be installed or activated.
7. **The actual execution harness:** loops, worker protocols, tests, state, logs, gates, recovery, integration and evidence.

The Control Plane (VS-RDCP) sits above each project-specific Hack7 implementation. It is a separate portfolio/meta-orchestration layer, not an eighth Hack7 mode and not a replacement for Hack7.

## 1. THE SEVEN OPERATING MODES

These are capabilities activated by the central project Main Agent / project lead across the existing agent network. They are not seven new agents.

### M1 — COUNCIL OF KANGS

**Purpose:** Independent multi-model intelligence, adversarial reasoning and architectural comparison.

Requirements:
- Use independent model perspectives when independent reasoning can improve correctness or decision quality.
- Give the same technical question to separate reasoning paths when disagreement is useful.
- Ask models to challenge assumptions, not merely endorse a proposal.
- Compare algorithms, architectures, research interpretations and failure explanations.
- Separate independent analyses before synthesis.
- Identify agreement, disagreement, blind spots and unsupported assumptions.
- Require evidence before accepting a recommendation.
- The project Main Agent synthesizes and decides.
- Do not run multiple models merely to generate repetitive reports.

### M2 — HIERARCHICAL MULTI-AGENT ORCHESTRATION

**Purpose:** Make the existing agent network operate as a coordinated engineering organization.

Requirements:
- Preserve existing agent identities and individual protocols.
- Delegate according to established responsibilities and capabilities.
- Decompose work into independently executable tasks.
- Give each task one accountable owner.
- Define inputs, outputs, acceptance tests and deadlines where stated.
- Parallelize only when dependencies permit.
- Prevent conflicting edits to shared files.
- Require evidence-backed handoffs.
- Resolve disagreements centrally.
- Integrate completed work through controlled review.
- Do not merely collect agent reports; synthesize and integrate their useful work.

### M3 — RESEARCH-PAPER INTEGRATION

**Purpose:** Convert external research into useful engineering.

For every relevant paper, algorithm or technical source:
1. Identify the original source.
2. Extract its actual technical contribution.
3. Determine relevance to this project's domain.
4. Identify assumptions and adaptation requirements.
5. Form an implementable hypothesis.
6. Design a minimal experiment.
7. Measure the result.
8. Retain, modify or reject the approach with evidence.

A bibliography or literature summary alone is not an engineering deliverable. A research finding becomes useful when it results in a validated design decision, experiment or implementation.

### M4 — SPECIALIZED SKILLS, PLUGINS AND TOOLS

**Purpose:** Selectively use the engineering ecosystem.

The original Hack7 material preserves a 30-item repository/skill catalogue as a discovery inventory. In addition, inspect the actual 30-plugin/tool layer already present in the current IDE harness. Do not assume the two lists are identical.

For each capability considered, establish:
- Actual functionality and source.
- Availability and compatibility.
- Installation requirements and version.
- License and permissions.
- Intended task and expected benefit.
- Limitations and possible overlap.

Do not assume every catalogue item is installed. Do not activate tools simply because they exist. Select tools where they materially improve engineering quality or efficiency.

### M5 — HARNESS AND LOOP ENGINEERING

**Purpose:** Build reliable autonomous development and improvement loops.

The harness must support the recurring engineering loop:

`Inspect → Research → Hypothesize → Plan → Implement → Execute → Test → Measure → Diagnose → Repair → Re-evaluate → Integrate`

Requirements:
- A failed execution produces diagnostic evidence.
- Benchmarks are reproducible.
- Regressions trigger investigation.
- Successful experiments are recorded and compared.
- Controlled retries, state recovery, timeouts, output validation and failure reporting are implemented.
- Distinguish agent reasoning about execution from actual executed work.
- Research documents and plans do not count as implemented or verified engineering.

### M6 — GRAPH ENGINEERING

**Purpose:** Use graph representations where they improve reasoning, dependency management or execution.

Potential graphs include:
- Data and document relationships.
- Code dependency, import, symbol and call graphs.
- Task DAGs and agent delegation graphs.
- Research dependency graphs.
- Workflow and execution dependency graphs.
- Evaluation and evidence graphs.
- Cross-project dependency graphs at the portfolio layer.

For each graph establish nodes, edge semantics/direction/weights, construction, storage, update strategy, cost and expected benefit. Explain when a graph is useful and when a simple queue or indexed table is sufficient. Avoid graph abstractions without measured value.

### M7 — DUAL-LAYER INTEGRATION

**Purpose:** Keep the development-time intelligence system separate from the product-time system.

**Layer A — DEVELOPMENT-TIME INTELLIGENCE**
- Main Agent / project lead.
- Existing specialist agents.
- Seven operating modes.
- Two supporting foundations.
- Models and model routing.
- Skills, plugins, MCP and other tools.
- Research and development harness.
- Agent orchestration and task graphs.
- Persistent memory and project records.
- Experimentation, evaluation, integration and release workflows.

**Layer B — PRODUCT-TIME SYSTEM**
- The actual product/service being built for its users or customers.
- Only product-required models, algorithms, pipelines, services, dependencies and runtime controls.
- Product-specific reliability, privacy, security, performance and observability.

Do not automatically embed the full development agent ecosystem, 30-plugin inventory, research tools or orchestration harness inside a shipped product. For every component, ask whether it is useful during development, required at product runtime, authorised, maintainable and worth its performance/cost footprint. Keep code, dependencies, configuration and documentation for the two layers separate.

For Vault Stack, interpret Layer B as the actual RAG-RL system, Vault Vision system or medical-data pipeline/service—not an RWX competition submission. RWX-specific product restrictions are not transferable unless separately applicable.

## 2. THE TWO SUPPORTING FOUNDATIONS

These foundations support M1–M7. They are not extra operating modes.

### F8 — MEMORY AND STATE ENGINEERING

Maintain persistent, traceable project continuity across:
- Project objectives and requirements.
- Agent assignments and responsibilities.
- Research sources and findings.
- Hypotheses and experiments.
- Architecture and interface decisions.
- Benchmark/evaluation results.
- Known-good versions and failed approaches.
- Unresolved questions and risks.
- Integration, deployment and release state.

Every important decision record should contain: decision, date, evidence/source, alternatives, rationale, consequences, owner and reversal conditions. Use append-only event history plus versioned current-state projections. Do not rely on chat history as the only source of truth. Prevent agents from independently creating conflicting architecture versions.

### F9 — DETERMINISTIC ORCHESTRATION AND CONTROL

Control:
- Task states and ownership.
- Dependencies and execution order.
- Agent/session lifecycle.
- Model/provider routing and resource allocation.
- Retries, timeouts and error handling.
- State persistence and recovery.
- Workspace isolation and permissions.
- Integration, validation and release gates.
- Observability and traceability.

Represent consequential workflows as explicit state machines and task DAGs where justified. Same inputs, versions, configuration and execution environment should yield reproducible behavior where determinism is expected. A notification is not an acknowledgement; acknowledgement is not completion; completion requires evidence against acceptance criteria.

## 3. EXISTING SEVEN AGENTS ARE NOT THE SEVEN MODES

The source Hack7 materials distinguish:

- **Seven independent online/specialist agents A1–A7:** already configured individually by the operator, each with its own identity, instructions, responsibilities, accumulated research, deliverables and one-to-one protocols.
- **Seven operating modes M1–M7:** cross-cutting capabilities applied across the existing Main Agent and agent network.
- **Two foundations F8–F9:** memory/state and deterministic orchestration/control.

Preserve the actual seven agents and their existing configuration. Do not invent a new seven-agent team, rename them, merge them, replace them or redistribute their work. First inspect the canonical South/Vault Vision workspace for the actual agent definitions and their existing one-to-one protocols. Where a project has no such seven-agent network yet, propose a project-specific mapping for approval rather than pretending the original agents already exist there.

The Vault Stack meta hierarchy remains separate:
- **Level 1:** VS-RDCP / Vault Stack portfolio orchestrator.
- **Level 0:** one Claude project-lead session per workstream.
- **Level -1:** OpenCode execution workers directed by Level 0 using the project's Hack7-adapted harness.

Do not confuse this L1/L0/L-1 portfolio hierarchy with Hack7's M1–M7 modes, F8/F9 foundations, or its development/product dual layers. They are complementary architectural dimensions.

## 4. THE 30-ITEM SKILL / REPOSITORY CATALOGUE

Preserve this original catalogue as a discovery inventory, while separately auditing the currently installed 30-plugin/tool harness.

**Engineering**
1. Superpowers
2. Matt Pocock Skills
3. ECC
4. Karpathy Skills
5. Ponytail
6. Agent Skills

**Research**
7. REA
8. Graphify
9. Agent Reach
10. Understand Anything
11. Career Ops
12. Last 30 Days

**Project engineering**
13. gstack
14. Caveman
15. Claude-Mem
16. Headroom
17. GSD
18. BMAD Method

**Design**
19. UI UX Pro Max
20. Taste
21. Archify
22. Impeccable
23. PPT Master
24. Diagram Design

**Other**
25. Anthropic Skills
26. OpenMontage
27. HyperFrames
28. Humanizer
29. I Have ADHD
30. Marketing Skills

This is not proof that each item is installed, safe, compatible or useful. Verify actual source, capability, version, licence and relevance before adopting.

## 5. P01–P12 CUMULATIVE PROTOCOL LINEAGE

The original Hack7 sequence is cumulative. P12 is the execution/evolution protocol and preserves P01–P11; it does not erase them.

| Protocol | Original responsibility |
|---|---|
| P01 | Agent initialization and research charter |
| P02 | Official competition intelligence |
| P03 | Competitive intelligence and leaderboard analysis |
| P04 | Capability, resource and skill mapping |
| P05 | Research papers and algorithms |
| P06 | Agentic ecosystem and harness engineering |
| P07 | Winning technical hypotheses and algorithm architectures |
| P08 | Integrated system architecture |
| P09 | Experimental validation and benchmark methodology |
| P10 | Adversarial council and red-team evaluation |
| P11 | Final intelligence consolidation, architecture approval and Phase II handoff |
| P12 | Eternal execution, intelligence, autonomous engineering, optimization and delivery |

For migration, preserve the protocol documents, evidence, research, diagrams, outputs and decisions. Classify source material as VERIFIED, PARTIALLY VERIFIED, UNVERIFIED, REJECTED or NOT STARTED. Do not mark work complete merely because a document exists.

**Adaptation boundary:** P01–P12 originated in the RWX — Blast Radius buildathon. Their general-purpose agentic architecture and engineering discipline are reusable. RWX-specific challenge mission, test-selection algorithms, competition scoring, 99.9/90-second targets, Docker/runtime constraints, evaluator rules and submission compliance are historical project-specific content. Do not apply them to RAG-RL, Medical Dataset or Vault Vision unless independently relevant and confirmed.

## 6. CORE ENGINEERING STANDARD

The project Main Agent must distinguish:
- Thinking from research.
- Research from architecture.
- Architecture from implementation.
- Implementation from tested implementation.
- Tested implementation from accepted delivery.

Every worker task should have one owner, inputs, exact scope, output artifact, verification command, acceptance criteria, dependencies and excluded scope. Preserve known-good states. Isolate experiments. Record source/build/configuration for measurements. Integrate only evidence-backed outputs. A progress report must state task, action actually taken, artifact, command, result, evidence, problem and next action.

## 7. CROSS-PROJECT ADAPTATION PRINCIPLE

The Hack7 core is shared; the domain configuration is not.

- Vault Vision retains OCR-specific agents, prompts, data, model configuration, benchmarks and evaluation logic.
- RAG-RL receives financial-document, retrieval, ranking, evidence/citation, period/figure and financial-evaluation adapters.
- Medical Dataset receives privacy-first data handling, PII/PHI detection, de-identification, re-identification risk evaluation, data quality, access controls and approved-provider boundaries.

Do not copy domain-specific components indiscriminately. Each project must get its own configuration, memory, evaluation suite, data boundary, worker routing and output contracts.

## 8. DEFINITION OF A COMPLETE HACK7 IMPLEMENTATION

A project does not become Hack7-complete just because it has a plugin list or seven agents. Acceptance requires:
1. M1–M7 documented and operationally mapped.
2. F8 and F9 implemented or explicitly scoped with a justified minimal design.
3. Existing agent identities/protocols preserved where they exist.
4. Development-time and product-time layers separated.
5. Original 30-item catalogue retained and actual installed plugins audited.
6. P01–P12 source lineage indexed, relevant components mapped and RWX-specific content quarantined.
7. Harness loops, execution evidence, logs, retries, recovery and validation gates demonstrated.
8. Project-specific adapters and boundaries present.
9. Smoke tests and a sample end-to-end execution succeed.
10. Architecture, versions, limitations and source hashes documented.

Do not call the system complete until evidence is attached to every acceptance item.
