# Teardown & Adaptation Plan — Nilesh / Herschel (Harsala) Video Work vs ZEE Theme B (Video RAG)

**Worker:** dispatched Orca worker, session `orca_session_id:20e1ad51-f256-413b-a59f-dc6dfe325ca0`, task `task_8b486c9ba496`
**Date:** 2026-12-28
**Workspace:** `/Users/srujansai/Desktop/VS R&D CP`
**Mode:** read-only research. Exactly one file written (`06_reports/2026-12-28_NILESH_HERSCHEL_TEARDOWN_AND_ADAPTATION.md`). No git push, no production change, no credentials printed, no contact with Vinay/Nilesh/Harshil, no G-PHI.
**Web research:** attempted via OpenCode web search; returned HTTP 402 (payment required), so no web citations are used and nothing public about Herschel/Harsala was verified externally.

---

## 0. Method

Everything below is traced to canon: the Source Vault call hybrids (`00_SOURCE_VAULT/calls/`), the Nilesh WhatsApp hybrid (`00_SOURCE_VAULT/chats/2026-12-23_nilesh-1to1/CHAT_HYBRID.md`), the owner raw concern O-1252 (`00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-28_O-1252.txt`), `01_portfolio/project_registry.yaml` (zee_theme_b entry), and the ZEE repo at `/Users/srujansai/Desktop/ZEE/` (Theme B handoff, TB-V1.3 acceptance matrix/eval, `video_finder/` backend). The three Vinay documents were extracted read-only from `~/Downloads/` ("Brainstorming before final architecture.docx", "Content Intelligence .docx", "serial intelligence and search architecture - implementation plan.docx") via zipfile + word/document.xml; originals left untouched.

Where a number is quoted, its source file and location are cited. Where I re-verified a number myself (e.g. sealed raw record count = 108, unseen_holdout negatives = 0/0), I say so. Where the registry states something I could not re-verify from disk, I attribute it to the registry.

Herschel = Harsala per the task preamble; O-1252 writes the name as "hanshaloe". I treat that as the owner's usage, not an independently verified identity.

---

## 1. What they built, in plain words

### 1.1 Nilesh — his own video RAG pipeline (described, not measured)

On the 2026-12-14 12:52 IST call (Record 20), Nilesh describes a video retrieval system he built himself:

- Split a video into frames; for **each frame**, run two paths in parallel:
  1. A caption model (Qwen 2.5 VL) describes the frame segment ("a boy sitting near a river"), and that caption text is converted into embeddings.
  2. Google **SigLIP2** produces a visual embedding directly for the same purpose.
- Both embeddings go into a shared content store; results are fused with **RRF (reciprocal rank fusion)** to get final clips.
- Clip retrieval is claimed **"done less than a second for now"**, with the remaining goal being to "increase accuracy".
- **Whisper** is added so spoken dialogue can be queried ("when someone said that, I like it → get the exact clip").
- At that time the stack on the VaultStack PC was **Qwen2.5-VL 7B in Ollama** and **PaddleOCR on CPU** (the latter for the OCR lane); everything had to fit the VaultStack PC for the client demo.

Sources:
- `00_SOURCE_VAULT/calls/20_2026-12-14_1252_nilesh/CALL_HYBRID.md`, §2 verbatim (lines 48-50): "I have divided the video each and each frame into many frames... passing it in two ways... 2.5 VL... describe it... converted into embeddings... SGLIP2 model... both the embeddings go in our content... using RRF, we get the final clips... it is done less than a second for now... whispers models... accept the dialogue also."
- Same file, §3 "Core intentions" / "Theme B — Video RAG" (lines 63-80, 80): pipeline summary (frames → Qwen2.5-VL captions + Google SigLIP2 embeddings → RRF fusion → clips under a second; Whisper for dialogue).
- Same file, §2 verbatim quotes (lines 89-91): "using RRF, we get the final clips", "it is done less than a second for now".
- `00_SOURCE_VAULT/chats/2026-12-23_nilesh-1to1/CHAT_HYBRID.md`, §2 (line 155): Nilesh on 15 Dec ~18:01 IST: "i havent calculated the exact parameters yet" — i.e. **no accuracy numbers exist for Nilesh's pipeline**.

### 1.2 Herschel / Harsala — the product the owner wants us to check (NOT VERIFIED — inaccessible)

