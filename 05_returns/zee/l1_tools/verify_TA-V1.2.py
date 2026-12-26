#!/usr/bin/env python3
"""L1 independent re-verification of Theme A release TA-V1.2 (non-browser gates).

L1 runs this against a FRESH COPY of the release tree, never the working tree, so it
proves the clean-setup gate rather than the developer's state. It writes its own
evidence under an output directory and exits non-zero on the first failed check.

    python3 verify_TA-V1.2.py --release <release dir> --out <evidence dir>

Checks (each is one of the 03_ acceptance gates):
  M  manifest      every file in RELEASE_MANIFEST.json exists with the recorded sha256
  S  start         ./start.sh from the copied dir prints READY and /api/health is 200
  U  upload        real contract -> 200, 14 fields, deterministic run_id, result_sha256
                   equals the immutable baseline run's audit.json
  G  geometry      /geometry returns one page record per page with cropbox_pdf
  E  exports       export.json + export.csv download (200); CSV has 14 data rows
  R  review        POST review -> persisted -> appears in export; invalid key rejected
  F  failure       non-PDF bytes 415, malformed synthetic 09 -> 422 with an error code
  D  duplicate     same bytes twice -> same run_id and same result_sha256
  I  immutable     all 12 runs/TA-*/SHA256SUMS still verify (nothing under runs/ changed)
  P  stop          ./stop.sh closes the port
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

ZEE = Path("/Users/srujansai/Desktop/ZEE")
PRODUCT = ZEE / "outputs/l2_1423/theme_a_product"
IMMUTABLE_RUNS = PRODUCT / "runs"
PARIMALA = ZEE / "contract_ocr/samples/Executed Contract_Parimala & Co_Karuppu.pdf"
PARIMALA_RUN_ID = "TA-0E53DC8506A8ADD5"
MALFORMED = PRODUCT / "synthetic_corpus/09_malformed_truncated_xref.pdf"
FIELD_KEYS = ["term_of_agreement", "territory", "excluded_territory", "permitted_languages",
              "license_fees_payment_tranches", "dubbing_rights", "subtitling_rights", "exclusivity",
              "holdback", "excluded_rights", "specific_restrictions", "kind_of_licensed_rights",
              "name_of_sub_licensee", "yt_channels"]

results: list[dict] = []


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def record(gate: str, name: str, ok: bool, detail: str, extra: dict | None = None) -> bool:
    row = {"gate": gate, "check": name, "ok": ok, "detail": detail}
    if extra:
        row.update(extra)
    results.append(row)
    print(f"[{'PASS' if ok else 'FAIL'}] {gate} {name}: {detail}", flush=True)
    return ok


def http(method: str, url: str, data: bytes | None = None, headers: dict | None = None,
         multipart: tuple[str, str, bytes] | None = None, timeout: float = 240.0):
    hdrs = dict(headers or {})
    body = data
    if multipart:
        boundary = "----L1Verify" + hashlib.sha256(str(time.time()).encode()).hexdigest()[:12]
        field, filename, payload = multipart
        body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"{field}\"; "
                f"filename=\"{filename}\"\r\nContent-Type: application/pdf\r\n\r\n").encode() + \
            payload + f"\r\n--{boundary}--\r\n".encode()
        hdrs["Content-Type"] = f"multipart/form-data; boundary={boundary}"
    req = urllib.request.Request(url, data=body, method=method, headers=hdrs)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, dict(resp.headers), resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), exc.read()


def port_open(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0


def verify_immutable(out: Path, tag: str) -> bool:
    """Every runs/TA-*/SHA256SUMS line must verify; count must be 12."""
    ok_all = True
    dirs = sorted(p for p in IMMUTABLE_RUNS.glob("TA-*") if p.is_dir())
    ok_all &= record("I", f"{tag}:run_count", len(dirs) == 12, f"{len(dirs)} immutable run dirs (expect 12)")
    bad = []
    for d in dirs:
        sums = d / "SHA256SUMS"
        if not sums.is_file():
            bad.append(f"{d.name}:SHA256SUMS missing")
            continue
        for line in sums.read_text().splitlines():
            parts = line.split()
            if len(parts) != 2:
                continue
            digest, rel = parts
            f = d / rel
            if not f.is_file() or sha256_file(f) != digest:
                bad.append(f"{d.name}:{rel}")
    ok_all &= record("I", f"{tag}:sha256sums", not bad, "all SHA256SUMS verify" if not bad else f"MISMATCH {bad[:10]}")
    (out / f"immutable_{tag}.json").write_text(json.dumps(
        {"run_dirs": [d.name for d in dirs], "sha256sums_mismatches": bad}, indent=1))
    return ok_all


def baseline_result_sha(run_id: str) -> str | None:
    audit = IMMUTABLE_RUNS / run_id / "audit.json"
    if not audit.is_file():
        return None
    return json.loads(audit.read_text()).get("result_sha256")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--release", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    release = Path(args.release).resolve()
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    failures = 0

    # ---- I (before): immutable baseline intact before L1 touches anything
    if not verify_immutable(out, "before"):
        failures += 1

    # ---- M manifest
    manifest_p = release / "RELEASE_MANIFEST.json"
    if not manifest_p.is_file():
        record("M", "manifest_exists", False, f"{manifest_p} missing")
        (out / "verify_report.json").write_text(json.dumps(results, indent=1))
        return 1
    manifest = json.loads(manifest_p.read_text())
    files = manifest.get("files") or manifest.get("entries") or {}
    if isinstance(files, list):
        files = {e.get("path") or e.get("file"): e for e in files}
    bad, n = [], 0
    for rel, entry in files.items():
        digest = entry.get("sha256") if isinstance(entry, dict) else entry
        f = release / rel
        n += 1
        if not f.is_file() or sha256_file(f) != digest:
            bad.append(rel)
    record("M", "manifest_hashes", not bad and n > 0,
           f"{n} files verified" if not bad else f"MISMATCH/MISSING {bad[:10]}",
           {"release_version": manifest.get("release_version"), "file_count": n})
    if bad or n == 0:
        failures += 1
    for required in ["start.sh", "stop.sh", "README.md", "DEFECTS.md", "requirements.txt",
                     "app/frontend/dist/index.html"]:
        record("M", f"required:{required}", (release / required).is_file(), str(release / required))
        if not (release / required).is_file():
            failures += 1

    # ---- S start from a FRESH COPY (clean-setup gate)
    tmp = Path(tempfile.mkdtemp(prefix="ta_v12_l1verify_", dir="/private/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode"))
    copy = tmp / "release"
    shutil.copytree(release, copy)
    for p in (copy / "app").rglob("__pycache__"):
        shutil.rmtree(p, ignore_errors=True)
    start = copy / "start.sh"
    start.chmod(0o755)
    (copy / "stop.sh").chmod(0o755)
    env_port = 8791
    while port_open(env_port):
        env_port += 1
    import os
    env = dict(os.environ, PORT=str(env_port))
    proc = subprocess.run(["./start.sh"], cwd=copy, capture_output=True, text=True, timeout=120, env=env)
    (out / "start_sh.log").write_text(proc.stdout + "\n--- stderr ---\n" + proc.stderr)
    m = re.search(r"READY\s+(https?://[^\s]+)", proc.stdout)
    base = m.group(1).rstrip("/") if m else f"http://127.0.0.1:{env_port}"
    ok = proc.returncode == 0 and m is not None
    failures += 0 if record("S", "start_sh_ready", ok, f"rc={proc.returncode} url={base}") else 1
    if not ok:
        (out / "verify_report.json").write_text(json.dumps(results, indent=1))
        return 1
    st, hdrs, body = http("GET", base + "/api/health")
    health = json.loads(body) if st == 200 else {}
    failures += 0 if record("S", "health", st == 200 and health.get("ok") is True,
                            f"HTTP {st} release_version={health.get('release_version')} engine={health.get('engine_version')} "
                            f"frontend_mounted={health.get('frontend_mounted')}") else 1
    st, hdrs, body = http("GET", base + "/")
    failures += 0 if record("S", "spa_index", st == 200 and b"<html" in body.lower() and b"<div id=\"root\"" in body,
                            f"HTTP {st} content-type={hdrs.get('content-type')} bytes={len(body)}") else 1

    try:
        # ---- U upload real contract
        t0 = time.perf_counter()
        st, hdrs, body = http("POST", base + "/api/extract",
                              multipart=("file", PARIMALA.name, PARIMALA.read_bytes()))
        wall = round(time.perf_counter() - t0, 2)
        res = json.loads(body) if st == 200 else {}
        (out / "upload_parimala.json").write_bytes(body)
        keys = [f.get("key") for f in res.get("fields", [])]
        states = [f.get("state") for f in res.get("fields", [])]
        ok = (st == 200 and keys == FIELD_KEYS and res.get("schema") == "zee.theme_a.extraction_result.v1"
              and all(s in {"FOUND", "NOT_PRESENT", "NOT_FOUND_IN_DOCUMENT", "AMBIGUOUS", "NEEDS_REVIEW"} for s in states))
        failures += 0 if record("U", "upload_real_contract", ok, f"HTTP {st} wall={wall}s fields={len(keys)}") else 1
        run_id = res.get("document", {}).get("run_id")
        got_sha = res.get("api", {}).get("result_sha256")
        base_sha = baseline_result_sha(PARIMALA_RUN_ID)
        failures += 0 if record("U", "deterministic_run_id", run_id == PARIMALA_RUN_ID, f"run_id={run_id}") else 1
        failures += 0 if record("U", "result_sha256_matches_baseline", bool(got_sha) and got_sha == base_sha,
                                f"got={got_sha} baseline={base_sha}") else 1
        # gate 4: every FOUND field carries quote+page+locator; non-FOUND never carries a value
        found = [f for f in res.get("fields", []) if f["state"] == "FOUND"]
        prov_ok = all(f.get("quote") and f.get("page") and f.get("locator") and f.get("value") is not None for f in found)
        no_halluc = all(f.get("value") is None for f in res.get("fields", []) if f["state"] != "FOUND")
        failures += 0 if record("U", "provenance_on_every_found", prov_ok, f"{len(found)} FOUND fields with quote+page+locator+value") else 1
        failures += 0 if record("U", "no_value_when_not_found", no_halluc,
                                f"states={json.dumps(res.get('summary', {}).get('state_counts'))}") else 1
        (out / "parimala_fields.json").write_text(json.dumps(
            [{"key": f["key"], "state": f["state"], "page": f["page"], "quote": (f.get("quote") or "")[:90],
              "rects": len((f.get("locator") or {}).get("rects") or [])} for f in res.get("fields", [])], indent=1))

        # ---- G geometry
        st, _, body = http("GET", f"{base}/api/runs/{run_id}/geometry")
        geo = json.loads(body) if st == 200 else {}
        pages = geo.get("pages", [])
        failures += 0 if record("G", "geometry_pages", st == 200 and len(pages) == res["document"]["pages"]
                                and all("cropbox_pdf" in p and "rotation" in p for p in pages),
                                f"HTTP {st} pages={len(pages)} space={geo.get('coordinate_space')}") else 1

        # ---- E exports
        st, _, body = http("GET", f"{base}/api/runs/{run_id}/export.json")
        failures += 0 if record("E", "export_json", st == 200 and json.loads(body).get("schema") == "zee.theme_a.extraction_result.v1",
                                f"HTTP {st} bytes={len(body)}") else 1
        st, hdrs, body = http("GET", f"{base}/api/runs/{run_id}/export.csv")
        rows = list(csv.reader(io.StringIO(body.decode("utf-8-sig")))) if st == 200 else []
        failures += 0 if record("E", "export_csv", st == 200 and len(rows) == 15, f"HTTP {st} rows={len(rows) - 1 if rows else 0} (expect 14)") else 1
        st, hdrs, body = http("GET", f"{base}/api/runs/{run_id}/file", headers={"Range": "bytes=0-15"})
        failures += 0 if record("E", "pdf_range", st in (200, 206) and body[:5] == b"%PDF-" and "nosniff" in str(hdrs.get("X-Content-Type-Options", "")),
                                f"HTTP {st} bytes={len(body)} range={hdrs.get('Content-Range')} nosniff={hdrs.get('X-Content-Type-Options')}") else 1

        # ---- R review
        st, _, body = http("POST", f"{base}/api/runs/{run_id}/review",
                           data=json.dumps({"field_key": "territory", "decision": "confirmed", "note": "l1-verify"}).encode(),
                           headers={"Content-Type": "application/json"})
        failures += 0 if record("R", "review_post", st in (200, 201), f"HTTP {st}") else 1
        st, _, body = http("GET", f"{base}/api/runs/{run_id}/review")
        rv = json.loads(body) if st == 200 else {}
        failures += 0 if record("R", "review_get", rv.get("reviews", {}).get("territory", {}).get("decision") == "confirmed",
                                json.dumps(rv)[:160]) else 1
        st, _, body = http("POST", f"{base}/api/runs/{run_id}/review",
                           data=json.dumps({"field_key": "not_a_field", "decision": "confirmed"}).encode(),
                           headers={"Content-Type": "application/json"})
        failures += 0 if record("R", "review_invalid_key_rejected", st == 400, f"HTTP {st}") else 1
        st, _, body = http("GET", f"{base}/api/runs/{run_id}/export.csv")
        failures += 0 if record("R", "review_in_export", st == 200 and "confirmed" in body.decode("utf-8-sig", "ignore"),
                                f"HTTP {st}") else 1

        # ---- F failure cases
        st, _, body = http("POST", base + "/api/extract", multipart=("file", "fake.pdf", b"not a pdf at all" * 10))
        failures += 0 if record("F", "non_pdf_bytes_415", st == 415 and json.loads(body).get("error", {}).get("code") == "NOT_A_PDF",
                                f"HTTP {st} {body[:120]!r}") else 1
        st, _, body = http("POST", base + "/api/extract", multipart=("file", "notes.txt", b"hello"))
        failures += 0 if record("F", "wrong_extension_415", st == 415, f"HTTP {st}") else 1
        st, _, body = http("POST", base + "/api/extract", multipart=("file", "empty.pdf", b""))
        failures += 0 if record("F", "empty_400", st == 400, f"HTTP {st}") else 1
        st, _, body = http("POST", base + "/api/extract", multipart=("file", MALFORMED.name, MALFORMED.read_bytes()))
        code = json.loads(body).get("error", {}).get("code") if st != 200 else "ACCEPTED"
        failures += 0 if record("F", "malformed_pdf_422", st == 422 and code in ("INVALID_PDF", "EMPTY_PDF"), f"HTTP {st} code={code}") else 1
        st, _, body = http("GET", base + "/api/runs/..%2F..%2Fetc/file")
        failures += 0 if record("F", "traversal_rejected", st in (400, 404), f"HTTP {st}") else 1
        st, _, body = http("GET", base + "/api/runs/TA-0000000000000000")
        failures += 0 if record("F", "unknown_run_404", st == 404, f"HTTP {st}") else 1

        # ---- D duplicate upload
        st2, _, body2 = http("POST", base + "/api/extract", multipart=("file", PARIMALA.name, PARIMALA.read_bytes()))
        res2 = json.loads(body2)
        failures += 0 if record("D", "duplicate_same_run", st2 == 200 and res2["document"]["run_id"] == run_id
                                and res2["api"]["result_sha256"] == got_sha,
                                f"HTTP {st2} run_id={res2['document']['run_id']}") else 1
    finally:
        # ---- P stop
        proc = subprocess.run(["./stop.sh"], cwd=copy, capture_output=True, text=True, timeout=60)
        (out / "stop_sh.log").write_text(proc.stdout + "\n--- stderr ---\n" + proc.stderr)
        port = int(base.rsplit(":", 1)[1])
        closed = False
        for _ in range(40):
            if not port_open(port):
                closed = True
                break
            time.sleep(0.25)
        failures += 0 if record("P", "stop_sh_closes_port", proc.returncode == 0 and closed,
                                f"rc={proc.returncode} port {port} closed={closed}") else 1
        # ---- I (after)
        if not verify_immutable(out, "after"):
            failures += 1
        summary = {"checks": len(results), "passed": sum(1 for r in results if r["ok"]),
                   "failed": failures, "release": str(release), "fresh_copy": str(copy)}
        (out / "verify_report.json").write_text(json.dumps({"summary": summary, "results": results}, indent=1))
        print(json.dumps(summary))
        shutil.rmtree(tmp, ignore_errors=True)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
