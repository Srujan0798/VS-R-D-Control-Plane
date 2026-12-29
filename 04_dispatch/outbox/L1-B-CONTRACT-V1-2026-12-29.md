# L1-B CONTRACT v1 — ZEE Theme B (Video RAG / Content Intelligence)

Issued 2026-12-29 by VS-L2-ORCHESTRATOR (Orca bot `vs-R&D control plane`).
Supersedes `L1-B-CONTRACT-2026-12-27.md` for scope; that file stays as history.

Owner directive: complete ZEE Theme B per Vinay Gahlot's words from the meeting,
the WhatsApp thread, the call recordings, and the three docs he sent. Outmatch
Nilesh/Harshal's product. Reach production level, not an MVP demo.

---

## 0. HARD RULES (read first, never violate)

1. **No fabricated shot references, timecodes, character identities, or story
   events.** Explicit uncertainty and abstention when evidence is insufficient.
2. **G-PHI:** no patient/clinical imagery or OCR in the control plane or any
   hosted model. This lane is film/TV, not medical — if medical media appears,
   stop and escalate.
3. **Zero credentials printed** in any file, return, or message.
4. **No external contact** with Vinay, Nilesh, or Harshil. Drafts only; the
   owner sends.
5. **No `git push`**, no destructive action, no production cut-over/rollback
   without owner approval. ZEE has no git repo today — do not initialise one
   without asking.
6. **Never claim completion without a command whose output reproduces it.**
   Every metric needs an exit code, a path, or an explicit `NOT MEASURED`.
7. Preserve raw originals immutably. Derived canon goes in new files.

---

## 1. AUTHORITATIVE SOURCES (read these yourself, continuously, in a loop)

### 1.1 New Vinay docs — copied into the control plane 2026-12-29

Plain-text extracts already made. Read the `.txt` versions:

- `00_SOURCE_VAULT/attachments/vinay_2026-12-28/Content_Intelligence_.txt`
  (120 KB, 1714 lines) — **the client-facing production architecture spec**
- `00_SOURCE_VAULT/attachments/vinay_2026-12-28/serial_intelligence_and_search_architecture_-_implementation_plan.txt`
  (71 KB, 1552 lines) — implementation plan
- `00_SOURCE_VAULT/attachments/vinay_2026-12-28/Brainstorming_before_final_architecture.txt`
  (67 KB, 1211 lines) — brainstorming before final architecture

Originals (immutable, do not edit):
- `Content Intelligence .docx` sha256 `19e27f49984a777ec6d9b596b176acb9235be5318b80e690a69452c3e519f2e5`
- `serial intelligence and search architecture - implementation plan.docx` sha256 `e1c590eb62a19fecc02124277978776a9c95173a62c91f0b57c93b674984c062`
- `Brainstorming before final architecture.docx` sha256 `3e066d9dfc74929cc10713be8fe1171eb5526a1b3f491b5d64f900252b5a31a9`

### 1.2 Owner raw concern carrying the Vinay WhatsApp thread verbatim

- `00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-28_O-1252.txt`
  (40 KB) — contains the 27–28 Dec WhatsApp exchange with Vinay Gahlot,
  the core-stack list, the 2-day workshop design, the 90-day roadmap, the
  exit-criteria table, and the client evaluation requirements.

### 1.3 Prior corpus (grind these in a loop, do not skim)

- `raw.md` (O-0001..O-1252+), `raw_refined.md`, `raw_call_transcripts.md`,
  `raw_call_transcripts_refined.md`
- `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md`,
  `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md`
- `00_SOURCE_VAULT/attachments/SOURCE_2026-12-28_WhatsApp Chat with Vinay Gahlot.zip`
- `00_governance/CURRENT_PROTOCOLS_2026-12-23/` — all protocols
- `01_portfolio/L2_ACTIVE_ORDER.md` (§0i governs)
- `01_portfolio/project_registry.yaml`

### 1.4 New unprocessed media in `~/Downloads` (owner said to move these in)

- `WhatsApp Chat with Vinay Gahlot.zip` (7.9 MB, 28 Dec 14:06)
- `Vinay Gahlot(00917976828201)_20261225160544.mp3` (6.8 MB call)
- `Vinay Gahlot(00917976828201)_20261228132802.mp3` (1.5 MB call)
- `Video-43955.mp4` (33.6 MB), `Video-33917.mp4` (2.0 MB), `Video-74745.mp4` (8.5 MB)
- `2026-12-27_ULTIMATE_EVOLUTION_EXECUTION_21.md` (37 KB protocol)

