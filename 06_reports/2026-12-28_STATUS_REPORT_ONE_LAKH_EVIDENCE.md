# STATUS REPORT — One-Lakh Evidence Brief
Generated: 2026-12-28 03:35 IST by VS-L2-ORCHESTRATOR (Claude auto, Orca session)
Supersedes: nothing. Companion to `02_memory/events/2026-12-28_l2_deepclean_and_l1_swarm_dispatch.json`.

> **Importers/callers:** Srujan (owner) presents this outward; L1-A/L1-B read it as baseline; benchmark harness reads §4 gates.
> **Schemas touched:** none (report only). Sealed baseline DB `data/video_index.sqlite3` (d6b0aa45) untouched.
> **Verbatim instruction:** "status report: what all done from 8:17 p.m., what's running, can I say when they give me my one lakh money that I have completed the product and we can get 50 to 70 lakhs"

**Direct answer up front: NO — you cannot yet say the product is complete, and I will not write a report that lets you say it.** What you CAN say today, with evidence, is below. What closes the gap is in §5. Everything here is verifiable on disk right now; nothing is projected.

---

## 1. Done since 20:17 tonight (verified, with paths)

| # | Deliverable | Evidence |
|---|---|---|
| 1 | **V1 Video RAG verified end-to-end on a real local index** — schema-adaptive search (video_id-keyed and asset_id-keyed schemas both handled via PRAGMA introspection); top-1 hit was the exact transcript match at 0.0s ("Hey everybody, I'm Dan Mangus, co-founder and CEO of RWX…"), fused scores transcript 0.725 / RRF 0.045 | zee_pipeline verification run, exit 0 |
| 2 | **V2 Label-First architecture written** — the "improved diagram" Vinay demanded: deterministic label filters + small label graphs (LGMs), 10 layers (L1 shots → L10 rights/ops), 8 query classes (A–H), 100+ query catalogue skeleton, cascade index pipeline, query path (decompose → FILTER from labels → retrieve → RRF → rerank → boundary snap, p95 <800ms target), synopsis 200/400/500, narrative/character graphs, 7 eval gates | `/Users/srujansai/Desktop/ZEE/video_finder/docs/ARCHITECTURE_V2_LABEL_FIRST.md` (10,035 bytes, 02:23) |
| 3 | **Vinay's 27/12 WhatsApp method extracted verbatim** into the project — core stack (TransNetV2, WhisperX word-level Hindi, Qwen emotion/stakes, OpenTimelineIO, VideoSeal 256-bit watermark, FFmpeg burn-in), the 7-step METHOD, client eval functionalities (Shot Search & Mapping, Synopsis 200/400/500), workshop design | `/Users/srujansai/Desktop/ZEE/video_finder/docs/sources/VINAY_WHATSAPP_METHOD_2026-12-27.md` (02:20) + images + hybrid prompt filed into project folders |
| 4 | **E21 evolution report filed** from Downloads into the control plane — root causes (report mischaracterization, stale measurements treated as current), proven-but-unapplied patches P1/P2, §16 owner decisions isolated | `06_reports/2026-12-27_ULTIMATE_EVOLUTION_EXECUTION_21.md` (37,615 bytes) |
| 5 | **Full-disk cleanup: 498.25 GB total → ~108 GiB (~116 GB) freed.** Before: 403 Gi used / 4.7 Gi free (99%). After (verified just now): **295 Gi used / 115 Gi free (73%)**. The whale: a single 69 GB runaway debug log from a FAILED 15-Dec run, archived with SHA-256 + head/tail excerpts before deletion. All 8 projects untouched; hash-proof prevented two wrong deletions (sealed snapshot ≠ live, different SHA-256s — kept both) | `df -h /System/Volumes/Data` live; archive note `F9_DEPENDENCY_ADVERSARIAL_LOG_ARCHIVE_NOTE.md` |
| 6 | **Knowledge graph over video_finder** — AST layer complete: 2,606 nodes / 4,992 edges (deterministic, no LLM); semantic layer partial: 14/39 chunks (25 failed on rate limits — retry agent running now); 17 communities detected | `graphify-out/GRAPH_REPORT.md` + JSONs |
| 7 | **Model-agnostic provider map verified** (below) and **7-agent swarm dispatched** across all lanes; event logged | `01_portfolio/orca_fleet.json` (updated 03:30) + event JSON (02:32) |

## 2. Swarm results — ALL 7 agents returned, every claim verified against disk (04:40 IST)

