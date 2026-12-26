#!/usr/bin/env python3
"""
L1 INDEPENDENT VERIFICATION — ZEE Theme A TA-V1.2 release.

Deliberately does NOT reuse L0's tools (tools/gate_checks.py, tools/l0_verify.py).
It re-derives every acceptance claim from first principles against a FRESH COPY of
the release tree, then emits an evidence JSON the L1 return file can cite.

Usage:  python3 l1_independent_verify.py --lane <lane_root> --out <out.json>
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

PY = "/usr/local/bin/python3"
SAMPLE_DIR = Path("/Users/srujansai/Desktop/ZEE/contract_ocr/samples")
PARIMALA = SAMPLE_DIR / "Executed Contract_Parimala & Co_Karuppu.pdf"


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def free_port() -> int:
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def http_json(url: str, timeout: int = 60):
    req = urllib.request.Request(url)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read(), dict(e.headers)


def http_post_multipart(url: str, file_path: Path, timeout: int = 300):
    boundary = "----L1Boundary7d91f2c4"
    body = bytearray()
    body += f"--{boundary}\r\n".encode()
    body += (f'Content-Disposition: form-data; name="file"; filename="{file_path.name}"\r\n'
             "Content-Type: application/pdf\r\n\r\n").encode()
    body += file_path.read_bytes()
    body += f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(url, data=bytes(body), method="POST")
    req.add_header("Content-Type", f"multipart/form-data; boundary={boundary}")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read(), dict(e.headers)


def wait_health(port: int, deadline: int = 60):
    t0 = time.time()
    last = ""
    while time.time() - t0 < deadline:
        try:
            code, body, _ = http_json(f"http://127.0.0.1:{port}/api/health", timeout=5)
            if code == 200:
                return True, json.loads(body), round(time.time() - t0, 2)
            last = f"HTTP {code}: {body[:200]!r}"
        except Exception as e:  # noqa: BLE001
            last = f"{type(e).__name__}: {e}"
        time.sleep(0.6)
    return False, last, round(time.time() - t0, 2)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lane", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    lane = Path(args.lane).resolve()
    release = lane / "release"
    runs = lane / "runs"
    evidence = lane / "evidence"

    R: dict = {"checked_ist": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "lane": str(lane),
               "method": "fresh copy of release/ tree, launched independently of L0 tooling"}

    # ---------- A. immutable baseline ----------
    run_dirs = sorted(p.name for p in runs.iterdir() if p.is_dir() and p.name.startswith("TA-"))
    sums_ok, bad = 0, []
    for d in run_dirs:
        dd = runs / d
        if not (dd / "SHA256SUMS").is_file():
            bad.append(f"{d}: no SHA256SUMS")
            continue
        proc = subprocess.run(["sha256sum", "-c", "SHA256SUMS"], cwd=dd,
                              capture_output=True, text=True)
        if proc.returncode == 0:
            sums_ok += 1
        else:
            bad.append(f"{d}: {proc.stdout.strip()[:200]}")
    R["immutable_baseline"] = {
        "run_count": len(run_dirs), "expected_run_count": 12,
        "run_count_ok": len(run_dirs) == 12,
        "sha256sums_verified": sums_ok, "all_sha256sums_ok": sums_ok == len(run_dirs) == 12,
        "failures": bad, "run_ids": run_dirs,
    }

    # ---------- B. release tree completeness ----------
    required = ["start.sh", "stop.sh", "run_tests.sh", "README.md", "DEFECTS.md",
                "requirements.txt", "RELEASE_MANIFEST.json"]
    present = {f: (release / f).is_file() for f in required}
    R["release_tree"] = {
        "root": str(release), "exists": release.is_dir(),
        "required_files": present,
        "all_required_present": all(present.values()),
        "app_dir": (release / "app").is_dir(),
        "spa_dist_index": (release / "app/frontend/dist/index.html").is_file(),
        "demo_files": len(list((release / "demo").glob("*"))) if (release / "demo").is_dir() else 0,
        "tools_present": sorted(p.name for p in (release / "tools").glob("*")) if (release / "tools").is_dir() else [],
    }

    # ---------- C. independent launch from a clean copy ----------
    tmp = Path(tempfile.mkdtemp(prefix="l1_rel_"))
    tree = tmp / "release"
    shutil.copytree(release, tree)
    port = free_port()
    env = dict(os.environ, PORT=str(port), HOST="127.0.0.1", PYTHON=PY)
    log = tmp / "start.log"
    launch = {"copy": str(tree), "port": port}
    try:
        with open(log, "w") as fh:
            proc = subprocess.run(["bash", "start.sh"], cwd=tree, env=env,
                                  text=True, timeout=180, stdout=fh, stderr=subprocess.STDOUT)
        log_text = log.read_text(errors="replace") if log.exists() else ""
        launch["start_exit_code"] = proc.returncode
        launch["stdout_tail"] = log_text[-2500:]
        launch["prints_READY_http"] = "READY http" in log_text
        ok, health, secs = wait_health(port, deadline=60)
        launch["health_reachable"] = ok
        launch["health_seconds"] = secs
        launch["health"] = health if ok else health
        if ok:
            launch["health_ok"] = health.get("ok")
            launch["release_version"] = health.get("release_version")
            launch["frontend_mounted"] = health.get("frontend_mounted")
            launch["runs_on_disk"] = health.get("runs_on_disk")
            launch["engine_version"] = health.get("engine_version")
            launch["field_schema_version"] = health.get("field_schema_version")
            launch["external_model_calls"] = health.get("external_model_calls")

            # SPA served at /
            try:
                code, body, hdrs = http_json(f"http://127.0.0.1:{port}/", timeout=15)
                txt = body.decode("utf-8", "replace")
                launch["spa_status"] = code
                launch["spa_content_type"] = hdrs.get("Content-Type")
                launch["spa_has_root_div"] = '<div id="root"' in txt or 'id="root"' in txt
                launch["spa_html_bytes"] = len(body)
            except Exception as e:  # noqa: BLE001
                launch["spa_error"] = f"{type(e).__name__}: {e}"

            # upload the real text-layer contract
            st, body, _ = http_post_multipart(f"http://127.0.0.1:{port}/api/extract", PARIMALA)
            launch["upload_status"] = st
            try:
                res = json.loads(body)
            except Exception:  # noqa: BLE001
                res = {}
                launch["upload_body_head"] = body[:400].decode("utf-8", "replace")
            doc = res.get("document", {}) if isinstance(res, dict) else {}
            fields = res.get("fields", []) if isinstance(res, dict) else []
            if isinstance(doc, dict) and "fields" in doc:
                fields = doc["fields"]
            launch["upload_run_id"] = doc.get("run_id") or res.get("run_id")
            launch["upload_field_count"] = len(fields)
            launch["upload_14_fields"] = len(fields) == 14
            launch["upload_schema_version"] = doc.get("field_schema_version") or res.get("field_schema_version")
            launch["upload_engine_version"] = doc.get("engine_version") or res.get("engine_version")
            launch["upload_pages"] = doc.get("page_count") or doc.get("pages")
            # Gate 4: every displayed field has EITHER a cited provenance record
            # (quote/page/locator) OR an explicit "source not located" state.
            bad_prov = []
            states = {}
            cited = 0
            not_located = 0
            for f in fields:
                stt = f.get("state")
                states[stt] = states.get(stt, 0) + 1
                has_cited = bool((f.get("quote") or "").strip()
                                 or f.get("value_locator") or f.get("locator")
                                 or (f.get("evidence") or []))
                has_not_located = bool(f.get("search_evidence") or f.get("state_definition"))
                if has_cited:
                    cited += 1
                if has_not_located:
                    not_located += 1
                if not (has_cited or has_not_located):
                    bad_prov.append({"field": f.get("key") or f.get("label"),
                                     "state": stt, "has_cited_provenance": has_cited,
                                     "has_explicit_not_located": has_not_located})
            launch["state_distribution"] = states
            launch["fields_with_cited_provenance"] = cited
            launch["fields_with_explicit_not_located_state"] = not_located
            launch["fields_missing_state_or_provenance"] = bad_prov
            launch["all_fields_have_state_and_provenance"] = not bad_prov
            # a FOUND field must carry a page + quote
            found = [f for f in fields if (f.get("state") or "").upper() == "FOUND"]
            launch["found_count"] = len(found)
            launch["found_with_page_and_quote"] = all(
                f.get("page") is not None and (f.get("quote") or "").strip() for f in found)
            launch["found_with_locator"] = all(
                bool(f.get("value_locator") or f.get("locator")) for f in found)

            # exports
            for kind in ("json", "csv"):
                try:
                    code, b, h = http_json(f"http://127.0.0.1:{port}/api/runs/{launch['upload_run_id']}/export.{kind}", timeout=30)
                    launch[f"export_{kind}_status"] = code
                    launch[f"export_{kind}_bytes"] = len(b)
                    launch[f"export_{kind}_content_type"] = h.get("Content-Type")
                    if kind == "csv" and code == 200:
                        rows = list(csv.DictReader(b.decode("utf-8", "replace").splitlines()))
                        launch["export_csv_rows"] = len(rows)
                        launch["export_csv_has_provenance_cols"] = all(
                            c in (rows[0].keys() if rows else []) for c in ("quote", "page"))
                except Exception as e:  # noqa: BLE001
                    launch[f"export_{kind}_error"] = f"{type(e).__name__}: {e}"

            # duplicate upload determinism
            st2, body2, _ = http_post_multipart(f"http://127.0.0.1:{port}/api/extract", PARIMALA)
            try:
                doc2 = json.loads(body2).get("document", {})
            except Exception:  # noqa: BLE001
                doc2 = {}
            launch["duplicate_run_id_same"] = (doc2.get("run_id") == launch.get("upload_run_id"))
            launch["duplicate_status"] = st2

            # no-scan contract
            try:
                st3, body3, _ = http_post_multipart(
                    f"http://127.0.0.1:{port}/api/extract",
                    Path(tempfile.mkstemp(suffix=".txt")[1]))
                launch["non_pdf_status"] = st3
            except Exception as e:  # noqa: BLE001
                launch["non_pdf_status"] = f"error {type(e).__name__}"
    finally:
        subprocess.run(["bash", "stop.sh"], cwd=tree, env=env, capture_output=True, text=True, timeout=90)
        time.sleep(1.0)
        try:
            code, _, _ = http_json(f"http://127.0.0.1:{port}/api/health", timeout=3)
            launch["port_closed_after_stop"] = code != 200
        except Exception:  # noqa: BLE001
            launch["port_closed_after_stop"] = True
        shutil.rmtree(tmp, ignore_errors=True)
    R["independent_launch"] = launch

    # ---------- D. evidence pack ----------
    ev_required = ["gate_checks.json", "pytest.log", "vitest.log", "typecheck.log", "build.log",
                   "clean_setup.log", "l0_clean_setup.log", "review_worksheet.csv",
                   "baseline_sha256_after.json", "locator_accuracy.json", "corpus_real.json",
                   "corpus_synthetic.json", "failure_cases.json", "e2e_browser/e2e_report.json",
                   "l0_verification/l0_verification.json"]
    ev = {f: (evidence / f).is_file() for f in ev_required}
    R["evidence_pack"] = {"files": ev, "all_present": all(ev.values())}

    ws = evidence / "review_worksheet.csv"
    if ws.is_file():
        with open(ws, newline="") as fh:
            rows = list(csv.reader(fh))
        R["review_worksheet"] = {
            "header": rows[0] if rows else [],
            "body_rows": max(len(rows) - 1, 0),
            "expected_body_rows": 168,
            "body_rows_ok": (len(rows) - 1) == 168,
            "has_required_columns": all(c in (rows[0] if rows else [])
                                        for c in ("run_id", "field_key", "state", "value",
                                                  "quote", "page", "correct_value", "reviewer_verdict")),
        }

    e2e = evidence / "e2e_browser/e2e_report.json"
    if e2e.is_file():
        d = json.loads(e2e.read_text())
        steps = d.get("steps", [])
        R["e2e"] = {
            "totals": d.get("totals"),
            "steps": [{"name": s.get("name"), "status": s.get("status")} for s in steps],
            "all_pass": all((s.get("status") or "").upper() == "PASS" for s in steps) and bool(steps),
            "console_errors": d.get("console_errors"),
            "page_errors": d.get("page_errors"),
            "screenshots_on_disk": len(list((evidence / "e2e_browser").glob("*.png"))),
        }

    l0v = evidence / "l0_verification/l0_verification.json"
    if l0v.is_file():
        d = json.loads(l0v.read_text())
        rowsv = d.get("rows", [])
        R["l0_verification"] = {
            "row_count": len(rowsv),
            "all_rows_pass": all(r.get("pass") for r in rowsv) and bool(rowsv),
            "all_rows_navigated": all(r.get("navigated") for r in rowsv) and bool(rowsv),
            "console_errors": d.get("console_errors"),
            "timeout_case": d.get("timeout_case"),
        }

    # ---------- E. claims hygiene (no fabricated accuracy) ----------
    banned = re_banned = None
    try:
        import re
        banned = re.compile(
            r"(\b\d{2,3}(?:\.\d+)?\s*%\s*(?:accurac|correct|precis|recall|f1)"
            r"|\b(?:accurac|correct|precis|recall)\w*\D{0,30}\d{2,3}(?:\.\d+)?\s*%"
            r"|\b100\s*%|\btop[- ]tier\b)", re.I)
    except Exception:  # noqa: BLE001
        pass
    scan_targets = [release / "README.md", release / "DEFECTS.md",
                    lane / "L0_COMPLETION_TA-V1.2.json"]
    claims = {}
    for t in scan_targets:
        if t.is_file():
            txt = t.read_text(errors="replace")
            hits = banned.findall(txt) if banned else []
            claims[str(t.relative_to(lane))] = {
                "exists": True, "banned_pattern_hits": hits[:5],
                "states_gold_not_measured": "correctness vs human gold: NOT MEASURED" in txt,
            }
    R["claims_hygiene"] = claims

    # ---------- F. manifest integrity ----------
    man = release / "RELEASE_MANIFEST.json"
    if man.is_file():
        d = json.loads(man.read_text())
        raw = d.get("files") or d.get("entries") or []
        bad_manifest = []
        if isinstance(raw, dict):
            entries = [{"path": k, **(v if isinstance(v, dict) else {"sha256": v})} for k, v in raw.items()]
        else:
            entries = [e for e in raw if isinstance(e, dict)]
        for e in entries:
            p = release / (e.get("path") or e.get("name"))
            if not p.is_file():
                bad_manifest.append(f"missing:{e.get('path') or e.get('name')}")
                continue
            want = e.get("sha256")
            if want and sha256_file(p) != want:
                bad_manifest.append(f"mismatch:{e.get('path') or e.get('name')}")
        R["release_manifest"] = {
            "exists": True, "release_version": d.get("release_version"),
            "built_utc": d.get("built_utc"),
            "engine_version": d.get("engine_version"),
            "schema_version": d.get("schema_version"),
            "file_count_declared": d.get("file_count"),
            "file_entries_verified": len(entries), "problems": bad_manifest,
            "all_hashes_match": not bad_manifest,
        }
    else:
        R["release_manifest"] = {"exists": False}

    Path(args.out).write_text(json.dumps(R, indent=1) + "\n")
    print(json.dumps({k: (v.get("all_present") if isinstance(v, dict) and "all_present" in v else None)
                      for k, v in R.items()}, indent=1))
    print("\nL1 verification written to", args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
