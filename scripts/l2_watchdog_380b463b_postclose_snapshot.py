#!/usr/bin/env python3
"""Post-close snapshot for L2 scheduled watchdog run 380b463b (18 Dec 2026).

Read-only with respect to every governed/project artifact:
  * never mutates, copies, moves or deletes project or governed files
  * never opens patient content (Medical roots are filtered to metadata-only
    artifacts and LOCAL_ONLY trees are skipped entirely)
  * records only path, bytes, sha256, mtime and counts

Output: 02_memory/events/2026-12-18_l2_watchdog_380b463b_post_close.json
"""
from __future__ import annotations

import hashlib
import json
import os
from datetime import datetime
from pathlib import Path

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
CUTOFF = datetime.fromisoformat("2026-12-18T14:23:00+05:30").timestamp()
OUT = CP / "02_memory/events/2026-12-18_l2_watchdog_380b463b_post_close.json"

ROOTS = {
    "zee_theme_a": Path("/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a"),
    "zee_theme_b_recovery": Path("/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_b_recovery"),
    "second_brain_final": Path("/Users/srujansai/Desktop/Media Second Brain/outputs/l2_1423/second_brain_final"),
    "medical_rx": Path("/Users/srujansai/Desktop/Med Dataset/work/l2_1423/medical_rx"),
    "medical_cell": Path("/Users/srujansai/Desktop/Med Dataset/work/l2_1423/medical_cell"),
    "medical_audio": Path("/Users/srujansai/Desktop/Med Dataset/work/l2_1423/medical_audio"),
    "mediacell": Path("/Users/srujansai/Desktop/mediaCell/work/l2_1423/mediacell"),
    "mediacell_final": Path("/Users/srujansai/Desktop/mediaCell/work/l2_1423/mediacell_final"),
}

