# Portfolio Status Report — 2026-12-06 14:07 IST

**Control Plane (`VS-PORTFOLIO-ORCHESTRATOR` L1):** All 3 technical workstreams are actively executing concurrently on separate live-probed endpoints under refreshed 15-minute Paseo watchdog [`vs-rdcp-l1-loop`](file:///Users/srujansai/Desktop/VS%20R&D%20CP/00_governance/STANDING_ORDERS.md) (`id: 9b741d31`).

## 1. Live Provider Matrix (Probed 14:00 IST)

| Route | Status | Assignment |
|---|---|---|
| `opencode` -> `pplx-orch-a/perplexity/glm-5.3-flash` | **ROUTE_OK** | **VS-RAGRL-LEAD** (`08b68192-13c1-4288-add2-06d0ef6d305f`) |
| `opencode` -> `nvidia/minimaxai/minimax-m3.1-flash` | **ROUTE_OK** | **VS-MEDICAL-DATA-LEAD** (`43329fe5-ff6a-4c02-8597-19dbf9a24935`) |
| `codex` -> `gpt-6-luna` (`full-access`, `service_tier=default`, `plan_mode=false`) | **READY / RUNNING** | **VS-VAULT-VISION-LEAD** (`08688782-7509-49d7-a98c-79e31cd10378`) |
| `opencode/subq-savant-1.4-free` | **ROUTE_OK** | Hot standby fallback |
| `opencode/deepseek-v4.1-flash-free` | **ROUTE_OK** | Hot standby fallback |
| `opencode/mimo-v2.6-flash-free` | **ROUTE_OK** | Hot standby fallback |
| `nvidia/moonshotai/kimi-k3.1-pro` | FAIL (`Model unavailable`) | Removed from RAG-RL |
| `zai-coding-plan/glm-5.4` & `glm-5.3-flash` | FAIL (limit until `2026-12-06 20:52:38`) | Do not assign |
| `minimax-coding-plan/MiniMax-M4` | FAIL (plan limit `2056`) | Do not assign |

## 2. Active Dispatches Across All Three Projects

### Medical Dataset (`VS-MEDICAL-DATA-LEAD` — `43329fe5-ff6a-4c02-8597-19dbf9a24935`)
- **Packet:** [MD-2026-12-06-004.json](file:///Users/srujansai/Desktop/VS%20R&D%20CP/04_dispatch/outbox/MD-2026-12-06-004.json) (`messageId: 075e1943-92b0-43dd-8c6c-eb8d8fced979`, supersedes `MD-2026-12-06-003`).
- **Why superseded:** Verified census [class_census_r19.txt](file:///Users/srujansai/Desktop/VS%20R&D%20CP/02_memory/sources/medical_snapshots/class_census_r19.txt) proved only 1 of 3 `OTHER` pure FPs (`L5 L9`) belongs to `_latin_disease_class_spans`, while `L2 L3` and `L2 L12` belong to `_other_spans` alongside 6 non-OTHER pure FPs. Additionally `redact_text.py` (`fc48f5e6...`) closed mid-edit with `line_all_caps` computed without being wired.
- **Scope:** Move leftover `_meas_det_*.py` scratch files out to `/tmp/vs_guard_measure/`; complete coordinated class-level structural pure-FP narrowing across pure-FP owner rules (`holdout_v2` `leaks == 0`, `pred <= 135`, core six `leaks == 0`, recalls `>= 0.98`, `l2_v5 <= 7`, `l2_v6 <= 1`); upon `dev_gate.sh` pass, proceed immediately to `deid_pipeline.py` `--allow-net` hardening + unit tests and synthetic `W3.3` `test_l3.py` under `heavy.lock`. **`W3.4` real recordings remain strictly CLOSED.**

### RAG-RL (`VS-RAGRL-LEAD` — `08b68192-13c1-4288-add2-06d0ef6d305f`)
- **Packet:** [RR-2026-12-06-003.json](file:///Users/srujansai/Desktop/VS%20R&D%20CP/04_dispatch/outbox/RR-2026-12-06-003.json) (byte-identical workspace delivery in `/Users/srujansai/Desktop/RAGRL/_inbox_from_L1/RR-2026-12-06-003.json`, sha `5da639a6...`, `messageId: 371fd908-b398-4a0c-924d-d2899883aac8`).
- **Scope:** Preserve frozen engine v18 9/9 untouched (`10/13` benchmark PASS, `6/6` dev PASS, `0` wrong, `81/144` known-key); execute `RR-L11` Figure Certifier v2 (`E11r`, pre-registered `engine/certify_v2.py` sidecar + `experiment/tests_rr_l11_v2.py`); sync local trackers (`T3` 32.32 min complete + `v18` numbers) and generate dated `2026-12-06` local Vinay drafts (`.md` + `.docx`, NOT SENT).

### Vault Vision / South (`VS-VAULT-VISION-LEAD` — `08688782-7509-49d7-a98c-79e31cd10378`)
- **Packet:** [VV-2026-12-06-004.json](file:///Users/srujansai/Desktop/VS%20R&D%20CP/04_dispatch/outbox/VV-2026-12-06-004.json) (`messageId: 154a9823-a7c9-4351-9fb9-5f2709bac0f2`).
- **Scope:** Create `ACTIVE WT-VV-L21-PREP-20261206.md`; run CPU-only `VV-L21` confusion-matrix & hard-negative extraction over the aligned 5,344 prediction JSONs (`confusion_matrix_report.json`, `top_confusions.csv`, `hard_negatives_v1.json`, preserving R-LEAK disclosure); inspect local tokenizer configs (no weight loading, no GPU) of the 3 Apache-2.0 bake-off models on disk (`PaddleOCR-VL`, `LightOnOCR-2-1B`, `Qwen3-VL-2B-Instruct`) and write `BASE_RECONCILIATION_2026-12-06.md` + `TOKENS_TO_ADD_CANDIDATES.json` for owner `CV.PILOT` review.

## 3. Continuous Monitoring & Next Owner Items
- Paseo heartbeat `9b741d31` (`vs-rdcp-l1-loop`) runs every 15 minutes (`Asia/Kolkata`) to check `STATUS.log` + Paseo status across all three leads and auto-switch/recreate any lead that errors or stalls.
- **Unchanged human-only decisions waiting on Srujan:** review/send `WHATSAPP_FOR_VINAY_2026-12-06.txt` (nothing sent externally), consent + agreement for doctor-patient recordings (`W3.4` remains CLOSED), `CV.PILOT` GPU/base sign-off & `VV-L22(c)` exam freeze scope.
