# Workspace File Manifest & Reorganisation Proposal — 2026-12-22

> **Execution note (2026-12-22):** a conservative subset of the safe-to-archive list (33 clearly useless/duplicate `.md` files across Media Second Brain, Med Dataset and mediaCell, 1.62 MB) was moved move-only into per-root `_archive_2026-12-22/` folders with SHA-256 manifests. See `06_reports/2026-12-22_VARIANT_MD_ARCHIVE.md`. All other candidates remain unmoved pending owner confirmation.

> **Execution note (2026-12-23):** owner approved the safe-to-archive list. 27 entries (39,130,883 bytes) from the safe list were moved move-only to per-root `_archive_2026-12-23/` folders with SHA-256 manifests; see `06_reports/2026-12-23_SAFE_ARCHIVE_REPORT.md` and `2026-12-23_SAFE_ARCHIVE_MANIFEST.json`. High-impact candidates remain unmoved; `RAGRL/engine/certify_v2.py` was excluded because tests import it.


**Scope:** `/Users/srujansai/Desktop/{VS R&D CP, ZEE, Med Dataset, Media Second Brain, RAGRL, South, mediaCell, MEDICAL_REVIEW_FINAL}`
**Method:** read-only `find`/`du`/`ls`/`stat`/`md5` + header reads. Nothing was moved, renamed, edited or deleted. Excludes VCS internals and caches (`.git`, `.venv*`, `.playwright-mcp`, `.pytest_cache`, `.ruff_cache`, `node_modules`, `__pycache__`) from per-folder counts; total sizes use `du -sh` and total file counts use raw `find`.
**Rule used:** "purpose" is taken from README/AGENTS/index/status text where present; otherwise marked *unclear (no README)*. Variant verdicts: **SAFE** = self-declared superseded or byte-duplicate with no live reference; **CONFIRM** = referenced, evidence-bearing, or owner-sensitive.

---

## 1. Root-level inventory

### 1.1 `VS R&D CP` — Control Plane (823M, 4,549 files; local git, no remote)
| Item | Files | Size | Purpose (source) |
|---|---:|---:|---|
| `00_governance/` | 44 | 729K | Protocols/contracts; `CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/` (8), `ARCHIVE/{PROTOCOLS_2026-12-21_RETIRED, ROOT_LEGACY_2026-12-22}` |
| `00_raw_collection/` | 24 | 10M | Per-lane raw owner input collections (00 CP … 06 zee) |
| `01_portfolio/` | 20 | 741K | `CURRENT_LIVE_STATE.md`, `L2_ACTIVE_ORDER.md`, ledgers, `workspace_paths.yaml`, `project_registry.yaml` |
| `02_memory/` | 1007 | 506M | `events/` (206), `knowledge/` (210), `sources/` (580, 488M), `config_backups/` |
| `03_call_ingestion/` | 10 | 101K | Call ingestion protocol/schema, `inbox/`, `processed/` |
| `04_dispatch/` | 320 | 3M | `outbox/` (262 packets), `central/` (19), `provider_audits/` (8), registries, delivery log |
| `05_returns/` | 316 | 8M | Per-project returns: zee 69, rag_rl 70, vault_vision 54, medical_dataset 51, mediacell 32, medical 24, p05 8, hack7_loop 5, control_plane 3 |
| `06_eval/` | 7 | 101K | Independent-C review v2, evidence samples |
| `06_reports/` | 61 | 809K | Dated reports; `06_reports/README.md` is the package/role map |
| `07_templates/`, `07_training/`, `08_prompts/`, `09_hack7_adaptation/` | 1/1/7/7 | 111K | Templates, training note, bootstrap prompts, Hack7 spec |
| `SEND_TO_VINAY/` | 16 | 12M | Owner-review staging for Vinay package (README: intentional copy) |
| `VINAY_EMAIL_PACKAGE/` | 12 | 12M | Canonical payload tree for 2026-12-07 email |
| `_originals_received_2026-12-03/` | 32 | 63M | Raw received chats/audio + `Vinay/`, `_quarantine/` |
| `_staging_2026-12-07/` | 4 | 43M | Pre-MD024 zips + email text + OCR replay PDF |
| `research_notes/` | 24 | 14M | Mostly `intention_review/` snapshots/chunks |
| `scripts/` | 45 | 521K | CP automation/probes/validators (+`__pycache__`) |
| `_autonomy/`, `meetings_vinay/`, `reports/` | 4/2/0 | 76K/63K/0 | Checkpoints; Dec-9 meeting; **empty `reports/`** |
| Root files | — | ~25M | `00_START_HERE.md`, `AGENTS.md`, `CLAUDE.md`, `README.md`, `MANIFEST.sha256`, 2 zips (11M, 1M), `raw*.md` + 2 backups, `kimi-export…md`, handoff md |

### 1.2 `ZEE` — Theme A (Contract OCR) + Theme B (Video Finder) (72G, 65,590 files; **no git**)
| Item | Files | Size | Purpose (source) |
|---|---:|---:|---|
| `contract_ocr/` | 5497 | 4G | Theme A app: `backend/`, `frontend/`, `ui_backend/`, `docs/`, `tests/`, `samples/` (43M), `review/` (68M sample pack), `recovery_002/` (1.5G disk), `verification_tmp/` (47M), `candidate_attempt2/` (761K), `frozen_evidence/`, `hack7_adoption/`, `ui_verification/` |
| `video_finder/` | 3024 | 69G | Theme B app: `backend/`, `frontend/`, `tests/`, `data/` (27M), `docs/` (72K), `hack7/` (1.9M), `next_stage/` (**69G**, of which `hosting_verification/hack7_review/…/F9_DEPENDENCY_ADVERSARIAL.log` = 69G single log) |
| `outputs/` | 4432 | 271M | L2/L1 outputs: `l2_1423/` (265M), dated `theme_a_*`/`theme_b_*` runs |
| `handoff_nilesh_2026-12-17/` | 39 | 2M | Nilesh handoff zips + unpacked `theme_a/`, `theme_b/` |
| `_inbox_from_L1/` | 20 | 311K | `2026-12-18_1423`, `2026-12-22_TA-V1.2`, `2026-12-22_TA-V1.3` |
| `_inbox_from_L2/` | 33 | 644K | Protocols from L2 + `_superseded_protocols_2026-12-22/` |
| `.venvs/` | 889M | | Python env (outside counts) |
| Root files | — | <1M | `verify_final.py`, `verification_report.json`, `collision_adjudication_report.json`, `04_pc_service_and_sha256.txt`, `contract_ui_verification_patched.png`, `run_log…txt` |

