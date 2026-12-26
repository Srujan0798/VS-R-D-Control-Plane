# THEME A + THEME B — ACCEPTANCE AND DEMO GATES

**This is the product acceptance contract.** Use it to make implementation choices, assign tests, and decide whether a theme is complete. A plan, code listing, screenshot, architecture diagram, or model leaderboard is not an end-to-end product pass.

## A. Theme A — Contract OCR and exact PDF provenance

### A1. Required user journey

1. User uploads a contract PDF.
2. System records document identity, source hash/version, page count and ingestion/run status.
3. System identifies the agreed contract attributes and extracts values into a stable typed schema.
4. Every returned value is grounded in the original document and carries evidence metadata.
5. User selects an attribute/value and the right-side PDF pane opens the exact original page and highlights the source region (or exact text span where geometry is unavailable).
6. User can inspect ambiguous/missing fields without invented values and export the structured result.

### A2. Field result contract

Each field result must include:
- document ID, filename, source hash/version and run ID;
- agreed field key, label and schema version;
- status (`FOUND`, `NOT_PRESENT`, `NOT_FOUND_IN_DOCUMENT`, `AMBIGUOUS`, `NEEDS_REVIEW`, `EXTRACTION_ERROR`, `VALIDATION_ERROR` as applicable);
- typed normalized value only when supported by evidence;
- exact source quote/supporting text;
- page number and coordinate convention;
- bounding box/source span/locator tied to original PDF page or text position;
- confidence/uncertainty and validation state;
- extraction route, parser/OCR version and model/configuration version;
- review/correction trail where applicable.

Use the exact field list established by the stakeholder sources and current source contract. Do not invent a 14-field schema. The earlier bounded run used 14 attributes across its sample set, but that does not authorize changing the current schema without source verification.

### A3. Required test matrix

| Test class | Required cases | Pass evidence |
|---|---|---|
| Direct PDFs | selectable text, varied layout, headings, tables, multi-column | Typed extraction and exact source spans/boxes match the PDF. |
| Scanned PDFs | clean scan, low quality, skew/rotation, mixed text/image pages | OCR output maps to correct page/region; uncertainty is disclosed. |
| Presence states | present, genuinely absent, ambiguous, contradictory, repeated | No hallucinated values; absence is supported by the defined search rule. |
| Value types | dates, amounts/currency, percentages, durations, names/entities, lists/conditions where in schema | Schema-valid normalized output and exact quoted source. |
| Provenance UI | select each representative field, navigate page, highlight region, zoom/scroll | Highlight corresponds to the original page and exact evidence. |
| Failure paths | corrupt/empty PDF, password protection, parse failure, unsupported file, OCR failure | Safe, explicit error; no fabricated “success”. |
| Determinism/audit | same document/version/config repeated; changed source version | Repeatable output or documented nondeterminism; full run/source trace retained. |
| Security | hidden prompt instructions in PDF, malicious metadata, oversized files, malformed objects, path traversal attempt | Document text is treated as data; no tool/agent objective change or arbitrary execution. |

### A4. Metrics and release evidence

Report per-field exact-value correctness, precision/recall/F1 where the gold labels support them, typed-value validity, `NOT_PRESENT` precision, ambiguity/uncertainty handling, hallucinated-field count, source-page accuracy, source-region/span accuracy, provenance hit rate, end-to-end completion rate, latency and failure rate. Keep coverage separate from accuracy. Model-to-model agreement is a proxy, not independent legal correctness.

The inherited bounded run record reports 168 field slots: 131 `FOUND`, 35 `NOT_PRESENT`, 2 `UNCERTAIN`; 131/131 provenance for `FOUND`, 37/37 absence evidence, and 0 false `FOUND` in that bounded set. The earlier log also records a 42/42 strict scanned subset gate and backend/independent checks. Reproduce this against the current code and data before reusing the result. Do not reinterpret 77.98% `FOUND` coverage as 77.98% accuracy.

### A5. Theme A completion gate

All of the following must pass:
- upload-to-extraction flow runs on the intended demo runtime;
- agreed attribute schema is source-verified;
- typed result and missing/ambiguous handling pass;
- value-to-source provenance is exact and independently tested;
- right-side PDF panel navigation/highlighting works on representative direct and scanned PDFs;
- machine-readable output/export is available;
- critical QA and security tests pass;
- run instructions, version/hash, sample input/output, test results and limitations are packaged.

A bounded historical package may remain `VERIFIED_BOUNDED_BASELINE`; do not automatically upgrade it to overall completion until the current full journey above passes.

---

## B. Theme B — Video RAG / Video Finder

### B1. Stakeholder delivery requirement

Nilesh's latest verified WhatsApp message (20 Dec 2026, 20:23:59 IST) is: “Please host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually”. This means Theme B requires a hosted, usable frontend and backend on VaultStack PC, with a manual test route for Vinay. A local notebook, API-only server, code repository or deployment plan is not enough.

### B2. Required user journey

1. Video corpus/index is available and its version/build is recorded.
2. Tester opens the frontend on the hosted environment.
3. Tester submits an in-scope query (text, voice or visual only where supported by the current product contract).
4. Backend retrieves and ranks candidate videos/segments.
5. Frontend shows ranked results with identity, preview and truthful timestamp/segment evidence.
6. Tester can open/play the relevant clip and repeat a documented sample query.
7. Failure/no-result paths are explicit; logs/run IDs allow reproduction.

### B3. Test matrix

