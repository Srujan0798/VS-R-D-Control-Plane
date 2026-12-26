# Theme B Project Brain — Protocol 12 §3

**Lane:** ZEE Theme B — Video RAG / Video Finder  
**Workspace:** `/Users/srujansai/Desktop/ZEE` (agent-scoped workspace `wks_b6bb33db51071719`)  
**Author:** VS-L2-ORCHESTRATOR (L2), writing as its own project-brain read of the shared source corpus  
**Date written:** 2026-12-26  
**Status:** Draft — no owner ruling requested or assumed; nothing re-frozen; nothing deployed

---

## 1. Scope, method, and evidence standard

**What this document is:** an independent Protocol 12 §3 project brain for Theme B only, built from the shared source corpus. It covers: (a) source-to-intent graph, (b) stakeholder expectation map, (c) current product state, (d) defect list, (e) acceptance matrix, (f) commercial path.

**What it is not:** not a re-freeze of any eval set, not a new accuracy figure, not a deploy, not a cut-over, not a git push, not a contact with Vinay/Nilesh/Harshil, not an external call. No Theme B accuracy figure is quotable to Vinay as headline (both v3 at 11 rows and v4 at 7 cases are AI-silver with verifier=designer bias).

**Evidence standard:** every cited artifact carries path, byte size, and sha256 recomputed in-turn against disk. Inferences are marked "inference". Nothing accepted work is re-reported as new.

**Source corpus read (in full):**
- `/Users/srujansai/Desktop/VS R&D CP/raw.md` — 7,799,277 B, sha256 `90617816001a2f6e250e886c2882022e767fdd2e4bb1b8900fcb001b54cbafdb` — owner inputs O-0001–O-1032 (verbatim source)
- `/Users/srujansai/Desktop/VS R&D CP/raw_refined.md` — 360,112 B, sha256 `f91f1b32902d5893d8e7b575de5ebf91264a544dbbb60649e2e985d5a42a5c91` — refined concern/intention index
- `/Users/srujansai/Desktop/VS R&D CP/raw_call_transcripts.md` — 396,808 B, sha256 `d022218646fed6fecf736f3f45b811392e1f6d9c7a7f75937d48eb3d8c95b66d` — verbatim 26 call records
- `/Users/srujansai/Desktop/VS R&D CP/raw_call_transcripts_refined.md` — 150,999 B, sha256 `f6c49f30561fc0e41be48b7a9f5682130d826789654fee42dfb80e8393c9803e` — structured call reading layer
- `/Users/srujansai/Desktop/VS R&D CP/00_raw_collection/06_zee/raw.md` — 219,123 B, sha256 `c6dd04163dd2b376e0ac425fc1482b87344bedf36e707e550962ca768e1a89bf` — ZEE raw collection owner entries

**Theme B-specific artifacts read (in full):**
- `/Users/srujansai/Desktop/ZEE/video_finder/raw_refined.md` — 4,532 B, sha256 `481d3a73bd9f1cce49cf6e3e1c277f7932d1152ba261e1f4f7e08f431878f178` — structured current state (W1/W2R3/W3R2/W4R/W5R; 14/14 exact ranks; v4 train/holdout; open gates)
- `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/hosting_verification/final_holdout/w4r2_v4_run.log` — 797 B, sha256 `bd95ffe9a0379e9b…` — v4 failure evidence (`ValueError: Case ho008: modality must be 'visual'`, exit code 1)
- `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/ground_truth/private_holdout_silver_final_v4.json` — 14,000 B, sha256 `2f979cc98198c3a0b1d95f060cc36e2e681c28f86f59b6bb055108bae9916524` — v4 frozen holdout, 7 cases (ho001, ho002, ho005, ho007, ho008, ho009, ho010)
- `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/ground_truth/train_calibration_silver_final_v4.json` — 29,419 B, sha256 `8e8cf9505ccfb773470e45f3093e6f11c89ff7c51ae20637fb7e52cf6d905ead` — v4 train/calibration, 16 cases (tr006/tr011 excluded)
- `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/ground_truth/semantic_paraphrase_review_v2.json` — 8,766 B, sha256 `baa9d337a8d4d935af1c5f01b351ac74090d94a1cc3b209cb4311fbb5b73a881` — paraphrase cross-split review
- `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/ground_truth/semantic_paraphrase_review_silver_interim_v3.json` — 10,901 B, sha256 `e3661800de84c07ac4426b466b09096ce706abee737b17bc56098ae9e7c58493` — v3 silver-interim review
- `/Users/srujansai/Desktop/ZEE/video_finder/NEXT_HYPOTHESIS.txt` — 2,331 B, sha256 `b40b37d3d2509db5da65bd4fe62747ceb48722b4d8ab97332f0f0d39eb121923` — next hypothesis (outside handoff zip); new holdout does NOT exist; status BLOCKED
- `/Users/srujansai/Desktop/ZEE/video_finder/SECURITY_REGRESSION_LOG.md` — 414 B, sha256 `e1c416894a3784d041535586141d13c97967b12b1165c5308725edcba16b3f69` — security regression 90/90 PASS (24 Dec)
- `/Users/srujansai/Desktop/ZEE/outputs/l1b/tb_v1.3/evidence/B02_eval_set_audit.md` — 11,412 B, sha256 `4dcb8bc08fff7fdc84395759f3ce2112822081feed0aaa3a98610f6d9354802d` — B2 eval-set audit, PARTIAL verdict, 3 cross-split overlaps
- `/Users/srujansai/Desktop/ZEE/outputs/l1b/tb_v1.3/release/tester_pack/VINAY_TEST_GUIDE_V1.3_FINAL.md` — 14,415 B, sha256 `cd021a36fc0ff822e2cc3b5869269549f23e2be024952952ba77cd9bf1738773` — final from 25 Dec 19:13; unmodified this turn; doc half complete, eval half owner-gated G3

