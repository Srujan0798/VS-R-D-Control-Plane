#!/usr/bin/env python3
"""Bounded live checks for configured provider routes. Secrets stay in their stores."""

import concurrent.futures
import datetime
import json
import os
from pathlib import Path
import sqlite3
import time
import urllib.error
import urllib.request

CP_ROOT = Path(__file__).resolve().parents[1]
OUTPUT = CP_ROOT / "04_dispatch" / "provider_audits" / "other_providers_health_latest.json"
DB = Path.home() / ".local" / "share" / "opencode" / "opencode.db"


def credential(connection, integration_id):
    row = connection.execute(
        "select value from credential where integration_id=? and active=1",
        (integration_id,),
    ).fetchone()
    return json.loads(row[0]) if row else None


def status_for_http(code, body):
    lowered = body.lower()
    if code == 429:
        return "RATE_LIMITED"
    if code == 403 and "1010" in lowered:
        return "TEMPORARILY_UNAVAILABLE"
    if code in (401, 403):
        return "CREDENTIAL_EXPIRED_OR_INVALID"
    if code == 404 and "model" in lowered:
        return "MODEL_RETIRED_OR_UNAVAILABLE"
    if code == 402 or "usage limit" in lowered or "plan limit" in lowered:
        return "RATE_LIMITED"
    return "TEMPORARILY_UNAVAILABLE"


def chat_probe(provider, model, base, key, extra_headers=None):
    payload = json.dumps(
        {
            "model": model,
            "messages": [{"role": "user", "content": "Reply OK only."}],
            "max_tokens": 2,
        }
    ).encode()
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    headers.update(extra_headers or {})
    request = urllib.request.Request(
        base.rstrip("/") + "/chat/completions", data=payload, headers=headers
    )
    started = time.time()
    try:
        with urllib.request.urlopen(request, timeout=40) as response:
            data = json.load(response)
            return {
                "provider": provider,
                "model": model,
                "status": "HEALTHY",
                "http": response.status,
                "latency_s": round(time.time() - started, 2),
                "returned_model": data.get("model"),
            }
    except urllib.error.HTTPError as error:
        body = error.read(1500).decode(errors="replace")
        return {
            "provider": provider,
            "model": model,
            "status": status_for_http(error.code, body),
            "http": error.code,
            "latency_s": round(time.time() - started, 2),
            "retry_after": error.headers.get("Retry-After"),
            "error": body[:500],
        }
    except Exception as error:
        return {
            "provider": provider,
            "model": model,
            "status": "TEMPORARILY_UNAVAILABLE",
            "latency_s": round(time.time() - started, 2),
            "error": type(error).__name__ + ": " + str(error)[:250],
        }


def google_probe(key):
    model = "gemini-3.5-flash-lite"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    payload = json.dumps(
        {
            "contents": [{"role": "user", "parts": [{"text": "Reply OK only."}]}],
            "generationConfig": {"maxOutputTokens": 4},
        }
    ).encode()
    request = urllib.request.Request(
        url,
        data=payload,
        headers={"x-goog-api-key": key, "Content-Type": "application/json"},
    )
    started = time.time()
    try:
        with urllib.request.urlopen(request, timeout=40) as response:
            data = json.load(response)
            return {
                "provider": "google / google-ai-studio",
                "model": model,
                "status": "HEALTHY",
                "http": response.status,
                "latency_s": round(time.time() - started, 2),
                "returned_model": data.get("modelVersion"),
            }
    except urllib.error.HTTPError as error:
        body = error.read(1500).decode(errors="replace")
        return {
            "provider": "google / google-ai-studio",
            "model": model,
            "status": status_for_http(error.code, body),
            "http": error.code,
            "latency_s": round(time.time() - started, 2),
            "error": body[:500],
        }
    except Exception as error:
        return {
            "provider": "google / google-ai-studio",
            "model": model,
            "status": "TEMPORARILY_UNAVAILABLE",
            "latency_s": round(time.time() - started, 2),
            "error": type(error).__name__ + ": " + str(error)[:250],
        }


