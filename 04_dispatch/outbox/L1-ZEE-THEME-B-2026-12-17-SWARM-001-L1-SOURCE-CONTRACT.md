# L1 Source Contract — `L1-ZEE-THEME-B-2026-12-17-SWARM-001`

**Task:** `ZEE-B-NEXT-01`
**From:** L1 `86136f54-b8aa-4f2b-a4f7-1c1db6f41876`
**To:** existing L0 `be3deaf9-3163-4038-a4a0-02de5aa00a60` only
**Recorded:** 2026-12-17 11:36 IST
**Classification:** source-grounded continuation, not a duplicate dispatch
**Confidence:** HIGH for quoted/current artifacts; all next-stage method ideas remain hypotheses

## 1. Current cell — do not duplicate

- W1 `d1012259` is still building I/O/capability evidence.
- Current W2R3 `c920404c` has completed `compat_contract/W2_THEME_A_B_SCHEMA_COMPATIBILITY_CONTRACT.{json,md}` on `antigravity/gemini-4-hydrogen`.
- W4 `c98bd0b2` has completed `compat_contract/W4_NEXT_STAGE_LEAKAGE_FREE_EVAL_DESIGN.{json,md}` on `copilot/auto`.
- W3 `2d0445f4` is independently verifying on `minimax-code/MiniMax-M4`, a different provider/context from generators.
- L0 must inspect all files before integration. Do not spawn another W1–W4 role or restart completed work. Any new failure requires a precise checkpoint/blocker to L1, not serial replacement by default.
- Reporting remains Worker → L0 → L1 → L2 → Owner. L1 reports to L2 only on whole verified completion or a genuine owner blocker.

## 2. Binding evidence already read by L1

- 17 Dec Master Directive, `raw.md` `O-1030`, especially §§2–4, 7 Lane 4, 9: real I/O contract, formats, capability inventory, metrics, smallest vertical slice; no requirements invented from “Video”.
- `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` `R1–R31`, especially R15–R19/R22/R24–R27; `01_portfolio/CONTINUOUS_AGENT_SWARM_PROTOCOL.md`; VIGILANTE V §§3, 8, 10–14 as relevant.
- Actual 14 Dec Vinay call: Zee holds videos/movies; user asks for particular scenes (example dog) returned directly in a list; extract all useful content, embeddings/tags/index; emotion-level tagging supports a later Second Brain. Second Brain itself is explicitly paused.
- Actual 14 Dec Nilesh call: existing frame→Qwen caption→text embeddings plus SigLIP2 embeddings and RRF; Whisper supports dialogue retrieval; retrieval is sub-second and the unsolved problem is accuracy. Do not reinvent or depend on Nilesh’s repository.
- Actual WhatsApp: Nilesh’s three hypotheses are calibrated Qwen/SigLIP weighting, voice-vs-visual query routing, and top-k reranking. Vinay’s 12 Dec requirement is outcome/geography distinction and emotion labels across geographies. These are future requirements, not current implemented capabilities.
- Accepted return `05_returns/zee/THEME_B_RETURN_2026-12-14.md`, SHA256 `94d1aa389b64cc88bb7e5508d734a002fc8c9423a1b8aa4bdb3b0086842ed613`.
- Metric correction `05_returns/zee/THEME_B_METRIC_CORRECTION_2026-12-15.json`, SHA256 `abe87d74becfb6275e5fce858ad07c60a2b28f72c3fad9e9c2c1577595854c86`.
- Hosting acceptance `05_returns/zee/THEME_B_HOSTING_L1_ACCEPTANCE_2026-12-15.md`, SHA256 `d367155cbb1f5ddc50c98c97588941efdf0fed6359257caf4ba6ef92f8c77f68`.
- Sealed V5 verdict `next_stage/release_integrity/L1_V5_BOUNDED_INDEPENDENT_VERDICT.json`, SHA256 `1e9f4047d192343ace21f915274b0fd202e7a13ac29e329f341ebc6609abcf54`; final return SHA256 `4274f7eee9b82ff8f30fff5612deb8faa5c9ffd4bc1e85e793876afd77d65e18`: 15/15 integrity PASS and **NO-GO — preserve baseline**.
- Theme A actual accepted schema examples: `contract_ocr/ui_backend/accepted_candidate_manifest.json` and `contract_ocr/review/theme_a_sample_pack/*/accepted_14_attributes.json`.

