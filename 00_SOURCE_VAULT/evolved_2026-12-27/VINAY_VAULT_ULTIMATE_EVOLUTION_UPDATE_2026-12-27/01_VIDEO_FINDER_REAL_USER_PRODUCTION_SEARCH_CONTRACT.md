# VIDEO FINDER — REAL USER INTENT, INDEXING, RETRIEVAL & PRODUCTION CONTRACT
## 2026-12-27 | Primary execution lane

## 1. Product problem
A user has a large film/media archive and asks in natural language for a specific scene: a named actor jumping/dancing/smiling, a train, a fight, singing, a particular emotion, interaction, object, camera angle, place, or action. They want the actual matching scene(s), with clip, timestamp, source provenance, preview, and useful ranking—not a generic recommendation, “similar content” list, or a result that only works on three demo videos. The search must reflect what people actually mean and how editors/media teams use the archive.

## 2. First milestone: reproduce the authentic success case
- Obtain a lawful, non-invasive view of the available Video Finder app/service and tester flows, plus authorized real footage or a safe customer-approved representative corpus. If SSH/app/GPU access is not available in this runtime, report the exact blocker and request the authorized access path; do not imply access.
- Capture the successful real query and expected scene from Vinay/Nilesh/Harshal where available. Record query wording, corpus/video ID, target timestamp/range, target actor/object/action, expected result, and user rationale.
- Reproduce the query on our system; measure recall/rank/time and explain every miss. This is the benchmark anchor, not an anecdotal “looks good.”
- Compare product behavior and architecture by black-box observation, documentation, and authorized tests. Do not copy their source code or proprietary assets.

## 3. Query decomposition at request time
Before retrieval, infer/ask only the clarification needed to resolve ambiguity. Convert each query into a typed intent record:
- entities/person/character/identity (including aliases and multilingual/transliterated names)
- action/verb and action phases (start, peak, end)
- object/prop/vehicle/animal
- scene/event/interaction and participant relationships
- emotion/affect and intensity; facial expression/body language
- dialogue/quoted phrase/voice/speaker; language and phonetic variants
- song/music/performance; sound/event/audio cue
- place/environment/background/setting/weather/time of day
- camera/view/shot size/angle/movement/composition
- visual attributes: color, clothing, pose, direction, count, spatial relation
- temporal constraints, sequence/order, before/after, duration
- source/title/episode/scene or known metadata
- user purpose: editor searching a moment, trailer assembly, clip export, evidence lookup, archive exploration, etc.
- uncertainty and query facets requiring clarification

Do not make the user learn a rigid syntax. Accept ordinary queries, Hindi/regional-language queries, mixed-language text, transliteration, voice input, and follow-up refinements. Keep original query plus parsed intent so the user can inspect/correct the interpretation.

## 4. Video indexing pipeline — modular, evaluated, and rerunnable
1. **Ingest & asset registry:** stable asset ID, source, checksum, rights/permission, duration, frame rate, resolution, audio tracks, metadata, ingestion status.
2. **Decode/proxy & sampling:** deterministic frame extraction with timestamps, scene/shot-aware and adaptive sampling; preserve original timebase and mapping. Avoid relying only on sparse fixed thumbnails.
3. **Shot/scene segmentation:** benchmark TransNetV2 against PySceneDetect and other suitable methods on representative film material; test hard cuts, fades, rapid action, montage, long scenes, and false boundaries. Report dataset-specific precision/recall/F1; published benchmarks are not our guarantee.
4. **Multimodal signals:** frame/region visual descriptions; person/face/character identity only with appropriate rights/privacy; action/event detection; objects; spatial relations; OCR/on-screen text; audio ASR with word timestamps/speaker turns; music/sound event; emotion/expressive cues; scene context and continuity.
5. **Temporal/relational representation:** store event/scene/shot/frame/audio segment relationships; person↔action↔object↔place↔time; confidence, evidence, model/version, and provenance. Support moments spanning multiple shots and action phases.
6. **Embedding/index layers:** separate visual, text, audio/dialogue, identity/metadata, and structured event indexes. Test appropriate models such as SigLIP/SigLIP2, Qwen-VL or equivalent, CLIP-family, ASR, captioning and scene models; do not presume one model dominates all query types. Add multilingual text/semantic bridges and aliases.
7. **Candidate retrieval:** query routing by intent facet; lexical/metadata plus dense retrieval plus structured filters; configurable weighted fusion/RRF baseline; calibrated per-query-type fusion; deduplicate adjacent frames and merge temporal segments.
8. **Reranking:** evaluate cross-modal reranker/LLM/VLM on top-K candidates for exact action, identity, relation, temporal fit, query completeness, and false-positive risk. Keep score explanations/evidence; reranking must improve holdout metrics, not merely look plausible.
9. **Temporal localization:** return best frame/segment and wider context; distinguish “scene found” from exact action timestamp. Test boundaries and timestamp drift.
10. **Result UX/API:** result card contains video/asset, timestamp range, preview, transcript/caption evidence, matched facets, confidence/reason, and open-at-time action. Backend/API first; UI is secondary until accuracy and core workflow pass. Never fabricate a scene preview or result.
11. **Feedback loop:** user marks relevant/not relevant, corrects intent, adjusts timestamp; store feedback with consent and dataset split protection; turn verified feedback into eval cases and retraining/recalibration data.
12. **Observability & reliability:** per-stage latency, model costs, queue/throughput, GPU memory, failure rates, index freshness, missing modalities, fallbacks, and trace IDs. Retry/idempotency and recovery tested.