The owner's raw concern O-1252 (2026-12-28) says, in substance:

- "check what these annihilations Herschel has done, and why Vinay has appreciated them"
- Herschel's work "is really showing **the scene, and where**" — i.e. exact scene/location grounding from video.
- "They have completed at least **10 to 20 percent of the real product**, but we haven't completed even 0.001 percent."
- "What we have done is some MVP demo, which is fucking asshole. We don't even have worth to even show it."
- Nilesh and Herschel's product: Vinay on 27 Dec 21:42 IST: "**They have put on company server**" (so we cannot access it); Srujan on 27 Dec 21:41 IST asked Vinay to "share me those nilesh n harhsals product i will also check how it works".

Sources:
- `00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-28_O-1252.txt`, line 227: the Herschel block ("annihilations Herschel has done", "showing the scene, and where", "10 to 20 percent", "0.001 percent", "nilesh n hanshaloe", and the pointer to `~/Downloads/Content Intelligence .docx`).
- Same file, line 55: `[27/12/26, 9:42:14 PM] Vinay Gahlot: They have put on company server`.
- Same file, lines 53-54: Srujan asks Vinay to share Nilesh/Harsala's product so he can check how it works.

**Verdict:** Herschel/Harsala's product specifics (name, architecture, metrics, URL) are **NOT VERIFIED** by this worker. It is on a company server we cannot reach. Only the owner's characterization exists.

### 1.3 The incumbent being adapted: ZEE Theme B "Video Finder" (Srujan's build)

Theme B is ZEE's own product, already live and measured. This is the baseline we must match, then beat.

- **Demo (V1.2, STATUS_FOR_NILESH, 17 Dec):** 3 public CC-BY 60-second clips (`big_buck_bunny`, `sintel`, `tears_of_steel`); 180 frames at 1 fps; 3 transcript segments (tears_of_steel only); models: Qwen2.5-VL 3B captions (Moondream fallback), **SigLIP2** visual embeddings (`ViT-B-16-SigLIP2/webli`, CPU), **all-MiniLM-L6-v2** text embeddings, **openai-whisper-small** ASR (CPU), **FAISS + RRF k=60**, j-hartmann emotion classifier; UI deferred.
  - Video Top-1 **13/14 (0.9286)**; Hit@5 **14/14 (1.0000)**; MRR@5 **0.9429**.
  - Timestamp (±10s): Top-1 **8/14 (0.5714)**; Hit@5 **11/14 (0.7857)**; MRR@5 **0.6667**. Hit@10 0.9286, MRR@10 0.6871.
  - Dominant indexed emotion: disgust 115/180 frames (63.9%).
- **15 Dec metric correction** (chat): literal timestamp Hit@5 = 78.57%, MRR@5 = 0.6667; the earlier 92.86%/0.6871 figures were Hit@10/MRR@10 — labeling corrected. 14 test queries: correct video first 13 times, top-5 in all 14; p95 ~15.4 ms (demo-scale claim).
- **23 Dec live (chat):** both themes live on VaultStack PC via ngrok; Theme B URL `https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app`; 3 CC-BY demo clips; measured latency **server p50 173 ms / public p50 451 ms**; real-Chrome Playwright E2E **20/22 gates PASS** (2 gaps documented honestly).
- **TB-V1.3 (current branch `tb-v1.3`, HEAD cf3dcc4):** 5-clip index (`big_buck_bunny`, `sintel`, `tears_of_steel`, `elephants_dream`, `cosmos_laundromat`); **300 frames / 17 transcript segments** (verified in `corpus_dump_v13.json`); adds an ingest pipeline (`backend/ingest.py`, 867 lines), a dialogue-priority rule (W4), a borderline relevance verifier (W5, Ollama qwen2.5:1.5b/qwen3:4b, band_hi 1.35, 1.5s timeout, fail-open), near-duplicate collapsing (`backend/dedup.py`), and a frozen 80-query eval set with `run_tb_v13_eval.py` (28,829 B).

