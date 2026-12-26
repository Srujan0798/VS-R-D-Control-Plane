#!/usr/bin/env python3
"""Deterministic verification suite for Today's Acceptance Tests G0-G10 (17 Dec Master Directive §9)."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP")
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from continuous_boss_runner import (  # noqa: E402
    handle_supervisor_or_harness_outage,
    queue_next_evolution_round,
    validate_reporting_message,
    verify_evidence_registry,
)
from execution_gate import validate_dispatch  # noqa: E402
from provider_router import ProviderRouter  # noqa: E402
from task_checkpoint_store import TaskCheckpointStore  # noqa: E402


def test_g0() -> dict[str, Any]:
    inv_path = ROOT / "04_dispatch/G0_ENVIRONMENT_AND_PROCESS_INVENTORY_2026-12-17.json"
    assert inv_path.exists(), "G0 inventory missing"
    inv = json.loads(inv_path.read_text())
    head = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    assert inv["git_head"] == head, f"git_head mismatch {inv['git_head']} != {head}"
    tarball = Path(inv["hack7"]["latest_core_tarball"])
    assert tarball.exists(), "Hack7 tarball missing"
    actual_sha = hashlib.sha256(tarball.read_bytes()).hexdigest()
    assert actual_sha == inv["hack7"]["latest_core_tarball_sha256"], "Hack7 tarball hash mismatch"
    return {"passed": True, "git_head": head, "hack7_sha256": actual_sha}


def test_g1() -> dict[str, Any]:
    reg_path = ROOT / "04_dispatch/RUNTIME_FEATURE_REGISTRY.json"
    assert reg_path.exists(), "RUNTIME_FEATURE_REGISTRY.json missing"
    reg = json.loads(reg_path.read_text())
    features = reg.get("features", [])
    assert len(features) == 10, f"Expected 10 features F-01..F-10, got {len(features)}"
    for f in features:
        art = ROOT / f["implementation_artifact"]
        assert art.exists(), f"Feature {f['feature_id']} artifact missing: {art}"
        assert f.get("registration_location") and f.get("activation_mechanism") and f.get("enforcement_point")
    return {"passed": True, "feature_count": len(features)}


def test_g2() -> dict[str, Any]:
    with tempfile.TemporaryDirectory() as tmp:
        td = Path(tmp)
        store = TaskCheckpointStore(td / "store.json")
        events = td / "events.jsonl"
        dash = ROOT / "04_dispatch/RUNTIME_HEALTH_DASHBOARD.json"

        cases = [
            ("missing_context", dict(lane="medical_dataset", role_level="l1", target_report_level="l2", route="claude/claude-sonnet-5-5", context_loaded=False), "G2_CONTEXT_MISSING"),
            ("bad_hierarchy", dict(lane="mediacell", role_level="worker", target_report_level="l2", route="claude/claude-sonnet-5-5"), "G2_HIERARCHY_VIOLATION"),
            ("worker_nim_rbac", dict(lane="zee_theme_a", role_level="worker", target_report_level="l0", route="nvidia-nim/nvidia/minimaxai/minimax-m3.1-flash"), "G2_PROVIDER_POLICY"),
            ("phi_hosted_block", dict(lane="medical_dataset", role_level="worker", target_report_level="l0", route="claude/claude-sonnet-5-5", touches_phi=True), "G2_PROVIDER_POLICY"),
            ("mismapped_alias", dict(lane="mediacell", role_level="worker", target_report_level="l0", route="opencode/freellmapi/claude-sonnet-4-5"), "G2_PROVIDER_POLICY"),
            ("paused_lane", dict(lane="rag_rl", role_level="l1", target_report_level="l2", route="claude/claude-sonnet-5-5"), "G2_PAUSED_LANE"),
            ("self_verify", dict(lane="zee_theme_b", role_level="worker", target_report_level="l0", route="claude/claude-sonnet-5-5", generator_route="claude/claude-sonnet-5-5", verifier_route="claude/claude-sonnet-5-5"), "G2_SELF_VERIFICATION"),
        ]
        results = {}
        for cname, kwargs, expected_gate in cases:
            res = validate_dispatch(store=store, runtime_dashboard_path=dash, events_path=events, **kwargs)
            assert res["allowed"] is False, f"{cname} unexpectedly allowed"
            assert res["gate_name"] == expected_gate, f"{cname} got {res['gate_name']} != {expected_gate}"
            results[cname] = res["repair_task_id"]

        snap = store.load()
        assert len(snap["repair_tasks"]) == len(cases), "Repair tasks count mismatch"
        ok = validate_dispatch(lane="medical_dataset", role_level="l1", target_report_level="l2", route="claude/claude-sonnet-5-5", store=store, runtime_dashboard_path=dash, events_path=events)
        assert ok["allowed"] is True, "Valid dispatch failed"
        return {"passed": True, "blocked_cases": len(cases), "repair_tasks_logged": len(snap["repair_tasks"])}


def test_g3() -> dict[str, Any]:
    roster = json.loads((ROOT / "04_dispatch/PERSISTENT_ROLE_ROSTER.json").read_text())
    roles = roster["roles"]
    by_lvl = {}
    for r in roles:
        by_lvl[r["level"]] = by_lvl.get(r["level"], 0) + 1
        assert r.get("role_id") and r.get("task") and r.get("input_refs") and r.get("output_path") and r.get("acceptance_criteria")
    assert by_lvl == {"l2": 1, "l1": 4, "l0": 4, "worker": 16}, f"Unexpected role counts: {by_lvl}"
    assert len(roster.get("paused_or_held_roles", [])) == 3
    agent_reg = json.loads((ROOT / "04_dispatch/AGENT_RUNTIME_REGISTRY.json").read_text())
    known_ids = {a["agent_id"] for a in agent_reg["agents"]}
    reconciled = sum(1 for r in roles if r.get("active_session_id") in known_ids)
    assert reconciled >= 20, f"Too few roster sessions reconciled with AGENT_RUNTIME_REGISTRY: {reconciled}"
    return {"passed": True, "counts": by_lvl, "reconciled_with_live_registry": reconciled}


def test_g4() -> dict[str, Any]:
    allowed = [("worker", "l0"), ("l0", "l1"), ("l1", "l2"), ("l2", "owner")]
    forbidden = [("worker", "l1"), ("worker", "l2"), ("worker", "owner"), ("l0", "l2"), ("l0", "owner"), ("l1", "owner"), ("l2", "worker")]
    for s, d in allowed:
        assert validate_reporting_message(s, d) is True, f"{s}->{d} should be allowed"
    for s, d in forbidden:
        assert validate_reporting_message(s, d) is False, f"{s}->{d} should be blocked"
    return {"passed": True, "allowed_edges": len(allowed), "blocked_edges": len(forbidden)}


def test_g5() -> dict[str, Any]:
    with tempfile.TemporaryDirectory() as tmp:
        sp = Path(tmp) / "store.json"
        shutil.copy2(ROOT / "04_dispatch/TASK_CHECKPOINT_STORE.json", sp)
        store = TaskCheckpointStore(sp)
        store.record_decision("DEC-G5", "Preserve checkpoints across session switch", "test_g5")
        store.replace_session("L1-ZEE-THEME-B-BOSS", "86136f54-b8aa-4f2b-a4f7-1c1db6f41876", "sess-new-001", "nvidia-nim/nvidia/minimaxai/minimax-m3.1-flash")
        store.replace_session("L1-ZEE-THEME-B-BOSS", "sess-new-001", "sess-new-002", "claude/claude-sonnet-5-5")
        reloaded = TaskCheckpointStore(sp).load()
        role = reloaded["roles"]["L1-ZEE-THEME-B-BOSS"]
        assert role["active_session_id"] == "sess-new-002"
        assert len(role["session_history"]) >= 2
        assert "ZEE-B-NEXT-01" in reloaded["tasks"]
        assert any(d["decision_id"] == "DEC-G5" for d in reloaded["decisions"])
        return {"passed": True, "session_switches": len(role["session_history"]), "tasks_preserved": len(reloaded["tasks"])}


def test_g6() -> dict[str, Any]:
    with tempfile.TemporaryDirectory() as tmp:
        td = Path(tmp)
        sp = td / "store.json"
        out_file = td / "worker_output.txt"
        worker_script = td / "worker.py"
        worker_script.write_text(
            f"""import json, sys, time
