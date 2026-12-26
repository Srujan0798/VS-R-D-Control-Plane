# TB-V1.3 — THEME B (VIDEO FINDER) VERSION CONTRACT — "Dialogue, Verification, Emotion & Library Growth"

**Contract ID:** `L1B-L0B-TB-V1.3-2026-12-23` · **Version line:** Theme B = `TB-V1.3` (app version string `theme-b-hosting/1.3 (2026-12-23)`, git tag `tb-v1.3`)
**From:** L1-B, Theme B product owner (control plane) · **To:** L0-B, Theme B execution lead
**Written:** 2026-12-23 IST (immediately following L1-B independent review of TB-V1.2: `04_dispatch/central/theme_b_L1/TB-V1.2-L1-REVIEW.md`).
**Governing docs (win over this file if they conflict — say so in your report):** `00_governance/CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/{GOVERNING_FINAL_OPERATING_CONTRACT.md, L1_L0_WORKER_EXECUTION_AND_COMMUNICATION.md, THEME_B_VIDEO_RAG_COMPLETE_PRODUCT_CONTRACT.md}` and `04_dispatch/central/L1_STANDING_ORDER_UNIFIED_2026-12-22.md`.
**Requirement & scope basis:** `04_dispatch/central/theme_b_L1/TB_SOURCE_AND_REQUIREMENTS_LEDGER.md` (R-B01, R-B02, R-B03, R-B04, R-B05, R-B06, R-B07, R-B21, R-B22) + `TB_V1.3_SCOPE_FREEZE.md` + TB-V1.2 recorded gaps (`A5`, `A8`, `P1.d`, `D5`).

---

## 0. Read first

1. This whole file.
2. `04_dispatch/central/theme_b_L1/TB-V1.2-L1-REVIEW.md` — why A5 & A8 carried into V1.3 and what stays preserved from V1.2.
3. `/Users/srujansai/Desktop/ZEE/video_finder/NEXT_HYPOTHESIS.txt` — remains BLOCKED (do not run retired V4/V5 research holdouts).

---

## 1. Outcome — what must be true when you report

The live, laptop-independent VaultStack PC product advances from a 3-clip visual demo to a **growing, dialogue-capable, verified, emotion-first video library** — without breaking Vinay's active public URL (`https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app`) or regressing TB-V1.2's visual retrieval:

