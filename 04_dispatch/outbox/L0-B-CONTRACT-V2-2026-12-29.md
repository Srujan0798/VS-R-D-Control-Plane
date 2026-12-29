# L0-B Contract V2 — runnable local shot search, evidence graph and synopsis

**Issuer:** L1-B, ZEE Theme B. **Executor:** current L0-B dispatch `ctx_af1a298e200b`. **Status:** draft ready for dispatch after L1 verifies and accepts V1. This is not authorization to start before the V1 return gate. **Scope:** local/offline prototype and reproducible evaluation on the four owner-authorized files listed below. No service cutover or production work.

## 1. Inputs and hard boundaries

Read the accepted V1 package and its red-team findings first. Incorporate all red-team fixes; maintain a trace table from each finding to code/test/artifact. Do not import medical content. Do not inspect the duplicate WhatsApp ZIP or its medical members. Preserve historical evidence and source originals. No credentials, external contact, git initialization/push, destructive action, production endpoint, cutover or rollback.

Only these media paths are in V2 scope:

```text
/Users/srujansai/Desktop/ZEE/video_finder/data/videos/big_buck_bunny.mp4
/Users/srujansai/Desktop/ZEE/video_finder/data/videos/sintel.mp4
/Users/srujansai/Desktop/ZEE/video_finder/data/videos/tears_of_steel.mp4
/Users/srujansai/Desktop/ZEE/video_finder/data/videos/rwx_dan_manges.mp4
```

Before processing, check existence, file type, byte size, and SHA-256; record results and rights/access basis from the supplied authorization. Stop on unexpected files or medical material. Never use `127.0.0.1:8102` (production). Do not start GPU-heavy jobs on `vaultstackai`. Run CPU/local-only by default; any GPU/provider use needs owner approval.

### 1.1 Verifiable Asset Authorization & Provenance

- `big_buck_bunny.mp4`, `sintel.mp4`, and `tears_of_steel.mp4` are Blender Foundation Creative Commons open-movie fixtures (CC-BY 3.0/4.0) already present at `/Users/srujansai/Desktop/ZEE/video_finder/data/videos/`; they were used in TB-V1.2–V1.4, with corpus evidence at `outputs/l1b/tb_v1.3/eval/corpus_dump_v13.json`.
- `rwx_dan_manges.mp4` is an owner-ingested local engineering-talk fixture at the same directory, copied from `downloads_migrated`.
- The coordinator's 2026-12-29 instruction explicitly authorizes local offline probing, shot indexing, label/graph building, query benchmarking, and fixture synopsis generation on these exact four files. Treat all four strictly as local pipeline fixtures, never as a full-title Hindi serial client corpus. Preserve all unrelated files and do not use any production API or index.
- Before probing, verify these exact four paths and compare the first three to the referenced V1 corpus dump. Record path, byte count, SHA-256 and authorization reference in the manifest. For `rwx_dan_manges`, record the coordinator directive as local engineering-fixture authorization. This is fixture authorization only; it does not authorize public/production access or claims about rights outside these files.

## 2. Version outcome

Deliver runnable local code, tests and a reproducible report that turns V1’s taxonomy, deterministic labels/graph/filter design, shot-index plan and synopsis design into a working staged implementation. Keep five capability surfaces—Shot Search, Character Intelligence, Story Intelligence, Emotion & Narrative Intelligence, Synopsis—over one versioned evidence store. Derived indexes are rebuildable projections, never independent truth.

Use original PTS/timebase, frame index, canonical PTS, display time and source-media hash/version. Never derive time from frame index divided by nominal FPS. Each evidence/claim stores source interval, method/model version, config hash, confidence/uncertainty and review state. Identity corrections must invalidate/recompute appearances, graph events/relationships, search filters, synopsis claims and emotion timelines.

## 3. Work packages and acceptance gates

**V2-A: media and shot index.** Build a manifest over the four exact paths. Probe container/streams/timebase/duration; produce canonical media IDs and PTS-safe shot/frame records; add resumable, idempotent stages with separate visual/audio dependencies. Implement shot detection and preserve algorithm/version/config. Store citations from each record to media hash and source PTS. Repeated runs must be idempotent; an audio retry must not repeat a completed visual stage. No fabricated character, event, emotion or timecode.

**V2-B: taxonomy and deterministic query compile.** Import V1 taxonomy as versioned test vectors. Validate ≥100 queries across literal, character, emotional, cinematic and narrative classes and ≥50 searchable facets. Build a deterministic parser/compiler path from typed intent to parameterized filters over precomputed labels and graph relations. Unknown/low-confidence labels are three-valued (true/false/unknown), never silently coerced to false for completeness claims or true for retrieval. Show at least one query per category end to end, including emotional filter and a combined fighting/city/story graph query, with exact candidate provenance.