Sources:
- `ZEE/handoff_nilesh_2026-12-17/theme_b/STATUS_FOR_NILESH.txt` (whole file).
- `ZEE/handoff_nilesh_2026-12-17/theme_b/health_response.json` (180 frames, 3 transcript rows, emotion distribution).
- `00_SOURCE_VAULT/chats/2026-12-23_nilesh-1to1/CHAT_HYBRID.md`, §2 (lines 72-96: 14 Dec model list + metrics; lines 115-120: 13/14, 14/14, 15.4 ms, 3 clips; lines 140-155: 15 Dec corrections and next-stage work; lines 200-231: 23 Dec live URLs, ddf9, server p50 173 ms / public p50 451 ms, 20/22 E2E gates).
- `ZEE/outputs/l1b/tb_v1.3/KNOWN_LIMITATIONS.md` (all 13 limitations; #1 5-clip corpus, #6 emotion audit 36.7% vs 23.3% n=30, #4 near-dup 44.84% → 0.0 raw-to-collapsed, #5 non-Latin/Hinglish refused 4/4).
- `ZEE/outputs/l1b/tb_v1.3/eval/corpus_dump_v13.json` (frame_count 300, transcript_count 17, 5 videos).
- `ZEE/video_finder/backend/hosting_api.py` `do_search` (lines 165-194): hybrid search via canonical RRF ranker over frames/transcripts/cap_matrix/tr_matrix with encode+rank timing.
- `ZEE/video_finder/backend/dialogue_priority.py` (W4: INTENT_MIN_COSINE 0.30, DIRECT_MIN_COSINE 0.52).
- `ZEE/video_finder/backend/relevance_verifier.py` (W5: verifier band_hi 1.35, fail-open).
- `ZEE/video_finder/NEXT_HYPOTHESIS.txt` (next timestamp method; +0.0714 MRR@5 gate; new holdout blocked, does not exist on disk).

### 1.4 Vinay's architecture spec — the target direction (3 documents, ~/Downloads, read-only)

These are not "what Nilesh/Herschel built"; they are the production spec Vinay has conveyed (and that the owner echoes in O-1252 by pointing at `~/Downloads/Content Intelligence .docx`). They define what "match and beat" means architecturally.

- **"Content Intelligence .docx"**: End-to-End Production Architecture. Scope: Verified Shot Search, Character & Story Mapping, Emotion Intelligence, Narrative Intelligence, Cliffhanger Detection, Synopsis Generation. Five engines (Shot Search, Character Intelligence, Story Intelligence, Emotion & Narrative Intelligence, Synopsis Generation) over one shared Media Evidence Infrastructure. Offline catalogue processing + online search. Deterministic evidence/knowledge infrastructure: **no fabricated shot references or timecodes**, no unverified character identities, explicit uncertainty/abstention, reproducible indexing, measurable accuracy with **release-blocking quality gates**, human approval for ambiguous/high-impact items.
- **"serial intelligence and search architecture - implementation plan.docx"**: Extract once at four levels (shot, scene, character, episode/story) across 13 information types; three KB layers (canonical PostgreSQL, temporal knowledge graph, OpenSearch + vector retrieval); filter-first search with a constrained-LLM query planner + deterministic filters/graph/temporal execution + semantic fallback; 5 non-negotiable rules (accuracy at extraction, identity before interpretation, evidence-backed graph, safe negative results "unknown ≠ no", continuous evaluation). Proposed benchmarks: ≥95% precision for hard-filter labels, ≥90% Precision@10, Recall@20. Build priority: ingestion/shot-scene/timestamps → character/dialogue → core visual → interactions/events → filter-first search → advanced emotion/narrative.
- **"Brainstorming before final architecture.docx"**: Review of a "Filter-first serial search" proposal against a **137-query catalogue** (80 label-filter-only / 28 graph-resolution / 12 temporal-logic / 9 semantic; 128/137 = 93.4% count match verified, with the qualification that this verifies catalogue arithmetic not real answerability). Adopt: query compiler (typed plan, not SQL), fixed labels as sparse evidence-backed assertions, emotion as 3-layer filter (observable behaviour / perceived emotion / scene mood), temporal logic (before/after/during/first/last/within N seconds), exact/hybrid/semantic retrieval modes, do not auto-relax exclusions/negations, counts/aggregates as first-class ops.

Sources:
- `~/Downloads/Content Intelligence .docx` (extracted text at `/tmp/doc_content.txt`), §1-2.
- `~/Downloads/serial intelligence and search architecture - implementation plan.docx` (extracted text at `/tmp/doc_serial.txt`), §1-5, §17-19.
- `~/Downloads/Brainstorming before final architecture.docx` (extracted text at `/tmp/doc_brainstorming.txt`), §1-2, items A-R.
- `00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-28_O-1252.txt`, line 227 (owner points at the Content Intelligence docx and demands "outmatch... nilesh n harsala").
- Same file, lines 20-21 (Vinay: "find out all 50+ elements through which a video can be searched"; "use query decomposition"); lines 25-27 (Vinay core stack: TransNetV2 F1 96.2 BBC Planet Earth / 77.9 ClipShots; WhisperX word-level dialogue + speaker labels; Qwen4-35B-A3B ~37 GB Ollama; OpenTimelineIO); line 52 (narrative graph analysis); line 58 ("emotionals... just a filter"); line 62 ("put labels and filter from them"); line 63 ("check for all 100+ possible queries"); lines 102, 158, 191-196 (workshop exit criteria: Recall@K/nDCG/temporal IoU/emotion agreement/p95 latency; p95 under 800 ms; Recall@10 +20% relative over baseline; emotion agreement ≥ inter-annotator; p95 < 800 ms; editor task time 40% faster).

---

## 2. Their evaluation method and numbers (with sources)

### 2.1 Nilesh — no numbers

Nilesh has not published or calculated accuracy numbers for his pipeline. On 15 Dec 2026 ~18:01 IST: "i havent calculated the exact parameters yet" and "not focussing very much on ocr part as you are doing". Source: `00_SOURCE_VAULT/chats/2026-12-23_nilesh-1to1/CHAT_HYBRID.md`, §2 lines 173-176. His only quantitative claim is qualitative: RRF clip retrieval "less than a second" (Call 20, §2). **NOT MEASURED.**

### 2.2 Herschel/Harsala — no numbers accessible

The owner characterizes the product as excellent and "10 to 20 percent of the real product" complete, but gives no metrics, no eval method, no URL. It is on a company server. **NOT VERIFIED / NOT MEASURED.**

### 2.3 Theme B incumbent — measured numbers (the baseline we must beat)

| Metric | Value | Conditions | Source |
|---|---|---|---|
| Video Top-1 | 13/14 = 0.9286 | 14 queries, 3 public 60s clips | `ZEE/handoff_nilesh_2026-12-17/theme_b/STATUS_FOR_NILESH.txt` |
| Video Hit@5 | 14/14 = 1.0000 | same | same |
| MRR@5 | 0.9429 | same | same |
| Timestamp Top-1 (±10s) | 8/14 = 0.5714 | same | same |
| Timestamp Hit@5 (±10s) | 11/14 = 0.7857 | same | same |
| Timestamp MRR@5 | 0.6667 | same | same |
| Latency p95 | ~15.4 ms (demo claim) | 14 test queries | Chat 14 Dec, lines 115-120 |
| Latency p95 | server 173 ms / public 451 ms | live ngrok, 23 Dec | Chat 23 Dec, lines 204-211 |
| E2E gates | 20/22 PASS | real Chrome, public URL | Chat 23 Dec, line 211 |
| V1.2 sealed baseline on V1.3 code | Vid@1 100% (50/50); TS@1±5s 98%; NearDup@10 raw 44.0% → collapsed 0.0%; false rejections 0/52; negatives cal 13/13 + val 13/13; unseen_holdout negatives **0/0**; server p95 83.54 ms; verifier band p95 901.05 ms | localhost:8104, index `d6b0aa45…`, n=108 records **verified on disk** | `ZEE/outputs/l1b/tb_v1.3/eval/metrics_v12_3clip_v13code.md`; `raw_v12_3clip_v13code.json` record count = 108 (re-verified) |
| Production V1.2 baseline | server p50 174.2 / p95 197.1 ms; public wall p50 438.8 / p95 687.4 ms | raw_prod_public.json, n=108 | `ZEE/outputs/l1b/tb_v1.3/ACCEPTANCE_MATRIX.md` B13 |
| Emotion blind audit | candidate 36.7% (11/30) vs baseline 23.3% (7/30); macro-F1 0.4004 vs 0.3000 | n=30, self-attested blind, single git author; binomial p=0.344 vs baseline | `KNOWN_LIMITATIONS.md` #6; `emotion_human_audit.json`; registry honest_gap |
| Near-dup share top-10 | 44.84% raw (V1.2, n=50 headline positives); collapsed to 0.0 on sealed records; **V1.3 live top-10 NOT MEASURED** | `KNOWN_LIMITATIONS.md` #4; ACCEPTANCE_MATRIX B8 | same |
| Non-Latin / Hinglish | refused 4/4 each, `unsupported_language` | static replay | `KNOWN_LIMITATIONS.md` #5 |
| TB-V1.3 frozen eval set | 80 queries: 20 calibration / 38 validation / 22 unseen_holdout; categories incl. unseen_clip_positive 14, unseen_clip_hard_negative 8, dialogue_positive 14 | `run_tb_v13_eval.py` exists but A5/A8 **not run on V1.3 server** (owner-gated G3) | `tb_v1.3_frozen_query_set.json` (re-verified category/split counts); `KNOWN_LIMITATIONS.md` #2 |
| Calibration only (W4/W5) | dialogue play-window containment 1/5 → 5/5; verifier negatives rejected 10/11 (V1.2: 13/13); positives bypassed 28/35 (80%) at 0 ms | calibration split only; not validation | `L0_B_TB-V1.3_STATUS_REPORT.md` §2 |
| Indexing economics | 140.6 s and 61.6 s per video on PC; 7.8 / 5.0 MB per video-minute | two 5-clip index runs vs Nilesh's claimed 5-10 min per 10 videos | ACCEPTANCE_MATRIX B12 |

### 2.4 Eval-integrity defects (registry, L2-verified; cited as registry claims)

From `01_portfolio/project_registry.yaml`, zee_theme_b `theme_b_eval_integrity_2026_12_27`:

(a) judged labels carry 5 errata; (b) the 3-clip metrics' index sha `d6b0aa45…` matches the LOCAL instance only, so those metrics do not describe the PC production index; (c) raw ranking is 44% near-duplicates vs 0.0 collapsed; (d) `negatives.unseen_holdout.n = 0` despite a declared `cosmos_laundromat` holdout — **I re-verified: unseen_holdout negatives measured = 0/0, while 8 unseen_clip_hard_negative labels exist unmeasured** (`metrics_v12_3clip_v13code.md`, `tb_v1.3_judged_labels.json`); (e) cited n=108 — **I re-verified the sealed raw file contains exactly 108 records**; the registry's unresolved 106-vs-108 question remains open.

Commercial consequence (registry): "Because (d) removes the only unseen holdout and (c) inflates apparent retrieval quality, no Theme B retrieval-quality number is currently defensible to a client."

---

## 3. Gap table — Theme B today vs what they have

Each row: capability | Theme B today (evidence) | Nilesh / Herschel / Vinay spec (evidence) | Status (MEASURED / NOT MEASURED). "MEASURED" means we have a number on disk; "NOT MEASURED" means the capability exists only as a claim or is absent.

| # | Capability | Theme B today | Nilesh / Herschel / Vinay spec | Status |
|---|---|---|---|---|
| 1 | Shot-accurate retrieval with verified timecodes | Frame hits carry start/end + play windows; measured in `run_tb_v13_eval.py` hit_interval_distance/hit_grade | Vinay: no fabricated timecodes; PTS-preserved shot boundaries (impl plan §3.1-3.2) | MEASURED (Theme B) |
| 2 | Unseen hard-negative holdout, n≥14 | `negatives.unseen_holdout` measured **0/0**; 8 `unseen_clip_hard_negative` labels exist unmeasured; holdout declared but unrun | NEXT_HYPOTHESIS: new untouched non-overlapping holdout n≥14 (≥7 dialogue + ≥7 visual) before any run | NOT MEASURED |
| 3 | Near-duplicate share in top-10 | Raw 44.84% (V1.2 sealed, n=50); collapsed 0.0 on sealed records; **V1.3 live top-10 NOT MEASURED** | Vinay workshop: precision-first; Theme B own KNOWN_LIMITATIONS #4 flags it | NOT MEASURED (live V1.3) |
| 4 | Emotion as confidence-aware filter | j-hartmann tags on captions; blind audit 36.7% vs 23.3% (n=30), low agreement stated honestly | Vinay doc 1 §C: 3 layers (observable behaviour / perceived emotion / scene mood); low-confidence as candidate not filter | PARTIAL → NOT MEASURED as a filter design |
| 5 | Multilingual (Hinglish / non-Latin) queries | Refused 4/4 non-Latin and 4/4 Hinglish (`unsupported_language`) | Vinay impl plan §5: multilingual ASR, language per utterance, transliteration aliases; not built | NOT MEASURED (refusal measured; support absent) |
| 6 | Dialogue / spoken-line routing | W4 dialogue-priority rule; calibration 1/5→5/5, **not run on validation** | Vinay impl plan §5: WhisperX word-level + speaker, dialogue acts; Call 20: Nilesh already routes dialogue via Whisper | PARTIAL → NOT MEASURED on validation |
| 7 | Temporal reasoning (before/after/during/within N s) | `hit_in_interval` with ±tol; play-window containment in eval harness | Vinay doc 1 §G / impl plan §3.1: half-open intervals, temporal algebra ("within 30 seconds") | PARTIAL (tolerance-based, not algebra) |
| 8 | Knowledge graph: character → event → scene | None (no character registry, no relationship edges) | Vinay doc 1 §D / impl plan §3: temporal KG central; `Meera → MOTHER_IN_LAW → Sudha → PARTICIPATED_IN → Argument_102 → Scene_45` | NOT MEASURED (not built) |
| 9 | Evaluation rigor: gold set, leakage-free splits | Frozen 80-query set, hashes verified; but A5/A8 unrun, blind audit self-attested single author, 2 cross-split label overlaps, sha256 split rule not reproducible | Vinay workshop exit criteria: annotated gold set, inter-annotator agreement, episode-level train/val/test, unseen-series test | PARTIAL → NOT MEASURED (gates unrun) |
| 10 | Latency p95 | Production public p95 687.4 ms (measured V1.2 baseline); verifier band p95 901.05 ms exceeds 800 ms target | Vinay workshop: p95 query latency under 800 ms | MEASURED (borderline FAIL on verifier band) |
| 11 | Deployment: static domain, TLS/HSTS, access control + audit | Ephemeral ngrok URL (changes on restart), HSTS absent, access-key gate | Vinay doc 2: rights filters before ranking, access control + audit logs; Vinay 27 Dec: static-domain option | NOT MEASURED (gaps documented in KNOWN_LIMITATIONS #7, #10) |
| 12 | Contract → video join key / unified evidence | None (`WHAT_IS_BLOCKED.txt` #4: "no contract-to-video join key") | Vinay doc 2 §1: one versioned evidence store; entity-resolution correction propagates to search filters | NOT MEASURED (not built) |
| 13 | Release-blocking quality gates | None blocking; A5/A8 owner-gated G3, not executed | Vinay doc 2: measurable accuracy with release-blocking quality gates | NOT MEASURED |

---

## 4. Adaptation plan — 5 things to adopt (mechanism, not code copying)

Adopt the mechanism; do not copy Nilesh's, Herschel's, or Srujan's code. Each item has a measurable acceptance test runnable locally against the local ZEE repo + the 80-query frozen set.

### 4.1 Adopt a filter-first query compiler with confidence-aware fallback

**Mechanism (Vinay doc 1 item A; doc 3 §4):** Instead of embedding the whole query and scanning every shot, compile the query into a structured plan with explicit categories: hard constraints (series/season/episode/exact character/exact dialogue/exclusions), confidence-aware predicates (emotion, gestures, actions, scene mood), temporal predicates (before/after/during/within N seconds), and a semantic remainder. A predicted label becomes a hard filter only when its precision/coverage are demonstrated; otherwise a second candidate path (semantic fallback) preserves recall. "unknown ≠ no": a missing label must not be treated as proof of absence.

**Acceptance test (runnable locally):** Build a local query compiler over the 80 frozen queries. ≥90% of label-filter-only queries (the 80/137 class, mapped to our set) must resolve through deterministic filters without semantic search. For 10 spot-checked emotion/action queries whose predicted label conflicts with the human-verified ground truth, the ground-truth shot must still appear (semantic fallback fired), i.e. zero hard-eliminations of verified hits.

### 4.2 Adopt evidence-backed shot records with a temporal knowledge graph

**Mechanism (Vinay impl plan §3, §14; doc 1 §D):** Every extracted label carries a time interval, supporting frame/audio references, confidence, and model version. Shots → scenes → characters → events form temporal graph edges (`character → RELATION → character → PARTICIPATED_IN → event → OCCURRED_IN → scene`). Character identity distinguishes actor vs character with recast validity ranges; ambiguous identities stay unresolved rather than forced.

**Acceptance test (runnable locally):** A verification script over 20 randomly chosen search results confirms: (i) 100% of returned timecodes fall within indexed shot boundaries (zero fabricated timecodes); (ii) every result exposes matched evidence + confidence + model version; (iii) zero results reference a shot/frame absent from the index. Build one graph edge set (character co-occurrence within a scene) and confirm it answers a cross-shot query (e.g. "scenes where X and Y appear together") that pure embedding search misses.

### 4.3 Adopt hybrid retrieval + reranker with emotion as a confidence-aware filter

**Mechanism (Vinay workshop query path; doc 1 items D/F; Theme B W4/W5 direction, but re-derived):** Per shot, multiple vectors (visual + caption + transcript). Retrieve in parallel: dense, BM25/lexical, and metadata-filtered; fuse with RRF; rerank top-100 with a cross-encoder/VLM. Emotion and character constraints checked against stored signals as confidence-aware filters. Query latency target p95 < 800 ms (Vinay workshop).

**Acceptance test (runnable locally):** End-to-end run of the local `run_tb_v13_eval.py`-equivalent against the 80 frozen queries on a local instance: end-to-end wall p95 < 800 ms; near-duplicate share in top-10 < 5% on the live display path (Theme B's V1.2 raw figure is 44.84%; V1.3 live is unmeasured — we measure ours); emotion queries return only calibrated labels with a printed per-label precision/recall report (no label used as a hard filter below its demonstrated precision).

### 4.4 Adopt a leakage-free gold evaluation with an unseen hard-negative holdout

**Mechanism (Vinay workshop exit criteria; NEXT_HYPOTHESIS.txt; Theme B eval harness, fixed):** Build a genuinely new holdout (n≥14, ≥7 dialogue-intent + ≥7 visual-intent cases) that does not overlap any query or label used in indexing or calibration. Episode-level train/validation/test splits (no near-duplicate frames across splits). Measure Shot-level Recall@10, nDCG@10, timestamp IoU ≥ 0.7, play-window containment, false-rejection rate, and unseen hard-negative no_match rate. Hash all inputs and record exit codes.

**Acceptance test (runnable locally):** Run the eval harness locally against the new holdout (exit code 0; input hashes recorded). Report Shot-level Recall@10 and temporal IoU ≥ 0.7 on ≥85% of top results; unseen hard negatives return `no_match` at a measured rate (Theme B's is 0/0 — unmeasured); confirm no holdout query appears in any index or calibration artifact (grep/hash check).

### 4.5 Adopt release-blocking quality gates + multilingual support

**Mechanism (Vinay doc 2; doc 3 §5; Theme B KNOWN_LIMITATIONS #5):** A deploy gate blocks release unless precision/recall targets are met on the gold set. Multilingual: non-Latin and Hinglish queries must not be blanket-refused; run multilingual ASR + per-utterance language + transliteration aliases (Theme B currently refuses 4/4 each).

**Acceptance test (runnable locally):** A gate script refuses a mock deploy unless Shot-level Recall@10 ≥ baseline + 20% relative and IoU ≥ 0.7 for 85% of top results. Four Hinglish + four non-Latin probe queries return results with measured recall > 0 (Theme B: 0/4 and 0/4).

---

## 5. What would make us beat them — falsifiable targets

Each target is falsifiable by running the local eval harness (exit code 0, hashes recorded). None is currently claimed for Theme B.

1. **Shot-level Recall@10 on unseen holdout ≥ their best + 20% relative.** They have 100% Video@1 but only clip-level on a sealed 3-clip index (n=108 verified); no shot-level Recall@10 on unseen media exists. Target: ≥90% Shot-level Recall@10 on our unseen holdout n≥14, reproduced by the local harness.
2. **Temporal IoU ≥ 0.7 for ≥85% of top results.** Their TS Hit@5 is 78.57% at a ±10 s tolerance — not an IoU boundary measurement. Target: ≥85% of top results with boundary IoU ≥ 0.7, measured on the gold set.
3. **Unseen hard-negative holdout measured, n≥14, with a reported no_match rate.** Theirs is declared (`cosmos_laundromat`) but negatives measured = 0/0. Target: run and report it.
4. **Near-duplicate share in top-10 < 5% on live display.** Their V1.2 raw is 44.84%; V1.3 live top-10 is NOT MEASURED. Target: < 5%, measured live.
5. **End-to-end p95 < 800 ms including the verifier band.** Their production public p95 is 687.4 ms but the verifier band p95 is 901.05 ms (exceeds target). Target: < 800 ms end-to-end with verifier invoked.
6. **Emotion agreement at/above inter-annotator agreement on a blind audit n≥30.** Theirs: 36.7% vs 23.3% baseline, macro-F1 0.4004 vs 0.3000, single-author self-attestation, 2 cross-split label overlaps. Target: agreement ≥ inter-annotator, blind, multi-author, hashes published.
7. **Multilingual recall > 0 on Hinglish and non-Latin probes.** Theirs: refused 4/4 each. Target: ≥1 relevant hit on each of 4 Hinglish + 4 non-Latin probes, measured.
8. **No fabricated timecode / zero unsupported shots.** Their index has documented VLM caption hallucinations (e.g. big_buck_bunny:000002 "bird", sintel:000059 "hospital bed") not re-audited for V1.3's 2 new clips. Target: 100% of returned timecodes within indexed shots; zero fabricated references, spot-checked 20 results.

Beat condition: all 8 targets pass on the local harness with recorded hashes AND are re-runnable by an independent agent (not the one that built the index). Until then, no retrieval-quality number is defensible to a client (registry commercial consequence).

---

## 6. What I could not verify

1. **Herschel/Harsala's product itself** — name, architecture, metrics, eval method, URL. Owner O-1252 (line 227) says it shows exact scenes/where, is 10-20% complete, and Vinay appreciated it; Vinay (O-1252 line 55) says it is "on company server". Inaccessible to this worker → **NOT VERIFIED**. No web search possible (OpenCode web search returned HTTP 402, payment required).
2. **Nilesh's pipeline accuracy numbers** — none exist ("havent calculated the exact parameters yet", chat 15 Dec 18:01) → **NOT MEASURED / no numbers**.
3. **"Herschel" == "Harsala" identity** — the task preamble states this mapping; O-1252 writes "hanshaloe". Treated as owner usage, not independently biometrically verified → treat as **not independently verified**.
4. **V1.3 server-run A5/A8, live near-dup top-10, live browser E2E on V1.3** — owner-gated (G3), not run → **NOT MEASURED** (locally runnable, not production-verified).
5. **Whether the sealed V5 method was ever valid** — marked NO-GO / sealed in `WHAT_IS_BLOCKED.txt` and `NEXT_HYPOTHESIS.txt`; correctly not rerun. Its failure is asserted by the repo, not independently re-tested by me → **NOT INDEPENDENTLY VERIFIED** (accepted as repo-stated).
6. **Any public/web presence of Herschel, Harsala, or Nilesh's product** — web search unavailable (HTTP 402) → **NOT VERIFIED externally**.

---

**Sources relied on (canon):**
- `00_SOURCE_VAULT/calls/20_2026-12-14_1252_nilesh/CALL_HYBRID.md` (§2, §3)
- `00_SOURCE_VAULT/calls/24_2026-12-17_1753_nilesh/CALL_HYBRID.md` (§2, §3)
- `00_SOURCE_VAULT/chats/2026-12-23_nilesh-1to1/CHAT_HYBRID.md` (§2)
- `00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-28_O-1252.txt` (lines 20-21, 25-27, 52-63, 102, 158, 191-196, 227)
- `01_portfolio/project_registry.yaml` (zee_theme_b entry, lines 188-217)
- `ZEE/handoff_nilesh_2026-12-17/theme_b/` (STATUS_FOR_NILESH.txt, WHAT_IS_BLOCKED.txt, health_response.json)
- `ZEE/outputs/l1b/tb_v1.3/` (KNOWN_LIMITATIONS.md, ACCEPTANCE_MATRIX.md, L0_B_TB-V1.3_STATUS_REPORT.md)
- `ZEE/outputs/l1b/tb_v1.3/eval/` (run_tb_v13_eval.py, tb_v1.3_frozen_query_set.json, tb_v1.3_judged_labels.json, corpus_dump_v13.json, metrics_v12_3clip_v13code.md, raw_v12_3clip_v13code.json, emotion_human_audit.json)
- `ZEE/video_finder/backend/` (hosting_api.py do_search, dialogue_priority.py, relevance_verifier.py)
- `ZEE/video_finder/NEXT_HYPOTHESIS.txt`
- `~/Downloads/` three Vinay docx (read-only; extracted text in /tmp, originals untouched)