def groq_probe(key):
    request = urllib.request.Request(
        "https://api.groq.com/openai/v1/models",
        headers={"Authorization": "Bearer " + key},
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            models = {item.get("id") for item in json.load(response).get("data", [])}
    except Exception as error:
        return {
            "provider": "groq",
            "model": None,
            "status": "TEMPORARILY_UNAVAILABLE",
            "error": type(error).__name__ + ": " + str(error)[:250],
        }
    preferences = ["llama-3.3-70b-versatile", "llama-3.1-8b-instant"]
    model = next((item for item in preferences if item in models), None)
    if not model:
        return {
            "provider": "groq",
            "model": None,
            "status": "NOT_TESTED",
            "reason": "neither bounded preferred model is in the live catalog",
            "live_catalog_count": len(models),
        }
    return chat_probe("groq", model, "https://api.groq.com/openai/v1", key)


def openrouter_probe(key):
    request = urllib.request.Request(
        "https://openrouter.ai/api/v1/models",
        headers={"Authorization": "Bearer " + key},
    )
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            models = {item.get("id") for item in json.load(response).get("data", [])}
    except Exception as error:
        return {
            "provider": "openrouter",
            "model": None,
            "status": "TEMPORARILY_UNAVAILABLE",
            "error": type(error).__name__ + ": " + str(error)[:250],
        }
    preferences = [
        "nvidia/nemotron-3-ultra-550b-a55b:free",
        "z-ai/glm-5.3-flash:free",
        "deepseek/deepseek-v4.1-flash:free",
    ]
    model = next((item for item in preferences if item in models), None)
    if not model:
        return {
            "provider": "openrouter",
            "model": None,
            "status": "NOT_TESTED",
            "reason": "no bounded preferred free model in live catalog",
        }
    return chat_probe("openrouter", model, "https://openrouter.ai/api/v1", key)


def main():
    connection = sqlite3.connect("file:" + str(DB) + "?mode=ro", uri=True)
    jobs = []

    nvidia = credential(connection, "nvidia")
    if nvidia:
        jobs.append(
            (
                "nvidia-account1",
                chat_probe,
                (
                    "nvidia-account1",
                    "minimaxai/minimax-m3.1-flash",
                    "https://integrate.api.nvidia.com/v1",
                    nvidia["key"],
                ),
            )
        )

    zai = credential(connection, "zai")
    if zai:
        jobs.append(
            (
                "zai",
                chat_probe,
                ("zai", "glm-4.5-flash", "https://api.z.ai/api/paas/v4", zai["key"]),
            )
        )

    zai_plan = credential(connection, "zai-coding-plan")
    if zai_plan:
        jobs.append(
            (
                "zai-coding-plan",
                chat_probe,
                (
                    "zai-coding-plan",
                    "glm-5.3",
                    "https://api.z.ai/api/coding/paas/v4",
                    zai_plan["key"],
                ),
            )
        )

    minimax_plan = credential(connection, "minimax-coding-plan")
    if minimax_plan:
        jobs.append(
            (
                "minimax-coding-plan",
                chat_probe,
                (
                    "minimax-coding-plan",
                    "MiniMax-M4",
                    "https://api.minimax.io/v1",
                    minimax_plan["key"],
                ),
            )
        )

    google = credential(connection, "google")
    if google:
        jobs.append(("google", google_probe, (google["key"],)))

    groq = credential(connection, "groq")
    if groq:
        jobs.append(("groq", groq_probe, (groq["key"],)))

    openrouter = credential(connection, "openrouter")
    if openrouter:
        jobs.append(("openrouter", openrouter_probe, (openrouter["key"],)))

    opencode = credential(connection, "opencode")
    if opencode and opencode.get("access"):
        jobs.append(
            (
                "opencode-zen",
                chat_probe,
                (
                    "opencode-zen",
                    "subq-savant-1.4-free",
                    "https://opencode.ai/zen/v1",
                    opencode["access"],
                ),
            )
        )

    def run(job):
        _, function, args = job
        try:
            return function(*args)
        except Exception as error:
            return {
                "provider": job[0],
                "status": "TEMPORARILY_UNAVAILABLE",
                "error": type(error).__name__ + ": " + str(error)[:250],
            }

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(run, jobs))

    output = {
        "tested_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "bounded_concurrency": 2,
        "results": results,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