**V2-C: retrieval and p95 benchmark.** Implement local hybrid candidate generation (lexical, visual/vector if available, metadata/graph) and deterministic fusion/reranking with query/run/index/config hashes and a no-match/abstention path. Benchmark against a frozen local baseline on the same query set and four assets. Report warm/cold p50/p95, sample count, failures, machine/runtime details, and per-channel/fused results. p95 target is <800 ms; never state pass unless command output reproduces it. If gold/relevance labels are insufficient, retrieval quality is `NOT MEASURED`; no fixture benchmark is presented as full-film quality.

**V2-D: synopsis.** Generate 200/400/500-character outputs from a structured evidence-backed episode/asset fact sheet. Count Unicode code points under one documented rule; assert exact length in a command. Every factual clause cites evidence records/intervals. Unsupported plot claims cause abstention/review. Test deterministic behavior and all three exact lengths using the four authorized local files; label outputs as local-fixture outputs, not episode/full-title acceptance.

**V2-E: validation and release report.** Add automated tests for manifest/path allowlist, PTS/VFR correctness, idempotency/retry isolation, taxonomy/filter behavior, graph provenance, rights-before-ranking, abstention, correction propagation and synopsis counts/citations. Run the complete local test suite and report exact command, exit code, counts, hashes and environment. Red-team all V1 fixes and V2 claims. Preserve V1.4 findings. Full-film Recall@10, temporal IoU, emotion agreement, indexing cost, editor time and language quality remain `NOT MEASURED` unless a valid independent gold set and approved budget/thresholds exist.

## 4. Required artifacts

Use `ZEE/outputs/l1b/v2_2026-12-29/{manifest,index,query,eval,synopsis,red-team}/` and `ZEE/04_dispatch/v2_2026-12-29/`. Provide:

- `manifest/assets.jsonl` with exact path/hash/probe/authorization reference (no credentials).
- schema and migration for a new staging store; never write to V1 accepted or production stores.
- executable pipeline/CLI, deterministic query/filter API and synopsis CLI.
- tests and frozen test queries/fixtures, with no persistent mutation of source fixtures.
- per-stage run manifest, logs safe for sharing, metrics report and V1-red-team-fix trace.
- exact skills/tools actually used, version/path/hash, model routes only if approved.

## 5. V1 red-team integration

Before implementation, read `outputs/l1b/v1_2026-12-29/red-team/` and its final review. For every finding record severity, disposition, fix commit/file (git is prohibited; use file/hash evidence), and regression test. A missing or unfinished V1 red-team report blocks V2 dispatch/acceptance. Do not silently close an issue because a lane wrote a file.

## 6. Market-research input for V2

The read-only Hack7 recipes have been mirrored into the ZEE worktree so sandboxed workers can open them. Consult these copies and preserve their provenance hashes in the V2 evidence manifest:

```text
/Users/srujansai/Desktop/ZEE/04_dispatch/v2_2026-12-29/hack7_recipes_readonly/agent-reach_RECIPE.yaml
/Users/srujansai/Desktop/ZEE/04_dispatch/v2_2026-12-29/hack7_recipes_readonly/real-agent-reach_RECIPE.yaml
/Users/srujansai/Desktop/ZEE/04_dispatch/v2_2026-12-29/hack7_recipes_readonly/last-30-days_RECIPE.yaml
/Users/srujansai/Desktop/ZEE/04_dispatch/v2_2026-12-29/hack7_recipes_readonly/karpathy-skills_RECIPE.yaml
/Users/srujansai/Desktop/ZEE/04_dispatch/v2_2026-12-29/hack7_recipes_readonly/real-karpathy-discipline-applied_RECIPE.yaml
/Users/srujansai/Desktop/ZEE/04_dispatch/v2_2026-12-29/hack7_recipes_readonly/gstack_RECIPE.yaml
/Users/srujansai/Desktop/ZEE/04_dispatch/v2_2026-12-29/hack7_recipes_readonly/real-gstack_RECIPE.yaml
```

Read-only only: do not modify South. Add a concise dated research appendix with query/source/date/link, evidence grade, implementation consequence and uncertainty. Prefer primary docs, maintained repositories, papers and actual user discussions; distinguish claims from reproducible results. Market research cannot override Vinay’s measured exit criteria or owner safety rules. No API/key-based external service calls. Integrate only findings that yield a concrete V2 change.

## 7. Required skill discipline

Use relevant installed ECC skills and Hack7 recipes, but report only skills actually opened/applied. At minimum: `ecc:deep-research` for source-backed research, `ecc:market-research` for market evidence, `ecc:iterative-retrieval` for staged retrieval, `ecc:eval-harness` for executable measurements, `ecc:benchmark-methodology` for matched comparisons, `ecc:verification-loop` for reproducibility, `ecc:cost-aware-llm-pipeline` for cost boundaries, `ecc:living-docs-governance` for versioned artifacts, `graphify` for evidence/relationship mapping, `factchk` for claim provenance, `mandela` for leakage checks, and the seven Hack7 recipe paths in §6. State missing skills as missing; do not install unapproved tools.

## 8. Reporting and stop conditions

