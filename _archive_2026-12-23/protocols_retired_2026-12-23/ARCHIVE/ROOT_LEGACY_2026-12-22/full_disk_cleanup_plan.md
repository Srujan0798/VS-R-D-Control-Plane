# FULL DISK CLEANUP PLAN — Entire Laptop (~120 GB Potential)

**Current disk after cache cleanup:** 460 GB total, 393 GB used, **35 GB free** (92% used)

---

## ALREADY DONE: ~35 GB from caches

---

## COMPREHENSIVE TARGETS ACROSS ENTIRE HOME DIRECTORY

| # | Target | Size | Category | Safe? | Notes |
|---|--------|------|----------|-------|-------|
| **1** | `m0_models/Qwen3-VL-8B-Instruct` | **16 GB** | Model cache | ✅ YES | Duplicate of failed HF cache (already cleaned). Not used — medical uses qwen2.5vl:7b on RTX 5090. |
| **2** | `m0_models/trocr-base-printed` | 2.5 GB | Model cache | ✅ YES | Can re-download from HF. |
| **3** | `m0_models/PaddleOCR-VL-1.6` | 1.8 GB | Model cache | ✅ YES | Can re-download from HF. |
| **4** | `m0_models/IndicBERTv2-MLM-only` | 1.0 GB | Model cache | ✅ YES | Can re-download from HF. |
| **5** | `oc-windows/med-w3` | 2.4 GB | Old worktree | ✅ YES | Old medical worktree (med-w3). Current work on RTX 5090. |
| **6** | `oc-windows/med-w1` | 1.8 GB | Old worktree | ✅ YES | Old medical worktree (med-w1). |
| **7** | `oc-windows/med-w4` | 1.2 GB | Old worktree | ✅ YES | Old medical worktree (med-w4). |
| **8** | `oc-windows/hack7-a` | 443 MB | Old worktree | ✅ YES | Old Hack7 worktree. |
| **9** | `oc-windows/hack7-c` | 404 MB | Old worktree | ✅ YES | Old Hack7 worktree. |
| **10** | `oc-windows/hack7-b` | 295 MB | Old worktree | ✅ YES | Old Hack7 worktree. |
| **11** | `oc-windows/hack7-t` | 93 MB | Old worktree | ✅ YES | Old Hack7 worktree. |
| **12** | `oc-windows/med-w2` | 55 MB | Old worktree | ✅ YES | Old medical worktree. |
| **13** | `oc-sandbox/w1` | 1.0 GB | Sandbox | ✅ YES | Old sandbox workspace. |
| **14** | `oc-sandbox/w5` | 525 MB | Sandbox | ✅ YES | Old sandbox workspace. |
| **15** | `oc-sandbox/_trash` | 128 MB | Sandbox trash | ✅ YES | Literal trash folder. |
| **16** | `oc-sandbox/w2` | 720 KB | Sandbox | ✅ YES | Old sandbox. |
| **17** | `bs_sync/level2` | 523 MB | Old sync | ⚠️ CHECK | Appears to be old sync data. Verify not needed. |
| **18** | `bs_sync/docs` | 210 MB | Old sync | ⚠️ CHECK | Old docs. |
| **19** | `craft-study-local` | **477 MB** | Study project | ✅ YES | Personal study code, not active project. |
| **20** | `mlx-env` | **406 MB** | MLX env | ✅ YES | MLX Python env, rebuildable. |
| **21** | `google-cloud-sdk` | **397 MB** | GCP SDK | ✅ YES | Reinstallable via `gcloud components install`. |
| **22** | `go/pkg` | 225 MB | Go cache | ✅ YES | `go clean -cache` rebuildable. |
| **23** | `Downloads` | 11 MB | Downloads | ✅ YES | Personal files, your call. |
| **24** | `session-export-2026-12-05` | 27 MB | Old export | ✅ YES | Old session export. |
| **25** | `south/runs` | 11 MB | Old runs | ✅ YES | Old runs (separate from Desktop/South). |

---

## FROM DESKTOP PROJECTS (From Deep Plan)