from pathlib import Path
sys.path.insert(0, "{SCRIPTS_DIR}")
from task_checkpoint_store import TaskCheckpointStore

store = TaskCheckpointStore("{sp}")
mode = sys.argv[1]
out = Path("{out_file}")
if mode == "run_and_stall":
    out.write_text("step1_done\\n")
    store.save_checkpoint("G6-TASK", "MED-W2-INK-EXEC", "worker-1", 1, {{"lines": 1}}, artifact_sha256="step1")
    print("STEP1_CHECKPOINTED", flush=True)
    time.sleep(30)
elif mode == "resume":
    start_step = int(sys.argv[2])
    assert start_step == 2, f"Expected resume at step 2, got {{start_step}}"
    prev = out.read_text()
    out.write_text(prev + "step2_done\\n")
    store.save_checkpoint("G6-TASK", "MED-W2-INK-EXEC", "worker-2", 2, {{"lines": 2}}, artifact_sha256="step2")
    print("STEP2_COMPLETED", flush=True)
""",
            encoding="utf-8",
        )
        store = TaskCheckpointStore(sp)
        store.register_task("G6-TASK", "medical_dataset", "MED-W2-INK-EXEC", "L0-MEDICAL-LEAD", ["orig"], str(out_file), ["2 steps"], status="EXECUTING")

        p1 = subprocess.Popen(["python3", str(worker_script), "run_and_stall"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        line = p1.stdout.readline().strip()
        assert line == "STEP1_CHECKPOINTED", f"Unexpected worker1 output: {line}"
        p1.send_signal(signal.SIGTERM)
        rc1 = p1.wait(timeout=5)
        assert rc1 != 0, "Terminated worker should exit non-zero"

        rec = store.recover_from_checkpoint("G6-TASK", "worker-2", supervisor_role="L0-MEDICAL-LEAD")
        assert rec["resumed_from_step"] == 1 and rec["next_step"] == 2

        p2 = subprocess.run(["python3", str(worker_script), "resume", str(rec["next_step"])], capture_output=True, text=True, check=True)
        assert "STEP2_COMPLETED" in p2.stdout
        assert out_file.read_text() == "step1_done\nstep2_done\n"
        return {"passed": True, "terminated_rc": rc1, "resumed_from_step": rec["resumed_from_step"], "next_step": rec["next_step"]}


def test_g7() -> dict[str, Any]:
    with tempfile.TemporaryDirectory() as tmp:
        td = Path(tmp)
        dash_p = td / "dash.json"
        state_p = td / "state.json"
        sp = td / "store.json"
        events_p = td / "events.jsonl"
        shutil.copy2(ROOT / "04_dispatch/RUNTIME_HEALTH_DASHBOARD.json", dash_p)
        shutil.copy2(ROOT / "04_dispatch/TASK_CHECKPOINT_STORE.json", sp)
        state_p.write_text('{"consecutive_unhealthy": 0}\n')
        store = TaskCheckpointStore(sp)
        router = ProviderRouter()

        for _ in range(3):
            out = handle_supervisor_or_harness_outage(
                runtime_dashboard_path=dash_p,
                runtime_state_path=state_p,
                store=store,
                router=router,
                opencode_healthy=False,
            )
        assert out["circuit_state"] == "OPEN", f"Circuit should open after 3 failures: {out}"
        assert out["independent_l2_route"] and not out["independent_l2_route"].startswith("opencode/")
        assert out["independent_l1_route"] and not out["independent_l1_route"].startswith("opencode/")

        blocked_opencode = validate_dispatch(
            lane="mediacell", role_level="l1", target_report_level="l2",
            route="opencode/zai-coding-plan/glm-5.3", store=store, router=router,
            runtime_dashboard_path=dash_p, events_path=events_p,
        )
        assert blocked_opencode["allowed"] is False and blocked_opencode["gate_name"] == "G2_CIRCUIT_OPEN"

        allowed_indep = validate_dispatch(
            lane="mediacell", role_level="l1", target_report_level="l2",
            route=out["independent_l1_route"], store=store, router=router,
            runtime_dashboard_path=dash_p, events_path=events_p,
        )
        assert allowed_indep["allowed"] is True
        return {"passed": True, "circuit_state": out["circuit_state"], "independent_l2": out["independent_l2_route"], "independent_l1": out["independent_l1_route"]}


def test_g8() -> dict[str, Any]:
    router = ProviderRouter()
    r429 = router.record_failure("opencode/zai-coding-plan/glm-5.3", http_status=429, retry_after_s=90)
    assert r429["state"] == "RATE_LIMITED" and r429["preserve_provider"] is True and r429["eligible"] is False
    r503 = router.classify_route("opencode/google/gemini-3.5-flash-lite", http_status=503)
    assert r503["state"] == "TEMPORARILY_UNAVAILABLE" and r503["preserve_provider"] is True
    r_quota = router.classify_route("codex/gpt-6-luna", error_text="usage quota exhausted")
    assert r_quota["state"] == "WAIT_FOR_RESET" and r_quota["preserve_provider"] is True
    r_alias = router.check_policy("opencode/freellmapi/claude-sonnet-4-5", "worker")
    assert r_alias["allowed"] is False and r_alias["classification"]["state"] == "CONFIGURATION_ERROR"
    r_rbac = router.check_policy("nvidia-nim/nvidia/minimaxai/minimax-m3.1-flash", "l0")
    assert r_rbac["allowed"] is False
    fb = router.select_fallback("worker", touches_phi=False, exclude={"opencode/zai-coding-plan/glm-5.3"})
    assert fb and fb != "opencode/zai-coding-plan/glm-5.3"
    return {"passed": True, "fallback_selected": fb}


def test_g9() -> dict[str, Any]:
    with tempfile.TemporaryDirectory() as tmp:
        sp = Path(tmp) / "store.json"
        store = TaskCheckpointStore(sp)
        queued = queue_next_evolution_round(store)
        assert set(queued) == {"MED-RX-NEXT-01", "MC-NEXT-01", "ZEE-A-NEXT-01", "ZEE-B-NEXT-01"}
        snap = store.load()
        for tid in queued:
            t = snap["tasks"][tid]
            assert t["status"] == "QUEUED_NEXT_ROUND"
            assert t["metadata"]["prepared_by"] == "L1_L0_CONTINUOUS_EVOLUTION"
        return {"passed": True, "queued_next_round": queued}


def test_g10() -> dict[str, Any]:
    verdict = verify_evidence_registry(ROOT / "04_dispatch/EXECUTION_EVIDENCE_REGISTRY.json")
    assert verdict["verified"] is True, f"Evidence verification failed: {verdict['failures']}"
    return {"passed": True, "artifacts_verified": verdict["checked"]}


def main() -> None:
    tests = [
        ("G0", test_g0),
        ("G1", test_g1),
        ("G2", test_g2),
        ("G3", test_g3),
        ("G4", test_g4),
        ("G5", test_g5),
        ("G6", test_g6),
        ("G7", test_g7),
        ("G8", test_g8),
        ("G9", test_g9),
        ("G10", test_g10),
    ]
    report: dict[str, Any] = {
        "schema": "vs_rdcp_acceptance_gates_g0_g10_v1",
        "executed_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "gates": {},
        "all_passed": True,
    }
    for gid, fn in tests:
        res = fn()
        report["gates"][gid] = res
        if not res.get("passed"):
            report["all_passed"] = False

    out_path = ROOT / "04_dispatch/ACCEPTANCE_GATES_G0_G10_REPORT_2026-12-17.json"
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    if report["all_passed"]:
        reg_path = ROOT / "04_dispatch/RUNTIME_FEATURE_REGISTRY.json"
        reg = json.loads(reg_path.read_text(encoding="utf-8"))
        gate_map = {
            "F-01": "G3",
            "F-02": "G2",
            "F-03": "G4",
            "F-04": "G5",
            "F-05": "G6",
            "F-06": "G7",
            "F-07": "G8",
            "F-08": "G9",
            "F-09": "G0",
            "F-10": "G10",
        }
        for feat in reg["features"]:
            gid = gate_map[feat["feature_id"]]
            feat["test_result"] = f"PASS ({gid})"
            feat["state"] = "VERIFIED"
            feat["verified_at"] = report["executed_at"]
        reg_path.write_text(json.dumps(reg, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({
        "report": str(out_path),
        "all_passed": report["all_passed"],
        "gates_passed": sum(1 for v in report["gates"].values() if v.get("passed")),
        "gates_total": len(report["gates"]),
    }, indent=2))


if __name__ == "__main__":
    main()
