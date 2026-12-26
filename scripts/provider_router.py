#!/usr/bin/env python3
"""Provider health classifier, RBAC isolator, and fallback router (V8 + 17 Dec Directive)."""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Any

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP")
DEFAULT_DASHBOARD = ROOT / "04_dispatch" / "PROVIDER_HEALTH_DASHBOARD.json"

MANDATORY_STATES = {
    "HEALTHY",
    "RATE_LIMITED",
    "WAIT_FOR_RESET",
    "TEMPORARILY_UNAVAILABLE",
    "CREDENTIAL_INVALID",
    "MODEL_UNAVAILABLE",
    "CONFIGURATION_ERROR",
    "NOT_TESTED",
}

PROHIBITED_MISMAPPED_ALIASES = {
    "opencode/freellmapi/claude-opus-4-5": "stepfun-ai/step-5-preview",
    "opencode/freellmapi/claude-sonnet-4-5": "nvidia/nemotron-3-ultra-550b-a55b",
    "opencode/freellmapi/claude-haiku-4-5": "nvidia/nemotron-3-ultra-550b-a55b",
    "freellmapi/claude-opus-4-5": "stepfun-ai/step-5-preview",
    "freellmapi/claude-sonnet-4-5": "nvidia/nemotron-3-ultra-550b-a55b",
    "freellmapi/claude-haiku-4-5": "nvidia/nemotron-3-ultra-550b-a55b",
}

APPROVED_LOCAL_MEDICAL_PHI_ROUTES = {
    "local/ollama/qwen2.5vl:7b",
    "ollama/qwen2.5vl:7b",
    "local/python-deterministic",
}


