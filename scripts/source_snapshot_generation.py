#!/usr/bin/env python3
"""Source-snapshot check around the standard bundle and citation commands.

Execution 14. This module does not assemble a bundle and does not build a
citation. It takes the eight-row source snapshot that build_live_request
records, calls context_assembly.main and then raw_census.main, and compares
the snapshot again after each command. A pair is designated only when every
snapshot matches, the citation names that bundle's path, schema, and SHA-256,
and the existing selector classifies both files CURRENT.

A matching snapshot is not a reproducible build. Producer stamps stay on the
artifacts the standard commands write. This module does not read mtime or a
filename as freshness, and it does not grant acceptance.

Callers: scripts/test_execution_14.py imports these functions. The live pair
is produced by this file's main(). No earlier producer implements this check.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable

from artifact_inventory import (
    BUNDLE_SCHEMA,
    CITATION_SCHEMA,
    SelectionError,
    inspect_artifact,
    inventory,
    select_current,
)
from context_assembly import CONCERNS_PATH, SOURCE_ORDER_PATH, resolve_source_path

# The same ordered paths build_live_request passes to resolve_source_path.
# Present paths do not consult the source-vault index. Absent paths do.
LINEAGE_RELATIVE_PATHS = (
    str(SOURCE_ORDER_PATH),
    str(CONCERNS_PATH),
    "01_portfolio/OWNER_INSTRUCTION_REGISTER.md",
    "raw.md",
    "scripts/execution_gate.py",
    "09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md",
    "01_portfolio/portfolio_state.yaml",
    "06_reports/2026-12-18_NIGHT_SEND_PACK.md",
)
HASHED_STATUSES = frozenset({"PRESENT", "RELOCATED"})
UNHASHED_STATUSES = frozenset({"BLOCKED", "EXPECTED_ABSENT"})
KNOWN_STATUSES = HASHED_STATUSES | UNHASHED_STATUSES
PROTECTED_OUTPUTS = frozenset({
    "06_eval/context_assembly/live_sample.json",
    "06_eval/context_assembly/live_request_e06.json",
    "06_eval/context_assembly/live_request_e07.json",
    "06_eval/context_assembly/live_request_e10.json",
    "06_eval/context_assembly/live_request_e13.json",
    "06_eval/context_assembly/e12/live_request_e12.json",
    "06_eval/raw_census/live_citation_sample.json",
    "06_eval/raw_census/live_citation_sample_e04.json",
    "06_eval/raw_census/live_citation_sample_e05.json",
    "06_eval/raw_census/live_citation_sample_e05_r2.json",
    "06_eval/raw_census/live_citation_sample_e06.json",
    "06_eval/raw_census/live_citation_sample_e07.json",
    "06_eval/raw_census/live_citation_sample_e08.json",
    "06_eval/raw_census/live_citation_sample_e10.json",
    "06_eval/raw_census/live_citation_sample_e13.json",
    "06_eval/raw_census/e12_citation_sample.json",
    "06_eval/raw_census/e13_census.json",
    "06_eval/raw_census/e13_lookups.json",
})
REFUSAL_DIR = Path("06_eval") / "drift_refusals"


class SnapshotError(RuntimeError):
    """The request itself is illegal. No producer command is started."""


def capture_source_snapshot(root: Path) -> list[dict[str, Any]]:
    """Compact lineage rows, in producer order. Hash is null when unhashed."""
    root = Path(root).resolve()
    rows: list[dict[str, Any]] = []
    for relative in LINEAGE_RELATIVE_PATHS:
        resolved = resolve_source_path(root, relative)
        rows.append({
            "path": resolved["path"],
            "status": resolved["status"],
            "sha256": resolved["sha256"],
        })
    return rows


def lineage_defect(rows: object) -> str | None:
    """missing, malformed, or unknown. A well-formed row list returns None.

    Staleness is a comparison against a later snapshot, not a shape error.
    """
    if rows is None or rows == []:
        return "missing"
    if not isinstance(rows, list):
        return "malformed"
    for row in rows:
        if not isinstance(row, dict):
            return "malformed"
        path = row.get("path")
        status = row.get("status")
        digest = row.get("sha256")
        if not isinstance(path, str) or not path or len(path) > 300:
            return "malformed"
        if not isinstance(status, str) or not status:
            return "malformed"
        if status not in KNOWN_STATUSES:
            return "unknown"
        if status in HASHED_STATUSES:
            if not isinstance(digest, str) or len(digest) != 64 or any(
                character not in "0123456789abcdef" for character in digest
            ):
                return "malformed"
        elif digest is not None:
            return "malformed"
    return None


def lineage_comparison(recorded: object, fresh: object) -> str | None:
    """None when the two snapshots are the same well-formed lineage."""
    defect = lineage_defect(recorded)
    if defect:
        return defect
    fresh_defect = lineage_defect(fresh)
    if fresh_defect:
        return fresh_defect
    if recorded != fresh:
        return "stale"
    return None


def _relative(path: Path, root: Path) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _guard_destination(path: Path, root: Path) -> Path:
    destination = Path(path).resolve()
    root = Path(root).resolve()
    try:
        relative = destination.relative_to(root).as_posix()
    except ValueError as exc:
        raise SnapshotError("refusing to write outside the requested root") from exc
    if relative in PROTECTED_OUTPUTS:
        raise SnapshotError("refusing to write over a protected artifact")
    return destination


def default_bundle_invoker(root: Path, bundle_out: Path) -> int:
    """context_assembly.py --root --out. The standard bundle command."""
    script = Path(__file__).resolve().parent / "context_assembly.py"
    completed = subprocess.run(
        [sys.executable, str(script), "--root", str(root), "--out", str(bundle_out)],
        cwd=str(script.parent),
        capture_output=True,
        text=True,
    )
    return completed.returncode


def default_citation_invoker(
    root: Path,
    bundle_out: Path,
    census_out: Path,
    lookups_out: Path,
    citation_out: Path,
) -> int:
    """raw_census.py with the bundle file this run just wrote."""
    script = Path(__file__).resolve().parent / "raw_census.py"
    completed = subprocess.run(
        [
            sys.executable,
            str(script),
            "--root",
            str(root),
            "--bundle-in",
            str(bundle_out),
            "--census-out",
            str(census_out),
            "--lookups-out",
            str(lookups_out),
            "--citation-out",
            str(citation_out),
        ],
        cwd=str(script.parent),
        capture_output=True,
        text=True,
    )
    return completed.returncode


def citation_binding(root: Path, citation_path: Path, bundle_path: Path) -> dict[str, Any]:
    """True only when the citation names this bundle path, schema, and hash."""
    root = Path(root).resolve()
    bundle_path = Path(bundle_path).resolve()
    citation_path = Path(citation_path).resolve()
    relative = _relative(bundle_path, root)
    digest = _sha256_file(bundle_path)
    try:
        payload = json.loads(citation_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        return {"binds": False, "reason": "malformed"}
    if not isinstance(payload, dict):
        return {"binds": False, "reason": "malformed"}
    expected = {"path": relative, "schema": BUNDLE_SCHEMA, "sha256": digest}
    binds = (
        payload.get("source_bundle_path") == relative
        and payload.get("source_bundle_schema") == BUNDLE_SCHEMA
        and payload.get("source_bundle_sha256") == digest
        and payload.get("schema") == CITATION_SCHEMA
        and payload.get("input_lineage") == [expected]
    )
    return {
        "binds": binds,
        "reason": None if binds else "binding",
        "source_bundle_path": payload.get("source_bundle_path")
        if isinstance(payload.get("source_bundle_path"), str)
        else None,
        "source_bundle_schema": payload.get("source_bundle_schema")
        if isinstance(payload.get("source_bundle_schema"), str)
        else None,
        "source_bundle_sha256": payload.get("source_bundle_sha256")
        if isinstance(payload.get("source_bundle_sha256"), str)
        else None,
    }


def _load_lineage(path: Path) -> object:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        return None
    if not isinstance(payload, dict):
        return None
    return payload.get("input_lineage")


def _quarantine_if_current(path: Path, root: Path, *, kind: str) -> dict[str, Any] | None:
    """Move a CURRENT file this run wrote out of the inventory globs.

    A source change before the producer hashed the file can leave a recorded
    hash that matches the new bytes. The selector would call that CURRENT.
    The snapshot did not hold, so the file is kept and is not left where the
    selector looks. STALE, HISTORICAL, UNKNOWN, and INVALID files stay put.
    """
    record = inspect_artifact(path, root, kind=kind)
    if record["classification"] != "CURRENT":
        return None
    source = _relative(path, root)
    digest = _sha256_file(path)
    size = path.stat().st_size
    destination_dir = (root / REFUSAL_DIR).resolve()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / path.name
    if destination.exists():
        raise SnapshotError("refusing to overwrite a prior drift refusal")
    path.replace(destination)
    return {
        "from": source,
        "to": _relative(destination, root),
        "bytes": size,
        "sha256": digest,
        "prior_classification": "CURRENT",
    }


def _created_relative(path: Path, root: Path) -> str:
    try:
        return _relative(path, root)
    except ValueError:
        return str(path)


def run_drift_safe_generation(
    root: Path,
    *,
    bundle_out: Path,
    census_out: Path,
    lookups_out: Path,
    citation_out: Path,
    bundle_invoker: Callable[[Path, Path], int] | None = None,
    citation_invoker: Callable[[Path, Path, Path, Path, Path], int] | None = None,
    before_bundle: Callable[[], None] | None = None,
    after_bundle: Callable[[], None] | None = None,
    after_citation: Callable[[], None] | None = None,
) -> dict[str, Any]:
    """Run the two standard commands between source snapshots.

    `before_bundle` runs after the first snapshot and before the bundle
    command returns. Tests use it to change a fixture source. It does not
    interleave a write into the producer's own read of a live file.
    `after_bundle` runs only after the post-bundle snapshot still matches.
    `after_citation` runs after the citation command returns and before the
    last snapshot. Existing destination bytes are left untouched.
    """
    root = Path(root).resolve()
    bundle_out = _guard_destination(bundle_out, root)
    census_out = _guard_destination(census_out, root)
    lookups_out = _guard_destination(lookups_out, root)
    citation_out = _guard_destination(citation_out, root)
    destinations = (bundle_out, census_out, lookups_out, citation_out)
    if len({path.as_posix() for path in destinations}) != len(destinations):
        raise SnapshotError("refusing to write one output path twice")
    bundle_invoker = bundle_invoker or default_bundle_invoker
    citation_invoker = citation_invoker or default_citation_invoker

    result: dict[str, Any] = {
        "traceability_is_not_reproducibility": True,
        "snapshot_before": None,
        "snapshot_after_bundle": None,
        "snapshot_before_citation": None,
        "snapshot_after_citation": None,
        "snapshot_consistent": False,
        "bundle_returncode": None,
        "citation_returncode": None,
        "citation_attempted": False,
        "citation_binds": False,
        "bundle_lineage_comparison": None,
        "bundle_classification": None,
        "citation_classification": None,
        "current_designation": "REFUSED",
        "selection": None,
        "acceptance_granted": False,
        "acceptance_probe": None,
        "quarantined": [],
        "refusal_reason": None,
        "bundle_path": _created_relative(bundle_out, root),
        "citation_path": _created_relative(citation_out, root),
    }

    occupied = [path for path in destinations if path.exists()]
    if occupied:
        result["refusal_reason"] = "destination_exists"
        result["snapshot_before"] = capture_source_snapshot(root)
        return result

    before = capture_source_snapshot(root)
    result["snapshot_before"] = before
    opening = lineage_defect(before)
    if opening:
        result["refusal_reason"] = opening
        return result

    if before_bundle is not None:
        before_bundle()
    try:
        bundle_code = bundle_invoker(root, bundle_out)
    except SystemExit as exc:
        bundle_code = exc.code if isinstance(exc.code, int) else 1
    result["bundle_returncode"] = bundle_code
    after_bundle_snapshot = capture_source_snapshot(root)
    result["snapshot_after_bundle"] = after_bundle_snapshot
    bundle_gap = lineage_comparison(before, after_bundle_snapshot)
    if bundle_gap:
        result["refusal_reason"] = f"bundle_{bundle_gap}"
        if bundle_out.is_file():
            moved = _quarantine_if_current(bundle_out, root, kind="bundle")
            if moved is not None:
                result["quarantined"].append(moved)
                result["bundle_classification"] = "QUARANTINED"
            else:
                result["bundle_classification"] = inspect_artifact(
                    bundle_out, root, kind="bundle"
                )["classification"]
        return result
    if bundle_code != 0 or not bundle_out.is_file():
        result["refusal_reason"] = "bundle_command_failed"
        return result

    recorded = _load_lineage(bundle_out)
    recorded_gap = lineage_comparison(before, recorded)
    result["bundle_lineage_comparison"] = recorded_gap or "match"
    if recorded_gap:
        result["refusal_reason"] = f"bundle_lineage_{recorded_gap}"
        moved = _quarantine_if_current(bundle_out, root, kind="bundle")
        if moved is not None:
            result["quarantined"].append(moved)
            result["bundle_classification"] = "QUARANTINED"
        elif bundle_out.is_file():
            result["bundle_classification"] = inspect_artifact(
                bundle_out, root, kind="bundle"
            )["classification"]
        return result

    if after_bundle is not None:
        after_bundle()
    before_citation = capture_source_snapshot(root)
    result["snapshot_before_citation"] = before_citation
    between = lineage_comparison(before, before_citation)
    if between:
        result["refusal_reason"] = f"between_{between}"
        if bundle_out.is_file():
            record = inspect_artifact(bundle_out, root, kind="bundle")
            result["bundle_classification"] = record["classification"]
        return result

    result["citation_attempted"] = True
    try:
        citation_code = citation_invoker(
            root, bundle_out, census_out, lookups_out, citation_out
        )
    except SystemExit as exc:
        citation_code = exc.code if isinstance(exc.code, int) else 1
    result["citation_returncode"] = citation_code
    if after_citation is not None:
        after_citation()
    after_citation_snapshot = capture_source_snapshot(root)
    result["snapshot_after_citation"] = after_citation_snapshot
    closing = lineage_comparison(before, after_citation_snapshot)
    if bundle_out.is_file():
        result["bundle_classification"] = inspect_artifact(
            bundle_out, root, kind="bundle"
        )["classification"]
    if citation_out.is_file():
        result["citation_classification"] = inspect_artifact(
            citation_out, root, kind="citation"
        )["classification"]
    if closing:
        result["refusal_reason"] = f"citation_{closing}"
        for path, kind in ((bundle_out, "bundle"), (citation_out, "citation")):
            if not path.is_file():
                continue
            moved = _quarantine_if_current(path, root, kind=kind)
            if moved is not None:
                result["quarantined"].append(moved)
                result[f"{kind}_classification"] = "QUARANTINED"
            else:
                result[f"{kind}_classification"] = inspect_artifact(
                    path, root, kind=kind
                )["classification"]
        return result
    if citation_code != 0 or not citation_out.is_file():
        result["refusal_reason"] = "citation_command_failed"
        return result

    binding = citation_binding(root, citation_out, bundle_out)
    result["citation_binds"] = binding["binds"]
    if not binding["binds"]:
        result["refusal_reason"] = "citation_binding"
        return result
    if result["bundle_classification"] != "CURRENT" or result["citation_classification"] != "CURRENT":
        result["refusal_reason"] = "selector_not_current"
        return result

    records = inventory(root)
    try:
        chosen_bundle = select_current(records, kind="bundle")
        chosen_citation = select_current(records, kind="citation")
    except SelectionError as exc:
        result["refusal_reason"] = "selection_ambiguous_or_empty"
        result["selection"] = {"error": str(exc)}
        return result
    if chosen_bundle["selected_path"] != result["bundle_path"]:
        result["refusal_reason"] = "selector_chose_another_bundle"
        result["selection"] = {
            "bundle": chosen_bundle["selected_path"],
            "citation": chosen_citation["selected_path"],
        }
        return result
    if chosen_citation["selected_path"] != result["citation_path"]:
        result["refusal_reason"] = "selector_chose_another_citation"
        result["selection"] = {
            "bundle": chosen_bundle["selected_path"],
            "citation": chosen_citation["selected_path"],
        }
        return result
    result["selection"] = {
        "bundle": {
            "selected_path": chosen_bundle["selected_path"],
            "sha256": chosen_bundle["sha256"],
            "schema": chosen_bundle["schema"],
            "acceptance_granted": chosen_bundle["acceptance_granted"],
            "safe_for_acceptance": chosen_bundle["safe_for_acceptance"],
        },
        "citation": {
            "selected_path": chosen_citation["selected_path"],
            "sha256": chosen_citation["sha256"],
            "schema": chosen_citation["schema"],
            "acceptance_granted": chosen_citation["acceptance_granted"],
            "safe_for_acceptance": chosen_citation["safe_for_acceptance"],
        },
    }
    try:
        select_current(records, kind="bundle", require_acceptance_safe=True)
        select_current(records, kind="citation", require_acceptance_safe=True)
    except SelectionError:
        result["acceptance_probe"] = "refused"
    else:
        result["acceptance_probe"] = "allowed"
        result["refusal_reason"] = "acceptance_probe_allowed"
        return result
    if chosen_bundle["acceptance_granted"] or chosen_citation["acceptance_granted"]:
        result["refusal_reason"] = "acceptance_flag_set"
        return result
    result["snapshot_consistent"] = True
    result["current_designation"] = "CURRENT"
    result["refusal_reason"] = None
    return result


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate one bundle and citation between source snapshots"
    )
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--bundle-out", type=Path, required=True)
    parser.add_argument("--census-out", type=Path, required=True)
    parser.add_argument("--lookups-out", type=Path, required=True)
    parser.add_argument("--citation-out", type=Path, required=True)
    parser.add_argument("--result-out", type=Path, default=None)
    args = parser.parse_args()
    result = run_drift_safe_generation(
        args.root,
        bundle_out=args.bundle_out,
        census_out=args.census_out,
        lookups_out=args.lookups_out,
        citation_out=args.citation_out,
    )
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.result_out is not None:
        destination = _guard_destination(args.result_out, args.root)
        relative = _created_relative(destination, args.root.resolve())
        if relative.startswith("06_eval/context_assembly/") or relative.startswith("06_eval/raw_census/"):
            raise SnapshotError("refusing to write the result where inventory looks")
        if destination.exists():
            raise SnapshotError("refusing to overwrite an existing result")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(encoded, encoding="utf-8")
    print(
        f"designation={result['current_designation']}"
        f" reason={result['refusal_reason']}"
        f" snapshot_consistent={str(result['snapshot_consistent']).lower()}"
    )
    if result["current_designation"] != "CURRENT":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