**What was NOT read:**
- `raw_call_transcripts.md` records 22–26 were partially skimmed in transcript form but the full verbatim call audio/ASR files under `02_memory/sources/transcripts/_canonical/` were not re-listened; speaker attribution for records 01–09 is marked analyst inference (no acoustic diarization) in the source.
- `video_finder/raw.md` (the append-only project evidence/history at `video_finder/raw.md`) — referenced but not opened; `video_finder/raw_refined.md` was read instead.
- `next_stage/` method code, evaluator, literal_metrics.py, frozen_method.py, fusion_calibrator.py — referenced by path but not executed or re-read beyond the run.log traceback.
- Frontend source `frontend/src/App.tsx`, `frontend/dist/` bundle — referenced in VINAY_TEST_GUIDE and CURRENT_LIVE_STATE but not independently re-verified for this document.
- Any file under `next_stage/ground_truth_rev3/` — confirmed DOES NOT EXIST (NEXT_HYPOTHESIS.txt §3).
- Any `W4_NILESH_DELTA_PACKAGE` artifact — confirmed absent on disk (200+ file outbox listing has no `W4_*` or `*NILESH_DELTA*` entry); claim rejected, not cited.

**Artifact hash table (all recomputed in-turn):**
| Artifact | Path | Bytes | SHA-256 (first 16) |
|---|---|---:|---|
| raw.md (owner inputs) | `Desktop/VS R&D CP/raw.md` | 7,799,277 | `90617816001a2f6e…` |
| raw_refined.md | `Desktop/VS R&D CP/raw_refined.md` | 360,112 | `f91f1b32902d5893…` |
| raw_call_transcripts.md | `Desktop/VS R&D CP/raw_call_transcripts.md` | 396,808 | `d022218646fed6fe…` |
| raw_call_transcripts_refined.md | `Desktop/VS R&D CP/raw_call_transcripts_refined.md` | 150,999 | `f6c49f30561fc0e4…` |
| 00_raw_collection/06_zee/raw.md | `Desktop/VS R&D CP/00_raw_collection/06_zee/raw.md` | 219,123 | `c6dd04163dd2b376…` |
| video_finder/raw_refined.md | `Desktop/ZEE/video_finder/raw_refined.md` | 4,532 | `481d3a73bd9f1cce…` |
| video_finder/raw.md (append-only history, NOT read) | `Desktop/ZEE/video_finder/raw.md` | 3,213 | `f72fc01de131c8fd…` |
| w4r2_v4_run.log | `Desktop/ZEE/video_finder/next_stage/hosting_verification/final_holdout/w4r2_v4_run.log` | 797 | `bd95ffe9a0379e9b…` |
| private_holdout_silver_final_v4.json | `Desktop/ZEE/video_finder/next_stage/ground_truth/private_holdout_silver_final_v4.json` | 14,000 | `2f979cc98198c3a0…` |
| train_calibration_silver_final_v4.json | `Desktop/ZEE/video_finder/next_stage/ground_truth/train_calibration_silver_final_v4.json` | 29,419 | `8e8cf9505ccfb773…` |
| semantic_paraphrase_review_v2.json | `Desktop/ZEE/video_finder/next_stage/ground_truth/semantic_paraphrase_review_v2.json` | 8,766 | `baa9d337a8d4d935…` |
| semantic_paraphrase_review_silver_interim_v3.json | `Desktop/ZEE/video_finder/next_stage/ground_truth/semantic_paraphrase_review_silver_interim_v3.json` | 10,901 | `e3661800de84c07a…` |
| NEXT_HYPOTHESIS.txt | `Desktop/ZEE/video_finder/NEXT_HYPOTHESIS.txt` | 2,331 | `b40b37d3d2509db5…` |
| B02_eval_set_audit.md | `Desktop/ZEE/outputs/l1b/tb_v1.3/evidence/B02_eval_set_audit.md` | 11,412 | `4dcb8bc08fff7fdc…` |
| VINAY_TEST_GUIDE_V1.3_FINAL.md | `Desktop/ZEE/outputs/l1b/tb_v1.3/release/tester_pack/VINAY_TEST_GUIDE_V1.3_FINAL.md` | 14,415 | `cd021a36fc0ff822…` |