### 1.3 `Med Dataset` — Medical Dataset Intelligence (6.3G, 37,349 files; git, only harness/config tracked)
| Item | Files | Size | Purpose (source) |
|---|---:|---:|---|
| `work/` | 5585 | 5G | Active outputs: `models/` 2.9G, `l2_1423/` 1.4G, `rx_redaction_benchmark_2026-12-22/` 363M, `synth/` 186M, `deid/`, `rx_real_from_reviews_2026-12-17/`, `rx_theme/`, `rx_clean_redaction_2026-12-16/`, `rx_fullpage_masked_2026-12-16/`, `rx_date_scope_2026-12-18/`, `rx_v6_geom_2026-12-18/`, `reviews/` (691), `scripts/` (269) |
| `harness/` | 664 | 22M | Agent law/board: `PASTES.md`, `BOSS_NOW.txt`, `STATUS.log`, `hack7/`, historical `w1..w9`, `evidence/`, `med_l0/` |
| `_inbox_from_L1/` | 108 | 5M | Packets + `reviews_2026-12-17/`, `reviews_2026-12-18/`, `vinay_prescriptions_2026-12-15/`, `reference_*` |
| `02_memory/` | 127 | 65M | Session source archive |
| `_autonomy/` | 47 | 15M | Checkpoints + `incident_evidence_2026-12-17_MEDICAL_REVIEW_FINAL_snapshot/` |
| `MEDICAL_FINAL_CLOSED_2026-12-17/` | 8 | 32M | Closed package: canonical W5/W6 ZIP, QA manifest, variant-2 docx + 4 wavs, closure report |
| `SEND_TO_VINAY/` | 5 | 29M | Dec-7 v1 audio package |
| `SEND_TO_VINAY_VARIANT2/` | 6 | 29M | Dec-14 v2 package + manifest |
| `research_notes/` | 8 | 9M | Session reconstruction |
| `graphify-out/` | 86 | 5M | Graphify cache |
| `medgemma_outputs/` | 16 | 1M | 2026-12-15 model outputs |
| `05_returns/`, `scripts/`, `CHECKPOINTS/`, `CP_SAFE/`, `_quarantine/` | 6/1/4/3/1 | ~48K | returns, one script, RX-W4/W5 checkpoints, W5 review states |
| Raw source dirs | 4 | 11M | `Doctor Patient Bengali/` (2), `Patient Followup Bengali/` (2) — read-only audio |
| Root files | — | ~11M | `raw*.md` + backups, 7 scratch py, logs, 6 `MD-*-return.md`, `WORK_COMPLETE.md`, `W3_COMPREHENSIVE_COMPARISON.json`, `RX-W2_attempt3_*` |

### 1.4 `Media Second Brain` — P05 (143M, 934 files; no git)
| Item | Files | Size | Purpose (README) |
|---|---:|---:|---|
| `01_charter/`, `02_evidence/`, `03_research/` | 6/18/20 | 111K/2M/167K | Charter/capability contract, evidence register, W01–W08 research |
| `04_variants/` | 52 | 351K | Variant analyses (AGENTIC, DETERMINISTIC, HYBRID, …) + `history/` (superseded v1), `workpackages/` |
| `05_prototype/` | 68 | 13M | `p05_slice.py` + sealed v1, active `v2/` (Scene Lab/Show Memory/UI) |
| `05_returns/`, `06_eval/` | 12/39 | 122K/148K | Returns; v1 eval (frozen) + `v2/` + independent reviews |
| `07_proposal/`, `08_hybrid/` | 5/8 | 111K/138K | Final 3 proposal docs; hybrid handoff |
| `P05_SEND_NOW/`, `SEND_READY/`, root `SEND_TO_*.zip` | 6/3/2 | 117K/73K/48K | Two different 3-doc send sets + zips |
| `_inbox_from_L1/` | 161 | 110M | `sources/` (120, 102M), `stimulation/`, dated packets |
| `_recovery_from_downloads/` | 18 | 382K | Older downloaded proposal drafts + `verify_proposal.py` |
| `outputs/` | 322 | 2M | `l2_1423` mirror/export |
| `meta/` | 51 | 8M | Harness download pack (many "(1)/(2)" copies) + PDF + zips |
| Provider harvest: `gpt/ grok/ kimi/ meta/ sarvam/ qwen/` + root `alice.md deepseek.md mistral*.md xaoimi.md` | 100+ | ~10M | Multi-provider research/deliverables |
| Root files | — | — | `README.md`, `AGENTS.md`, `STATUS.log`, `process_r5_meta*.py`, `raw*.md`, 2 empty dirs (`Brain/`, `Second/`) |

### 1.5 `RAGRL` — RAG-RL (23G, 19,335 files; git)
| Item | Files | Size | Purpose (README) |
|---|---:|---:|---|
| `SEND_TO_VINAY/` | 3363 | 4G | Dec-8 delivery: company data dir (4G) + 3 zips + work/eval dirs + `demo/`, `quarantine/` |
| `private/` | 11621 | 19G | `datasets/` 7.2G, `experiment/` 8.6G, `models/` 1.5G, `inbox/` 672M, `tmp/` 495M, `booth/`, `boss/`, `audit/` |
| `experiment/` | 212 | 3M | Dated preregs/results/audits (193 root files) + `keys/` |
| `engine/`, `harness/`, `paper/`, `trial/`, `scripts/` | 18/67/10/16/12 | 1.2M | Deterministic engine, harness rules/hack7, paper reading, trial fixture, scripts |
| `reports/`, `research_notes/` | 19/80 | 230K/116M | Method/evidence notes; `session_reconstruction/` 114M |
| `_inbox_from_L1/`, `_L1_PACK/`, `05_returns/` | 68/6/2 | 1.2M | Packets, reporting guide, returns |
| Root files | — | ~10M | `README.md`, `AGENTS.md`, `BRIEF.md`, `BOSS_NOW.txt`, `DISCUSSED.md`, `STATUS.log` (287K), `RAG_RL_METHODOLOGY.{md,docx}`, `raw*.md` + **34 backups** |

