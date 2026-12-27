# L2 Video Indexing and Scene Retrieval Architecture Brief

**Date:** 2026-12-27  
**DOMAIN:** Video indexing, temporal retrieval, and product architecture  
**TASK:** Explain the current Theme B evidence, compare it with public methods, and prepare a decision-ready architecture for an owner discussion  
**GOAL:** Define what a user must be able to type, what evidence the system must index, how the correct playable moment is retrieved, and how to prove it works  
**PILLAR STATUS:** Research synthesis complete; project implementation and real-film corpus evaluation not executed in this L2 pass

## Executive finding

The current Theme B code is a small frame-and-transcript retrieval service. It is not yet a full-film scene digitalization system. The main gap is concrete: the documented V1.3 index contains five public demo clips, 300 one-second frame records, and 17 transcript segments. Its search path compares a free-text query against caption, visual, and transcript evidence, applies a heuristic route and fusion rule, then returns a timestamped playback window. That is useful baseline infrastructure, but it cannot establish that a query such as “Shah Rukh Khan jumping” will find the right scene in a large licensed Hindi-film corpus.

Public material supports a layered architecture: prepare and index a title once; preserve shot, scene, speech, text, entity, and time evidence as linked records; decompose each query into evidence constraints; retrieve candidates from relevant channels; fuse and localize them; then return a verifiable, playable interval. Eight-second windows can be useful dense retrieval units. They are not semantic scenes.

No recent public source I found exposes Google Search or Meta’s private end-to-end film-scene-search internals. Google Cloud’s 9 Dec 2026 article describes **Bertelsmann AI Hub’s Twist platform built with Gemini on Google Cloud**, not Google Search or YouTube. Meta’s public video-delivery article is about recommendation serving, not arbitrary natural-language scene search. Treat those boundaries as part of the evidence.

## Current Theme B state from disk and runtime

### Verified in the accessible project

- The governing Theme A/B contract requires `query → retrieval → ranking/fusion/reranking → clip/segment → timestamp/source → preview/playback/UI`, with no fabricated retrieval metrics: [product contract](../00_governance/CURRENT_PROTOCOLS_2026-12-23/04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md).
- The V1.3 code’s primary scored streams are text embeddings of frame captions, visual embeddings of sampled frames, and text embeddings of transcript rows. The served route uses weighted fusion, a heuristic router, optional dialogue priority, a relevance floor, a borderline verifier, duplicate collapse, and a 16-second playback window. Relevant code: [hosting_ranker.py](/Users/srujansai/Desktop/ZEE/video_finder/backend/hosting_ranker.py:561), [match_policy.py](/Users/srujansai/Desktop/ZEE/video_finder/backend/match_policy.py:1), and [dialogue_priority.py](/Users/srujansai/Desktop/ZEE/video_finder/backend/dialogue_priority.py:1).
- The documented V1.3 corpus is *Big Buck Bunny*, *Sintel*, *Tears of Steel*, *Elephants Dream*, and *Cosmos Laundromat*: 5 clips × 60 sampled seconds = 300 frames, with 17 transcript segments. See [INDEX_CONTENT_VERIFY.md](/Users/srujansai/Desktop/ZEE/outputs/l1b/tb_v1.3/evidence/INDEX_CONTENT_VERIFY.md) and [LABELLING_RULE.md](/Users/srujansai/Desktop/ZEE/video_finder/eval/LABELLING_RULE.md).
- The current query policy explicitly rejects non-Latin scripts and detected Hinglish. It supports this particular English demo corpus, not a general multi-language film archive. This is stated in [match_policy.py](/Users/srujansai/Desktop/ZEE/video_finder/backend/match_policy.py:158).
- The code has a live `/api/search` endpoint, so the backend is not merely a list of canned examples. However, I did not run a query or manually test the current UI in this pass. The reported “recommended scenes only” behavior is therefore **not independently reproduced** here.
- The repository’s latest commit is `629809c` from 23 Dec 2026. `git status` shows untracked `outputs/`, `tests/test_worker4_security_audit.py`, `guard.sh`, and `SECURITY_REGRESSION_LOG.md`. No later product commit or V1.4 search implementation was observed in this pass.
- The 27 Dec L1-B return says the V1.4 contract is dispatched but L0 execution was `NOT_STARTED / NOT EVIDENCED`; the V1.4 folder had a draft contract, and the requested readiness/return artifact was absent when checked. The live Orca CLI showed L1-B and L0-B turns as `done`; a done turn is not proof of an implemented product. See [L1-B-RETURN-2026-12-27.md](../05_returns/zee/L1-B-RETURN-2026-12-27.md).

