# DEEP CLEANUP PLAN — Target: 100-150 GB (Requires Your Decision Per Item)

**Current disk after cache cleanup:** 460 GB total, 393 GB used, **35 GB free** (92% used)

---

## ALREADY DONE (Safe Caches Only): ~35 GB freed
- HuggingFace failed models, Codex/uv/pip/Chrome/Playwright/updater caches

---

## WITHIN ACTIVE PROJECTS — Requires Your Explicit Confirmation Per Item

| # | Target | Size | Project | Risk | Re-downloadable? | Notes |
|---|--------|------|---------|------|------------------|-------|
| 1 | `ZEE/video_finder/next_stage/hosting_verification/hack7_review/frozen_results_20261215T191913Z` | **69 GB** | ZEE Theme B | **HIGH** | Unknown | Frozen Hack7 review snapshot from 2026-12-15. If review complete & results saved elsewhere, may be safe. |
| 2 | `South/Datasets/akshardrishti_official` | **27 GB** | South/Vault Vision | MEDIUM | Likely yes | Official Indic dataset. Verify if actively used by current harness. |
| 3 | `South/handwriting/iiit_indic_hw_words` | **13 GB** | South/Vault Vision | MEDIUM | Likely yes | IIIT Indic handwriting words dataset. |
| 4 | `South/05_returns/vault_vision` | **7.4 GB** | South/Vault Vision | MEDIUM | Unknown | Returns data. Check if actively referenced. |
| 5 | `RAGRL/private/datasets/issuers-20261203` | **4.6 GB** | RAGRL | MEDIUM | Source exists | Latest issuer snapshot. Older versions below may be archivable. |
| 6 | `RAGRL/private/datasets/issuers-20261119` | 992 MB | RAGRL | LOW | Source exists | Dated snapshot (Nov 19). |
| 7 | `RAGRL/private/datasets/issuers-20261118` | 688 MB | RAGRL | LOW | Source exists | Dated snapshot (Nov 18). |
| 8 | `RAGRL/private/datasets/issuers-20261117` | 518 MB | RAGRL | LOW | Source exists | Dated snapshot (Nov 17). |
| 9 | `RAGRL/private/experiment/ari-faithful` | **2.9 GB** | RAGRL | MEDIUM | N/A | Old experiment run. |
| 10 | `RAGRL/private/experiment/ocr_cache` | **2.3 GB** | RAGRL | LOW | Can rebuild | OCR cache, regenerable. |
| 11 | `RAGRL/private/experiment/timing` | **2.1 GB** | RAGRL | MEDIUM | N/A | Old timing experiments. |
| 12 | `RAGRL/private/experiment/timing3` | 137 MB | RAGRL | LOW | N/A | Old timing experiments. |
| 13 | `RAGRL/private/models/ettin-reranker-400m-v1` | **1.5 GB** | RAGRL | LOW | Yes (HF) | Model checkpoint, on HuggingFace. |
| 14 | `South/_archive/bundles` | **2.9 GB** | South | LOW | N/A | Archive bundles, likely safe. |
| 15 | `South/harness/hack7_phase0_2026-12-02` | 849 MB | South | LOW | N/A | Old Hack7 phase 0 (Dec 2). Current is harness/hack7 (16 GB, ACTIVE). |
| 16 | `South/harness/pre_lv5` | 391 MB | South | LOW | N/A | Pre-LV5 harness. |
| 17 | `RAGRL/private/experiment/issuers-20261203` | 318 MB | RAGRL | LOW | N/A | Duplicate of datasets? |
| 18 | `RAGRL/private/experiment/issuers-20261119` | 313 MB | RAGRL | LOW | N/A | Duplicate of datasets? |
| 19 | `RAGRL/private/experiment/issuers-20261118` | 285 MB | RAGRL | LOW | N/A | Duplicate of datasets? |
| 20 | `RAGRL/private/experiment/n2` | 112 MB | RAGRL | LOW | N/A | Old experiment. |
| 21 | `RAGRL/private/experiment/n1` | 29 MB | RAGRL | LOW | N/A | Old experiment. |

---

## CANNOT TOUCH (Active Core)

| Target | Size | Reason |
|--------|------|--------|
| `South/harness/hack7` | 16 GB | **Canonical Hack7** — "must be upgraded first" per protocol |
| `South/harness/lv1` | 849 MB | Active LV1 harness |
| `ZEE/video_finder/next_stage/` (excl. frozen_results) | ~1 GB | Active evaluation |
| `ZEE/contract_ocr` | 1.6 GB | Active contract OCR |
| `RAGRL/private/booth` | 69 MB | Active |
| `RAGRL/engine` | 932 KB | Active |
| `RAGRL/harness` | 584 KB | Active |
| `Med Dataset` | 4.4 GB | Active prescription OCR |
| `VS R&D CP` | 717 MB | Control plane |

---

## SUMMARY BY PROJECT

| Project | Safe Cache Done | Within-Project Potential (Your Decision) | Active Core (NO TOUCH) |
|---------|-----------------|------------------------------------------|------------------------|
| **ZEE** | 0 GB | **69 GB** (frozen_results) | 70 GB |
| **South** | 0 GB | **51 GB** (datasets 27 + handwriting 13 + returns 7.4 + archives 3.7) | 100 GB |
| **RAGRL** | 0 GB | **15 GB** (experiments 8.3 + datasets 6.7 + model 1.5) | 23 GB |
| **Global Caches** | **35 GB** | — | — |

**TOTAL POTENTIAL WITH YOUR APPROVAL: ~135 GB** (would bring free space to ~170 GB)

---

## YOUR DECISION NEEDED

**Reply with the numbers you approve (e.g., "APPROVE 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21" or "APPROVE 1,2,3,4,14" etc.)**

I will NOT delete anything without your explicit per-item approval. Each deletion will be logged.