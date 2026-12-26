# THEME A + THEME B — COMPLETE PRODUCT CONTRACT
## Stakeholder requirements, implementation path, tests and release evidence

## Source-backed requirements presently identified
- Nilesh's earlier requirement: after contract upload, display extracted attributes and values, and show exactly where each came from in the PDF, in a right-side source viewer. UI polish was deprioritized; source-linked extraction behavior is core.
- Nilesh's 20 Dec message: “Please host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually”.
- Vinay's 20 Dec call has a previous approximate ASR digest but full transcript review is not confirmed. Its unclear remarks must not be treated as exact metrics or final acceptance.
- Other Vinay calls/messages from 14–17 Dec and any newly available 22 Dec call must be fully source-reviewed and reconciled before finalizing the complete expectation timeline. The source inventory lists accessible recordings; the owner’s current laptop Downloads folder is not directly exposed here.

# Theme B — Video RAG / Video Finder
## Required user journey
1. Host full frontend and backend on VaultStack PC for Vinay’s manual test, as required by Nilesh's 20 Dec message.
2. User enters query; backend searches the configured video corpus using actual implemented retrieval route.
3. Results show video identity, rank/relevance, clip/segment timestamp, evidence/preview and opening/playback action.
4. Timestamp must identify relevant segment; if localization is approximate, represent that honestly.
5. Include no-result, unsupported query, backend-down and loading/error states.
6. Provide manual tester URL/access path, sample queries, expected behavior, corpus scope, limitations, feedback path and restart/health instructions.

## Tests and release gate
- frontend-to-backend request/response, corpus/index integrity, relevant retrieval, ranking, timestamp/segment localization, preview/playback, paraphrase and hard queries, no-result, duplicates, unseen media, missing metadata, boundary timestamps, latency, service restart, remote reachability and access/security.
- Use frozen evaluation queries and documented metrics (Recall@K, MRR/nDCG, timestamp overlap/error where appropriate); no fabricated results.
- Verify VaultStack host, running services, frontend route, backend connectivity, corpus availability, health endpoint and external/manual access. Copying code or a local-only demo is not deployment.
- Preserve known-good baseline; test every change and revert regressions unless measured gains justify them.

## Each theme’s release bundle
Runnable implementation and setup; version/commit; exact run/test commands; data/test-set identity; result logs; pass/fail acceptance mapping; demo path; deployment status verified; runbook/recovery; known limitations; measured quality; cost/latency; commercial/user workflow assessment. L1 signs off only on evidence and source-aligned acceptance.
