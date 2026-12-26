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

# SOURCE RECONCILIATION & OWNER-INTENT REGISTER — 19 DECEMBER 2026

## 1. Owner intent in plain terms

The owner is frustrated because the execution system keeps returning to explanations and permission questions instead of absorbing the source history and producing results. The repeated redaction failure (especially gender/date still visible) and weak/ugly edits are concrete examples. The owner expects the L2 hierarchy to work autonomously within its real access: assign work, recover failed hosts, use available compute, install routine dependencies in isolated environments, compare multiple methods, improve outputs and provide proof. The owner wants to stop spending time repeating the same context.

This is not permission to invent capabilities or bypass authentication/security/licensing. It is a direction to stop using routine access uncertainty as a blanket excuse. The correct behavior is to test the actual available runtime, use configured fallbacks, isolate genuine blockers and continue independent tasks.

## 2. Source inventory reviewed for this revision

| Source | What it contains / why it matters | Review status in this session |
|---|---|---|
| `raw(2).md` | Large raw owner instruction archive through 17 Dec; L2/runtime/worker requirements and source chronology | File inspected; recent tail read; earlier sections available as source archive, not a complete line-by-line re-read in this one turn |
| `raw.md` | Earlier raw instruction archive | Present; prior context includes its role; not fully re-read in this revision |
| `raw_refined(1).md` | Structured owner-concern map, source coverage, runtime history and previous verified checkpoint | Present; prior indexed content used; not fully re-read line-by-line in this revision |
| `WhatsApp Chat with Vinay Gahlot(1).zip` | Vinay message history and prescription image attachments | Present; relevant messages from 15–18 Dec inspected, including requests and rejection of gender-visible output |
| `WhatsApp Chat with Nilesh.zip` | Nilesh message history for Theme A/B and Second Brain | Present; relevant message sequence reviewed in project history and protocol evidence |
| Six MP3s, 14–17 Dec | Recent Vinay/Nilesh calls | Files present; complete verbatim transcripts not verified in this session. Hosted Descript transcription attempt was blocked by insufficient remaining minutes; do not report the calls as transcribed. Use the historical local MLX Whisper route if it remains installed in the owner's runtime, or another approved local fallback. |
| Five original attachments `IMG-20261215-WA0002.jpg`…`WA0006.jpg` | The five prescription pages | Present in extracted source attachment inventory; contact sheet visually inspected. Final RX-01…RX-05 mapping must be confirmed via original message order and package manifest. |
| Five `RX-01.txt`…`RX-05.txt` | Existing extraction baseline | Present in prior package inventory; prior review says byte-identical to repeated uploaded archive outputs and contains known structural/field defects |
| Five WebP derivatives | Earlier image derivatives | Present in prior package inventory. Earlier audit found metadata check only; not visually privacy-cleared; gender/date concern remains unresolved |
| `RX_STRUCTURED_ALL_5.json` | Structured extraction baseline | Present in archive; prior audit found 42 med records, 46 uncertainty refs, 27 orphan refs, wrong form labels/uncertainty, missing geometry and field structure defects |
| `MED_RX_05_COMPACT_PACKAGE(2).zip` | Existing delivery/review bundle | Present in source inventory; earlier package audit says repeated ZIP copies are byte-identical and no new OCR run was represented |
| `MED_RX_05_DUAL_TRACK_MASTER_EXECUTION_AND_REVIEW_PROTOCOL_v5_2026-12-16.md` | RX-05 task contract and prior methodology | Fully available; core requirements reviewed |
| `MED_RX_05_REVIEW_AND_IMPROVEMENT_PLAN.md` | Defect audit of existing package | Read; disposition `NON_AUTHORITATIVE / NOT_ACCEPTED — INCIDENT EVIDENCE PACKAGE` |
| `MED_RX_05_CANDIDATE_REFERENCE_TRANSCRIPTION.md/.json` | Model-generated transcription comparison aid | Read/inspected; explicitly provisional, non-authoritative and not human gold; use as reference benchmark, not truth |
| `MED-RX-05_MASTER_REVIEW_UPDATE_VERIFICATION.md` | Previous independent review instructions and status | Read; older review said images/outputs not then available; do not confuse that historical state with this later source inventory |
| `V8_PROVIDER_RESILIENCE_AND_EXECUTION_CONTINUITY.md` | Recovery / provider continuity design | Present and materialized; use for recovery design, verify actual runtime implementation |
| Three 19 Dec protocols | L2, span and today instructions | Present; new V2 preambles supersede conflicting language and retain prior bodies |
| Five newest RX reviewer MD files referred to by owner | Additional reviewer defects/benchmark recommendations | **Not found in the accessible inventory searched for this revision.** This is a precise missing-source record; do not claim to have read them or let their absence stop all other work. |

## 3. Stakeholder requirements reconstructed from available messages

### Vinay — prescription samples
- 15 Dec: sent five prescription samples; asked to remove patient info from the top. Named the patient name, gender and address block as items to remove. Asked to use MedGemma to digitize handwriting.
- 16 Dec: asked about text accuracy. The owner reported extraction was mostly good but numeric mistakes remained.
- 18 Dec: asked for samples without PII; then explicitly asked to remove date as well; asked for the image and text in digital form. Later rejected the supplied candidate because gender was still visible.
- Owner's current correction clarifies that a white strip, cover-up label or visible patch is not acceptable. The target is natural disappearance of only the patient-specific writing, with the page intact.