### 1.6 `South` — Vault Vision / Vajrastra (100G, 441,439 files; git)
| Item | Files | Size | Purpose (README/INDEX) |
|---|---:|---:|---|
| `Datasets/` | 40218 | 27G | AksharDrishti official corpus (not in git) |
| `handwriting/` | 113090 | 13G | IIIT Indic handwriting images |
| `data/` | 90421 | 12G | `corpus/` 9G, `synth_v2/` 3G, `m2_synth_pilot/`, `fonts/` |
| `docs/` | 24116 | 7G | `campaign/` 3.8G, `knowledge/` 3.1G, `canon/`, `archive/` |
| `harness/` | 13241 | 17G | `hack7/` 16G (pilot 7.8G, bakeoff 7.7G), `lv1*`, `pre_lv5/`, `bench/`, `kb/` |
| `05_returns/` | 1950 | 7.4G | **Note:** under `05_returns/vault_vision/workers/` (7.4G), not just files |
| `_archive/` | 18259 | 4.3G | `bundles/` 2.9G tar, `flair2_M2_TestKit_FINAL…` 1.3G, symlink dirs, cleanup snapshots |
| `level2/` | 23258 | 2.2G | Older benchmarks/weights (`benchmark/` 1.4G, `models_bodhan/` 698M, `out/` 29M, empty `level2/level2/`) |
| `.venv*` (3 envs) | — | 4.4G | `.venv` 1.3G, `.venv311` 2.4G, `.venv_synth` 694M |
| `product/`, `src/`, `tests/`, `scripts/` | 65/15/54/223 | 3.5M | Shipping program (`product/cli.py`), source, tests, 189 legacy scripts |
| `runs/`, `logs/`, `arc_level_1/`, `_repo_root_archive/`, `.tmp_council1/` | 162/74/413/49/53 | ~65M | Runs, logs, L1 samples, archived root scripts, council cache |
| Root files | — | ~150M | `README.md`, `AGENTS.md`, `SOUTH_CANON.md`, `BOSS_CONCERNS.md`, `OCR_AGENT_MEMORY_FEED.md`, `raw*.md` + 6 backups, pptx/docx/png leftovers |

### 1.7 `mediaCell` — P04 (86M, 1,451 files; no git)
| Item | Files | Size | Purpose (PROJECT_BRIEF) |
|---|---:|---:|---|
| `work/` | 1047 | 58M | `mc007/` 55M (repair/pre_repair/rollback/package copies), `mc003/`, `hack7_adoption/`, `l2_1423/`, `market_research_data_companies_2026-12-22/`, root CSVs/MDs |
| `Online_work(varients)/` | 24 | 5M | 8 provider folders + 7 provider MDs (raw online research) |
| `SEND_TO_VINAY/` | 18 | 5M | Dec-14/17 18-file deliverable set |
| `MEDIACELL_FINAL_CLOSED_2026-12-17/` | 6 | 2M | Final closed package + closure report + zip |
| `variant_C_expansion/` | 15 | 252K | Expansion CSVs/MDs |
| `02_memory/` | 180 | 4M | Sources |
| `_inbox_from_L1/`, `_autonomy/`, `MC-2026-12-10-001/` | 30/4/5 | 473K | Packets, checkpoints, first brief pack |
| Root files | — | ~3.3M | `AGENTS.md`, `PROJECT_BRIEF.md`, `STATUS.md`, protocol/verification/outreach/cover, `MEDIACELL_CONTACTS.{csv,md}`, `MEDIACELL_CONTACTS_MASTER.csv`, `raw*.md`, `generate_csv.py` |

### 1.8 `MEDICAL_REVIEW_FINAL` — quarantined incident package (21M, 20 files)
`originals/` (6 files, 2M: 5 JPGs + hash manifest), `modified/` (5 PNGs, 13M), `extractions/` (6 files, 26K), `PROTOCOL_v5.1.md` (14K), `MED_RX_05_COMPACT_PACKAGE.zip` (5M). **Status per PROTOCOL:** `NON_AUTHORITATIVE / NOT_ACCEPTED — INCIDENT EVIDENCE PACKAGE`, G-PHI `INCIDENT OPEN / LOCAL ONLY`; must stay local, must not be merged or sent.

---

## 2. Canonical entry points per root

| Root | Read first | Supporting / status | Notes |
|---|---|---|---|
| VS R&D CP | `00_START_HERE.md` (stale: "state as of 2026-12-03") | `AGENTS.md`, `CLAUDE.md`, `01_portfolio/CURRENT_LIVE_STATE.md`, `01_portfolio/L2_ACTIVE_ORDER.md`, `06_reports/README.md`, `00_governance/CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/GOVERNING_FINAL_OPERATING_CONTRACT.md` | `README.md` describes CP architecture; `MANIFEST.sha256` older checksum list |
| ZEE | No root README/START_HERE | `handoff_nilesh_2026-12-17/README.txt` (final handoff), `contract_ocr/docs/{REQUIREMENTS.md,recovery/…}`, `video_finder/docs/REQUIREMENTS.md`, `_inbox_from_L1/2026-12-22_TA-V1.3/00_READ_FIRST.md` | `04_pc_service_and_sha256.txt` is live-service proof only |
| Med Dataset | `AGENTS.md` → `harness/PASTES.md` (one live order), `harness/BOSS_NOW.txt` | `harness/SKILL_BLOCK.txt`, `harness/STATUS.log`, `WORK_COMPLETE.md` (W3 attempt note, not status), `MEDICAL_FINAL_CLOSED_2026-12-17/PROTOCOL_AND_CLOSURE_REPORT.md` | `work/README.md` is only "Core limit…" note (effectively unclear) |
| Media Second Brain | `README.md` | `AGENTS.md`, `STATUS.log`, `01_charter/P05_CHARTER.md`, `06_eval/v2/REPLAY_CONTRACT.md`, `05_prototype/v2/CONTRACT.md` | `06_eval/FREEZE.md` declares v1 sealed history |
| RAGRL | `README.md` (read order) | `AGENTS.md`, `BRIEF.md`, `DISCUSSED.md`, `SETUP.md`, `VOICE.md`, `STATUS.log`, `BOSS_NOW.txt` (not live board), `reports/README.md` | README says `BOSS_NOW` rulings through 19 Nov only |
| South | `README.md` | `AGENTS.md` (COMMAND block wins), `docs/INDEX.md`, `docs/campaign/checkpoints/NEXT.md` (live order per README), `BOSS_CONCERNS.md` | `.claude/`, `.codex/`, `.opencode/` hold harness config |
| mediaCell | `PROJECT_BRIEF.md`, `AGENTS.md` | `STATUS.md`, `COVER_NOTE.md`, `MEDIACELL_PROTOCOL.md`, `MEDIACELL_FINAL_CLOSED_2026-12-17/PROTOCOL_AND_CLOSURE_REPORT.md` | — |
| MEDICAL_REVIEW_FINAL | `PROTOCOL_v5.1.md` | `originals/SHA256_MANIFEST.txt` | Quarantined; no edits |

