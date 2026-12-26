#!/usr/bin/env python3
"""L2 fleet & canon health probe — READ-ONLY.

Part of the control-plane harness (directive 15_...2026-12-27 section 3).
It answers, in one verifiable artifact, the questions that were previously
rediscovered by hand each tick:

  1. Are both production lanes up, and is Theme B's uptime consistent with
     its recorded start (i.e. zero restarts)?
  2. Does canon still contain claims that disk has already contradicted?
  3. Is the project registry mirror still byte-identical, as its own header
     claims?
  4. Do the protocol drops in the project folders still verify?

It never authenticates, never sends a key, never writes to a project folder,
never dispatches or revives an agent, and never edits canon.

Exit code: 0 = clean, 1 = at least one ALERT (usable as a gate).
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
DESKTOP = Path.home() / "Desktop"

THEME_A = "https://afe7-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app"
THEME_B = "https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app"
TB_START = datetime(2026, 12, 23, 19, 57, 2)  # recorded TB-V1.3 cut-over start, IST

PROJECTS = ["ZEE", "Med Dataset", "Media Second Brain", "mediaCell"]
DROPS = ["2026-12-27_PROTOCOL_DROP", "2026-12-27_BASE_GOVERNANCE_DROP"]

# Claims L2 has already proven false on disk. If canon still asserts them as live
# truth, the probe reports canon drift instead of letting the next tick repeat them.
#
# Each entry is (file, stale_marker, correction, supersession_token).
#
# The supersession_token matters. L2_ACTIVE_ORDER.md preserves older sections as
# immutable history, so a disproven claim legitimately REMAINS in the file inside a
# section that has been labeled superseded. Flagging that would be a false alarm that
# trains the operator to ignore the probe. So: marker present AND token absent =>
# STALE_CLAIM_PRESENT (alert). Marker present AND token present => SUPERSEDED_IN_PLACE
# (informational, no alert). The token must be a string that can only appear because
# someone deliberately wrote the correction.
STALE_CANON_MARKERS = [
    ("01_portfolio/L2_ACTIVE_ORDER.md",
     "exits `1` (6 passed, 7 warnings OPEN)",
     "P05 verifier now exits 0 with 13/13 CLEAN PASS (L2 ran it 2026-12-27)",
     "item 4's P05 verifier claim is DISPROVEN"),
    ("01_portfolio/project_registry.yaml",
     "exit 1, 6 passed, 7 warnings OPEN",
     "P05 verifier now exits 0 with 13/13 CLEAN PASS (L2 ran it 2026-12-27)",
     "state_correction_2026_12_27"),
]


def http_status(url: str, timeout: int = 20):
    try:
        with urlopen(Request(url, method="GET"), timeout=timeout) as r:
            return r.status
    except HTTPError as e:
        return e.code
    except URLError as e:
        return f"ERR:{e.reason}"
    except Exception as e:  # noqa: BLE001
        return f"ERR:{type(e).__name__}"


def http_body(url: str, timeout: int = 20) -> str:
    try:
        with urlopen(Request(url), timeout=timeout) as r:
            return r.read().decode("utf8", "ignore")
    except Exception:  # noqa: BLE001
        return ""


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def probe_production(now: datetime) -> dict:
    out: dict = {}

    a_codes = {p: http_status(THEME_A + p) for p in ("/", "/api/health", "/api/runs")}
    a_body = http_body(THEME_A + "/api/health")
    a_release = None
    try:
        a_release = json.loads(a_body).get("release_version")
    except Exception:  # noqa: BLE001
        pass
    out["theme_a"] = {
        "codes": a_codes,
        "release_version": a_release,
        "expected": {"/": 200, "/api/health": 200, "/api/runs": 401},
        "ok": a_codes == {"/": 200, "/api/health": 200, "/api/runs": 401}
        and a_release == "TA-V1.3",
    }

    b_codes = {p: http_status(THEME_B + p) for p in ("/", "/healthz", "/api/health")}
    uptime = None
    try:
        uptime = float(json.loads(http_body(THEME_B + "/healthz")).get("uptime_sec"))
    except Exception:  # noqa: BLE001
        pass
    expected = (now - TB_START).total_seconds()
    drift = None if uptime is None else round(uptime - expected, 1)
    out["theme_b"] = {
        "codes": b_codes,
        "uptime_sec": uptime,
        "expected_uptime_sec": round(expected, 1),
        "drift_sec": drift,
        "expected": {"/": 200, "/healthz": 200, "/api/health": 401},
        # sub-second drift is rounding; anything larger means a restart or clock issue
        "ok": b_codes == {"/": 200, "/healthz": 200, "/api/health": 401}
        and drift is not None
        and abs(drift) < 2.0,
    }
    return out


def probe_canon_drift() -> list:
    findings = []
    for rel, marker, correction, token in STALE_CANON_MARKERS:
        p = CP / rel
        if not p.exists():
            findings.append({"file": rel, "status": "MISSING", "marker": marker})
            continue
        text = p.read_text(encoding="utf8", errors="ignore")
        if marker not in text:
            continue
        if token in text:
            # The claim survives only inside a section explicitly labeled superseded.
            # That is correct preservation of history, not drift.
            findings.append({"file": rel, "status": "SUPERSEDED_IN_PLACE",
                             "marker": marker, "supersession_token": token})
        else:
            findings.append({"file": rel, "status": "STALE_CLAIM_PRESENT",
                             "marker": marker, "correction": correction})
    return findings


def probe_registry_mirror() -> dict:
    reg = CP / "01_portfolio/project_registry.yaml"
    mir = CP / "00_SOURCE_VAULT/05_PROJECT_REGISTRY.yaml"
    if not reg.exists() or not mir.exists():
        return {"ok": False, "status": "MISSING", "registry": reg.exists(), "mirror": mir.exists()}
    a, b = sha256_file(reg), sha256_file(mir)
    header_claims_mirror = "byte-identically" in reg.read_text(encoding="utf8", errors="ignore")
    return {
        "registry_sha256": a,
        "mirror_sha256": b,
        "identical": a == b,
        "header_claims_byte_identical": header_claims_mirror,
        "ok": (a == b) or not header_claims_mirror,
    }


def probe_drops() -> dict:
    result = {}
    total = 0
    for proj in PROJECTS:
        for drop in DROPS:
            d = DESKTOP / proj / "_inbox_from_L2" / drop
            key = f"{proj}/{drop}"
            if not d.is_dir():
                result[key] = {"status": "ABSENT"}
                continue
            man = d / "MANIFEST.sha256"
            if not man.exists():
                result[key] = {"status": "NO_MANIFEST"}
                continue
            entries, bad, missing = 0, [], []
            for line in man.read_text(encoding="utf8").splitlines():
                line = line.strip()
                if not line:
                    continue
                digest, _, rel = line.partition("  ")
                entries += 1
                target = d / rel.strip().lstrip("./")
                if not target.exists():
                    missing.append(rel.strip())
                elif sha256_file(target) != digest:
                    bad.append(rel.strip())
            on_disk = [f for f in d.iterdir()
                       if f.is_file() and f.name != "MANIFEST.sha256"
                       and not f.name.startswith("ROUTING_RECEIPT")]
            unlisted = sorted(f.name for f in on_disk
                              if f"./{f.name}" not in man.read_text(encoding="utf8"))
            total += len(on_disk)
            result[key] = {
                "manifest_entries": entries,
                "files_on_disk": len(on_disk),
                "mismatched": bad,
                "missing": missing,
                "unlisted_on_disk": unlisted,
                "ok": not bad and not missing and not unlisted,
            }
    result["total_copies"] = total
    return result


def main() -> int:
    now = datetime.now()
    prod = probe_production(now)
    canon = probe_canon_drift()
    mirror = probe_registry_mirror()
    drops = probe_drops()

    alerts = []
    if not prod["theme_a"]["ok"]:
        alerts.append("theme_a production signature unexpected")
    if not prod["theme_b"]["ok"]:
        alerts.append("theme_b production signature or uptime drift unexpected")
    for f in canon:
        if f.get("status") == "STALE_CLAIM_PRESENT":
            alerts.append(f"canon drift: {f['file']} still asserts a disproven claim")
    if not mirror.get("ok"):
        alerts.append("registry mirror differs from registry while header claims byte-identical")
    for key, val in drops.items():
        if isinstance(val, dict) and val.get("ok") is False:
            alerts.append(f"drop integrity problem: {key}")

    report = {
        "generated_at": now.isoformat(timespec="seconds"),
        "probe": "l2_fleet_health_probe",
        "read_only": True,
        "production": prod,
        "canon_drift": canon,
        "registry_mirror": mirror,
        "protocol_drops": drops,
        "agent_liveness": "NOT PROBEABLE FROM SCRIPT — the tick reads it via list_agents",
        "alerts": alerts,
        "clean": not alerts,
    }

    out = CP / "06_reports/FLEET_HEALTH_LATEST.json"
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf8")

    print(f"probe @ {now:%Y-%m-%d %H:%M:%S}  ->  {out}")
    print(f"  theme A: {prod['theme_a']['codes']} release={prod['theme_a']['release_version']} ok={prod['theme_a']['ok']}")
    tb = prod["theme_b"]
    print(f"  theme B: {tb['codes']} uptime={tb['uptime_sec']} drift={tb['drift_sec']}s ok={tb['ok']}")
    live_drift = [f for f in canon if f.get("status") == "STALE_CLAIM_PRESENT"]
    superseded = [f for f in canon if f.get("status") == "SUPERSEDED_IN_PLACE"]
    print(f"  canon: {len(live_drift)} live drift, {len(superseded)} superseded-in-place (history, not drift)")
    for f in canon:
        note = "" if f.get("status") == "STALE_CLAIM_PRESENT" else "  (labeled history — OK)"
        print(f"    - {f['file']}: {f.get('status')}{note}")
    print(f"  registry mirror identical: {mirror.get('identical')} (header claims: {mirror.get('header_claims_byte_identical')})")
    print(f"  protocol copies verified: {drops.get('total_copies')}")
    for key, val in drops.items():
        if isinstance(val, dict):
            print(f"    - {key}: {val.get('files_on_disk')} files, ok={val.get('ok')}")
    if alerts:
        print("ALERTS:")
        for a in alerts:
            print(f"  ! {a}")
    else:
        print("no alerts")
    return 1 if alerts else 0


if __name__ == "__main__":
    sys.exit(main())
