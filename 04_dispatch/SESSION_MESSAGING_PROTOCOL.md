# Claude cross-session messaging protocol

1. Name the sessions consistently: `VS-PORTFOLIO-ORCHESTRATOR`, `VS-RAGRL-LEAD`, `VS-MEDICAL-DATA-LEAD`, `VS-VAULT-VISION-LEAD`.
2. In Level 1, run `/list-agents` and verify the three project leads are reachable.
3. Send a short `@session` message only after the task packet exists on the shared filesystem.
4. Message format: `New Vault Stack task packet for <project>: <absolute path>. Read the packet and source event, check scope and dependencies, then acknowledge accepted/blocked and return the planned next step. Do not execute anything outside your workspace or packet.`
5. Project lead reads the file and returns acknowledgement in its project workspace and by cross-session message.
6. The L1 orchestrator records delivery state. A send is not an acknowledgement; an acknowledgement is not task completion.
7. If a session is offline, unavailable or not reachable, keep the packet pending and report that fact.

Cross-session messages are notification/control messages, not durable memory and not file transfer. Keep files as the source of truth.