---

## 3. Variants and duplicates audit (25 clusters)

| # | Cluster | Paths (sizes, mtimes) | Referenced? | Verdict |
|---|---|---|---|---|
| 1 | CP governance protocol stack | `00_governance/` 15 top-level `.md` (ULTIMATE V1 12-07, V2 12-08, V4 12-14, V6 12-15, V7 12-15, V8 12-16, DAILY REV3 12-17, VIGILANTE 12-15, STANDING_ORDERS + `.bak` 12-13, etc.) + `CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/` (8, 12-22) + `ARCHIVE/{PROTOCOLS_2026-12-21_RETIRED, ROOT_LEGACY}` | Yes (AGENTS/START_HERE/L2_ACTIVE_ORDER) | **CONFIRM** — archive retired, keep one index pointing to current pack |
| 2 | CP Vinay package copies | `VINAY_EMAIL_PACKAGE/` 12f 12M; `SEND_TO_VINAY/` 16f 12M (14 byte-duplicate groups incl. OCR replay PDF also in `_staging_2026-12-07/`); `VINAY_EMAIL_PACKAGE_2026-12-07.zip` 11M; `_staging…/VINAY_EMAIL_PACKAGE_2026-12-07.pre_md024.zip` 32M | Yes; `06_reports/README.md` says payload/staging copies are intentional | **SAFE** for pre_md024 zips; do not delete payload copies without owner |
| 3 | CP raw memory backups | `raw_v1_backup_2026-12-10.md` 1.8M; `raw_refined_v1_backup_2026-12-10.md` 61K (12-10 15:29) | Yes — `06_reports/2026-12-17_MEMORY_RECONCILE.md` counts them | **CONFIRM** (archive only, provenance cited) |
| 4 | CP report version drift | `06_reports/2026-12-17_CALL_REVIEW…_v2.{md,json}` + `_L2_ACCEPTANCE.json`; `2026-12-18_OWNER_DASHBOARD.md` vs `_1349.md`; `2026-12-20_RAW_SOURCE_CENSUS_V2*` vs `…INGESTION_CENSUS*`; `2026-12-21_FINAL_SOURCE…` vs `…SOURCE_TO_REQUIREMENT…`; `2026-12-03/04_evening_update_draft.md` | Dated reports; README says older reports are history | **CONFIRM** — move superseded into `06_reports/archive/YYYY/` |
| 5 | CP delivery-log snapshots | `04_dispatch/delivery_log.jsonl` + `.bak-2026-12-13-1145` (7K), `.bak-2026-12-13-1235` (13K), `.clobber3-2026-12-16-0250.evidence`, `.truncated-2026-12-16-0134.evidence`, `.rebuild-2026-12-16.jsonl` | Log is canonical; `.evidence` may be incident evidence | **SAFE** `.bak` ×2; **CONFIRM** rest |
| 6 | CP duplicate docs | `VS-RDCP-FINAL-HANDOFF.md` == `08_prompts/FINAL_VS_RDCP_HANDOFF.md` (14,832B); `05_returns/medical_dataset/MD-2026-12-07-020_return.md` == `MD-2026-12-07_020_return.md` (6,182B); empty `reports/` shadows `06_reports/` | Handoff md at root is linked from AGENTS | **SAFE** empty dir; **CONFIRM** duplicates |
| 7 | ZEE Theme A convergence attempts | `contract_ocr/recovery_002/` 1.5G disk (w9 engine comp ~1.4G, `surya_models/hub` 1.3G; 12-15/16); `contract_ocr/review/theme_a_sample_pack/` 68M (12-15/16 sealed baseline vs corrected JSONs); `verification_tmp/` 31f 47M (12-15); `candidate_attempt2/` 9f 761K (12-15) | Yes — CP references `recovery_002` in 22 files (e.g. `CURRENT_LIVE_STATE.md` cites `direct_text_recovery_results_v4.json`) | **CONFIRM** — do not archive `v4` evidence; `verification_tmp/samples` is duplicate of `samples` PDFs |
| 8 | ZEE `verification_tmp/samples` copy | `contract_ocr/verification_tmp/samples/` 15f 43M — all 15 files verified byte-identical (md5) to `contract_ocr/samples/`; alongside 5 v3 rebuild/negative JSON+py files and `worker4_controls/` | Not used by app; `samples/` is canonical | **SAFE** for `verification_tmp/samples/`; **CONFIRM** v3 JSONs |
| 9 | ZEE L2 retired protocols | `_inbox_from_L2/_superseded_protocols_2026-12-22/` 22f 515K (three dated subdirs + README) | Self-declared superseded | **SAFE** (already archived in place) |
| 10 | ZEE Theme A version packets | `_inbox_from_L1/2026-12-22_TA-V1.2/` 4f 35K vs `2026-12-22_TA-V1.3/` 5f 67K | V1.3 latest; V1.2 likely historical | **CONFIRM** |
| 11 | ZEE handoff zips vs unpacked | `handoff_nilesh_2026-12-17/{NILESH_SHARE 735K, THEME_A_FOR_NILESH 30K, THEME_B_FOR_NILESH 704K}.zip` + `theme_a/` 7f, `theme_b/` 28f | README describes zips as final handoff | **CONFIRM** (keep zip, unpack is convenience copy) |
| 12 | ZEE Theme B review drafts & checkpoints | `video_finder/docs/THEME_B_RETURN_2026-12-14.md` vs `THEME_B_RETURN_FINAL_draft_wip.md`; `next_stage/` checkpoints (`L0_CHECKPOINT`, `L1_BOSS_CHECKPOINT`, `L1_V5_FINAL_CHECKPOINT`), `ZEE_B_PRE_CORRECTION_SUPERSESSION_SIDECAR…json`; 6 `hosting_verification/hack7_review/sandbox_*` snapshots (each ~1.9M) + `probe_failure_sandbox/` copies | Checkpoints referenced in CP returns | **CONFIRM** |
| 13 | ZEE runaway log | `video_finder/next_stage/hosting_verification/hack7_review/frozen_results_20261215T191913Z/F9_DEPENDENCY_ADVERSARIAL.log` — **69G**, 12-16 00:59 | Output of F9 harness run; likely cited by `HACK7_TEN_ITEM_REVIEW_FINAL.json` | **CONFIRM** — giant single log; compress/truncate only with owner approval (lowest-risk disk win, reclaim ~69G) |
| 14 | Med Dataset Vinay package versions | `SEND_TO_VINAY/` 5f 29M (12-07/08); `SEND_TO_VINAY_VARIANT2/` 6f 29M (12-14); `MEDICAL_FINAL_CLOSED_2026-12-17/` 8f 32M (12-17). Hashes: `dp_S1`,`tc_S1`,`tc_S2` identical in all 3; `dp_S2` differs in v2/closed; variant-2 docx == closed docx (`c853d393…`) | Yes — CP `CURRENT_LIVE_STATE` names closed folder canonical | **CONFIRM** — v1/Variant2 superseded copies; archive after owner OK |
| 15 | Med Dataset RX iteration dirs | Under `work/`: `rx_clean_redaction_2026-12-16/` 11M (canonical per protocol), `rx_fullpage_masked_2026-12-16/` 9M, `rx_real_from_reviews_2026-12-17/` 40M, `rx_theme/` 21M (has latest evidence), `rx_date_scope_2026-12-18/` 9M, `rx_v6_geom_2026-12-18/` 2M, `rx_redaction_benchmark_2026-12-22/` 363M | Different reports cite different dirs; `rx_clean_redaction` called canonical clean lineage | **CONFIRM** — no blind moves; add `work/README_MAP.md` first |
| 16 | Med Dataset attempt/staging copies | `CP_SAFE/W5_REVIEW_SUMMARY_attempt{1,2}.json`; `CHECKPOINTS/RX-W5_attempt1.json`; `05_returns/…/MD-2026-12-11-035_return.superseded_prior_attempt.md`; `work/l2_1423/medical_cell_n4_scrub/L1_RETURN_superseded_2026-12-19_*.{md,json}` (3 pairs); `work/l1_md022_staged_view/` 29M; `research_notes/session_reconstruction/BACKUPS.json` | Superseded labels explicit; `BACKUPS.json` indexes root raw backups | **SAFE** for attempt1/2 + superseded return copies (keep current files) |
| 17 | Med Dataset root scratch + duplicates | 7 root py (`compare.py`, `debug_parse.py`, `detect_fields.py`, `detect_regions.py`, `test_fence.py`, `test_parse.py`, `validate_boxes.py`), `test_output.txt`, `dp_S1_recheck.log`; root `MD-*-026..031_return.md` (12-08/09) alongside `05_returns/medical_dataset/` (different later returns); `raw*.md` + 2 backups | Scratch scripts may be imported ad hoc; root returns likely historical | **CONFIRM** — move to `work/scratch_2026-12/` and `05_returns/archive/` |
| 18 | Med Dataset ↔ MEDICAL_REVIEW_FINAL | `_autonomy/incident_evidence_2026-12-17_MEDICAL_REVIEW_FINAL_snapshot/MEDICAL_REVIEW_FINAL/` 31f 15M (pre-rebuild) vs Desktop `MEDICAL_REVIEW_FINAL/` 20f 21M (rebuilt 12-17). Not byte-identical (protocol changed, zip added, `extractions/RX-0*.json` only in snapshot) | `PROTOCOL_v5.1.md` explicitly links snapshot; quarantine rules | **CONFIRM — owner-only**; do not merge/move either |
| 19 | Media Second Brain `meta/` download duplicates | `meta/` 51f 8M; 15 exact dup pairs e.g. `Acceptance-Tests.md`==`(1)`, `P05-FINAL-DISCOVERY-PROPOSAL-COMPLETE.md`==`(1)`==`(2)` (57,869B), `Setup.sh`==`(1)`, `Task-Dag.json`/`(1)` (5,840B), `Task-Dag (2)`==`(3)`; `(2)` variants differ (later revisions) | Not referenced by README (historical provider pack) | **SAFE** exact duplicate copies; **CONFIRM** non-identical `(2)` variants |
| 20 | Media Second Brain proposal / review history | `_recovery_from_downloads/` 382K (older drafts 163K architecture vs final 18K; different hashes); `04_variants/history/*_v1.md` 3 files (35K, 12-11 17:16); `05_returns/.../l1_verification/REVIEW_B_..._FINAL.md` + v2..v7 (7 versions, 4–5K each); `06_eval` v1 + `INDEPENDENT_C_*` V1/V2; `05_prototype/v2` vs v1; `outputs/l2_1423` has 58 internal duplicate groups | README marks v1 set sealed history, active v2 | **SAFE** history v1 files; **CONFIRM** `_recovery` and review v1..v6 |
| 21 | Media Second Brain send sets + stale root raw | `P05_SEND_NOW/` (FOR_VINAY 3f + FOR_TECHNICAL 2f, different sizes) vs `SEND_READY/` 3f (27,538/26,199/21,018B) + root `SEND_TO_VINAY.zip` 28K/`SEND_TO_TECHNICAL_TEAM.zip` 20K; root `raw.md` 88K / `raw_refined.md` 18K vs `_inbox_from_L1/sources/` 102M | `STATUS.log` 12-13 says root raw set is stale, canonical is CP `00_raw_collection/01_p05…`; README forbids misreading | **CONFIRM** — pick one send set (SEND_READY matches current zip) |
| 22 | RAGRL backups + private duplication | 34 root backups (17 `raw_v1_backup_2026-12-11*.md` ≈4M each, 17 `raw_refined_v1_backup_…*.md` ≈85K; total 67M, 12-11 01:35–12:02); `experiment/` 4M vs `private/experiment/` 8.6G; `private/tmp/` 495M; `engine/certify_v2.py`/`v3.py`, `engine/vocabulary.json.bak-20261204-222511`; `SEND_TO_VINAY/` dirs vs 3 matching zips | `research_notes/session_reconstruction/BACKUPS.json` references backups | **SAFE** duplicate root backups (move to `_archive/raw_backups/`); **CONFIRM** private/tmp + old engine versions |
| 23 | South root backups & already-archived versions | `raw_backup_{23821891,363d5aaa,5022e0d6}.md` (46M each), `raw_refined_backup_{29a6fa8f,8ae2df6e,b1ac6659}.md` (534–568K); `_repo_root_archive/root_scripts_2026-11-17/` 46f (fix_* v1..v13, build_final1..3) already archived; `_archive/south_unified_symlinks_2026-09-30` 17,291f/20M etc; `level2/level2/` empty; 3 virtualenvs 4.4G; `.tmp_council1/` 16M | AGENTS/SOUTH_CANON forbid moving `.md` during audit; archive is declared historical | **SAFE** caches/symlinks/old envs after owner check; **CONFIRM** root raw backups |
| 24 | mediaCell deliverable & contact copies | `SEND_TO_VINAY/` 18f 5M vs `MEDIACELL_FINAL_CLOSED_2026-12-17/` 6f 2M: `MEDIACELL_ACTIVE_ROUTES_165.csv`, `MEDIACELL_CONTACTS_CANONICAL_196.csv`, deliverable xlsx are byte-identical; root `MEDIACELL_CONTACTS.csv` (197 lines) == canonical CSV; `MEDIACELL_CONTACTS_MASTER.csv` (118 lines, 54K) older; `MEDIACELL_CONTACTS.md` readable list; `work/mc007/` contains 6+ copies of canonical CSV under `repair/{stage,pre_repair_frozen,rollback}/`, `package/MEDIACELL_BACKUP_2026-12-15/`; `work/l2_1423/mediacell/rejected_returns_2026-12-18/` duplicates 3 earlier returns | CP `CURRENT_LIVE_STATE` says final Dec-17 zip = all 18 members byte-equal to `SEND_TO_VINAY/` at time; closed folder is canonical | **CONFIRM** — keep closed + SEND; archive repair copies with explicit manifest |
| 25 | mediaCell research variants | `Online_work(varients)/` 24f 5M (8 providers, gemini has `…Protocol.docx` and `… (1).docx` 782K vs 804K); `variant_C_expansion/` 15f 252K; root `MEDIACELL_CONTACTS_MASTER.csv`; `work/mc007/initial_rejected/COVER_NOTE.md` == root `COVER_NOTE.md` (3,817B) | `SEND_TO_VINAY/MEDIACELL_ONLINE_VARIANTS_INVENTORY.csv` references variants inventory; root `raw.md` links MASTER | **SAFE** exact duplicate COVER_NOTE; **CONFIRM** others |