**Task 0:** ingest these into `00_SOURCE_VAULT/`, hash them, extract text/audio
transcripts, and index them. Report what you found. Do not delete the originals
in Downloads.

---

## 2. WHAT VINAY ACTUALLY ASKED FOR (verbatim, from O-1252)

### 2.1 His instructions, 27 Dec, in order

> "how to index videos"
> "try to find out all 50+ elements through which a video can be searched"
> "use query decomposition in the start to see what the user is actually looking for"

> "First list all the queries which media team will look for"
> "Based on that..list all layers of search"
> "Can be scene details, emotions, sound details, any brand...list all such things"
> "Then to serve those... design the indexing"

> "Also..the current methods are just generative ai methods"
> "Which will never be much accurate"
> "Check for narrative graph analysis and how to reliably maintain the accuracy
>  for plots and different detections"

> "just check on the graph approach and how LGMs and other deterministic methods
>  can be used in it"
> "Eg...if someone asks for emotionals...it should be just a filter"
> "After the query...it should not look from scratch"
> "We need to put labels and filter from them"
> "Check for all 100+ possible queries"

> "for story level scenes... fighting scenes, city scene...check how the filters
>  can be clubbed with LGMs"
> "LGM s are small.. GPUs not required"

**This is the core architectural demand: deterministic labels + graph + filters,
NOT generate-from-scratch. A query must become a filter over pre-computed
labels. LGMs (small, CPU-capable) do the labelling. Generative AI alone is
explicitly rejected as insufficient.**

### 2.2 Core stack Vinay named

| Tool | Purpose | Notes he gave |
|---|---|---|
| TransNetV2 | shot boundaries | MIT; F1 96.2 BBC Planet Earth, 77.9 ClipShots. PySceneDetect is the simpler option |
| WhisperX | word-level dialogue timing + speaker labels | test Hindi and regional audio first |
| Qwen4-35B-A3B | scores scenes for emotion, stakes, spoilers | Apache 2.0, accepts video, ~37 GB in Ollama |
| OpenTimelineIO | timeline adapters | covers Final Cut XML, AAF, EDL — editors get a timeline, not a flattened MP4 |

### 2.3 Trailers

| Tool | Note |
|---|---|
| HKUDS/VideoAgent | best agent framework to study; MIT; full setup wants DeepSeek + Claude + GPT + Gemini keys, so **unreleased footage could leave your system** — treat as study-only unless keys are local |
| FunClip | quick dialogue-led cuts; self-hostable, AI clipping step uses an API key |
| Trailer-Generation-Framework | reference only; main script hardcoded to Interstellar |

### 2.4 Screeners (watermarked preview copies for buyers)

| Tool | Note |
|---|---|
| Meta VideoSeal | hides a 256-bit ID in the video, MIT; give each recipient a unique ID |
| FFmpeg | visible name + timecode burn-in |
| — | **test whether the ID survives re-encoding and filming off a screen.** Repo page does not report compression results |

### 2.5 Client evaluation requirements (Vinay, 28 Dec, from the group)

> "Shot Search & Mapping — As discussed, your team will also handle character
> and story mapping. Alongside that, we want to test a search capability that
> allows users to locate a specific shot within an episode simply by describing it."
>
> "Synopsis Generation — We need synopses generated in three length categories:
> 200, 400, and 500 characters."

Plus the Google Doc he shared: `https://docs.google.com/document/d/1SQqBTe9jut8wGOq9fNClfVLkJG6yyiLett1e7E1ygl0/edit?usp=sharing`
and "We need to build in the direction of whats shared in the doc above."

### 2.6 Vinay's 2-day workshop design (he asked for a production-grade final design)

Personas: editors, promo teams, localization, compliance/standards, archive
teams, consumer discovery.

Query taxonomy: literal ("rain scene, rooftop"), character ("X angry at Y"),
emotional ("tense silence"), cinematic ("low-angle close-up"), narrative
("the betrayal reveal").

Failure analysis on **200 real logged queries**. Success metrics: shot-level
Recall@K, nDCG, temporal IoU (boundary accuracy), emotion-label agreement with
human raters, p95 latency, cost per indexed hour.