### Documented evaluation defects that block an honest quality claim

The latest L1-B return records five label errata, a 106-versus-108 sample-count mismatch, an unanchored `accepted_ranks.json`, a declared unseen holdout with zero items, and three cross-split paraphrase overlaps. It also records a 44.04% raw near-duplicate share in top 10, reduced to zero after display collapsing. Those findings are **reported in the L1 return**, not recomputed from every underlying input during this L2 pass. Until L1/L0 reconcile them and produce a disjoint, genuinely exercised set, current recall and timestamp quality should be treated as **NOT MEASURED for the new product objective**.

The existing system is best understood as a V1.3 retrieval baseline with useful plumbing. It is not evidence of production-grade search over complete commercial films.

## Why the current architecture misses the requested experience

| Layer | Current evidence | Gap for full-film scene search |
|---|---|---|
| Corpus | Five demo titles and the first 60 seconds of each in the documented index | No representative multi-hour, rights-cleared film library; no coverage proof for the scenes users expect |
| Temporal units | One-second sampled frame rows plus transcript segments; result playback expands around a hit | No verified shot-boundary, semantic-scene, event, or recurring-character index in the examined search schema |
| Evidence channels | Caption text, visual embedding, transcript text | No verified indexed OCR/logo, tracked object/person, location, or scene-entity search channel in the examined path |
| Query handling | Free text, lexical intent heuristics, route selection, dialogue-priority rule | No structured event graph for identity + action + object + place + sequence constraints |
| Language | English-only acceptance; non-Latin and Hinglish explicitly rejected | Hindi, Hinglish, mixed-language dialogue, and regional-language retrieval are outside the current validated scope |
| Result proof | Ranked frame/transcript candidates and a 16-second playback window | No validated exact-moment success rate on representative full films; current timestamp score is not a scene-boundary guarantee |
| Evaluation | Frozen V1.3 query data has recorded integrity defects | No clean, independent gold set that measures retrieval, localization, playability, negative queries, and language slices for the new goal |
| User experience | Search endpoint and result/player path exist in code | The reported UI issue needs a direct reproduction against the actual product version; no UI test was run here |

The engineering failure is not simply “too few layers.” The evidence channels are not yet joined into a sufficiently rich, timestamped model of a film, and query-time ranking cannot recover evidence that ingestion never indexed. Adding a large number of disconnected classifiers would create more metadata and cost without necessarily producing the right scene.

## What public methods show

### Durable design pattern

