# Monitoring protocol

## Event-driven checks

Run a portfolio check:
- after each call ingestion;
- when a project lead reports a blocker or completion;
- at the start of a Level 1 session;
- when Srujan explicitly asks for a status check.

Check for: new packets, acknowledgements, stale accepted tasks, blocked items, dependencies, scope conflicts and missing evidence.

## No uncontrolled autonomous poking

Do not repeatedly message project sessions, create background loops or run daily schedules during initial setup. First validate one end-to-end cycle. Later, Srujan may approve a bounded daily check (one status request per project, at a defined local time, with rate limits and quiet hours).

## Completion criteria

A task is complete only when the project lead supplies evidence against the packet's acceptance criteria and the Level 1 control plane records the result. Do not infer completion from a session going idle.