L0 reports one complete V2 package to L1-B with all artifact paths, hashes, commands/exits, measured results and `NOT MEASURED` gaps. Stop and report a blocker for path/hash mismatch, rights ambiguity, G-PHI, unavailable dependency, unsafe GPU load, or a PTS inconsistency. No production endpoint. Do not dispatch V2 until L1 has verified V1 and sends this file as the next contract.

## 9. Mandatory Call 28 Hindi television alignment

Read and cite the canonical Call 28 Source Vault transcript listed in the L1 V1 contract. Shape V2 query vectors, character/relationship schema, perceived emotion/stakes tags and synopsis fixtures for Indian Hindi TV / Saas-Bahu serial episodes. Keep those fixtures on the four authorized local assets and label any non-serial asset as a pipeline fixture, not Hindi-TV evidence. Do not invent a Hindi serial corpus or claim Hindi/serial retrieval quality without authorized evaluated episodes. Review `Brainstorming_before_final_architecture.txt` and include an option-pruning table: proposal, evidence/reason retained or rejected, and consequence. Do not copy brainstorm options into the build without this review.

## 10. Owner-visible worker execution is mandatory (OpenCode failover)

L0-B remains open during V2. Start 5–6 parallel bounded children in ZEE with `--keep-open --agent opencode`, spreading `--model` across `nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b`, `nvds/nvidia/nemotron-3.5-super-vl-120b-a12b`, `freellmapi/auto`, and `nvidia|nvds/thinkingmachines/inkling-2-mini` so rate limits do not collide; use these lanes unless a written dependency rationale changes one: `V2-hybrid-p95-bench`, `V2-integration-cli`, `V2-hindi-tv-e2e`, `V2-variant-hardening`, `V2-red-team`. Each owns only its matching `outputs/l1b/v2_2026-12-29/<lane>/` and a per-worker spec at `ZEE/04_dispatch/v2_2026-12-29/<lane>.md`. Before returning `worker_done` to L1-B, L0 writes `outputs/l1b/v2_2026-12-29/V2_PACKAGE.md`.

Exact start form (record every returned dispatch/task/terminal ID):

```sh
orca orchestration worker-start \
  --environment local --keep-open \
  --agent opencode \
  --model nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b \
  --from orca_session_id:<L0-B-session-id> \
  --worktree 'id:0be1b546-b20d-4a63-93ce-230627bacaba::/Users/srujansai/Desktop/ZEE' \
  --task-title 'TB-V2 <lane>: <bounded runnable deliverable>' \
  --spec-file '/Users/srujansai/Desktop/ZEE/04_dispatch/v2_2026-12-29/<lane>.md' \
  --json
```
Retry order on quota/429/provider failure: `--model nvds/nvidia/nemotron-3.5-super-vl-120b-a12b`, then `--model freellmapi/auto`, then `--model nvidia/thinkingmachines/inkling-2-mini`, then `--model nvds/thinkingmachines/inkling-2-mini`. Never `--agent codex`, `--agent claude`, or CLI `antigravity`.

Verify with scoped `orca agent list --json` filtered to `workspace == "ZEE"`; emit only session ID, task title, and state, omitting `lastAssistantMessage`, `prompt`, previews and free text. All 6–8 V2 tabs must appear and remain open while the version runs. L0 records live roster evidence and does not count completed historical workers as active.

## 11. Model failover (OpenCode primary)

Primary runtime is `--agent opencode --keep-open --model nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b`. If a worker launch or turn fails on quota/429/provider error, L0-B immediately retries the same bounded lane in order: `--model nvds/nvidia/nemotron-3.5-super-vl-120b-a12b`, then `--model freellmapi/auto`, then `--model nvidia/thinkingmachines/inkling-2-mini`, then `--model nvds/thinkingmachines/inkling-2-mini`, preserving the spec, artifacts, and `--keep-open`. If L0-B itself fails, L1-B retries L0-B with that same route and keep-open setting. Do not route to `--agent codex`, `--agent claude`, or CLI `antigravity`; `openrouter/*` is excluded (0 credits); NVIDIA `kimi-k3.1-pro`, `minimax-m3.1-flash`, and `nemotron-3-ultra-550b-a55b` are excluded (504/404). Record the original failure, retry dispatch ID, actual runtime model/provider as reported by Orca, and result; never infer failover from configured settings alone. If the specified provider/model is unavailable or conflicts with then-current owner restrictions, stop and report blocker instead of silently substituting.

## 12. V1-to-V2 transition

The verified V1 return is mirrored into the ZEE worktree at `/Users/srujansai/Desktop/ZEE/05_returns/zee/L1-B-RETURN-V1-2026-12-29.md`, SHA-256 `faa96e1872d05b7d2f0dc2b35e8b8c5da5e1ab2efaf32ba7ea94153a5a73c496`; `test -f` from ZEE must exit 0. Do not dispatch V2 until L0 returns V1 and L1 reproduces V1's key counts, hashes, manifest and red-team status from disk. Then L1 writes and verifies the CP V1 return and immediately dispatches this V2 contract to the current L0-B. While V2 runs, L1 prepares V3. No upward status ping is required before the verified V1 return; safety and G-PHI escalation rules still apply.