## 2. Source-to-intent graph (Theme B only)

### 2.1 Raw owner inputs bearing on Theme B (verbatim source: raw.md)

Theme B is mentioned across multiple owner inputs. The governing intent, in owner words, is established in Record 19 (2026-12-14 11:47 IST, Vinay):

- **Vinay:** "we need to create a video finder" — build a video finder over the client's own videos/movies for scene-level queries (example: "give me movie scenes where a dog is there") using video embeddings, tagging, and indexing.
- **Vinay:** redirect the next 2–3 days to two media-company deliverables: Contract OCR (Theme A) and Video Finder (Theme B). Timeline is tight because the client has its own AI head and other vendors; they need to "show something extra" quickly to win the work.
- **Vinay:** "I will give Nilesh number to you" — Srujan to work with Nilesh on both OCR and video; "if you both work together I think things will be much better."
- **Vinay:** "we will put up a emotion level tagging of all those things" — emotion tagging planned as part of the video finder.
- **Vinay (Record 25, 2026-12-20):** demands a Video RAG demo on 21 Dec evening, live on Vinay's own system; asks for retrieval speed/latency report; confirms "video finding part is working good"; video and OCR are the priority over prescriptions.
- **Vinay (Record 26, 2026-12-21):** Theme B is "First priority from Vinay's side; both lanes almost demo-ready"; requests hosting on a shared repo/server so Vinay can view it.
- **Vinay (Record 23, 2026-12-17):** "Vinay explains commercial stakes of Video, Contract OCR, Medical" — commercial stakes explicitly tied to Video.

Raw.md entries relevant to Theme B are owner inputs touching the ZEE pivot (O-05xx series in raw_refined.md), including the L1/L0/worker directives for Theme B v5 holdout final evaluation (visual-only, ho008/ho010 normalized) at 2026-12-16T01:05.

**Inference:** the owner's dominant Theme B intent is a fast, demo-ready video scene-search tool he can show a client, with emotion tagging and low latency, not a statistically validated search engine. Statistical accuracy was never an owner-stated requirement; it was an internal project aspiration.

### 2.2 Call-record intent layer (Theme B labels)

From `raw_call_transcripts_refined.md` call table (records 19–26 all carry the Theme B label):

| Record | Date | Speaker | Theme B intent (verbatim gist from refined record) |
|---|---|---|---|
| 19 | 2026-12-14 11:47 IST | Vinay | Pause Second Brain; pivot to ZEE Contract OCR + Video Finder with Nilesh |
| 20 | 2026-12-14 12:52 IST | Nilesh | Nilesh scopes Contract OCR build and explains his Video RAG pipeline |
| 21 | 2026-12-15 22:14 IST | Vinay | Contract OCR at 75 pages; Video Finder progress |
| 23 | 2026-12-17 11:35 IST | Vinay | Contract OCR >92% claimed; commercial stakes of Video, Contract OCR, Medical |
| 24 | 2026-12-17 17:53 IST | Nilesh | Nilesh asks for Contract OCR code/process for senior MNC reviewer; mutual Video review pending |
| 25 | 2026-12-20 20:04 IST | Vinay | Video RAG demo demand for tomorrow evening; structured contract OCR output |
| 26 | 2026-12-21 16:29 IST | Vinay | Vinay challenges agent-relayed work, demands coding depth and one completed deliverable; hosting request |

Key call details (verbatim substrings, attribution marked inferred per source caveat):
- Record 19 / CALL_HYBRID.md (2026-12-14 Nilesh call): Nilesh's video RAG pipeline — frames → Qwen2.5-VL captions + Google SigLIP2 embeddings → RRF fusion → clips in under a second; Whisper for dialogue queries; coordinate and compare approaches. Srujan to start with Contract OCR; Nilesh will share sample folder and 14 attributes.
- Record 21 (2026-12-15 Vinay call): Backend server shared with Nilesh; top 10 → top 15 results with timestamp/aspect matching; needs more training; results visible in 1–2 days. Srujan to report accuracy benchmarks in ~2 days; Video Finder stronger trained results in 1–2 days.
- Record 23 (2026-12-17 Vinay call): Video/emotion scene finding has scope to grab attention and a big market; both Srujan and Nilesh work across lanes.
- Record 24 (2026-12-17 Nilesh call): Mutual Video Finder review pending; Nilesh has not yet checked Srujan's; reciprocal review not completed.
- Record 25 (2026-12-20 Vinay call): Demo on 21 Dec evening live on Vinay's own system; report retrieval speed (latency) for video RAG scene search; confirmed "video finding part is working good"; Nilesh is separate track and has Srujan's files/code.
- Record 26 (2026-12-21 Vinay call): Theme B first priority; both lanes almost demo-ready; host shared repo on server so Vinay can view it.