Gold set: ~50 hours across genres and languages, shot boundaries + characters +
emotions + actions, **300 queries with graded relevance**.

Five tracks:

| Track | Question | Ideas |
|---|---|---|
| A. Shot understanding | What is in this shot? | video-language captions, camera-angle/motion tags, OCR, audio events |
| B. Emotion | What does the viewer feel? | facial + voice + music + context fusion; continuous valence/arousal alongside discrete labels |
| C. Character and narrative | Who, and why does it matter? | face/voice identity clustering vs cast lists, plot graphs, episode-level memory |
| D. Retrieval and ranking | How do we find it? | hybrid dense+sparse, multi-vector late interaction, LLM query rewriting, cross-encoder reranker |
| E. Platform and trust | Can it run at scale? | cost, GPU scheduling, incremental indexing, rights filters, eval harness |

Exit criteria (his numbers, do not soften):

| Metric | Target |
|---|---|
| Shot-level Recall@10 on gold queries | ≥20% relative gain over baseline |
| Boundary accuracy (temporal IoU ≥ 0.7) | ≥85% of top results |
| Emotion agreement with human raters | at or above inter-annotator agreement |
| p95 query latency | < 800 ms |
| Indexing cost | within agreed per-hour budget |
| Editor task time | ≥40% faster in a pilot |

His stated biggest risk: **skipping the gold evaluation set**, because every later
claim of improvement depends on it. Second risk: paying for heavy video models on
every shot — use a cascade.

### 2.7 The five engines from the Content Intelligence doc

1. **Shot Search Engine** — natural-language search, hybrid retrieval, temporal grounding, verified results
2. **Character Intelligence** — identity resolution, appearances, relationships, character timelines
3. **Story Intelligence** — scene events, plots, subplots, conflicts, episode/season mapping
4. **Emotion & Narrative Intelligence** — emotional trajectories, story shape, volatility, cliffhangers
5. **Synopsis Generation** — evidence-grounded synopses at 200 / 400 / 500 characters

Cross-cutting: data orchestration and versioning, model registry and evaluation,
search quality monitoring, human review and corrections, security/access control/audit
logs, API gateway and editorial application.

**The five engines must not maintain separate versions of the truth.** One
versioned evidence store. A character-identity correction must propagate to
appearances, story events, relationships, shot-search filters, synopses, and
emotional timelines. That requires central entity resolution and evidence
management.

Architectural decision stated upfront in the doc: do **not** build one large
multimodal model. Build a **deterministic evidence and knowledge infrastructure
supported by specialised AI models**, structured processing, multiple retrieval
methods, and independent verification.

Pipeline: offline catalogue processing (expensive, once, then incremental) vs
online search and generation (low latency). Visual, audio, and language
processing run as **parallel jobs**. The pipeline must be **asynchronous,
restartable, and idempotent** — a failed audio transcription must be retryable
without rerunning all visual inference.

Shot-level storage schema: show, season, episode, shot_id, start/end timecode,
vectors, caption, transcript, characters, emotions, camera metadata, rights
flags, model versions.

Storage: vector index (HNSW or IVF-PQ, several vectors per shot), lexical index
(BM25 for dialogue/captions/names), metadata store (cast, season, language,
rating, rights window), graph store (character + plot relationships), object
storage (proxies, thumbnails, clips).

Query path (target p95 < 800 ms): understand query → retrieve broadly (dense +
lexical + metadata-filtered in parallel, reciprocal rank fusion) → rerank
(cross-encoder or video-language model over top 100; emotion and character
constraints checked against stored signals) → refine boundaries (snap to best
in/out points) → return ranked shots with timecodes, a "why this matched"
explanation, confidence score, and similar-shot suggestions.

Governance: rights and territory filters applied **before** ranking, not after.
Face identification limited to cast/crew in the licensed database. Emotion
labels described as *perceived on-screen emotion*, not claims about real
people's internal states. Every index entry carries model-version lineage.
Access control and audit logs per user role.

---

## 3. WHAT THE OWNER ADDED ON TOP OF VINAY

- Outmatch Nilesh/Harshal's product. Owner says they have completed 10–20% of a
  real product and we have not completed 0.001%. **Study what they did, why
  Vinay praised it, and beat it.** Their product is on the company server
  (SSH/GPU). Do not contact them — study only.