| # | Target | Size | Category |
|---|--------|------|----------|
| **26** | `ZEE/video_finder/.../frozen_results_20261215T191913Z` | **69 GB** | ZEE — HIGH RISK |
| **27** | `South/Datasets/akshardrishti_official` | **27 GB** | South — MEDIUM |
| **28** | `South/handwriting/iiit_indic_hw_words` | **13 GB** | South — MEDIUM |
| **29** | `South/05_returns/vault_vision` | **7.4 GB** | South — MEDIUM |
| **30** | `RAGRL/private/datasets/issuers-2026111{7,8,9}` | **~2.2 GB** | RAGRL — LOW |
| **31** | `RAGRL/private/experiment/ari-faithful` | **2.9 GB** | RAGRL — MEDIUM |
| **32** | `RAGRL/private/experiment/ocr_cache` | **2.3 GB** | RAGRL — LOW |
| **33** | `RAGRL/private/experiment/timing` | **2.1 GB** | RAGRL — MEDIUM |
| **34** | `RAGRL/private/models/ettin-reranker-400m-v1` | **1.5 GB** | RAGRL — LOW (HF) |
| **35** | `South/_archive/bundles` | **2.9 GB** | South — LOW |
| **36** | `South/harness/hack7_phase0_2026-12-02` | 849 MB | South — LOW |
| **37** | `South/harness/pre_lv5` | 391 MB | South — LOW |
| **38** | `RAGRL/private/experiment/issuers-*` (duplicates) | ~916 MB | RAGRL — LOW |
| **39** | `RAGRL/private/experiment/n{1,2}` | 141 MB | RAGRL — LOW |

---

## CANNOT TOUCH (Active Core)

| Target | Size | Reason |
|--------|------|--------|
| `Desktop/South` (core: harness/hack7, Datasets active, handwriting active) | ~70 GB | **Canonical Hack7, active datasets** |
| `Desktop/ZEE` (excl. frozen_results) | ~1 GB | Active contract OCR + video finder |
| `Desktop/RAGRL` (engine, harness, booth, active datasets) | ~8 GB | Active financial RAG/RL |
| `Desktop/Med Dataset` | 4.4 GB | Active prescription OCR |
| `Desktop/VS R&D CP` | 717 MB | Control plane |
| `m0_models/DocLayout-YOLO-DocStructBench` | 39 MB | Possibly used by South |
| `m0_models/fonts` | 500 KB | Possibly used |

---

## TOTALS BY CATEGORY

| Category | Size | Items |
|----------|------|-------|
| **Safe Model Caches (m0_models + old HF)** | **~25 GB** | 1-4 |
| **Safe Old Worktrees/Sandboxes (oc-windows, oc-sandbox)** | **~9 GB** | 5-16 |
| **Safe Tools/Envs (craft-study, mlx-env, gcloud, go)** | **~1.5 GB** | 19-22 |
| **Safe Small/Old (Downloads, exports, runs)** | **~50 MB** | 23-25 |
| **Desktop Projects (Your Decision — High Impact)** | **~135 GB** | 26-39 |
| **Active Core (NO TOUCH)** | **~85 GB** | — |

**GRAND TOTAL POTENTIAL: ~170 GB** (35 already done + ~135 from above)

**SAFE NO-REGRET TOTAL (Items 1-25): ~35 GB** — would bring free space to **~70 GB**

**FULL MAXIMUM (with your approval on Desktop items): ~170 GB** — would bring free space to **~170 GB**

---

## EXECUTION: SAFE NO-REGRET CLEANUP (Items 1-25)

```bash
# Model caches in m0_models (25 GB)
rm -rf /Users/srujansai/m0_models/Qwen3-VL-8B-Instruct
rm -rf /Users/srujansai/m0_models/trocr-base-printed
rm -rf /Users/srujansai/m0_models/PaddleOCR-VL-1.6
rm -rf /Users/srujansai/m0_models/IndicBERTv2-MLM-only

# Old oc-windows worktrees (6.6 GB)
rm -rf /Users/srujansai/oc-windows

# Old oc-sandbox (1.7 GB)
rm -rf /Users/srujansai/oc-sandbox

# Old bs_sync (733 MB) - CHECK FIRST
# rm -rf /Users/srujansai/bs_sync

# Personal study/envs (1.3 GB)
rm -rf /Users/srujansai/craft-study-local
rm -rf /Users/srujansai/mlx-env
rm -rf /Users/srujansai/google-cloud-sdk
rm -rf /Users/srujansai/go/pkg

# Old exports (27 MB)
rm -rf /Users/srujansai/session-export-2026-12-05
rm -rf /Users/srujansai/south

# Downloads (your call - 11 MB)
# rm -rf /Users/srujansai/Downloads/*
```

---

## YOUR DECISION

**Option A: SAFE NO-REGRET ONLY (Items 1-25, ~35 GB more → 70 GB free)**
- No active project impact
- All rebuildable/reinstallable

**Option B: SAFE + DESKTOP APPROVED (Items 1-39 per your selection → up to 170 GB free)**
- Requires your per-item approval for Desktop projects (26-39)

**Reply with:**
- `"SAFE ONLY"` — execute items 1-25 now
- `"SAFE + APPROVE 26,27,28,..."` — safe + specific Desktop items
- `"SAFE + APPROVE ALL DESKTOP"` — everything except active core