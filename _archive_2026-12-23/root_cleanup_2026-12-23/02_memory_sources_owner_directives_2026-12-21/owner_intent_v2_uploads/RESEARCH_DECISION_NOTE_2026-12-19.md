# TODAY'S FOCUS OVERRIDE — THEME A + THEME B


# 21 DECEMBER 2026 — OWNER DIRECTIVE: TODAY'S FOCUS IS THE COMPLETE DELIVERY OF THEME A + THEME B

> **This is today's focus correction. Do not misread the broader portfolio instructions as today's immediate task. Today's immediate work is to finish Theme A and Theme B end-to-end, to the strongest defensible and commercially useful level, grounded in Vinay's requirements, Nilesh's latest message, today's uploaded call, earlier calls/chats, source research, and existing implementation.**

## Owner's raw concern, preserved in operational meaning

The owner is tired of the team losing the actual requirement across chats and calls, doing partial work, asking again, reporting plans, or stopping when a host fails. The owner expects the system to read all source material, understand the stakeholder's exact intended outcome, decide the right architecture/output representation, implement the complete product path, run it, and make it ready for Vinay and Nilesh to test. The current request is not to focus on RX-05 or rewrite general protocols again; it is to complete Theme A and Theme B.

Do not take “peak” to mean a fabricated 100% score or unsupported claim. It means the best complete, demonstrable, tested implementation the available requirements, references, runtime and evidence support—with a clear gap list where a capability still needs work.

## Today's source scope and transcript truth

- Today's new uploaded call is `Vinay Gahlot(00917976828201)_20261220200429.mp3` (20 Dec 2026). It must be transcribed and reviewed before finalizing any stakeholder requirement attributed to that call. A Descript transcription attempt was made in this chat, but it rejected the mounted local file because its import path requires a reachable attachment/download URL; **no transcript was produced by that attempt**. Do not invent call quotes or claim this call was fully transcribed.
- Nilesh's latest message, 20 Dec 2026 8:23 PM: “Please host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually”. This is a concrete Theme B delivery requirement: deploy/host the Video RAG application on VaultStack PC, include the usable frontend, and make it available for Vinay's manual testing. Verify the PC/runtime and deploy through available authorized access; if the host is unreachable, diagnose/recover or deploy to a configured alternate and keep the VaultStack deployment task actively in recovery—do not mark Theme B held or completed.
- Review the entire Vinay WhatsApp export, Nilesh WhatsApp export, all relevant call transcripts/recordings, meeting notes, research, source repositories, current implementation, benchmark runs, previous handoff artifacts and prior protocol versions. Use all accessible sources; maintain a coverage table. For any recording not yet transcribed, run the approved local MLX Whisper or other configured transcription path in the actual project runtime and review it. Only attribute requirements to a call once transcript/listening evidence exists.
- Historical call files and WhatsApp exports are available in source archives. Their complete verbatim transcript coverage was not verified in this chat. This is a work item, not a reason to postpone code/research/implementation that can proceed from verified requirements.

## Theme A — Contract OCR and typed extraction: complete product requirement

### Stakeholder problem
Nilesh's stated core is: once a contract is uploaded, the user should see extracted attributes and their values, and the exact source location in the PDF from which each attribute/value was extracted. The source evidence should point to the exact PDF location on the right side of the screen. UI polish was explicitly deferred earlier; the required behavior and extraction lineage are not optional.

### Correct final representation
For every uploaded contract, the output must provide:

1. **Document identity/version and ingestion status** (filename, document hash/version, pages, parser/OCR route, run ID).
2. **A stable typed schema** of the agreed contract attributes. Each field must show:
   - field key and human-readable label;
   - value in a normalized typed form (string, number, date, boolean, list/object as appropriate);
   - exact source quote as it appears in the contract;
   - PDF page number;
   - source locator: bounding box/coordinates tied to the original page render, or a reliable exact text span if geometry is not available;
   - source panel anchor/highlight so clicking a field scrolls to the exact PDF page and highlights its source region;
   - confidence/uncertainty and extraction method/model version;
   - state: `FOUND`, `NOT_PRESENT`, `NOT_FOUND_IN_DOCUMENT`, `AMBIGUOUS`, or `NEEDS_REVIEW`—never fabricate a value for missing or ambiguous clauses.
3. **Evidence-first UI:** left/main pane can show structured attributes and values; right-side original PDF viewer displays the relevant page and highlights the exact cited text/region. Selecting a field opens its source location. UI can be functional/clean, not elaborate, but both extraction and provenance interaction must work.
4. **Machine-readable export:** JSON with schema, typed value, source quote, page, coordinates/text locator, confidence, state and document/run metadata; CSV/table export where useful; deterministic output for the same version/configuration.
5. **Audit trail:** original PDF immutable, parser/OCR outputs retained, extraction prompts/configs/model versions, validation results, correction/override records and hashes.