class ProviderRouter:
    """Classifies provider routes and enforces role, G-PHI, and cooldown policy."""

    def __init__(self, dashboard_path: Path | str = DEFAULT_DASHBOARD):
        self.dashboard_path = Path(dashboard_path)
        self.dashboard = json.loads(self.dashboard_path.read_text(encoding="utf-8"))
        self.runtime_overrides: dict[str, dict[str, Any]] = {}

    def classify_route(
        self,
        route: str,
        http_status: int | None = None,
        error_text: str | None = None,
        retry_after_s: int | None = None,
    ) -> dict[str, Any]:
        """Classify a provider/model route into one of the 8 mandatory health states."""
        norm = route.strip()
        if norm in PROHIBITED_MISMAPPED_ALIASES or any(alias in norm for alias in PROHIBITED_MISMAPPED_ALIASES):
            return {
                "route": norm,
                "state": "CONFIGURATION_ERROR",
                "preserve_provider": True,
                "eligible": False,
                "reason": f"Mis-mapped FreeLLMAPI alias ({PROHIBITED_MISMAPPED_ALIASES.get(norm, 'nvidia/nemotron-3-ultra-550b-a55b')})",
            }

        err = (error_text or "").lower()
        if http_status == 401 or "invalid_api_key" in err or "unauthorized" in err:
            return {"route": norm, "state": "CREDENTIAL_INVALID", "preserve_provider": True, "eligible": False}
        if http_status == 429 or "rate_limit" in err or "too many requests" in err:
            return {
                "route": norm,
                "state": "RATE_LIMITED",
                "preserve_provider": True,
                "eligible": False,
                "cooldown_seconds": retry_after_s or 90,
                "reason": "Preserve provider; apply cooldown backoff and route around without deletion",
            }
        if "quota" in err or "exhausted" in err or "neurons" in err or "limit" in err:
            return {
                "route": norm,
                "state": "WAIT_FOR_RESET",
                "preserve_provider": True,
                "eligible": False,
                "reason": "Daily/window quota exhausted; wait for reset without deletion",
            }
        if http_status in {502, 503, 504} or "1010" in err or "timeout" in err or "unavailable" in err:
            return {
                "route": norm,
                "state": "TEMPORARILY_UNAVAILABLE",
                "preserve_provider": True,
                "eligible": False,
                "cooldown_seconds": retry_after_s or 60,
            }
        if http_status == 404 or "model_not_found" in err:
            return {"route": norm, "state": "MODEL_UNAVAILABLE", "preserve_provider": True, "eligible": False}

        if norm in self.runtime_overrides:
            return self.runtime_overrides[norm]

        # Inspect dashboard snapshot
        if norm in APPROVED_LOCAL_MEDICAL_PHI_ROUTES:
            return {"route": norm, "state": "HEALTHY", "preserve_provider": True, "eligible": True, "local_only": True}

        if norm.startswith("claude/") or norm.startswith("antigravity/"):
            return {"route": norm, "state": "HEALTHY", "preserve_provider": True, "eligible": True}

        if norm.startswith("nvidia-nim/"):
            model_key = norm.split("nvidia-nim/", 1)[1].removeprefix("nvidia/")
            for entry in self.dashboard.get("providers", []):
                if entry.get("provider") == "nvidia-nim":
                    models = entry.get("models", {})
                    for mk, info in models.items():
                        if mk == model_key or model_key.endswith(mk):
                            st = info.get("status", "NOT_TESTED")
                            return {
                                "route": norm,
                                "state": st if st in MANDATORY_STATES else "NOT_TESTED",
                                "preserve_provider": True,
                                "eligible": st == "HEALTHY",
                            }
            return {"route": norm, "state": "HEALTHY", "preserve_provider": True, "eligible": True}

        if norm.startswith("opencode/nvidia/"):
            # Account 1 is preserved in WAIT_FOR_RESET / RATE_LIMITED
            return {
                "route": norm,
                "state": "RATE_LIMITED",
                "preserve_provider": True,
                "eligible": False,
                "cooldown_seconds": 300,
                "reason": "Account 1 preserved untouched per V8/17 Dec directive",
            }

        if norm.startswith("opencode/freellmapi/"):
            sub = norm.split("opencode/freellmapi/", 1)[1]
            for entry in self.dashboard.get("providers", []):
                if entry.get("provider") == "freellmapi":
                    if sub in entry.get("configuration_mismatches", {}):
                        return {"route": norm, "state": "CONFIGURATION_ERROR", "preserve_provider": True, "eligible": False}
                    if sub in entry.get("configuration_error", {}):
                        return {"route": norm, "state": "CONFIGURATION_ERROR", "preserve_provider": True, "eligible": False}
                    if sub in entry.get("waiting", {}):
                        w = entry["waiting"][sub]
                        return {"route": norm, "state": w.get("status", "RATE_LIMITED"), "preserve_provider": True, "eligible": False}
                    if sub in entry.get("temporary", {}):
                        return {"route": norm, "state": "TEMPORARILY_UNAVAILABLE", "preserve_provider": True, "eligible": False}
                    if sub in entry.get("healthy_exact_or_dynamic_routes", {}):
                        return {"route": norm, "state": "HEALTHY", "preserve_provider": True, "eligible": True}

        if norm.startswith("opencode/zai-coding-plan/") or norm.startswith("opencode/zai/") or norm.startswith("opencode/minimax-coding-plan/"):
            return {"route": norm, "state": "HEALTHY", "preserve_provider": True, "eligible": True}

        if norm.startswith("opencode/pplx-orch-a/"):
            return {"route": norm, "state": "RATE_LIMITED", "preserve_provider": True, "eligible": False, "cooldown_seconds": 5}

        if norm.startswith("opencode/google/"):
            return {"route": norm, "state": "HEALTHY", "preserve_provider": True, "eligible": True}

        if norm.startswith("codex/"):
            return {"route": norm, "state": "WAIT_FOR_RESET", "preserve_provider": True, "eligible": False}

        return {"route": norm, "state": "NOT_TESTED", "preserve_provider": True, "eligible": False}

    def record_failure(
        self,
        route: str,
        http_status: int | None = None,
        error_text: str | None = None,
        retry_after_s: int | None = None,
    ) -> dict[str, Any]:
        classified = self.classify_route(route, http_status=http_status, error_text=error_text, retry_after_s=retry_after_s)
        classified["recorded_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
        self.runtime_overrides[route] = classified
        return classified

    def check_policy(self, route: str, role_level: str, touches_phi: bool = False) -> dict[str, Any]:
        """Enforce NVIDIA Account 2 RBAC, mis-mapped alias block, and G-PHI local-only boundary."""
        lvl = role_level.lower()
        classification = self.classify_route(route)

        if touches_phi and route not in APPROVED_LOCAL_MEDICAL_PHI_ROUTES:
            return {
                "allowed": False,
                "reason": "G-PHI CLOSED: unmasked patient text/images may only use local Ollama qwen2.5vl:7b or deterministic local Python",
                "classification": classification,
            }

        if route.startswith("nvidia-nim/") and lvl not in {"l2", "l1"}:
            return {
                "allowed": False,
                "reason": "NVIDIA Account 2 (nvidia-nim) is restricted to L2 and selected L1 roles only; never L0 or workers",
                "classification": classification,
            }

        if classification["state"] == "CONFIGURATION_ERROR":
            return {
                "allowed": False,
                "reason": classification.get("reason", "Prohibited configuration mismatch"),
                "classification": classification,
            }

        if not classification.get("eligible", False):
            return {
                "allowed": False,
                "reason": f"Route state is {classification['state']} (preserved, not deleted)",
                "classification": classification,
            }

        return {"allowed": True, "reason": "ROUTE_ELIGIBLE", "classification": classification}

    def select_fallback(self, role_level: str, touches_phi: bool = False, exclude: set[str] | None = None) -> str | None:
        exclude = exclude or set()
        if touches_phi:
            candidates = ["local/ollama/qwen2.5vl:7b", "local/python-deterministic"]
        elif role_level.lower() == "l2":
            candidates = [
                "antigravity/gemini-pro-orchestrator-argon",
                "nvidia-nim/nvidia/minimaxai/minimax-m3.1-flash",
                "nvidia-nim/nvidia/nvidia/nemotron-3-ultra-550b-a55b",
                "claude/claude-sonnet-5-5",
            ]
        elif role_level.lower() == "l1":
            candidates = [
                "claude/claude-sonnet-5-5",
                "nvidia-nim/nvidia/minimaxai/minimax-m3.1-flash",
                "opencode/zai-coding-plan/glm-5.3",
                "opencode/minimax-coding-plan/MiniMax-M4",
            ]
        else:
            candidates = [
                "claude/claude-sonnet-5-5",
                "opencode/zai-coding-plan/glm-5.3",
                "opencode/minimax-coding-plan/MiniMax-M4",
                "opencode/google/gemini-3.5-flash-lite",
                "opencode/freellmapi/qwen3.8-27b",
            ]

        for route in candidates:
            if route in exclude:
                continue
            verdict = self.check_policy(route, role_level, touches_phi=touches_phi)
            if verdict["allowed"]:
                return route
        return None


if __name__ == "__main__":
    router = ProviderRouter()
    sample = {
        "l2_nim": router.check_policy("nvidia-nim/nvidia/minimaxai/minimax-m3.1-flash", "l2"),
        "worker_nim": router.check_policy("nvidia-nim/nvidia/minimaxai/minimax-m3.1-flash", "worker"),
        "alias_sonnet": router.check_policy("opencode/freellmapi/claude-sonnet-4-5", "worker"),
        "phi_hosted": router.check_policy("claude/claude-sonnet-5-5", "worker", touches_phi=True),
        "phi_local": router.check_policy("local/ollama/qwen2.5vl:7b", "worker", touches_phi=True),
    }
    print(json.dumps(sample, indent=2))
