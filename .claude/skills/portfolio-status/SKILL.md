---
name: portfolio-status
description: Check project session reachability, open dispatch packets, acknowledgements, returned status and portfolio-level blockers.
---

Read the project registry and current portfolio state. Check the outboxes and returns. If cross-session messaging is available, use `/list-agents` and request a concise status from each reachable project lead. For each missing session, record `unreachable`; for each missing response, record `awaiting`. Do not interpret silence as completion. Write a dated portfolio report. Do not schedule continuous polling or create recurring jobs without Srujan's explicit approval.
