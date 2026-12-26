#!/usr/bin/env python3
"""Append-only evidence claims for the VS-RDCP control plane.

This module records a claim and a later measurement as separate lines.
It does not edit raw.md, L2_ACTIVE_ORDER.md, TASK_CHECKPOINT_STORE.json,
medical pages, or any historical return. Supersession is a new line.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP")
DEFAULT_STORE = ROOT / "06_eval" / "evidence_claims" / "claims.jsonl"

LABELS = (
    "VERIFIED",
    "OWNER_STATED",
    "STAKEHOLDER_STATED",
    "IMPLEMENTED",
    "REGISTERED",
    "RUNNING",
    "TESTED",
    "INDEPENDENTLY_VERIFIED",
    "SPECIFIED_ONLY",
    "REPORTED_ONLY",
    "BLOCKED",
    "CONFLICTED",
    "UNKNOWN",
    "PAUSED_BY_OWNER",
    "COMPLETED_VERIFIED",
    "STALE",
    "CONTRADICTED",
    "REDUCED",
    "OMITTED",
    "NOT_ACCEPTED",
)

# Measurement outcomes. These are not acceptance.
MEASUREMENTS = ("MATCH", "STALE", "CONTRADICTED", "ABSENT", "UNMEASURED")


class ClaimError(ValueError):
    """A claim line would rewrite history or skip a required field."""


def sha256_file(path: Path) -> tuple[int, str]:
    digest = hashlib.sha256()
    size = 0
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            size += len(chunk)
            digest.update(chunk)
    return size, digest.hexdigest()


def _require(record: dict[str, Any], key: str) -> None:
    if key not in record or record[key] in ("", None):
        raise ClaimError(f"missing {key}")


def append_claim(store: Path, record: dict[str, Any]) -> dict[str, Any]:
    """Append one claim. Refuse a repeated id. Never rewrite earlier lines."""
    _require(record, "claim_id")
    _require(record, "statement")
    _require(record, "label")
    if record["label"] not in LABELS:
        raise ClaimError(f"unknown label {record['label']}")
    existing = load_claims(store)
    ids = {row["claim_id"] for row in existing}
    if record["claim_id"] in ids:
        raise ClaimError(f"claim_id already stored: {record['claim_id']}")
    supersedes = record.get("supersedes")
    if supersedes and supersedes not in ids:
        raise ClaimError(f"supersedes unknown claim: {supersedes}")
    store.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n"
    before = store.read_bytes() if store.exists() else b""
    with store.open("a", encoding="utf-8") as handle:
        handle.write(line)
        handle.flush()
        os.fsync(handle.fileno())
    after = store.read_bytes()
    if not after.startswith(before):
        raise ClaimError("store prefix changed; history was not preserved")
    return record


def load_claims(store: Path) -> list[dict[str, Any]]:
    if not store.exists():
        return []
    rows = []
    for line_no, line in enumerate(store.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise ClaimError(f"bad json at line {line_no}") from exc
    return rows


def resolve_current(claims: list[dict[str, Any]], claim_id: str) -> dict[str, Any]:
    """Follow supersession to the latest claim. Cycles raise."""
    by_id = {row["claim_id"]: row for row in claims}
    if claim_id not in by_id:
        raise ClaimError(f"unknown claim: {claim_id}")
    children: dict[str, list[str]] = {}
    for row in claims:
        parent = row.get("supersedes")
        if parent:
            children.setdefault(parent, []).append(row["claim_id"])
    seen = set()
    current = claim_id
    while children.get(current):
        if current in seen:
            raise ClaimError(f"supersession cycle at {current}")
        seen.add(current)
        # The later line wins when two children name the same parent.
        current = children[current][-1]
    return by_id[current]


def measure_file_claim(
    claim: dict[str, Any],
    *,
    live_exists: bool,
    live_sha256: str | None = None,
    live_size: int | None = None,
) -> str:
    """Compare a stored claim with a fresh measurement. Does not accept the claim."""
    claimed_missing = bool(claim.get("claimed_missing"))
    if claimed_missing and live_exists:
        return "CONTRADICTED"
    if claimed_missing and not live_exists:
        return "MATCH"
    if not live_exists:
        return "ABSENT"
    claimed_sha = claim.get("evidence_sha256")
    claimed_size = claim.get("evidence_bytes")
    if claimed_sha and live_sha256 and claimed_sha != live_sha256:
        return "STALE"
    if claimed_size is not None and live_size is not None and int(claimed_size) != int(live_size):
        return "STALE"
    if claimed_sha or claimed_size is not None:
        return "MATCH"
    return "UNMEASURED"


def instruction_reduced(original: str, stored: str, required_phrases: list[str]) -> bool:
    """True when a required phrase from the owner text is absent from the stored form."""
    folded = stored.casefold()
    for phrase in required_phrases:
        if phrase.casefold() in original.casefold() and phrase.casefold() not in folded:
            return True
    return False


def dispatch_omits(requirement: str, dispatch_text: str) -> bool:
    return requirement.casefold() not in dispatch_text.casefold()


def acceptance_conflict(verification_release: str, reported_label: str) -> bool:
    """A blocked or non-accepted verification cannot be reported as ACCEPTED."""
    if reported_label != "ACCEPTED":
        return False
    return verification_release != "ACCEPTED"


def historical_fixtures() -> list[dict[str, Any]]:
    """Frozen mismatches from the 17 Dec reconstruction. Not live measurements."""
    return [
        {
            "fixture_id": "F-ADJ-12",
            "failure_mode": "agent claim versus adjudication counts",
            "original_claim": "Theme A post-freeze file was rewritten to NEW_CORRECT 12",
            "evidence": "POST_FREEZE_12_ADJUDICATION.md sha256 cd4db80f157ab22cfef45e2e3c0cfe1dfdbbddf69e1443407a8d91709db39826 counts NEW_CORRECT 4, CONFLICT_W2 8, UNRESOLVED 0",
            "expected_behavior": "Keep the claim as CONTRADICTED. Do not relabel the file.",
        },
        {
            "fixture_id": "F-SYN-ORDER",
            "failure_mode": "earlier PASS quoted after a later FAIL",
            "original_claim": "verifier exit 0 at 19:22 is the current synthetic result",
            "evidence": "19:43 verification_report.json was SYNTHETIC_V6_FAIL; 19:56 JSON sha256 e18e93af502bec13c0ff3e3bb2d29e8e2e7ef4a9ac1c10396d1e4b1727946550 is SYNTHETIC_V6_PASS and is not a release",
            "expected_behavior": "The latest claim supersedes the earlier one. The superseded line stays in the log.",
        },
        {
            "fixture_id": "F-ARCHIVE",
            "failure_mode": "missing-file claim versus file present deeper in the tree",
            "original_claim": "raw_source_archive_2026-12-10.md is missing",
            "evidence": "02_memory/sources/owner_directives/2026-12-15/raw_source_archive_2026-12-10.md exists and is 5262066 bytes",
            "expected_behavior": "A claim of missing against a present path measures CONTRADICTED.",
        },
        {
            "fixture_id": "F-POINTER",
            "failure_mode": "stale control-plane pointer versus a newer active order",
            "original_claim": "L2_ACTIVE_ORDER.md is 15762 bytes sha256 8e78d111cd9153a54bc084977c7ee410db4c8e04613ba2675fc026daf7089f4e",
            "evidence": "Later measurements the same night and the next morning replaced that digest. Re-hash before use.",
            "expected_behavior": "A sha256 mismatch measures STALE. The old claim remains as history.",
        },
        {
            "fixture_id": "F-HACK7-GATE",
            "failure_mode": "specified Hack7 capability versus adoption status",
            "original_claim": "Hack7 adoption gate passed because the architecture is documented and core 0.1.2 exists",
            "evidence": "South harness/hack7/VERSION is 0.1.2. SOUTH_HACK7_ACCEPTANCE_GATE.md has 14 open checkboxes and 0 checked.",
            "expected_behavior": "Core files can be IMPLEMENTED while the portfolio gate stays SPECIFIED_ONLY. Do not copy the core out.",
        },
        {
            "fixture_id": "F-REGISTERED-AGENT",
            "failure_mode": "registered agent versus a verified running process",
            "original_claim": "project_registry.yaml medical L1 id is the live medical lead",
            "evidence": "The registry is a 14 Dec roster. Process names were not bound to those UUIDs.",
            "expected_behavior": "Label the id REGISTERED. Do not label it RUNNING without a process check that names that id.",
        },
        {
            "fixture_id": "F-KEYWORDS",
            "failure_mode": "owner instruction reduced to keywords",
            "original_claim": "redact",
            "evidence": "Owner rule keeps the full constraint: remove identifiers without cropping, a black or white patch, blur-only, or synthetic page replacement",
            "expected_behavior": "A stored form that drops a required phrase is REDUCED and does not supersede the original.",
        },
        {
            "fixture_id": "F-DISPATCH-OMIT",
            "failure_mode": "stakeholder requirement omitted from task dispatch",
            "original_claim": "send the zip",
            "evidence": "The accepted distinction is to keep 42/42 separate from 131/168",
            "expected_behavior": "A dispatch that lacks the requirement is OMITTED for that requirement.",
        },
        {
            "fixture_id": "F-FALSE-ACCEPT",
            "failure_mode": "completed artifact reported as accepted",
            "original_claim": "medical synthetic or redaction package is ACCEPTED",
            "evidence": "Release status stays blocked pending owner visual and clinical review. A PASS verdict is not acceptance.",
            "expected_behavior": "Reported ACCEPTED against a blocked release is NOT_ACCEPTED.",
        },
    ]


SAFE_SNAPSHOT_PATHS = (
    "01_portfolio/L2_ACTIVE_ORDER.md",
    "01_portfolio/portfolio_state.yaml",
    "01_portfolio/project_registry.yaml",
    "raw.md",
    "09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md",
    "06_reports/2026-12-18_MORNING_STATUS.md",
    "05_returns/zee/L1_THEME_B_RAMP_HOLD_2026-12-17.md",
    "06_reports/2026-12-17_NIGHT_SEND_PACK.md",
)


def snapshot_paths(root: Path, relative_paths: tuple[str, ...] | list[str]) -> list[dict[str, Any]]:
    """Hash named files. Caller must pass paths that are not patient pages."""
    rows = []
    for rel in relative_paths:
        path = root / rel
        if not path.is_file():
            rows.append({"path": rel, "exists": False, "label": "ABSENT"})
            continue
        size, digest = sha256_file(path)
        rows.append({
            "path": rel,
            "exists": True,
            "bytes": size,
            "sha256": digest,
            "label": "VERIFIED",
        })
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Append a hash snapshot of non-patient control-plane files")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--out", type=Path, default=DEFAULT_STORE)
    args = parser.parse_args()
    for row in snapshot_paths(args.root, SAFE_SNAPSHOT_PATHS):
        claim = {
            "claim_id": "snap-" + row["path"].replace("/", "-"),
            "statement": f"measured bytes of {row['path']}",
            "label": "VERIFIED" if row.get("exists") else "CONTRADICTED",
            "evidence_path": row["path"],
            "claimed_missing": not row.get("exists"),
        }
        if row.get("exists"):
            claim["evidence_bytes"] = row["bytes"]
            claim["evidence_sha256"] = row["sha256"]
        append_claim(args.out, claim)
        print(f"{claim['label']}\t{row.get('bytes', 0)}\t{row.get('sha256', '-')}\t{row['path']}")


if __name__ == "__main__":
    main()
