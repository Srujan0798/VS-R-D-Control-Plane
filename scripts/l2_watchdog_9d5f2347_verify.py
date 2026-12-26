#!/usr/bin/env python3
"""Bounded L2 watchdog verification for schedule run 9d5f2347 (18 Dec 2026, 14:23 owner delta).

Read-only against every project lane. The only file this script writes is the
control-plane evidence artifact named by --out. Project artifacts are copied to a
temporary snapshot when a test must be executed, so no lane bytes are mutated.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
TMP = Path("/private/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode")
ZEE = Path("/Users/srujansai/Desktop/ZEE")
MED = Path("/Users/srujansai/Desktop/Med Dataset")
SB = Path("/Users/srujansai/Desktop/Media Second Brain")
MC = Path("/Users/srujansai/Desktop/mediaCell")

SCHEDULE_ID = "31f1c2d9"
RUN_ID = "9d5f2347-b874-469b-8df8-feb866a8e45b"
WATCHDOG_AGENT_ID = "52b34697-e0fc-4a45-b581-a08b1e008648"
WATCHDOG_WORKSPACE_ID = "wks_338fa838814e0b50"
WATCHDOG_ROUTE = "nvidia-nim/nvidia/minimaxai/minimax-m3.1-flash"
INTERACTIVE_L2_AGENT_ID = "2a3aa31c-bfa3-4bac-8c7e-f7277890d696"
OWNER_DELTA_IST = "2026-12-18T14:23:00+05:30"


def sha256(path: Path) -> str | None:
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return None


def file_row(path: Path) -> dict:
    row: dict = {"path": str(path), "exists": path.is_file()}
    if path.is_file():
        b = path.read_bytes()
        row["bytes"] = len(b)
        row["sha256"] = hashlib.sha256(b).hexdigest()
        row["mtime_ist"] = dt.datetime.fromtimestamp(path.stat().st_mtime).astimezone().isoformat()
    return row


def json_ok(path: Path) -> bool:
    try:
        json.loads(path.read_text())
        return True
    except Exception:
        return False


def tree_snapshot(src: Path, prefix: str) -> Path:
    TMP.mkdir(parents=True, exist_ok=True)
    dst = Path(tempfile.mkdtemp(prefix=prefix, dir=TMP)) / "pkg"
    shutil.copytree(src, dst, copy_function=shutil.copy2)
    return dst


def tree_digest(root: Path) -> tuple[int, int, str]:
    files = [p for p in root.rglob("*") if p.is_file()]
    h = hashlib.sha256()
    for p in sorted(files, key=lambda x: str(x.relative_to(root))):
        h.update(str(p.relative_to(root)).encode())
        h.update(p.read_bytes())
    return len(files), sum(p.stat().st_size for p in files), h.hexdigest()


def snap_files(root: Path) -> int:
    return sum(1 for p in root.rglob("*") if p.is_file())


def run(cmd: list[str], cwd: Path, timeout: int = 900, env: dict | None = None) -> dict:
    e = dict(os.environ)
    if env:
        e.update(env)
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, env=e)
        return {
            "cmd": " ".join(cmd),
            "exit": r.returncode,
            "stdout_tail": (r.stdout or "").strip().splitlines()[-6:],
            "stderr_tail": (r.stderr or "").strip().splitlines()[-6:],
        }
    except subprocess.TimeoutExpired:
        return {"cmd": " ".join(cmd), "exit": "TIMEOUT", "stdout_tail": [], "stderr_tail": []}


def signal_lines(text: str, needles: tuple[str, ...]) -> list[str]:
    return [l for l in (text or "").splitlines() if any(n in l.upper() for n in needles)]


def verify_second_brain() -> dict:
    root = SB / "outputs/l2_1423/second_brain_final"
    out: dict = {"root": str(root), "exists": root.is_dir()}
    if not root.is_dir():
        return out
    out["live_file_count"] = sum(1 for p in root.rglob("*") if p.is_file())
    out["live_bytes"] = sum(p.stat().st_size for p in root.rglob("*") if p.is_file())
    snap = tree_snapshot(root, "sb_l2_9d5f_")
    files, nbytes, digest = tree_digest(snap)
    out["snapshot"] = {"path": str(snap), "files": files, "bytes": nbytes, "tree_digest": digest}
    out["tests"] = {
        "W2": run(["python3", "W2_DOMAIN_CONTRACT/test_domain_contract.py"], snap),
        "W3": run(["python3", "W3_THEME_A_COMPAT/test_compatibility.py"], snap),
        "W4": run(["sh", "W4_THEME_B_BOUNDARY/run_boundary_test.sh"], snap),
        "W4_manifest": run(["python3", "W4_THEME_B_BOUNDARY/verify_manifest.py"], snap),
    }
    for key, cmd in (("W2", "W2"), ("W3", "W3"), ("W4", "W4")):
        out["tests"][key]["signal"] = signal_lines(
            " ".join(out["tests"][key]["stdout_tail"] + out["tests"][key]["stderr_tail"]),
            ("PASS", "FAIL", "TOTAL", "EXIT", "MANIFEST", "FAILURE"),
        )
    schema = json.loads((snap / "W2_DOMAIN_CONTRACT/domain_contract_schema.json").read_text())
    sl = schema.get("definitions", {}).get("AttributeRecord", {}).get("properties", {}).get("source_locators", {})
    pos = json.loads((snap / "W2_DOMAIN_CONTRACT/positive_cases.json").read_text())
    hashes: list[str] = []

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "artifact_hash" and isinstance(v, str):
                    hashes.append(v)
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(pos)
    out["w2_schema_diagnostics"] = {
        "global_source_locators_minItems": sl.get("minItems"),
        "artifact_hash_lengths": [len(x) for x in hashes],
        "artifact_hash_all_64_lowerhex": all(len(x) == 64 and all(c in "0123456789abcdef" for c in x) for x in hashes),
    }
    invalid = []
    for p in sorted((snap / "W3_THEME_A_COMPAT").rglob("*.json")):
        if not json_ok(p):
            invalid.append(str(p.relative_to(snap)))
    out["w3_invalid_json_files"] = invalid
    out["terminal_artifacts"] = {
        rel: file_row(root / rel)
        for rel in ("L1_RETURN.json", "L0_ROSTER_FINAL.json", "W5_FINAL_INDEPENDENT_REVIEW.json")
    }
    return out


def verify_medical_cell() -> dict:
    root = MED / "work/l2_1423/medical_cell"
    out: dict = {"root": str(root), "exists": root.is_dir()}
    if not root.is_dir():
        return out
    out["live_file_count"] = sum(1 for p in root.rglob("*") if p.is_file())
    snap = tree_snapshot(root, "mc_l2_9d5f_")
    r1 = run(["python3", "L1_verify.py"], snap)
    r2 = run(["python3", "L0_VERIFY_W1_W4.py"], snap)
    out["tests"] = {
        "L1_verify": {**r1, "signal": signal_lines(" ".join(r1["stdout_tail"] + r1["stderr_tail"]), ("RESULT", "FAIL", "FAILS"))},
        "L0_VERIFY_W1_W4": {**r2, "signal": signal_lines(" ".join(r2["stdout_tail"] + r2["stderr_tail"]), ("RESULT", "FAIL", "FAILS"))},
    }
    out["artifacts"] = {
        rel: file_row(root / rel)
        for rel in (
            "L1_RETURN.json",
            "L1_RETURN.md",
            "roster/L0_ROSTER_v3.json",
            "roster/L0_ROSTER_v4.json",
            "L1_verify.py",
            "L1_verify_superseded_2026-12-18_2254IST.py",
            "L0_INTEGRATED_RESULT_CORRECTION_1.json",
        )
    }
    checker = root / "L1_verify.py"
    if checker.is_file():
        src = checker.read_text(errors="replace")
        out["checker_contract"] = {
            "requires_top_level_l0_agent_id": '"l0_agent_id"' in src and "r.get(\"l0_agent_id\")" in src,
            "requires_worker_provider_model": "provider_model" in src,
            "accepts_provider_creation_string_alternative": "provider_creation_string" in src,
            "accepts_live_lead_alternative": "live_lead" in src,
            "prefers_roster_v4": "L0_ROSTER_v4.json" in src,
        }
    v4 = root / "roster/L0_ROSTER_v4.json"
    if v4.is_file():
        r4 = json.loads(v4.read_text())
        ws = r4.get("workers") or []
        out["roster_v4"] = {
            "l0_agent_id": r4.get("l0_agent_id"),
            "worker_count": len(ws),
            "workers": [
                {
                    "task_id": w.get("task_id"),
                    "agent_id": w.get("agent_id"),
                    "provider_model": w.get("provider_model"),
                    "status": w.get("status"),
                }
                for w in ws
            ],
        }
    return out


def verify_medical_rx() -> dict:
    root = MED / "work/l2_1423/medical_rx"
    pkg = root / "OWNER_REVIEW_PACKAGE"
    out: dict = {"root": str(root)}
    for rel in (
        "L1_RETURN.json",
        "L1_VERIFY/L1_POST_CORRECTION_GATE.json",
        "L1_VERIFY/L1_W5_ATTEMPT4_VERIFICATION.json",
        "L1_VERIFY/L1_INTEGRATION_FINALITY.json",
        "L1_VERIFY/L1_RETURN_SELF_CONSISTENCY.json",
        "OWNER_REVIEW_PACKAGE/PACKAGE_MANIFEST.json",
        "OWNER_REVIEW_CANDIDATE_NOT_FOR_SEND_2026-12-18.zip",
    ):
        out.setdefault("artifacts", {})[rel] = file_row(root / rel)
    fields: dict = {}
    for rel in (
        "L1_VERIFY/L1_POST_CORRECTION_GATE.json",
        "L1_VERIFY/L1_W5_ATTEMPT4_VERIFICATION.json",
        "L1_VERIFY/L1_INTEGRATION_FINALITY.json",
        "L1_VERIFY/L1_RETURN_SELF_CONSISTENCY.json",
        "L1_RETURN.json",
    ):
        p = root / rel
        if not p.is_file():
            continue
        d = json.loads(p.read_text())
        vals: dict = {}

        def collect(o, depth=0):
            if depth > 7:
                return
            if isinstance(o, dict):
                for k, v in o.items():
                    lk = k.lower()
                    if lk in {
                        "overall",
                        "overall_result",
                        "status",
                        "verdict",
                        "release_status",
                        "checks_total",
                        "checks_failed",
                        "failed_check_ids",
                        "failing_check_ids",
                    } and isinstance(v, (str, int, float, bool)) and len(str(v)) < 200:
                        vals.setdefault(lk, sorted(set(vals.get(lk, []) + [str(v)])))[:6]
                    collect(v, depth + 1)
            elif isinstance(o, list):
                for v in o:
                    collect(v, depth + 1)

        collect(d)
        fields[rel] = vals
    out["gate_fields"] = fields
    manifest = json.loads((pkg / "PACKAGE_MANIFEST.json").read_text())
    records: list[dict] = []

    def walk(o):
        if isinstance(o, dict):
            if isinstance(o.get("path"), str):
                records.append(o)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(manifest)
    seen: set[str] = set()
    rows = []
    for rec in records:
        rel = rec["path"]
        if rel in seen:
            continue
        seen.add(rel)
        p = MED / rel
        exp = rec.get("sha256") or rec.get("hash")
        actual = sha256(p) if p.is_file() else None
        rows.append(
            {
                "path": rel,
                "exists": p.is_file(),
                "bytes_match": (rec.get("bytes") in (None, p.stat().st_size)) if p.is_file() else False,
                "sha_match": (exp is None or exp in (actual, "sha256:" + (actual or ""))) if p.is_file() else False,
            }
        )
    out["owner_package_manifest_check"] = {
        "records": len(rows),
        "all_exist": all(r["exists"] for r in rows),
        "all_bytes_match": all(r["bytes_match"] for r in rows),
        "all_sha_match": all(r["sha_match"] for r in rows),
        "bad": [r for r in rows if not (r["exists"] and r["bytes_match"] and r["sha_match"])],
    }
    return out


def verify_medical_audio() -> dict:
    root = MED / "work/l2_1423/medical_audio"
    out: dict = {"root": str(root)}
    for rel in ("L1_RETURN_terminal_v2.json", "L1_RETURN_terminal_v2.md", "W4_PACKAGE_QA.json", "W5_INDEPENDENT_REVIEW_FINAL.json"):
        out.setdefault("artifacts", {})[rel] = file_row(root / rel)
    d = json.loads((root / "L1_RETURN_terminal_v2.json").read_text())
    out["terminal_v2"] = {
        "status": d.get("status"),
        "acceptance_state": d.get("acceptance_state"),
        "release_blocked": d.get("release_blocked"),
        "owner_gates_open": d.get("owner_gates_open"),
        "overall": d.get("overall"),
    }
    return out


def verify_theme_a() -> dict:
    root = ZEE / "outputs/l2_1423/theme_a"
    out: dict = {"root": str(root), "exists": root.is_dir()}
    if not root.is_dir():
        return out
    out["file_count"] = sum(1 for p in root.rglob("*") if p.is_file())
    out["terminal_artifacts"] = {
        rel: file_row(root / rel)
        for rel in ("L0_ARTIFACT_MANIFEST_TERMINAL.json", "L1_RETURN.json", "L1_RETURN.md")
    }
    man_path = root / "L0_ARTIFACT_MANIFEST_V2.json"
    out["manifest_v2"] = file_row(man_path)
    if man_path.is_file():
        man = json.loads(man_path.read_text())
        recs: list[dict] = []

        def walk(o):
            if isinstance(o, dict):
                if isinstance(o.get("path"), str) and ("sha256" in o or "hash" in o):
                    recs.append(o)
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)

        walk(man)
        listed: set[str] = set()
        mism: list[str] = []
        missing: list[str] = []
        for rec in recs:
            rel = rec["path"]
            listed.add(rel)
            p = root / rel
            if not p.is_file():
                missing.append(rel)
                continue
            exp = rec.get("sha256") or rec.get("hash")
            actual = sha256(p)
            if exp and actual and exp not in (actual, "sha256:" + actual):
                mism.append(rel)
        actual_files = {
            str(p.relative_to(root))
            for p in root.rglob("*")
            if p.is_file() and "__pycache__" not in str(p) and not str(p).endswith(".pyc")
        }
        out["manifest_v2_check"] = {
            "declared": len(recs),
            "hash_mismatches": mism,
            "missing": missing,
            "unlisted": sorted(actual_files - listed),
        }
    return out


def verify_theme_b() -> dict:
    accepted = ZEE / "outputs/l2_1423/theme_b"
    recovery = ZEE / "outputs/l2_1423/theme_b_recovery"
    execution = ZEE / "outputs/l2_1423/theme_b_execution"
    # The lane's own suites need pytest; the default python3 (3.15) on this host has no
    # pytest module, so use the interpreter that actually carries it.
    py = "/usr/local/bin/python3.12" if Path("/usr/local/bin/python3.12").exists() else "python3"
    # integrated_demo.py resolves ROOT as Path(__file__).resolve().parents[4] and imports the
    # lane's own W2/W3/W4 modules from that root, so the suite only runs from the lane's real
    # location. Run it in place with bytecode + pytest cache disabled, and prove no lane byte
    # changed by comparing a full tree digest before and after.
    before_files, before_bytes, before_digest = tree_digest(accepted)
    suite = run(
        [py, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
        accepted,
        timeout=1800,
        env={"PYTHONDONTWRITEBYTECODE": "1"},
    )
    after_files, after_bytes, after_digest = tree_digest(accepted)
    out: dict = {
        "accepted_root": str(accepted),
        "accepted_l1_return": file_row(accepted / "L1_RETURN.json"),
        "accepted_tests": suite,
        "accepted_tests_mutated_lane": before_digest != after_digest,
        "accepted_tree_digest_before": before_digest,
        "accepted_tree_digest_after": after_digest,
        "accepted_file_count": after_files,
        "accepted_bytes": after_bytes,
        "recovery_root": file_row(recovery) if recovery.exists() else {"path": str(recovery), "exists": recovery.is_dir()},
        "execution_root": {
            "path": str(execution),
            "exists": execution.is_dir(),
            "file_count": sum(1 for p in execution.rglob("*") if p.is_file()) if execution.is_dir() else 0,
        },
        "rejected_roots_not_progress": ["theme_b_next", "theme_b_followup"],
    }
    man = accepted / "L1_ARTIFACT_MANIFEST.json"
    if man.is_file():
        recs: list[dict] = []

        def walk(o):
            if isinstance(o, dict):
                if isinstance(o.get("path"), str) and ("sha256" in o or "hash" in o):
                    recs.append(o)
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)

        walk(json.loads(man.read_text()))
        bad = []
        for rec in recs:
            p = ZEE / rec["path"]
            if not p.is_file():
                bad.append({"path": rec["path"], "issue": "missing"})
                continue
            actual = sha256(p)
            exp = rec.get("sha256") or rec.get("hash")
            if exp and actual and exp not in (actual, "sha256:" + actual):
                bad.append({"path": rec["path"], "issue": "sha_mismatch", "expected": exp, "actual": actual})
        out["accepted_manifest_check"] = {
            "declared": len(recs),
            "matching": len(recs) - len(bad),
            "bad_count": len(bad),
            "bad": bad[:12],
        }
    return out


def verify_mediacell() -> dict:
    root = MC / "work/l2_1423/mediacell_final"
    out: dict = {"root": str(root)}
    for rel in ("L1_RETURN.json", "L1_RETURN.md", "MANIFEST.sha256", "W5_INDEPENDENT_REVIEW.json"):
        out.setdefault("artifacts", {})[rel] = file_row(root / rel)
    jp = root / "L1_RETURN.json"
    try:
        json.loads(jp.read_text())
        out["l1_return_json_valid"] = True
    except Exception as exc:
        out["l1_return_json_valid"] = False
        out["l1_return_json_error"] = str(exc)
    checks = []
    for _ in range(2):
        r = subprocess.run(["shasum", "-a", "256", "-c", "MANIFEST.sha256"], cwd=root, capture_output=True, text=True)
        ok = sum(1 for l in (r.stdout or "").splitlines() if l.strip().endswith(": OK"))
        bad = [l for l in (r.stdout or "").splitlines() if "FAILED" in l or "No such file" in l]
        checks.append({"exit": r.returncode, "ok": ok, "bad": bad})
    out["manifest_checks"] = checks
    return out


def verify_baselines() -> dict:
    targets = {
        "mediaCell_canonical_package": MC / "work/mc007/packaging/delivery_backup/MEDIACELL_DELIVERABLE_2026-12-17.zip",
        "medical_canonical_w5w6_package": MED / "MEDICAL_FINAL_CLOSED_2026-12-17/MED_RX_05_CANONICAL_W5W6_COMPACT.zip",
        "theme_b_sealed_v5_verdict": ZEE / "video_finder/next_stage/release_integrity/L1_V5_BOUNDED_INDEPENDENT_VERDICT.json",
        "theme_b_frozen_fusion_primary": ZEE / "video_finder/next_stage/method/fusion_calibrator.py",
        "theme_b_frozen_fusion_history_copy": ZEE / "video_finder/next_stage/incidents/post_freeze_drift/fusion_calibrator.py",
        "nilesh_outer_zip": ZEE / "handoff_nilesh_2026-12-17/NILESH_SHARE_2026-12-17.zip",
    }
    out = {k: file_row(v) for k, v in targets.items()}
    baseline = MED / "work/l2_1423/medical_rx/L1_BASELINE_CANONICAL_METADATA.json"
    records: list[dict] = []

    def walk(o):
        if isinstance(o, dict):
            if isinstance(o.get("path"), str):
                records.append(o)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(json.loads(baseline.read_text()))
    matched = missing = mismatched = 0
    for rec in records:
        p = Path(rec["path"])
        if not p.is_absolute():
            p = MED / rec["path"]
        if not p.is_file():
            missing += 1
            continue
        exp = rec.get("sha256") or rec.get("hash")
        if exp and exp != sha256(p):
            mismatched += 1
        else:
            matched += 1
    out["medical_rx_baseline_records"] = {
        "records": len(records),
        "match": matched,
        "missing": missing,
        "mismatch": mismatched,
    }
    return out


def verify_downloads() -> dict:
    manifest = json.loads((CP / "02_memory/sources/DOWNLOADS_INTEGRATION_2026-12-18_1423.json").read_text())
    expected = {e["filename"]: e for e in manifest["entries"]}
    dl = Path("/Users/srujansai/Downloads")
    current = {}
    for p in sorted(dl.iterdir()):
        if p.is_file() and not p.name.startswith("."):
            current[p.name] = {"bytes": p.stat().st_size, "sha256": sha256(p)}
    new = sorted(n for n in current if n not in expected)
    changed = [
        {"name": n, "expected": expected[n].get("sha256"), "actual": current[n]["sha256"]}
        for n in current
        if n in expected and expected[n].get("sha256") and expected[n]["sha256"] != current[n]["sha256"]
    ]
    missing = [n for n in expected if n not in current]
    moved = [
        n
        for n in missing
        if "MOVED_ALREADY_INTEGRATED_DUPLICATE" in expected[n].get("disposition", "")
    ]
    # Unpacked / staged directories are invisible to a file-only sweep; record them too.
    dirs = []
    for p in sorted(dl.iterdir()):
        if p.is_dir() and not p.name.startswith("."):
            d_files = [f for f in p.rglob("*") if f.is_file()]
            dirs.append(
                {
                    "name": p.name,
                    "file_count": len(d_files),
                    "bytes": sum(f.stat().st_size for f in d_files),
                    "mtime_ist": dt.datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(),
                }
            )
    return {
        "visible_file_count": len(current),
        "visible_directory_count": len(dirs),
        "directories": dirs,
        "new_vs_1423_manifest": new,
        "changed_vs_1423_manifest": changed,
        "missing_expected_moved_count": len(moved),
        "unexpected_missing": sorted(set(missing) - set(moved)),
        "new_file_detail": {n: current[n] for n in new},
    }


def verify_sources() -> dict:
    p = CP / "02_memory/sources/SOURCE_CHAIN_INDEX.md"
    text = p.read_text(errors="replace")
    counts = {}
    for line in text.splitlines():
        if line.startswith("rows:"):
            counts["rows_line"] = line.strip()
        if line.startswith("gaps:"):
            counts["gaps_line"] = line.strip()
    return {"path": str(p), "sha256": sha256(p), "bytes": p.stat().st_size, **counts}


def verify_runtime() -> dict:
    reg_p = CP / "04_dispatch/AGENT_RUNTIME_REGISTRY.json"
    health_p = CP / "04_dispatch/RUNTIME_HEALTH_DASHBOARD.json"
    out = {"registry": file_row(reg_p), "health": file_row(health_p)}
    if reg_p.is_file():
        reg = json.loads(reg_p.read_text())
        out["registry_generated_at"] = reg.get("generated_at")
        out["registry_summary"] = reg.get("summary")
    if health_p.is_file():
        h = json.loads(health_p.read_text())
        out["health_state"] = h.get("runtime_state")
        out["health_checked_at"] = h.get("checked_at")
        out["circuit_breaker_state"] = (h.get("circuit_breaker") or {}).get("state")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(CP / "02_memory/events/2026-12-18_l2_watchdog_9d5f2347_evidence.json"))
    args = ap.parse_args()
    evidence = {
        "schema": "vs_rdcp_l2_watchdog_cycle_evidence_v1",
        "generated_at": dt.datetime.now().astimezone().isoformat(),
        "schedule_id": SCHEDULE_ID,
        "schedule_run_id": RUN_ID,
        "watchdog_agent_id": WATCHDOG_AGENT_ID,
        "watchdog_workspace_id": WATCHDOG_WORKSPACE_ID,
        "watchdog_route": WATCHDOG_ROUTE,
        "interactive_l2_agent_id": INTERACTIVE_L2_AGENT_ID,
        "owner_delta_ist": OWNER_DELTA_IST,
        "scope_understood": (
            "One bounded L2 watchdog cycle under the 18 Dec 14:23 IST owner delta across the seven active lanes "
            "(Theme A, Theme B, Second Brain contract/domain/integration, Medical RX-05, Medical Cell, Medical Audio, mediaCell). "
            "Independently verify runtime/source/artifact truth, recover only genuinely incomplete L1 work through the existing "
            "L1 hierarchy, reject fabricated or rejected returns, preserve frozen/governed/privacy artifacts, and append exactly one "
            "provenance-bearing portfolio event plus one additive current-state section. No external send, git push, destructive "
            "deletion, provider/config edit, credential action, download, or unsupported completion."
        ),
        "runtime": verify_runtime(),
        "source_chain": verify_sources(),
        "downloads": verify_downloads(),
        "protected_baselines": verify_baselines(),
        "lanes": {
            "theme_a": verify_theme_a(),
            "theme_b": verify_theme_b(),
            "second_brain": verify_second_brain(),
            "medical_rx": verify_medical_rx(),
            "medical_cell": verify_medical_cell(),
            "medical_audio": verify_medical_audio(),
            "mediacell": verify_mediacell(),
        },
    }
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"out": str(out_path), "sha256": sha256(out_path), "bytes": out_path.stat().st_size}, ensure_ascii=False))


if __name__ == "__main__":
    main()
