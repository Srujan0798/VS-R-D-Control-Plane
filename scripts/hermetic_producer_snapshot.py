#!/usr/bin/env python3
"""Generate one bundle and citation from a frozen source and producer snapshot.

Execution 16. The producers are not edited. This module copies their source,
the modules they import, and the assembly inputs into a new snapshot, then
runs a staged entry point against that copy. A second witness tree is copied
from those staged bytes, not from a second read of the live files. Both runs
receive one declared stamp and one declared environment. CURRENT requires the
staged hashes, the producer binding, and byte-identical bundle and citation
outputs. Traceability stays distinct from a reproducible-build claim.

Callers: scripts/test_execution_16.py imports run_hermetic_generation.
The live snapshot is produced by this file's main().
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import threading
from datetime import datetime
from pathlib import Path
from typing import Any, Callable

from artifact_inventory import SelectionError, inspect_artifact, inventory, select_current
from e16_invoke import DECLARED_ENV
from immutable_source_snapshot import (
    _manifest_sha256,
    _quarantine,
    _reject_output,
    _reject_snapshot_location,
    _remove_tree,
    _stage_files,
    capture_assembly_manifest,
    verify_staged,
)
from source_snapshot_generation import SnapshotError, citation_binding, lineage_comparison, lineage_defect

CODE_SPEC = (
    ("scripts/context_assembly.py", "producer"),
    ("scripts/raw_census.py", "producer"),
    ("scripts/evidence_claims.py", "producer_dependency"),
    ("scripts/l2_owner_index/parse_raw.py", "producer_dependency"),
    ("scripts/e16_invoke.py", "invoker"),
)
BUNDLE_RELATIVE = "06_eval/context_assembly/live_request_e16.json"
CENSUS_RELATIVE = "06_eval/raw_census/e16_census.json"
LOOKUPS_RELATIVE = "06_eval/raw_census/e16_lookups.json"
CITATION_RELATIVE = "06_eval/raw_census/live_citation_sample_e16.json"
SNAPSHOT_PARENT = Path("06_eval") / "source_snapshots" / "e16"
EXTRA_BLOCKED = frozenset({
    "06_eval/context_assembly/live_request_e15.json",
    "06_eval/raw_census/live_citation_sample_e15.json",
    "06_eval/raw_census/e15_census.json",
    "06_eval/raw_census/e15_lookups.json",
    "06_eval/source_snapshots/e15_generation_result.json",
    "06_eval/context_assembly/live_request_e16.json",
    "06_eval/raw_census/live_citation_sample_e16.json",
    "06_eval/raw_census/e16_census.json",
    "06_eval/raw_census/e16_lookups.json",
})
COMPACT_KEYS = ("bytes", "copy_path", "path", "role", "sha256", "status")
TOKEN_RE = re.compile(r"^[a-z0-9_]+$")
RACE_LIMITATION = (
    "staged snapshot files only; control-plane raw.md and the live producer "
    "files are not written; a fixture test is not live-source race protection"
)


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
    first = path.read_bytes()
    second = path.read_bytes()
    if first != second:
        return None
    return len(first), _sha256_bytes(first)


def _compact(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [{key: row[key] for key in COMPACT_KEYS} for row in rows]


def _load_json(path: Path) -> dict[str, Any] | None:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        return None
    if not isinstance(payload, dict):
        return None
    return payload


def _live_code_hashes(scripts: Path) -> dict[str, str]:
    recorded = {}
    for relative, _role in CODE_SPEC:
        path = scripts / relative.removeprefix("scripts/")
        recorded[relative] = _sha256_file(path) if path.is_file() else ""
    return recorded


def capture_code_manifest(code_root: Path) -> dict[str, Any]:
    """Hash the closed producer set twice. `unstable` stops the run."""
    code_root = Path(code_root).resolve()
    files: list[dict[str, Any]] = []
    unstable: list[str] = []
    for relative, role in CODE_SPEC:
        source = code_root / relative.removeprefix("scripts/")
        row: dict[str, Any] = {
            "path": relative,
            "role": role,
            "status": "ABSENT",
            "copy_path": relative,
            "sha256": None,
            "bytes": None,
            "source": str(source),
        }
        if not source.is_file() or not _contained(source, code_root):
            if source.exists() and not _contained(source, code_root):
                unstable.append(relative)
                continue
            files.append(row)
            continue
        identity = _stable_identity(source)
        if identity is None:
            unstable.append(relative)
            continue
        size, digest = identity
        row["status"] = "PRESENT"
        row["sha256"] = digest
        row["bytes"] = size
        files.append(row)
    return {"files": files, "unstable": unstable}


def _reject_e16_location(snapshot_root: Path, live_root: Path) -> None:
    _reject_snapshot_location(snapshot_root, live_root)
    snapshot_root = snapshot_root.resolve()
    earlier = (live_root / "06_eval" / "source_snapshots" / "e15").resolve()
    if snapshot_root == earlier or _contained(snapshot_root, earlier) or _contained(earlier, snapshot_root):
        raise SnapshotError("refusing to stage inside an earlier snapshot")


def _reject_e16_output(path: Path, live_root: Path) -> None:
    _reject_output(path, live_root)
    relative = _relative(path, live_root)
    if relative in EXTRA_BLOCKED or relative.startswith("06_eval/source_snapshots/e15/"):
        raise SnapshotError("refusing to write over a protected artifact")


def _stage_code(snapshot_root: Path, rows: list[dict[str, Any]]) -> str | None:
    for row in rows:
        digest = row["sha256"]
        if digest is None:
            continue
        source = Path(row["source"])
        if not source.is_file():
            return "concurrent_source_change"
        blob = source.read_bytes()
        if len(blob) != row["bytes"] or _sha256_bytes(blob) != digest:
            return "concurrent_source_change"
        destination = snapshot_root / row["copy_path"]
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


def _copy_frozen(primary: Path, witness: Path, rows: list[dict[str, Any]]) -> str | None:
    for row in rows:
        digest = row["sha256"]
        if digest is None:
            continue
        source = primary / row["copy_path"]
        if not source.is_file():
            return "missing_staged_input"
        blob = source.read_bytes()
        if len(blob) != row["bytes"] or _sha256_bytes(blob) != digest:
            return "staged_hash_mismatch"
        destination = witness / row["copy_path"]
        if not _contained(destination, witness):
            return "stage_escapes_snapshot"
        if destination.exists():
            return "stage_collision"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(blob)
        destination.chmod(0o444)
        if _sha256_file(destination) != digest:
            return "staged_hash_mismatch"
    return None


def _child_env(stamp: str, deny: Path, manifest: dict[str, str], race_hold: float | None) -> dict[str, str]:
    env = {
        "PATH": "/usr/bin:/bin",
        "E16_GENERATED_AT": stamp,
        "E16_DENY_SCRIPTS": str(deny.resolve()),
        "E16_CODE_MANIFEST": json.dumps(manifest, sort_keys=True, separators=(",", ":")),
    }
    env.update(DECLARED_ENV)
    if race_hold is not None:
        env["E16_RACE_HOLD"] = str(race_hold)
    return env


def _outcome(completed: subprocess.CompletedProcess[str]) -> tuple[int, str | None]:
    stderr_lines = [line for line in (completed.stderr or "").splitlines() if line]
    token = None
    if len(stderr_lines) == 1 and stderr_lines[0].startswith("E16_REFUSAL "):
        candidate = stderr_lines[0].split(" ", 1)[1].strip()
        token = candidate if TOKEN_RE.fullmatch(candidate) else "producer_failed"
    elif stderr_lines:
        token = "producer_failed"
    if completed.returncode == 0:
        expected = f"E16_STATUS ok python={platform.python_version()}\n"
        if completed.stdout != expected or completed.stderr:
            return completed.returncode, "producer_output"
        return 0, None
    return completed.returncode, token or "producer_failed"


def _run_child(
    snapshot_root: Path,
    argv: list[str],
    stamp: str,
    deny: Path,
    manifest: dict[str, str],
    race_hold: float | None,
) -> tuple[int, str | None]:
    invoke = snapshot_root / "scripts" / "e16_invoke.py"
    completed = subprocess.run(
        [sys.executable, str(invoke), *argv],
        cwd=str(snapshot_root / "scripts"),
        env=_child_env(stamp, deny, manifest, race_hold),
        capture_output=True,
        text=True,
    )
    return _outcome(completed)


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


def _start_thread(target: Callable[..., None], args: tuple[Any, ...]) -> threading.Thread:
    thread = threading.Thread(target=target, args=args, daemon=True)
    thread.start()
    return thread


def _binding(payload: dict[str, Any] | None, *, relative: str, digest: str, stamp: str) -> str | None:
    if payload is None:
        return "producer_binding"
    if payload.get("producer_source_path") != relative:
        return "producer_binding"
    if payload.get("producer_source_sha256") != digest:
        return "producer_binding"
    if payload.get("generated_at") != stamp:
        return "stamp_binding"
    if payload.get("traceability_is_not_reproducibility") is not True:
        return "lineage_flag"
    return None


def _identity(path: Path) -> tuple[int, str] | None:
    if not path.is_file():
        return None
    blob = path.read_bytes()
    return len(blob), _sha256_bytes(blob)


def _empty_result(snapshot_root: Path, witness_root: Path, live_root: Path) -> dict[str, Any]:
    try:
        shown = _relative(snapshot_root, live_root)
        witness = _relative(witness_root, live_root)
    except ValueError:
        shown = str(snapshot_root)
        witness = str(witness_root)
    return {
        "traceability_is_not_reproducibility": True,
        "reproducible_build_proven": False,
        "deterministic_bytes_observed": False,
        "producers_edited": False,
        "selector_edited": False,
        "live_inventory_promotion": "not_performed",
        "classification_root": "snapshot",
        "snapshot_root": shown,
        "witness_root": witness,
        "witness_is_not_a_second_live_current": True,
        "snapshot_id": None,
        "manifest_sha256": None,
        "staged_files": [],
        "code_manifest": [],
        "lineage": None,
        "staged_hash_before_producers": None,
        "staged_hash_after_bundle": None,
        "staged_hash_after_citation": None,
        "witness_staged_hash_after_citation": None,
        "producer_hashes_before": None,
        "producer_hashes_after": None,
        "selector_sha256_before": None,
        "selector_sha256_after": None,
        "bundle_returncode": None,
        "citation_returncode": None,
        "witness_bundle_returncode": None,
        "witness_citation_returncode": None,
        "citation_attempted": False,
        "citation_binds": False,
        "bundle_path": BUNDLE_RELATIVE,
        "citation_path": CITATION_RELATIVE,
        "census_path": CENSUS_RELATIVE,
        "lookups_path": LOOKUPS_RELATIVE,
        "bundle_sha256": None,
        "citation_sha256": None,
        "census_sha256": None,
        "lookups_sha256": None,
        "bundle_bytes": None,
        "citation_bytes": None,
        "witness_bundle_sha256": None,
        "witness_citation_sha256": None,
        "witness_census_sha256": None,
        "witness_lookups_sha256": None,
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
        "race_test_type": "none",
        "race_limitation": RACE_LIMITATION,
        "quarantined": [],
        "refusal_reason": None,
        "hooks_invoked": [],
        "declared_runtime": None,
        "producers_ran_from": "staged_snapshot",
        "child_env_has_pythonpath": False,
    }


def run_hermetic_generation(
    live_root: Path,
    *,
    snapshot_root: Path | None = None,
    code_root: Path | None = None,
    generated_at: str | None = None,
    before_producers: Callable[[Path], None] | None = None,
    after_bundle: Callable[[Path], None] | None = None,
    after_citation: Callable[[Path], None] | None = None,
    concurrent_mutator: Callable[[Path, threading.Event], None] | None = None,
    challenge_staged_writes: bool = False,
    race_hold: float | None = None,
    expected_lineage: dict[str, str | None] | None = None,
) -> dict[str, Any]:
    """Stage source and producer code, run both witness trees, and designate once.

    `before_producers`, `after_bundle`, and `after_citation` run in this thread.
    They are simulated races. `concurrent_mutator` and `challenge_staged_writes`
    run on a second thread while the staged entry point is a subprocess. Those
    are concurrent tests against this workflow. Neither writes the control-plane
    originals. `race_hold` delays the staged entry point so a mutator can overlap
    that process; the live command leaves it unset.
    """
    live_root = Path(live_root).resolve()
    scripts = Path(__file__).resolve().parent
    code_root = Path(code_root).resolve() if code_root is not None else scripts
    deny = scripts
    selector = scripts / "artifact_inventory.py"
    data = capture_assembly_manifest(live_root)
    code = capture_code_manifest(code_root)
    data_files = data["files"]
    code_files = code["files"]
    combined = _compact(data_files) + _compact(code_files)
    manifest_sha = _manifest_sha256(combined)
    if snapshot_root is None:
        snapshot_root = live_root / SNAPSHOT_PARENT / manifest_sha[:16]
    else:
        snapshot_root = Path(snapshot_root).resolve()
    witness_root = snapshot_root.parent / f"{snapshot_root.name}-rerun"
    result = _empty_result(snapshot_root, witness_root, live_root)
    result["snapshot_id"] = manifest_sha[:16]
    result["manifest_sha256"] = manifest_sha
    result["staged_files"] = combined
    result["code_manifest"] = _compact(code_files)
    result["lineage"] = data["lineage"]
    result["producer_hashes_before"] = _live_code_hashes(scripts)
    result["selector_sha256_before"] = _sha256_file(selector) if selector.is_file() else ""
    stamp = generated_at or datetime.now().astimezone().isoformat(timespec="seconds")
    code_hashes = {row["path"]: row["sha256"] for row in code_files if isinstance(row["sha256"], str)}
    result["declared_runtime"] = {
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "generated_at": stamp,
        "env": dict(DECLARED_ENV),
        "pythonpath": None,
        "configuration": "none",
        "code_root_is_control_plane_scripts": code_root == scripts,
    }
    if concurrent_mutator is not None and challenge_staged_writes:
        result["race_test_type"] = "concurrent_mutator_and_append_lock"
    elif concurrent_mutator is not None:
        result["race_test_type"] = "concurrent_mutator"
    elif challenge_staged_writes:
        result["race_test_type"] = "concurrent_append_lock"
    elif any(hook is not None for hook in (before_producers, after_bundle, after_citation)):
        result["race_test_type"] = "simulated_hook"

    def refuse(reason: str) -> dict[str, Any]:
        result["refusal_reason"] = reason
        result["producer_hashes_after"] = _live_code_hashes(scripts)
        result["selector_sha256_after"] = _sha256_file(selector) if selector.is_file() else ""
        result["current_designation"] = "REFUSED"
        return result

    if data["unstable"] or code["unstable"]:
        return refuse("concurrent_source_change")
    if any(row["sha256"] is None for row in code_files):
        return refuse("missing_producer_dependency")
    opening = lineage_defect(data["lineage"])
    if opening:
        return refuse(opening)
    if not selector.is_file():
        return refuse("missing_selector")
    if expected_lineage is not None:
        for row in data["lineage"]:
            if row["path"] not in expected_lineage or expected_lineage[row["path"]] != row["sha256"]:
                return refuse("preflight_mismatch")
    try:
        _reject_e16_location(snapshot_root, live_root)
        _reject_e16_location(witness_root, live_root)
    except SnapshotError as exc:
        return refuse(str(exc))
    outputs = {
        "bundle": snapshot_root / BUNDLE_RELATIVE,
        "census": snapshot_root / CENSUS_RELATIVE,
        "lookups": snapshot_root / LOOKUPS_RELATIVE,
        "citation": snapshot_root / CITATION_RELATIVE,
    }
    witness_outputs = {name: witness_root / path.relative_to(snapshot_root) for name, path in outputs.items()}
    try:
        for path in (*outputs.values(), *witness_outputs.values()):
            _reject_e16_output(path, live_root)
    except SnapshotError as exc:
        return refuse(str(exc))
    if snapshot_root.exists() or witness_root.exists():
        return refuse("snapshot_exists")

    created = False
    witness_created = False
    try:
        snapshot_root.mkdir(parents=True)
        created = True
        stage_error = _stage_files(live_root, snapshot_root, data_files) or _stage_code(snapshot_root, code_files)
        if stage_error:
            return refuse(stage_error)
        before = verify_staged(snapshot_root, combined)
        result["staged_hash_before_producers"] = "match" if before is None else before
        if before:
            return refuse(before)
        if before_producers is not None:
            result["hooks_invoked"].append("before_producers")
            try:
                before_producers(snapshot_root)
            except Exception:
                return refuse("hook_failed")
            after_hook = verify_staged(snapshot_root, combined)
            result["staged_hash_before_producers"] = "match" if after_hook is None else after_hook
            if after_hook:
                return refuse(after_hook)
        witness_root.mkdir(parents=True)
        witness_created = True
        copy_error = _copy_frozen(snapshot_root, witness_root, combined)
        if copy_error:
            return refuse(copy_error)
        witness_before = verify_staged(witness_root, combined)
        if witness_before:
            return refuse(witness_before)

        counts = {"PermissionError": 0, "wrote": 0, "other": 0}
        stop = threading.Event()
        staged_paths = [
            snapshot_root / row["copy_path"]
            for row in combined
            if isinstance(row["copy_path"], str) and row["sha256"]
        ]
        threads: list[threading.Thread] = []
        if challenge_staged_writes:
            threads.append(_start_thread(_challenge, (staged_paths, stop, counts)))
        if concurrent_mutator is not None:
            threads.append(_start_thread(concurrent_mutator, (snapshot_root, stop)))
        try:
            bundle_code, bundle_reason = _run_child(
                snapshot_root,
                ["bundle", "--root", str(snapshot_root), "--out", str(outputs["bundle"])],
                stamp,
                deny,
                code_hashes,
                race_hold,
            )
        finally:
            stop.set()
            for thread in threads:
                thread.join(timeout=2)
            if threads:
                result["staged_write_challenger"] = dict(counts)
        result["bundle_returncode"] = bundle_code
        after_bundle_hash = verify_staged(snapshot_root, combined)
        result["staged_hash_after_bundle"] = "match" if after_bundle_hash is None else after_bundle_hash
        if counts.get("wrote"):
            return refuse("staged_write_succeeded")
        if after_bundle_hash:
            return refuse(after_bundle_hash)
        if bundle_reason:
            return refuse(bundle_reason)
        if bundle_code != 0 or not outputs["bundle"].is_file():
            return refuse("bundle_failed")
        bundle_payload = _load_json(outputs["bundle"])
        compared = lineage_comparison(data["lineage"], (bundle_payload or {}).get("input_lineage"))
        if compared:
            return refuse(f"lineage_{compared}")
        producer_bound = _binding(
            bundle_payload,
            relative="scripts/context_assembly.py",
            digest=code_hashes["scripts/context_assembly.py"],
            stamp=stamp,
        )
        if producer_bound:
            return refuse(producer_bound)
        if after_bundle is not None:
            result["hooks_invoked"].append("after_bundle")
            try:
                after_bundle(snapshot_root)
            except Exception:
                return refuse("hook_failed")
            between = verify_staged(snapshot_root, combined)
            result["staged_hash_after_bundle"] = "match" if between is None else between
            if between:
                return refuse(between)
            rebound = _binding(
                _load_json(outputs["bundle"]),
                relative="scripts/context_assembly.py",
                digest=code_hashes["scripts/context_assembly.py"],
                stamp=stamp,
            )
            if rebound:
                return refuse(rebound)
        result["citation_attempted"] = True
        stop = threading.Event()
        citation_threads: list[threading.Thread] = []
        if challenge_staged_writes:
            citation_threads.append(_start_thread(_challenge, (staged_paths, stop, counts)))
        try:
            citation_code, citation_reason = _run_child(
                snapshot_root,
                [
                    "citation",
                    "--root",
                    str(snapshot_root),
                    "--bundle-in",
                    str(outputs["bundle"]),
                    "--census-out",
                    str(outputs["census"]),
                    "--lookups-out",
                    str(outputs["lookups"]),
                    "--citation-out",
                    str(outputs["citation"]),
                ],
                stamp,
                deny,
                code_hashes,
                race_hold,
            )
        finally:
            stop.set()
            for thread in citation_threads:
                thread.join(timeout=2)
            if citation_threads:
                result["staged_write_challenger"] = dict(counts)
        result["citation_returncode"] = citation_code
        after_citation_hash = verify_staged(snapshot_root, combined)
        result["staged_hash_after_citation"] = "match" if after_citation_hash is None else after_citation_hash
        if after_citation is not None and outputs["citation"].is_file():
            result["hooks_invoked"].append("after_citation")
            try:
                after_citation(snapshot_root)
            except Exception:
                return refuse("hook_failed")
            hooked = verify_staged(snapshot_root, combined)
            result["staged_hash_after_citation"] = "match" if hooked is None else hooked
            if hooked:
                return refuse(hooked)
        if counts.get("wrote"):
            return refuse("staged_write_succeeded")
        if after_citation_hash and result["staged_hash_after_citation"] != "match":
            return refuse(result["staged_hash_after_citation"])
        if result["staged_hash_after_citation"] != "match":
            return refuse(result["staged_hash_after_citation"])
        if citation_reason:
            return refuse(citation_reason)
        if citation_code != 0 or not outputs["citation"].is_file():
            return refuse("citation_failed")
        citation_bound = _binding(
            _load_json(outputs["citation"]),
            relative="scripts/raw_census.py",
            digest=code_hashes["scripts/raw_census.py"],
            stamp=stamp,
        )
        if citation_bound:
            return refuse(citation_bound)
        binding = citation_binding(snapshot_root, outputs["citation"], outputs["bundle"])
        result["citation_binds"] = bool(binding["binds"])
        if not binding["binds"]:
            return refuse(binding["reason"] or "binding")

        witness_bundle_code, witness_bundle_reason = _run_child(
            witness_root,
            ["bundle", "--root", str(witness_root), "--out", str(witness_outputs["bundle"])],
            stamp,
            deny,
            code_hashes,
            None,
        )
        result["witness_bundle_returncode"] = witness_bundle_code
        if witness_bundle_reason or witness_bundle_code != 0:
            return refuse(witness_bundle_reason or "witness_failed")
        witness_citation_code, witness_citation_reason = _run_child(
            witness_root,
            [
                "citation",
                "--root",
                str(witness_root),
                "--bundle-in",
                str(witness_outputs["bundle"]),
                "--census-out",
                str(witness_outputs["census"]),
                "--lookups-out",
                str(witness_outputs["lookups"]),
                "--citation-out",
                str(witness_outputs["citation"]),
            ],
            stamp,
            deny,
            code_hashes,
            None,
        )
        result["witness_citation_returncode"] = witness_citation_code
        witness_hash = verify_staged(witness_root, combined)
        result["witness_staged_hash_after_citation"] = "match" if witness_hash is None else witness_hash
        primary_again = verify_staged(snapshot_root, combined)
        result["staged_hash_after_citation"] = "match" if primary_again is None else primary_again
        if witness_citation_reason or witness_citation_code != 0:
            return refuse(witness_citation_reason or "witness_failed")
        if witness_hash or primary_again:
            return refuse(witness_hash or primary_again or "staged_hash_mismatch")
        pairs = (
            ("bundle_sha256", "bundle_bytes", "witness_bundle_sha256", outputs["bundle"], witness_outputs["bundle"]),
            ("citation_sha256", "citation_bytes", "witness_citation_sha256", outputs["citation"], witness_outputs["citation"]),
            ("census_sha256", None, "witness_census_sha256", outputs["census"], witness_outputs["census"]),
            ("lookups_sha256", None, "witness_lookups_sha256", outputs["lookups"], witness_outputs["lookups"]),
        )
        matched = True
        for primary_key, size_key, witness_key, primary_path, witness_path in pairs:
            left = _identity(primary_path)
            right = _identity(witness_path)
            if left is None or right is None or left != right or primary_path.read_bytes() != witness_path.read_bytes():
                matched = False
            if left is not None:
                result[primary_key] = left[1]
                if size_key is not None:
                    result[size_key] = left[0]
            if right is not None:
                result[witness_key] = right[1]
        result["deterministic_bytes_observed"] = matched
        if not matched:
            return refuse("deterministic_bytes_mismatch")
        if _live_code_hashes(scripts) != result["producer_hashes_before"]:
            return refuse("producer_changed_during_run")
        selector_after = _sha256_file(selector)
        result["selector_sha256_after"] = selector_after
        if selector_after != result["selector_sha256_before"]:
            return refuse("selector_changed_during_run")
        bundle_record = inspect_artifact(outputs["bundle"], snapshot_root, kind="bundle")
        citation_record = inspect_artifact(outputs["citation"], snapshot_root, kind="citation")
        result["bundle_classification"] = bundle_record["classification"]
        result["citation_classification"] = citation_record["classification"]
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
            text = str(exc)
            return refuse("selection_ambiguous" if "ambiguous" in text else "selection_failed")
        try:
            select_current(records, kind="bundle", require_acceptance_safe=True)
            result["acceptance_probe"] = "selector_returned_without_raising"
        except SelectionError as exc:
            result["acceptance_probe"] = "refused"
            if "ambiguous" in str(exc) and bundle_record["classification"] == "CURRENT":
                return refuse("selection_ambiguous")
        if result["safe_for_acceptance"] is True and result["acceptance_probe"] != "selector_returned_without_raising":
            return refuse("acceptance_probe_failed")
        if result["safe_for_acceptance"] is not True and result["acceptance_probe"] != "refused":
            return refuse("acceptance_probe_failed")
        result["selection"] = {
            "bundle": selected_bundle["selected_path"],
            "citation": selected_citation["selected_path"],
        }
        result["acceptance_granted"] = False
        result["producer_hashes_after"] = _live_code_hashes(scripts)
        result["current_designation"] = "CURRENT"
        result["refusal_reason"] = None
        return result
    finally:
        if created and result["current_designation"] != "CURRENT" and result["bundle_returncode"] is None:
            _remove_tree(snapshot_root)
            created = False
        elif created and result["current_designation"] != "CURRENT":
            for kind, path in (("bundle", outputs["bundle"]), ("citation", outputs["citation"])):
                if path.is_file():
                    moved = _quarantine(path, snapshot_root, kind=kind)
                    if moved:
                        result["quarantined"].append(moved)
        if witness_created and result["current_designation"] != "CURRENT":
            if result["witness_bundle_returncode"] is None:
                _remove_tree(witness_root)
            else:
                for kind, path in (("bundle", witness_outputs["bundle"]), ("citation", witness_outputs["citation"])):
                    if path.is_file():
                        moved = _quarantine(path, witness_root, kind=kind)
                        if moved:
                            result["quarantined"].append(moved)


def write_result(path: Path, payload: dict[str, Any], *, live_root: Path) -> None:
    destination = Path(path).resolve()
    _reject_e16_output(destination, live_root)
    if destination.exists():
        raise SnapshotError("refusing to overwrite an existing result")
    destination.parent.mkdir(parents=True, exist_ok=True)
    encoded = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    destination.write_text(encoded, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Hermetic producer snapshot generation")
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
    result = run_hermetic_generation(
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
