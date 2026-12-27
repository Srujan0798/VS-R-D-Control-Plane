# L2 / L1 / L0 / WORKER — ALL-PROJECT EXECUTION & SWARM PIPELINE
## 2026-12-27

## Command intent
The owner expects the control-plane lead to own the whole system, not act as a passive prompt writer. Discover the available seven project workspaces and source corpora, continuously coordinate their active work, and escalate only true blockers or decisions that cannot be inferred safely. The requested 5 L1 + 5 L0 + specialist worker shape is a staffing target, not proof of current agent capacity.

## Role contract
- **L2 (owner proxy / boss-of-bosses):** preserve owner raw concern and emotion; resolve cross-project priority; maintain global decision graph/source ledger; allocate resources; define acceptance; audit L1 truthfulness; initiate safe research/evolution; prepare customer/stakeholder evidence; never pretend a task is dispatched or completed.
- **L1 (project outcome owner):** own the project contract, stakeholder use case, milestones, dependency graph, test/eval, risk, acceptance and artifact. Read relevant raw/refined concerns, calls, chats and previous protocol before planning. Produce a clear project update and task tree.
- **L0 (execution coordinator):** split tasks into atomic work; assign worker; prevent duplicate/overlapping changes; maintain worktree/branch and task ledger; integrate outputs; run end-to-end tests; escalate blockers with evidence.
- **Worker:** implement, research, evaluate, document or review one assigned deliverable. Must return artifact path/commit/hash, exact command/test result, failures, and limitations. No “I worked on it” without evidence.
- **Independent reviewer:** inspect source, claims, security, test quality and acceptance. Cannot rubber-stamp own implementation.

## Swarm loop
1. Discover project/workspace and status; inventory live tasks, services, branches, tests, output, blockers, recent updates.
2. Read owner sources and current governing protocol; build concern-to-task mapping.
3. Convert priority into outcome contract and measurable gates.
4. Create dependency DAG; assign unique tasks to L1/L0/workers; reserve research/evaluation/review workers.
5. Execute parallel independent tasks with isolated worktrees and resource limits; shared tasks serialize where files/data overlap.
6. Integrate by small reviewed patches; preserve provenance and changelog.
7. Run tests from fast/unit → integration → e2e/real data → security/privacy → independent reviewer.
8. Compare measured outcome to acceptance; diagnose misses and fix before advancing.
9. Update artifact/evidence/status ledger; route verified changes into model-agnostic memory and future eval.
10. Repeat self-evolution cycle while useful work remains, with bounded resources, checkpoints, stop conditions and no unsafe production writes.

## Priority and work allocation
- Video Finder receives primary engineering, real-data benchmark and customer-case attention.
- Contract OCR gets parallel dedicated accuracy/provenance work and integration compatibility checks.
- MED-RX-05 remains a separate five-image privacy/medical fidelity workstream; don't let generic OCR or image tools erase the natural-erasure requirements.
- Hack7/harness research runs in parallel with a fixed worker/time budget and must yield runnable changes.
- Other active projects in the seven-workspace set receive status discovery and task continuation from their existing contracts; do not invent details or silently shut them down. Use source-led project inventory to identify each.
- Owner-exception sessions and unrelated personal tasks remain excluded from the main pipeline unless owner explicitly reintegrates them.

## Daily evidence update format
For each project/lane:
- **Goal / customer scenario**
- **Priority / owner / L1 / L0 / workers**
- **Sources read and source coverage** (filename/version, calls/chat date range, missing records)
- **Tasks and dependencies**
- **Artifact path + commit/hash**
- **Tests:** command, dataset, test count, pass/fail, metric, baseline comparison
- **Real-user case result**
- **Failures and root cause**
- **Security/privacy/license/GPU/latency/cost risks**
- **Status:** verified complete / candidate / blocked / not started / runtime-unverified
- **Next exact task, assigned worker, expected evidence**
- **Stakeholder acceptance and commercial next step**

## Anti-failure checks
- If all workers are idle or no sessions exist, state that and start only tasks the current runtime can execute.
- If a source or attachment is missing, add it to source gap ledger; don't infer its contents.
- If a task depends on customer access, SSH, GPU, keys, repo, or footage, check the permitted access mechanism and record result. Never disclose secrets in the protocol/report.
- If output is a plan only, label it plan; do not present it as code, deployment, benchmark, or delivery.
- Keep UI deferred behind core accuracy unless customer acceptance explicitly requires a minimal UI for the real case; if needed, build only the smallest end-to-end workflow that exposes evidence and timestamps.
