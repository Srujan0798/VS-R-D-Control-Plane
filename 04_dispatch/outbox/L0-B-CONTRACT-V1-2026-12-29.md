# L0-B Contract V1 — ZEE Theme B Video RAG / Content Intelligence

Issued by L1-B, 2026-12-29. Executor: fresh L0-B Codex worker in ZEE. This contract implements L1-B-CONTRACT-V1-2026-12-29.md (SHA-256 `2ad5458a6435d1497394d500cc871b40cd997240e59dfb85b65dc83ba3c9dbfc`). L0 owns final worker split, execution, model routing, integration and tests; report once to L1-B when the complete version is ready.

## Hard rules

No fabricated shot refs, timecodes, identities or story events; abstain and expose uncertainty. Enforce G-PHI. Never print credentials. No external contact with Vinay, Nilesh or Harshil. No git push, destructive action, production cutover or rollback. Do not initialize git. Preserve source originals. Every claim must be reproducible by command/output or explicitly `NOT MEASURED`. No production full-film indexing without rights-cleared assets and owner authorization. Never use 8102 for LOCAL_INSTANCE_EVAL; it is production. Shared GPU host is high-load; heavy jobs require authorization. Model routes only from contract §5; Qwen4 is batch-only, never interactive; OpenRouter and listed dead models are forbidden.

## Scope and acceptance

Deliver one evidence-complete v1 under `ZEE/outputs/l1b/v1_2026-12-29/`, all file writes attributable to lanes. Preserve the V1.3 baseline and V1.4 eval-integrity defects. Full-film metrics remain `NOT MEASURED` without authorized full-title gold data.

**Task 0 / ingest.** Inventory specified Downloads inputs; copy, never move/delete originals; SHA-256 every source; extract WhatsApp text; transcribe calls using local-only ASR with model/version and uncertainty; probe supplied videos (duration, codec, frame rate/timebase, audio streams, hash); maintain manifests. Do not send content to hosted models. If missing, report exact absence and exit code. G-PHI screen before processing.

**A / taxonomy.** Produce 100+ realistic queries categorized literal, character, emotional, cinematic, narrative; 50+ searchable elements; map each query/facet to indexed layers, needed evidence, language scope and failure/abstention. Include indexing design derived from requirements. Reproducible count/validation command.

**B / deterministic label and graph architecture.** Define versioned label schema, provenance/confidence, entity resolution, shot/scene/event graph, deterministic filter recipes and query decomposition. Walk a concrete emotional-filter path and club filters for fighting/city scenes; no query-time generation substitutes for indexed evidence. Define corrections and downstream invalidation.

**C / gap and competitor teardown.** Line-by-line map Content Intelligence + implementation plan + brainstorm against `tb_v1.4` and available local evidence. Reuse existing teardown `outputs/l1b/v1_2026-12-29/teardown` only after checking dispatch `ctx_88868060433e`. SceneSeek/Nilesh/Harshal internals are permission-gated; compare observable service shape only. Never claim to have read their code, corpus or eval. Separate verified, reported and unknown.

**D / production design and eval.** Specify independent gold set and reproducible metrics: Recall@10 relative gain ≥20%; temporal IoU ≥0.7 on ≥85% top results; emotion agreement ≥ human inter-annotator agreement; p95 <800ms; indexing cost within owner-approved budget; editor task time ≥40% faster in a controlled pilot. For each include denominator, data split, command, artifact hashes, measured result or `NOT MEASURED`. Preserve known V1.4 defects: empty unseen holdout, 0.4404 raw near-duplicate share, A5/A8 unrun, five judged-label errata, index identity/hash discrepancy; no repair by overwriting historical evidence.

**E / synopsis.** Design/build only on supplied authorized clips and evidence. Emit exact 200/400/500 character outputs, verify character counts with a command, cite supporting intervals/records, abstain on unsupported story claims. If evidence is inadequate, output a clearly marked fixture/example or `NOT MEASURED`, never present it as a real episode synopsis.

