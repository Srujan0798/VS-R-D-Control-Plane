# Owner Mastery Brief — Workspace Elite Control Plane (15 WEs) & Vinay Content Intelligence Architecture (2026-12-29)

`DOMAIN`: Media Content Intelligence (ZEE Theme B / Video RAG) + Agentic Control Plane Architecture (WECP / Hack7)
`TASK`: Build a buyer-defensible Content Intelligence architecture matching Vinay Gahlot's 3 specs (`O-1252`), outmatching the observable `sceneseek` stack on `vaultstackai`, operated through a self-governing 15-Workspace-Elite hierarchy (`O-1254`).
`GOAL`: Equip Srujan to explain every architectural trade-off directly to Vinay (CEO/CTO) without internal agent jargon, and to govern 15 Workspace Elites via evidence gates rather than manual babysitting.
`PILLAR STATUS`: `SOURCE_RECONSTRUCTED / IMPLEMENTED (v1 running in ZEE with 8 Codex workers; v2 drafting at L1-B; full-film metrics NOT MEASURED pending rights-cleared corpus)`.

---

## 1. Vinay's Content Intelligence Platform — What You Actually Need to Explain

### 1.1 The 5 Product Modules over One Shared Media Evidence Store
Vinay's `Content Intelligence .docx` (`00_SOURCE_VAULT/attachments/vinay_2026-12-28/Content_Intelligence_.txt`, 1,714 lines) frames the product as **one shared, versioned media evidence store** feeding **5 distinct modules**:

1. **Shot Search Engine** — frame-accurate shot retrieval across literal, character, emotional, cinematic, and narrative queries (100+ queries → 50+ searchable elements → derived search layers → index design, *never* the reverse).
2. **Character Intelligence** — face/voice/speaker identity resolution with explicit provenance and abstention when confidence is low.
3. **Story Intelligence** — shot → scene → event → episode narrative graph linking characters, locations, props, stakes, and plot dependencies.
4. **Emotion & Narrative Intelligence** — pre-computed emotion/stakes/spoiler tags (batch-only via `qwen/qwen4-35b-a3b` at ~155s/call, never interactive) stored as structured filterable facets.
5. **Synopsis Generation** — evidence-grounded summaries at **exact** 200 / 400 / 500 characters, citing supporting shot intervals and abstaining rather than inventing plot points.

### 1.2 Why Query-Time Generative Search Fails — Deterministic Labels + Narrative Graph
Vinay's exact critique (`O-1252`): *"the current methods are just generative ai methods / Which will never be much accurate"*.
- **Failure mode of naive RAG:** Sending raw captions/frames to an LLM at query time is slow (>10s), non-reproducible, expensive per search, and hallucinates scenes/timecodes.
- **Target architecture (Deliverable B):**
  - **Offline / ingest time:** compute versioned deterministic labels (shot ID, PTS/timebase-safe `[start_ms, end_ms]`, characters, objects/brands, sound events, camera motion, emotion tags) + store edges in a **narrative graph** (shot→scene→event, entity co-occurrence, causal sequence).
  - **Query time:** decompose user query → map to **structured filters + graph joins** → rank pre-indexed evidence → return exact playable intervals in **p95 < 800 ms**.
  - **Example 1 ("emotional scenes"):** *just a filter* (`emotion_label IN (...) AND confidence >= threshold`), zero LLM call at query time.
  - **Example 2 ("fighting scenes in a city"):** *clubbed filter + graph/LGM label* (`action_label = 'fight' AND setting_label = 'city'`, joined over adjacent shots within one scene node; rights-filter applied **before** ranking).
  - **Corrections & invalidation:** human override edits a versioned label edge and deterministically invalidates only downstream scene/synopsis records referencing that shot ID.

### 1.3 Vinay's 6 Exit Criteria (How We Know It Actually Works)
| Criterion | Target | Status (2026-12-29) |
|---|---|---|
| Shot-level Recall@10 | ≥20% relative gain over baseline | `NOT MEASURED` (requires independent unseen gold holdout) |
| Temporal IoU | ≥0.7 on ≥85% of top results | `NOT MEASURED` (`tb_v1.4` raw near-dup share was 0.4404) |
| Emotion agreement | ≥ human inter-annotator agreement | `NOT MEASURED` (prior blind emotion accuracy 36.7%, n=30) |
| Query latency (p95) | < 800 ms | `NOT MEASURED` on unified label+graph store |
| Indexing cost | Within owner-approved per-hour budget | `NOT MEASURED` |
| Editor task time | ≥40% faster in controlled pilot | `NOT MEASURED` |

