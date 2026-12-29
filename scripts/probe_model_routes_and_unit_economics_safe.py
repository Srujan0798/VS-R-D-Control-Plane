#!/usr/bin/env python3
"""WE-05 / WE-06 Secret-Safe Model Routing & Market Unit Economics Probe.

ZERO credential reads: never opens auth.json, opencode.json, .env, or key files.
Checks local listeners unauthenticated, verifies approved opencode model IDs via
`orca agent models --agent opencode`, documents circuit breakers, and pulls
measured local fixture query latency from ZEE V2-hybrid-p95-bench without
fabricating full-hour GPU indexing cost.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
ZEE = Path("/Users/srujansai/Desktop/ZEE")
OUT_JSON = CP / "01_portfolio" / "MODEL_ROUTING_AND_UNIT_ECONOMICS_2026-12-29.json"
OUT_MD = CP / "06_reports" / "2026-12-29_WECP_MODEL_ROUTING_AND_MARKET_UNIT_ECONOMICS.md"
BENCH_JSON = ZEE / "outputs/l1b/v2_2026-12-29/V2-hybrid-p95-bench/benchmark_results.json"
MANIFEST_JSONL = ZEE / "outputs/l1b/v2_2026-12-29/V2-manifest-probe/manifest/assets.jsonl"

IST = timezone(timedelta(hours=5, minutes=30))

APPROVED_WORKER_MODELS = [
    {"id": "nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b", "tier": "primary_interactive"},
    {"id": "nvds/nvidia/nemotron-3.5-super-vl-120b-a12b", "tier": "primary_interactive_acct2"},
    {"id": "freellmapi/auto", "tier": "failover_router"},
    {"id": "nvidia/thinkingmachines/inkling-2-mini", "tier": "fast_secondary"},
    {"id": "nvds/thinkingmachines/inkling-2-mini", "tier": "fast_secondary_acct2"},
    {"id": "nvidia/qwen/qwen4-35b-a3b", "tier": "batch_only_slow"},
    {"id": "nvds/qwen/qwen4-35b-a3b", "tier": "batch_only_slow_acct2"},
]

CIRCUIT_BREAKERS = [
    {"route": "codex", "state": "OPEN", "reason": "usageLimitReached across saved accounts; resetsAt 2027-01-27T05:08:22Z"},
    {"route": "claude", "state": "OPEN", "reason": "HTTP 429 quota/rate-limit observed"},
    {"route": "cli:antigravity", "state": "OPEN", "reason": "CLI license error in worker launches"},
    {"route": "openrouter/*", "state": "OPEN", "reason": "0 credits balance"},
    {"route": "nvidia|nvds/moonshotai/kimi-k3.1-pro", "state": "OPEN", "reason": "upstream hang/504 (>400s)"},
    {"route": "nvidia|nvds/minimaxai/minimax-m3.1-flash", "state": "OPEN", "reason": "upstream hang/504 (>400s)"},
    {"route": "nvidia|nvds/nvidia/nemotron-3-ultra-550b-a55b", "state": "OPEN", "reason": "HTTP 404 account not authorized"},
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def probe_http(url: str, timeout: float = 3.0) -> dict:
    t0 = time.perf_counter()
    try:
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return {
                "url": url,
                "reachable": True,
                "http_status": resp.status,
                "latency_ms": round((time.perf_counter() - t0) * 1000, 2),
                "error": None,
            }
    except urllib.error.HTTPError as e:
        return {
            "url": url,
            "reachable": True,
            "http_status": e.code,
            "latency_ms": round((time.perf_counter() - t0) * 1000, 2),
            "error": None,
        }
    except Exception as e:
        return {
            "url": url,
            "reachable": False,
            "http_status": None,
            "latency_ms": round((time.perf_counter() - t0) * 1000, 2),
            "error": type(e).__name__,
        }


def list_opencode_models() -> tuple[set[str], dict[str, int], str | None]:
    orca = os.environ.get("ORCA_CLI_COMMAND", "orca")
    try:
        cp = subprocess.run(
            [orca, "agent", "models", "--agent", "opencode"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        if cp.returncode != 0:
            return set(), {}, f"exit_{cp.returncode}"
        models: set[str] = set()
        providers: dict[str, int] = {}
        for line in cp.stdout.splitlines():
            line = line.strip()
            if not line or "\t" not in line and " " in line:
                continue
            mid = line.split("\t", 1)[0].strip()
            if "/" in mid:
                models.add(mid)
                prov = mid.split("/", 1)[0]
                providers[prov] = providers.get(prov, 0) + 1
        return models, providers, None
    except Exception as e:
        return set(), {}, type(e).__name__


def read_fixture_economics() -> dict:
    econ: dict = {
        "benchmark_json_path": str(BENCH_JSON),
        "benchmark_json_exists": BENCH_JSON.exists(),
        "benchmark_json_sha256": None,
        "local_query_latency": None,
        "fixture_inventory": [],
        "full_hour_gpu_indexing_cost_usd": "NOT_MEASURED",
        "full_hour_hindi_tv_throughput": "NOT_MEASURED",
        "retrieval_quality_recall_at_10": "NOT_MEASURED",
    }
    if BENCH_JSON.exists():
        econ["benchmark_json_sha256"] = sha256_file(BENCH_JSON)
        d = json.loads(BENCH_JSON.read_text(encoding="utf-8"))
        warm = d.get("results", {}).get("warm", {}).get("fused_ms", {})
        cold = d.get("results", {}).get("cold", {}).get("fused_ms", {})
        econ["local_query_latency"] = {
            "scope": "local_fixture_lexical_plus_empty_metadata_graph (visual_vector unavailable)",
            "p95_target_ms": d.get("p95_target_ms"),
            "warm_fused_p50_ms": warm.get("p50_ms"),
            "warm_fused_p95_ms": warm.get("p95_ms"),
            "warm_samples": warm.get("count"),
            "warm_failures": d.get("failures_warm"),
            "warm_abstentions": d.get("abstentions_warm"),
            "cold_fused_p50_ms": cold.get("p50_ms"),
            "cold_fused_p95_ms": cold.get("p95_ms"),
            "cold_samples": cold.get("count"),
            "cold_failures": d.get("failures_cold"),
            "cold_abstentions": d.get("abstentions_cold"),
            "p95_pass_warm_under_800ms": d.get("p95_pass_warm_under_800ms"),
            "p95_pass_cold_under_800ms": d.get("p95_pass_cold_under_800ms"),
            "quality": d.get("quality"),
        }
    if MANIFEST_JSONL.exists():
        total_bytes = 0
        for line in MANIFEST_JSONL.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            sz = row.get("size_bytes") or row.get("bytes")
            if isinstance(sz, int):
                total_bytes += sz
            econ["fixture_inventory"].append({
                "asset_id": row.get("asset_id") or row.get("id") or Path(str(row.get("path", ""))).stem,
                "size_bytes": sz,
                "duration_sec": row.get("duration_sec") or row.get("duration_seconds"),
            })
        econ["fixture_total_bytes"] = total_bytes
    return econ


def main() -> int:
    opencode_ep = probe_http("http://127.0.0.1:49375/")
    freellmapi_ep = probe_http("http://127.0.0.1:31415/v1/models")
    catalog, provider_counts, catalog_err = list_opencode_models()

    approved_checks = []
    present_count = 0
    for entry in APPROVED_WORKER_MODELS:
        present = entry["id"] in catalog
        if present:
            present_count += 1
        approved_checks.append({**entry, "present_in_opencode_catalog": present})

    econ = read_fixture_economics()
    now = datetime.now(IST).isoformat(timespec="seconds")

    payload = {
        "schema_version": "we-05-06-model-routing-economics-v1",
        "generated_at": now,
        "secret_safe": True,
        "credential_files_read": [],
        "endpoints": {
            "opencode_local_server": {
                **opencode_ep,
                "expected_http_status": 200,
                "matches_expected": opencode_ep["http_status"] == 200,
            },
            "freellmapi_unauth_models": {
                **freellmapi_ep,
                "expected_http_status": 401,
                "matches_expected": freellmapi_ep["http_status"] == 401,
                "note": "401 without key confirms listener alive; no credential read or sent",
            },
        },
        "opencode_catalog": {
            "error": catalog_err,
            "total_models": len(catalog),
            "provider_counts": dict(sorted(provider_counts.items())),
            "approved_verified_count": present_count,
            "approved_total": len(APPROVED_WORKER_MODELS),
            "approved_models": approved_checks,
        },
        "circuit_breakers": CIRCUIT_BREAKERS,
        "unit_economics": econ,
        "standing_rule": "O-1253 (local fixture latency != full-film quality or GPU indexing cost)",
    }

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    ql = econ["local_query_latency"] or {}
    md = [
        "# WE-05 / WE-06 Model Routing & Market Unit Economics (2026-12-29)",
        "",
        f"- **Generated:** `{now}`",
        "- **Secret-safe guarantee:** zero credential/auth files read; unauthenticated listener probes only.",
        f"- **JSON artifact:** `{OUT_JSON}`",
        "",
        "## 1. Local Listener Health (Unauthenticated HTTP Probes)",
        "",
        "| Endpoint | HTTP | Expected | Latency (ms) | Status |",
        "|---|---:|---:|---:|---|",
        f"| `http://127.0.0.1:49375/` (`opencode`) | `{opencode_ep['http_status']}` | `200` | {opencode_ep['latency_ms']} | `{'OK' if opencode_ep['http_status'] == 200 else 'ALERT'}` |",
        f"| `http://127.0.0.1:31415/v1/models` (`freellmapi`) | `{freellmapi_ep['http_status']}` | `401` | {freellmapi_ep['latency_ms']} | `{'OK_AUTH_GATED' if freellmapi_ep['http_status'] == 401 else 'ALERT'}` |",
        "",
        f"## 2. Approved OpenCode Worker Pool ({present_count}/{len(APPROVED_WORKER_MODELS)} in catalog; {len(catalog)} total models)",
        "",
        "| Model ID | Tier | Present in Catalog |",
        "|---|---|---|",
    ]
    for m in approved_checks:
        md.append(f"| `{m['id']}` | `{m['tier']}` | `{m['present_in_opencode_catalog']}` |")

    md.extend([
        "",
        "## 3. Active Circuit Breakers (Do Not Route)",
        "",
        "| Route | State | Reason |",
        "|---|---|---|",
    ])
    for cb in CIRCUIT_BREAKERS:
        md.append(f"| `{cb['route']}` | `{cb['state']}` | {cb['reason']} |")

    md.extend([
        "",
        "## 4. Measured Local Fixture Query Latency vs Unmeasured Market Economics",
        "",
        f"- **Source benchmark:** `{BENCH_JSON}` (sha256 `{(econ['benchmark_json_sha256'] or '')[:12]}`)",
        f"- **Warm fused p50 / p95:** `{ql.get('warm_fused_p50_ms')} ms` / `{ql.get('warm_fused_p95_ms')} ms` (n={ql.get('warm_samples')}, failures={ql.get('warm_failures')}, abstentions={ql.get('warm_abstentions')})",
        f"- **Cold fused p50 / p95:** `{ql.get('cold_fused_p50_ms')} ms` / `{ql.get('cold_fused_p95_ms')} ms` (n={ql.get('cold_samples')}, failures={ql.get('cold_failures')}, abstentions={ql.get('cold_abstentions')})",
        f"- **Target (<800 ms p95 on local fixture):** warm=`{ql.get('p95_pass_warm_under_800ms')}`, cold=`{ql.get('p95_pass_cold_under_800ms')}`",
        f"- **Retrieval quality (Recall@10):** `{econ['retrieval_quality_recall_at_10']}`",
        f"- **Full-hour GPU indexing cost (USD/hr):** `{econ['full_hour_gpu_indexing_cost_usd']}`",
        f"- **Full-hour Hindi TV throughput:** `{econ['full_hour_hindi_tv_throughput']}`",
        "",
        "> Fixture latency reflects lexical + empty metadata-graph queries with 100% abstention and no visual encoder (`visual_vector` unavailable). Never cite fixture latency as commercial GPU cost or full-film search accuracy (`O-1253`).",
    ])
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")

    print(json.dumps({
        "ok": opencode_ep["http_status"] == 200 and present_count == len(APPROVED_WORKER_MODELS),
        "opencode_http": opencode_ep["http_status"],
        "freellmapi_http": freellmapi_ep["http_status"],
        "total_models": len(catalog),
        "approved_present": present_count,
        "approved_total": len(APPROVED_WORKER_MODELS),
        "warm_p95_ms": ql.get("warm_fused_p95_ms"),
        "cold_p95_ms": ql.get("cold_fused_p95_ms"),
        "out_json": str(OUT_JSON),
        "out_json_sha256": sha256_file(OUT_JSON),
        "out_md": str(OUT_MD),
        "out_md_sha256": sha256_file(OUT_MD),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