- The owner's standard: ask any single scene and get it — "sparkling teeth and
  an emotion", "a brand in a corner of an ad", "which bite someone is eating at
  breakfast", "which part of a song relates to the scene", "which colour set is
  in the frame". Critical fine-grained retrieval, not coarse episode search.
- Model-agnostic everything. Store state in project files, not agent memory.
- Use the Hack7 harness and the ECC skill set. Name 10–15 skills per contract
  and say what each is for. L2 names them for L1, L1 for L0, L0 for workers.
- Real market research in a loop: X/Twitter, Hacker News, YC, Reddit, blogs,
  docs, news, GitHub. Bring back what is implementable.
- Never stop. Loop until the product matches the expectations and commercialises.

---

## 4. CURRENT STATE (measured 2026-12-29, not assumed)

`/Users/srujansai/Desktop/ZEE/outputs/l1b/` holds `tb_v1.2`, `tb_v1.3`, `tb_v1.4`.

`tb_v1.4` (2.0 MB) contains:
- `contract_draft.md`
- `PRODUCTION_SCENE_INDEX_START_2026-12-27.md`
- `production_scene_facets.json`
- `scripts/adjudicate_v14_labels.py`, `scripts/build_v14_split.py`
- `eval/tb_v1.4_baseline_metrics.json` + `.md` + `_raw.json`
- `eval/tb_v1.4_split_manifest.json`, `tb_v1.4_holdout_manifest.json`
- `eval/tb_v1.4_frozen_query_set.json`, `tb_v1.4_judged_labels.json`
- `eval/tb_v1.4_errata_ledger.json`
- `evidence/v13_baseline_pre_hashes.sha256` + `.sha256` sidecars

Prior contract: `04_dispatch/outbox/L1-B-CONTRACT-2026-12-27.md` (28.5 KB).
Prior return: `05_returns/zee/L1-B-RETURN-2026-12-27.md` (8.3 KB, 27 Dec 14:45).

`L1-B` session `orca_session_id:b4d6197d-040a-45ff-ba74-6bb8c00df58e` — idle 22h.
`L0-B` session `orca_session_id:f09aba44-55a3-4b3f-9ee4-306d598f1edb` — idle 17h, in `ZEE`.

**Read the prior contract and return first.** Reconcile against Vinay's actual
spec in §2 — the prior contract predates the 27–28 Dec Vinay material.

---

## 5. MODEL ROUTING (verified live 2026-12-29, use these)

Working on **both** NVIDIA providers (`nvidia` main key and `nvds` Account 2):

| Model | Latency |
|---|---|
| `nvidia/nemotron-3.5-super-vl-120b-a12b` | ~0.9 s |
| `thinkingmachines/inkling-2-mini` | ~0.5 s |
| `z-ai/glm-5.3-flash` | ~20 s |
| `qwen/qwen4-35b-a3b` | ~155 s |

Reference: `nvidia/<model>` or `nvds/<model>`.

**Dead — do not route to these, they hang at 400 s on both keys:**
`minimaxai/minimax-m3.1-flash`, `moonshotai/kimi-k3.1-pro`,
`nvidia/nemotron-3-ultra-550b-a55b` (404, account not authorized).

**OpenRouter has 0 credits** — every `openrouter/*` route fails. Not a fallback.

Note `qwen/qwen4-35b-a3b` is the model Vinay named for emotion/stakes/spoiler
scoring. It works here but takes ~155 s per call — batch it, never put it on an
interactive path.

---

## 6. YOUR JOB AS L1-B

1. **Read everything in §1.** All of it. In a loop. Not a skim.
2. **Write the v1 task definition** for L0-B: what must be completed, at what
   version level of detail, with acceptance criteria and evidence requirements.
3. **Contract L0-B** to swarm **5–10 real bounded workers** in the ZEE workspace.
   Never fabricate worker counts.
4. **Monitor L0-B** — has it really dispatched? Are workers really running?
5. **While workers run, work on v2** — the next evolution, grounded in real
   market research.
6. **Do not message L2 continuously.** Report when a version is complete.
7. **Keep L0-B unblocked** on decisions only you can make.

### Deliverable A — the query and element taxonomy (Vinay's explicit first ask)