### Theme A implementation and evaluation
- Inventory current repo, exact schema agreed by Vinay/Nilesh, current parser/OCR/extractor, existing UI/API, examples and known failure modes. Do not invent a 14-field contract schema if stakeholder sources contain a different one; recover the exact field list from the calls/chats/source docs.
- Implement the full upload → PDF parsing/OCR → typed extraction → source mapping → API/JSON → PDF viewer/highlight flow.
- Compare existing approach against ContextGem typed extraction, LexNLP legal-aware segmentation/fact extraction, and OpenContracts/platform components where useful. Use a common test set and keep the current system as baseline. Do not adopt a tool based on hype; measure typed-field correctness, source-span/page/coordinate precision, missing-field handling, false extraction, schema validity, latency/cost and deployment complexity.
- For each attribute, test present, absent, ambiguous, malformed, multi-page, repeated/conflicting, scanned/image-only and OCR-error cases. Add targeted tests and fix failure modes.
- Use the supplied model references as a practical benchmark; report per-field and source-grounding agreement, critical-field accuracy, invalid type rates, hallucinated-field rate, provenance hit rate and known disagreement. Human annotation is not a prerequisite for progress; model agreement must not be called independent legal correctness.
- Completion requires a working demo on representative contracts, reproducible test report, structured exports, exact source navigation/highlighting, installation/run instructions, deployment readiness and a concise Vinay/Nilesh handoff. A research note or schema alone is not completion.

## Theme B — Video RAG / Video Finder: complete product requirement

### Stakeholder ask currently verified
Nilesh's 20 Dec message explicitly requires the Video RAG to be hosted on **VaultStack PC with its frontend**, so Vinay can test it manually. This is the current concrete handoff requirement. The exact feature/metric details from Vinay's 20 Dec call must be recovered from transcript/listening and prior calls/chats before representing them as his words.

### Correct final representation
- A reachable hosted application, not just a local notebook, API or report.
- A functional frontend where a tester can enter a natural-language or visual/voice query, submit it, see ranked video/clip results, inspect timestamps and open/play the relevant clip.
- Result records should include video identity, title/filename, timestamp/start-end interval, preview/thumbnail, relevance/rank, query and retrieval run/model version; if exact timestamp localization is unsupported, show a truthful clip/segment locator rather than fabricated precision.
- A visible loading/error state, empty-result behavior, basic usage instructions and test/demo data.
- Backend retrieval and reranking logs/metrics sufficient to reproduce a query; safe handling of paths and private media.
- Manual tester path: URL/host access, startup/health instructions, test queries, expected behavior, known limits, bug-report path and restart procedure.

### Theme B implementation and evaluation
- Inventory repository, current frontend/backend, data/indexing pipeline, embedding models, query modalities, fusion/reranking logic, timestamp generation, evaluation set and existing results. Read the relevant research and all stakeholder source messages before changing architecture.
- Diagnose VaultStack reachability with actual host/network/service evidence. Try configured credentials/remote path, service checks, logs, dependencies, firewall/port/process checks and recovery routes available to the runtime. Do not fabricate access. If VaultStack cannot be reached from this chat, use the connected project runtime or give the executing L2 a concrete recovery/deployment task while continuing code/tests locally and other lanes. Do not call the deployment completed until Vinay can access it.
- Implement/recover a complete index → retrieval → fusion/rerank → timestamp/clip result → frontend display/playback flow.
- Evaluate retrieval at Top-K (Recall@K, Precision@K, MRR/nDCG as appropriate), timestamp/segment overlap or localization error, query coverage, latency, failure rate and qualitative hard cases. Use the owner's supplied model references/benchmarks where available; no invented score and no human gold requirement as a blocker. Model-reference agreement is a proxy, not independent ground truth.
- Test text-only, visual query/image, voice query where in scope, paraphrases, long/short queries, irrelevant queries, duplicate clips, missing metadata, boundary timestamps and unseen videos. Ablate each model/fusion component to show whether it adds value.
- Completion requires hosted frontend+backend, working manual test path for Vinay, representative query/result evidence, reproducible metrics, install/deploy/health instructions, logs/run IDs, known limitations and a short demo/handoff. “Code exists” or “host unreachable” is not completion.

## Theme A + Theme B integrated finish line