### Vinay — Theme A technical leads
- Shared ContextGem for schema-based typed value extraction with source paragraph/page trace.
- Shared LexNLP for classical/legal segmentation and fact extraction.
- OpenContracts repository was also shared. These are candidates to benchmark, not assumed fixes.

### Nilesh — Second Brain / Theme A
- Upload contract → extract attributes and values.
- Every value must point to exact source PDF location, intended for a right-side source display.
- Some contracts do not contain every attribute; represent missing/uncertain states rather than hallucinating values.
- Accuracy and implemented functionality before UI polish.

### Nilesh — Theme B Video Finder
- Compare our service with his on an actual shared test set; historical port notes include his 8100 and our 8101, but live state must be checked.
- Qwen-VL and SigLIP strengths differ; use query-dependent/calibrated fusion rather than arbitrary fixed weighting.
- Support visual, voice and mixed queries after Whisper; rerank top 10; evaluate ranking and timestamp behavior separately.

## 4. Current evidence-based RX-05 baseline

The review/improvement plan says the repeated uploaded package did not contain a new OCR experiment. It recorded a functioning source/checksum/ZIP/JSON base but significant semantic and lineage defects: 42 medication records; 46 page-level uncertainty references; 27 orphan references; two syrup form misclassifications on RX-02; bad RX-04 field segmentation; flattened medication text; contradictory uncertainty; printed form labels mistaken for selected diagnoses/investigations; false negative signature status despite visible signature marks; no per-field bounding boxes/source coordinates; and image derivative lineage mismatch. The five WebPs had dimensions matching the corresponding source images and no EXIF blocks, but that is not a privacy pass.

The candidate transcription is a provisional model-generated read. It is useful for comparing a current run against another model's interpretation. It is not human gold and not an independent clinical validator.

## 5. Runtime truth and historical evidence

Prior raw/refined records report that at a 17 Dec checkpoint, persistent runtime components F-01…F-10 and gates G0…G10 had been implemented/verified in the owner's workspace, and L1/L0 dispatches existed across four lanes. These are timestamped historical claims; they must be checked in the current runtime before reporting them as active. Reuse existing work if present; do not rebuild needlessly.

Recent audio files are present, but this chat session did not produce full transcripts. A Descript import attempt failed because remaining media minutes were insufficient. The correct fallback is the already-recorded local MLX Whisper route (if available on the actual owner host) or another approved local ASR path, not repeated retries of the exhausted service.

## 6. Current lane disposition

| Lane | Owner instruction | Current session evidence state |
|---|---|---|
| ZEE Theme A | ACTIVE; continue extraction improvements and source provenance | Historical reports exist; current code/runtime not live-verified here |
| ZEE Theme B | ACTIVE; continue retrieval/host/re-ranking evaluation | Historical tests exist; current service not live-verified here |
| ZEE Second Brain | ACTIVE main contract and integration | Product scope known; current integrated release not verified |
| Medical Dataset / RX-05 | ACTIVE; continue both tracks | Baseline/reviews available; final new clean PNG/TXT set not verified in this turn |
| Medical Cell | ACTIVE | Separate; current runtime/output state not live-verified here |
| Medical Audio | ACTIVE | Separate; current runtime/output state not live-verified here |
| MediaCell | ACTIVE | Separate; CSV/outreach/verification closure must be checked against its actual deliverables |
| RAG-RL | PAUSED_BY_OWNER | Keep paused |
| Vault Vision | PAUSED_BY_OWNER | Keep paused |

## 7. Required evidence before any project is reported complete

- Actual source requirement linked to the artifact.
- Real output file(s) and hashes.
- Run IDs / code or model versions / config.
- Tests with results and reproducible command/log.
- Independent or cross-model review where applicable.
- Explicit unresolved defects and limitations.
- Commercial/privacy/licensing review appropriate to the lane.
- Truthful state; no portfolio stop because of one task's failure.

## 8. Research references reviewed for this revision

- ContextGem official docs and repo: https://contextgem.dev/ and https://github.com/shcherbak-ai/contextgem. Supports typed extraction (including numbers, dates, booleans/JSON) and source references to paragraphs/sentences. Docling integration can preserve page numbers and per-part bounding boxes in custom source metadata; benchmark it with the same PDF corpus.
- LexNLP docs: https://publicdocs.contraxsuite.com/lexnlp/about.html. Supports legal-aware segmentation/tokenization and fact extraction such as amounts, dates, recurring dates, durations, courts, regulations and citations. Retain PDF geometry through the document parser alongside LexNLP output.
- OpenContracts: https://github.com/Open-Source-Legal/OpenContracts. MIT-licensed open document-intelligence platform; test its parser/extraction workflow as a platform component, not a guarantee of better field accuracy.
- DocWaveDiff WACV 2026 paper: https://openaccess.thecvf.com/content/WACV2026/papers/Marulli_DocWaveDiff_A_Predict-and-Refine_approach_for_Document_Image_Enhancement_with_Wavelet_WACV_2026_paper.pdf. Relevant document inpainting/handwriting removal research. Official repository currently lists licence as “coming soon”; research-only until rights are clear.
- LaMa repository: https://github.com/advimman/lama. Useful general inpainting baseline, but verify pretrained-weight terms separately; code licence alone is not proof that every distributed weight is clear for commercial use.

---

**Revision discipline:** This register describes source material reviewed or visible in this session. It does not claim all recordings were transcribed, every Download reviewed, or any remote execution completed. The owner's connected L2 runtime must continue the work and append evidence as each source and task is actually processed.