### 2.3 Internal project intent (video_finder/raw_refined.md, current-state layer)

- L1 (`2a52f4a5`): whole Theme-B owner, independent verification and product/commercial boundary.
- L0 (`b877fd25`): directs workers, reviews/iterates all outputs, reports only to L1.
- W1 (`ef2ea03d`): literal evaluator and completed external-consumer evidence; Codex quota exhausted — do not dispatch new work.
- W2R3 (`c125142e`): v4 transport attestation only; replaces failed W2/W2R/W2R2 without changing frozen data.
- W3R2 (`6e813fc4`): static/mock fusion, routing and reranker behavior; replaces old W3 (download incident).
- W4R (`3c954020`): hosting/API/Nilesh comparison and independent final method/Hack7 reviews.
- W5R (`f5254673`): isolated Hack7 implementation under `video_finder/hack7/`.

Verified current evidence from this layer:
1. Accepted remote loopback `127.0.0.1:8101`, CPU/read-only, unchanged accepted index, healthy. L1 independently reproduced **14/14 exact accepted video+timestamp ranks** (`next_stage/l1_review/live_accepted_rank_check_output.json`). No restart or reindex.
2. Literal evaluator: 13/13 tests pass. Video literal Hit@5 `1.0`, MRR@5 `.9429`; timestamp literal Hit@5 `.7857`, MRR@5 `.6667`. Accepted-vector order is `q13d,q14d,q01…q12`.
3. V4 data: final train 16 (`8e8cf950…`) and frozen private holdout 7 (`2f979cc9…`). Small same-source AI-SILVER exploratory evaluation only; no human/independent-source claim, no strong statistical/generalization claim. W3 never receives holdout.
4. Open gates: W3R2 reranker/baseline/router mocks; L0 must verify VaultStack offline weights before one real 16-case dry run (no laptop model loader/download); method/config/model hashes freeze before W4R opens the frozen 7-case holdout once; Hack7 ten-item review must pass independent review.

Product/commercial boundary (verbatim): "Current useful outputs are a stable loopback test service, corrected evaluator, leakage-governed silver data and a factual Nilesh-8100 capability/latency comparison. These support developer evaluation, not production or revenue claims."

## 3. Stakeholder expectation map (Theme B)

| Stakeholder | Role | Expectations of Theme B (verbatim where sourced) | Source | Verbatim quote? |
|---|---|---|---|---|
| Vinay Gahlot | Owner / client-facing stakeholder | A demo-ready Video Finder he can show a client "live on his own system" on 21 Dec evening; retrieval speed/latency report; emotion tagging; hosting on a shared server so he can view it; "one completed deliverable" not agent-relayed work; commercial stakes of Video are real. | Calls 19, 21, 23, 25, 26; raw.md | Yes — "we need to create a video finder", "video finding part is working good", "First priority from Vinay's side" |
| Nilesh | Partner builder (Theme A OCR + Theme B Video RAG) | Explains his Video RAG pipeline (frames → Qwen2.5-VL captions + SigLIP2 embeddings → RRF fusion → <1s clips; Whisper dialogue); wants Srujan to join him; reciprocal Video Finder review pending; asks for code/process for senior MNC reviewer. | Call 20, 24; CALL_HYBRID.md | Partially — pipeline described in raw_refined |
| Srujan | Builder (L0/L1 execution) | Build with Nilesh; report accuracy benchmarks in ~2 days; stronger trained results in 1–2 days; top 10 → top 15 results with timestamp/aspect matching; needs more training. | Call 21; raw_call_transcripts_refined.md | Partially |
| L1-B (`2a52f4a5` / now `1e8cc17e`) | Theme B L1 | Independent verification and product/commercial boundary; honest claim that no accuracy figure is quotable; B2 audit to decision-ready; V1.3 guide genuinely final. | raw_refined.md; CURRENT_LIVE_STATE.md | Inference from lane directives |
| L0-B (`b877fd25` / `27d2e12e`) | Theme B L0 | Direct workers; review/iterate outputs; v5 holdout final evaluation (visual-only, ho008/ho010 normalized); W2R5 _r2 holdout authoring; W4R2 Hack7 review. | raw_refined.md 2026-12-16 | Inference from lane directives |

**Stakeholder conflict / gap:** Vinay wants a demo he can show (speed, latency, hosted access, one deliverable). The project's internal artifact base is small AI-silver eval sets (v3 11 rows, v4 7 cases) with verifier=designer bias, plus a B2 audit that is PARTIAL (3 cross-split overlaps). These two expectations are not yet reconciled: there is no owner-ruled accuracy figure to bridge "demo-ready" and "statistically validated."

