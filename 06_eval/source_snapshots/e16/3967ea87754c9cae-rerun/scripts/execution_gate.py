#!/usr/bin/env python3
"""Mandatory pre-dispatch execution gate (17 Dec Master Execution Directive §1, Gate G2)."""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP")
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from provider_router import ProviderRouter  # noqa: E402
from task_checkpoint_store import TaskCheckpointStore  # noqa: E402

PAUSED_OR_HELD_LANES = {"rag_rl", "vault_vision", "p05_second_brain"}
VALID_REPORT_TARGETS = {
    "worker": {"l0"},
    "l0": {"l1"},
    "l1": {"l2"},
    "l2": {"owner"},
}

REQUIRED_RULE_FILES = [
    ROOT / "00_governance" / "STANDING_ORDERS.md",
    ROOT / "00_governance" / "OWNER_CONCERNS_AS_RULES_2026-12-13.md",
    ROOT / "00_governance" / "V8_PROVIDER_RESILIENCE_EXECUTION_CONTINUITY_AGENT_HYGIENE.md",
    ROOT / "00_governance" / "VIGILANTE_V_VS_RDCP_FOUNDATIONAL_PROTOCOL.md",
]

REQUIRED_GATE_SCRIPTS = [
    SCRIPTS_DIR / "runtime_health_check.py",
    SCRIPTS_DIR / "provider_router.py",
    SCRIPTS_DIR / "task_checkpoint_store.py",
    SCRIPTS_DIR / "execution_gate.py",
]


def _append_health_event(events_path: Path, payload: dict[str, Any]) -> None:
    events_path.parent.mkdir(parents=True, exist_ok=True)
    with events_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, separators=(",", ":")) + "\n")


def validate_dispatch(
    *,
    lane: str,
    role_level: str,
    target_report_level: str,
    route: str,
    context_loaded: bool = True,
    touches_phi: bool = False,
    generator_route: str | None = None,
    verifier_route: str | None = None,
    store: TaskCheckpointStore | None = None,
    router: ProviderRouter | None = None,
    runtime_dashboard_path: Path | str = ROOT / "04_dispatch" / "RUNTIME_HEALTH_DASHBOARD.json",
    events_path: Path | str = ROOT / "04_dispatch" / "runtime_health_events.jsonl",
    rule_files: list[Path] | None = None,
    gate_scripts: list[Path] | None = None,
    skill_paths: list[Path] | None = None,
) -> dict[str, Any]:
    """Run all 6 mandatory pre-dispatch checks; on failure block and record a repair task."""
    store = store or TaskCheckpointStore()
    router = router or ProviderRouter()
    rule_files = rule_files if rule_files is not None else REQUIRED_RULE_FILES
    gate_scripts = gate_scripts if gate_scripts is not None else REQUIRED_GATE_SCRIPTS
    events_path = Path(events_path)

    def block(reason: str, gate_name: str, extra: dict[str, Any] | None = None) -> dict[str, Any]:
        repair = store.add_repair_task(
            gate_name=gate_name,
            reason=reason,
            context={"lane": lane, "role_level": role_level, "route": route, **(extra or {})},
        )
        _append_health_event(
            events_path,
            {
                "time": dt.datetime.now(dt.timezone.utc).isoformat(),
                "event": "EXECUTION_GATE_BLOCKED",
                "gate_name": gate_name,
                "lane": lane,
                "role_level": role_level,
                "reason": reason,
                "repair_task_id": repair["repair_task_id"],
            },
        )
        return {
            "allowed": False,
            "blocked_reason": reason,
            "gate_name": gate_name,
            "repair_task_id": repair["repair_task_id"],
        }

    # 1. Persistent operating rules exist
    missing_rules = [str(p) for p in rule_files if not Path(p).exists()]
    if missing_rules:
        return block(f"Missing persistent operating rules: {missing_rules}", "G2_RULES_MISSING")

    # 2. Required skills & tools registered
    if skill_paths:
        missing_skills = [str(p) for p in skill_paths if not Path(p).exists()]
        if missing_skills:
            return block(f"Missing required skills/tools: {missing_skills}", "G2_SKILLS_MISSING")

    # 3. Executable gates available
    missing_gates = [str(p) for p in gate_scripts if not Path(p).exists()]
    if missing_gates:
        return block(f"Missing executable gate scripts: {missing_gates}", "G2_GATES_MISSING")

    # 4. Project & role context loaded + paused lane guard + hierarchy guard + verifier separation
    if not context_loaded:
        return block("Project/role context not loaded before dispatch", "G2_CONTEXT_MISSING")

    norm_lane = lane.strip().lower()
    if norm_lane in PAUSED_OR_HELD_LANES:
        return block(f"Lane '{norm_lane}' is PAUSED_BY_OWNER / HOLD; dispatch prohibited without explicit reactivation", "G2_PAUSED_LANE")

    lvl = role_level.strip().lower()
    rep = target_report_level.strip().lower()
    allowed_targets = VALID_REPORT_TARGETS.get(lvl)
    if not allowed_targets or rep not in allowed_targets:
        return block(
            f"Hierarchy violation: {lvl} may only report to {sorted(allowed_targets or [])}, got '{rep}'",
            "G2_HIERARCHY_VIOLATION",
        )

    if generator_route and verifier_route and generator_route.strip() == verifier_route.strip():
        return block(
            f"Independent verification violated: generator and verifier cannot share model route '{generator_route}'",
            "G2_SELF_VERIFICATION",
        )

    # 5. Task persistence & checkpoint store accessible
    try:
        store.load()
    except Exception as exc:
        return block(f"Task/checkpoint store unreadable: {exc}", "G2_STORE_UNAVAILABLE")

    # 6. Runtime/harness health & provider policy
    dash_path = Path(runtime_dashboard_path)
    if not dash_path.exists():
        return block(f"Runtime dashboard missing: {dash_path}", "G2_RUNTIME_DASHBOARD_MISSING")
    dash = json.loads(dash_path.read_text(encoding="utf-8"))
    if dash.get("circuit_breaker", {}).get("state") == "OPEN" and route.startswith("opencode/"):
        return block("OpenCode circuit breaker is OPEN; route eligible work to non-OpenCode independent provider", "G2_CIRCUIT_OPEN")

    route_verdict = router.check_policy(route, lvl, touches_phi=touches_phi)
    if not route_verdict["allowed"]:
        return block(route_verdict["reason"], "G2_PROVIDER_POLICY", {"classification": route_verdict["classification"]})

    return {
        "allowed": True,
        "lane": norm_lane,
        "role_level": lvl,
        "target_report_level": rep,
        "route": route,
        "route_classification": route_verdict["classification"],
    }


if __name__ == "__main__":
    result = validate_dispatch(
        lane="medical_dataset",
        role_level="l1",
        target_report_level="l2",
        route="claude/claude-sonnet-5-5",
        context_loaded=True,
        touches_phi=False,
    )
    print(json.dumps(result, indent=2))
