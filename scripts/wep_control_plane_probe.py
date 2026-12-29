#!/usr/bin/env python3
"""
Secret-safe WECP Control Plane Probe (2026-12-29).
Checks:
  1. YAML validity of WORKSPACE_ELITE_REGISTRY.yaml and project_registry.yaml.
  2. Byte-identity of project_registry.yaml and 00_SOURCE_VAULT/05_PROJECT_REGISTRY.yaml.
  3. Skill capability registry verification (runs verify_skill_capability_registry.py).
  4. Live Orca fleet census via `orca worktree ps --json` DROPPING prompt/lastAsked/lastSaid/lastAssistantMessage/toolInput.
  5. G-PHI leak scan for unpacked IMG-20261215-WA0002..WA0006* across VS R&D CP and ZEE/outputs/l1b/v1_2026-12-29/.
  6. ZEE v1 lane output progress + V1 return / V2 contract presence.
Writes 06_reports/WEP_CONTROL_PLANE_PROBE_LATEST.json.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
ZEE = Path("/Users/srujansai/Desktop/ZEE")
OUT = CP / "06_reports/WEP_CONTROL_PLANE_PROBE_LATEST.json"

REDACT_DROP_FIELDS = {
    "prompt",
    "lastAsked",
    "lastSaid",
    "last_asked",
    "last_said",
    "lastAssistantMessage",
    "toolInput",
    "preview",
    "comment",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"ok": False, "path": str(path), "error": "MISSING"}
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        return {
            "ok": isinstance(data, dict),
            "path": str(path.relative_to(CP)),
            "sha256": sha256_file(path),
            "top_keys": list(data.keys()) if isinstance(data, dict) else [],
        }
    except Exception as exc:
        return {"ok": False, "path": str(path.relative_to(CP)), "error": str(exc)}


def check_registry_mirror() -> dict[str, Any]:
    a = CP / "01_portfolio/project_registry.yaml"
    b = CP / "00_SOURCE_VAULT/05_PROJECT_REGISTRY.yaml"
    if not a.exists() or not b.exists():
        return {"ok": False, "error": "MISSING_SIDE"}
    ha, hb = sha256_file(a), sha256_file(b)
    return {"ok": ha == hb, "primary_sha256": ha, "mirror_sha256": hb}


def check_skill_registry() -> dict[str, Any]:
    script = CP / "scripts/verify_skill_capability_registry.py"
    if not script.exists():
        return {"ok": False, "error": "SCRIPT_MISSING"}
    proc = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, timeout=60)
    try:
        parsed = json.loads(proc.stdout)
    except Exception:
        parsed = {"raw_stdout": proc.stdout[:500]}
    return {"ok": proc.returncode == 0, "exit_code": proc.returncode, "summary": parsed}


def check_orca_fleet_safe() -> dict[str, Any]:
    orca = os.environ.get("ORCA_CLI_COMMAND", "orca")
    proc = subprocess.run([orca, "worktree", "ps", "--json"], capture_output=True, text=True, timeout=30)
    if proc.returncode != 0:
        return {"ok": False, "exit_code": proc.returncode, "error": proc.stderr[:300]}
    try:
        data = json.loads(proc.stdout)
    except Exception as exc:
        return {"ok": False, "error": f"JSON_PARSE_ERROR: {exc}"}

    wts = data.get("result", {}).get("worktrees", [])
    workspaces = []
    zee_summary: dict[str, Any] = {"found": False}
    for wt in wts:
        name = wt.get("displayName") or wt.get("repo") or wt.get("path") or ""
        path = wt.get("path") or ""
        agents_safe = []
        state_counts: dict[str, int] = {}
        for a in wt.get("agents") or []:
            st = str(a.get("state") or a.get("activity") or "unknown")
            state_counts[st] = state_counts.get(st, 0) + 1
            safe_row = {
                k: v for k, v in a.items()
                if k not in REDACT_DROP_FIELDS
            }
            agents_safe.append({
                "orcaSessionId": safe_row.get("orcaSessionId"),
                "agentType": safe_row.get("agentType"),
                "state": safe_row.get("state"),
                "activity": safe_row.get("activity"),
                "taskTitle": safe_row.get("taskTitle"),
                "updatedAt": safe_row.get("updatedAt"),
            })
        row = {
            "displayName": name,
            "path": path,
            "agent_count": len(agents_safe),
            "state_counts": state_counts,
            "working_count": sum(1 for a in agents_safe if a.get("state") == "working" or a.get("activity") == "working"),
        }
        if path.rstrip("/") == str(ZEE) or path.rstrip("/") == str(CP):
            row["agents"] = agents_safe
        workspaces.append(row)
        if path.rstrip("/") == str(ZEE):
            zee_summary = {
                "found": True,
                "total_agents": len(agents_safe),
                "working_agents": row["working_count"],
                "state_counts": state_counts,
            }

    return {
        "ok": True,
        "dropped_fields": sorted(REDACT_DROP_FIELDS),
        "total_worktrees": len(wts),
        "zee_summary": zee_summary,
        "workspaces": workspaces,
    }


def check_g_phi_leaks() -> dict[str, Any]:
    targets = ("IMG-20261215-WA0002", "IMG-20261215-WA0003", "IMG-20261215-WA0004", "IMG-20261215-WA0005", "IMG-20261215-WA0006")
    leaks: list[str] = []
    scan_roots = [
        ZEE / "outputs/l1b/v1_2026-12-29",
        ZEE / "04_dispatch/v1_2026-12-29",
        CP / "00_SOURCE_VAULT",
        CP / "04_dispatch",
        CP / "05_returns",
        CP / "06_reports",
    ]
    for root in scan_roots:
        if not root.exists():
            continue
        for p in root.rglob("*"):
            if not p.is_file():
                continue
            if p.suffix.lower() in (".zip", ".md", ".json", ".txt", ".yaml", ".sha256", ".py"):
                continue
            nm = p.name
            if any(t in nm for t in targets):
                leaks.append(str(p))
    return {"ok": len(leaks) == 0, "unpacked_rx_image_leaks": leaks}


def check_zee_v1_progress() -> dict[str, Any]:
    base = ZEE / "outputs/l1b/v1_2026-12-29"
    lanes: dict[str, Any] = {}
    if base.exists():
        for d in sorted(p for p in base.iterdir() if p.is_dir()):
            files = [f for f in d.rglob("*") if f.is_file()]
            lanes[d.name] = {
                "file_count": len(files),
                "total_bytes": sum(f.stat().st_size for f in files),
                "newest_files": sorted(str(f.relative_to(d)) for f in files)[:12],
            }
    v1_ret = CP / "05_returns/zee/L1-B-RETURN-V1-2026-12-29.md"
    v2_con = CP / "04_dispatch/outbox/L0-B-CONTRACT-V2-2026-12-29.md"
    return {
        "zee_v1_dir_exists": base.exists(),
        "lanes": lanes,
        "l1b_return_v1": {
            "exists": v1_ret.exists(),
            "path": str(v1_ret),
            "bytes": v1_ret.stat().st_size if v1_ret.exists() else 0,
            "sha256": sha256_file(v1_ret) if v1_ret.exists() else None,
        },
        "l0b_contract_v2": {
            "exists": v2_con.exists(),
            "path": str(v2_con),
            "bytes": v2_con.stat().st_size if v2_con.exists() else 0,
            "sha256": sha256_file(v2_con) if v2_con.exists() else None,
        },
    }


def check_zee_v2_progress() -> dict[str, Any]:
    base = ZEE / "outputs/l1b/v2_2026-12-29"
    lanes: dict[str, Any] = {}
    if base.exists():
        for d in sorted(p for p in base.iterdir() if p.is_dir()):
            files = [f for f in d.rglob("*") if f.is_file()]
            lanes[d.name] = {
                "file_count": len(files),
                "total_bytes": sum(f.stat().st_size for f in files),
                "newest_files": sorted(str(f.relative_to(d)) for f in files)[:12],
            }
    v2_ret = CP / "05_returns/zee/L1-B-RETURN-V2-2026-12-29.md"
    v3_con = CP / "04_dispatch/outbox/L0-B-CONTRACT-V3-2026-12-29.md"
    v1_ret_zee = ZEE / "05_returns/zee/L1-B-RETURN-V1-2026-12-29.md"
    v2_con_zee = ZEE / "04_dispatch/v2_2026-12-29/L0-B-CONTRACT-V2-2026-12-29.md"
    recipes_zee = ZEE / "04_dispatch/v2_2026-12-29/hack7_recipes_readonly"
    return {
        "zee_v2_dir_exists": base.exists(),
        "lanes": lanes,
        "v1_return_mirrored_in_zee": v1_ret_zee.exists(),
        "v2_contract_mirrored_in_zee": v2_con_zee.exists(),
        "hack7_recipes_mirrored_count": len(list(recipes_zee.glob("*RECIPE.yaml"))) if recipes_zee.exists() else 0,
        "l1b_return_v2": {
            "exists": v2_ret.exists(),
            "path": str(v2_ret),
            "bytes": v2_ret.stat().st_size if v2_ret.exists() else 0,
            "sha256": sha256_file(v2_ret) if v2_ret.exists() else None,
        },
        "l0b_contract_v3": {
            "exists": v3_con.exists(),
            "path": str(v3_con),
            "bytes": v3_con.stat().st_size if v3_con.exists() else 0,
            "sha256": sha256_file(v3_con) if v3_con.exists() else None,
        },
    }


def check_visible_tabs_safe() -> dict[str, Any]:
    orca = os.environ.get("ORCA_CLI_COMMAND", "orca")
    proc = subprocess.run([orca, "agent", "list", "--json"], capture_output=True, text=True, timeout=30)
    if proc.returncode != 0:
        return {"ok": False, "exit_code": proc.returncode, "error": proc.stderr[:300]}
    try:
        data = json.loads(proc.stdout)
    except Exception as exc:
        return {"ok": False, "error": f"JSON_PARSE_ERROR: {exc}"}

    agents = data.get("result", {}).get("agents", [])
    by_workspace: dict[str, dict[str, Any]] = {}
    failed_tabs: list[dict[str, Any]] = []
    for a in agents:
        # Secret-safe: strictly drop lastAssistantMessage, prompt, toolInput, etc.
        ws = str(a.get("workspace") or "unknown")
        state = str(a.get("state") or "unknown")
        main_state = str(a.get("mainAgentState") or state)
        agent_kind = str(a.get("agent") or "unknown")
        entry = by_workspace.setdefault(ws, {"total_visible_tabs": 0, "working": 0, "done": 0, "failed_or_error": 0, "tabs": []})
        entry["total_visible_tabs"] += 1
        if state == "working":
            entry["working"] += 1
        elif state == "done":
            entry["done"] += 1
        tab_summary = {
            "orcaSessionId": a.get("orcaSessionId"),
            "agent": agent_kind,
            "kind": a.get("kind"),
            "state": state,
            "mainAgentState": main_state,
            "title": a.get("title"),
        }
        entry["tabs"].append(tab_summary)
        if state in ("failed", "error") or main_state in ("failed", "error"):
            entry["failed_or_error"] += 1
            failed_tabs.append({"workspace": ws, **tab_summary})

    return {
        "ok": True,
        "dropped_fields": ["lastAssistantMessage", "prompt", "toolInput"],
        "total_visible_tabs": len(agents),
        "failed_tabs_needing_failover": failed_tabs,
        "by_workspace": by_workspace,
    }


def main() -> int:
    we_yaml = check_yaml(CP / "01_portfolio/WORKSPACE_ELITE_REGISTRY.yaml")
    pr_yaml = check_yaml(CP / "01_portfolio/project_registry.yaml")
    mirror = check_registry_mirror()
    skills = check_skill_registry()
    fleet = check_orca_fleet_safe()
    visible_tabs = check_visible_tabs_safe()
    gphi = check_g_phi_leaks()
    zee_v1 = check_zee_v1_progress()
    zee_v2 = check_zee_v2_progress()

    all_ok = all([we_yaml["ok"], pr_yaml["ok"], mirror["ok"], skills["ok"], fleet["ok"], visible_tabs["ok"], gphi["ok"]])
    report = {
        "schema_version": "wep-control-plane-probe-v2",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "governance_integrity_ok": all_ok,
        "workspace_elite_registry": we_yaml,
        "project_registry": pr_yaml,
        "project_registry_mirror": mirror,
        "skill_capability_registry": skills,
        "orca_fleet_safe": fleet,
        "visible_tabs_in_orca_agent_list": visible_tabs,
        "g_phi_unpacked_rx_check": gphi,
        "zee_v1_progress": zee_v1,
        "zee_v2_progress": zee_v2,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({
        "governance_integrity_ok": all_ok,
        "we_yaml_ok": we_yaml["ok"],
        "pr_yaml_ok": pr_yaml["ok"],
        "mirror_ok": mirror["ok"],
        "skills_ok": skills["ok"],
        "fleet_ok": fleet["ok"],
        "visible_tabs_ok": visible_tabs["ok"],
        "visible_tab_counts": {k: v["total_visible_tabs"] for k, v in visible_tabs.get("by_workspace", {}).items()},
        "failed_tabs_count": len(visible_tabs.get("failed_tabs_needing_failover", [])),
        "gphi_ok": gphi["ok"],
        "zee_summary": fleet.get("zee_summary"),
        "zee_v1_lane_counts": {k: v["file_count"] for k, v in zee_v1["lanes"].items()},
        "l1b_return_v1_exists": zee_v1["l1b_return_v1"]["exists"],
        "l0b_contract_v2_exists": zee_v1["l0b_contract_v2"]["exists"],
        "zee_v2_lane_counts": {k: v["file_count"] for k, v in zee_v2["lanes"].items()},
        "v1_return_mirrored_in_zee": zee_v2["v1_return_mirrored_in_zee"],
        "v2_contract_mirrored_in_zee": zee_v2["v2_contract_mirrored_in_zee"],
        "hack7_recipes_mirrored_count": zee_v2["hack7_recipes_mirrored_count"],
        "l1b_return_v2_exists": zee_v2["l1b_return_v2"]["exists"],
        "l0b_contract_v3_exists": zee_v2["l0b_contract_v3"]["exists"],
        "out": str(OUT),
        "out_sha256": sha256_file(OUT),
    }, indent=2))
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