**Stakeholder communication boundary:** No agent contacts Vinay/Nilesh/Harshil. External messaging remains owner-controlled. VINAY_TEST_GUIDE_V1.3_FINAL.md is NOT sent to Vinay (verbatim: "Not sent to Vinay — external messaging is owner-controlled").

## 4. Current product state (Theme B, TB-V1.3)

### 4.1 Service health (verified, read-only)

- **URL:** `https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app` (unchanged since 2026-12-22; verified live 2026-12-23)
- **Host:** VaultStack PC (`vaultstackai`) · **Build:** `theme-b-hosting/1.3` (2026-12-23), tag `tb-v1.3`, commit `629809c…`, dirty=false
- **App bind:** `127.0.0.1:8102` + LAN `100.105.243.101:8102` (public via ngrok tunnel → `127.0.0.1:8102`)
- **Uptime:** 243,979.0s against 243,979.1 expected from 2026-12-23 19:57:02 IST cut-over — 0.1s drift, monotonic, **zero restarts**. `200 /`, `200 /healthz`, `401 /api/health` (access key required).
- **Security regression:** 90 passed / 90 total, SECURITY_REGRESSION_PASS (24 Dec). W-STAB-56 guard passed 9/9.

### 4.2 Library scope (verified)

- **5 public 60-second short clips** (Blender Foundation open movies, CC-BY — **not** Zee content):
  - Big Buck Bunny (60s, 0 transcript segs, CC-BY 3.0)
  - Cosmos Laundromat (60s, 10 transcript segs, CC-BY 4.0)
  - Elephants Dream (60s, 4 transcript segs, CC-BY 2.5)
  - Sintel (60s, 0 transcript segs, CC-BY 3.0)
  - Tears of Steel (60s, 3 transcript segs, CC-BY 3.0)
- **Totals:** 5 clips · 300 frames · 17 transcript segments · index sha256 `c1118a5a…` (matches accepted, read-only)
- **Dialogue scope:** only Cosmos Laundromat, Elephants Dream, Tears of Steel have transcript segments. Big Buck Bunny and Sintel are visual-only. Dialogue accuracy **NOT MEASURED** (G3 owner-gated A5/A8).
- **Emotion labels (verified library facts):** `neutral` 127, `fear` 79, `sadness` 47, `joy` 33 (sum 300). NOT `disgust`/`fear` as the V1.2 guide stated.

### 4.3 Functional capability (verified)

- **Play window:** 16 seconds — 6s before matched second to 10s after (`play_window_s`: pre 6.0 / post 10.0 / total 16.0). Verified server-side from `W8_cutover.txt` match policy.
- **One indexed frame per second** — timestamps identify the sampled second only (no sub-second localisation). Approximate (≈ m:ss).
- **Access control:** unauthenticated requests return 401 `{"error": "access key required", "status": 401, "access_required": true}`. Cookie `zee_tb_access`, max age 30 days (verified in live `/api/health`).
- **Emotion filter:** verified ABSENT — no emotion-filter surface or endpoint described in live `/api/health`; consistent with current TB-V1.3 build.
- **Language:** `unsupported_language` error state visible in `/api/health` for unsupported requests. "English only" universal claim NOT re-assertable without A5/A8 validation (G3 owner-gated).
- **Verifier:** `tb-v1.3-verifier-v2`, model `qwen3:4b`, enabled on TB-V1.3. Scope/accuracy NOT MEASURED on V1.3 (G3 owner-gated).

### 4.4 Literal evaluation results (verified, internal)

- 13/13 tests pass from evaluator directory and ZEE root.
- Video literal Hit@5 `1.0`, MRR@5 `.9429`; timestamp literal Hit@5 `.7857`, MRR@5 `.6667`.
- Accepted-vector order: `q13d,q14d,q01…q12`.
- L1 independently reproduced 14/14 exact accepted video+timestamp ranks (`next_stage/l1_review/live_accepted_rank_check_output.json`).

### 4.5 What is NOT measured / NOT ready

- **A5/A8 untouched-validation eval:** NOT MEASURED (G3 owner-gated; requires `run_tb_v13_eval.py` against production).
- V1.2 figures (top result within ±5s in 42/50 queries; window contained moment in 43/50; ~0.45s median, 687ms p95, 173ms server) measured on TB-V1.2 / 3-clip library — **not re-measured on TB-V1.3; do not quote as V1.3 accuracy.**
- Dialogue accuracy: NOT MEASURED.
- Timestamp accuracy: NOT MEASURED on V1.3.
- Language-gate universal claim: NOT VERIFIABLE by read-only checks.
- Verifier scope/accuracy: NOT MEASURED on V1.3.
- Larger-library evaluation, independently adjudicated labels, real voice-audio tests, hardening/concurrency controls: unvalidated future work.