Do not call either theme complete until the following are all true:
- Stakeholder requirements recovered from source messages/calls and mapped to implementation/tests.
- Complete end-user path works; output representation is correct and source/result evidence is inspectable.
- Latest changes are installed in the actual intended runtime or deployment; version/commit and run IDs recorded.
- Representative tests and benchmark comparison completed; defects repaired and rerun.
- Exact deliverables, links/paths, test evidence, acceptance gaps and manual tester instructions supplied.
- Vinay/Nilesh can evaluate the product without requiring the owner to explain missing basics.

If one external deployment subtask is blocked, deliver the working local/demo build, exact deploy package, logs and recovery task; continue every independent feature/test/integration task. Status remains `ACTIVE_REPAIR_AND_RERUN` or `PARTIAL_DELIVERY_WITH_DISCLOSED_DEFECT`, never a blanket hold.

## Required task dispatch now

1. Source lead: replay/transcribe the 20 Dec Vinay call, read the full Vinay/Nilesh WhatsApp histories, review all earlier Theme A/B calls and meetings, and deliver a source-cited acceptance matrix.
2. Theme A L1/L0: recover exact agreed field schema and implement typed extraction + exact PDF source viewer/highlighting + structured export; benchmark ContextGem/LexNLP/OpenContracts candidates.
3. Theme B L1/L0: repair and deploy Video RAG to VaultStack PC with frontend; build manual tester flow; diagnose/recover remote host; implement alternate deployment while blocked.
4. QA/benchmark workers: independent same-corpus tests, model-reference comparison, hard cases, defect list, rerun after fixes.
5. Integration L2: supervise both lanes, resolve dependencies, integrate outputs, verify deployment and prepare a Vinay/Nilesh test package.
6. Final report must show per theme: stakeholder source → requirement → implementation commit/version → run/host evidence → artifact/demo link → tests/metrics → defects → recovery path → acceptance status.

**No more protocol-only updates after this directive: the next useful action is source replay, code/research execution, deployment, testing and artifact delivery.**


---

# RESEARCH DECISION NOTE — 19 DECEMBER 2026

## ZEE Theme A

| Candidate | Fit to requirement | What to benchmark | Decision rule |
|---|---|---|---|
| ContextGem | Typed extraction for text, numbers, dates, booleans and JSON; maps facts back to source paragraphs/sentences. Its recent Docling integration carries page numbers and source-item bounding boxes in paragraph metadata. | Exact 14-field contract test, type validity, `NOT_PRESENT` handling, paragraph/page provenance, coordinate completeness, cost/latency, parser loss | Integrate only if same-corpus benchmark improves both values and source evidence; validate current API/version and migration changes first |
| LexNLP | Legal-aware segmentation and facts for amounts, dates/durations, entities and citations | Clause/heading segmentation, date/amount/condition precision/recall, false positives, provenance join to PDF blocks | Use as a complementary classical feature extractor, not as a replacement for OCR/PDF geometry |
| OpenContracts | MIT-licensed open document-intelligence application/platform with parsing and extraction workflows | Ingestion/annotation usability, parser lineage, extraction adapter effort, deployability, security, operating cost | Use only where platform features reduce integration effort; platform popularity is not accuracy proof |

Theme A's minimum output contract remains: field key + typed value + state + document/version + page + bounding box or exact source span + supporting quote + confidence/uncertainty + validation state. ContextGem paragraph references should be joined to parser geometry, not treated as coordinates by assumption.

## Medical RX-05 image restoration

The five-page target is local removal of patient-specific ink while preserving the paper and the entire non-target page. Test cheap/local approaches first and compare at full page and 100% crops. DocWaveDiff is particularly relevant because its WACV 2026 paper evaluates document inpainting and handwriting removal; however its official repository declares its licence “coming soon”, so do not ship commercially before rights clarification. LaMa is a strong general inpainting baseline, but verify pretrained-weight licence separately from the repository code.

## References

- ContextGem: https://contextgem.dev/ ; https://github.com/shcherbak-ai/contextgem
- ContextGem release showing Docling page/bounding-box support: https://github.com/shcherbak-ai/contextgem/releases
- LexNLP: https://publicdocs.contraxsuite.com/lexnlp/about.html
- OpenContracts: https://github.com/Open-Source-Legal/OpenContracts
- DocWaveDiff paper: https://openaccess.thecvf.com/content/WACV2026/papers/Marulli_DocWaveDiff_A_Predict-and-Refine_approach_for_Document_Image_Enhancement_with_Wavelet_WACV_2026_paper.pdf
- DocWaveDiff licence status: https://github.com/miccunifi/DocWaveDiff
- LaMa code licence: https://github.com/advimman/lama/blob/main/LICENSE
- LaMa pretrained-weight clarification thread: https://github.com/advimman/lama/issues/366
