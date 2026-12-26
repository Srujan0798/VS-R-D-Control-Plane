#!/usr/bin/env python3
"""Generate one bundle and citation from a private, hash-checked source snapshot.

Execution 15. The producers already read the root they are given and refuse to
write outside that root. This module copies the inputs those commands open into
a new snapshot directory, checks every staged hash, runs the standard commands
with that directory as `--root`, and checks the staged hashes again. A live
edit of the original files is not visible to that run.

The snapshot is not a reproducible build. Producer stamps still include the
clock. `traceability_is_not_reproducibility` stays true. CURRENT is a
designation against the snapshot root only. This module does not copy the pair
into the live inventory directories, does not grant acceptance, and does not
edit the producers or the selector.

Callers: scripts/test_execution_15.py imports `run_immutable_generation`.
The live snapshot is produced by this file's main().
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import threading
from pathlib import Path
from typing import Any, Callable

from artifact_inventory import SelectionError, inspect_artifact, inventory, select_current
from context_assembly import SOURCE_VAULT_INDEX, resolve_source_path
from evidence_claims import load_claims
from source_snapshot_generation import (
    LINEAGE_RELATIVE_PATHS,
    PROTECTED_OUTPUTS,
    SnapshotError,
    citation_binding,
    default_bundle_invoker,
    default_citation_invoker,
    lineage_comparison,
    lineage_defect,
)

CLAIMS_RELATIVE = "06_eval/evidence_claims/claims.jsonl"
BUNDLE_RELATIVE = "06_eval/context_assembly/live_request_e15.json"
CENSUS_RELATIVE = "06_eval/raw_census/e15_census.json"
LOOKUPS_RELATIVE = "06_eval/raw_census/e15_lookups.json"
CITATION_RELATIVE = "06_eval/raw_census/live_citation_sample_e15.json"
SNAPSHOT_PARENT = Path("06_eval") / "source_snapshots" / "e15"
REFUSAL_DIR = Path("06_eval") / "drift_refusals"
E14_OUTPUTS = frozenset({
    "06_eval/context_assembly/live_request_e14.json",
    "06_eval/raw_census/live_citation_sample_e14.json",
    "06_eval/raw_census/e14_census.json",
    "06_eval/raw_census/e14_lookups.json",
    "06_eval/source_snapshots/e14_generation_result.json",
})
BLOCKED_OUTPUTS = PROTECTED_OUTPUTS | E14_OUTPUTS
HASHED_LINEAGE = frozenset({"PRESENT", "RELOCATED"})


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _contained(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError:
        return False
    return True


def _relative(path: Path, root: Path) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def _stable_identity(path: Path) -> tuple[int, str] | None:
    """Two full reads. None when they disagree, which means the file moved."""
    first = path.read_bytes()
    second = path.read_bytes()
    if first != second:
        return None
    return len(first), _sha256_bytes(first)


def _producer_paths() -> tuple[Path, Path]:
    scripts = Path(__file__).resolve().parent
    return scripts / "context_assembly.py", scripts / "raw_census.py"


def _producer_hashes() -> dict[str, str]:
    recorded: dict[str, str] = {}
    for path in _producer_paths():
        recorded[path.name] = _sha256_file(path) if path.is_file() else ""
    return recorded


def _safe_evidence_path(root: Path, relative: object) -> str | None:
    if not isinstance(relative, str) or not relative or len(relative) > 300:
        return None
    if relative.startswith("/") or ".." in Path(relative).parts:
        return None
    target = (root / relative).resolve()
    if not _contained(target, root):
        return None
    return relative


def capture_assembly_manifest(root: Path) -> dict[str, Any]:
    """Lineage rows plus every other file the two producers open for this root.

    `unstable` names a path whose two consecutive reads disagreed. The caller
    must not stage that manifest.
    """
    root = Path(root).resolve()
    files: list[dict[str, Any]] = []
    lineage: list[dict[str, Any]] = []
    unstable: list[str] = []
    seen: set[str] = set()

    def add_file(relative: str, *, role: str, status: str, copy_path: str | None) -> None:
        if copy_path is None:
            files.append({
                "path": relative,
                "role": role,
                "status": status,
                "copy_path": None,
                "sha256": None,
                "bytes": None,
            })
            return
        if copy_path in seen:
            return
        source = root / copy_path
        if not source.is_file():
            files.append({
                "path": relative,
                "role": role,
                "status": "ABSENT",
                "copy_path": copy_path,
                "sha256": None,
                "bytes": None,
            })
            seen.add(copy_path)
            return
        if not _contained(source, root):
            unstable.append(copy_path)
            return
        identity = _stable_identity(source)
        if identity is None:
            unstable.append(copy_path)
            return
        size, digest = identity
        files.append({
            "path": relative,
            "role": role,
            "status": status,
            "copy_path": copy_path,
            "sha256": digest,
            "bytes": size,
        })
        seen.add(copy_path)

    for relative in LINEAGE_RELATIVE_PATHS:
        resolved = resolve_source_path(root, relative)
        lineage.append({
            "path": resolved["path"],
            "status": resolved["status"],
            "sha256": resolved["sha256"],
        })
        copy_path = resolved["resolved_path"] if resolved["status"] in HASHED_LINEAGE else None
        if copy_path is not None:
            source = root / copy_path
            identity = _stable_identity(source) if source.is_file() else None
            if identity is None or identity[1] != resolved["sha256"]:
                unstable.append(relative)
                continue
        add_file(relative, role="lineage", status=resolved["status"], copy_path=copy_path)

    index_path = str(SOURCE_VAULT_INDEX)
    add_file(
        index_path,
        role="relocation_index",
        status="PRESENT" if (root / index_path).is_file() else "ABSENT",
        copy_path=index_path if (root / index_path).is_file() else None,
    )
    claims_present = (root / CLAIMS_RELATIVE).is_file()
    add_file(
        CLAIMS_RELATIVE,
        role="claims",
        status="PRESENT" if claims_present else "ABSENT",
        copy_path=CLAIMS_RELATIVE if claims_present else None,
    )
    if claims_present:
        for claim in load_claims(root / CLAIMS_RELATIVE):
            evidence = _safe_evidence_path(root, claim.get("evidence_path"))
            if evidence is None:
                unstable.append("claims.evidence_path")
                continue
            target = root / evidence
            add_file(
                evidence,
                role="claim_evidence",
                status="PRESENT" if target.is_file() else "ABSENT",
                copy_path=evidence if target.is_file() else None,
            )
    return {"lineage": lineage, "files": files, "unstable": unstable}


def _manifest_sha256(files: list[dict[str, Any]]) -> str:
    encoded = json.dumps(files, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return _sha256_bytes(encoded)


def _reject_snapshot_location(snapshot_root: Path, live_root: Path) -> None:
    snapshot_root = snapshot_root.resolve()
    live_root = live_root.resolve()
    if snapshot_root == live_root:
        raise SnapshotError("refusing to use the live root as the snapshot")
    for relative in ("06_eval/context_assembly", "06_eval/raw_census"):
        blocked = (live_root / relative).resolve()
        if snapshot_root == blocked or blocked in snapshot_root.parents:
            raise SnapshotError("refusing to stage inside a live inventory directory")
    if not _contained(snapshot_root, live_root):
        raise SnapshotError("refusing to stage outside the requested root")


def _reject_output(path: Path, live_root: Path) -> None:
    resolved = path.resolve()
    live_root = live_root.resolve()
    if not _contained(resolved, live_root):
        raise SnapshotError("refusing to write outside the requested root")
    relative = resolved.relative_to(live_root).as_posix()
    if relative in BLOCKED_OUTPUTS:
        raise SnapshotError("refusing to write over a protected artifact")
    if resolved.parent == (live_root / "06_eval" / "context_assembly").resolve():
        raise SnapshotError("refusing to write into the live bundle inventory")
    citation_dir = (live_root / "06_eval" / "raw_census").resolve()
    if resolved.parent == citation_dir and resolved.name.startswith("live_citation_sample"):
        raise SnapshotError("refusing to write into the live citation inventory")


def _stage_files(live_root: Path, snapshot_root: Path, files: list[dict[str, Any]]) -> str | None:
    for row in files:
        digest = row["sha256"]
        copy_path = row["copy_path"]
        if digest is None or copy_path is None:
            continue
        source = (live_root / copy_path).resolve()
        if not source.is_file() or not _contained(source, live_root):
            return "concurrent_source_change"
        blob = source.read_bytes()
        if len(blob) != row["bytes"] or _sha256_bytes(blob) != digest:
            return "concurrent_source_change"
        destination = snapshot_root / copy_path
        if not _contained(destination, snapshot_root):
            return "stage_escapes_snapshot"
        if destination.exists():
            return "stage_collision"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(blob)
        destination.chmod(0o444)
        if _sha256_file(destination) != digest or destination.stat().st_size != row["bytes"]:
            return "staged_hash_mismatch"
    return None


def verify_staged(snapshot_root: Path, files: list[dict[str, Any]]) -> str | None:
    """None when every staged file still has its captured hash and absences held."""
    snapshot_root = Path(snapshot_root).resolve()
    for row in files:
        digest = row["sha256"]
        if digest is None:
            if row["path"] and (snapshot_root / row["path"]).exists():
                return "unexpected_staged_file"
            continue
        copy_path = row["copy_path"]
        if not isinstance(copy_path, str):
            return "missing_staged_input"
        destination = snapshot_root / copy_path
        if not destination.is_file():
            return "missing_staged_input"
        blob = destination.read_bytes()
        if len(blob) != row["bytes"] or _sha256_bytes(blob) != digest:
            return "staged_hash_mismatch"
    return None


def _compact_files(files: list[dict[str, Any]]) -> list[dict[str, Any]]:
    compact = []
    for row in files:
        compact.append({
            "path": row["path"],
            "role": row["role"],
            "status": row["status"],
            "sha256": row["sha256"],
            "bytes": row["bytes"],
        })
    return compact


def _load_json(path: Path) -> dict[str, Any] | None:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        return None
    if not isinstance(payload, dict):
        return None
    return payload


def _remove_tree(path: Path) -> None:
    def onexc(func: Callable[..., Any], failed: str, exc: BaseException) -> None:
        os.chmod(failed, 0o755)
        func(failed)

    shutil.rmtree(path, onexc=onexc)


def _quarantine(path: Path, snapshot_root: Path, *, kind: str) -> dict[str, Any] | None:
    if not path.is_file():
        return None
    record = inspect_artifact(path, snapshot_root, kind=kind)
    if record["classification"] != "CURRENT":
        return None
    destination_dir = (snapshot_root / REFUSAL_DIR).resolve()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / path.name
    if destination.exists():
        raise SnapshotError("refusing to overwrite a prior drift refusal")
    source_path = record["path"]
    path.chmod(0o644)
    path.replace(destination)
    destination.chmod(0o444)
    return {
        "from": source_path,
        "to": _relative(destination, snapshot_root),
        "bytes": record["bytes"],
        "sha256": record["sha256"],
        "prior_classification": "CURRENT",
    }


def _challenge(paths: list[Path], stop: threading.Event, counts: dict[str, int]) -> None:
    while not stop.is_set():
        for path in paths:
            try:
                with path.open("ab") as handle:
                    handle.write(b"\n")
                counts["wrote"] = counts.get("wrote", 0) + 1
            except PermissionError:
                counts["PermissionError"] = counts.get("PermissionError", 0) + 1
            except OSError:
                counts["other"] = counts.get("other", 0) + 1
        stop.wait(0.005)


def _empty_result(snapshot_root: Path, live_root: Path) -> dict[str, Any]:
    try:
        shown = _relative(snapshot_root, live_root)
    except ValueError:
        shown = str(snapshot_root)
    return {
        "traceability_is_not_reproducibility": True,
        "reproducible_build_proven": False,
        "producers_edited": False,
        "selector_edited": False,
        "live_inventory_promotion": "not_performed",
        "classification_root": "snapshot",
        "snapshot_root": shown,
        "snapshot_id": None,
        "manifest_sha256": None,
        "staged_files": [],
        "lineage": None,
        "staged_hash_before_producers": None,
        "staged_hash_after_bundle": None,
        "staged_hash_after_citation": None,
        "producer_hashes_before": None,
        "producer_hashes_after": None,
        "bundle_returncode": None,
        "citation_returncode": None,
        "citation_attempted": False,
        "citation_binds": False,
        "bundle_path": BUNDLE_RELATIVE,
        "citation_path": CITATION_RELATIVE,
        "census_path": CENSUS_RELATIVE,
        "lookups_path": LOOKUPS_RELATIVE,
        "bundle_sha256": None,
        "citation_sha256": None,
        "bundle_schema": None,
        "citation_schema": None,
        "bundle_classification": None,
        "citation_classification": None,
        "bundle_check_states": None,
        "safe_for_acceptance": None,
        "current_designation": "REFUSED",
        "selection": None,
        "acceptance_granted": False,
        "acceptance_probe": None,
        "staged_write_challenger": None,
        "quarantined": [],
        "refusal_reason": None,
        "hooks_invoked": [],
    }


def run_immutable_generation(
    live_root: Path,
    *,
    snapshot_root: Path | None = None,
    bundle_invoker: Callable[[Path, Path], int] | None = None,
    citation_invoker: Callable[[Path, Path, Path, Path, Path], int] | None = None,
    before_producers: Callable[[Path], None] | None = None,
    after_bundle: Callable[[Path], None] | None = None,
    after_citation: Callable[[Path], None] | None = None,
    challenge_staged_writes: bool = False,
    expected_lineage: dict[str, str | None] | None = None,
) -> dict[str, Any]:
    """Stage inputs, run the two standard commands, and designate only on a match.

    `before_producers`, `after_bundle`, and `after_citation` run in this thread.
    A test that mutates a fixture from one of those hooks is a simulated race.
    `challenge_staged_writes` starts a second thread that tries to append to the
    staged files while the commands run. That attempt is concurrent. Neither
    hook writes the control-plane `raw.md`.
    """
    live_root = Path(live_root).resolve()
    manifest = capture_assembly_manifest(live_root)
    files = manifest["files"]
    lineage = manifest["lineage"]
    if snapshot_root is None:
        snapshot_id = _manifest_sha256(files)[:16]
        snapshot_root = live_root / SNAPSHOT_PARENT / snapshot_id
    else:
        snapshot_root = Path(snapshot_root).resolve()
        snapshot_id = _manifest_sha256(files)[:16]
    result = _empty_result(snapshot_root, live_root)
    result["snapshot_id"] = snapshot_id
    result["manifest_sha256"] = _manifest_sha256(files)
    result["staged_files"] = _compact_files(files)
    result["lineage"] = lineage
    result["producer_hashes_before"] = _producer_hashes()

    def refuse(reason: str) -> dict[str, Any]:
        result["refusal_reason"] = reason
        result["producer_hashes_after"] = _producer_hashes()
        result["current_designation"] = "REFUSED"
        return result

    if manifest["unstable"]:
        return refuse("concurrent_source_change")
    opening = lineage_defect(lineage)
    if opening:
        return refuse(opening)
    if expected_lineage is not None:
        for row in lineage:
            if row["path"] not in expected_lineage or expected_lineage[row["path"]] != row["sha256"]:
                return refuse("preflight_mismatch")
    try:
        _reject_snapshot_location(snapshot_root, live_root)
    except SnapshotError as exc:
        return refuse(str(exc))
    bundle_out = snapshot_root / BUNDLE_RELATIVE
    census_out = snapshot_root / CENSUS_RELATIVE
    lookups_out = snapshot_root / LOOKUPS_RELATIVE
    citation_out = snapshot_root / CITATION_RELATIVE
    try:
        for path in (bundle_out, census_out, lookups_out, citation_out):
            _reject_output(path, live_root)
    except SnapshotError as exc:
        return refuse(str(exc))
    if snapshot_root.exists():
        return refuse("snapshot_exists")

    created = False
    try:
        snapshot_root.mkdir(parents=True)
        created = True
        stage_error = _stage_files(live_root, snapshot_root, files)
        if stage_error:
            return refuse(stage_error)
        before = verify_staged(snapshot_root, files)
        result["staged_hash_before_producers"] = "match" if before is None else before
        if before:
            return refuse(before)
        if before_producers is not None:
            result["hooks_invoked"].append("before_producers")
            try:
                before_producers(snapshot_root)
            except Exception as exc:  # noqa: BLE001 - the hook is a test seam
                return refuse(f"hook_failed:{type(exc).__name__}")
            after_hook = verify_staged(snapshot_root, files)
            result["staged_hash_before_producers"] = "match" if after_hook is None else after_hook
            if after_hook:
                return refuse(after_hook)

        bundle_invoker = bundle_invoker or default_bundle_invoker
        citation_invoker = citation_invoker or default_citation_invoker
        counts = {"PermissionError": 0, "wrote": 0, "other": 0}
        stop = threading.Event()
        challenger: threading.Thread | None = None
        staged_paths = [
            snapshot_root / row["copy_path"]
            for row in files
            if isinstance(row["copy_path"], str) and row["sha256"]
        ]
        if challenge_staged_writes:
            challenger = threading.Thread(
                target=_challenge,
                args=(staged_paths, stop, counts),
                daemon=True,
            )
            challenger.start()
        try:
            try:
                bundle_code = bundle_invoker(snapshot_root, bundle_out)
            except SystemExit as exc:
                bundle_code = exc.code if isinstance(exc.code, int) else 1
        finally:
            if challenger is not None:
                stop.set()
                challenger.join(timeout=2)
                result["staged_write_challenger"] = dict(counts)
        result["bundle_returncode"] = bundle_code
        after_bundle_hash = verify_staged(snapshot_root, files)
        result["staged_hash_after_bundle"] = "match" if after_bundle_hash is None else after_bundle_hash
        if result["staged_write_challenger"] and result["staged_write_challenger"].get("wrote"):
            return refuse("staged_write_succeeded")
        if after_bundle_hash:
            return refuse(after_bundle_hash)
        if bundle_code != 0 or not bundle_out.is_file():
            return refuse("bundle_failed")
        bundle_payload = _load_json(bundle_out)
        if bundle_payload is None:
            return refuse("bundle_malformed")
        compared = lineage_comparison(lineage, bundle_payload.get("input_lineage"))
        if compared:
            return refuse(f"lineage_{compared}")
        if after_bundle is not None:
            result["hooks_invoked"].append("after_bundle")
            try:
                after_bundle(snapshot_root)
            except Exception as exc:  # noqa: BLE001 - the hook is a test seam
                return refuse(f"hook_failed:{type(exc).__name__}")
            between = verify_staged(snapshot_root, files)
            result["staged_hash_after_bundle"] = "match" if between is None else between
            if between:
                return refuse(between)
        result["citation_attempted"] = True
        if challenge_staged_writes:
            stop.clear()
            challenger = threading.Thread(
                target=_challenge,
                args=(staged_paths, stop, counts),
                daemon=True,
            )
            challenger.start()
        try:
            try:
                citation_code = citation_invoker(
                    snapshot_root, bundle_out, census_out, lookups_out, citation_out
                )
            except SystemExit as exc:
                citation_code = exc.code if isinstance(exc.code, int) else 1
        finally:
            if challenge_staged_writes and challenger is not None:
                stop.set()
                challenger.join(timeout=2)
                result["staged_write_challenger"] = dict(counts)
        result["citation_returncode"] = citation_code
        after_citation_hash = verify_staged(snapshot_root, files)
        result["staged_hash_after_citation"] = "match" if after_citation_hash is None else after_citation_hash
        if after_citation is not None and citation_out.is_file():
            result["hooks_invoked"].append("after_citation")
            try:
                after_citation(snapshot_root)
            except Exception as exc:  # noqa: BLE001 - the hook is a test seam
                return refuse(f"hook_failed:{type(exc).__name__}")
        if result["staged_write_challenger"] and result["staged_write_challenger"].get("wrote"):
            return refuse("staged_write_succeeded")
        if after_citation_hash:
            return refuse(after_citation_hash)
        if citation_code != 0 or not citation_out.is_file():
            return refuse("citation_failed")
        binding = citation_binding(snapshot_root, citation_out, bundle_out)
        result["citation_binds"] = bool(binding["binds"])
        if not binding["binds"]:
            return refuse(binding["reason"] or "binding")
        if _producer_hashes() != result["producer_hashes_before"]:
            return refuse("producer_changed_during_run")
        bundle_record = inspect_artifact(bundle_out, snapshot_root, kind="bundle")
        citation_record = inspect_artifact(citation_out, snapshot_root, kind="citation")
        result["bundle_classification"] = bundle_record["classification"]
        result["citation_classification"] = citation_record["classification"]
        result["bundle_sha256"] = bundle_record["sha256"]
        result["citation_sha256"] = citation_record["sha256"]
        result["bundle_schema"] = bundle_record["schema"]
        result["citation_schema"] = citation_record["schema"]
        result["bundle_check_states"] = bundle_record["check_states"]
        result["safe_for_acceptance"] = bundle_record["safe_for_acceptance"]
        if bundle_record["classification"] != "CURRENT" or citation_record["classification"] != "CURRENT":
            return refuse("selector_not_current")
        records = inventory(snapshot_root)
        try:
            selected_bundle = select_current(records, kind="bundle")
            selected_citation = select_current(records, kind="citation")
        except SelectionError as exc:
            return refuse(f"selection:{exc}")
        try:
            select_current(records, kind="bundle", require_acceptance_safe=True)
            result["acceptance_probe"] = "selector_returned_without_raising"
        except SelectionError:
            result["acceptance_probe"] = "refused"
        result["selection"] = {
            "bundle": selected_bundle["selected_path"],
            "citation": selected_citation["selected_path"],
        }
        result["acceptance_granted"] = False
        result["producer_hashes_after"] = _producer_hashes()
        result["current_designation"] = "CURRENT"
        result["refusal_reason"] = None
        return result
    finally:
        if created and result["current_designation"] != "CURRENT" and result["bundle_returncode"] is None:
            _remove_tree(snapshot_root)
        elif created and result["current_designation"] != "CURRENT":
            for kind, path in (("bundle", bundle_out), ("citation", citation_out)):
                if path.is_file():
                    moved = _quarantine(path, snapshot_root, kind=kind)
                    if moved:
                        result["quarantined"].append(moved)


def write_result(path: Path, payload: dict[str, Any], *, live_root: Path) -> None:
    destination = Path(path).resolve()
    _reject_output(destination, live_root)
    if destination.exists():
        raise SnapshotError("refusing to overwrite an existing result")
    destination.parent.mkdir(parents=True, exist_ok=True)
    encoded = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    destination.write_text(encoded, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Immutable source snapshot generation")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--result-out", type=Path, required=True)
    parser.add_argument("--expect-lineage", type=Path, default=None)
    parser.add_argument("--challenge-staged-writes", action="store_true")
    args = parser.parse_args()
    expected = None
    if args.expect_lineage is not None:
        loaded = json.loads(args.expect_lineage.read_text(encoding="utf-8"))
        if not isinstance(loaded, dict):
            raise SnapshotError("expect-lineage must be an object of path to sha256")
        expected = {str(key): value for key, value in loaded.items()}
    result = run_immutable_generation(
        args.root,
        challenge_staged_writes=args.challenge_staged_writes,
        expected_lineage=expected,
    )
    write_result(args.result_out, result, live_root=args.root.resolve())
    print(
        f"designation={result['current_designation']} "
        f"reason={result['refusal_reason']} "
        f"snapshot={result['snapshot_root']}"
    )
    if result["current_designation"] != "CURRENT":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
