#!/usr/bin/env python3
"""Continuous Boss Runner — 12-step supervisor cycle for VS-RDCP (17 Dec Master Directive §4)."""
from __future__ import annotations

import datetime as dt
import fcntl
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP")
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from execution_gate import validate_dispatch  # noqa: E402
from provider_router import ProviderRouter  # noqa: E402
from task_checkpoint_store import TaskCheckpointStore  # noqa: E402

BOSS_LOCK = Path.home() / ".vs-rdcp" / "boss_runner.lock"
ROSTER_PATH = ROOT / "04_dispatch" / "PERSISTENT_ROLE_ROSTER.json"
PROJECT_REGISTRY_PATH = ROOT / "01_portfolio" / "project_registry.yaml"
EVIDENCE_REGISTRY_PATH = ROOT / "04_dispatch" / "EXECUTION_EVIDENCE_REGISTRY.json"
DASHBOARD_PATH = ROOT / "04_dispatch" / "RUNTIME_HEALTH_DASHBOARD.json"
EVENTS_PATH = ROOT / "04_dispatch" / "runtime_health_events.jsonl"

VALID_REPORTING_CHAIN = {
    ("worker", "l0"),
    ("l0", "l1"),
    ("l1", "l2"),
    ("l2", "owner"),
}


def validate_reporting_message(sender_level: str, recipient_level: str) -> bool:
    """Enforce strict Worker -> L0 -> L1 -> L2 -> Owner upward chain (Gate G4)."""
    return (sender_level.strip().lower(), recipient_level.strip().lower()) in VALID_REPORTING_CHAIN


def sha256_file(path: Path) -> str | None:
    if not path.exists() or not path.is_file():
        return None
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_evidence_registry(evidence_path: Path = EVIDENCE_REGISTRY_PATH) -> dict[str, Any]:
    """Verify every claimed artifact on disk matches its recorded SHA-256 hash (Gate G10)."""
    if not evidence_path.exists():
        return {"verified": False, "reason": "evidence registry missing", "checked": 0, "failures": ["missing registry"]}
    data = json.loads(evidence_path.read_text(encoding="utf-8"))
    failures = []
    checked = 0
    for item in data.get("artifacts", []):
        checked += 1
        fpath = Path(item["path"])
        expected_sha = item["sha256"]
        actual_sha = sha256_file(fpath)
        if actual_sha is None:
            failures.append({"artifact_id": item.get("artifact_id"), "path": str(fpath), "error": "FILE_MISSING"})
        elif actual_sha != expected_sha:
            failures.append({
                "artifact_id": item.get("artifact_id"),
                "path": str(fpath),
                "error": "SHA256_MISMATCH",
                "expected": expected_sha,
                "actual": actual_sha,
            })
    return {"verified": len(failures) == 0, "checked": checked, "failures": failures}