**Clusters:** 25 listed (some combine two sub-clusters; counted as 25).

---

## 4. Reorganisation proposal (minimal; **not executed**)

### 4.1 `VS R&D CP`
Keep numbered spine 00–09. Add `06_reports/archive/<year>/` and `05_returns/archive/`.
Concrete moves:
- `00_governance/MASTER_OPERATING_CONTRACT_V4_2026-12-14.md` → `00_governance/ARCHIVE/PROTOCOLS_2026-12-22_RETIRED/`
- `00_governance/ULTIMATE_MASTER_PROTOCOL_2026-12-07.md`, `…_V2_2026-12-08.md`, `V7_…`, `V8_…`, `VIGILANTE_…`, `DAILY_…REV3` → `00_governance/ARCHIVE/` after confirming `CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/` + `STANDING_ORDERS.md` references
- `04_dispatch/delivery_log.jsonl.bak-*` → `04_dispatch/archive/`
- `_staging_2026-12-07/*.pre_md024.zip`, `internal_archive_pre_md024.zip` → `_archive/2026-12-07_pre_md024/`
- `research_notes/intention_review/` snapshots → `02_memory/archive/intention_review/` (keep index)
- Remove empty `reports/` (or symlink note in `06_reports/README.md`)
**New-artifact rule:** dated reports only in `06_reports/`; packets `04_dispatch/outbox/`; returns `05_returns/<project>/`; governance updates replace and move old copies to `00_governance/ARCHIVE/`; raw inputs `00_raw_collection/`; never create another `reports/`.