Google’s public Video Intelligence APIs expose different annotation types and granularities, including labels, speech, text, objects, and shot boundaries. Azure AI Video Indexer documents scene and shot segmentation, OCR, object and observed-person detection, speaker/transcript signals, textual logos, and exact-moment search that seeks the player to the matching time. These are product feature surfaces, not proof of perfect results, but they show why a single caption or embedding is not enough. [Google shot-change detection](https://docs.cloud.google.com/video-intelligence/docs/feature-shot-change) · [Google text detection](https://docs.cloud.google.com/video-intelligence/docs/feature-text-detection) · [Azure AI Video Indexer overview](https://learn.microsoft.com/en-us/azure/azure-video-indexer/video-indexer-overview) · [Azure exact-moment search](https://learn.microsoft.com/en-us/azure/azure-video-indexer/video-indexer-search).

### Current research window: 27 Nov–27 Dec 2026

1. **Scene structure is distinct from shot structure.** *Scene by Scene* (14 Dec, arXiv preprint) treats a scene as a coherent narrative unit aligned over shots and reports that non-speech audio can help distinguish continuity across visually different shots. It uses 460 films and a smaller human-reviewed test subset. This is a research result, not a ready-made production component. [Paper](https://arxiv.org/abs/2612.22523).
2. **Ordered multi-part queries need evidence-aware temporal reasoning.** *TEMPO-P* (14 Dec, arXiv preprint) unions candidates across events and visual/OCR/ASR evidence, then selects a temporally ordered path. It reports useful gains on its benchmark, while noting OCR/ASR misses and first-event localization failures. [Paper](https://arxiv.org/abs/2612.22770).
3. **Retrieval and precise boundaries should be separate stages.** *GAM* (5 Dec, arXiv preprint) predicts structured temporal intervals and supports different event durations and repeated occurrences. The reported benchmark scores are author results and need reproduction before any adoption claim. [Paper](https://arxiv.org/abs/2612.09057).
4. **Long-video search needs sparse evidence and cross-video identity/event linking.** *CLoVR-Bench* (6 Dec; accepted to NeurIPS 2026 per its arXiv record) contains 2,000 questions over 400 long-form videos and reports substantial model gaps in long-range retrieval and integrated reasoning. It is a diagnostic research benchmark, not a measure of this product. [Paper](https://arxiv.org/abs/2612.09789).
5. **Segmentation quality and speed must be measured on more than one film.** *TAPe* (13 Dec, arXiv preprint) compares frame representations under one fixed clustering protocol but evaluates scene quality by visual inspection on one film fragment. It is a candidate for a controlled baseline, not evidence of corpus-wide superiority. [Paper](https://arxiv.org/abs/2612.20703).
6. **Clip duration should be tied to confidence and use.** *CAPTURE* (28 Nov, arXiv preprint) studies calibrated temporal spans and watch-time reduction under stated coverage assumptions. The design lesson is to expose uncertainty and an expandable context window, not to present every nearest neighbor as “the scene.” [Paper](https://arxiv.org/abs/2611.38466).
7. **Google’s 8-second value is an embedding density option, not a scene definition.** The current Google multimodal embeddings documentation lists 15-second, 8-second, and 4-second minimum intervals for three video embedding densities. That can inform dense retrieval coverage, but it does not say that eight seconds is the semantic boundary of a scene. [Documentation](https://docs.cloud.google.com/gemini/platform/models/embeddings/get-multimodal-embeddings).
8. **Google Cloud’s recent industry example is a layered, persisted representation.** Bertelsmann AI Hub describes a pipeline that runs media preparation, shot detection, speech-to-text, batched VLM descriptions, entity registration, transcript-aware scene linking, and scene analysis; it projects scene context back to shots and publishes a normalized search-ready catalog. The blog reports its own system and measurements. It is not Google Search’s private pipeline. [Google Cloud Blog, 9 Dec 2026](https://cloud.google.com/blog/products/media-entertainment/building-twist-multi-modal-video-understanding-at-scale).
9. **Google label detection returns Knowledge Graph-linked entities with frame-level (1 fps) and shot-level labels, and categoryEntities that roll up hierarchically.** Frame-level sampling is one frame per second; shot-level labels entities within automatically detected scenes. User-defined segments constrain analysis windows. Each annotation carries a time offset and links to a Google Knowledge Graph entity ID. [Google Cloud docs](https://docs.cloud.google.com/video-intelligence/docs/feature-label-detection).
10. **Azure AI Video Indexer runs 30+ AI models per indexed video and emits time-stamped insights.** The insight set includes: face detection (grouped faces, celebrity name/biography); labels identification (visual objects and actions, 50+ languages); object detection (cars, handbags, backpacks, laptops); observed people detection (people, clothing, exact appearance timeframes); OCR (on-screen text); scenes/shots/keyframes (scene = single event with related shots; shot = frames differing by color/visual cues, with start/end times and keyframes); post-production clapper-board and digital-pattern detection; audio effects detection (laughter, crowd reactions, alarms, sirens); keyword extraction; named entities (locations, people, brands from audio + OCR); text-based emotion detection (anger, fear, joy, sad, none per sentence); topics inference (from transcription, OCR, and recognized celebrities); and transcription/translation/language identification in 50+ languages. Exact-moment search seeks the player to the matching time. [Microsoft Learn](https://learn.microsoft.com/en-us/azure/azure-video-indexer/insights-overview) · [scene/shot/keyframe](https://learn.microsoft.com/en-us/azure/azure-video-indexer/scene-shot-keyframe-detection-insight) · [exact-moment search](https://learn.microsoft.com/en-us/azure/azure-video-indexer/video-indexer-search).
11. **Competitor platforms expose facet-like search surfaces.** VideoDB supports `aggregate()` to count, group, or facet indexed fields (e.g., "count scenes by brand") and combines semantic, structured, and natural-language retrieval across scene, spoken-word, OCR, object, and brand indexes; its `query()` applies explicit structured filters such as `object_labels contains "phone"`. TwelveLabs offers visual-element/scene search, action/event search, image similarity, and entity search (people, car models, animal species, branded objects) across visual and audio modalities. Imaginario supports semantic search by people, dialogue, objects, sounds, emotions, and context, with three search types (visual, speech/speech, sound) and shot-level metadata enrichment. [VideoDB docs](https://docs.videodb.io/pages/core-concepts/indexes-and-search) · [TwelveLabs search](https://docs.twelvelabs.io/docs/guides/search) · [TwelveLabs entity search](https://docs.twelvelabs.io/docs/guides/search/entity-search) · [Imaginario video search](https://imaginario.ai/video-search-curation).
12. **Intent categories in real video search include action scenes, emotional tone, specific moments, abstract/vibe queries, and navigational recall of known scenes.** Research benchmarks and platform docs show users search for fighting, singing, dancing, flying, shaking hands, "car chase scenes," "romantic moments in 90s movies," exact moments like "a skydiver’s parachute opens," and remembered slogans or scenes. No source establishes the actual demand distribution for this product; that must come from consented query telemetry. [aimultiple video search benchmark](https://aimultiple.com/video-search-api) · [milvus media/entertainment use cases](https://milvus.io/ai-quick-reference/what-are-the-common-use-cases-for-video-search-in-media-and-entertainment) · [Vertx content-based video search](https://www.vertx.ai/blog/2021/02/11/what-is-content-based-video-search).

### What we can and cannot infer about Meta

Meta’s public Reels/video-delivery material supports multi-stage retrieval, filtering, ranking, deduplication, and real-time service constraints. Its public research also describes joint audio/video/text representations for retrieval. Those sources are older and do not establish a current Meta movie-scene finder. Do not describe their feed recommender as the architecture for this product. [Meta video delivery system, 10 Dec 2024](https://engineering.fb.com/2024/12/10/video-engineering/inside-facebooks-video-delivery-system/) · [Meta video/audio/text retrieval research](https://ai.meta.com/blog/learning-from-videos-to-understand-the-world/).

## Proposed product architecture

The reusable product unit is a **timestamped evidence record with provenance**, not a raw vector. The system should index a title once and answer many future queries from that catalog.

```mermaid
flowchart LR
  A[Rights-cleared source asset] --> B[Normalize media and timebase]
  B --> C1[Shot boundaries and keyframes]
  B --> C2[ASR, speakers and word times]
  B --> C3[OCR, logos and text spans]
  B --> C4[Visual entities, actions and objects]
  C1 --> D[Link shots into scenes and event records]
  C2 --> D
  C3 --> D
  C4 --> D
  D --> E[Typed multi-resolution index with source offsets]
  Q[User query] --> F[Intent decomposition and evidence routing]
  F --> G1[Lexical / transcript / OCR retrieval]
  F --> G2[Visual / entity / scene retrieval]
  F --> G3[Metadata and temporal constraints]
  G1 --> H[Candidate union, fusion and deduplication]
  G2 --> H
  G3 --> H
  E --> G1
  E --> G2
  E --> G3
  H --> I[Moment localization and evidence verification]
  I --> J[Timestamped playable result, evidence, confidence]
```

### Indexing plane: do expensive analysis once

1. **Asset manifest:** stable asset ID, source hash, title/version, duration, timebase/frame rate, language, available tracks, ingest status, rights/allowed-use metadata, access policy, and pipeline/model versions.
2. **Media preparation:** normalize timing and derive proxy/keyframes without losing source PTS mapping. Preserve the original source and index-to-source offset map.
3. **Dense temporal coverage:** retain a regular short-window layer (candidate 4–8 seconds with overlap, to be benchmarked) so sparse actions are not skipped. Preserve frame-level evidence where an exact object, logo, subtitle, or gesture matters.
4. **Shot layer:** detect cuts and store shot start/end, representative keyframes, visual description, camera/shot type, and confidence.
5. **Scene layer:** link shots using visual continuity, transcript, audio/music cues, entities, and format-specific narrative rules. Scene grouping should support uncertainty and multiple plausible boundaries; dialogue scenes, montages, intercuts, and action sequences do not all follow one rule.
6. **Speech/audio layer:** timestamped transcript words/utterances, language, speaker turns, optional translation linked to original text, and non-speech event labels. Do not treat semantic transcript similarity as proof of a visual action.
7. **Text layer:** OCR spans with recognized text, language, bounding box, start/end, source frames, and confidence; distinguish subtitle, signage, title card, UI/screen, and logo evidence when the model can support it.
8. **Entity/action layer:** tracked people, characters, objects, logos, and recurring locations with per-shot/per-frame references. Separate “person detected” from “named actor identified”; named identity needs a lawful, authorized source and its own confidence/error evaluation.
9. **Scene/event graph:** connect `asset → scene → shot → frame/window → event/evidence`; connect people, objects, speech, places, and temporal relations to their source offsets. Store model output, evidence spans, uncertainty, and revisions.
10. **Durable orchestration:** persist intermediate outputs and make indexing resumable/idempotent. Expensive VLM analysis should not rerun for every search query.

### Query plane: interpret intent, route evidence, return an actual moment

1. Parse a user query into typed constraints: entities, action/event, object or brand, place, visible text, dialogue/audio, affect, time relation, language, and optional metadata filters.
2. Distinguish a direct exact-quote search from a visual description, named-person request, brand request, multi-event sequence, or broad thematic request. Preserve the original query and the parsed form for audit.
3. Search the evidence channels that match the intent: lexical transcript/OCR, visual-language vectors, entity tracks, scene summaries, metadata, and explicit temporal relations. Run channels in parallel where useful.
4. Union candidates instead of allowing one weak component to eliminate the correct asset too early. Keep per-channel support, then rerank short candidate intervals using the query and nearby context.
5. Localize a specific occurrence and verify boundaries against source timestamps. For “first”, “then”, “before”, and “while”, solve the relation over candidate events rather than returning an unrelated high-similarity frame.
6. Verify that the media exists, the player seeks to the matched source offset, the requested interval contains the evidence, and the result is within the caller’s access/rights policy.
7. Return the best clip with exact start/end, a useful context extension, evidence chips (for example `visual action`, `spoken line`, `OCR text`), confidence/uncertainty, and playable preview. If evidence is insufficient, return a clear no-match or ask a focused clarifying question. A recommendation panel can supplement results but cannot substitute for the matched scene.

### Worked query decomposition

For **“Show Shah Rukh Khan jumping over a moving train, then landing beside a red car”**, the query planner should not treat the sentence as one embedding. It can create:

| Constraint | Evidence channel | Temporal relation |
|---|---|---|
| Named person: Shah Rukh Khan | authorized identity or approved cast/entity catalog | overlaps event 1 |
| Action: jumping | action/localization evidence | event 1 interval |
| Object/event: moving train | object/scene evidence | overlaps event 1 |
| Action: landing | action/localization evidence | after event 1 |
| Object: red car | object/appearance evidence | near event 2 |
| Same title/scene | asset/scene graph | both events in same source; configurable gap |

The output is a candidate source interval with evidence for each constraint. The identity match must remain distinct from “a man” or “a person.” A missing train or unapproved identity lookup must reduce confidence or yield no-match; it must not be filled by a model-generated story.

## Searchable facet catalogue

This is a catalogue of **user-searchable facets**, not a plan to install 95 models. A small number of extraction systems can emit multiple typed records, and not every facet belongs in the first product version.

| # | Category | Searchable facet |
|---:|---|---|
| 1 | Asset | Title / programme |
| 2 | Asset | Series, franchise, episode, or collection |
| 3 | Asset | Release year or production period |
| 4 | Asset | Original language and detected languages |
| 5 | Asset | Duration and source version/cut |
| 6 | Asset | Source collection or file identity |
| 7 | Asset | Rights/allowed-use status |
| 8 | Asset | Access class / restriction |
| 9 | People | Number of visible people |
| 10 | People | Named person, when authorized and supported |
| 11 | People | Character or recurring-entity identity |
| 12 | People | Speaker identity / speaker turn |
| 13 | People | Person entering or leaving frame |
| 14 | People | Foreground, middle-ground, or background position |
| 15 | People | Screen position or movement across frame |
| 16 | People | Clothing type/color |
| 17 | People | Face visible, turned away, or occluded |
| 18 | People | Same entity across shots/scenes |
| 19 | Action | Fighting / sparring |
| 20 | Action | Jumping / leaping |
| 21 | Action | Dancing |
| 22 | Action | Singing / performing |
| 23 | Action | Smiling / laughing |
| 24 | Action | Crying / grieving |
| 25 | Action | Walking / running |
| 26 | Action | Falling / rising / landing |
| 27 | Action | Speaking / listening |
| 28 | Action | Pointing / waving / gesturing |
| 29 | Action | Embracing / greeting / separating |
| 30 | Action | Driving / riding / operating a vehicle |
| 31 | Action | Holding, using, dropping, or picking up an object |
| 32 | Action | Action start/end and duration |
| 33 | Action | Repeated occurrence of an action |
| 34 | Object | Object category and instance |
| 35 | Object | Vehicle type/model/color |
| 36 | Object | Weapon, tool, instrument, or prop |
| 37 | Object | Product or package |
| 38 | Brand | Visible logo or brand mark |
| 39 | Brand | Spoken brand mention |
| 40 | Brand | Brand in OCR vs brand in dialogue |
| 41 | Relation | Person holding/using a particular object |
| 42 | Setting | Indoor / outdoor |
| 43 | Setting | Room, building, street, landscape, stage, or vehicle interior |
| 44 | Setting | Day / night / dawn / dusk |
| 45 | Setting | Weather or visible environmental condition |
| 46 | Setting | Crowd or group size |
| 47 | Setting | Location identity when source-backed |
| 48 | Text | Exact OCR text on screen |
| 49 | Text | Subtitle/caption text |
| 50 | Text | Signs, boards, labels, documents, screens |
| 51 | Text | Title card, credits, lower third, or overlay |
| 52 | Text | OCR language and text location |
| 53 | Text | Appearance interval for text/logo |
| 54 | Camera | Close-up / medium / wide / extreme wide |
| 55 | Camera | One-shot / two-shot / group shot |
| 56 | Camera | Pan / tilt / tracking / handheld / static |
| 57 | Camera | Cut, fade, dissolve, black frame, or transition |
| 58 | Camera | Shot and scene boundary |
| 59 | Camera | Point of view / camera angle |
| 60 | Camera | Lighting, color, or low-light condition |
| 61 | Audio | Exact spoken phrase |
| 62 | Audio | Approximate/paraphrased spoken phrase |
| 63 | Audio | Speaker turn and timestamp |
| 64 | Audio | Language, code-switching, and translation |
| 65 | Audio | Voice-over / off-screen speech |
| 66 | Audio | Music presence or music-cue metadata |
| 67 | Audio | Crowd cheer, applause, booing, or laughter |
| 68 | Audio | Impact, explosion, alarm, siren, or other sound event |
| 69 | Audio | Silence or low-audio interval |
| 70 | Audio | Number of speakers / overlap |
| 71 | Affect | Apparent facial expression |
| 72 | Affect | Speech sentiment / vocal affect |
| 73 | Affect | Excitement, sadness, anger, fear, surprise, or joy estimate |
| 74 | Narrative | Conflict, reveal, reunion, departure, or other story beat |
| 75 | Narrative | Setup, escalation, payoff, or aftermath relation |
| 76 | Time | Before / after / then |
| 77 | Time | During / while / at the same time |
| 78 | Time | First / last / every occurrence |
| 79 | Time | Event duration or minimum/maximum clip length |
| 80 | Time | Exact source timecode / frame interval |
| 81 | Time | Two events in the same scene/title |
| 82 | Time | Same person/event across multiple titles |
| 83 | Time | Object appears before/after an event |
| 84 | Result | One result per title vs multiple moments per title |
| 85 | Result | Minimum confidence / evidence requirement |
| 86 | Result | Include or exclude a title, person, action, or setting |
| 87 | Safety | Content rating or sensitive-content category under access policy |
| 88 | Workflow | Previewable interval and exact seek behavior |

Expressions and emotions are uncertain model inferences, not facts. Identity, biometric, sensitive-content, and media reuse features need separate access, consent, rights, and error policies before they become product claims.

## Evaluation that matches the actual product

Build a new frozen set from rights-cleared material. Query language should come from approved stakeholder examples and, once available, consented and de-identified tester logs. No one can truthfully claim the “most asked queries” before such logs are collected and labeled.

Every query record should specify: original wording, language, intent facets, required vs optional constraints, target asset, all relevant time intervals, acceptable boundary tolerance, evidence modality, hard negatives, and adjudicator provenance. Split by title or genuinely disjoint scene/entity groups so paraphrases or neighboring frames do not leak between train/calibration/holdout.

Report separate measurements:

- **Asset retrieval:** Recall@K, Precision@K, MRR/nDCG, and no-match precision/recall.
- **Moment localization:** Recall@K at tIoU 0.5/0.7, median start/end error, and success within the stated tolerance.
- **Evidence:** per-facet precision/recall; ASR word error and timestamp alignment; OCR text and interval correctness; identity/object/action errors; scene-boundary quality.
- **End-user journey:** playable-result rate, seek-to-source correctness, correct clip coverage, no-result behavior, and duplicate rate before and after collapse.
- **Operations:** indexing throughput and cost per media hour, query p50/p95 latency, storage/index size, failure/retry rate, and model/version provenance.
- **Slices:** visual action, dialogue/quote, OCR/brand, named entity, count, temporal relation, emotion, English, Hindi/Devanagari, Hinglish, mixed language, and negative/no-match.

Use one change per ablation: one-second frame baseline vs overlapping short windows; add shot boundaries; add scene linking; add OCR/ASR/entity channels; add query decomposition; add cross-encoder/VLM reranking; add temporal relation solver. Preserve each baseline and reject a change if it degrades the category it was meant to improve or breaks latency/cost limits.

## Product sequence for L1/L0 to decide

1. **Truth and corpus:** confirm the actual product version, inspect the current UI journey, and establish the media source, rights/allowed use, full duration, languages, and evaluation coverage. Keep the five-clip V1.3 baseline intact.
2. **Index model:** define stable asset, scene, shot, interval, transcript, OCR, entity, and evidence schemas with source-time mapping and pipeline provenance.
3. **Retrieval path:** implement query decomposition and channel routing, candidate union/fusion, context-aware reranking/localization, and explicit no-match behavior.
4. **Proof:** repair V1.4 evaluation integrity separately; then measure the complete flow on a new, disjoint, representative set of full-length media. Do not use local 8102 results as production results.
5. **Showcase:** make the user journey visually clear: type query → see evidence-backed result → jump to the exact timestamp → expand context or play. Final UI work follows verified relevance and timestamp behavior.
6. **Production gate:** deployment, corpora, access, uptime, security, and stakeholder sign-off remain independent checks. No production operation is authorized by this L2 research brief.

## Fifteen-minute architecture discussion

| Time | Topic | Decision or takeaway |
|---:|---|---|
| 0–2 min | What success looks like | Exact query → correct source moment → playable timestamp, or honest no-match |
| 2–4 min | Current evidence | Five short public demos, 300 frame rows, 17 transcripts, small evaluation defects; not a full-film corpus |
| 4–8 min | Architecture | Persisted multi-resolution index; query decomposition; typed channel retrieval; fusion; localization; evidence-backed playback |
| 8–10 min | Research signals | Scene ≠ shot ≠ fixed window; 8 seconds is an embedding interval; large systems evaluate each layer |
| 10–12 min | Evaluation | Disjoint full-title holdout, moment metrics, playability, multilingual slices, latency and indexing cost |
| 12–15 min | Owner choices | Rights-cleared corpus and access path; target languages/intents; acceptable timestamp tolerance; what qualifies as showcase-ready |

### Questions to resolve at the meeting

1. Which full-length titles/assets can be used for indexing, demo, and commercial reuse, and where are they stored?
2. What is the approved test route for Hindi, Hinglish, and regional-language searches?
3. Are named actors/characters an explicit product requirement, or should the first acceptance target describe visible people/actions without identity claims?
4. What timestamp tolerance makes a result usable to Vinay’s team: exact action interval, a few seconds, or an expandable context clip?
5. Which customer requests should be captured as query telemetry, with what privacy and retention policy, to learn actual frequency rather than guess it?
6. What concrete latency, indexing-throughput, corpus-size, and infrastructure-cost targets define a viable showcase?
7. Which specific server/app and project directory contain the other prototype the owner described? The current host inventory did not identify a distinct VaultStack prototype path, so that comparison remains **NOT VERIFIED**.

## Competitor/prototype observation boundary

The owner reports that another team showed real Hindi-film scenes and working text-to-scene searches. The names and details in this unsupplied conversation are **owner-reported and spelling/ASR-uncertain**. No third-party prototype, server directory, or 130 GB media set was located or inspected in this pass. Do not turn the demonstration into a technical claim about its architecture or data scale. A read-only comparison can be performed once the exact authorized host/path is supplied; the review should record observed query behavior, indexed source scope, timestamps, latency, and failure cases without copying their code, index, or media.

## Evidence boundaries

- **VERIFIED:** files and code listed above are present in the accessible local workspace; current local Orca agent state showed L1-B and L0-B as done; no V1.4 L0 readiness/return was present at the paths checked.
- **REPORTED:** 27 Dec L1-B return’s evaluation findings; the other team’s demonstration and media scale as described by the owner.
- **NOT MEASURED:** current production query quality on real full-length movies; actual UI failure reproduction; query-demand distribution; multilingual accuracy; production latency and cost for full-feature ingestion; named-person/brand/scene accuracy.
- **NOT EXECUTED:** product code changes, model installs, evaluations, production operations, and third-party server inspection.

## References

- Theme B acceptance and end-user journey: `00_governance/CURRENT_PROTOCOLS_2026-12-23/04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md`.
- Current local Theme B implementation: `ZEE/video_finder/backend/hosting_ranker.py`, `match_policy.py`, and `dialogue_priority.py`.
- Corpus and label evidence: `ZEE/outputs/l1b/tb_v1.3/evidence/INDEX_CONTENT_VERIFY.md`; `ZEE/video_finder/eval/LABELLING_RULE.md`.
- Latest L1-B return and V1.4 status: `05_returns/zee/L1-B-RETURN-2026-12-27.md`.
- Public sources and papers are linked inline above; preprints are labeled as such.