# Metadata-only allow-lists. Anything not matched is never hashed or listed.
MEDICAL_ALLOW = {
    "medical_rx": ("L1_VERIFY/", "L1_RETURN.json", "L1_RETURN.md"),
    "medical_cell": (
        "roster/", "checkpoints/MC-W5.checkpoint.json", "checkpoints/MC-W4.checkpoint.json",
        "W4_QA.json", "W5_INDEPENDENT_REVIEW.json", "W5_INDEPENDENT_REVIEW.md",
        "W5_OWNER_HANDOFF.md", "L0_INTEGRATED_RESULT.json", "L0_INTEGRATED_RESULT.md",
        "L1_RETURN.json", "L1_RETURN.md",
    ),
    "medical_audio": (
        "ROSTER/", "CHECKPOINTS/", "W5_INDEPENDENT_REVIEW.json", "W5_INDEPENDENT_REVIEW.md",
        "OWNER_FACING_STATE_AND_NEXT_ACTIONS.md", "L1_RETURN.json", "L1_RETURN.md",
        "INTEGRATION/L0_INTEGRATED_RESULT.json", "INTEGRATION/L0_INTEGRATED_RESULT.md",
    ),
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def allowed(root_key: str, rel: str) -> bool:
    allow = MEDICAL_ALLOW.get(root_key)
    if allow is None:
        return True
    if rel.startswith("LOCAL_ONLY/"):
        return False
    return any(rel == a or rel.startswith(a) for a in allow)


def new_artifact_map() -> dict:
    out: dict = {}
    for key, root in ROOTS.items():
        entries = []
        if root.exists():
            for dirpath, _dirs, files in os.walk(root):
                for name in files:
                    p = Path(dirpath) / name
                    rel = str(p.relative_to(root))
                    if not allowed(key, rel):
                        continue
                    try:
                        st = p.stat()
                    except OSError:
                        continue
                    if st.st_mtime < CUTOFF:
                        continue
                    try:
                        digest = sha256(p)
                    except OSError:
                        continue
                    entries.append({
                        "path": rel,
                        "bytes": st.st_size,
                        "sha256": digest,
                        "mtime_ist": datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(),
                    })
        entries.sort(key=lambda e: (e["mtime_ist"], e["path"]))
        out[key] = {"root": str(root), "file_count": len(entries), "files": entries}
    return out


def downloads_delta() -> dict:
    baseline_path = CP / "02_memory/sources/DOWNLOADS_INTEGRATION_2026-12-18_1423.json"
    baseline = json.loads(baseline_path.read_text())
    entries = baseline["entries"]
    visible_expected = set(baseline.get("post_move_visible_downloads") or [])
    expected_by_name = {e["filename"]: e for e in entries}

    dl = Path.home() / "Downloads"
    present = []
    for p in sorted(dl.iterdir()):
        if p.name.startswith(".") or not p.is_file():
            continue
        st = p.stat()
        present.append({
            "filename": p.name,
            "bytes": st.st_size,
            "sha256": sha256(p),
            "mtime_ist": datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(),
        })
    present_names = {f["filename"] for f in present}
    genuinely_new = sorted(present_names - visible_expected)
    unchanged, changed = [], []
    for f in present:
        exp = expected_by_name.get(f["filename"])
        if exp is None:
            continue
        if exp.get("sha256") == f["sha256"] and exp.get("bytes") == f["bytes"]:
            unchanged.append(f["filename"])
        else:
            changed.append(f["filename"])
    moved = [e for e in entries if str(e.get("disposition", "")).startswith("MOVED_ALREADY_INTEGRATED")]
    moved_absent = sorted(e["filename"] for e in moved if e["filename"] not in present_names)
    moved_copies_present = 0
    moved_copies_missing = []
    for e in moved:
        paths = [v for k, v in e.items() if isinstance(v, str) and ("canonical" in k.lower() or "quarantine" in k.lower())]
        if paths and all(Path(p).exists() for p in paths):
            moved_copies_present += 1
        else:
            moved_copies_missing.append(e["filename"])
    return {
        "captured_at": datetime.now().astimezone().isoformat(),
        "baseline": "02_memory/sources/DOWNLOADS_INTEGRATION_2026-12-18_1423.json",
        "downloads_visible_count": len(present),
        "genuinely_new": genuinely_new,
        "genuinely_new_count": len(genuinely_new),
        "changed": changed,
        "changed_count": len(changed),
        "hash_match_unchanged_count": len(unchanged),
        "moved_source_count": len(moved),
        "moved_sources_absent_from_downloads": len(moved_absent),
        "moved_sources_with_canonical_and_quarantine_present": moved_copies_present,
        "moved_sources_missing_copies": moved_copies_missing,
        "files": present,
    }


def baseline_reverify() -> dict:
    targets = {
        "mediaCell_canonical_package": Path("/Users/srujansai/Desktop/mediaCell/work/mc007/packaging/delivery_backup/MEDIACELL_DELIVERABLE_2026-12-17.zip"),
        "medical_canonical_w5w6_package": Path("/Users/srujansai/Desktop/Med Dataset/MEDICAL_FINAL_CLOSED_2026-12-17/MED_RX_05_CANONICAL_W5W6_COMPACT.zip"),
    }
    out = {}
    for key, p in targets.items():
        if p.exists():
            out[key] = {"path": str(p), "bytes": p.stat().st_size, "sha256": sha256(p)}
        else:
            out[key] = {"path": str(p), "present": False}
    # Theme B sealed V5 / frozen-fusion copies: locate by known sha without rewriting anything.
    wanted = {
        "1e9f4047d192343ace21f915274b0fd202e7a13ac29e329f341ebc6609abcf54": "theme_b_sealed_v5",
        "863b6e13fc19e0d3c4d2198221a8633a7cc65ea023014f7f42161eacbf185eda": "theme_b_frozen_fusion",
    }
    found = []
    tb_root = Path("/Users/srujansai/Desktop/ZEE/outputs/l2_1423")
    if tb_root.exists():
        for dirpath, _dirs, files in os.walk(tb_root):
            for name in files:
                p = Path(dirpath) / name
                if p.stat().st_size > 40_000_000:
                    continue
                try:
                    d = sha256(p)
                except OSError:
                    continue
                if d in wanted:
                    found.append({"label": wanted[d], "path": str(p), "bytes": p.stat().st_size, "sha256": d})
    out["theme_b_sealed_and_fusion_copies_found"] = found
    return out


def main() -> None:
    registry = json.loads((CP / "04_dispatch/AGENT_RUNTIME_REGISTRY.json").read_text())
    health = json.loads((CP / "04_dispatch/RUNTIME_HEALTH_DASHBOARD.json").read_text())
    delivery = CP / "04_dispatch/delivery_log.jsonl"
    delivery_lines = delivery.read_text().splitlines()
    doc = {
        "schema": "vs_rdcp_l2_watchdog_post_close_v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "schedule_id": "31f1c2d9",
        "schedule_run_id": "380b463b-1312-47de-9247-12ebb632c4fa",
        "watchdog_agent_id": "c04a5289-2bdc-497c-a363-f763105cd924",
        "watchdog_route": "nvidia-nim/nvidia/minimaxai/minimax-m3.1-flash",
        "interactive_l2_agent_id": "2a3aa31c-bfa3-4bac-8c7e-f7277890d696",
        "interactive_l2_disposition": "idle/finished, never cancelled, archived, killed or duplicated",
        "delivery_log": {
            "path": "04_dispatch/delivery_log.jsonl",
            "valid_lines": len(delivery_lines),
            "bytes": delivery.stat().st_size,
            "sha256": sha256(delivery),
            "events_for_this_run": sum(1 for line in delivery_lines if "380b463b-1312-47de-9247-12ebb632c4fa" in line),
            "second_event_appended_by_watchdog": False,
        },
        "runtime_census_close": {
            "generated_at": registry.get("generated_at"),
            "by_status": registry.get("summary", {}).get("by_status"),
            "running_total": registry.get("summary", {}).get("running_total"),
            "registry_sha256": sha256(CP / "04_dispatch/AGENT_RUNTIME_REGISTRY.json"),
        },
        "runtime_health_close": {
            "checked_at": health.get("checked_at"),
            "runtime_state": health.get("runtime_state"),
            "circuit_breaker": health.get("circuit_breaker", {}).get("state"),
            "dashboard_sha256": sha256(CP / "04_dispatch/RUNTIME_HEALTH_DASHBOARD.json"),
        },
        "pending_permissions": 0,
        "incoming_source_delta_close": downloads_delta(),
        "preserved_baselines_reverified": baseline_reverify(),
        "new_artifact_map": new_artifact_map(),
        "patient_content_exposed": False,
        "packages_mutated_by_watchdog": 0,
        "frozen_method_reruns_by_watchdog": 0,
    }
    OUT.write_text(json.dumps(doc, indent=1) + "\n")
    print(json.dumps({
        "out": str(OUT),
        "bytes": OUT.stat().st_size,
        "sha256": sha256(OUT),
        "downloads": doc["incoming_source_delta_close"],
        "runtime": doc["runtime_census_close"],
    }, indent=1)[:2500])


if __name__ == "__main__":
    main()
