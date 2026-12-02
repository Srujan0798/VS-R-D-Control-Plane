---
name: dispatch-projects
description: Validate and dispatch approved task packets to the correct Level 0 project-lead Claude Code sessions.
argument-hint: <packet-id-or-all-ready>
---

Read the packet(s), verify scope, source evidence, exclusions, acceptance criteria and approval gate. Reject packets that cross project boundaries or ask for unauthorised actions. Write packet files first. Use `/list-agents` to verify session availability. Send a concise message to the exact named session using `@` mention when supported, naming the absolute packet path and requesting acknowledgement. A cross-session message does not attach the file; the recipient must read it. Record `notified` only after a successful send and `acknowledged` only after the recipient confirms. Otherwise retain `pending`.
