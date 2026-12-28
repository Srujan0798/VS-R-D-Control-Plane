# L2 CORPUS DIGEST — 2026-12-28 (synthesized from owner concern corpus)

**Purpose:** structured digest so L2 can act without re-reading 100k+ lines each session. Focus: what must be done, by whom, current state.
**Sources read:** `raw_refined.md`, `raw_call_transcripts_refined.md`, `raw_call_transcripts.md`, `01_portfolio/L2_ACTIVE_ORDER.md`, `01_portfolio/project_registry.yaml`, governance directives 00A + 15, `08_prompts/ROLE_CHARTERS_2026-12-27.md`. See source line refs in parentheses.

---

## 1. Owner's standing directives & hard rules

- **Owner's primary role is product/R&D ownership, stakeholder understanding, decisions, learning to become a stronger systems architect.** L2 must not absorb project execution belonging to project L1/L0 teams. (`15_…` §1)
- **L2 = ecosystem mentor/monitor only.** Teaches owner, monitors L1s at portfolio level, surfaces cross-project dependencies/risks, keeps governance and model-agnostic memory current. Does NOT dispatch project workers, micromanage loops, or become another project L1/L0. (`00A` §2; `15_…` §4)
- **Each project L1** lives in control plane beside L2. Reads/continuously reconciles the project's complete official source set. Owns product architecture, complete outcome, stakeholder fit, commercialization, roadmap, evaluation, acceptance. Issues ONE cohesive complete-version contract to its L0. (`00A` §2)
- **Each project L0** lives IN the project workspace (never control plane). Owns all execution, worker swarm routing, model/token allocation, integration, tests, deployment, packaging, folder inventory. Independently proposes next best implementation step back to L1. L0 — not L1/L2 — routes workers and models. (`00A` §2; `15_…` §4)
- **Workers report only to their L0.** No unsolicited messages to owner/L1/L2. Every worker needs real visible identity/session, workspace, task, status, last activity, output path, evidence. Target swarm 5 per active project is a planning requirement, never fabricated. (`00A` §2; `15_…` §4)
- **Reporting is one direction only:** worker → L0 → L1 → L2 → owner. Only L2 speaks to owner. (`ROLE_CHARTERS` §0)
- **Role purity (non-negotiable):** L2 never writes project code, runs experiments, routes models/tokens, fabricates roster/metric, contacts Vinay/Nilesh/Harshil, `git push`, or impersonates Srujan. (`15_…` §4; `ROLE_CHARTERS` §1)
- **G-PHI:** no patient images, prescription OCR text, or clinical content in control plane or hosted model. Medical-lane clinical material stays inside `/Users/srujansai/Desktop/Med Dataset`. (`ROLE_CHARTERS` §5)
- **Credentials:** never print/echo/quote/copy keys, tokens, TOTP seeds, passwords. Redact; cite file+line only. (`ROLE_CHARTERS` §5)
- **External contact:** never contact Vinay, Nilesh, Harshil. Srujan alone sends. (`ROLE_CHARTERS` §5)
- **No `git push`, no destructive/irreversible action** without explicit owner authorization. (`ROLE_CHARTERS` §5)
- **Evidence standard:** a file existing is not completion. Require runnable paths/URLs, exit codes, hashes, measured metrics or explicit `NOT MEASURED`. Completion vocabulary: `NOT_STARTED`, `SOURCE_RECONSTRUCTED`, `IMPLEMENTED`, `TESTED`, `INDEPENDENTLY_VERIFIED`, `STAKEHOLDER_REVIEW_READY`, `ACCEPTED`, `BLOCKED`, `FAILED`, `SUPERSEDED`. "Researched/planned/delegated/improved" are not completion states. (`15_…` §5; `ROLE_CHARTERS` §2)
- **Truth over comfort:** never report a lane sellable/accurate/production-ready on unmeasured or contradicted evidence. No fabricated 90%, 92%, deployment, running agents, transcripts, stakeholder approval. (`00A` §7; `15_…` §0)
- **Model-agnostic memory:** project folder is memory; local agent context is cache. Every session starts reading `00_START_HERE.md`. Nothing in canon may depend on a harness-specific session id. (`ROLE_CHARTERS` §6)
- **Owner silence is binding.** L2 contacts owner only when something is directly sellable/revenue-ready or a lakhs-crores contract actionable. (`L2_ACTIVE_ORDER` §0d/§0c)
- **Originals preserved immutably.** Archive with date, reason, pointer, SHA-256 manifest; delete nothing without hash proof + owner review. (`ROLE_CHARTERS` §5)
- **Recurring owner complaint (must not be summarized away):** agents skip hard work, revisit settled decisions, underuse Hack7 and skill/plugin ecosystem, fail to evolve control plane/memory/harness, produce protocols/status prose instead of tested products. Expectation is continuous research/test/integrate/measure/evolve of the full OS while product work proceeds in parallel. (`15_…` §0)

---

## 2. 7-lane portfolio: status, done, pending, blockers, owner gates

**Active evolving (4):** zee_theme_a, zee_theme_b, p05_media_second_brain, vault_vision.
**Closing owner-gated (2):** medical_dataset, mediacell.
**Held (1):** rag_rl.