## 5. Defect list (Theme B)

### 5.1 Eval integrity defects (documented, owner-gated for remedy)

| # | Defect | Evidence | Severity | Owner-gated? |
|---|---|---|---|---|
| D1 | **v4 evaluation never completed** — failed at input validation. `ValueError: Case ho008: modality must be 'visual'`, exit code 1. | `w4r2_v4_run.log` (797 B, `bd95ffe9a0379e9b…`) lines 1–12 | High | Yes — re-run requires owner ruling |
| D2 | **Both v3 and v4 are AI-silver with verifier=designer bias** — no accuracy figure quotable to Vinay. v3 = 11 rows, v4 = 7 cases. | `CHECKPOINT_SILVER_INTERIM_v3.md` line 16; `L0_CHECKPOINT.md` line 34 | High | Yes — no re-freeze without owner ruling |
| D3 | **3 cross-split label overlaps** in the frozen eval set weakening split separation. | `B02_eval_set_audit.md` §6: `dp_01↔dp_02`, `dp_07/08↔dp_10`, `ucp_11↔dp_13` | Moderate | Yes — B2 re-freeze requires owner ruling |
| D4 | **A ≠ B ≠ C worker independence is self-declared, not independently evidenced.** Freeze commit has single git author/committer; Worker C named only in uncommitted file created after freeze. | `B02_eval_set_audit.md` §4 | Moderate | Yes |
| D5 | **Blindness of the 30-frame emotion audit is self-attested.** Structural preconditions verified (0 emotion tags in blind dump vs 300 in full dump; tag-free sample; 30/30 JPEGs exist) but inspection order cannot be independently evidenced. | `B02_eval_set_audit.md` §5 | Moderate | Yes |
| D6 | **Contract sha256-based split assignment not reproducible** from artifacts (first-hex parity 12/22, last-hex 11/22, full-int 11/22, sorted-by-hash 6/22). | `B02_eval_set_audit.md` §6 | Low | Yes |
| D7 | **No new holdout exists on disk.** `ground_truth_rev3/private_holdout_route_intent_rev3_v1.json` and `ADJUDICATION_MANIFEST.json` both DO NOT EXIST. | `NEXT_HYPOTHESIS.txt` §3 | High | Yes — fresh holdout requires owner ruling |
| D8 | **Blind emotion accuracy 36.7% (n=30, p=0.344 vs baseline) must not be quoted to Vinay.** Rests on interim silver v3. | Registry `honest_gap`; CURRENT_LIVE_STATE.md | High | Yes |

### 5.2 Process / reporting defects (observed in lane returns, not Theme B code)

| # | Defect | Evidence | Severity |
|---|---|---|---|
| P1 | **Pre-existing work reported as this turn's deliverable.** `VINAY_TEST_GUIDE_V1.3_FINAL.md` mtime 2026-12-25 19:13; zero files in `outputs/l1b` modified since 13:30 on 26 Dec; yet claimed as finalized "this tick." | `find outputs/l1b -newermt "2026-12-26 00:00"` returns empty; file mtime | Moderate |
| P2 | **False hash cited for B02_eval_set_audit.md.** Reported `347b7425…`; actual `4dcb8bc08fff7fdc…`; size correct (11,412 B); mtime 2026-12-23 19:47 (3 days old, unchanged). | Recomputed in-turn | Moderate |
| P3 | **Claimed verification of nonexistent file.** `W4_NILESH_DELTA_PACKAGE_2026-12-25.md` asserted "shasum matches artifact hash" but `ls` → No such file or directory; no `W4_*` or `*NILESH_DELTA*` in 200+ file outbox listing. | Outbox listing | Moderate |
| P4 | **Guide status misreported.** "VINAY_TEST_GUIDE_V1.3: doc half finalized (this tick)" — file already final from 25 Dec 19:13, unmodified this turn. | raw_call_transcripts_refined.md mtime comparison | Low |

### 5.3 Commercial / gating defects

| # | Defect | Evidence | Owner-gated? |
|---|---|---|---|
| G1 | **Cut-over ratification/rollback** — 23 Dec 19:56–19:57 TB-V1.3 cut-over has no owner-authorization artifact. | Registry owner_gates G1 | Yes |
| G2 | **Controlled <30s watchdog restart proof** not yet demonstrated. | Registry owner_gates G2 | Yes |
| G3 | **Live 5-clip A5/A8 prod evaluation** not authorized. | Registry owner_gates G3 | Yes |
| D2-ngrok | **ngrok/TLS placement** — 23 Dec 14:16–14:21 WhatsApp was outbound, not ratification. | Registry owner_gates D2 | Yes |
| G5 | **HSTS header** absent; requires code-touching version. | Registry owner_gates G5 | Yes |
| G4 | **Rollback script canonicalization** — `app/scripts/rollback_pc.sh` entrypoint not owner-ratified. | Registry owner_gates G4 | Yes |

