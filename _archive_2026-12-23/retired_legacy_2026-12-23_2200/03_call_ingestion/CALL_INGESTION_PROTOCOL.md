# Call ingestion protocol

## Input

Accept the transcript JSON in its native format. Do not force Srujan to rewrite or manually classify the call. Preserve the original file and normalize it into the internal event schema.

## Procedure

1. Identify the source file, recording date/time, speakers and transcript format.
2. Parse all content; if transcript segments/timecodes exist, keep them.
3. Separate statements by speaker. Do not merge Vinay's statement with Srujan's response.
4. Extract:
   - facts and contextual updates
   - explicit decisions and agreements
   - assigned ownership and deliverables
   - deadlines (only if stated)
   - technical questions / hypotheses
   - dependencies and resource commitments
   - relationship or working-arrangement updates
   - risks, blockers and unresolved questions
5. Classify each item as `FACT`, `DECISION`, `REQUEST`, `ASSIGNMENT`, `STATUS`, `HYPOTHESIS`, `INFERENCE`, `AMBIGUITY` or `OPEN_QUESTION`.
6. Give each extracted item a source pointer: source filename + timecode/segment ID or quoted short evidence.
7. Compare with the existing portfolio and event log. Detect duplicates and conflicts.
8. Append a normalized event. Preserve historical status and explicit resolutions.
9. Update portfolio projections only according to memory governance.
10. Route project-relevant actions to project outboxes. Mark unaffected projects `NO_CHANGE` in the event report.
11. Notify the correct Level 0 sessions and record acknowledgement status.
12. Produce an integrated call report for Srujan.

## Routing standard

- RAG-RL only receives work for financial due diligence, retrieval, ranking, RAG/RL and relevant shared infrastructure.
- Medical Dataset only receives medical-data preparation, de-identification, data quality, privacy and approved downstream dataset work.
- Vault Vision only receives OCR, Indic-language/document vision and its own harness work.
- Cross-cutting portfolio governance stays at Level 1 unless a project action is actually required.
- Unknown destination = `UNROUTED`, never guessed.

## Idempotency

Compute a source fingerprint (SHA-256) and compare against processed manifests. Do not ingest the same transcript twice. A deliberate re-analysis must be labelled as a re-analysis, not a new call.

## Report

Show the call summary, decisions, assignments, relationship changes, three project routing results, risks, acknowledgement state, and next actions. Do not output a generic summary that loses technical instructions.