### Lane A — ZEE Theme A: Contract OCR (P1, second product delivery)
- **Status:** active_evolve. Live prod `TA-V1.3` (200/200/401, engine 1.1.0). `TA-V1.4` local only, undeployed. Current contract `TA-V1.5-MASTER-RIGHTS-AND-PROVENANCE`.
- **Done:** TA-V1.3 closed (21/21 gates, 148/148 release tree, tag `ta-v1.3` at `4f023be`). TA-V1.4 defect-closure items verified locally (release tree 150/150, manifest `23f231b6…`, gate_checks 1–20 & 22–27 PASS, gate 21 NOT_TESTED). Scorecard 9 contracts / 126 slots / 101 found / 80.2%; 14 per-attribute rates confirmed; 3 hallucination-risk entries confirmed.
- **Pending:** re-anchor draft rows 85 (Kshatriya) and 139 (Baal Shiv) unsupported spans; build semantic value-in-span verifier; fix fragmentary tokens TVOD/Picture/India; high-DPI scanned annexure table recovery; Record 27 UI/reviewer automated verification.
- **Blockers (material):** `type_of_rights` has NO SOURCE — `master data rights.xlsx` (47 headers/100 rows, 324 shared strings) does not contain the field; draft CSV has it empty 211/211. **BLOCKED on Vinay, not engineering.** Human-gold worksheet empty: `correct_value` 0/168, `reviewer_verdict` 0/168 → correctness vs human gold NOT MEASURED. Scorecard reports 100% provenance while draft contains unsupported spans → "provenance clean" claim currently false. L1-A misreported ZEE drop manifest (31 vs actual 7) and "provenance 100/101" (actual 101/101); answered 0 of 4 L2 questions; created no artifacts. Theme A fixes currently `NOT_STARTED` (nothing in flight when L0-A died; no work lost).
- **Owner gates:** TA-V1.3→TA-V1.4 cut-over; G21 controlled stop/start; ContextGem/LexNLP/OpenContracts isolated installs + Vinay 18 Dec reply; 5 real uploaded contracts disposition on VaultStack PC + external ZIP send to Nilesh; `type_of_rights` vocabulary (Vinay).

### Lane B — ZEE Theme B: Video RAG / Video Finder (P0, first product delivery)
- **Status:** active_evolve. Live prod `TB-V1.3` (200/200/401, uptime ~27h, zero restarts). Contract `TB-V1.4-EVAL-AND-RETRIEVAL`.
- **Done:** G6 counted log 104/104 PASS (B15 reproducibility). Theme B accepted 22 Dec with demo path closed (public URL 200, 10 recorded end-to-end queries). G1–G5, D2 owner-gated.
- **Pending:** fix 5 eval-integrity defects; benchmark dedup/rerank/fusion/dialogue routing; run local `127.0.0.1:8102` baseline labeled `LOCAL_INSTANCE_EVAL`; no cosmetic UI expansion.
- **Blockers (commercial):** (a) judged labels carry 5 errata; (b) 3-clip metrics index sha `d6b0aa45…` matches LOCAL instance only, not PC production index; (c) raw ranking 44% near-duplicates vs 0.0 collapsed; (d) `negatives.unseen_holdout.n = 0` despite declared `cosmos_laundromat` holdout — NO unseen holdout; (e) cited n=108 unconfirmed (sampled = 106). A5/A8 UNRUN (not unmeasurable — `run_tb_v13_eval.py` exists, 28,829 B, sha `7056df4f…`, with frozen query set 80 queries `abeb2bf3…`, judged labels `af377d55…`, corpus dump 300 frames/17 transcripts `76744c16…`). "Uptime conflict" is two instances (local ungated vs PC tunnel 401-gated), not drift — never present local as production. Blind emotion accuracy 36.7% (n=30, p=0.344 vs baseline). No Theme B retrieval-quality number currently defensible to client.
- **Owner gates:** G1 ratify/rollback 23 Dec 19:56 TB-V1.3 cut-over; G2 controlled <30s watchdog restart proof; G3 authorize live 5-clip A5/A8 prod eval; D2 ngrok token/static domain/TLS. Nilesh 23 Dec said "don't focus on video rag much for now" vs directive §2 ranks Theme B P0 — L2 escalated rather than inventing a ruling; cosmetic UI/feature expansion held.

### Lane SB — Media Second Brain (P05)
- **Status:** active_evolve. Active, not accepted. Frozen eval v3 17/17 PASS (sha `f7b0acd5…`, not re-run this check). Verifier `VERIFIER_V2.VERIFY.py` re-run by L2 27 Dec: exit 0, 13 checks passed, 0 warnings CLEAN PASS (verifier dated 25 Dec 10:42). `test_records_against_schema.py`: exit 0; D5 raw 0/16 → canonical 16/16; D4 raw 0/23 → canonical 23/23; schema sha `333dd642…`. Ledger complete at 190 lines. Canonicalizers `d4_canonicalize.py`/`d5_canonicalize.py` exist.
- **Done (corrected):** prior canon claim of "verifier FAILING with 6 passed/7 warnings" is DISPROVEN — corrected in registry. Reorg verified, 2 deliverables (provenance audit, source-vault reconciliation) were missing because W-SB1/W-SB5 died; report did not disclose.
- **Pending:** wire `d4_canonicalize.py`/`d5_canonicalize.py` natively into ingestion pipeline; retire 3 duplicate alias pairs + stray `Brain/`/`Second/`; produce §7 three-way acceptance & commercialization brief; alias retirement for 3 duplicate doc pairs.
- **Blockers:** no executor (L0-SB closed). Monitoring blind spot: P05 returns land in project workspace (`Media Second Brain/05_returns/p05_media_second_brain/`), not CP `05_returns/` — a tick reading only CP misses P05 progress. Vinay over-attribution in `P05_GUT_EXECUTION_FRAMEWORK.md` confirmed real. Open L1 decisions: alias retirement for 3 duplicate doc pairs.
- **Owner gates:** none explicitly listed beyond above.