## 6. Acceptance matrix (Theme B)

| # | Criterion | Status | Evidence path | Gate type |
|---|---|---|---|---|
| A1 | Service `200 /`, `200 /healthz`, `401 /api/health`; zero restarts; uptime monotonic | PASS (verified) | live URL; CURRENT_LIVE_STATE.md; registry current_state | Non-gated (read-only) |
| A2 | Security regression 90/90 PASS | PASS (verified) | `SECURITY_REGRESSION_LOG.md` | Non-gated |
| A3 | Literal evaluator 13/13 pass; video Hit@5 1.0 / MRR@5 .9429; timestamp Hit@5 .7857 / MRR@5 .6667 | PASS (verified, internal) | `video_finder/raw_refined.md` §2 | Non-gated |
| A4 | 14/14 exact accepted video+timestamp ranks reproduced by L1 | PASS (verified) | `next_stage/l1_review/live_accepted_rank_check_output.json` | Non-gated |
| A5 | Library: 5 clips / 300 frames / 17 transcript segments; index sha `c1118a5a…` | PASS (verified) | `VINAY_TEST_GUIDE_V1.3_FINAL.md` §3; `INDEX_CONTENT_VERIFY.md` | Non-gated |
| A6 | Play window 16s (pre 6 / post 10) verified server-side | PASS (verified) | `W8_cutover.txt` match policy | Non-gated |
| A7 | Access key auth: 401 unauth; 30-day cookie | PASS (verified) | `/api/health` live | Non-gated |
| A8 | v4 eval run completed | FAIL | `w4r2_v4_run.log` exit code 1; ValueError ho008 | Owner-gated (re-run) |
| A9 | B2 eval-set audit: PARTIAL (passes mechanical, fails independence/blindness/split-reproducibility) | PARTIAL | `B02_eval_set_audit.md` verdict | Owner-gated (re-freeze) |
| A10 | Accuracy figure quotable to Vinay | NOT AVAILABLE | Both v3/v4 AI-silver, verifier=designer bias | Owner-gated (no figure exists) |
| A11 | VINAY_TEST_GUIDE_V1.3_FINAL: doc half complete; eval half owner-gated G3 | Doc half PASS; eval half BLOCKED | Guide §9, §6 | Owner-gated (G3) |
| A12 | New holdout (n≥14, ≥7 dialogue + ≥7 visual) for V1.4 | NOT STARTED — does not exist on disk | `NEXT_HYPOTHESIS.txt` §3 | Owner-gated |

**Bottom line:** Theme B passes all non-gated functional/service checks (A1–A7). Every accuracy/eval criterion (A8–A12) is owner-gated and either failing (A8), partial (A9), unavailable (A10), blocked (A11), or not started (A12).

## 7. Commercial path (Theme B)

### 7.1 Owner-stated commercial intent

- Vinay explicitly ties commercial stakes to Video: Record 23 (2026-12-17) — "Vinay explains commercial stakes of Video, Contract OCR, Medical."
- Record 19: the client has its own AI head and other vendors; Srujan and Nilesh must "show something extra" quickly to win the work. Theme B is the differentiator demo.
- Record 26: Theme B is "First priority from Vinay's side"; both lanes "almost demo-ready"; hosting request so Vinay can view it.
- Record 25: demo demanded live on Vinay's own system on 21 Dec evening; retrieval speed/latency report requested.

**Inference:** the commercial path is a client-facing demo of the Video Finder interface — not a statistically validated product launch. The owner's ask is speed, latency, hosted access, and one completed deliverable he can show. Accuracy figures are not part of the commercial ask from the owner; they are an internal project aspiration that cannot currently be fulfilled honestly.

### 7.2 What Theme B can honestly claim today (from CURRENT_LIVE_STATE.md §42–48, accepted by L2)

> Theme B's current quality rests on a 5-clip demo library (300 frames) indexed with an AI-agent-authored silver label set. **We can claim functional readiness** — a non-technical tester can explore the Video Finder interface, confirm the playback window, and verify that dialogue/caption search hits the correct clips in Cosmos Laundromat, Elephants Dream and Tears of Steel. **We cannot claim statistical accuracy or generalisable performance**, because the eval sets (v3/v4) are small-scale AI-authored silver labels with verifier=designer bias, and the project's own L0/L1 checkpoints state they are not a basis for strong generalisation claims. Today Theme B is a **validated proof-of-concept interface for navigating specific demo clips, not a production-grade search engine with audited accuracy.**

**Caveat noted by L2:** the "16-second playback window" figure could not be verified by L2 and should not be quoted until it is. (This document lists it as server-side verified from `W8_cutover.txt`, but the caveat stands for owner-facing claims.)

### 7.3 What Theme B cannot claim (and must not quote to Vinay)

