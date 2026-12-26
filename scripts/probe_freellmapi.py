#!/usr/bin/env python3
"""Bounded FreeLLMAPI health probe; never prints or stores credentials."""

import concurrent.futures
import datetime
import json
import os
from pathlib import Path
import queue
import threading
import time
import urllib.error
import urllib.request

CP_ROOT = Path(__file__).resolve().parents[1]
CONFIG = Path.home() / ".config" / "opencode" / "opencode.json"
OUTPUT = CP_ROOT / "04_dispatch" / "provider_audits" / "freellmapi_health_latest.json"


def classify_http_error(error: urllib.error.HTTPError, body: str) -> str:
    if error.code == 429:
        return "RATE_LIMITED"
    if error.code in (401, 403):
        return "CREDENTIAL_EXPIRED_OR_INVALID"
    if error.code == 404 and "model" in body.lower():
        return "MODEL_RETIRED_OR_UNAVAILABLE"
    return "TEMPORARILY_UNAVAILABLE"


def main() -> None:
    config = json.loads(CONFIG.read_text())
    provider = config["provider"]["freellmapi"]
    key = provider["options"]["apiKey"]
    base = provider["options"]["baseURL"].rstrip("/")
    models = list(provider.get("models", {}))

    request = urllib.request.Request(
        base + "/models", headers={"Authorization": "Bearer " + key}
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        live = {item.get("id") for item in json.load(response).get("data", [])}

    work = queue.Queue()
    for model in models:
        work.put(model)
    stop = threading.Event()
    lock = threading.Lock()
    results = {}

    def probe(model: str) -> dict:
        if model not in live:
            return {
                "model": model,
                "status": "MODEL_RETIRED_OR_UNAVAILABLE",
                "reason": "absent from live /models catalog",
            }
        payload = json.dumps(
            {
                "model": model,
                "messages": [{"role": "user", "content": "Reply OK only."}],
                "max_tokens": 2,
            }
        ).encode()
        request = urllib.request.Request(
            base + "/chat/completions",
            data=payload,
            headers={
                "Authorization": "Bearer " + key,
                "Content-Type": "application/json",
            },
        )
        started = time.time()
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                data = json.load(response)
                returned = data.get("model")
                return {
                    "model": model,
                    "status": "HEALTHY",
                    "http": response.status,
                    "latency_s": round(time.time() - started, 2),
                    "returned_model": returned,
                    "identifier_match": returned in (model, None),
                }
        except urllib.error.HTTPError as error:
            body = error.read(1000).decode(errors="replace")
            status = classify_http_error(error, body)
            if error.code == 429:
                stop.set()
            return {
                "model": model,
                "status": status,
                "http": error.code,
                "latency_s": round(time.time() - started, 2),
                "retry_after": error.headers.get("Retry-After"),
                "error": body[:400],
            }
        except Exception as error:  # Network/timeout/parse failure: temporary by default.
            return {
                "model": model,
                "status": "TEMPORARILY_UNAVAILABLE",
                "latency_s": round(time.time() - started, 2),
                "error": type(error).__name__ + ": " + str(error)[:250],
            }

    def worker() -> None:
        while True:
            try:
                model = work.get_nowait()
            except queue.Empty:
                return
            try:
                if stop.is_set():
                    result = {
                        "model": model,
                        "status": "NOT_TESTED",
                        "reason": "bounded stop after route rate limit",
                    }
                else:
                    result = probe(model)
                with lock:
                    results[model] = result
            finally:
                work.task_done()

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
        list(executor.map(lambda _: worker(), range(2)))

    ordered = [results[model] for model in models]
    output = {
        "tested_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "provider": "freellmapi",
        "live_catalog_count": len(live),
        "configured_count": len(models),
        "bounded_concurrency": 2,
        "results": ordered,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    summary = {}
    for result in ordered:
        status = result["status"]
        summary[status] = summary.get(status, 0) + 1
    print(json.dumps({"output": str(OUTPUT), "summary": summary}, indent=2))


if __name__ == "__main__":
    main()