1. **L1-B (Video RAG)** — DELIVERED: 120-query catalogue (exceeds Vinay's 100+, classes A–H with filter+rank recipes) + complete L0 contract TB-V2.0 (7 deliverables D1–D7, boundaries intact) + V1 re-verified exit 0. **Now dispatching its L0 build wave** (D3 filter engine first, per Vinay's core directive).
2. **L1-A (Contract OCR)** — DELIVERED: evolution memo. TA-V1.3 live health re-probed OK; TA-V1.4 verified on disk (26/27 gates, NOT deployed). Top finds: 24% prose-grant false negatives, 16.3% value-typing drops on long quotes, OCR latency unbenchmarked.
3. **L1-SB (Media Second Brain)** — DELIVERED: state memo. All gates re-run clean (verifier 13/13, D5 25/25, domain 14/14, bridge 43/43, frozen eval 17/17). D4 regression live (52 failed); binding constraint: no live L0-SB executor — owner action needed.
4. **L1-SOUTH (Vault Vision)** — DELIVERED: state memo. Every artifact hash byte-matches the L0 return; core 0.2.0 sealed; G15 gate failure root-caused as gate-policy defect (not damage); memory layer resolved. **L2-caused finding:** the graphify symlink breakage traces to my own uv-cache cleanup during the disk cleanup — disclosed, fix is a code-level verifier policy.
5. **L1-MED+MC** — DELIVERED (after rewrite; v1 write was agent error, honestly root-caused). Closing audit verified: MED Track 1 closed (63/63 bundle hashes recomputed — L2 independently confirmed), Track 2 owner-gated; MC 1,244/1,244 OK, both ZIPs intact, all owner gates closed. G-PHI untouched.
6. **RESEARCH** — DELIVERED: production-methods fact-check. Google VI VERIFIED but sunsets Sept 2027 (strengthens self-hosted V2 case); Azure AVI VERIFIED; Twelve Labs/Milvus StructArray corroborate per-shot metadata filtering; SceneRAG/DiscoGraMS/GHR-VQA corroborate the narrative-graph layer; "LGM" is team terminology (cite Zhou et al. Label Graph Module in client docs).
7. **GRAPHIFY-retry** — PARTIAL: 3/25 chunks recovered (coverage 14/39 → 17/39); a completion agent is now finishing the remaining ~24 in batch mode.

In flight: L1-B's L0 work order + build dispatch, graphify completion, and a raw-corpus extraction agent mining all 93,177 lines of the owner's raw corpus for every Theme-B query/directive ever stated (the "restimulate 2000+ messages" directive).

## 3. Providers (verified, redacted — no keys printed)

- **OpenCode auth store: 10 providers stored** — Cloudflare Workers AI, Gemini API key, Groq, MiniMax Token Plan, Nvidia, OpenCode (default), OpenRouter, Perplexity Orchestrator, Z.AI, Z.AI Coding Plan. These are the free/cheap tiers the workers can route through.
- **Local Ollama: `qwen2.5vl:7b` live** (the VLM for F-class critical cases — sparkling teeth, brand-in-corner, bite/song/color queries). Slow on CPU; needs GPU or patient batching.
- **Gateway:** freellmapi @ 127.0.0.1:31415 (session routes through it, auth-gated, key never echoed).
- **Model-agnostic rule (owner directive, enforced):** every brief/contract/reference doc lives in **project folders** (`ZEE/video_finder/docs`, CP `04_dispatch/`+`05_returns/`), not in any agent's memory. Any future model picks up from disk.

## 4. What the client evaluation requires vs. where we are (honest)

| Client eval function (Vinay, 27/12) | Status |
|---|---|
| Shot Search & Mapping | **V1 working and verified on local corpus** (shot-level, 3-channel RRF fusion). V2 adds label filters + LGMs — designed, contract issued, L0 build wave dispatching now |
| Synopsis Generation 200/400/500 chars | **Designed** (V2 §5); generator not built |
| Emotion/stakes filters ("labels, not from scratch") | **Designed** per Vinay's directive (V2 §1–2); label workers not built |
| Narrative graph analysis | **Designed** (V2 §6); not built |
| Critical cases (sparkling teeth+emotion, brand in antler corner, which bite, which song part, which color set) | **Query classes designed** (V2 §1 classes D–F); F-class needs VLM captions at scale — `qwen2.5vl:7b` present locally, not yet run at scale |
| Production on authorized Hindi footage | **BLOCKED — no authorized corpus present.** This is the single biggest gap and it is not mine to close: the films must be supplied by the client/owner with rights |

