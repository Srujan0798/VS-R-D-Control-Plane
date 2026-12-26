#!/usr/bin/env python3
"""Staged entry point for Execution 16 producer runs.

The orchestrator copies this file into a snapshot and executes that copy.
Imports of the producers happen only after the staged directory is the code
path and the live scripts directory is absent from it. This file does not
edit the producers. The stamp is the value the parent declared.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from pathlib import Path

DECLARED_ENV = {
    "PYTHONHASHSEED": "0",
    "PYTHONNOUSERSITE": "1",
    "PYTHONSAFEPATH": "1",
    "PYTHONDONTWRITEBYTECODE": "1",
    "LC_ALL": "C",
    "LANG": "C",
}
REQUIRED_MODULES = {
    "context_assembly": "scripts/context_assembly.py",
    "raw_census": "scripts/raw_census.py",
    "evidence_claims": "scripts/evidence_claims.py",
}
PARSE_RAW_RELATIVE = "scripts/l2_owner_index/parse_raw.py"
PARSE_MODULE_NAMES = ("l2_owner_index_parse_raw", "raw_census_parse_raw")


def _contained(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError:
        return False
    return True


def guard_runtime(
    path_entries: list[str],
    environ: dict[str, str],
    staged: Path,
    deny: Path,
) -> str | None:
    """None when the process is allowed to import the staged producers.

    `PYTHONPATH`, an empty path entry, or any entry inside the live scripts
    directory is an undeclared live-source dependency. The declared runtime
    values have to match exactly.
    """
    if "PYTHONPATH" in environ:
        return "undeclared_live_source"
    for key, expected in DECLARED_ENV.items():
        if environ.get(key) != expected:
            return "runtime_env_mismatch"
    deny = deny.resolve()
    staged = staged.resolve()
    if staged == deny or _contained(staged, deny):
        return "undeclared_live_source"
    for entry in path_entries:
        if not entry:
            return "undeclared_live_source"
        try:
            resolved = Path(entry).resolve()
        except OSError:
            return "undeclared_live_source"
        if resolved == deny or _contained(resolved, deny):
            return "undeclared_live_source"
    return None


def _refuse(reason: str) -> None:
    sys.stderr.write(f"E16_REFUSAL {reason}\n")
    raise SystemExit(2)


def _manifest() -> dict[str, str]:
    raw = os.environ.get("E16_CODE_MANIFEST", "")
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        _refuse("missing_producer_dependency")
    if not isinstance(payload, dict) or not payload:
        _refuse("missing_producer_dependency")
    manifest: dict[str, str] = {}
    for key, value in payload.items():
        if not isinstance(key, str) or not isinstance(value, str) or len(value) != 64:
            _refuse("missing_producer_dependency")
        manifest[key] = value
    return manifest


def _verify_hashes(snapshot_root: Path, manifest: dict[str, str]) -> None:
    required = set(REQUIRED_MODULES.values()) | {PARSE_RAW_RELATIVE, "scripts/e16_invoke.py"}
    if not required.issubset(manifest):
        _refuse("missing_producer_dependency")
    for relative, digest in manifest.items():
        path = (snapshot_root / relative).resolve()
        if not _contained(path, snapshot_root) or not path.is_file():
            _refuse("missing_producer_dependency")
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            _refuse("staged_hash_mismatch")


def _bound_source(module: object, attribute: str) -> str | None:
    """File the producer actually executed. The loaders do not register a name."""
    bound = getattr(module, attribute, None)
    file_name = getattr(bound, "__file__", None)
    if isinstance(file_name, str):
        return file_name
    code = getattr(bound, "__code__", None)
    file_name = getattr(code, "co_filename", None)
    if isinstance(file_name, str):
        return file_name
    return None


def _verify_loaded(
    snapshot_root: Path,
    staged: Path,
    deny: Path,
    manifest: dict[str, str],
    context_assembly: object,
    raw_census: object,
) -> None:
    allowed = {(snapshot_root / relative).resolve() for relative in manifest}
    for name, relative in REQUIRED_MODULES.items():
        module = sys.modules.get(name)
        file_name = getattr(module, "__file__", None)
        if not isinstance(file_name, str):
            _refuse("missing_producer_dependency")
        if Path(file_name).resolve() != (snapshot_root / relative).resolve():
            _refuse("undeclared_live_source")
    expected_parse = (snapshot_root / PARSE_RAW_RELATIVE).resolve()
    bound_parse = (
        _bound_source(context_assembly, "parse_entries"),
        _bound_source(raw_census, "_PARSE_RAW") or _bound_source(raw_census, "parse_entries"),
    )
    for file_name in bound_parse:
        if file_name is None:
            _refuse("missing_producer_dependency")
        resolved = Path(file_name).resolve()
        if resolved == expected_parse:
            continue
        _refuse("undeclared_live_source" if resolved.is_file() else "missing_producer_dependency")
    for name in PARSE_MODULE_NAMES:
        module = sys.modules.get(name)
        if module is None:
            continue
        file_name = getattr(module, "__file__", None)
        if not isinstance(file_name, str) or Path(file_name).resolve() != expected_parse:
            _refuse("undeclared_live_source")
    deny = deny.resolve()
    for module in sys.modules.values():
        file_name = getattr(module, "__file__", None)
        if not isinstance(file_name, str):
            continue
        if file_name.endswith(".pyc"):
            _refuse("undeclared_staged_dependency")
        resolved = Path(file_name).resolve()
        if resolved == deny or _contained(resolved, deny):
            _refuse("undeclared_live_source")
        if _contained(resolved, staged) and resolved not in allowed:
            _refuse("undeclared_staged_dependency")


def _prepare() -> tuple[Path, Path, str, dict[str, str]]:
    staged = Path(__file__).resolve().parent
    snapshot_root = staged.parent
    deny_raw = os.environ.get("E16_DENY_SCRIPTS", "")
    if not deny_raw:
        _refuse("undeclared_live_source")
    deny = Path(deny_raw).resolve()
    reason = guard_runtime(list(sys.path), dict(os.environ), staged, deny)
    if reason:
        _refuse(reason)
    kept: list[str] = []
    for entry in sys.path:
        if Path(entry).resolve() == staged:
            continue
        kept.append(entry)
    sys.path[:] = [str(staged), *kept]
    manifest = _manifest()
    _verify_hashes(snapshot_root, manifest)
    stamp = os.environ.get("E16_GENERATED_AT", "")
    if not stamp:
        _refuse("stamp_rejected")
    return snapshot_root, deny, stamp, manifest


def _import_producers(snapshot_root: Path, deny: Path, manifest: dict[str, str]):
    try:
        import context_assembly
        import evidence_claims
        import raw_census
    except ModuleNotFoundError:
        _refuse("missing_producer_dependency")
    except ImportError:
        _refuse("missing_producer_dependency")
    _verify_loaded(snapshot_root, snapshot_root / "scripts", deny, manifest, context_assembly, raw_census)
    return context_assembly, raw_census


def _hold() -> None:
    raw = os.environ.get("E16_RACE_HOLD")
    if raw is None:
        return
    try:
        delay = float(raw)
    except ValueError:
        _refuse("runtime_env_mismatch")
    if delay < 0 or delay > 2:
        _refuse("runtime_env_mismatch")
    time.sleep(delay)


def _emit_bundle(root: Path, out: Path, stamp: str) -> None:
    context_assembly, _raw_census = _import_producers(
        root,
        Path(os.environ["E16_DENY_SCRIPTS"]).resolve(),
        _manifest(),
    )
    allowed = (root / "06_eval" / "context_assembly").resolve()
    destination = out.resolve()
    if destination.parent != allowed or destination.suffix != ".json" or destination.exists():
        _refuse("output_rejected")
    _hold()
    try:
        payload = context_assembly.emit_traced_bundle(root, generated_at=stamp)
    except context_assembly.AssemblyError:
        _refuse("producer_failed")
    encoded = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        _refuse("output_rejected")
    destination.write_text(encoded, encoding="utf-8")


def _emit_citation(root: Path, bundle: Path, census: Path, lookups: Path, citation: Path, stamp: str) -> None:
    _context_assembly, raw_census = _import_producers(
        root,
        Path(os.environ["E16_DENY_SCRIPTS"]).resolve(),
        _manifest(),
    )
    _hold()
    try:
        sample = raw_census.build_traced_citation_from_bundle_file(
            bundle,
            root=root,
            fixture="LIVE",
            generated_at=stamp,
        )
        census_payload, lookup_payload = raw_census.live_outputs(root)
        raw_census.write_public_json(census, census_payload, root=root)
        raw_census.write_public_json(lookups, lookup_payload, root=root)
        raw_census.write_public_json(citation, sample, root=root)
    except raw_census.CensusError:
        _refuse("producer_failed")
    except Exception:
        _refuse("producer_failed")


def main() -> None:
    snapshot_root, _deny, stamp, _manifest_value = _prepare()
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    if command == "bundle" and len(sys.argv) == 6 and sys.argv[2] == "--root" and sys.argv[4] == "--out":
        root = Path(sys.argv[3]).resolve()
        if root != snapshot_root:
            _refuse("output_rejected")
        _emit_bundle(root, Path(sys.argv[5]), stamp)
    elif (
        command == "citation"
        and len(sys.argv) == 12
        and sys.argv[2] == "--root"
        and sys.argv[4] == "--bundle-in"
        and sys.argv[6] == "--census-out"
        and sys.argv[8] == "--lookups-out"
        and sys.argv[10] == "--citation-out"
    ):
        root = Path(sys.argv[3]).resolve()
        if root != snapshot_root:
            _refuse("output_rejected")
        _emit_citation(
            root,
            Path(sys.argv[5]),
            Path(sys.argv[7]),
            Path(sys.argv[9]),
            Path(sys.argv[11]),
            stamp,
        )
    else:
        _refuse("output_rejected")
    sys.stdout.write(f"E16_STATUS ok python={sys.version.split()[0]}\n")


if __name__ == "__main__":
    main()