1. **Spoken-dialogue queries return the exact clip & moment at #1** (closing R-B06 and TB-V1.2 gate **A8**: ≥ 90% play-window containment across ALL validation positives including dialogue).
2. **Domain-adjacent absent-scene negatives are rejected honestly** via a local zero-cost borderline verifier without adding latency to high-confidence positives (closing TB-V1.2 gate **A5**: ≥ 90% `no_match` on untouched validation negatives at **0** false rejections).
3. **Adjacent 1-second duplicate frames collapse cleanly** into one card per shot window with `"+N more seconds"` (0% displayed near-dups in top-10, underlying ranking unchanged, raw & collapsed Recall@K reported).
4. **Emotion-first UX** presents live per-emotion filter chips with counts from `/api/config`, emotion example queries, and an honest human-agreement audit of emotion tags (serving Vinay's 17 Dec mental model R-B22: "it will find the video emotion").
5. **Working add-video ingestion path + library UI** indexes new public CC-BY videos end-to-end on the VaultStack PC into a **new versioned SQLite index** (keeping sealed `d6b0aa45…` untouched as rollback) and proves **index-time generalisation on ≥ 1 held-out unseen CC-BY clip** (closing deferral D5 and serving R-B01/R-B02/R-B07).

**One sentence:** close TB-V1.2's two quality gaps (dialogue & borderline verification), de-duplicate results, elevate emotion UX, and add a real video-ingestion path with unseen-media generalisation — deployed cleanly on `vaultstackai` with zero URL rotation.

---

## 2. Verified Starting State (L1-B checked 23 Dec 00:52 IST)

- **Git baseline for TB-V1.3:** `/Users/srujansai/Desktop/ZEE/video_finder`, tag `tb-v1.2` (`06523f1`), clean tree, `.git` = 2.2 MB.
- **Live TB-V1.2 production on `vaultstackai`:**
  - `current -> /home/srujan/zee-video-finder/app/releases/tb-v1.2`
  - `zee-video-finder.service` (PID `1504564`, `127.0.0.1:8102` + `100.105.243.101:8102`) — active
  - `zee-video-finder-ngrok.service` (PID `1504895`, 1 tunnel → `127.0.0.1:8102`) — active; URL `https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app`
  - `Linger=yes`, cron watchdog active; rollback release `releases/sealed-bcb21a57/` + accepted 3-clip index `d6b0aa45…` untouched.
- **Verified PC resources for V1.3 (zero model downloads required):**
  - Disk: `178 GB` free on `/` (`84%` used).
  - GPU: `NVIDIA GeForce RTX 5090 Laptop GPU` (`24463 MiB` total / `18075 MiB` free) — keep **serving** CPU-only as before; Ollama / offline ingestion may use the existing Ollama daemon (check GPU load first, never disturb other users' jobs).
  - Ollama models already pulled: `qwen2.5vl:7b` (6.0 GB), `qwen2.5:1.5b` (986 MB), `qwen3:4b` (2.5 GB), `qwen3:8b` (5.2 GB), `bge-m3` (1.2 GB), `llama3.2` (2.0 GB).
  - HF Hub already cached: `all-MiniLM-L6-v2`, `ViT-B-16-SigLIP2`, `j-hartmann/emotion-english-distilroberta-base`, `Qwen/Qwen3-VL-4B-Instruct`, `Qwen/Qwen3.5-0.8B`.
  - Whisper already cached: `~/.cache/whisper/small.pt` (483 MB); venv `/home/srujan/zee-video-venv` has `whisper`, `sentence_transformers`, `open_clip`, `transformers`, `torch`, `cv2`.

---

## 3. Scope

Priorities: **P0** = required for acceptance. **P1** = do if P0 is safe; never hide a miss.

### W1 — Version integrity & rollback preservation (P0, first)
- Create branch `tb-v1.3` from tag `tb-v1.2` (`06523f1`) in `/Users/srujansai/Desktop/ZEE/video_finder` only. Never touch `tb-v1.2` tag, `main`, `contract_ocr/`, or `outputs/l1b/tb_v1.2/`.
- Finish with a clean tree and tag `tb-v1.3`. No remote, no push.
- Preserve `releases/tb-v1.2/` and `releases/sealed-bcb21a57/` + index `d6b0aa45…` intact on `vaultstackai` as rollback targets.

### W2 — Add-video ingestion pipeline & library growth (P0)
- Implement modular ingestion pipeline (`backend/ingest.py`) extending Nilesh's 3-stream pipeline (R-B04 — do not reinvent):
  - Input: local MP4 upload (`POST /api/videos/ingest`, authenticated by access key, safe filename/extension/mime check, max size 100 MB, max duration 300 s) OR staged CLI/watched-folder ingest (`python3 backend/ingest.py --video <path> --video-id <id> --title <title> --db <new_db>`).
  - Steps: validate MP4 with `ffprobe`/`cv2` → extract 1 fps JPEGs → caption via local Ollama `qwen2.5vl:7b` (with retry & per-frame logging) → compute `ViT-B-16-SigLIP2/webli` visual embeddings + `all-MiniLM-L6-v2` caption embeddings → run local `whisper` (`small.pt`) speech transcription (writing real spoken segments into `transcripts`) → compute emotion tags (per W6 decision) → write atomically into a **new versioned SQLite index** (never mutate `d6b0aa45…`), compute its sha256, and expose hot-reload/activation without losing rollback!
  - Background job API (`GET /api/jobs/<job_id>`, `GET /api/library`) with explicit statuses (`queued | running | completed | failed`), step progress, elapsed time, and honest error messages (e.g., invalid video, zero frames, caption timeout).
- **Library expansion (public CC-BY media ONLY — zero Zee proprietary media, zero personal/medical data):**
  - Source **≥ 2 genuinely new 60-second public CC-BY open-movie clips** (e.g., Blender Foundation CC-BY clips such as `elephants_dream` and `cosmos_laundromat` or `spring` or `caminandes` — **pick clips that include spoken English dialogue** so Whisper indexes new dialogue rows too!). If downloading a public CC-BY clip from Blender/Wikimedia/Archive.org, record source URL, license (CC-BY), clip trim range, and MP4 sha256 in `release/MEDIA_PROVENANCE.json`.
  - Keep **at least 1 newly ingested clip strictly held out from any rule/threshold tuning** (index-time unseen-media generalisation, closing deferral D5!).
  - Build the new V1.3 accepted index (`video_index_v1.3.sqlite3`, ≥ 5 clips / ≥ 300 frames / expanded transcripts) with its own pinned sha256, while `video_index.sqlite3` (`d6b0aa45…`) remains read-only for `tb-v1.2` rollback.
  - Measure and report **indexing economics**: wall seconds per minute of video, per-stage breakdown (frames, captions, SigLIP2, Whisper, emotions), disk MB per minute of video, and direct comparison to Nilesh's benchmark ("10 videos in 5–10 min").

### W3 — Independent TB-V1.3 evaluation set & emotion audit (P0, before tuning W4/W5/W6)
- **Strict independence (A ≠ B ≠ C):** name all workers/subagent IDs in the report. Nobody may inspect retrieval output while authoring queries or judging labels. Never read `next_stage/ground_truth*`.
- **Two evaluation suites (both run and reported):**
  1. **TB-V1.2 Regression Suite (read-only):** exact frozen TB-V1.2 set (`5702beee…`, n=108) + labels (`aa1a5e77…`) — proves zero regression on non-dialogue visual retrieval AND directly measures closure of TB-V1.2 `A5` & `A8`!
  2. **TB-V1.3 Fresh Frozen Suite (`outputs/l1b/tb_v1.3/eval/tb_v1.3_frozen_query_set.json` + `.sha256`, `tb_v1.3_judged_labels.json` + `.sha256`, `LABELLING_RULE.md`):**
     - `unseen_clip_positive` ≥ 12 (visual + dialogue queries over the held-out newly ingested CC-BY clip that was NEVER used for tuning!)
     - `unseen_clip_hard_negative` ≥ 8 (plausible absent scenes tailored to the unseen clip's style)
     - `dialogue_positive` ≥ 12 (exact quotes + paraphrases across both original `tears_of_steel` and newly ingested clips' Whisper transcripts)
     - `hard_negative_absent` ≥ 16 + `nonsense` ≥ 6 (fresh domain-adjacent absent scenes across the expanded library, split alternating by `sha256(query_id)` into calibration/validation — **never retune on validation**!)
     - `emotion_query` ≥ 8 (queries combining scene + emotion filter or explicit emotion wording)
     - `unsupported_request` ≥ 6 + `malformed` ≥ 4
  - **Blind Emotion Audit (`eval/emotion_human_audit.json` + `.sha256`):** Worker B inspects **≥ 30 sampled frames** (actual JPEGs across the library, balanced across clips) and assigns a ground-truth emotion label (`joy | fear | anger | sadness | surprise | disgust | neutral`) **before seeing any automated emotion tag**. Freeze hash before comparing baseline `distilroberta` vs any W6 candidate!

### W4 — Dialogue-first retrieval rule (P0, closes TB-V1.2 A8 & R-B06)
- Implement `backend/dialogue_priority.py` as an additive product-level rule on top of `LiveRanker`:
  - **Sealed W2/F3/W3 modules & accepted weights stay byte-identical** (verify in `/api/health`!).
  - When a query expresses spoken-dialogue intent (e.g., quotes, `"says"`, `"dialogue"`, `"spoken"`, `"voice"`, `"line"`, `"talks about"`, `"remarks"`, `"thanking"`, etc.) **OR** when `max_transcript` raw cosine exceeds a calibrated high-confidence dialogue threshold (tuned ONLY on calibration split) while frame text/visual cosine does not strongly dominate, promote matching transcript hit(s) above scene frames with `match_basis: "transcript_dialogue_priority"` and ASR segment `[start, end]` play window.
  - Also evaluate whether a small query-time lexical/exact-phrase boost on transcript rows (purely within `dialogue_priority.py`, without modifying W3 weights) helps exact-quote queries — record ablation per Governing Contract §G!
  - **Hard constraints:**
    - Non-dialogue visual/scene/emotion/boundary ranking on TB-V1.2 3-clip corpus: **≥ 95% identical top-1** and **100% (42/42) non-dialogue play-window containment preserved** (zero degradation!).
    - TB-V1.2 validation play-window containment across **ALL 25 validation positives (including all 4 dialogue queries)** rises from `21/25 (84.0%)` to **≥ 90% (≥ 23/25)** — closing **A8**!
    - TB-V1.3 fresh `dialogue_positive` (n ≥ 12): **≥ 85% Video Hit@1** and **≥ 80% play-window containment top-1**.

### W5 — Lightweight local borderline relevance verifier (P0, closes TB-V1.2 A5)
- Implement `backend/relevance_verifier.py` invoked **ONLY** on borderline queries that pass the cosine floor within the ambiguous band (e.g., `floor_ratio` in `[1.0, 1.35]` or configurable calibrated band) — high-confidence positives (`floor_ratio > band_hi`) bypass the verifier with **0 ms** extra latency!
- Use ONLY already-cached local models on `vaultstackai` (e.g., local Ollama `qwen2.5:1.5b` or `qwen3:4b` judging whether the top-3 candidate captions/transcripts actually depict the query's core entities/action, OR local HF `Qwen/Qwen3.5-0.8B` / entity-overlap + NLI — run a real ablation on calibration split and record problem → integration point → hypothesis → artifact → ablation → cost/latency → keep/reject per §G!).
- Guardrails:
  - Hard timeout on verifier call (e.g. ≤ 1.5 s) with safe fail-open fallback to cosine floor (logged as `verifier_status: "timeout_fallback"`).
  - Never retune thresholds on validation negatives (TB-V1.2 or TB-V1.3)! Tune strictly on calibration split.
  - **Hard constraints:**
    - **0 false rejections** across all positives (TB-V1.2 all 52 AND TB-V1.3 all positives).
    - **≥ 90% `no_match`** on untouched **TB-V1.3 validation negatives** (fresh blind check) AND report TB-V1.2 validation negatives (`≥ 90%` target, ≥ 12/13, closing **A5**!).
    - Public end-to-end latency on standard positive queries stays within budget (`p50 ≤ 1.5 s`, `p95 ≤ 3.0 s`); report verifier-band latency separately (`p50 / p95`).

### W6 — Presentation-level near-duplicate collapsing + Emotion-first UX & tag audit (P0)
- **Near-duplicate collapsing (`backend/dedup.py`):**
  - Group hits from the same `video_id` within `|Δt| <= 2 s` (contiguous shot window, chained within 2 s gap) into one representative result card (highest score), adding additive fields `collapsed_count`, `span_sec: [min_s, max_s]`, `merged_timestamps: [...]`.
  - Support query param `collapse=true` (default) / `collapse=false` (raw frame list) so evaluation reports **both raw and collapsed** Recall@K / Hit@K / MRR@10 / near-dup@10.
  - UI renders `"+N more seconds"` pill on collapsed cards with click-to-expand timestamps.
  - Target: displayed top-10 near-duplicate share drops from `44.84%` to **`0.0%`** with zero loss in Video Hit@1/5 and TS Hit@1/5.
- **Emotion-first UX & tag audit (R-B03, R-B22):**
  - Replace/upgrade the emotion dropdown into first-class **interactive emotion filter chips** with live per-emotion frame counts from `/api/config` (never hardcoded), plus ≥ 3 clickable emotion example queries in the idle state.
  - On the blind 30-frame `emotion_human_audit.json`, measure accuracy & macro-F1 of:
    - (a) Baseline `j-hartmann/emotion-english-distilroberta-base` on captions (which tagged 115/180 frames `disgust`), vs
    - (b) A VLM/LLM emotion tagger using cached local `qwen2.5vl:7b` (directly on the frame JPEG + caption, 7-class rubric with `neutral` default when no clear emotion is shown).
  - Keep (b) for the V1.3 index ONLY if it measurably beats (a) on blind Worker-B agreement (record §G keep/reject table!). State the exact measured human-agreement percentage honestly in UI and `VINAY_TEST_GUIDE.md`.

### W7 — Library & Add-Video UI + Docs (P0)
- Frontend additions (preserving all existing `data-testid`s and adding `library-panel`, `add-video-form`, `ingest-status`, `emotion-chips`, `collapsed-badge`):
  - **Library drawer/tab** derived dynamically from `/api/library` & `/api/config`: shows every indexed clip, title, duration, frame count, transcript count, emotion summary, license/source tag, and corpus scope (never hardcoded to "3 clips"!).
  - **Add Video panel**: upload MP4 (with clear limits & progress polling via `/api/jobs/<job_id>`) + honest failure display.
- **Updated authoritative docs under `outputs/l1b/tb_v1.3/release/`:**
  - `tester_pack/VINAY_TEST_GUIDE.md` (≤ 2 pages, plain words, corpus scope matching `/api/config`, ≥ 12 prod-verified queries including dialogue, emotion chips, newly ingested clips, no-match, unsupported, and how to use Library / Add Video + real measured accuracy, emotion agreement, and latency).
  - `tester_pack/FEEDBACK_TEMPLATE.md`
  - `operator/OPERATOR_RUNBOOK.md` (updated for V1.3 index path, rollback to `tb-v1.2` + `d6b0aa45…`, ingestion troubleshooting, zero-URL-change restart procedure).
  - Place `SUPERSEDED.md` pointer inside `outputs/l1b/tb_v1.2/release/tester_pack/` pointing to V1.3 **only after** V1.3 cuts over cleanly (never edit or delete V1.2 files).

### W8 — Canary (`8103`), zero-URL-change cut-over (`8102`), rollback proof (`8104`), full acceptance run (P0)
- Stage `releases/tb-v1.3/` on `vaultstackai`; boot canary on `127.0.0.1:8103` with `video_index_v1.3.sqlite3`; run full unit tests, `hosting_app_check.py`, TB-V1.2 regression eval, TB-V1.3 eval, and rollback proof on canary `8104` (verifying `releases/tb-v1.2/` boots cleanly with `d6b0aa45…`).
- **Zero-URL-change cut-over:** once canary is green, update symlink `app/current -> releases/tb-v1.3` and run `systemctl --user restart zee-video-finder.service` **ONLY** (**DO NOT restart `zee-video-finder-ngrok.service`** so Vinay's public URL `https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app` remains unchanged!). Record exact cut-over timestamps (downtime ≤ 30 s) and confirm URL did not change.
- Run full real-Chrome E2E, `hosting_app_check.py`, and final `run_tb_eval.py` against the live public URL.

### P1 (should)
- a Frontend Vitest unit tests for new state/library/emotion/collapsed components (only if clean/fast; skip cleanly if npm install risk).
- b `faststart` remux for newly ingested MP4s during `ingest.py` (`ffmpeg -movflags +faststart`).

### Out of scope (TB-V1.4 / V2.0 — do not start)
Paid APIs, multi-user accounts, custom domain, proprietary Zee content without owner approval, retraining/fine-tuning encoders, GPU serving on `8102`, retired `next_stage/ground_truth*` holdouts or `NEXT_HYPOTHESIS.txt`.

---

## 4. Interfaces (additive — do not break TB-V1.2 clients)

- `GET|POST /api/search`: accepts optional `collapse` (bool, default `true`); preserves all TB-V1.2 fields (`match`, `hints`, `results`, `timing_ms`, `run_id`); adds per-hit `match_basis` (`"w3_fusion" | "transcript_dialogue_priority"`), `collapsed_count`, `span_sec`, `merged_timestamps`, and `match.verifier: {invoked, verdict, model, latency_ms} | null`.
- `GET /api/library`: authenticated; returns indexed videos list, index sha256, frame/transcript counts, emotion distribution, media provenance summary.
- `POST /api/videos/ingest`: authenticated (access key/cookie); multipart MP4 upload (or JSON local staged path restricted to allowed staging dir — no arbitrary filesystem read!); returns `202 Accepted` with `{job_id, status}`.
- `GET /api/jobs/<job_id>`: authenticated; returns `{job_id, status, stage, progress_pct, elapsed_s, video_id, index_sha256, error}`.
- `GET /api/health`: preserves TB-V1.2 fields + adds `index.version_line: "tb-v1.3"`, `verifier: {enabled, model, band}`, `dialogue_priority: {enabled, version}`, `dedup: {default_collapse: true, gap_s: 2.0}`.

---

## 5. Acceptance Gates (B1–B22 — P0 unless noted)

Every P0 gate must PASS with raw command evidence under `outputs/l1b/tb_v1.3/evidence/`. Never relax a criterion or hide a miss.

| ID | Gate | Pass Criterion | Pri |
|---|---|---|---|
| B1 | Version integrity | Branch `tb-v1.3` from `tb-v1.2` (`06523f1`); tag `tb-v1.3`; clean `git status`; `.git < 50 MB`; sealed W2/F3/W3 module hashes unchanged | P0 |
| B2 | Fresh independent eval set + emotion audit | Workers A ≠ B ≠ C named; TB-V1.3 frozen query set + labels + blind 30-frame emotion audit committed with sha256s before tuning; zero `next_stage/` reuse | P0 |
| B3 | Zero non-dialogue regression (TB-V1.2) | On TB-V1.2 3-clip corpus: non-dialogue top-1 ≥ 95% identical to V1.2; non-dialogue containment stays **42/42 (100%)**; raw ranking order unchanged when `collapse=false` on non-dialogue | P0 |
| B4 | Dialogue-first closes A8 & R-B06 | TB-V1.2 validation containment across ALL 25 positives (incl. 4 dialogue) **≥ 90% (≥ 23/25)**; TB-V1.3 `dialogue_positive` (n ≥ 12) Video Hit@1 **≥ 85%** & play-window containment **≥ 80%** | P0 |
| B5 | Borderline verifier closes A5 | Untouched TB-V1.3 validation negatives `no_match` **≥ 90%** AND untouched TB-V1.2 validation negatives `no_match` **≥ 90% (≥ 12/13)**; §G ablation recorded | P0 |
| B6 | Zero false rejections | **0** false rejections across ALL positives (TB-V1.2 all 52 + TB-V1.3 all positives, both splits) | P0 |
| B7 | Unsupported & malformed | ≥ 90% `unsupported_request` → `unsupported`; non-Latin & Hinglish refused; 100% malformed → 400 | P0 |
| B8 | Near-duplicate collapsing | Displayed top-10 near-duplicate share = **0.0%** (`collapse=true`); raw vs collapsed Recall@K/Hit@K/MRR reported; zero Hit@1/5 drop; 0 exact duplicate IDs | P0 |
| B9 | Emotion-first UX & blind audit | Live emotion chips with `/api/config` counts + emotion examples in UI; blind 30-frame human-agreement measured for baseline vs candidate; §G keep/reject recorded; real agreement stated in UI & guide | P0 |
| B10 | Add-video ingestion pipeline | End-to-end ingestion (frames → `qwen2.5vl:7b` captions → SigLIP2/MiniLM → Whisper → emotions → versioned SQLite index) proven on PC; job status API + UI progress + failure path tested; new index sha256 pinned; `d6b0aa45…` untouched | P0 |
| B11 | Unseen-media generalisation (closes D5) | ≥ 1 newly ingested public CC-BY clip strictly held out from tuning; on `unseen_clip_positive` (n ≥ 12): Video Hit@1 **≥ 80%** & play-window containment **≥ 80%**; on `unseen_clip_hard_negative` (n ≥ 8): `no_match` **≥ 75%** | P0 |
| B12 | Indexing economics & provenance | Wall sec/min of video (per stage) + disk MB/min reported vs Nilesh's 5–10 min/10 videos benchmark; `MEDIA_PROVENANCE.json` documents CC-BY license & sha256 for every clip | P0 |
| B13 | Latency budgets | Standard positive queries on public URL: server p50 ≤ 300 ms / p95 ≤ 600 ms, public wall p50 ≤ 1.5 s / p95 ≤ 3.0 s; verifier-band latency measured & reported separately; high-confidence positives show `verifier.invoked = false` | P0 |
| B14 | Browser E2E on public URL | Real Chrome default flags: access, idle, emotion chips, results with collapsed badges, dialogue query playback, unseen clip playback, Library & Add-Video UI, no-match, unsupported, emotion-empty, error/backend-down simulated; screenshots + JSON report | P0 |
| B15 | API + unit tests + linters | `hosting_app_check.py` (≥ 95 checks) green on public URL; pytest green (all existing + ≥ 25 new V1.3 tests); `ruff`, `eslint`, `tsc -b` all 0 errors | P0 |
| B16 | Security & ingest hardening | Unauth `/api/*` → 401 (including `/api/library`, `/api/videos/ingest`, `/api/jobs/*`); ingest rejects oversized/non-MP4/path-traversal inputs with 400/413; all 5 security headers everywhere; 0 secret/query-log leaks | P0 |
| B17 | Zero-URL-change cut-over & laptop independence | Cut-over on `8102` ≤ 30 s downtime; public URL **identical** to TB-V1.2 (`ddf9-…ngrok-free.app`); 0 Mac ingress processes; 1 ngrok tunnel only; public 200 + real queries from Mac & PC | P0 |
| B18 | Service restart | `kill -9` app recovers ≤ 90 s on V1.3 index without changing ngrok URL; `Linger=yes` + cron active | P0 |
| B19 | Rollback to TB-V1.2 | `rollback_pc.sh 8104 --target tb-v1.2` boots `theme-b-hosting/1.2` with index `d6b0aa45…` verified on `/api/health` | P0 |
| B20 | Deployment identity | Full `/api/health`, PIDs, new index sha256, all deployed file sha256s, `RELEASE_MANIFEST.json`, `pc_pip_freeze.txt` | P0 |
| B21 | Docs | `VINAY_TEST_GUIDE.md` (≥ 12 prod-verified queries incl. dialogue, emotion, unseen clip), `OPERATOR_RUNBOOK.md`, `FEEDBACK_TEMPLATE.md`, `KNOWN_LIMITATIONS.md`, V1.2 `SUPERSEDED.md` pointer placed after cut-over | P0 |
| B22 | Completion report | `L0_B_TB-V1.3_COMPLETION_REPORT.{json,md}` + `ACCEPTANCE_MATRIX.md` with every §10 field & `claims_vs_evidence` | P0 |

---

## 6. Hard Rules

1. **Theme separation:** Stay strictly in `ZEE/video_finder/` and `ZEE/outputs/l1b/tb_v1.3/`. Never touch `contract_ocr/`, Theme A, or other users' PC services/GPU jobs. Ports: Mac 8112–8114; PC 8103/8104 (canaries), 8102 (production).
2. **Never restart `zee-video-finder-ngrok.service` during cut-over** unless ngrok actually dies — preserving the live URL protects Vinay's active link.
3. **Never modify `video_index.sqlite3` (`d6b0aa45…`) or `outputs/l1b/tb_v1.2/` evidence** (except placing one `SUPERSEDED.md` pointer in `tb_v1.2/release/tester_pack/` post-cutover).
4. **No proprietary Zee data, no paid APIs, no external comms, no `git push`, no `sudo`, no `pkill -f`.**
5. **Routing:** Use `antigravity/gemini-4-neon` (`full-access`) or native subagents for workers (keep independent A ≠ B ≠ C). Never use `zai-coding-plan/*`, `nvidia/glm-5.3-flash`, `freellmapi/*`, or `minimax-code`.
6. **Contact rule:** Work end-to-end and report to L1-B **once** when TB-V1.3 is integrated, deployed, verified against B1–B22, and the completion report is written on disk (or immediately on an urgent blocker/security/destructive risk). No interim status updates.

---

## 7. Deliverables — `/Users/srujansai/Desktop/ZEE/outputs/l1b/tb_v1.3/`

Same bundle structure as TB-V1.2 (`L0_B_TB-V1.3_COMPLETION_REPORT.{json,md}`, `ACCEPTANCE_MATRIX.md`, `KNOWN_LIMITATIONS.md`, `release/{README.md,RELEASE_MANIFEST.json,MEDIA_PROVENANCE.json,pc_pip_freeze.txt,tester_pack/*,operator/*}`, `eval/*`, `e2e/*`, `evidence/B<nn>_<slug>.txt`).
