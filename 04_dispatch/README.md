# Dispatch outbox

One packet per project per genuine project-impacting assignment/decision. Use the JSON schema and `../07_templates/project-task-packet.template.md`.

Write files before notifying Claude sessions. Never send a vague "here is the call, do everything" message. Project leads receive only their packet plus the shared source event path when needed.

**Status convention:** the project-inbox packet is the frozen execution artefact whose hash proves what the lead executed. The CP outbox carries current delivery/verification state. Their `delivery_status` and `acknowledged` values may therefore differ intentionally: an inbox can remain `pending`/`false` while the outbox and `delivery_log.jsonl` record `verified` or `verified_with_open_findings`. Do not rewrite a frozen inbox merely to make its status look current; append status history in the delivery log instead.