- All **100+ queries** a media team would realistically run, categorised by his
  taxonomy (literal / character / emotional / cinematic / narrative).
- All **50+ searchable elements** through which a video can be searched.
- All **search layers** derived from those queries (scene details, emotions,
  sound details, brands, camera, actions, …).
- Then the **indexing design that serves those layers**, not the other way round.

### Deliverable B — deterministic label + graph architecture

The design Vinay actually asked for: pre-computed labels, a narrative graph,
and filters over them, with LGMs doing labelling. A query must not search from
scratch. Show concretely how "someone asks for emotionals → it should be just a
filter" works end to end, including how story-level scenes ("fighting scenes,
city scene") club filters with LGMs.

### Deliverable C — gap analysis vs Nilesh/Harshal and vs the Content Intelligence doc

Line-by-line: what the doc specifies, what we have in `tb_v1.4`, what is
missing, what is wrong. Honest. No padding.

### Deliverable D — production design with Vinay's exit criteria

Shot-level Recall@10 ≥20% relative gain, temporal IoU ≥0.7 on ≥85% of top
results, emotion agreement at inter-annotator level, p95 < 800 ms, indexing cost
within budget, editor task time ≥40% faster. For each: how it will be measured,
and the current value or `NOT MEASURED`.

### Deliverable E — the synopsis engine at 200 / 400 / 500 characters

Evidence-grounded. No unsupported story events. Character-length-exact.

---

## 7. RETURN CONTRACT

Write to `05_returns/zee/L1-B-RETURN-V1-2026-12-29.md` when v1 is complete.

Every claim needs: a command that reproduces it, an exit code, a file path, or
`NOT MEASURED`. A file existing is not completion.

Include:
- what was read (paths + hashes)
- what was built (paths + hashes)
- what was measured (numbers + how)
- what is blocked and on whom
- the v2 proposal

Then send L2 one message. Do not stream progress.

---

## 8. OPERATING MODEL ADDENDUM — owner concern O-1254 (added 2026-12-29 14:15 IST, GOVERNS where it conflicts)

Source (read it verbatim, it is short): `00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt`
(sha256 `d224d3729f799aadba47cd71d07b792a4d66697cb925346b9c1eff84f89eaf9b`), ledger entry `raw.md` § O-1254.

### 8.1 Topology — the owner must SEE every level in Orca

| Level | Where it lives | Who starts it |
|---|---|---|
| L2 (this bot) | VS R&D CP | — |
| L1-B (you) | VS R&D CP workspace (your current session) | L2 |
| L0-B | **ZEE workspace** — a fresh Orca worker | **you, L1-B** |
| 5–10 workers | **ZEE workspace** — fresh Orca workers | **L0-B** |

Start L0-B yourself, exactly like this (single quotes; spec in a file):

```
orca orchestration worker-start \
  --worktree 'id:0be1b546-b20d-4a63-93ce-230627bacaba::/Users/srujansai/Desktop/ZEE' \
  --agent codex \
  --task-title 'L0-B v1: ZEE Theme B per Vinay spec, swarm 5-10 workers' \
  --spec-file '/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L0-B-CONTRACT-V1-2026-12-29.md'
```

L0-B starts each worker the same way (`--worktree` = the ZEE id above, `--agent codex` or `--agent opencode`,
`--spec-file` = a per-worker spec under `ZEE/04_dispatch/v1_2026-12-29/`). Verify with
`orca worktree ps` (ZEE block must list L0-B + ≥5 workers) and `orca orchestration worker-show`. Never report a
worker count you did not read from those commands.

### 8.2 Message discipline (owner: "it should not continuously message and deviate it")

- Workers → L0-B: only `worker_done` with their evidence, or a genuine blocker.
- L0-B → L1-B: **once**, when the whole v1 is complete with evidence. Not before.
- L1-B → L2: **once**, when `05_returns/zee/L1-B-RETURN-V1-2026-12-29.md` is written. Not before.
- Nobody pings upward for reassurance. Decisions you can make, make.

### 8.3 Time-box — do not block dispatch on the full corpus read

Your previous turn stopped because the full read was not done. That is the wrong order.
1. ≤45 min: read §2 + the three Vinay `.txt` docs' headings + O-1252 + O-1254 + prior contract/return. Write
   `04_dispatch/outbox/L0-B-CONTRACT-V1-2026-12-29.md` and start L0-B (§8.1).
