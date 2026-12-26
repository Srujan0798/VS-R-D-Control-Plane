#!/usr/bin/env python3
"""Read-only artifact inventory and fail-closed selection for Context Assembly output.

Execution 09. Presence of an artifact does not establish freshness, compatibility
or acceptance safety, so nothing in this module infers currency from a filename, a
directory listing or a filesystem timestamp. An artifact is CURRENT only when its
own recorded content proves it: the expected schema, well-formed check metadata,
and explicit lineage whose recorded hashes still match the files on disk.

This module writes nothing. It has no runtime, no watcher and no schedule, and it
is not wired into any producer: Execution 09 did not modify context_assembly.py or
raw_census.py. The selection it offers is opt-in and must be asked for.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path
from typing import Any

BUNDLE_DIR = Path("06_eval") / "context_assembly"
CITATION_DIR = Path("06_eval") / "raw_census"
BUNDLE_SCHEMA = "context-assembly-2"
CITATION_SCHEMA = "raw-oid-citation-sample-2"
BUNDLE_OLDER = frozenset({"context-assembly-1"})
CITATION_OLDER = frozenset({"raw-oid-citation-sample-1"})
CITATION_GLOB = "live_citation_sample*.json"
# Most severe first. A single artifact may collect several findings; the reported
# classification is the most severe one, and every finding is kept in `reasons`.
SEVERITY = {"INVALID": 4, "STALE": 3, "HISTORICAL": 2, "UNKNOWN": 1, "CURRENT": 0}


class SelectionError(ValueError):
    """No candidate may be selected, or the request was ambiguous."""


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _authoritative_states() -> frozenset[str] | None:
    """The closed check-state set, read from the producer rather than mirrored."""
    try:
        from context_assembly import CHECK_STATES
    except Exception:
        return None
    return frozenset(CHECK_STATES)


def _validate_checks(payload: dict[str, Any]) -> list[str]:
    """Return every reason the recorded check metadata may not be trusted."""
    states = _authoritative_states()
    if states is None:
        return ["the authoritative check-state set could not be read, so no check may be trusted"]
    checks = payload.get("checks")
    if not isinstance(checks, list) or not checks:
        return ["this schema requires a non-empty checks list"]
    reasons: list[str] = []
    seen: list[str] = []
    for index, row in enumerate(checks):
        if not isinstance(row, dict):
            reasons.append(f"checks[{index}] is not an object")
            continue
        check_id = row.get("check_id")
        if not isinstance(check_id, str) or not check_id:
            reasons.append(f"checks[{index}] carries no check_id")
            continue
        state = row.get("state")
        if state not in states:
            reasons.append(f"{check_id}: unknown check state {state!r}")
        if not isinstance(row.get("purpose"), str) or not row["purpose"]:
            reasons.append(f"{check_id}: a check must state its purpose")
        if not isinstance(row.get("evidence"), list):
            reasons.append(f"{check_id}: evidence must be a list")
        count = row.get("result_count")
        reached_verdict = state in ("PASS", "FAIL")
        if reached_verdict and (not isinstance(count, int) or isinstance(count, bool)):
            reasons.append(f"{check_id}: a check that reached a verdict needs a result_count")
        if not reached_verdict and count is not None:
            reasons.append(f"{check_id}: a check without a verdict must not report a count")
        if row.get("safe_for_acceptance") is not (state == "PASS"):
            reasons.append(f"{check_id}: safe_for_acceptance disagrees with the state")
        seen.append(state)
    summary = payload.get("check_summary")
    if not isinstance(summary, dict):
        reasons.append("no check_summary is recorded")
    else:
        expected = {
            "total": len(checks),
            "pass": seen.count("PASS"),
            "fail": seen.count("FAIL"),
            "not_run": seen.count("NOT_RUN"),
            "blocked": seen.count("BLOCKED"),
            "unresolved": seen.count("UNRESOLVED"),
        }
        for key, value in expected.items():
            if summary.get(key) != value:
                reasons.append(f"check_summary.{key} disagrees with the checks")
        if summary.get("safe_for_acceptance") is not (all(state == "PASS" for state in seen)):
            reasons.append("check_summary.safe_for_acceptance disagrees with the checks")
    if payload.get("checks_are_not_acceptance") is not True:
        reasons.append("the artifact does not state that its checks are not acceptance")
    return reasons


def inspect_artifact(
    path: Path,
    root: Path,
    *,
    kind: str,
    expected_schema: str | None = None,
) -> dict[str, Any]:
    """Read one artifact and classify it from its own recorded content.

    `kind` is "bundle" or "citation". The filesystem mtime is recorded for the
    reader's information and is never used to decide the classification.
    """
    path = Path(path)
    root = Path(root).resolve()
    try:
        relative = str(path.resolve().relative_to(root))
    except ValueError:
        relative = str(path)
    data = path.read_bytes()
    record: dict[str, Any] = {
        "path": relative,
        "kind": kind,
        "bytes": len(data),
        "sha256": _sha256_bytes(data),
        "readable": False,
        "schema": None,
        "source_bundle_path": None,
        "source_bundle_schema": None,
        "source_bundle_sha256": None,
        "generated_at": None,
        "produced_by": None,
        "recorded_sources": [],
        "has_checks": False,
        "check_states": {},
        "check_summary": None,
        "safe_for_acceptance": None,
        "checks_are_not_acceptance": None,
        "mtime_observed": time.strftime(
            "%Y-%m-%d %H:%M:%S", time.localtime(path.stat().st_mtime)
        ),
        "mtime_is_not_a_freshness_signal": True,
        "classification": "INVALID",
        "reasons": [],
    }
    findings: list[tuple[str, str]] = []

    try:
        payload = json.loads(data.decode("utf-8"))
    except Exception as exc:  # noqa: BLE001 - any decode failure is a finding
        record["reasons"] = [f"INVALID — unreadable json: {exc}"]
        return record
    if not isinstance(payload, dict):
        record["reasons"] = ["INVALID — the artifact is not a json object"]
        return record

    record["readable"] = True
    record["schema"] = payload.get("schema")
    record["source_bundle_path"] = payload.get("source_bundle_path")
    record["source_bundle_schema"] = payload.get("source_bundle_schema")
    record["source_bundle_sha256"] = payload.get("source_bundle_sha256")
    record["generated_at"] = payload.get("generated_at")
    record["produced_by"] = payload.get("produced_by")
    rows = payload.get("source_integrity")
    if isinstance(rows, list):
        record["recorded_sources"] = [
            {
                "path": row.get("path"),
                "status": row.get("status"),
                "sha256": row.get("sha256"),
            }
            for row in rows
            if isinstance(row, dict)
        ]
    checks = payload.get("checks")
    if isinstance(checks, list):
        record["has_checks"] = True
        record["check_states"] = {
            row.get("check_id"): row.get("state")
            for row in checks
            if isinstance(row, dict)
        }
    summary = payload.get("check_summary")
    if isinstance(summary, dict):
        record["check_summary"] = dict(summary)
        record["safe_for_acceptance"] = summary.get("safe_for_acceptance")
    record["checks_are_not_acceptance"] = payload.get("checks_are_not_acceptance")

    if kind == "bundle":
        expected = expected_schema or BUNDLE_SCHEMA
        older = BUNDLE_OLDER
    elif kind == "citation":
        expected = expected_schema or CITATION_SCHEMA
        older = CITATION_OLDER
    else:
        record["reasons"] = [f"INVALID — unknown artifact kind {kind!r}"]
        return record

    schema = record["schema"]
    if not isinstance(schema, str) or not schema:
        findings.append(("INVALID", "no schema is recorded"))
    elif schema != expected:
        if schema in older:
            findings.append((
                "HISTORICAL",
                f"recorded schema {schema} is an older version than the expected {expected}",
            ))
        else:
            findings.append((
                "UNKNOWN",
                f"recorded schema {schema} is not a recognised version of this artifact family",
            ))
    else:
        for reason in _validate_checks(payload):
            findings.append(("INVALID", reason))

    if kind == "bundle":
        sources = record["recorded_sources"]
        if not sources:
            findings.append(("UNKNOWN", "no source lineage is recorded"))
        else:
            verified = 0
            for row in sources:
                source_path = row.get("path")
                recorded = row.get("sha256")
                if not isinstance(recorded, str) or not recorded:
                    continue
                verified += 1
                target = root / source_path if isinstance(source_path, str) else None
                if target is None or not target.is_file():
                    findings.append((
                        "STALE",
                        f"recorded source {source_path} is no longer present",
                    ))
                    continue
                live = _sha256_bytes(target.read_bytes())
                if live != recorded:
                    findings.append((
                        "STALE",
                        f"recorded hash for {source_path} no longer matches disk",
                    ))
            if verified == 0:
                findings.append(("UNKNOWN", "no recorded source hash is available to verify"))
    else:
        bundle_path = record["source_bundle_path"]
        bundle_sha = record["source_bundle_sha256"]
        if not isinstance(bundle_path, str) or not isinstance(bundle_sha, str):
            findings.append(("UNKNOWN", "no source bundle lineage is recorded"))
        else:
            target = root / bundle_path
            if not target.is_file():
                findings.append(("STALE", f"recorded source bundle {bundle_path} is absent"))
            else:
                live = _sha256_bytes(target.read_bytes())
                if live != bundle_sha:
                    findings.append((
                        "STALE",
                        f"recorded hash for the source bundle {bundle_path} no longer matches disk",
                    ))
                else:
                    parent = inspect_artifact(target, root, kind="bundle")
                    if parent["classification"] != "CURRENT":
                        findings.append((
                            "STALE",
                            f"its source bundle is {parent['classification']}: "
                            f"{parent['reasons'][0] if parent['reasons'] else 'no reason recorded'}",
                        ))
            recorded_bundle_schema = record["source_bundle_schema"]
            if isinstance(recorded_bundle_schema, str) and recorded_bundle_schema:
                if recorded_bundle_schema != BUNDLE_SCHEMA:
                    if recorded_bundle_schema in BUNDLE_OLDER:
                        findings.append((
                            "HISTORICAL",
                            f"it was built from a {recorded_bundle_schema} bundle",
                        ))
                    else:
                        findings.append((
                            "UNKNOWN",
                            f"recorded source bundle schema {recorded_bundle_schema} is not recognised",
                        ))

    if not findings:
        record["classification"] = "CURRENT"
        record["reasons"] = []
        return record
    worst = max(findings, key=lambda item: SEVERITY[item[0]])[0]
    record["classification"] = worst
    record["reasons"] = [f"{cls} — {text}" for cls, text in findings]
    return record


def inventory(root: Path) -> list[dict[str, Any]]:
    """Every Context Assembly bundle and citation artifact under `root`."""
    root = Path(root).resolve()
    records: list[dict[str, Any]] = []
    for path in sorted((root / BUNDLE_DIR).glob("*.json")):
        records.append(inspect_artifact(path, root, kind="bundle"))
    for path in sorted((root / CITATION_DIR).glob(CITATION_GLOB)):
        records.append(inspect_artifact(path, root, kind="citation"))
    return records


def select_current(
    records: list[dict[str, Any]],
    *,
    kind: str,
    policy: dict[str, str] | None = None,
    require_acceptance_safe: bool = False,
) -> dict[str, Any]:
    """Return the one artifact that may be treated as current, or refuse.

    Only artifacts already classified CURRENT are eligible, so a policy can never
    promote a historical, stale, unknown or invalid artifact. With more than one
    eligible artifact and no explicit policy, the call refuses as ambiguous: no
    filename order, listing order or timestamp is used to break the tie.
    """
    if kind not in ("bundle", "citation"):
        raise SelectionError(f"unknown artifact kind {kind!r}")
    eligible = [
        row for row in records
        if row["kind"] == kind and row["classification"] == "CURRENT"
    ]
    if not eligible:
        rejected = "; ".join(
            f"{row['path']} is {row['classification']}"
            for row in records
            if row["kind"] == kind
        )
        raise SelectionError(f"no current {kind} artifact exists ({rejected or 'none found'})")
    if policy is not None:
        if set(policy) not in ({"expected_sha256"}, {"expected_path"}):
            raise SelectionError(
                "a policy must declare exactly one of expected_sha256 or expected_path"
            )
        if "expected_sha256" in policy:
            eligible = [row for row in eligible if row["sha256"] == policy["expected_sha256"]]
        else:
            eligible = [row for row in eligible if row["path"] == policy["expected_path"]]
        if len(eligible) != 1:
            raise SelectionError(
                f"the declared policy matched {len(eligible)} current {kind} artifacts, not one"
            )
    elif len(eligible) > 1:
        names = ", ".join(row["path"] for row in eligible)
        raise SelectionError(
            f"ambiguous: {len(eligible)} current {kind} artifacts ({names}); "
            "declare an explicit policy"
        )
    chosen = eligible[0]
    if require_acceptance_safe and chosen["safe_for_acceptance"] is not True:
        raise SelectionError(
            f"{chosen['path']} is not safe for acceptance "
            f"(recorded safe_for_acceptance={chosen['safe_for_acceptance']!r})"
        )
    return {
        "selected_path": chosen["path"],
        "kind": kind,
        "schema": chosen["schema"],
        "sha256": chosen["sha256"],
        "check_states": chosen["check_states"],
        "safe_for_acceptance": chosen["safe_for_acceptance"],
        "checks_are_not_acceptance": True,
        "acceptance_granted": False,
        "policy_applied": policy,
        "freshness_source": "recorded content and lineage only; no filename, listing or timestamp was used",
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read-only Context Assembly artifact inventory and fail-closed selection"
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--select", choices=("bundle", "citation"), default=None)
    parser.add_argument("--expect-sha256", default=None)
    parser.add_argument("--expect-path", default=None)
    parser.add_argument("--require-acceptance-safe", action="store_true")
    args = parser.parse_args()
    records = inventory(args.root)
    if args.select is None:
        print(json.dumps({"artifacts": records}, indent=2, sort_keys=True))
        return 0
    if args.expect_sha256 and args.expect_path:
        print("refusing: declare only one policy key", file=sys.stderr)
        return 1
    policy = None
    if args.expect_sha256:
        policy = {"expected_sha256": args.expect_sha256}
    elif args.expect_path:
        policy = {"expected_path": args.expect_path}
    try:
        result = select_current(
            records,
            kind=args.select,
            policy=policy,
            require_acceptance_safe=args.require_acceptance_safe,
        )
    except SelectionError as exc:
        print(json.dumps({"selected": None, "refusal": str(exc)}, indent=2, sort_keys=True))
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