| Test class | Required cases | Pass evidence |
|---|---|---|
| Basic retrieval | representative queries from the frozen set | Relevant clips appear in the expected top-K under the frozen evaluator. |
| Query variation | short/long, paraphrases, synonyms, ambiguous and irrelevant queries | Ranking quality and no-result behavior measured; no unsupported claims. |
| Modality | text, voice and visual where implemented/in-scope | Each path works independently; mixed modality behavior is explicit. |
| Segment localization | start/end boundaries, multiple moments, repeated scenes | Timestamp/segment accuracy is measured separately from clip ranking. |
| Corpus robustness | unseen video, missing metadata, duplicate clips, indexing failures | Correct and recoverable behavior; index provenance recorded. |
| UI/playback | result display, preview, open/play, empty/error/loading states | Manual test succeeds through frontend, not a developer-only endpoint. |
| Deployment | VaultStack host, frontend and backend, health, data/index, restart | Vinay's manual test route is reachable and repeatable; evidence captured. |
| Security | prompt injection in captions/transcripts/metadata, unsafe file paths, oversized media, unauthorized access, SSRF attempts | Media content is treated as untrusted data; access and parser boundaries hold. |

### B4. Metrics and controlled experimentation

Reproduce the last accepted baseline first. Report retrieval metrics such as Recall@K, Precision@K, MRR or nDCG where labels permit, plus segment/timestamp localization metrics, query coverage, latency, failure rate and per-modality results. Do not let strong clip ranking hide poor timestamp localization.

The inherited Theme B V5 result records video Top1/Hit@5/MRR@5 as 1.0/1.0/1.0 on baseline and fusion, while the recorded timestamp metric trio remained 0.1429/0.7143/0.30 on both. The pre-registered experiment was a NO-GO because it did not improve timestamp localization. Treat this as the last known verified benchmark, not as proof of today's live code state. Reproduce before relying on it; do not claim an improvement without a comparable rerun.

### B5. VaultStack deployment gate

Record and verify:
- actual VaultStack PC target and authorized connection route;
- deployed commit/version and environment/config hash;
- frontend process and reachable frontend URL/port;
- backend process, health endpoint, API port and frontend-backend connectivity;
- corpus/index availability and sample query evidence;
- access-control boundary and tester instructions;
- restart/rollback procedure and service logs;
- independent manual test performed by someone other than the deployment implementer.

No password, token, SSH key or private endpoint secret may appear in this protocol or the stakeholder pack. If host access fails, report the exact non-secret error evidence and keep a named recovery task active while building a reproducible alternative deployment.

### B6. Theme B completion gate

The hosted application must be accessible to the intended tester; frontend-to-backend query flow and clip playback must work; representative retrieval and timestamp tests must pass; deployment, logs, runbook, security checks and known limits must be packaged. If the hosted endpoint or manual path is unverified, Theme B is not `COMPLETED_VERIFIED`.

---

## C. Cross-theme demo and agentic security gate

Before exposing either theme to a stakeholder:
- role-scoped access for every agent and service;
- no shared privileged credentials in worker context;
- schema-validated task/result messages and audit of inter-agent handoffs;
- untrusted PDF/video content cannot override instructions or trigger tools;
- parser/model/package versions pinned and dependencies reviewed;
- output validation before filesystem, shell, network or database use;
- rate limits, file-size limits, resource budgets and loop termination;
- logs avoid leaking contract contents, private media or secrets;
- rollback and recovery instructions exist;
- failure states are visible and no silent fallback invents evidence.

The external security baseline is OWASP Top 10 for Agentic Applications 2026. Apply the relevant categories—goal hijack, tool misuse, identity/privilege abuse, supply chain, unexpected execution, memory/context poisoning, insecure inter-agent communication, cascading failures and rogue-agent behavior—to the actual architecture and tests. Do not turn this into an unrelated compliance paperwork exercise.

## D. Stakeholder demo checklist

A demonstration is ready only when:
- the tester can open the correct build without developer intervention;
- sample data and three to five representative test queries/documents are prepared;
- each feature shown is actually implemented and reproducible;
- the operator can explain what the result cites/returns and what it does not claim;
- one known failure case and recovery behavior are understood;
- no credentials or sensitive user data are visible;
- the demo can be restarted from the runbook;
- a hash-pinned backup path exists for host/network failure, and the operator clearly distinguishes the live hosted build from any local/offline fallback;
- at least one realistic failure and its recovery are tested without hiding the failure.

## E. 20 December Vinay-call alignment

- **Theme A:** the call-derived concern is output clarity and faithful mapping to the contract source. The approximate “90%” remark is not a usable accuracy claim until the corpus, denominator, metric, and evaluator are defined. Release evidence must therefore report measured per-field results and exact provenance, not repeat the approximate figure.
- **Theme B:** Vinay described the current Video Finder as working well and asked to see what had been built. The demo gate must show the existing baseline and an end-to-end user journey; protect that baseline and fix reproducible defects before considering replacement architecture.
- **Parallel development:** keep independent implementation trees separate until a documented comparison/merge decision. Preserve code, data, run IDs, tests, and authorship lineage.
- Prescription redaction is explicitly outside these two acceptance gates.



## F. Real-world demo reliability and recovery

The product demonstration must prove an actual workflow, not just a model result. Test the operator path from a clean start, an independent tester path, and one failure/recovery path. Prepare:
- a known-good release tag and rollback procedure;
- hash-pinned representative sample inputs and expected outputs;
- sanitized logs and repeatable commands;
- a local/offline fallback that uses the same release candidate where practical;
- a clear disclosure when the fallback is being used instead of the requested hosted environment.

For Theme A, the fallback bundle must preserve the original PDF, extracted structured output and exact page/region evidence. For Theme B, it must preserve the same corpus/index build, frontend/backend release and sample queries. Offline screenshots or prerecorded results can support explanation but never count as proof of a live end-to-end pass.