2. Then grind the full corpus continuously — back to the **first** ZEE Video-RAG message in `raw.md` — while L0-B works.
3. From that grind + market research, write `04_dispatch/outbox/L0-B-CONTRACT-V2-<date>.md` so it is ready the
   moment L0-B returns v1. v2 is your real job while v1 runs.

### 8.4 Suggested v1 worker lanes (L0-B decides final split; 5–10 real workers)

Each worker writes ONLY under `ZEE/outputs/l1b/v1_2026-12-29/<lane>/` (ZEE has no git — no shared-file edits).

1. **ingest** — Task 0: Downloads media → Source Vault + ZEE, hashes, call-audio transcripts (local Whisper-class ASR), WhatsApp zip text, video probe.
2. **taxonomy** — Deliverable A: 100+ media-team queries, 50+ searchable elements, search layers, indexing design that serves them.
3. **graph** — Deliverable B: pre-computed labels + narrative graph + filters; "emotional → just a filter" end to end; story-level scene clubbing.
4. **teardown** — Deliverable C: Content Intelligence doc line-by-line vs `tb_v1.4` vs Nilesh/Harshil (study only; reuse `05_returns` teardown from dispatch ctx_88868060433e).
5. **shot-index** — real shot-level indexing prototype on the real videos available: shot boundaries, ASR, OCR, faces/characters, embeddings, temporal IDs per Vinay Stage 1–3 (canonical media identity, frame-accurate timestamps).
6. **eval** — Deliverable D: exit-criteria harness; every metric a number with a command, or `NOT MEASURED`.
7. **synopsis** — Deliverable E: 200/400/500-char evidence-grounded synopsis, char-exact, abstains when unsupported.
8. **market** — continuous research loop (X, HN, YC, Reddit, GitHub, papers, last 30 days) feeding v2.
9. **red-team** — adversarial verifier: tries to break every other lane's claims; anything fabricated dies.

### 8.5 COMMANDMENT (core rule, owner's words: "bet their life … they will kill it … make another variant … if it came unnecessary, it will die")

- Every deliverable must be one its author would **bet its life on**: reproducible command, path, hash, measured number.
- L0-B **kills** any worker output that is weak, fabricated, or unnecessary, and **spawns a variant** worker on that lane.
- A worker whose lane proves unnecessary is stopped. No zombie workers, no padding.
- Same rule binds L1-B → L0-B: a v1 that would not survive the red-team lane is not returned.

### 8.6 Skills every level must name and use (L0-B must write these into every worker spec)

- **ECC (everything-claude-code)**: `~/.config/opencode/skills/` and `~/.qwen/.agents/skills/everything-claude-code` —
  e.g. `deep-research`, `market-research`, `search-first`, `iterative-retrieval`, `eval-harness`, `benchmark-methodology`,
  `verification-loop`, `videodb`, `video-editing`, `regex-vs-llm-structured-text`, `cost-aware-llm-pipeline`,
  `continuous-agent-loop`, `santa-method`, `council`, `production-audit`, `competitive-platform-analysis`.
- **Agent-Reach** (`github.com/Panniantong/Agent-Reach`) and **last30days** (`github.com/mvanhorn/last30days-skill`) — market lane.
- **Karpathy skills** (`github.com/benfngu/karpathy-claude-skills`).
- **gbrain** (Garry Tan's brain) — locate upstream; NOT FOUND on disk at time of writing.
- Last three are **not installed locally**. A worker may clone them into `ZEE/_shared/tools/` (never into the control plane) and must
  report path + commit hash. Do not claim a skill was used unless it was.
- Also: `graphify`, Hack7 harness (`09_hack7_adaptation/`), `re0-loop`, `factchk`, `mandela` (eval leakage audit).

### 8.7 Naming

"Z Team 2 / Z Theme 2 / Xeno / the Z" = ZEE Theme B. "Nihilist / Sashal" = Nilesh / Harshil. ZEE Theme B is the
priority-1 **Workspace Elite** (see `01_portfolio/WORKSPACE_ELITE_REGISTRY.yaml`, maintained by L2).

### 8.8 Unchanged hard rules

§0 still binds every level. "Bypass access" in O-1254 is standing approval to act without asking on internal work;
it does not lift G-PHI, no external contact, no `git push`, no credential printing, no destroying raw originals.
