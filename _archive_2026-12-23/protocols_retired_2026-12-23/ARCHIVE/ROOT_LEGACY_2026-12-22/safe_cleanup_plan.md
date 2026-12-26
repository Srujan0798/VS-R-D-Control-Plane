# SAFE CLEANUP PLAN — Target: ~35 GB from caches only

**Current disk:** 460 GB total, 426 GB used, **2.0 GB free** (100% full)
**Active projects (CANNOT TOUCH):**
- South (Vault Vision/Vajrastra) — 100 GB — Canonical Hack7, MUST PRESERVE
- ZEE (Theme A + B) — 70 GB — Active OCR contracts + video finder
- RAGRL — 23 GB — Active financial due-diligence
- Med Dataset — 4.4 GB — Active prescription OCR
- VS R&D CP — 717 MB — Control plane

---

## SAFE CACHE TARGETS (~35 GB total)

| Target | Size | Safe? | Notes |
|--------|------|-------|-------|
| `~/.cache/huggingface/hub/models--Qwen--Qwen3-VL-8B-Instruct` | **14 GB** | ✅ YES | Failed download (PID 93233 killed), not used — medical uses qwen2.5vl:7b from Ollama on RTX 5090 |
| `~/.cache/huggingface/hub/models--Systran--faster-whisper-large-v3` | 2.4 GB | ✅ YES | Can re-download if needed |
| `~/.cache/huggingface/hub/models--mlx-community--whisper-large-v3-turbo` | 1.5 GB | ✅ YES | Can re-download |
| `~/.cache/huggingface/hub/models--timm--ViT-B-16-SigLIP2` | 1.4 GB | ✅ YES | Can re-download |
| `~/.cache/huggingface/hub/models--docling-project--docling-models` | 342 MB | ✅ YES | Can re-download |
| `~/.cache/huggingface/hub/models--docling-project--docling-layout-heron` | 164 MB | ✅ YES | Can re-download |
| `~/.cache/codex-runtimes` | **2.8 GB** | ✅ YES | Codex managed, rebuilds automatically |
| `~/.cache/uv` | **1.1 GB** | ✅ YES | Python package cache, rebuilds |
| `~/Library/Caches/Google` | **4.7 GB** | ✅ YES | Chrome cache, safe |
| `~/Library/Caches/ms-playwright-mcp` | **1.9 GB** | ✅ YES | Playwright browsers, re-installable |
| `~/Library/Caches/com.todesktop.230313mzl4w4u92.ShipIt` | 964 MB | ✅ YES | Updater cache |
| `~/Library/Caches/orca-updater` | 516 MB | ✅ YES | Updater cache |
| `~/Library/Caches/pip` | 421 MB | ✅ YES | Pip cache, rebuilds |
| `~/Library/Caches/Homebrew` | 313 MB | ✅ YES | Homebrew cache, rebuilds |
| `~/Library/Caches/ollama` | 226 MB | ✅ YES | Ollama cache, models in `~/.ollama/models` |
| Other small caches | ~1 GB | ✅ YES | Various updater/tool caches |

**TOTAL SAFE: ~35 GB**

---

## WHAT CANNOT BE CLEANED (Active Projects)

| Project | Size | Reason |
|---------|------|--------|
| South / Vault Vision | 100 GB | Canonical Hack7 source, datasets, harness — **PRESERVE** |
| ZEE | 70 GB | Active contract OCR + video finder — **PRESERVE** |
| RAGRL | 23 GB | Active financial RAG/RL — **PRESERVE** |
| Med Dataset | 4.4 GB | Active prescription OCR — **PRESERVE** |
| VS R&D CP | 717 MB | Control plane — **PRESERVE** |

---

## EXECUTION PLAN

Run this to free ~35 GB:

```bash
# Hugging Face - remove failed/unused models (KEEP: none currently needed locally)
rm -rf ~/.cache/huggingface/hub/models--Qwen--Qwen3-VL-8B-Instruct
rm -rf ~/.cache/huggingface/hub/models--Systran--faster-whisper-large-v3
rm -rf ~/.cache/huggingface/hub/models--mlx-community--whisper-large-v3-turbo
rm -rf ~/.cache/huggingface/hub/models--timm--ViT-B-16-SigLIP2
rm -rf ~/.cache/huggingface/hub/models--docling-project--docling-models
rm -rf ~/.cache/huggingface/hub/models--docling-project--docling-layout-heron

# Codex runtimes
rm -rf ~/.cache/codex-runtimes

# uv cache
rm -rf ~/.cache/uv

# Chrome cache
rm -rf ~/Library/Caches/Google

# Playwright MCP
rm -rf ~/Library/Caches/ms-playwright-mcp

# Updater caches
rm -rf ~/Library/Caches/com.todesktop.230313mzl4w4u92.ShipIt
rm -rf ~/Library/Caches/orca-updater
rm -rf ~/Library/Caches/@getpaseodesktop-updater
rm -rf ~/Library/Caches/freellmapi-desktop-updater
rm -rf ~/Library/Caches/kepler-updater

# Pip cache
rm -rf ~/Library/Caches/pip

# Homebrew cache
rm -rf ~/Library/Caches/Homebrew

# Ollama cache (models stay in ~/.ollama/models)
rm -rf ~/Library/Caches/ollama
```

---

## CONFIRMATION REQUIRED

**This will free ~35 GB (not 100-170 GB).** The remaining 65-135 GB would require deleting active project data, which is NOT safe.

**Reply "CONFIRM" to execute the above cleanup.**