### 4.2 `ZEE`
Target: `contract_ocr/{app docs evidence archive}` and `video_finder/{app docs data artifacts}`.
Concrete moves:
- `contract_ocr/verification_tmp/` → `contract_ocr/archive/verification_tmp_2026-12-15/` (after confirming `direct_text_recovery_results_v3_*` not cited)
- `contract_ocr/candidate_attempt2/` → `contract_ocr/archive/candidate_attempt2_2026-12-15/`
- `contract_ocr/recovery_002/` → keep as `contract_ocr/evidence/recovery_002/` (update references only via owner-approved sweep; it is cited by CP)
- `_inbox_from_L1/2026-12-22_TA-V1.2/` → `_inbox_from_L1/_superseded/` (after V1.3 accepted)
- `_inbox_from_L2/_superseded_protocols_2026-12-22/` already archive — leave
- `video_finder/next_stage/hosting_verification/hack7_review/frozen_results_…/F9_DEPENDENCY_ADVERSARIAL.log`: compress/truncate with owner approval → `…/archive/` (reclaim up to 69G); keep `HACK7_TEN_ITEM_REVIEW_FINAL.json` + `current_results_*`
- `handoff_nilesh_2026-12-17/theme_a|theme_b` keep as extracted copy of zips (document in README)
**New-artifact rule:** new experiments in `outputs/<lane>_<date>/`; superseded protocol/version folders under `_superseded/`; no new top-level dirs.

### 4.3 `Med Dataset`
- Keep `work/rx_*` dirs but add `work/README_MAP.md` naming canonical (`rx_clean_redaction_2026-12-16`) vs superseded attempts; move one-off root scripts to `work/scratch_2026-12-19/`; move root `MD-*-026..031_return.md` → `05_returns/medical_dataset/archive/`
- `SEND_TO_VINAY/`, `SEND_TO_VINAY_VARIANT2/` → `SEND_TO_VINAY/archive/` (after owner confirms closed package is sole sendable)
- `CHECKPOINTS/RX-W5_attempt1.json`, `CP_SAFE/W5_REVIEW_SUMMARY_attempt{1,2}.json` → `WORK_ARCHIVE/attempts/`
- `raw*.md` backups kept where they are (policy says raw append-only); do not touch `Doctor Patient Bengali/`, `Patient Followup Bengali/`, `_quarantine/`, `MEDICAL_REVIEW_FINAL`
- `MEDICAL_REVIEW_FINAL` and `_autonomy/incident_evidence_…snapshot/` frozen — no move without owner ruling
**New-artifact rule:** all outputs under `work/<topic>_<date>/`; returns in `05_returns/medical_dataset/`; scratch never at root.

