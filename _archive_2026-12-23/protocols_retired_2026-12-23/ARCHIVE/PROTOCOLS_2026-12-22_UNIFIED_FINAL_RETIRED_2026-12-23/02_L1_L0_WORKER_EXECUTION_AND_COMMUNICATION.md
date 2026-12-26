# L1 / L0 / WORKER EXECUTION, VISIBILITY & COMMUNICATION CONTRACT

## Fixed hierarchy

- **L2 (ChatGPT / mentor):** trains the owner in systems architecture and monitors L1 contract quality and evidence. It does not impersonate project bosses, duplicate L1 loops or claim to have dispatched/observed agents it cannot access.
- **One L1 per project/theme:** stays in the shared control plane with access to authorized source corpus (calls, transcripts, WhatsApp, owner raw/refined records, project files, memory, protocols and evidence). Continuously re-reads source context, maintains product direction, stakeholder fit, architecture, acceptance gates, commercial path and next version contract. L1 is accountable for the whole product outcome, not merely research or dispatch.
- **One L0 per project/theme:** resides in its dedicated project execution workspace. Receives one complete version/acceptance contract from L1 and orchestrates its dedicated workers. Owns integration, build/run, end-to-end testing, deployment, packaging, evidence, runbook and known limitations.
- **Workers:** reside in the dedicated project workspace and report to L0 only. They execute implementation/research/test/structure tasks, not stakeholder-facing boss loops.

## Work cycle and contact rules

1. L1 issues a single cohesive **complete-version contract**: outcome, source references, scope, architecture constraints, acceptance criteria, deliverables, test plan, deployment target, deadline/priority, failure recovery and reporting format. Do not dispatch a chain of tiny unrelated tasks.
2. L0 decomposes internally, assigns workers, runs continuous build → integrate → test → fix → deploy → verify loops. Workers communicate to L0; L0 integrates their outputs.
3. L0 returns to L1 only with a completed version, evidence-backed status, or an urgent blocker requiring a decision. No repetitive status spam. Escalate security/access/destructive risk immediately.
4. L1 reviews the delivered version against source-backed acceptance, then issues the next version contract. It must not keep L0 in a constant micro-task loop.
5. If L0 disappears/fails, L1 owns recovery and can reassign execution; it does not falsely report completion.
6. L1 should not be overloaded with worker notifications. L2 should not be used as an execution substitute.

## Worker visibility requirement

The owner must be able to see actual agent/session identifiers, assigned role, project workspace, current task, start/last activity, outputs/logs and status. A protocol saying “3 workers” is not proof that three workers are running. The L1/L0 must provide a live roster from the actual orchestration/runtime. If runtime state is unavailable, report `not observable` and provide the required manifest—never fabricate a running roster.

## Dedicated project structure vs shared control plane

- L1s and L2 remain in the shared control-plane context and can read all authorized source and project evidence.
- Each L0 and its workers operate in a project-dedicated workspace with that project's code/data/contracts.
- Project-specific artifacts are stored in their project folders; shared source transcripts and governing protocols remain in the authorized control plane/source repository and are referenced by stable paths/IDs.
- Project L0s must not be restricted to only the project folder if a source contract requires shared-control-plane context; L1 provides the relevant source packet and stable references.

## Version completion report

`version_id | requirement/evidence IDs | code/repo commit | implemented scope | test commands/results | end-to-end status | deployment host/URL verification | demo steps | artifacts/paths | known limits | unresolved blockers | commercial/user fit | next-version recommendation`