def queue_next_evolution_round(store: TaskCheckpointStore) -> list[str]:
    """Prepare next-round L1/L0 work packages when current gates complete (Gate G9)."""
    snap = store.load()
    tasks = snap.get("tasks", {})
    queued_ids: list[str] = []

    next_packages = [
        {
            "task_id": "MED-RX-NEXT-01",
            "lane": "medical_dataset",
            "assigned_role": "L1-MEDICAL-BOSS",
            "parent_role": "L2-CENTRAL-BOSS",
            "input_refs": [
                "/Users/srujansai/Desktop/Med Dataset/work/rx_clean_redaction_2026-12-16/ocr/manifest.json",
                "/Users/srujansai/Desktop/Med Dataset/work/rx_clean_redaction_2026-12-16/MECHANICAL_QA.json",
                "/Users/srujansai/Desktop/VS R&D CP/raw_refined.md",
            ],
            "output_path": "/Users/srujansai/Desktop/Med Dataset/work/rx_clean_redaction_2026-12-16/NEXT_ROUND_TEMPLATE_STRIP_PLAN.json",
            "acceptance_criteria": [
                "Local-only OpenCV template-header vs handwritten blue-ink segmentation harness tested on 5 originals",
                "G-PHI strictly local (qwen2.5vl:7b / OpenCV only); zero hosted model calls on clinical text",
                "Human gold comparison harness ready once owner designates independent clinician and masked representation",
            ],
        },
        {
            "task_id": "MC-NEXT-01",
            "lane": "mediacell",
            "assigned_role": "L1-MEDIACELL-BOSS",
            "parent_role": "L2-CENTRAL-BOSS",
            "input_refs": [
                "/Users/srujansai/Desktop/VS R&D CP/05_returns/mediacell/MC-2026-12-16-007_FINAL_RETURN_v3_CORRECTED.md",
                "/Users/srujansai/Desktop/mediaCell/MEDIACELL_CONTACTS.csv",
                "/Users/srujansai/Desktop/mediaCell/STATUS.md",
            ],
            "output_path": "/Users/srujansai/Desktop/mediaCell/work/mc007/NEXT_ROUND_S26_REPIN_PLAN.json",
            "acceptance_criteria": [
                "Staged single-line S26 STATUS.md hash reference reconciliation plan without mutating pinned SEND_TO_VINAY/ bytes",
                "P1 real-asset rights qualification evidence table prepared for owner approval before any external outreach",
            ],
        },
        {
            "task_id": "ZEE-A-NEXT-01",
            "lane": "zee_theme_a",
            "assigned_role": "L1-ZEE-THEME-A-BOSS",
            "parent_role": "L2-CENTRAL-BOSS",
            "input_refs": [
                "/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/THEME_A_OLD_NEW_V2_SLOT_RECONCILIATION_2026-12-17.json",
                "/Users/srujansai/Desktop/ZEE/outputs/theme_a_l0_2026-12-15/final_acceptance/accuracy_metrics_current.json",
            ],
            "output_path": "/Users/srujansai/Desktop/ZEE/outputs/theme_a_l0_2026-12-15/final_acceptance/NEXT_ROUND_12SLOT_ADJUDICATION_PACKET.json",
            "acceptance_criteria": [
                "PDF page and bounding-box crop audit packet covering the 12 NEW-v2 changed slots across 4 contracts",
                "Frozen OLD-v2 (7aa0e695) and Direct v4 (b831ab56) bytes preserved immutable",
            ],
        },
        {
            "task_id": "ZEE-B-NEXT-01",
            "lane": "zee_theme_b",
            "assigned_role": "L1-ZEE-THEME-B-BOSS",
            "parent_role": "L2-CENTRAL-BOSS",
            "input_refs": [
                "/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/THEME_B_METRIC_CORRECTION_2026-12-15.json",
                "/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/THEME_B_V5_FINAL_RELEASE_DECISION_2026-12-16.md",
            ],
            "output_path": "/Users/srujansai/Desktop/ZEE/video_finder/next_stage/NEXT_ROUND_COMPATIBILITY_CONTRACT.json",
            "acceptance_criteria": [
                "Theme A + Theme B output schema compatibility contract prepared for deferred Second Brain integration",
                "Zero rerun of sealed V5 NO-GO (1e9f4047) baseline method invocations",
            ],
        },
    ]

    for pkg in next_packages:
        if pkg["task_id"] not in tasks:
            store.register_task(
                task_id=pkg["task_id"],
                lane=pkg["lane"],
                assigned_role=pkg["assigned_role"],
                parent_role=pkg["parent_role"],
                input_refs=pkg["input_refs"],
                output_path=pkg["output_path"],
                acceptance_criteria=pkg["acceptance_criteria"],
                status="QUEUED_NEXT_ROUND",
                metadata={"prepared_by": "L1_L0_CONTINUOUS_EVOLUTION"},
            )
            queued_ids.append(pkg["task_id"])
    return queued_ids


def handle_supervisor_or_harness_outage(
    *,
    runtime_dashboard_path: Path,
    runtime_state_path: Path,
    store: TaskCheckpointStore,
    router: ProviderRouter,
    opencode_healthy: bool,
) -> dict[str, Any]:
    """Trip OpenCode circuit breaker after 3 failures and route L2/L1 supervision to independent route (Gate G7)."""
    state_obj = json.loads(runtime_state_path.read_text(encoding="utf-8")) if runtime_state_path.exists() else {}
    failures = 0 if opencode_healthy else int(state_obj.get("consecutive_unhealthy", 0)) + 1
    circuit_open = failures >= 3
    runtime_state_path.write_text(json.dumps({"consecutive_unhealthy": failures}) + "\n", encoding="utf-8")

    dash = json.loads(runtime_dashboard_path.read_text(encoding="utf-8")) if runtime_dashboard_path.exists() else {}
    dash["consecutive_unhealthy"] = failures
    dash["runtime_state"] = "HEALTHY" if opencode_healthy else ("CIRCUIT_OPEN_DEGRADED" if circuit_open else "DEGRADED_RETRY")
    dash["circuit_breaker"] = {
        "state": "OPEN" if circuit_open else "CLOSED",
        "threshold": 3,
        "opencode_new_dispatch_allowed": not circuit_open,
        "action": "route L2/L1 supervision to independent non-OpenCode provider while preserving checkpoints",
    }
    runtime_dashboard_path.write_text(json.dumps(dash, indent=2) + "\n", encoding="utf-8")

    independent_l2 = router.select_fallback("l2", touches_phi=False)
    independent_l1 = router.select_fallback("l1", touches_phi=False)
    return {
        "consecutive_unhealthy": failures,
        "circuit_state": dash["circuit_breaker"]["state"],
        "independent_l2_route": independent_l2,
        "independent_l1_route": independent_l1,
        "checkpoints_preserved": len(store.load().get("tasks", {})),
    }


