# WE-05 / WE-06 Model Routing & Market Unit Economics (2026-12-29)

- **Generated:** `2026-12-29T15:33:50+05:30`
- **Secret-safe guarantee:** zero credential/auth files read; unauthenticated listener probes only.
- **JSON artifact:** `/Users/srujansai/Desktop/VS R&D CP/01_portfolio/MODEL_ROUTING_AND_UNIT_ECONOMICS_2026-12-29.json`

## 1. Local Listener Health (Unauthenticated HTTP Probes)

| Endpoint | HTTP | Expected | Latency (ms) | Status |
|---|---:|---:|---:|---|
| `http://127.0.0.1:49375/` (`opencode`) | `200` | `200` | 19.11 | `OK` |
| `http://127.0.0.1:31415/v1/models` (`freellmapi`) | `401` | `401` | 3.44 | `OK_AUTH_GATED` |

## 2. Approved OpenCode Worker Pool (7/7 in catalog; 95 total models)

| Model ID | Tier | Present in Catalog |
|---|---|---|
| `nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b` | `primary_interactive` | `True` |
| `nvds/nvidia/nemotron-3.5-super-vl-120b-a12b` | `primary_interactive_acct2` | `True` |
| `freellmapi/auto` | `failover_router` | `True` |
| `nvidia/thinkingmachines/inkling-2-mini` | `fast_secondary` | `True` |
| `nvds/thinkingmachines/inkling-2-mini` | `fast_secondary_acct2` | `True` |
| `nvidia/qwen/qwen4-35b-a3b` | `batch_only_slow` | `True` |
| `nvds/qwen/qwen4-35b-a3b` | `batch_only_slow_acct2` | `True` |

## 3. Active Circuit Breakers (Do Not Route)

| Route | State | Reason |
|---|---|---|
| `codex` | `OPEN` | usageLimitReached across saved accounts; resetsAt 2027-01-27T05:08:22Z |
| `claude` | `OPEN` | HTTP 429 quota/rate-limit observed |
| `cli:antigravity` | `OPEN` | CLI license error in worker launches |
| `openrouter/*` | `OPEN` | 0 credits balance |
| `nvidia|nvds/moonshotai/kimi-k3.1-pro` | `OPEN` | upstream hang/504 (>400s) |
| `nvidia|nvds/minimaxai/minimax-m3.1-flash` | `OPEN` | upstream hang/504 (>400s) |
| `nvidia|nvds/nvidia/nemotron-3-ultra-550b-a55b` | `OPEN` | HTTP 404 account not authorized |

## 4. Measured Local Fixture Query Latency vs Unmeasured Market Economics

- **Source benchmark:** `/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-hybrid-p95-bench/benchmark_results.json` (sha256 `cfac9b6928bc`)
- **Warm fused p50 / p95:** `0.15724992752075195 ms` / `0.16987502574920654 ms` (n=500, failures=0, abstentions=500)
- **Cold fused p50 / p95:** `0.29133403301239014 ms` / `0.33354103565216064 ms` (n=300, failures=0, abstentions=300)
- **Target (<800 ms p95 on local fixture):** warm=`True`, cold=`True`
- **Retrieval quality (Recall@10):** `NOT_MEASURED`
- **Full-hour GPU indexing cost (USD/hr):** `NOT_MEASURED`
- **Full-hour Hindi TV throughput:** `NOT_MEASURED`

> Fixture latency reflects lexical + empty metadata-graph queries with 100% abstention and no visual encoder (`visual_vector` unavailable). Never cite fixture latency as commercial GPU cost or full-film search accuracy (`O-1253`).