**Version integration.** Include service boundaries, shared versioned evidence store, PTS/timebase-safe temporal identity, rights-before-ranking, model lineage, async/idempotent per-stage retries, human review for ambiguous/high-impact outputs, UI/playback acceptance, migration/rollback design (no execution), dependency/config inventory, security review and complete runnable evidence. No decorative UI work.

## Worker lanes and commands

Start 5–10 bounded workers in the ZEE worktree. Suggested lanes: ingest, taxonomy, graph, teardown, shot-index (authorized local videos only), eval, synopsis, market, red-team. Each worker owns only `outputs/l1b/v1_2026-12-29/<lane>/` and its spec in `04_dispatch/v1_2026-12-29/`; no shared source edits. L0 decides final split and stops unnecessary lanes. For each worker, create a spec first, then start exactly with:

```sh
orca orchestration worker-start \
  --from orca_session_id:<L0-B-session-id> \
  --worktree 'id:0be1b546-b20d-4a63-93ce-230627bacaba::/Users/srujansai/Desktop/ZEE' \
  --agent codex \
  --task-title 'TB-V1 <lane>: <bounded outcome>' \
  --spec-file '/Users/srujansai/Desktop/ZEE/04_dispatch/v1_2026-12-29/<lane>.md' \
  --json
```

Record each returned dispatch/task/worker ID. Prove actual execution using `orca worktree ps` and `orca orchestration worker-show --dispatch <id>` (check CLI help for exact selector); report roster as observed, never planned. L0 starts fresh as Codex using the exact command from §8.1 of the governing contract, then monitors the 5–10 worker target. If L0 has not started workers within ~20 minutes, L1 sends one bounded handoff to `dispatch:<L0-dispatch-id>`.

## Skills to name/use in every worker spec

Select 10–15 that fit each lane; record actual paths and whether loaded. Do not claim uninstalled tools were used.

1. ECC `deep-research` — source-backed methods research.
2. ECC `market-research` — current product/market evidence.
3. ECC `search-first` — inspect existing artifacts before building.
4. ECC `iterative-retrieval` — retrieval design and candidate recall.
5. ECC `eval-harness` — executable metrics and gold-set discipline.
6. ECC `benchmark-methodology` — fair baseline/ablation comparisons.
7. ECC `verification-loop` — reproduce claims before completion.
8. ECC `cost-aware-llm-pipeline` — cascade and per-hour cost accounting.
9. ECC `continuous-agent-loop` — bounded iterative work and stop conditions.
10. `graphify` — build/inspect project knowledge graph.
11. Hack7 harness under CP `09_hack7_adaptation/` — controlled workflow/evidence pattern; inspect before claiming use.
12. `re0-loop` — required loop discipline; locate and record exact path before use.
13. `factchk` — distinguish sourced facts from inference.
14. `mandela` — leakage and evaluation integrity audit.
15. ECC `competitive-platform-analysis` — competitor evidence boundaries.

For market lane, additionally evaluate Agent-Reach and last30days; Karpathy skills and gbrain are optional only after locating/cloning into `ZEE/_shared/tools/`, recording commit hash. Never put these in CP. No secret-bearing tool configuration.

## Commandment and return

Every artifact must survive adversarial reproduction: command, exit code, path, hash, measured number or `NOT MEASURED`. L0 kills weak/fabricated/unnecessary outputs and starts a scoped variant; stop unnecessary workers. No padding. Red-team must challenge every lane. A red-team failure blocks v1 return.

Return one complete package, not progress fragments: lane outputs; source manifest; roster/dispatch proof; commands/exits/hashes; metrics and limitations; blocked owner decisions; V2 proposal. L1 accepts only after reproducing key counts/hashes/commands. Do not message L2 until L1 writes `05_returns/zee/L1-B-RETURN-V1-2026-12-29.md` with evidence.