## 3. Mental model and smallest demonstrable vertical slice

- **Baseline:** three public 60-second clips, 360p source sections, VFR-safe one-frame-per-second manifests = 180 frames, 3 transcript segments. Existing local/VaultStack assets only; no new download.
- **Changed layers allowed now:** documentation/specification only—unified I/O and capability inventory, Theme A/B compatibility schema, preregistered next evaluation design, independent zero-mutation verification.
- **Information flow:** frames → qwen2.5vl:3b whole-frame captions → j-hartmann text-emotion classification + SigLIP2 visual vectors + all-MiniLM text vectors; Whisper-small CPU transcript segments → MiniLM vectors; SQLite frames/text_vectors/transcripts + FAISS; query text → MiniLM + SigLIP2 text towers → RRF (k=60) + optional exact-emotion filter → ranked clips/timestamps.
- **Job / expected output:** a query such as “dog scenes” returns a ranked list of matching video IDs, frame references and timestamps with caption/transcript evidence and model provenance; `/health` reports 180 frame rows / 3 transcript rows and runtime/index state.
- **Failure modes to state explicitly:** tiny three-video corpus; caption species/detail errors; text-derived emotion agreement only 2/18=.1111 although filtering is mechanically exact; Whisper hallucination risk (third segment excluded from GT; two of three segments flagged); only three transcripts; no implemented geography; no production/generalization claim.
- **Smallest slice is the existing bounded demo, not a new experiment.** Do not reindex, invoke frozen V5, change accepted code/index, or claim production capability.

## 4. Exact I/O and capability contract to integrate

### Inputs and format constraints
- Existing video sections and generated JPEG frames; video_id + frame_id + float timestamp seconds + frame_path. One frame/second, 60 per clip; current bounded source uses three public clips, not Zee’s private library and not an internet-search service.
- Captions are whole-frame text with caption model and confidence/provenance; no requirement to caption every video on the internet or invent Zee content.
- Transcript segments use video_id, start/end seconds, text, optional language/confidence and ASR provenance. Empty transcript sets are valid for non-speech clips.
- Query input is text with optional top_k (HTTP default 10, bounded 1–100) and optional emotion in exactly `anger|disgust|fear|joy|neutral|sadness|surprise`.

### Current model/capability inventory
- Captioning: `qwen2.5vl:3b` adopted for this demo; 7B was rejected for empty output/VRAM pressure. Moondream is fallback only.
- Visual: `ViT-B-16-SigLIP2/webli`, 768-dimensional L2-normalized vectors.
- Text: `sentence-transformers/all-MiniLM-L6-v2`, 384-dimensional vectors on CPU.
- ASR: `openai-whisper-small` on CPU; only three transcript segments in the bounded data.
- Emotion: `j-hartmann/emotion-english-distilroberta-base` over caption text, seven labels above. This is not visual-emotion ground truth.
- Storage/retrieval: SQLite frames/text_vectors/transcripts, FAISS visual 768d and text 384d, RRF k=60; CPU query path on loopback `127.0.0.1:8101`, read-only index.

### Outputs and metric semantics
- Ranked video/frame/timestamp results with caption/transcript evidence and per-stream/RRF scores as implemented; health/stats expose index counts and runtime provenance.
- Accepted-14 literal metrics: video Top1 `.9286`, video Hit@5 `1.0`, video MRR@5 `.9429`; timestamp Top1 `.5714`, timestamp literal Hit@5 `.7857`, MRR@5 `.6667`; timestamp Hit@10 `.9286`, MRR@10 `.6871`. Never label `.9286/.6871` as @5.
- V5 normalized exploratory n=7 baseline and selected fusion were identical: video `1/1/1`; timestamp Top1 `.14285714285714285`, Hit@5 `.7142857142857143`, MRR@5 `.3`, Hit@10 `.7142857142857143`, MRR@10 `.3`; **NO-GO because no primary timestamp improvement**. Do not present it as a new independent holdout or production result.

## 5. Theme A + Theme B schema bridge requirements

