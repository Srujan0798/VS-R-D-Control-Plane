# Memory model

The memory is deliberately split into:

- `sources/`: immutable raw call transcripts, transcript metadata and source manifests. Keep original bytes unchanged.
- `events/`: normalized, dated event records with evidence references.
- `../01_portfolio/`: current-state projections, updated only with provenance.

Use append-only events. Never delete or silently rewrite a past event. Correct a mistake by appending a correction event that points to the superseded record. Keep a `memory_change_log.md` for every projection change.

Do not store patient-level data or raw medical records here. Only record project-level metadata and approved, non-identifying operational context.
