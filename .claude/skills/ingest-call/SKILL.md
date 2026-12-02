---
name: ingest-call
description: Ingest a new Vault Stack call transcript, update evidence-backed portfolio memory, route project impacts and notify project-lead sessions.
argument-hint: <transcript-file-path>
---

Follow `03_call_ingestion/CALL_INGESTION_PROTOCOL.md` exactly.

Input transcript: `$ARGUMENTS`

Do not begin project implementation. Preserve source bytes, normalize the event, append history, create separate project packets, notify only relevant sessions, collect acknowledgements where possible, and write an integrated report. If the transcript path is missing or ambiguous, stop and ask for the exact file. If a decision or owner is ambiguous, mark it unresolved; do not guess.