## 5. What closes the gap to "yes" (ordered)

1. **Authorized Hindi-film corpus delivered into the library** → production indexing unblocks immediately (pipeline is verified and waiting). Owner/client action.
2. **L1-B contract → L0 build wave** (schema migration, label workers, intent decomposer, filter engine, narrative LGM, synopsis generator, boundary snapper, eval harness — V2 §9). Contract returns from the running agent; build starts on it.
3. **Eval gates pass** (V2 §7): Recall@10 ≥ +20% vs V1, temporal IoU ≥ 0.7 on ≥85% of shots, p95 < 800ms — measured, not claimed.
4. **VLM caption sweep at scale** for F-class cases (needs GPU or overnight CPU batches).
5. **GPU/SSH access verified** (WhatsApp claims a box at 100.105.243.101 — unverified; no access attempted without owner say-so).

## 6. What you can honestly say when the one lakh lands

> "The V1 system is built and verified working on real indexed footage; the V2 label-first architecture the client demanded is designed and under contract; the full research base, query catalogue, and provider stack are in place; and production indexing starts the moment the authorized corpus arrives. What remains is build-out against a written contract with measured eval gates — not research."

That is a true sentence today. "The product is complete" is not — and saying it would break the first time the client asks for a sparkling-teeth query on a film we don't have rights to.

---

## 7. L2 verification addendum — 2026-12-28 10:40 IST

Added after re-measuring every claim above against disk and HTTP. Full evidence: `02_memory/events/2026-12-28_1040_l2_verification_fleet_dark_tb_v2_d1_scope_and_caption_join_gap.json`.

**Nothing in this addendum changes the answer in §6.** It tightens three claims that were stated more favourably than the disk supports.

| Claim as written | What the disk shows at 10:35 IST |
|---|---|
| §2.1 "Now dispatching its L0 build wave (D3 filter engine first)" | The build wave produced **D1 only**. `backend/tb_v2/` holds `__init__.py`, `migrate.py`, `schema.py`. **D2–D7 do not exist.** `L0-B` ended on a provider 429; zero executors are live. |
| §1.6 / §4 "VLM caption sweep at scale" pending | The sweep **finished**: 561 real `qwen2.5vl:7b` captions. But caption paths (`data/frames/<video>/`) cannot join to the V2 index paths (`data/frames_local/rwx_dan_manges/`) — **zero joinable rows**. The work is real and currently unreachable through the V2 query path. |
| Event log "full suite 92/92 (90 pre-existing + 2 new)" | The suite collects **93** tests today (90 + 3). The uncommitted D1 test **dropped** the two committed assertions (8 migration columns, `GRAMMAR_REGISTRY` structure), **no longer imports `tb_v2.schema` at all**, and mutates the staging fixture with no teardown. |

**Two further material findings:**

1. **The V2 staging index is a 14-frame fixture, not a migrated corpus.** `assets 1 / shots 1 / frames 14 / transcripts 14`, derived from the local 14-frame index — not from the sealed 180-frame baseline. Its frame captions are placeholders (`"Frame at 0.0s — static medium shot"`). Sealed baselines are verified byte-identical (`dd2dba8e…` / `9e1daf99…`), so nothing was damaged — but no real corpus has been migrated.
2. **One film is indexed twice under two asset ids.** `data/frames/rwx_dan_manges/` (62 files, `frame_000000.jpg`) and `data/frames/rwx-dan-manges/` (13 files, `000000.jpg`), zero filename overlap, both captioned as separate videos. This double-counts one asset and worsens the known **44% near-duplicate** rate. Its rights status is unverified in `rights_flags` — that call belongs to `L1-B`, not L2.

**Production is healthy and was never touched.** Theme A `200/200/401`, `TA-V1.3`, gated. Theme B `200/200/401`, `uptime_sec 398280.4` — the `2026-12-23 19:57:02 IST` start to `10:35:02 IST` is 398,280 s exactly, drift `0.4 s`, **zero restarts**.

**The binding constraint is unchanged and is not L2's to close:** `orca agent list` shows 13 sessions, 12 `done`, 1 `working` (L2 itself) — **zero live project workers**. L2 may not revive or spawn project executors. Until an executor runs, D2–D7 cannot be built and no eval gate can be measured.
