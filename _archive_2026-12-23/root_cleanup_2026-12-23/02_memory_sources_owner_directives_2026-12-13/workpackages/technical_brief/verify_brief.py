#!/usr/bin/env python3
"""Verify the P05-B4 technical brief against disk.

Checks, in order:
  1. every source hash in the evidence register matches the file on disk;
  2. every claim carries an allowed label and is unique;
  3. no forbidden content (client identity, currency, withdrawn figures,
     over-claiming phrases) appears in the brief's markdown;
  4. the implementation-status claims in the appendix still match disk state
     (v1 results, frozen v2 case count, ungraded v2 eval, module test counts,
     the open UI collection defect).

Read-only: writes nothing. Exits 0 only if every check passes.

Usage:
    python3 07_proposal/workpackages/technical_brief/verify_brief.py
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
REGISTER = HERE / "03_EVIDENCE_REGISTER.json"

MD_FILES = ["README.md", "00_OWNER_NARRATIVE.md", "01_TECHNICAL_PROPOSAL.md",
            "02_ARCHITECTURE_APPENDIX.md", "03_EVIDENCE_REGISTER.md", "RETURN.md"]

# Hard bans: no surrounding context makes these acceptable in this brief.
HARD_BANS = [
    "Zee", "ZEE", "Sony", "SonyLIV",
    "$", "\u20b9", "USD", "INR", "crore", "lakh", "Cr.",
    "90%", "87%", "59%", "40.5", "50.5",
]

# Soft bans: acceptable only when negated nearby ("does not claim ..."),
# because the brief records what it refuses to claim.
SOFT_BANS = [
    "requires a POC",
    "production ready",
    "production-ready",
    "client approved",
    "client-approved",
    "client accepted",
]

NEGATIONS = ("not", "no", "never", "cannot", "does not", "is not", "nor")

results: list[tuple[bool, str]] = []
warnings: list[str] = []


def check(ok: bool, message: str) -> None:
    results.append((ok, message))


def warn(message: str) -> None:
    warnings.append(message)


def sha256(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 16), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)


# ---------------------------------------------------------------- 1. hashes
def check_sources(data: dict) -> None:
    for src in data["sources"]:
        path = ROOT / src["path"]
        if not path.exists():
            check(False, f"source missing: {src['id']} {src['path']}")
            continue
        actual = sha256(path)
        volatility = src.get("volatility", "frozen")
        if actual == src["sha256"]:
            check(True, f"source hash {src['id']} ({volatility}): ok")
        elif volatility == "live":
            warn(f"live source drifted: {src['id']} recorded {src['sha256'][:12]}… "
                 f"now {actual[:12]}… — re-read before citing")
        else:
            check(False, f"source hash {src['id']} ({volatility}): MISMATCH "
                         f"(recorded {src['sha256'][:12]}… now {actual[:12]}…)")


# ---------------------------------------------------------------- 2. labels
def check_labels(data: dict) -> None:
    allowed = set(data["label_vocabulary"])
    seen = set()
    for claim in data["claims"]:
        cid = claim["claim_id"]
        check(cid not in seen, f"claim id unique: {cid}")
        seen.add(cid)
        check(claim["label"] in allowed, f"label allowed: {cid} -> {claim['label']}")
        check(bool(claim["locators"]), f"locators present: {cid}")
        check(bool(claim["used_in"]), f"usage recorded: {cid}")
    check(len(seen) == len(data["claims"]), "no duplicate claim ids")


# ---------------------------------------------------------------- 3. content
def check_content() -> None:
    for name in MD_FILES:
        path = HERE / name
        if not path.exists():
            check(False, f"missing brief file: {name}")
            continue
        text = path.read_text(encoding="utf-8")

        for token in HARD_BANS:
            check(token not in text, f"no forbidden token {token!r} in {name}")

        lowered = text.lower()
        for phrase in SOFT_BANS:
            ok = True
            start = 0
            while True:
                idx = lowered.find(phrase, start)
                if idx < 0:
                    break
                window = lowered[max(0, idx - 60):idx]
                if not any(neg in window for neg in NEGATIONS):
                    ok = False
                    break
                start = idx + 1
            check(ok, f"over-claim phrase {phrase!r} only negated in {name}")

        # Every file must declare its label discipline or point to it.
        if name.startswith(("00_", "01_", "02_")):
            check("PROPOSAL_ONLY" in text or "PROPOSAL" in text,
                  f"labelling discipline referenced in {name}")


# ------------------------------------------------- 4. implementation status
def check_implementation() -> None:
    results_json = ROOT / "06_eval" / "RESULTS.json"
    if results_json.exists():
        data = json.loads(results_json.read_text(encoding="utf-8"))
        passed = data.get("passed_cases")
        total = data.get("total_cases")
        mean = data.get("mean_latency_ms")
        check(passed == 10 and total == 10,
              f"v1 baseline 10/10 holds (found {passed}/{total})")
        check(mean == 0.389, f"v1 mean latency 0.389 ms holds (found {mean})")
    else:
        check(False, "sealed v1 RESULTS.json present")

    frozen = ROOT / "06_eval" / "v2" / "frozen_eval_v2.json"
    if frozen.exists():
        cases = json.loads(frozen.read_text(encoding="utf-8")).get("cases", [])
        check(len(cases) == 17, f"v2 frozen case count 17 holds (found {len(cases)})")
    else:
        check(False, "frozen v2 eval present")

    candidates = ROOT / "06_eval" / "v2" / "candidate_outputs"
    results_v2 = ROOT / "06_eval" / "v2" / "RESULTS_V2.json"
    ungraded = not candidates.exists() and not results_v2.exists()
    check(ungraded,
          "v2 eval still ungraded (brief claims no v2 pass rate)"
          + ("" if ungraded else " -- STALE: v2 outputs now exist, update appendix §12"))

    # Show Memory module test count asserted in the brief.
    proc = run([sys.executable, "-m", "pytest", "05_prototype/v2/show_memory", "-q"])
    out = proc.stdout + proc.stderr
    match = re.search(r"(\d+) passed", out)
    count = int(match.group(1)) if match else -1
    check(count == 33, f"show_memory tests: 33 hold (found {count})")

    # UI suite status asserted in the brief (item 8 = RUN, 17 passed, history noted).
    ui_all = run([sys.executable, "-m", "pytest", "05_prototype/v2/ui", "-q"])
    ui_all_out = ui_all.stdout + ui_all.stderr
    passed_match = re.search(r"(\d+) passed", ui_all_out)
    ui_passed = int(passed_match.group(1)) if passed_match else -1
    check(ui_all.returncode == 0 and ui_passed == 17,
          f"UI suite: 17 passed holds (found {ui_passed}, rc={ui_all.returncode})"
          + ("" if ui_all.returncode == 0 and ui_passed == 17
             else " -- STALE: UI suite state changed, update appendix §12 and RETURN.md"))


def main() -> int:
    data = json.loads(REGISTER.read_text(encoding="utf-8"))

    print("=== P05-B4 TECHNICAL BRIEF VERIFICATION ===")
    check_sources(data)
    check_labels(data)
    check_content()
    check_implementation()

    failed = 0
    for ok, message in results:
        status = "PASS" if ok else "FAIL"
        if not ok:
            failed += 1
        print(f"[{status}] {message}")

    for message in warnings:
        print(f"[WARN] {message}")

    print()
    print(f"checks: {len(results)} run, {len(results) - failed} passed, {failed} failed, "
          f"{len(warnings)} warnings")
    print("VERIFICATION: " + ("PASS" if failed == 0 else "FAIL"))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