### 4.4 `Media Second Brain`
- `meta/` exact dupes → `meta/_duplicates_removed/`; `04_variants/history/` stays; `05_returns/.../l1_verification/REVIEW_B_*_v2..v6` → `…/history/`; `_recovery_from_downloads/` → `_archive/recovery_from_downloads/`
- `P05_SEND_NOW/` → `_archive/p05_send_now_2026-12-12/`; keep `SEND_READY/` + root zips as current
- Root provider harvest (`alice.md`, `deepseek.md`, `mistral*.md`, `xaoimi.md`, `gpt/ grok/ kimi/ meta/ sarvam/ qwen/`) → `research_notes/providers/`; keep `README/AGENTS/STATUS`
- Remove empty `Brain/`, `Second/` and nested empties
**New-artifact rule:** charter 01, evidence 02, research 03, variants 04, prototype 05, returns 05_returns, eval 06, proposal 07, hybrid 08 — no new numbered or provider dirs at root.

### 4.5 `RAGRL`
- Root `raw_v1_backup_*` + `raw_refined_v1_backup_*` (34) → `_archive/raw_backups_2026-12-11/` (one index file; refs from BACKUPS.json remain valid by manifest copy)
- `SEND_TO_VINAY/*.zip` duplicates of dirs → `SEND_TO_VINAY/archive/` (keep dirs)
- `engine/certify_v2.py`, `engine/vocabulary.json.bak-*` → `engine/archive/`
- `private/tmp/` 495M → review/prune only after owner approval (evidence-sensitive)
**New-artifact rule:** experiment notes in `experiment/` (dated PRE-REG/RESULT), reports in `reports/`, private artifacts never at root; SEND package immutable once closed.

### 4.6 `South`
- `_repo_root_archive/` and `_archive/` stay as archives; add `_archive/README` pointer
- `.venv`, `.venv311`, `.venv_synth` → keep only `.venv311` (README command) after test; reclaim ~4.4G
- `.tmp_council1/` → `_archive/tmp_council1/`; `sub/tmp.6c69tiNjDP/` empty remove
- `05_returns/vault_vision/workers/` (7.4G) → not a return file tree; propose `05_returns/vault_vision/workers/` untouched until audit closes, then `_archive/vault_vision_workers/`
- Frozen data: `Datasets/`, `handwriting/`, `data/`, `docs/knowledge/`, `docs/campaign/` — do not reshuffle while audit/leak gates open (AGENTS freeze)
**New-artifact rule:** follow `docs/campaign/` and `level2/` conventions; do not add root `.md`/`.py` (freeze active).

### 4.7 `mediaCell`
- `SEND_TO_VINAY/` → `MEDIACELL_FINAL_CLOSED_2026-12-17/` is canonical; move `SEND_TO_VINAY/` to `_archive/SEND_TO_VINAY_2026-12-14/` only after owner/battery check (CP says all 18 members were byte-equal to the Dec-17 zip; verify against `MEDIACELL_FINAL_CLOSED…/MEDIACELL_FINAL_CLOSED_2026-12-17.zip` first)
- `work/mc007/repair/pre_repair_frozen_2026-12-15/`, `rollback_2026-12-17/`, `package/MEDIACELL_BACKUP_2026-12-15/` → `_archive/mc007_repair_snapshots/` (keep manifest)
- `Online_work(varients)/`, `variant_C_expansion/`, root `MEDIACELL_CONTACTS_MASTER.csv` → `research/online_variants/` (confirm root links first)
- `_inbox_from_L1/MC-2026-12-13-004.json.CANCELLED` → `_inbox_from_L1/_cancelled/`
**New-artifact rule:** root holds only brief/protocol/STATUS/canonical contacts; new research in `work/<topic>_<date>/`; sendable only via closed package.

### 4.8 `MEDICAL_REVIEW_FINAL`
No reorganisation. Quarantine/local-only; only owner ruling can retain/archive. Keep `PROTOCOL_v5.1.md` as manifest of the 19 files + zip.

---

## 5. Safe-to-archive candidates (list only — do not move)

| # | Candidate | Size | Why safe |
|---|---|---:|---|
| 1 | `CP/_staging_2026-12-07/VINAY_EMAIL_PACKAGE_2026-12-07.pre_md024.zip` | 32M | `06_reports/README.md`: superseded history, not for sending |
| 2 | `CP/_staging_2026-12-07/internal_archive_pre_md024.zip` | 5M | Same README: historical internal archive |
| 3 | `CP/04_dispatch/delivery_log.jsonl.bak-2026-12-13-1145` | 7K | Redundant `.bak` snapshot |
| 4 | `CP/04_dispatch/delivery_log.jsonl.bak-2026-12-13-1235` | 13K | Redundant `.bak` snapshot |
| 5 | `CP/00_governance/STANDING_ORDERS.md.bak-2026-12-13-1135` | 78K | Pre-edit backup |
| 6 | `CP/reports/` (empty dir) | 0 | Empty |
| 7 | `ZEE/_inbox_from_L2/_superseded_protocols_2026-12-22/` | 515K | Already marked superseded |
| 8 | `ZEE/contract_ocr/verification_tmp/samples/` (15 files) | 43M | All 15 md5-verified byte duplicates of `contract_ocr/samples/` |
| 9 | `Med Dataset/CP_SAFE/W5_REVIEW_SUMMARY_attempt1.json` + `attempt2.json` | 6K | Older attempt snapshots (current `W5_REVIEW_SUMMARY.json` exists) |
| 10 | `Med Dataset/CHECKPOINTS/RX-W5_attempt1.json` | 1K | Older attempt snapshot |
| 11 | `Med Dataset/05_returns/medical_dataset/MD-2026-12-11-035_return.superseded_prior_attempt.md` | 2K | Filename self-declares superseded |
| 12 | `Med Dataset/work/l2_1423/medical_cell_n4_scrub/L1_RETURN_superseded_2026-12-19_*.{md,json}` (3 pairs) | small | Filename self-declares superseded; current `L1_RETURN.*` present |
| 13 | `Med Dataset/V2_OUTPUTS/`, `ocr/`, `Dataset/`, `05_returns/medical_dataset/VARIANT2_OUTPUTS/` (empty dirs) | 0 | Empty |
| 14 | `Media Second Brain/meta/` 15 exact duplicate "(1)/(2)" files (e.g. `Acceptance-Tests (1).md`, `P05-FINAL-DISCOVERY-PROPOSAL-COMPLETE (1).md`, `(2)`, `Setup (1).sh`, `Task-Dag (3).json`) | ~1.5M | Byte-identical to base file (md5 verified) |
| 15 | `Media Second Brain/04_variants/history/{COMPARISON_MATRIX_v1,RECOMMENDATION_v1,TRUST_ZONE_AND_EVAL_ADR_v1}.md` | 35K | Superseded v1 history |
| 16 | `Media Second Brain/05_returns/p05_media_second_brain/l1_verification/REVIEW_B_DOCUMENTS_VS_REGISTER_FINAL_v2..v6.md` (5 files) | ~22K | Older review rounds; v7/FINAL current |
| 17 | `Media Second Brain/Brain/`, `Second/`, plus nested empties | 0 | Empty |
| 18 | `RAGRL/raw_v1_backup_2026-12-11*.md` (17) + `raw_refined_v1_backup_2026-12-11*.md` (17) | 67M | Redundant auto-backups; keep one manifest copy |
| 19 | `RAGRL/engine/certify_v2.py`, `engine/vocabulary.json.bak-20261204-222511` | small | Superseded versions; confirm not imported |
| 20 | `South/sub/tmp.6c69tiNjDP/` (empty), `level2/level2/` (empty) | 0 | Empty |
| 21 | `mediaCell/work/mc007/initial_rejected/COVER_NOTE.md` | 4K | Byte-identical to root `COVER_NOTE.md` |
| 22 | `mediaCell/_inbox_from_L1/MC-2026-12-13-004.json.CANCELLED` | small | Cancelled packet marker |
| 23 | `mediaCell/_autonomy/L1_CHECKPOINT_2026-12-15T1210.md`, `…T1310.md`, `…12-16T0815…`, `…12-16T1010…` | 40K | Superseded checkpoints (latest 1010) |
| 24 | `.DS_Store` files across all roots | ~150K total | macOS metadata (low value) |

