# EXECUTION ORDER, ACCEPTANCE GATES & STAKEHOLDER VALUE
## 2026-12-27

## Immediate sequence (run in parallel where independent)
### A. Video Finder — P0
1. L1 reconstructs current app/repo/service/data/test state and prior results; L0 assigns a code audit, real-case reproduction, dataset/ground-truth preparation, pipeline architecture, and benchmark design.
2. Verify safe access to VaultStack/GPU and competitor product only through authorized paths. Read latest Nilesh/Harshal notes and Vinay real query context. Don't expose footage or credentials.
3. Produce architecture map and “current system vs required production system” gap list. Identify exactly why query currently yields generic recommendations instead of the requested scene.
4. Build one real query end-to-end from ingestion → multimodal indexing → intent decomposition → retrieval → reranking → timestamped result → feedback.
5. Establish human-grounded benchmark; measure baseline and run failure analysis. Fix the largest error classes and rerun regressions.
6. Expand real data and query facets; add API/UI only to the minimum needed to test the real user scenario.
7. Deliver customer-facing test guide with verified queries, expected results, timestamp/evidence, caveats and status. Ask for acceptance; record feedback.

### B. Contract OCR — P1, parallel
1. Audit current direct-text/scanned pipelines, model/rules, geometry, evidence collision guard, provenance and 14-attribute schema.
2. Use per-contract attribute presence labels: FOUND, NOT_PRESENT, OPEN/UNCERTAIN, NEEDS_REVIEW; missing fields are legitimate, not extraction failures by default.
3. Each FOUND value must be tied to source page/region and evidence quote/locator; value token must be inside the cited region. Status such as GRANTED/APPLICABLE must not be emitted if cited text lacks the actual value/status evidence.
4. Benchmark on independent annotated contracts and report field precision/recall, evidence correctness, wrong-field rate, false FOUND, not-present detection, page/box validity, OCR quality, latency and failures.
5. Human review flow, PDF highlight/provenance, audit log, safe file handling and security gates; don't claim accuracy without gold data.

### C. MED-RX-05 — separate lane
1. Freeze five originals and hashes; record each separately.
2. Handwritten OCR output preserves every required medicine/doctor/dose/route/frequency text; uncertain text remains marked uncertain, not hallucinated.
3. Remove patient name, date and other PII naturally by reconstructing background texture/layout; no black/white bands, paint, blur, crop, sticker, or unnatural patch. Keep wanted text untouched.
4. For each of five: before/after visual review, OCR diff of retained content, PII residual scan, image artifact/texture check, medical reviewer if possible, uncertainty list, final output hash.
5. Do not send/share until all privacy, visual fidelity and clinical accuracy gates pass. Report which gates pass/fail individually.

### D. Hack7 / harness — parallel always-on lane
1. Inventory exact existing modules/hacks, runtime, skills/plugins, model routing, memory, agent orchestration and tests.
2. Research relevant public official sources and recent 30-day updates; inspect competitors through permitted access.
3. Select highest-leverage failure fix from live work; implement one measurable improvement per cycle.
4. Benchmark old vs new; security/license/privacy review; independent test; versioned integration and rollback.
5. Update memory, architecture, source/decision graph, task templates, eval suite and skill registry. Don't merely produce a research memo.

## Product architecture review deliverable
One concise diagram and explanation must show: user intent/query → query decomposition/clarification → modality/facet router → multimodal indexes → candidate retrieval/fusion → temporal localization → reranker → evidence/result card → user feedback → evaluation/reindexing. Include data flow, model choices and alternatives, storage/indexes, API, deployment, GPU/CPU assumptions, privacy, observability, failure paths and why each method was chosen.

## Acceptance and value proof
- **Functional:** real user query returns intended actual scene with source asset and timestamp; no demo-only shortcuts.
- **Retrieval:** held-out benchmark shows transparent baseline vs improved metrics and per-facet/language failures.
- **Evidence:** result can be opened and verified at exact source time; contract attributes trace to PDF; RX output preserves wanted medical text.
- **Reliability:** repeatable ingest/search, safe failure, idempotency, service recovery, no stale index confusion.
- **Security/privacy:** footage, contract, patient, API key and screener access protected; license and third-party API review complete.
- **Cost/performance:** latency p50/p95, throughput, GPU VRAM, CPU/memory, cost/query and indexing cost measured on realistic load.
- **Customer:** Vinay's target query/case accepted or documented gap returned for iteration; test guide and demo are grounded.
- **Commercial:** value story based on customer pain, measurable time saved, quality, reliability, cost and pilot acceptance. Present contract/ROI as a business discussion, not a guaranteed amount.

## Final report must not conceal
- What is genuinely implemented vs planned/researched
- Which data is real/authorized vs public demo
- Benchmark size and independent ground-truth status
- Failure classes and remaining gaps
- Exact test command, output path/hash and repo commit
- GPU/SSH/access status, including if unavailable
- Whether any agent is actually running and its task/session evidence
- Customer acceptance status and next exact deliverable