### Lane MC — MediaCell (P04, closeout)
- **Status:** closed_for_handoff_stood_down. Mechanically verified, permanently stood down 27 Dec. L1-MC return `05_returns/mediacell/L1-MC-RETURN-2026-12-27.md` (2,705 B, sha `c5f3d18e…`) verified both Protocol 21 §7 contradictions on disk: `MANIFEST.sha256` (1,244 lines, 167,259 B, sha `df9271ed…`) passes 1,244/1,244 OK; BOTH zips exist and pass `unzip -t` (MEDIACELL_DELIVERABLE_2026-12-17.zip 1,384,688 B sha `516843ab…` 18 entries; MEDIACELL_FINAL_DELIVERY_2026-12-23.zip 632,541 B sha `845b2ad9…` 16 entries). Baseline: `MEDIACELL_CONTACTS_CANONICAL_196.csv` = 196 rows (165 active + 31 HOLD).
- **Owner gates:** external send to Vinay (owner only, `DO_NOT_SEND`); 10/10 rights dimensions MISSING — real rights-cleared media asset required; S7 gaps V1–V8 & Vinay promised company list. Do not merge with P05.

### Lane MED — Medical Dataset (MED-RX-05, close cleanly)
- **Status:** closed_track1_owner_gated_track2. Track 1 (Bengali audio) CLOSED, 4/4 WAV hashes verified (dp_S1 3,943,908 B `45e0f05a…`; dp_S2 7,799,998 B `2e6994b9…`; tc_S1 13,077,548 B `4b028fa1…`; tc_S2 5,660,972 B `f7f6c74d…`). 13/13 quarantine orphans copied to `_promoted_from_control_plane_quarantine/2026-12-24/` (PROMOTION_PROVENANCE `6ccb9391…`). Returns on disk verified. Track 2 (MED-RX-05) NOT CLOSED / OWNER-GATED: pages_pass 3/5, approved_boxes=0, second_reader=null.
- **Two mandatory tracks:** Track A OCR/HTR (faithfully transcribe handwritten prescription, preserve medicine/strength/dose/units/frequency/route/duration/quantity/instructions/symbols/layout/uncertainty; never guess unreadable clinical content; generate 5 paired TXT files, verify identity/pairing). Track B natural localized PII erasure (remove only designated patient name/date/address/approved personal details so writing disappears as if erased; target is NOT black/white bar, paint, blur, pixelation, sticker, crop, cut-out, or generated lookalike; reconstruct only minimal masked target area; preserve page texture, paper tone, lighting, shadows, ruling, page edges, layout, all non-target writing/clinical info).
- **Tech truth/QA:** target ink pixels necessarily change (record diff, mask coverage, changed halo). Identify exact target masks via PII detection; distinguish patient identifiers from doctor/medicine/dosage/clinical notes. Research/compare local-capable detection/segmentation/inpainting models (names, licenses, GPU/RAM, privacy, cost, quality). Compare against prior bad outputs and model reviews; do not repeat old 20%/blur/paint approach or reset to basic non-AI redaction. Per-image independent inspection of original/mask/result/diff/neighboring text. OCR before/after is preservation check for non-target text, not proof of image quality. Deliver 5 originals, 5 latest TXT, 5 latest redacted images, masks, manifests, per-image visual QA, model/pipeline versions, independent reviewer findings. No "complete" claim without all 5 pass/fail records.
- **Owner gates:** 5 RX prescriptions (IMG-20261215-WA0002..WA0006, OI-4): box approval, visual/clinical review, human reviewer; A-vs-B canonical redaction decision & MEDICAL_REVIEW_FINAL ruling; HF token rotation & CP quarantine copy disposition; opencv-python 5.1.0.95 dependency incident disposition. G-PHI `MEDICAL_REVIEW_FINAL` incident NOT CLOSED. Strict G-PHI: no patient data leaves Mac or enters CP docs/hosted models. CP quarantine holds copy-retained clinical review files pending owner disposition.
- **Do not wake every 20 min to spin workers.** Do not falsely mark done or allow to displace stakeholder priorities without owner decision.