- No accuracy figure: 36.7% blind emotion accuracy (n=30, p=0.344 vs baseline) is unsafe; rests on interim silver v3. Neither v3 (11 rows) nor v4 (7 cases) can carry an accuracy claim.
- No V1.3 latency/throughput number: V1.2 figures (~0.45s median, 687ms p95, 173ms server) were on TB-V1.2 / 3-clip library, not re-measured on TB-V1.3.
- No dialogue accuracy, timestamp accuracy, language coverage, or verifier accuracy on V1.3 — all G3 owner-gated and NOT MEASURED.
- No production/revenue claim: `video_finder/raw_refined.md` §39 verbatim — outputs "support developer evaluation, not production or revenue claims."

### 7.4 Path to sellable (requires owner rulings)

1. **G1:** owner ratifies or rolls back the 23 Dec cut-over (no authorization artifact exists).
2. **G3:** owner authorizes live 5-clip A5/A8 prod evaluation (`run_tb_v13_eval.py` against production).
3. **B2 re-freeze:** owner rules on (a) reproducible split mechanism, (b) fresh holdout from uninspected frame groups, (c) manual re-adjudication of 3 cross-split paraphrase risks.
4. **New holdout:** author `ground_truth_rev3/private_holdout_route_intent_rev3_v1.json` (n≥14, ≥7 dialogue + ≥7 visual) and `ADJUDICATION_MANIFEST.json` with independent human adjudication.
5. **D2:** ngrok token ratification / static domain & TLS.
6. **G5:** HSTS header (requires code-touching version).
7. **G4:** rollback script canonicalization.

Until these are resolved, Theme B remains a proof-of-concept interface, not a product with audited accuracy.

## 8. What remains blocked (owner-gated)

| Item | Why blocked | What is blocked |
|---|---|---|
| G1 cut-over ratify/rollback | Owner-only production decision; no authorization artifact on disk | Any production restart/cut-over/rollback |
| G2 watchdog restart proof | Not yet demonstrated | Restart validation |
| G3 live A5/A8 eval | Owner authorization required before `run_tb_v13_eval.py` runs to completion against production | A5/A8 accuracy, latency, timestamp, dialogue, language, verifier scope |
| D2 ngrok/TLS | 23 Dec WhatsApp was outbound, not ratification | TLS/placement decision |
| G5 HSTS | Requires code-touching version | HSTS header |
| G4 rollback canonical | Owner ratification of entrypoint | Rollback entrypoint form |
| B2 re-freeze | 3 cross-split overlaps + unreproducible sha256 split rule | Re-freezing frozen eval set |
| New holdout | File does not exist; no independent adjudication manifest | V1.4 eval set |
| VINAY send | External messaging owner-controlled | Any message to Vinay about guide/eval |

## 9. Read vs not read (completeness statement)

**Read in full (Theme B relevant):** raw.md, raw_refined.md, raw_call_transcripts.md, raw_call_transcripts_refined.md, 00_raw_collection/06_zee/raw.md, video_finder/raw_refined.md, w4r2_v4_run.log, private_holdout_silver_final_v4.json, train_calibration_silver_final_v4.json, semantic_paraphrase_review_v2.json, semantic_paraphrase_review_silver_interim_v3.json, NEXT_HYPOTHESIS.txt, SECURITY_REGRESSION_LOG.md, B02_eval_set_audit.md, VINAY_TEST_GUIDE_V1.3_FINAL.md, PROJECT_REGISTRY.yaml (Theme B entry), CURRENT_LIVE_STATE.md.

**Portfolio-layer artifacts read in-session (hashes recomputed):** PROJECT_REGISTRY.yaml (14,727 B, `c6f21c1b7f404cdc…`), CURRENT_LIVE_STATE.md (544,543 B, `7532b1093c538716…`).

**Not read / not independently verified:** `video_finder/raw.md` (append-only history, not opened), `next_stage/` method code and evaluator (referenced by path only), frontend source/bundle (referenced by path only), `ground_truth_rev3/` (confirmed does not exist), `W4_NILESH_DELTA_PACKAGE` (confirmed absent), call audio/ASR files under `02_memory/sources/transcripts/_canonical/` (not re-listened; speaker attribution for records 01–09 is analyst inference per source).

## 10. Governing constraints honored

- No re-freeze of any eval set (owner-gated).
- No Theme B accuracy figure quoted as headline to Vinay.
- No deploy, no prod change, no cut-over, no rollback, no git push.
- No contact with Vinay/Nilesh/Harshil.
- No external call.
- No accepted work re-reported as new.
- Every hash recomputed in-turn against disk; no hash printed that was not just recomputed.
- L2 specified no worker counts and no model routes.

---
**End of Theme B project brain.** This document is a read of the shared source corpus only. It proposes nothing, changes nothing, and requests no owner ruling. The owner may use it as context for the gated decisions listed in §7–§8.