**Safe-to-archive count: 24 entries** (of which 12 are small/local and 2 are multi-file sets; the single largest safe item is 32M).

**Needs owner confirmation before any move (highest-impact):** ZEE 69G `F9_DEPENDENCY_ADVERSARIAL.log` (#13), South 4.4G redundant virtualenvs (#23), RAGRL `private/tmp` 495M (#22), Med Dataset `SEND_TO_VINAY*` archive (#14), mediaCell `SEND_TO_VINAY` archive (#24), CP governance stack (#1), CP raw backups (#3), MEDICAL_REVIEW_FINAL (#18 — owner-only).

---

## 6. Counts summary

| Root | Files (all) | Size | Top-level dirs | Variant/dup clusters | Safe-archive items | Canonical entry |
|---|---:|---:|---:|---:|---:|---|
| VS R&D CP | 4,549 | 823M | 22 (+files) | 6 (#1–6) | 6 | `00_START_HERE.md`, `CURRENT_LIVE_STATE.md` |
| ZEE | 65,590 | 72G | 9 | 7 (#7–13) | 2 | `handoff…/README.txt`, `…_V1.3/00_READ_FIRST.md` |
| Med Dataset | 37,349 | 6.3G | 22 (+files) | 5 (#14–18) | 5 | `AGENTS.md`, `harness/PASTES.md` |
| Media Second Brain | 934 | 143M | 21 (+files) | 3 (#19–21) | 4 | `README.md`, `STATUS.log` |
| RAGRL | 19,335 | 23G | 12 (+files) | 1 (#22) | 2 | `README.md` read order |
| South | 441,439 | 100G | 23 (+files) | 1 (#23) | 1 (+CONFIRM env) | `README.md`, `docs/INDEX.md` |
| mediaCell | 1,451 | 86M | 13 (+files) | 2 (#24–25) | 3 | `PROJECT_BRIEF.md`, `STATUS.md` |
| MEDICAL_REVIEW_FINAL | 20 | 21M | 3 (+files) | — (linked in #18) | 0 | `PROTOCOL_v5.1.md` |
| **Total** | **~570,000** | **~202G** | — | **25** | **24** (incl. cross-root `.DS_Store` row) | — |

*File totals include excluded caches/envs; per-folder table counts exclude them. Disk figures from `du -sh`; logical-size walk gave 4G for ZEE `recovery_002` vs 1.5G `du` (sparse/large model blobs), reported conservatively.*

---

## 7. Top findings

1. **Three places hold ~95% of disk:** `South` 100G (Datasets 27G, handwriting 13G, data 12G, harness 17G, docs 7G, 05_returns workers 7.4G), `ZEE` 72G (ONE 69G log file in `video_finder/next_stage/hosting_verification/hack7_review/frozen_results…/F9_DEPENDENCY_ADVERSARIAL.log` + `contract_ocr` 4G), `RAGRL` 23G (`private/` 19G incl. `private/experiment` 8.6G duplicating `experiment/` 4M).
2. **Variant confusion is real and concentrated in protocol/report/package layers, not code:** CP has 15 top-level governance `.md` plus two protocol archives; ZEE has recovery_002/tmp/candidate attempts; Med Dataset has three send packages (`SEND_TO_VINAY`, `_VARIANT2`, `MEDICAL_FINAL_CLOSED`); Media Second Brain has two send sets (`P05_SEND_NOW` ≠ `SEND_READY`) and 15 duplicate `meta/` pairs; RAGRL has 34 root raw backups.
3. **Byte-level duplicates are high but explainable:** CP `VINAY_EMAIL_PACKAGE` and `SEND_TO_VINAY` share 14 identical files (README says intentional); Med Dataset `dp_S1/tc_S1/tc_S2` identical across 3 packages and variant-2 docx == closed docx; mediaCell `SEND_TO_VINAY` == `MEDIACELL_FINAL_CLOSED` for canonical routes/contacts/xlsx; RAGRL and Media Second Brain have exact duplicates.
4. **Several entry points are stale or missing:** CP `00_START_HERE.md` still says 2026-12-03 while `L2_ACTIVE_ORDER.md` (21 Dec) governs; ZEE has **no root README/START_HERE and no git**; Med Dataset `work/README.md` is a stray 1-line config error, not a map; Media Second Brain `STATUS.log` records its root raw.md/raw_refined.md as stale.
5. **Owner-sensitive quarantines must not be touched:** `MEDICAL_REVIEW_FINAL` (20 files, 21M, non-authoritative incident package, G-PHI open) and its older snapshot in `Med Dataset/_autonomy/incident_evidence_2026-12-17_MEDICAL_REVIEW_FINAL_snapshot/` (31 files, 15M, differs from current) stay exactly where they are pending owner ruling.
6. **Biggest safe disk win to request:** compressing/archiving the single 69G `F9_DEPENDENCY_ADVERSARIAL.log` (ZEE) and retiring duplicate envs (South 4.4G) would drop ~73G; everything else is small until owner confirms.
