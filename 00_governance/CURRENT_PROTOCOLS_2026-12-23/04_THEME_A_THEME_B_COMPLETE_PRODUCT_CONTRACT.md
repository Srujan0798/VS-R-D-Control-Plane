# THEME A + THEME B — COMPLETE PRODUCT CONTRACT
## Stakeholder requirements, implementation path, tests and release evidence

## Source-backed requirements presently identified
- Nilesh's earlier requirement: after contract upload, display extracted attributes and values, and show exactly where each came from in the PDF, in a right-side source viewer. UI polish was deprioritized; source-linked extraction behavior is core.
- Nilesh's 20 Dec message: “Please host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually”.
- Vinay's 20 Dec call has a previous approximate ASR digest but full transcript review is not confirmed. Its unclear remarks must not be treated as exact metrics or final acceptance.
- Other Vinay calls/messages from 14–17 Dec and any newly available 22 Dec call must be fully source-reviewed and reconciled before finalizing the complete expectation timeline. The source inventory lists accessible recordings; the owner’s current laptop Downloads folder is not directly exposed here.

# Theme A — Contract OCR
## Required user journey
1. Upload a supported PDF and show ingestion state/errors.
2. Parse native PDF text or route scanned pages through OCR.
3. Extract the exact stakeholder-approved attribute schema into typed values.
4. For each field display normalized value, raw source quote, source page, source span/coordinates, confidence/uncertainty, extraction method/model/version and state.
5. Selecting a field opens the exact PDF page in a right-side viewer and highlights source region where geometry is available.
6. Missing, unreadable, ambiguous or unsupported values are explicitly marked; never invent.
7. Export JSON and CSV/table with provenance; preserve document/run hashes and audit trail.
8. Reviewer can inspect and correct output if that is part of current product scope.

## Tests
- native and scanned PDFs; multi-page; tables; repeated/conflicting values; absent clauses; ambiguous clauses; OCR noise; malformed/large PDF; duplicate upload; timeout; schema/type validation; exact page/region locator; highlight alignment; export consistency; deterministic replay; safe file handling.
- Quality metrics only on a defined dataset. Model agreement is a proxy, not independent legal truth. No ungrounded 90% or “top-tier” claims.
- Demo gate: clean install/run → upload representative contract → see attributes/value → click field → exact source PDF view/highlight → export → show failure/uncertainty handling.

## Theme B — Video RAG / Video Finder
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


## Source-review expansion gate (added 23 Dec)

Before declaring either theme ready for Vinay, L1 must trace the full stakeholder record from project start: all accessible Vinay calls, the 2–3 Vinay meetings separately, Nilesh calls/chats, the full Vinay WhatsApp export, owner raw/refined concerns and all relevant project-folder source docs. Build a dated expectation timeline and trace each request to implementation and acceptance evidence. The newest Vinay call is priority input. This is not permission to merge unrelated interview/meeting records into the Vinay call corpus.

Theme A and Theme B must be assessed as real sellable/runnable products, not agent demonstrations or prompt output. Every claimed production capability requires reproducible end-to-end evidence, deployment/reachability verification and a user test path. Owner's urgent fear of another stakeholder reprimand is a constraint for rigorous coverage and delivery discipline—not grounds to claim 100% or flawless without proof.