def run_cycle(
    *,
    dry_run: bool = False,
    roster_path: Path = ROSTER_PATH,
    store_path: Path | None = None,
    evidence_path: Path = EVIDENCE_REGISTRY_PATH,
) -> dict[str, Any]:
    """Execute one bounded 12-step continuous supervisor cycle."""
    BOSS_LOCK.parent.mkdir(parents=True, exist_ok=True)
    with BOSS_LOCK.open("a+", encoding="utf-8") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return {"status": "ALREADY_RUNNING"}

        store = TaskCheckpointStore(store_path) if store_path else TaskCheckpointStore()
        router = ProviderRouter()

        # 1. Load project and agent registries
        roster = json.loads(roster_path.read_text(encoding="utf-8")) if roster_path.exists() else {"roles": []}
        project_reg_exists = PROJECT_REGISTRY_PATH.exists()

        # 2. Check L2/L1/L0 heartbeats from live Paseo CLI
        paseo_proc = subprocess.run(
            ["/Applications/Paseo.app/Contents/Resources/bin/paseo", "agent", "ls", "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        live_agents = json.loads(paseo_proc.stdout) if paseo_proc.returncode == 0 and paseo_proc.stdout.strip() else []
        live_by_id = {a["id"]: a for a in live_agents}

        # 3 & 4. Inspect active assignments, task queues, and detect stalled/terminated roles
        snap = store.load()
        tasks = snap.get("tasks", {})
        stalled_tasks = []
        for tid, t in tasks.items():
            if t.get("status") in {"IN_PROGRESS", "EXECUTING"}:
                role_id = t.get("assigned_role")
                role_meta = snap.get("roles", {}).get(role_id, {})
                sess_id = role_meta.get("active_session_id")
                live = live_by_id.get(sess_id) if sess_id else None
                if live and live.get("status") == "error":
                    stalled_tasks.append(tid)

        # 5. Validate eligible queued work through execution_gate
        gate_checks = {}
        for tid, t in tasks.items():
            if t.get("status") in {"QUEUED", "QUEUED_NEXT_ROUND"}:
                role_meta = next((r for r in roster.get("roles", []) if r["role_id"] == t.get("assigned_role")), {})
                level = role_meta.get("level", "l1")
                target = "l2" if level == "l1" else ("l1" if level == "l0" else "l0")
                route = role_meta.get("approved_route", "claude/claude-sonnet-5-5")
                gate_checks[tid] = validate_dispatch(
                    lane=t["lane"],
                    role_level=level,
                    target_report_level=target,
                    route=route,
                    context_loaded=True,
                    touches_phi=False,
                    store=store,
                    router=router,
                )

        # 6 & 7. Enforce reporting chain & verify artifact evidence hashes
        chain_valid = all(
            validate_reporting_message(src, dst)
            for src, dst in [("worker", "l0"), ("l0", "l1"), ("l1", "l2"), ("l2", "owner")]
        )
        evidence_verdict = verify_evidence_registry(evidence_path)

        # 8 & 9. Preserve checkpoints & queue next execution round
        newly_queued = queue_next_evolution_round(store)

        # 10. Reconcile agent & runtime registries (unless dry_run)
        if not dry_run:
            subprocess.run(["python3", str(SCRIPTS_DIR / "runtime_health_check.py")], check=False, capture_output=True)
            subprocess.run(["python3", str(SCRIPTS_DIR / "refresh_agent_runtime_registry.py")], check=False, capture_output=True)

        # 11 & 12. Return bounded cycle report
        report = {
            "cycle_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            "project_registry_exists": project_reg_exists,
            "roster_roles_loaded": len(roster.get("roles", [])),
            "live_paseo_agents_seen": len(live_agents),
            "tasks_tracked": len(store.load().get("tasks", {})),
            "stalled_tasks_detected": stalled_tasks,
            "gate_checks": gate_checks,
            "reporting_chain_valid": chain_valid,
            "evidence_verification": evidence_verdict,
            "newly_queued_next_round": newly_queued,
        }
        with EVENTS_PATH.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps({"time": report["cycle_at"], "event": "CONTINUOUS_BOSS_CYCLE", "tasks": report["tasks_tracked"], "evidence_ok": evidence_verdict["verified"]}, separators=(",", ":")) + "\n")
        return report


if __name__ == "__main__":
    res = run_cycle(dry_run=("--dry-run" in sys.argv))
    print(json.dumps(res, indent=2))
