#!/usr/bin/env python3
"""Execution 16 tests: hermetic producer code and declared-stamp determinism.

SYNTHETIC cases use a temporary root. A hook that edits a staged file in this
thread is a simulated race. A second thread that writes while the staged entry
point is a subprocess is a concurrent test of this workflow. Neither writes
the control-plane raw.md or the live producer files. A passing fixture race
does not prove live-source race protection.

LIVE cases read files already on disk and do not rewrite them.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

from artifact_inventory import SelectionError, inventory, select_current
from e16_invoke import DECLARED_ENV, guard_runtime
from hermetic_producer_snapshot import (
    BUNDLE_RELATIVE,
    CITATION_RELATIVE,
    SnapshotError,
    _child_env,
    run_hermetic_generation,
    write_result,
)
from test_execution_15 import make_fixture

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
SELECTOR_SHA256 = "3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a"
CONTEXT_SHA256 = "08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a"
CENSUS_SHA256 = "35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28"
CLAIMS_SHA256 = "c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae"
PARSE_SHA256 = "06104b3c088dcbbe6b92d31998d3d93fc60f85c23b318d672bf7b29f6d587307"
E14_ORCHESTRATOR_SHA256 = "0657e16ba7aca184b8ccf6d6560ac1ea37a9292f203676b7219c00cd551cab78"
E15_ORCHESTRATOR_SHA256 = "b1bfaff90a9957ce17099c15bc170b0c2df2b5b8b95fc96e176162129047b02d"
E15_TEST_SHA256 = "8274b296289f0af735e0ad45b95508b7b4350cdf3975220c0bb2a07de822b807"
E15_REPORT_PREFIX_SHA256 = "e728f2a38cc1ac8f3540ec4db17f51e2789f0dc55346a20faaa6fca4faabb4ec"
E14_BUNDLE = "06_eval/context_assembly/live_request_e14.json"
E14_CITATION = "06_eval/raw_census/live_citation_sample_e14.json"
STAMP = "2026-12-25T12:00:00+05:30"
HISTORICAL = {
    "06_eval/context_assembly/live_request_e06.json": (
        85463,
        "f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe",
    ),
    "06_eval/context_assembly/live_request_e14.json": (
        94359,
        "dd7113d6d7c17191de246b5bba02ecb9a0fb5e506a26a176422bc127fcb4f9a0",
    ),
    "06_eval/raw_census/live_citation_sample_e14.json": (
        9640,
        "a6266a02acb9253743347f8518774c75fea42b50197718a9306f2413f1bbd0b7",
    ),
    "06_eval/source_snapshots/e15_generation_result.json": (
        6772,
        "dac509aba99181f62aa46adbf3d8448bfecf267fb551c99e2316027d85da2869",
    ),
    "06_eval/source_snapshots/e15/ee633234abd0cf7d/06_eval/context_assembly/live_request_e15.json": (
        94394,
        "0993cfe180e3e702c192ed37fe6098298d699ca2ba547d33dd8b27741f3f1ab0",
    ),
    "06_eval/source_snapshots/e15/ee633234abd0cf7d/06_eval/raw_census/live_citation_sample_e15.json": (
        9675,
        "7196c4105ad6ca3873d45dcdda39b65cae6347a9ca43ad37417d0bd77e586f79",
    ),
}


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _snapshot_dir(live: Path, name: str) -> Path:
    return live / "06_eval" / "source_snapshots" / "e16" / name


def _run(live: Path, name: str, **kwargs):
    return run_hermetic_generation(
        live,
        snapshot_root=_snapshot_dir(live, name),
        generated_at=STAMP,
        **kwargs,
    )


def _mark(path: Path, text: bytes) -> None:
    path.chmod(0o644)
    path.write_bytes(path.read_bytes() + text)


class HermeticProducerTests(unittest.TestCase):
    def test_declared_environment_omits_pythonpath(self) -> None:
        env = _child_env(STAMP, SCRIPTS, {"scripts/e16_invoke.py": "ab" * 32}, None)
        self.assertNotIn("PYTHONPATH", env)
        self.assertEqual(env["PYTHONHASHSEED"], "0")
        self.assertEqual(env["E16_GENERATED_AT"], STAMP)
        self.assertEqual({key: env[key] for key in DECLARED_ENV}, DECLARED_ENV)

    def test_guard_refuses_the_live_scripts_directory(self) -> None:
        staged = Path("/tmp/e16-staged-not-live")
        self.assertEqual(
            guard_runtime([str(SCRIPTS)], dict(DECLARED_ENV), staged, SCRIPTS),
            "undeclared_live_source",
        )
        leaked = dict(DECLARED_ENV)
        leaked["PYTHONPATH"] = str(SCRIPTS)
        self.assertEqual(guard_runtime([], leaked, staged, SCRIPTS), "undeclared_live_source")
        self.assertIsNone(guard_runtime([str(staged)], dict(DECLARED_ENV), staged, SCRIPTS))

    def test_missing_producer_dependency_refuses_before_a_snapshot(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            code_root = Path(directory) / "code"
            code_root.mkdir()
            for relative in (
                "context_assembly.py",
                "raw_census.py",
                "l2_owner_index/parse_raw.py",
                "e16_invoke.py",
            ):
                source = SCRIPTS / relative
                destination = code_root / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(source.read_bytes())
            before = _sha(SCRIPTS / "evidence_claims.py")
            result = _run(live, "missing", code_root=code_root)
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertEqual(result["refusal_reason"], "missing_producer_dependency")
            self.assertIsNone(result["bundle_returncode"])
            self.assertFalse(_snapshot_dir(live, "missing").exists())
            self.assertEqual(_sha(SCRIPTS / "evidence_claims.py"), before)

    def test_simulated_dependency_change_skips_the_producers(self) -> None:
        """Simulated race: one thread changes the staged dependency before the process starts."""
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)

            def corrupt(staged: Path) -> None:
                _mark(staged / "scripts" / "evidence_claims.py", b"\n# changed dependency\n")

            result = _run(live, "changed", before_producers=corrupt)
            self.assertEqual(result["race_test_type"], "simulated_hook")
            self.assertEqual(result["bundle_returncode"], None)
            self.assertEqual(result["refusal_reason"], "staged_hash_mismatch")
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertFalse(_snapshot_dir(live, "changed").exists())

    def test_simulated_producer_change_between_bundle_and_citation(self) -> None:
        """Simulated race: the staged producer is edited in this thread between the two commands."""
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)

            def between(staged: Path) -> None:
                _mark(staged / "scripts" / "context_assembly.py", b"\n# between commands\n")

            result = _run(live, "between", after_bundle=between)
            self.assertEqual(result["race_test_type"], "simulated_hook")
            self.assertEqual(result["hooks_invoked"], ["after_bundle"])
            self.assertFalse(result["citation_attempted"])
            self.assertEqual(result["refusal_reason"], "staged_hash_mismatch")
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertNotEqual(result["bundle_classification"], "CURRENT")

    def test_parse_raw_changed_during_the_producer_process(self) -> None:
        """Concurrent race against this workflow's subprocess.

        The mutator is a second thread. The entry point is a separate process
        held inside the real invoker. The root is a fixture. This does not write
        the control-plane parse_raw.py, and it does not prove that the
        interpreter observed the new bytes mid-read.
        """
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            live_parse = _sha(SCRIPTS / "l2_owner_index" / "parse_raw.py")
            wrote = {"done": False}

            def mutator(staged: Path, stop: threading.Event) -> None:
                target = staged / "scripts" / "l2_owner_index" / "parse_raw.py"
                time.sleep(0.15)
                if stop.is_set():
                    return
                target.chmod(0o644)
                target.write_bytes(target.read_bytes() + b"\n# e16-race\n")
                wrote["done"] = True

            result = _run(live, "race", concurrent_mutator=mutator, race_hold=0.6)
            self.assertTrue(wrote["done"])
            self.assertEqual(result["race_test_type"], "concurrent_mutator")
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertEqual(result["refusal_reason"], "staged_hash_mismatch")
            self.assertFalse(result["citation_attempted"])
            staged_parse = _snapshot_dir(live, "race") / "scripts" / "l2_owner_index" / "parse_raw.py"
            self.assertIn(b"# e16-race\n", staged_parse.read_bytes())
            self.assertEqual(_sha(SCRIPTS / "l2_owner_index" / "parse_raw.py"), live_parse)
            records = inventory(_snapshot_dir(live, "race"))
            self.assertTrue(all(row["classification"] != "CURRENT" for row in records))

    def test_undeclared_live_source_does_not_satisfy_a_missing_module(self) -> None:
        """The live evidence_claims.py stays on disk. The child must not load it."""
        with tempfile.TemporaryDirectory() as directory:
            staged = Path(directory) / "scripts"
            staged.mkdir()
            snapshot = staged.parent
            for name in ("context_assembly.py", "raw_census.py", "e16_invoke.py"):
                shutil.copy(SCRIPTS / name, staged / name)
            parse_dest = staged / "l2_owner_index" / "parse_raw.py"
            parse_dest.parent.mkdir()
            shutil.copy(SCRIPTS / "l2_owner_index" / "parse_raw.py", parse_dest)
            manifest = {
                "scripts/context_assembly.py": _sha(staged / "context_assembly.py"),
                "scripts/raw_census.py": _sha(staged / "raw_census.py"),
                "scripts/evidence_claims.py": _sha(SCRIPTS / "evidence_claims.py"),
                "scripts/l2_owner_index/parse_raw.py": _sha(parse_dest),
                "scripts/e16_invoke.py": _sha(staged / "e16_invoke.py"),
            }
            bundle = snapshot / "06_eval" / "context_assembly" / "live_request_e16.json"
            env = _child_env(STAMP, SCRIPTS, manifest, None)
            completed = subprocess.run(
                [
                    sys.executable,
                    str(staged / "e16_invoke.py"),
                    "bundle",
                    "--root",
                    str(snapshot),
                    "--out",
                    str(bundle),
                ],
                cwd=str(staged),
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(completed.returncode, 0)
            self.assertIn("E16_REFUSAL missing_producer_dependency", completed.stderr)
            self.assertFalse(bundle.exists())
            env["PYTHONPATH"] = str(SCRIPTS)
            leaked = subprocess.run(
                [
                    sys.executable,
                    str(staged / "e16_invoke.py"),
                    "bundle",
                    "--root",
                    str(snapshot),
                    "--out",
                    str(bundle),
                ],
                cwd=str(staged),
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(leaked.returncode, 0)
            self.assertIn("E16_REFUSAL undeclared_live_source", leaked.stderr)
            self.assertFalse(bundle.exists())
            self.assertEqual(_sha(SCRIPTS / "evidence_claims.py"), CLAIMS_SHA256)

    def test_same_snapshot_and_stamp_are_byte_identical(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            result = _run(live, "bytes")
            self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
            self.assertTrue(result["deterministic_bytes_observed"])
            self.assertFalse(result["reproducible_build_proven"])
            self.assertTrue(result["traceability_is_not_reproducibility"])
            self.assertEqual(result["race_test_type"], "none")
            snapshot = _snapshot_dir(live, "bytes")
            witness = _snapshot_dir(live, "bytes-rerun")
            bundle = (snapshot / BUNDLE_RELATIVE).read_bytes()
            citation = (snapshot / CITATION_RELATIVE).read_bytes()
            self.assertEqual(bundle, (witness / BUNDLE_RELATIVE).read_bytes())
            self.assertEqual(citation, (witness / CITATION_RELATIVE).read_bytes())
            self.assertEqual(result["bundle_sha256"], result["witness_bundle_sha256"])
            self.assertEqual(result["citation_sha256"], result["witness_citation_sha256"])
            payload = json.loads(bundle)
            self.assertEqual(payload["producer_source_path"], "scripts/context_assembly.py")
            self.assertEqual(payload["generated_at"], STAMP)
            self.assertTrue(payload["traceability_is_not_reproducibility"])
            self.assertEqual(payload["producer_source_sha256"], CONTEXT_SHA256)
            self.assertEqual(result["live_inventory_promotion"], "not_performed")
            self.assertTrue(e16_names_absent(inventory(live)))

    def test_citation_binding_mismatch_refuses_current(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)

            def tamper(staged: Path) -> None:
                path = staged / CITATION_RELATIVE
                payload = json.loads(path.read_text(encoding="utf-8"))
                payload["source_bundle_sha256"] = "0" * 64
                path.write_text(json.dumps(payload), encoding="utf-8")

            result = _run(live, "bind", after_citation=tamper)
            self.assertEqual(result["race_test_type"], "simulated_hook")
            self.assertFalse(result["citation_binds"])
            self.assertEqual(result["refusal_reason"], "binding")
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertTrue(result["quarantined"])
            records = inventory(_snapshot_dir(live, "bind"))
            self.assertTrue(all(row["classification"] != "CURRENT" for row in records))

    def test_producer_binding_mismatch_refuses_current(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)

            def tamper(staged: Path) -> None:
                path = staged / BUNDLE_RELATIVE
                payload = json.loads(path.read_text(encoding="utf-8"))
                payload["producer_source_sha256"] = "0" * 64
                path.write_text(json.dumps(payload, sort_keys=True), encoding="utf-8")

            result = _run(live, "producer-bind", after_bundle=tamper)
            self.assertEqual(result["refusal_reason"], "producer_binding")
            self.assertFalse(result["citation_attempted"])
            self.assertEqual(result["current_designation"], "REFUSED")

    def test_staged_source_and_producer_mismatches_skip_the_producers(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)

            def corrupt_source(staged: Path) -> None:
                _mark(staged / "raw.md", b"\nstaged source\n")

            source = _run(live, "source", before_producers=corrupt_source)
            self.assertEqual(source["refusal_reason"], "staged_hash_mismatch")
            self.assertIsNone(source["bundle_returncode"])
            self.assertFalse(_snapshot_dir(live, "source").exists())

            def corrupt_producer(staged: Path) -> None:
                _mark(staged / "scripts" / "context_assembly.py", b"\n# staged producer\n")

            producer = _run(live, "producer", before_producers=corrupt_producer)
            self.assertEqual(producer["refusal_reason"], "staged_hash_mismatch")
            self.assertIsNone(producer["bundle_returncode"])
            self.assertEqual(_sha(SCRIPTS / "context_assembly.py"), CONTEXT_SHA256)

    def test_two_current_candidates_stay_ambiguous(self) -> None:
        with tempfile.TemporaryDirectory() as first_dir, tempfile.TemporaryDirectory() as second_dir:
            records = []
            for directory, name in ((first_dir, "one"), (second_dir, "two")):
                live = Path(directory)
                make_fixture(live)
                result = _run(live, name)
                self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
                records.extend(inventory(_snapshot_dir(live, name)))
            with self.assertRaises(SelectionError) as raised:
                select_current(records, kind="bundle")
            self.assertIn("ambiguous", str(raised.exception))
            with self.assertRaises(SelectionError) as raised_citation:
                select_current(records, kind="citation")
            self.assertIn("ambiguous", str(raised_citation.exception))

    def test_acceptance_refusal_when_checks_are_not_all_pass(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            result = _run(live, "accept")
            self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
            self.assertFalse(result["acceptance_granted"])
            self.assertFalse(result["safe_for_acceptance"])
            self.assertEqual(result["acceptance_probe"], "refused")
            self.assertTrue(any(state != "PASS" for state in result["bundle_check_states"].values()))
            records = inventory(_snapshot_dir(live, "accept"))
            with self.assertRaises(SelectionError) as raised:
                select_current(records, kind="bundle", require_acceptance_safe=True)
            self.assertIn("not safe for acceptance", str(raised.exception))
            self.assertNotIn("ambiguous", str(raised.exception))

    def test_append_challenge_is_a_lock_test_and_does_not_write(self) -> None:
        """Concurrent lock test. Mode 0444 rejects the append. This is not a mutation race."""
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)

            result = _run(live, "lock", challenge_staged_writes=True, race_hold=0.3)
            self.assertEqual(result["race_test_type"], "concurrent_append_lock")
            self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
            challenger = result["staged_write_challenger"]
            self.assertGreater(challenger["PermissionError"], 0)
            self.assertEqual(challenger["wrote"], 0)
            self.assertEqual(challenger["other"], 0)
            self.assertIn("control-plane raw.md", result["race_limitation"])

    def test_preflight_mismatch_and_a_second_snapshot_are_refused(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            refused = _run(live, "preflight", expected_lineage={"raw.md": "0" * 64})
            self.assertEqual(refused["refusal_reason"], "preflight_mismatch")
            self.assertFalse(_snapshot_dir(live, "preflight").exists())
            first = _run(live, "once")
            self.assertEqual(first["current_designation"], "CURRENT", first["refusal_reason"])
            again = _run(live, "once")
            self.assertEqual(again["refusal_reason"], "snapshot_exists")
            with self.assertRaises(SnapshotError):
                write_result(
                    live / "06_eval" / "context_assembly" / "live_request_e16.json",
                    {"ok": False},
                    live_root=live,
                )
            self.assertFalse((live / "06_eval" / "context_assembly" / "live_request_e16.json").exists())


def e16_names_absent(records: list[dict]) -> bool:
    names = {row["path"] for row in records}
    blocked = {
        BUNDLE_RELATIVE,
        CITATION_RELATIVE,
        "06_eval/context_assembly/live_request_e15.json",
        "06_eval/raw_census/live_citation_sample_e15.json",
    }
    return blocked.isdisjoint(names)


class LiveProtectionTests(unittest.TestCase):
    def test_historical_artifacts_and_producer_bytes(self) -> None:
        for relative, (size, digest) in HISTORICAL.items():
            path = ROOT / relative
            self.assertTrue(path.is_file(), relative)
            self.assertEqual(path.stat().st_size, size, relative)
            self.assertEqual(_sha(path), digest, relative)
        self.assertEqual(_sha(SCRIPTS / "artifact_inventory.py"), SELECTOR_SHA256)
        self.assertEqual(_sha(SCRIPTS / "context_assembly.py"), CONTEXT_SHA256)
        self.assertEqual(_sha(SCRIPTS / "raw_census.py"), CENSUS_SHA256)
        self.assertEqual(_sha(SCRIPTS / "evidence_claims.py"), CLAIMS_SHA256)
        self.assertEqual(_sha(SCRIPTS / "l2_owner_index" / "parse_raw.py"), PARSE_SHA256)
        self.assertEqual(_sha(SCRIPTS / "source_snapshot_generation.py"), E14_ORCHESTRATOR_SHA256)
        self.assertEqual(_sha(SCRIPTS / "immutable_source_snapshot.py"), E15_ORCHESTRATOR_SHA256)
        self.assertEqual(_sha(SCRIPTS / "test_execution_15.py"), E15_TEST_SHA256)
        report = (ROOT / "06_reports" / "2026-12-25_ULTIMATE_EVOLUTION_EXECUTION_15.md").read_bytes()
        prefix = report[: report.rfind(b"\nSeal of the bytes") + 1]
        self.assertEqual(hashlib.sha256(prefix).hexdigest(), E15_REPORT_PREFIX_SHA256)
        self.assertFalse((ROOT / "00_governance" / "OWNER_CONCERNS_AS_RULES_2026-12-13.md").exists())
        self.assertFalse((ROOT / "06_eval" / "drift_refusals").exists())

    def test_live_inventory_keeps_the_e14_pair_only(self) -> None:
        records = inventory(ROOT)
        for kind, relative in (("bundle", E14_BUNDLE), ("citation", E14_CITATION)):
            chosen = select_current(records, kind=kind)
            self.assertEqual(chosen["selected_path"], relative)
            self.assertFalse(chosen["acceptance_granted"])
            self.assertFalse(chosen["safe_for_acceptance"])
            with self.assertRaises(SelectionError) as raised:
                select_current(records, kind=kind, require_acceptance_safe=True)
            self.assertNotIn("ambiguous", str(raised.exception))
        self.assertTrue(e16_names_absent(records))
        self.assertEqual(_sha(SCRIPTS / "context_assembly.py"), CONTEXT_SHA256)


if __name__ == "__main__":
    unittest.main(verbosity=2)