## 5. Searchable scene dimensions — target 50+ practical facets
Use these as a discovery taxonomy and evaluation checklist, not a claim that every facet is already implemented:
1 person/actor; 2 alias/name; 3 character; 4 gender presentation where appropriate; 5 age band; 6 group/count; 7 action; 8 action phase; 9 movement direction; 10 pose; 11 facial expression; 12 emotion; 13 intensity; 14 interaction; 15 relationship; 16 object; 17 prop; 18 vehicle; 19 animal; 20 weapon/physical object (only lawful content indexing); 21 scene event; 22 dialogue phrase; 23 speaker; 24 language; 25 accent/phonetic phrase; 26 singing; 27 song/music; 28 sound event; 29 silence/absence cue; 30 location/place; 31 indoor/outdoor; 32 environment; 33 weather; 34 time-of-day; 35 background elements; 36 on-screen text; 37 subtitles; 38 color palette; 39 clothing; 40 costume; 41 camera shot size; 42 camera angle; 43 camera movement; 44 composition; 45 lighting; 46 visual style; 47 scene/shot boundary; 48 duration; 49 sequence/order; 50 before/after; 51 transition; 52 repeated occurrence; 53 source title; 54 episode/scene/asset metadata; 55 timestamp/range; 56 context/genre; 57 narrative stakes; 58 spoiler sensitivity; 59 sentiment/tone; 60 query intent/editor use case. Add more based on real users and misses.

## 6. Research and comparison
- Continuously research the last 30 days and official/primary sources for video indexing/search, multimodal embeddings, retrieval/reranking, temporal localization, scene understanding, multilingual ASR, evaluation, production architecture, data governance, and UI workflows. Repeat daily/weekly/monthly as appropriate.
- Inspect Google/Meta and other public official engineering/blog/paper/documentation/repo materials; map methods to our requirements and validate current availability/license. Research competitor behavior from authorized product access and real query cases.
- Compare with Nilesh/Harshal approaches as described in the owner source and WhatsApp: Qwen-VL vs SigLIP; combining visual and semantic signals; score weighting/calibration; RRF; voice vs visual routing; top-K reranker; query intent; actual real-film examples. Reproduce and test, don't assume the previous small benchmark proves superiority.
- Candidate stack notes from owner source: TransNetV2, WhisperX, Qwen4-35B-A3B (verify exact model name/version, license, actual VRAM/runtime before adoption), OpenTimelineIO, VideoAgent, FunClip, Trailer-Generation-Framework, Meta VideoSeal, FFmpeg. Use VideoAgent/FunClip as optional research references, not default architecture; API-key multi-provider dependencies can expose footage and must be reviewed. Trailer framework's Interstellar-specific hardcoding means reference-only unless generalized and validated. Watermarking/security methods need compression/screen-capture tests; don't claim robustness from repo descriptions.

## 7. Benchmark and production gates
- Dataset: permissioned real scenes across diverse films/languages, not only 3 public clips. Keep train/dev/test and user-feedback splits separate; no leakage of near-duplicate shots or same scene into train and test.
- Ground truth: human-verified target asset and timestamp range, query intent/facets, hard negatives, ambiguity notes. Multiple reviewers for disputed cases.
- Report Recall@K, Hit@K, MRR@K, nDCG@K, exact/within-tolerance timestamp hit, false-positive rate, query coverage, no-result quality, calibration, per-facet and per-language breakdown, latency p50/p95, throughput, cost/query, GPU/CPU memory, failure rates.
- Use explicit query set and versioned evaluator. Include simple exact queries, compound queries, multilingual/transliterated, voice/dialogue, rare scene, identity/action disambiguation, negative/no-match, ambiguity, follow-up and adversarially misleading queries.
- Gate: customer anchor case reproduced; benchmark improves over baseline on held-out real corpus; misses/false positives audited; query decomposition inspected; provenance/time verified; service reliability and privacy/security review passed; owner/client acceptance recorded. Until then status = `candidate / not production-ready`.