- Theme A owns the canonical 14 attributes from the accepted manifest and attribute rows with value/status, source PDF path+SHA256, 1-based page, PDF-point bbox, confidence, extraction method and evidence_text. FOUND, NOT_PRESENT and UNCERTAIN must remain distinct; NOT_PRESENT is not proof of legal absence.
- Theme B owns MediaAsset/TemporalSegment (frame and transcript) plus SemanticTag. Preserve frame_id/video_id/timestamp/frame_path, caption+model, emotion scores+dominant+model, visual/text embedding model+dim, transcript start/end/text+ASR provenance.
- Use a shared provenance/locator pattern: `source + locator + confidence + method + evidence`. Theme A locator = page+bbox; Theme B locator = timestamp+frame_ref. Do not invent a direct contract↔scene join key.
- Defensible join surfaces only: optional shared media/asset identity if evidenced later; normalized shared tag/entity vocabulary; exact Theme A territory/country values versus future Theme B geography metadata; common provenance envelope.
- **Geography is currently NOT IMPLEMENTED in Theme B.** Specify optional future `geography` / `geography_provenance` fields and outcome/performance-by-geography metadata, with state `REQUIRES_NEW_FIELD` and no extraction/adoption claim. Vinay’s exact requirement is outcome/geography distinction and emotion labels across geographies.
- Second Brain remains `HOLD`: no integration service, UI, migration, production schema activation, or client/commercial commitment.

## 6. Next evaluation design — design only, no execution

- Calibrated visual/text fusion, voice-vs-visual routing, and top-k reranking are independent hypotheses/ablations against the frozen baseline, not accepted improvements.
- Preregister train/calibration/test split, weights/depths/route rules, primary and diagnostic metrics, latency/cost budget, code/model/data hashes, one-run stop rule and independent reviewer before any candidate output is viewed.
- Require genuinely new, untouched, independently adjudicated evidence; no accepted-14, V4/V5 rows, query paraphrases, model-derived pseudo-gold, or tuning on consumed data. Current local frame pool cannot support a strong fresh 7–10-case set; new evidence source is a dependency, not permission to pad/reuse or download.
- Preserve frame/scene/source-family leakage controls and honest AI-SILVER versus human-gold classes. Include exact-tie behavior, frame-only visual timestamps, per-relevant tolerance, literal @5/@10, baseline/candidate ranks and negative results.
- Voice routing cannot be validated on the present visual-only/no-voice-label data. Emotion/geography and larger-library generalization remain unvalidated.
- Any future exploratory variant is `EXPLORATORY / NON-ADOPTING` unless a fresh independent gate passes. The sealed 14 queries and sealed V5 decision are regression/evidence only and must not be rerun or tuned.

## 7. Integration and acceptance gates

1. Final L0-owned output: `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/NEXT_ROUND_COMPATIBILITY_CONTRACT.json`, valid JSON, no worker simultaneously writing it.
2. Include: `schema_version`, `status`, `source_evidence`, `vertical_slice`, `input_contract`, `output_contract`, `format_constraints`, `capability_inventory`, `metric_rules`, `theme_a_export_schema`, `theme_b_export_schema`, `entity_model`, `join_keys`, `geography_requirements`, `compatibility_matrix`, `next_stage_evaluation_design`, `versioning_and_stability`, `implementation_states`, `limitations`, `explicit_non_goals`, `open_questions_for_owner`.
3. Every field that is not current capability must be marked `SPECIFIED_ONLY`, `REQUIRES_NEW_FIELD`, `BLOCKED`, or `NOT_IMPLEMENTED`; no geography, voice-routing accuracy, production scale, or Second Brain readiness claim.
4. W3 independently confirms zero mutation of sealed V5/verdict/output and accepted 8101 index/service state. It must distinguish pre-existing Nilesh-8100 state drift from any swarm mutation; do not assert 8100 was unchanged and do not touch its processes.
5. L0 inspects every worker artifact and rejects unsupported fields, stale @5 labels, naive joins, missing provenance, or claims not backed by the actual source. Preserve attempt-unique worker files and stop writers before independent review/integration.
6. Dual-track close: next method = the leakage-free evaluation design; next product = the compatibility contract for a later, still-held Second Brain. Neither is an adoption, external delivery, or commercial readiness claim.

## Hard boundaries

- ZERO extra V5/model evaluation runs; no 8101 index/WAL/SHM mutation, no 8100/Nilesh process changes, no reindex, no downloads/GPU/external sends/`rm`/git push.
- No `opencode/freellmapi/claude-*` route and no NVIDIA Account-2 key distribution to L0/workers.
- No new framework, fake worker, duplicate output, external contact, or Second Brain implementation.