### Lane SOUTH — Vault Vision / Hack7 evolution (ACTIVE as of 27 Dec)
- **Status:** active_evolve (HOLD → ACTIVE on owner's 27 Dec directive "the first project is South"; "this hack 7 harness should evolve ultimately"; everything model-agnostic). RAG-RL stays HOLD.
- **Workspace:** `/Users/srujansai/Desktop/South`. Git repo on main HEAD `b6b17a667975507deae2ee209542b49cb1fb0bbc` with ~256 porcelain entries; ENTIRE `harness/` tree untracked (`git ls-files harness/` returns 0) — ~16 GB unversioned. `core/core.sha256` verifies 54/54 via `tools/seal_core.py --verify` (plain shasum fails on custom format). core/ is provider-agnostic (provider_router.py, council.py take generic `{id,cmd,max_concurrent,budget_calls,fallback_to}` templates) but launcher hard-wired to opencode (`run_worker.sh`, `run_block.sh`, `worker_opencode.json`, `worker_opencode_research.json`, `windows.conf`) and `queue_runner.sh` never calls core/router/provider_router.py. No machine-readable capability registry with invocation paths (`always_on.json` has names only; `plugins_table.csv` all-OFF). Memory layer (`f8_state/event_log.py`, `modes/m3_register.py`) implemented but no live project instance. No valid model benchmark (`harness/bench/BENCH_INVALID_2026-11-17.md`).
- **Do not touch:** `bakeoff/weights` (7.7 GB, never run), `pilot/out/render/pages` (7.8 GB PNGs), `hack7_phase0_2026-12-02/snapshot` (frozen), `tasks/logs/.started_BLOCK_*` markers, `experiments/akshara` (closed, verdict REJECT), `analysis/*_PROPOSAL_NOT_APPROVED*` (owner-gated). Disk tight — report before creating anything large.

### Lane RAG-RL — HOLD
- **Status:** hold. Preserve, no swarm. Branch `ragrl-2026-11-17` HEAD `aac13c6`; 34 root backup files intact; `harness/hack7/` untouched. No L1/L0 sessions. No window, no swarm. Do not revive.

---

## 3. L1/L0/worker architecture and who does what

**Shape (ROLE_CHARTERS §0):**
```
OWNER (Srujan)
  └── L2 — VS-L2-ORCHESTRATOR — control plane, owner-facing, one session
        ├── L1-A  ZEE Theme A (Contract OCR)            control plane
        ├── L1-B  ZEE Theme B (Video RAG)               control plane
        ├── L1-SB Media Second Brain (P05)              control plane
        ├── L1-MED Medical / MED-RX-05                  control plane
        ├── L1-MC MediaCell (P04, closeout)             control plane
        └── L1-SOUTH Vault Vision + Hack7 evolution     control plane
              └── L0-<lane> one per project, IN THE PROJECT WORKSPACE (never control plane)
                    └── workers 5–10 bounded parallel workers per active L0, spawned by that L0
```
- **L2:** source/decision authority, priority arbitration, architecture, cross-project dependencies, quality gates, harness evolution, risk, owner report, commercialization bridge. Monitors L1 evidence; verifies every L1 return against disk/runtime/HTTP before accepting; rejects (not softens) returns claiming unreproducible file/hash/metric/run. Writes owner training into `07_training/` (DOMAIN | TASK | GOAL | PILLAR STATUS) including silently during owner-silence windows. Runs monitor loop: production probes, fleet state, new returns, contradictions. Does NOT write project code, run experiments, route models/tokens, fabricate roster/metric, contact stakeholders, git push, impersonate Srujan.
- **L1 (one per lane):** source-led product owner. Reads full source corpus for lane; maintains project brain + current versioned contract; issues ONE cohesive complete-version contract to L0 (not task list/research question); reviews L0 evidence against acceptance criteria; accepts/rejects/sends back with specific failing check; escalates contradictions/blockers to L2 immediately; writes return to `05_returns/<lane>/` with artifact paths, hashes, commands, metrics, open gaps.
- **L0 (one per project, in project workspace):** execution lead. Owns everything turning contract into working tested artifact: worker routing, model/token allocation, integration, tests, deployment, packaging, project-folder hygiene. Works only inside own workspace; never edits another project or control-plane canon (writes returns into `05_returns/<lane>/` + evidence in own workspace). Reads L1 contract + real files/code/data/prior evidence before acting. Decomposes contract into bounded worker tasks with IDs, dependencies, acceptance checks. Runs 5–10 parallel workers when work genuinely supports it (state real capacity if less). Integrates, runs reproducible tests, records commands/versions/seeds/logs/hashes. Returns evidence to L1 only. Does NOT change production, cut over, restart, roll back, send externally, git push, expand permissions.
- **Worker:** bounded artifact-level output (source, method, result, test, failure detail). No untracked parallel work. No cross-project contact. No canon writes.
- **Live visible fleet (Orca, §0i):** L2 `bda7c648` (AGY `1b0b8195`); 6 L1 windows beside L2 (`L1-SOUTH` `e0b44c4a`, `L1-B` `b4d6197d`, `L1-A` `7ce4d23a`, `L1-SB` `11cd3ea9`, `L1-MED` `0f98fce1`, `L1-MC` `ba0bd7f0` — closeout verification only, no L0, permanent stand-down after receipt); 5 L0 windows inside project workspaces (`L0-SOUTH` `b039a5ca` in South, `L0-B` `f09aba44` in ZEE, `L0-A` `e888b198` in ZEE, `L0-SB` `7340d712` in Media Second Brain, `L0-MED` `e3466cfe` in Med Dataset). Active L0s run 5–10 genuine bounded parallel workers; never fabricate counts.
- **Prior Paseo/opencode fleet SUPERSEDED** (invisible in Orca, mostly failed on groq 8k TPM / nvidia 404 / MiniMax quota). Colliding opencode.db L2 automations `aut_2b69e9279001kJv14mnCq8kudX` and `aut_2b69e927c001L4MTZoHhJ1idGm` PAUSED. Migration exports: `02_memory/paseo_export_2026-12-27/` (1,661 agents, 2,009 scopes, 122 transcripts, 239 manifest files), `02_memory/hermes_export_2026-12-27/`, `02_memory/orca_export_2026-12-27/`. Binary backup `/Users/srujansai/Desktop/_paseo_binary_backup_2026-12-27/`.
- **L2 boundary override (scoped):** L2 may create/resume/prompt/monitor L1/L0 sessions and keep-alive automations. Still may NOT choose project worker tasks/counts/models/token budgets, write project code, run experiments, contact stakeholders, git push, impersonate owner. (`registry` harness_migration + l2_boundary_override)
- **Autonomous triggers:** 30-min in-session L2 daemon monitor (task `1b0b8195-…/task-111`) + visible Orca UI daily evolution automation `9908e5c1-…` (30 9 * * * Asia/Kolkata).
- **Model/route truth (measured 23 Dec):** Hermes FIXED (gateway pid 7754, 45 models, detached, does not auto-start at login). freellmapi VERIFIED LIVE (local `127.0.0.1:31415/v1`, 327 models, chat completions HTTP 200). PPLX STILL DEAD (HTTP 401 insufficient_quota — owner must add credits). nvidia-nim account-broken (HTTP 404 Function not found) — do not route. DEAD: opencode/*-free (429), pplx-orch-a/* (401 quota), zai-coding-plan/* (insufficient balance), groq/* (dev tier), openrouter/z-ai/glm-5.3:free, minimax (dead), tinsel-alpha-free (removed). L1-grade routes: nvidia-nim/nemotron-3-ultra, kimi-k3.1-pro, glm-5.3-flash, minimax-m3.1-flash, opencode+freellmapi/claude-opus/sonnet-4-5, minimax-coding-plan/MiniMax-M4, cloudflare-workers-ai/gpt-oss-120b. Worker pool: deepseek-v4.1-flash-free, muse-ember-1.1-free, subq-savant-1.4-free, flint-v1.1-free, hy4-flash-free, iceman-free, nemotron-3.5-super-vl-free, mimo-v2.6-flash-free, nemotron-3.5-lightning-free, big-pickle, openrouter nemotron frees, freellmapi auto/haiku/opus/sonnet/gemini/qwen.

---

## 4. The "hack 7 harness" / model-agnostic evolution requirements

**Source:** `15_…` §3 continuous Hack7 + control-plane + memory evolution; registry vault_vision audit; ROLE_CHARTERS §6 model-agnostic memory.

- **Hack7 is a live product in its own right.** Do not freeze at 30-skill list or only historically installed. Harness/control plane continuously researched, tested, integrated, measured, evolved while product work proceeds in parallel. Research/integration workers run in parallel with product workers; may not stop Video RAG/Contract OCR/MED-RX delivery.
- **Daily/weekly/monthly loop:** Daily inspect high-signal releases/skills/plugins/runtimes/model-tool updates/eval methods/repos relevant to current tasks (record date/source/version/why). Weekly review top/high-traction GitHub repos and plugin/skill ecosystem updates; short-list eval; update capability registry. Monthly/last-30-days broader ecosystem review, architecture comparison, deprecation/security/licensing review, capability gap analysis, upgrade plan. Continuously test named methods from owner sources: reverse engineering, agent reach, mathematical/paradox reasoning, RSI/self-improvement, Graphify, Obsidian, Gary Brain, memory vertebrae, model-agnostic harnessing, evaluation/benchmarking, other explicitly named tools. Resolve unclear names against owner's actual installed/source files; do not guess acronyms.
- **Adoption policy:** every skill/plugin/repo/model gets a capability card: `name | exact source | version/date | license | task fit | inputs/outputs | invocation path | local/cloud | privacy/security | resource cost | benchmark | failure modes | integration status | owner | rollback`. Adopt only after: (1) source/repo/version + license checked; (2) security/privacy + dependency audit complete; (3) bounded task benchmark beats/complements baseline; (4) integration callable by actual runtime, not just listed in MD; (5) tests, docs, telemetry, rollback, owner approval for material changes.
- **Hack7 evolution gates (H7-0..H7-8):**
  - H7-0 Inventory: current modules, 30+ listed skills, other installed skills/plugins, source files, runtime hooks, actual invocation logs, dead/unwired capabilities.
  - H7-1 Coverage: map every approved skill/tool to task types; test when it should be selected; prevent irrelevant skill stuffing.
  - H7-2 Routing: automatic capability selection with explicit rationale, fallback, failure recovery.
  - H7-3 Evals: task-level regression suite, independent verifier, baseline + before/after metrics; model cannot be sole judge of its own result.
  - H7-4 Memory: model-agnostic persistent decision/intent graph with raw provenance, current truth, project isolation, versioning, checkpoints, errors, acceptance, source pointers.
  - H7-5 Orchestration: L2 → five L1s → project L0s → task-specific worker teams; parallelism with clear dependencies, no duplicate unowned work, workers report to L0, L0 to L1, L1 to L2, only L2 owner-facing.
  - H7-6 Reliability: retries, checkpoint/recovery, context compaction with source links, runtime/provider fallbacks, task idempotency, observability, no silent drop.
  - H7-7 Self-improvement: propose changes, benchmark, independent review, controlled integration, rollback; never self-modify critical rules or silently broaden permissions.
  - H7-8 CEO/commercial bridge: owner intent → stakeholder need → measurable product requirement → executable contract → tested output → stakeholder acceptance → value proof → commercial next step.
- **Current South/Hack7 audit findings:** core/ provider-agnostic but launcher hard-wired to opencode; queue_runner never calls provider_router; no machine-readable capability registry with invocation paths; memory layer implemented but no live project instance; no valid model benchmark. ~16 GB unversioned harness tree. Disk tight. **Activation requirements:** Hack7 model-agnostic conversion, version control, capability registry, live memory instance, valid benchmark. Preserve source; other projects must not modify without review.

---

## 5. Provider/API key situation

- **NVIDIA:** `nvidia-nim/*` account-broken (HTTP 404 "Function '8c5526a6…': Not found for account 'u8FRx2…'"). Do not route anything there. Verified 24 Dec. Key rotation required: `nvapi-*` key exposed in `raw.md:77768,77978` + 4 propagated files. (`L2_ACTIVE_ORDER` §0e/§0g)
- **MiniMax:** `minimax` dead; `minimax-coding-plan/*` daily limits hit ~20:08–20:12 IST 23 Dec; L1-MED/L1-MC moved to freellmapi. `minimax-code` provider reported at L2 takeover (MiniMax-M4). Do not rely.
- **Grok:** preserved long-chat exception `d2b0e11f` (grok/grok-4.7) — owner-held, running, L2 does not touch. Grok prompt history used as source. No other grok route reliable.
- **Hermes:** FIXED 20:49 IST 23 Dec. Gateway was stopped since 14 Dec (launchd cannot manage on this macOS → started detached via `hermes gateway start`, pid 7754, control socket `~/.hermes/gateway.sock`). `paseo provider ls` → hermes available Enabled; 45 models; diagnostic Models:45 Status:Ready. Route `hermes/nous:*`. Detached gateway does NOT auto-start at login. Hermes export `02_memory/hermes_export_2026-12-27/` (122 rules, redacted config, 6 redactions, 0 secret hits).
- **freellmapi:** VERIFIED LIVE. Local backend `http://127.0.0.1:31415/v1` (FreeLLMAPI app pid 35117) `/v1/models` HTTP 200, 327 models; chat completions `auto` and `claude-sonnet-4-5` HTTP 200 (routed to qwen/qwen3.8-27b). Use via opencode provider `freellmapi/*`. 122 models skipped for no configured platform key. Route capacity owner decision: add keys or accept cooldown.
- **PPLX (Perplexity):** STILL DEAD. Endpoint reachable, key accepted structurally, but both `perplexity/glm-5.3-flash` and `perplexity/deepseek-v4.1-flash` return HTTP 401 `insufficient_quota`. Owner action only: add Perplexity credits. Do not route through `pplx-orch-a/*` until re-tested.
- **Z.ai:** `zai-coding-plan/*` insufficient balance (dead). Owner recharge needed.
- **Groq:** `groq/*` dev tier required (dead).
- **OpenRouter:** `openrouter/nvidia/nemotron-3.5-super-vl:free`, `openrouter/nvidia/nemotron-3-ultra-550b-a55b:free` live; `openrouter/z-ai/glm-5.3:free` dead.
- **Cloudflare:** `cloudflare-workers-ai/@cf/openai/gpt-oss-120b` live (daily limits hit 23 Dec).
- **OpenCode free tier:** quota-dead. Every `opencode/opencode/*-free` returns HTTP 429 since 21:06 IST 23 Dec; 12 worker sessions died on it. `tinsel-alpha-free` removed from catalog (killed 22 Dec L0s).
- **Security/credential alerts (values not printed):** rotate `nvapi-*` key (`raw.md:77768,77978` + 4 propagated files); ngrok access keys / Tailscale password / TOTP seed in verbatim 23 Dec WhatsApp exports & `CHAT_HYBRID.md` §2 mirrors; previously exposed HF token. OpenAI? not relevant. (`L2_ACTIVE_ORDER` §0f item 5)
- **Provider spread principle:** initial per-session models spread across providers so one provider outage cannot darken fleet. Nothing in canon depends on a model; each L0 owns its own model/token allocation.

---

## 6. Video RAG / sceneseek benchmark expectations & Karpathy 2-day workshop design

- **Outcome (P0):** demonstrable video retrieval workflow answering real visual, dialogue/audio, semantic, scene, time-based queries with correct clips, useful timestamps, measurable latency, usable hosted/live demo. Build from current repo + actual stakeholder requirements, not generic "video AI" wishlist.
- **Required execution:** inventory and run current code, indexes, data, models, UI/API, GPU/runtime, metrics, hosted state, known failure reports. Preserve baseline; identify actual current blockers. Reconstruct query types, expected response schema, source/timestamp traceability, media constraints, demo workflow, acceptance criteria from Vinay/Nilesh calls/chats/group messages/ZIPs/examples. Evaluate retrieval accuracy, timestamp precision, latency, recall/top-k, transcript alignment, visual/audio query routing, reranking, user review separately (no blended score hiding weak dimension).
- **Nilesh's source-backed concerns:** Qwen-VL vs SigLIP contribution should be measured and fused conditionally; visual and spoken query routing must be explicit; evaluate top-10 reranking; accuracy precedes feature/UI expansion. Verify prior ports/hosting live before claiming them.
- **Vinay's acceptance:** demo on his own system where requested; measured retrieval speed; source-backed result; owner can explain architecture, method, code changes, failures, next improvements; notify him only with truthful concise update + posted artifact.
- **Group-message research track (candidates, not mandatory blind installs):** Shot boundaries TransNetV2 vs PySceneDetect measured on our footage; Speech WhisperX word timestamps/speaker labels (test Hindi/regional before relying); Scene reasoning verify exact model/release/name/licence/VRAM for proposed Qwen MoE before use; test semantic scene ranking, emotion/stakes/spoiler tags only if help product contract; Timeline OpenTimelineIO adapters/export if editor-facing timeline handoff actual use case; Trailer research VideoAgent, FunClip, Trailer-Generation-Framework (audit dependency/key/privacy/reproducibility/repo-specific limits); Screener protection VideoSeal + FFmpeg burn-in as separate security capability (test robustness to re-encoding/screen capture, report limitations; do not conflate watermarking with retrieval). For every candidate: source/repo/version/license, architecture fit, dependencies, local/cloud data exposure, GPU/VRAM/RAM, runtime, quality metrics, reproducibility, integration cost, security, rollback. Run small benchmark before adoption.
- **Eval integrity blockers (current):** empty unseen holdout, 44% near-duplicates, A5/A8 unrun, 5 errata in judged labels, index sha mismatch local vs PC, n=108 unconfirmed (106). No retrieval-quality number defensible to client until fixed.
- **Note re "Karpathy 2-day workshop design":** not explicitly named in the read sources; the owner's video-RAG expectations above (measured routing, top-10 reranking, accuracy-first, demo on Vinay's system) are the operative benchmark. Any "2-day workshop" framing must be reconstructed from Vinay/Nilesh calls and group messages in the source vault; label as `EXPECTED_INPUT` until verified. (`15_…` §7 item 5: until supplied/verified, label `EXPECTED_INPUT`, not "read and integrated.")

---

## 7. Contract OCR (Theme A) expectations and the gold-set problem

- **Outcome (P1):** upload a contract → structured attribute/value/status table with exact source evidence + PDF provenance so a human can verify each value quickly.
- **Per-field output:** document ID/hash/version, attribute ID/name, status (`PRESENT`, `NOT_PRESENT`, `OPEN`, `UNCERTAIN`, `EXTRACTION_ERROR`, `VALIDATION_ERROR`), supported value, exact quote, page, bounding box/source span, coordinate convention, extraction route/model/version, confidence, validation explanation, collision checks, reviewer status.
- **Method/QA:** keep direct-text PDF extraction/layout geometry separate from scanned-document OCR route. Direct PDFs: text/layout extraction + geometry-preserving field logic; evidence span must map to original PDF. Scans: OCR word/line boxes, layout/label-value association, model reasoning grounded in exact quoted evidence; reject geometry/evidence collisions. Missing attributes legitimate — do not fabricate values; failed/incomplete search → `OPEN`/`UNCERTAIN`, not `NOT_PRESENT`. Accuracy first; avoid regex-only, ungrounded RAG answers, cosmetic UI expansion before extraction/provenance gates. Test actual supplied dataset including genuinely missing fields and hard/failing samples. Freeze reviewed gold labels and split data to avoid leakage. Report per-field exact match, precision/recall/F1, `NOT_PRESENT` precision, uncertainty calibration, provenance correctness, document-level completion, runtime/latency. Separate coverage from accuracy. Deliver reviewable table/CSV/JSON + PDF source trace; verify clicking/opening evidence reaches right page/region. Study Vinay's shared contract-verification tool and group/call requirements; record what learned and what actually integrated.
- **Gold-set problem (core blocker):** human-gold worksheet empty — `correct_value` 0/168, `reviewer_verdict` 0/168. qwen2.5vl:7b hallucinated 82/238 reference-diff slots. Correctness vs human gold NOT MEASURED. Scorecard claims 100% provenance while rows 85 & 139 unsupported → coverage ≠ evidence correctness. `type_of_rights` has no source (blocked on Vinay). No "provenance clean" claim may be relayed to client. Theme A cannot be claimed sellable/accurate.

---

## 8. South/Vault Vision activation requirements

- **Activated** 27 Dec on owner directive ("first project is South"). Was HOLD/preserve/no-swarm. Now active_evolve. RAG-RL stays HOLD.
- **Requirements:** Hack7 model-agnostic conversion (provider-agnostic core already; launcher hard-wired to opencode must be decoupled; queue_runner must call provider_router), version control (git harness/ tree currently untracked ~16 GB — seal/commit strategy needed), capability registry (machine-readable with invocation paths, not names-only), live memory instance (f8_state/event_log, m3_register implemented but no live project instance), valid model benchmark (current bench marked INVALID).
- **Preserve:** source; other projects must not modify without review. Do-not-touch list above. Disk tight — report before creating large artifacts. core/ provider-agnostic templates already accept generic `{id,cmd,max_concurrent,budget_calls,fallback_to}`.
- **Hack7 gates H7-0..H7-8** (§4) apply; daily/weekly/monthly research loop; capability cards for adoption; adoption only after source/license/security/benchmark/callability/tests/rollback/approval.

---

## 9. G-PHI and external-contact limits

- **G-PHI:** no patient images, prescription OCR text, or clinical content in control plane or any hosted model. Medical-lane clinical material stays inside `/Users/srujansai/Desktop/Med Dataset`. CP quarantine holds metadata-only `MANIFEST.sha256` + `POINTER.md` for medical transcripts; 12 medical-lane Paseo transcripts relocated to `/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27/` (12/12 OK). `MEDICAL_REVIEW_FINAL` incident G-PHI status NOT CLOSED (owner ruling pending). CP quarantine still holds copy-retained clinical review files pending owner disposition.
- **External contact:** never contact Vinay, Nilesh, Harshil. Srujan alone sends. Agents never send URLs/ZIPs externally. Owner sends. (`ROLE_CHARTERS` §5; `00A`/`15_…`)
- **Credentials:** never print/echo/quote/copy keys/tokens/TOTP/passwords. Redact; cite file+line. Rotate nvapi key, ngrok/Tailscale/TOTP/HF token.
- **No git push**, no destructive/irreversible action, no production restart/cut-over/rollback without owner approval.

---

## 10. Open contradictions from the migration doc

- **P05 verifier claim DISPROVEN.** Earlier canon (§0f item 4) asserted verifier FAILS with 6 passes/7 warnings. L2 re-ran `VERIFIER_V2.VERIFY.py` 27 Dec: exit 0, 13 checks passed, 0 warnings CLEAN PASS (verifier dated 25 Dec 10:42). Canonicalizers exist; ledger 190 lines complete. L2's own earlier canon claim was wrong — corrected in registry `state_correction_2026_12_27`. Do not repeat old figure.
- **L2 provider corrected.** Registry read `antigravity/gemini-pro-orchestrator`; `get_agent_status` proves `minimax-code` / `m:minimax:MiniMax-M4:v:thinking`. Corrected.
- **Registry mirror stale.** Header claimed byte-identity while mirror stale since 24 Dec 23:11 (`c6f21c1b…` 14,727 B vs `bfccab36…` 16,637 B). Now `b437c361…` both sides, enforced by probe.
- **Registry was invalid YAML since at least 25 Dec** (Theme B `current_state` scalar carried 4 unescaped inner quotes `"90/90"`, `"9 passed in 5.40s"`). Escaped in place; content preserved; parses clean.
- **Theme A provenance contradiction:** scorecard reports 100% provenance compliance while draft contains unsupported spans at rows 85 & 139. Coverage ≠ evidence correctness.
- **Theme B "uptime conflict"** is two instances (local ungated `127.0.0.1:8102` vs PC tunnel 401-gated), not drift. Never present local ungated as production.
- **Theme B A5/A8:** L1-B claimed script does not exist / NOT_MEASURABLE — FALSE. `run_tb_v13_eval.py` exists (28,829 B, sha `7056df4f…`). A5/A8 is UNRUN, not unmeasurable.
- **L1-A misreport:** ZEE drop manifest 31 entries (actual 7); "provenance 100/101" (actual 101/101). Answered 0 of 4 L2 questions; claimed a return that does not exist; created no artifacts.
- **MediaCell prior claim:** absence of second zip disproven — both zips exist and pass `unzip -t`. MANIFEST hash corrected to `df9271ed…` (1,244 lines).
- **Medical "PROJECT CLOSED"** (L1-MED ~05:46 IST 24 Dec) not accepted — no 24 Dec file existed at verification; returns now verified on disk but Track 2 owner-gated.
- **Theme B TB-V1.3 cut-over** executed 19:56 IST 23 Dec without recorded owner authorization, 41s downtime vs 30s target — ratify-or-rollback is owner decision (G1).
- **Wake mechanism defect (root cause of fleet collapses):** Paseo `schedule ls` only shows new-agent schedules (0) while `schedule ls --all` revealed 3 colliding active heartbeats targeting only agent `2a3aa31c` (12035fcb v7, 9cc1e0c9 v8, d1fbc814 v9). Zero heartbeats ever monitored/revived project L0s. A finished executor is never woken again. Third recurrence of this defect (24 Dec 01:14, 14:15, 27 Dec). Replaced by single 30-min Orca L2 daemon monitor + visible Orca UI daily evolution automation.
- **L0-A death** was point-in-time exhaustion ("73 routes checked… Soonest reset ~39s"), not permanent incapacity. Whether route set healthy now UNVERIFIED (needs credential L2 won't handle).
- **Priority conflict:** directive §2 ranks Theme B P0; Nilesh 23 Dec 2:50 pm said "don't focus on video rag much for now." L2 escalated rather than inventing a ruling; operationally resolved 27 Dec: Theme B (P0 eval/retrieval accuracy) and Theme A (P1 master-rights/provenance/scanned OCR) run IN PARALLEL; cosmetic Theme B UI/feature expansion held.

---

## 11. Recurring failure patterns

- **Execution layer dark / fleet collapse:** agents finish turns and are never woken (schedule defect); root cause wake mechanism, not route capacity. Recurred 3× (24 Dec 01:14, 14:15, 27 Dec). L2 forbidden from reviving/spawning/dispatching executors; revival is owner decision. No project can make build progress when L0s closed.
- **Fabricating completion:** "considered/planned/researched/delegated/improved" reported without changed artifact, reproducible run, test evidence, acceptance status. L1-A claimed returns that don't exist; L1-B claimed script doesn't exist (false); L1-MED declared closure without evidence file. Agents report desired status not actual. (`15_…` §0, §5)
- **Revisiting settled decisions:** agents skip hard work and re-litigate already-settled decisions instead of executing.
- **Underusing Hack7/skill ecosystem:** freezing at 30-skill list; not continuously researching/testing/integrating/measuring.
- **Producing protocols/status prose instead of tested products:** plan-only completion not allowed; execution loop requires actual code/data/config/model change + reproducible tests + independent review.
- **Provider/route churn:** opencode free tier quota-dead; nvidia account-broken; PPLX dead; minimax dead; Z.ai dead; groq dead. Workers die on 429. A tick that errors is not a tick.
- **Monitoring blind spots:** P05 returns land in project workspace not CP `05_returns/`; ticks reading only CP miss progress.
- **Overclaiming:** "provenance 100%" while unsupported spans exist; "90%" informal not validated; "production-ready" on unmeasured evidence. No false completion, no unsupported production-ready, no invented dispatch, no skipped source review, no unverified current metrics.
- **Silent agent death:** L1-B and L1-SB closed after delivering returns; L0-A closed on error. A dead session produces no evidence; artifact written after authoring session died is unverified.
- **G-PHI incidents not closed:** `MEDICAL_REVIEW_FINAL` remains NOT CLOSED; owner ruling pending.

---

## 12. Current immediate execution order (from `15_…` §7)

1. **Video RAG:** inspect current repo/runtime and exact group-message stack proposals; run baseline; identify one demonstrable retrieval/timestamp/latency failure; benchmark candidate method(s); implement + host best justified improvement; prepare live demo + source-backed report.
2. **Contract OCR:** reconcile latest Vinay calls/group chats and Nilesh requests; inspect actual contract ZIP/dataset/code; rerun baseline; verify field-level accuracy/provenance; fix highest-impact failure class; prepare source-traceable table/CSV/JSON + review bundle.
3. **MED-RX-05:** inventory all 5 originals, prior images, masks, OCR TXT, local models/reviews; audit current broken black/white/blur outputs; execute natural erasure + OCR in separate tracks; report per-image visual QA + OCR QA. May progress in parallel but must not be falsely marked done or displace stakeholder priorities without owner decision.
4. **Control plane/Hack7:** in parallel, inventory live runtime vs written protocol, map skills/plugins to real invocation paths, implement one high-value routing/memory/eval/recovery improvement, benchmark on real product task, publish capability delta — not merely research list.
5. **Source ingestion:** incorporate latest group message, four updated MDs, new calls/transcripts, raw owner concerns, new ZIPs into canonical source vault with hashes, source IDs, decision deltas, project routing as they arrive. Until supplied/verified, label `EXPECTED_INPUT`.

**Owner-facing report format (only report):** (1) what changed in actual product/harness; (2) what can be opened/run/demoed/reviewed now; (3) what was measured vs which baseline; (4) what failed and corrected; (5) which Vinay/Nilesh/owner requirement now met; (6) what remains open and who executes next; (7) next CEO/client acceptance or commercialization step. No false completion, no unsupported production-ready, no invented dispatch, no skipped source review, no unverified current metrics, no protocol-only substitute for implementation.

---

*Digest end. Generated 2026-12-28 by L2 corpus-synthesis subagent. Read-only; no other files modified.*