> **Plain-English CEO rule (`O-1253`):** Never quote a retrieval number until the unseen holdout is non-empty, near-duplicates are handled, and the command reproduces the score. Saying `NOT MEASURED` is stronger than an indefensible demo percentage.

---

## 2. Observable Competitor Shape (`sceneseek`) vs Our `TB-V1` → `TB-V2` Path

On `vaultstackai` (`100.105.243.101`, RTX 5090 Laptop 24 GB — shared with our live services), Harshil/Nilesh's `sceneseek` is observed running as **decomposed per-service processes** (read-only observation; source/corpus/eval under `/home/harshil` and `/home/nilesh` are permission-gated and were NOT read):
- `listen` (`127.0.0.1:8205`), `speech` (`8201`), `judge` (`8202`), `sceneseek-worker`, `embed` (`11435`), `llama-server` (`8229`), Ollama, PostgreSQL (`5432`) — each in an isolated virtualenv on loopback.
- **Why this matters:** they implemented **process decomposition** (speech/embed/judge/worker separated from serving) rather than a single monolithic script.
- **How our v1 → v2 responds:**
  - `TB-V1` (running now, 8 Codex workers in `ZEE`): closes the **design & audit gap** — Task 0 ingest manifest (with G-PHI WhatsApp-ZIP guard), 100+ queries / 50+ elements taxonomy, deterministic label+graph schema, line-by-line gap teardown against Vinay's docs, honest exit-criteria protocol preserving `tb_v1.4` defects, 200/400/500-char synopsis assessment, market snapshot, and adversarial red-team review.
  - `TB-V2` (drafting in parallel at `L1-B`): executes **real runnable indexing, graph filtering, p95 latency, and char-exact synopsis tests** against the 4 authorized local MP4s (`big_buck_bunny.mp4`, `sintel.mp4`, `tears_of_steel.mp4`, `rwx_dan_manges.mp4`, never touching prod port `8102`) — closing the executable gap while rights-cleared full titles remain owner-gated.

---

## 3. How the 15-Workspace-Elite Control Plane (WECP) Runs Without Babysitting

- **Exact topology (`O-1254` / Protocol 22):**
  - **L2 (`VS R&D CP`)** hands the full pack to L1 once, then evolves the **8 Capability Elites (`WE-01..WE-08`)** — resolved from corpus: `WE-01` Hack7 Harness OS (`raw.md:91245`), `WE-02` Orca L1/L2 Supervision Topology (`raw.md:91245`), `WE-03` Ownership→CEO→Executable, `WE-04` Commercialization, `WE-05` Model Routing & Efficiency, `WE-06` Efficiency→Market, `WE-07` Graphs & Loops→Market, `WE-08` Production-Level Commercialization.
  - **L1 (`VS R&D CP`)** owns one **Project Elite (`WE-09..WE-15`)**, continuously grinds its full history back to its earliest anchor (`O-0568`, `raw.md:28473` for ZEE Video-RAG), issues `vN` to L0, and writes `vN+1` **while** `vN` runs.
  - **L0 (inside project workspace)** turns `vN` into 5–10 visible parallel worker lanes, enforces the **Commandment** (bet-your-life evidence, kill weak/fabricated outputs, spawn a variant, stop unnecessary lanes), and returns **once** when `vN` is whole.
- **Concrete hardening shipped 2026-12-29 (not prose):**
  - Machine-readable skill registry (`01_portfolio/SKILL_CAPABILITY_REGISTRY_2026-12-29.json`, 38 verified paths across `~/.agents/skills`, ECC cache, `~/.config/opencode/skills`, `09_hack7_adaptation/`, and `/Users/srujansai/Desktop/South/harness/kb/recipes/w1-*`).
  - Secret-safe fleet + G-PHI + registry probe (`scripts/wep_control_plane_probe.py`) that drops `prompt`/`lastAsked`/`lastSaid`/`lastAssistantMessage`/`toolInput` from `orca worktree ps --json` so no prompt secrets leak into agent context, and blocks unpacked `MED-RX-05` images.
  - 5-tier history & backup miner (`scripts/wep_corpus_and_backup_miner_2026-12-29.py`) covering 1,254 `O-*` concerns, 14 Orca exports, 2,009 Paseo scopes / 110 non-PHI transcripts / 4,028 binary backup manifest entries, 132 Hermes files, and 27 call records (62 secret redactions, 0 leaked hits).
  - Hourly Orca automation (`5994cbb9-7417-44a2-a63b-85bde5c7d6a3`, `:20` IST) preventing the 3 prior fleet-collapse failures.
