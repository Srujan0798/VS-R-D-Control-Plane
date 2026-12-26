#!/usr/bin/env python3
"""Execution 15 tests: immutable staged inputs and race-safe generation.

SYNTHETIC cases use a temporary root and the standard producer commands.
A hook that changes a fixture in this thread, before or between those
commands, is a simulated race. A test that appends from a second thread
while the producer is a separate process is a concurrent-write test.
Neither test writes the control-plane raw.md.

LIVE cases read files already on disk and do not rewrite them.
"""
from __future__ import annotations

import hashlib
import json
import tempfile
import threading
import time
import unittest
from pathlib import Path

from artifact_inventory import SelectionError, inventory, select_current
from immutable_source_snapshot import (
    BUNDLE_RELATIVE,
    CITATION_RELATIVE,
    SnapshotError,
    capture_assembly_manifest,
    run_immutable_generation,
    verify_staged,
    write_result,
)
from source_snapshot_generation import default_bundle_invoker, default_citation_invoker

ROOT = Path(__file__).resolve().parents[1]
SELECTOR_SHA256 = "3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a"
CONTEXT_SHA256 = "08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a"
CENSUS_SHA256 = "35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28"
ORCHESTRATOR_SHA256 = "0657e16ba7aca184b8ccf6d6560ac1ea37a9292f203676b7219c00cd551cab78"
E14_BUNDLE = "06_eval/context_assembly/live_request_e14.json"
E14_CITATION = "06_eval/raw_census/live_citation_sample_e14.json"
HISTORICAL = {
    "06_eval/context_assembly/live_request_e06.json": (
        85463,
        "f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe",
    ),
    "06_eval/context_assembly/live_request_e07.json": (
        92661,
        "7f1675618f3974f113ad4d8e0d75806c3aceecfbc575473211e45f2e15aef017",
    ),
    "06_eval/context_assembly/live_request_e10.json": (
        92661,
        "3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00",
    ),
    "06_eval/context_assembly/e12/live_request_e12.json": (
        94359,
        "9de37472309526687d04dd997edc328d1041cf716daea9c86d433fdb5781b88a",
    ),
    "06_eval/context_assembly/live_request_e13.json": (
        94359,
        "5ab1efc9c197d1ad10af87edee034a415eac7776090a52737a5efa528edadeda",
    ),
    "06_eval/context_assembly/live_request_e14.json": (
        94359,
        "dd7113d6d7c17191de246b5bba02ecb9a0fb5e506a26a176422bc127fcb4f9a0",
    ),
    "06_eval/raw_census/live_citation_sample_e10.json": (
        9018,
        "f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003",
    ),
    "06_eval/raw_census/e12_citation_sample.json": (
        9648,
        "ce390a684510d0ba37853b8ef59b0a4b40607936a3d73fdfaa3b0a62957d654f",
    ),
    "06_eval/raw_census/live_citation_sample_e13.json": (
        9640,
        "d9716b764ee14d76e632a40c8f805a499b69a66bfab9e1db8ce2f9c6dd0bc34a",
    ),
    "06_eval/raw_census/live_citation_sample_e14.json": (
        9640,
        "a6266a02acb9253743347f8518774c75fea42b50197718a9306f2413f1bbd0b7",
    ),
    "06_eval/raw_census/e13_census.json": (
        8970,
        "d352d9287bee1c14b5272d7e585d5a89445bfc0aa70d85037ae035bfafa19188",
    ),
    "06_eval/raw_census/e13_lookups.json": (
        11974,
        "e01ab036315e77f185c2d3bd861214b0677772a5a35e555ac346ddb26bed2b50",
    ),
    "06_eval/raw_census/e14_census.json": (
        8970,
        "591ebc458a3e1c8b9b7dd7dee12fcbb610f44d8d5fb1f8f7cc53cf6c7d92df28",
    ),
    "06_eval/raw_census/e14_lookups.json": (
        11974,
        "36ea70ecf800a00cc5a21956ea636d9d80f70da3fc2b58b5b06f35034dbd8a24",
    ),
    "06_eval/source_snapshots/e14_generation_result.json": (
        6493,
        "2e877ee9a989fa60efb05dc3a27e9b55d880f06b8049275ea35c73d9aa5b20d4",
    ),
}


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _lines(count: int, label: str) -> str:
    return "\n".join(f"{label} {number}" for number in range(1, count + 1)) + "\n"


def _raw_text() -> str:
    return "\n".join(f"raw line {number}" for number in range(1, 12)) + "\n"


def make_fixture(root: Path) -> None:
    """Small stand-in tree. It is not the control-plane raw log."""
    (root / "01_portfolio").mkdir(parents=True)
    (root / "scripts").mkdir()
    (root / "09_hack7_adaptation").mkdir()
    (root / "00_SOURCE_VAULT").mkdir()
    (root / "06_eval" / "evidence_claims").mkdir(parents=True)
    raw = _raw_text()
    (root / "01_portfolio" / "L2_ACTIVE_ORDER.md").write_text(
        _lines(20, "order") + "No agent sends once.\n",
        encoding="utf-8",
    )
    (root / "01_portfolio" / "OWNER_INSTRUCTION_REGISTER.md").write_text(
        _lines(25, "register"),
        encoding="utf-8",
    )
    (root / "raw.md").write_text(raw, encoding="utf-8")
    (root / "scripts" / "execution_gate.py").write_text(_lines(25, "gate"), encoding="utf-8")
    (root / "09_hack7_adaptation" / "SOUTH_HACK7_ACCEPTANCE_GATE.md").write_text(
        "\n".join(f"- [ ] item {number}" for number in range(1, 21)) + "\n",
        encoding="utf-8",
    )
    (root / "01_portfolio" / "portfolio_state.yaml").write_text(
        _lines(45, "portfolio"),
        encoding="utf-8",
    )
    (root / "00_SOURCE_VAULT" / "00_INDEX.md").write_text("# index\n", encoding="utf-8")
    claim = {
        "claim_id": "snap-raw.md",
        "evidence_path": "raw.md",
        "evidence_sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
        "evidence_bytes": len(raw.encode("utf-8")),
        "claimed_missing": False,
        "label": "synthetic",
        "statement": "synthetic claim",
    }
    (root / "06_eval" / "evidence_claims" / "claims.jsonl").write_text(
        json.dumps(claim) + "\n",
        encoding="utf-8",
    )


def _snapshot_dir(live: Path, name: str) -> Path:
    return live / "06_eval" / "source_snapshots" / "e15" / name


def _raw_row(result: dict) -> dict:
    return next(row for row in result["lineage"] if row["path"] == "raw.md")


class ImmutableSnapshotTests(unittest.TestCase):
    def test_staged_hashes_match_the_capture(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            snapshot = _snapshot_dir(live, "match")
            original = _sha(live / "raw.md")
            result = run_immutable_generation(live, snapshot_root=snapshot)
            self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
            self.assertEqual(result["staged_hash_before_producers"], "match")
            self.assertEqual(result["staged_hash_after_bundle"], "match")
            self.assertEqual(result["staged_hash_after_citation"], "match")
            self.assertIsNone(verify_staged(snapshot, capture_assembly_manifest(live)["files"]))
            self.assertEqual(_sha(snapshot / "raw.md"), original)
            self.assertEqual(_raw_row(result)["sha256"], original)
            self.assertTrue(result["traceability_is_not_reproducibility"])
            self.assertFalse(result["reproducible_build_proven"])
            self.assertEqual(result["live_inventory_promotion"], "not_performed")

    def test_simulated_live_edit_during_producer_does_not_change_staged_bytes(self) -> None:
        """Simulated race: the edit runs in this thread before the producer returns."""
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            snapshot = _snapshot_dir(live, "simulated")
            original = _sha(live / "raw.md")
            calls = {"bundle": 0}

            def before_producers(_snapshot: Path) -> None:
                handle = (live / "raw.md").open("a", encoding="utf-8")
                handle.write("simulated live edit\n")
                handle.close()

            def bundle(root: Path, bundle_out: Path) -> int:
                calls["bundle"] += 1
                self.assertNotEqual(_sha(live / "raw.md"), original)
                self.assertEqual(_sha(root / "raw.md"), original)
                return default_bundle_invoker(root, bundle_out)

            result = run_immutable_generation(
                live,
                snapshot_root=snapshot,
                before_producers=before_producers,
                bundle_invoker=bundle,
            )
            self.assertEqual(calls["bundle"], 1)
            self.assertEqual(result["hooks_invoked"], ["before_producers"])
            self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
            self.assertEqual(_sha(snapshot / "raw.md"), original)
            self.assertEqual(_raw_row(result)["sha256"], original)
            self.assertNotEqual(_sha(live / "raw.md"), original)
            bundle_payload = json.loads((snapshot / BUNDLE_RELATIVE).read_text(encoding="utf-8"))
            recorded = next(row for row in bundle_payload["input_lineage"] if row["path"] == "raw.md")
            self.assertEqual(recorded["sha256"], original)

    def test_concurrent_write_to_live_source_during_producer_process(self) -> None:
        """Concurrent race: a second thread writes the live fixture while a process reads the snapshot."""
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            snapshot = _snapshot_dir(live, "concurrent")
            original = _sha(live / "raw.md")
            original_size = (live / "raw.md").stat().st_size
            started = threading.Event()
            stop = threading.Event()
            overlapped = {"writes": 0}

            def writer() -> None:
                while not stop.is_set():
                    if started.is_set():
                        with (live / "raw.md").open("ab") as handle:
                            handle.write(b"x")
                        overlapped["writes"] += 1
                    else:
                        time.sleep(0.01)

            def bundle(root: Path, bundle_out: Path) -> int:
                started.set()
                time.sleep(0.3)
                return default_bundle_invoker(root, bundle_out)

            thread = threading.Thread(target=writer)
            thread.start()
            try:
                result = run_immutable_generation(
                    live,
                    snapshot_root=snapshot,
                    bundle_invoker=bundle,
                )
            finally:
                stop.set()
                thread.join(timeout=2)
            self.assertGreater(overlapped["writes"], 0)
            self.assertGreater((live / "raw.md").stat().st_size, original_size)
            self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
            self.assertEqual(_sha(snapshot / "raw.md"), original)
            self.assertEqual(_raw_row(result)["sha256"], original)
            self.assertNotEqual(_sha(live / "raw.md"), original)

    def test_simulated_edit_after_bundle_and_before_citation_keeps_the_binding(self) -> None:
        """Simulated race: the live file changes only in the gap between the two commands."""
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            snapshot = _snapshot_dir(live, "between")
            original = _sha(live / "raw.md")

            def after_bundle(_snapshot: Path) -> None:
                with (live / "raw.md").open("a", encoding="utf-8") as handle:
                    handle.write("after bundle\n")

            result = run_immutable_generation(
                live,
                snapshot_root=snapshot,
                after_bundle=after_bundle,
            )
            self.assertEqual(result["hooks_invoked"], ["after_bundle"])
            self.assertTrue(result["citation_binds"], result["refusal_reason"])
            self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
            self.assertEqual(_sha(snapshot / "raw.md"), original)
            citation = json.loads((snapshot / CITATION_RELATIVE).read_text(encoding="utf-8"))
            self.assertEqual(citation["source_bundle_path"], BUNDLE_RELATIVE)
            self.assertEqual(citation["source_bundle_sha256"], _sha(snapshot / BUNDLE_RELATIVE))

    def test_staged_mismatch_refuses_current_and_skips_the_producers(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            snapshot = _snapshot_dir(live, "mismatch")
            calls = {"bundle": 0}

            def corrupt(staged: Path) -> None:
                target = staged / "raw.md"
                target.chmod(0o644)
                target.write_bytes(target.read_bytes() + b"\nstaged mismatch\n")

            def bundle(root: Path, bundle_out: Path) -> int:
                calls["bundle"] += 1
                return default_bundle_invoker(root, bundle_out)

            result = run_immutable_generation(
                live,
                snapshot_root=snapshot,
                before_producers=corrupt,
                bundle_invoker=bundle,
            )
            self.assertEqual(calls["bundle"], 0)
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertEqual(result["refusal_reason"], "staged_hash_mismatch")
            self.assertNotEqual(result["bundle_classification"], "CURRENT")
            self.assertFalse(snapshot.exists())

    def test_missing_staged_input_refuses_current(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            snapshot = _snapshot_dir(live, "missing")

            def remove(staged: Path) -> None:
                target = staged / "raw.md"
                target.chmod(0o644)
                target.unlink()

            result = run_immutable_generation(live, snapshot_root=snapshot, before_producers=remove)
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertEqual(result["refusal_reason"], "missing_staged_input")
            self.assertIsNone(result["bundle_returncode"])

    def test_citation_must_bind_the_exact_bundle(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            snapshot = _snapshot_dir(live, "bind")

            def tamper(staged: Path) -> None:
                path = staged / CITATION_RELATIVE
                payload = json.loads(path.read_text(encoding="utf-8"))
                payload["source_bundle_sha256"] = "0" * 64
                path.write_text(json.dumps(payload), encoding="utf-8")

            result = run_immutable_generation(live, snapshot_root=snapshot, after_citation=tamper)
            self.assertFalse(result["citation_binds"])
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertEqual(result["refusal_reason"], "binding")
            self.assertTrue(result["quarantined"])
            records = inventory(snapshot)
            self.assertTrue(all(row["classification"] != "CURRENT" for row in records))

    def test_staged_write_during_producer_is_rejected(self) -> None:
        """Concurrent attempt on the staged file. The file mode rejects the append."""
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            snapshot = _snapshot_dir(live, "locked")

            def bundle(root: Path, bundle_out: Path) -> int:
                time.sleep(0.3)
                return default_bundle_invoker(root, bundle_out)

            result = run_immutable_generation(
                live,
                snapshot_root=snapshot,
                bundle_invoker=bundle,
                citation_invoker=default_citation_invoker,
                challenge_staged_writes=True,
            )
            self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
            challenger = result["staged_write_challenger"]
            self.assertGreater(challenger["PermissionError"], 0)
            self.assertEqual(challenger["wrote"], 0)

    def test_two_current_candidates_stay_ambiguous(self) -> None:
        with tempfile.TemporaryDirectory() as first_dir, tempfile.TemporaryDirectory() as second_dir:
            records = []
            for directory, name in ((first_dir, "one"), (second_dir, "two")):
                live = Path(directory)
                make_fixture(live)
                snapshot = _snapshot_dir(live, name)
                result = run_immutable_generation(live, snapshot_root=snapshot)
                self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
                records.extend(inventory(snapshot))
            with self.assertRaises(SelectionError) as raised:
                select_current(records, kind="bundle")
            self.assertIn("ambiguous", str(raised.exception))
            with self.assertRaises(SelectionError) as raised_citation:
                select_current(records, kind="citation")
            self.assertIn("ambiguous", str(raised_citation.exception))

    def test_acceptance_refusal_stays_intact(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            snapshot = _snapshot_dir(live, "accept")
            result = run_immutable_generation(live, snapshot_root=snapshot)
            self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
            self.assertFalse(result["acceptance_granted"])
            self.assertFalse(result["safe_for_acceptance"])
            self.assertEqual(result["acceptance_probe"], "refused")
            records = inventory(snapshot)
            chosen = select_current(records, kind="bundle")
            self.assertFalse(chosen["acceptance_granted"])
            with self.assertRaises(SelectionError) as raised:
                select_current(records, kind="bundle", require_acceptance_safe=True)
            self.assertIn("not safe for acceptance", str(raised.exception))

    def test_pair_stays_outside_the_live_inventory_and_a_second_snapshot_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            snapshot = _snapshot_dir(live, "place")
            result = run_immutable_generation(live, snapshot_root=snapshot)
            self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
            names = {row["path"] for row in inventory(live)}
            self.assertNotIn(BUNDLE_RELATIVE, names)
            self.assertNotIn(CITATION_RELATIVE, names)
            self.assertIn(BUNDLE_RELATIVE, {row["path"] for row in inventory(snapshot)})
            with self.assertRaises(SnapshotError):
                write_result(
                    live / "06_eval" / "context_assembly" / "live_request_e15.json",
                    {"ok": False},
                    live_root=live,
                )
            self.assertFalse((live / "06_eval" / "context_assembly" / "live_request_e15.json").exists())
            again = run_immutable_generation(live, snapshot_root=snapshot)
            self.assertEqual(again["current_designation"], "REFUSED")
            self.assertEqual(again["refusal_reason"], "snapshot_exists")

    def test_preflight_mismatch_refuses_before_staging(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            live = Path(directory)
            make_fixture(live)
            snapshot = _snapshot_dir(live, "preflight")
            result = run_immutable_generation(
                live,
                snapshot_root=snapshot,
                expected_lineage={"raw.md": "0" * 64},
            )
            self.assertEqual(result["refusal_reason"], "preflight_mismatch")
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertFalse(snapshot.exists())


class LiveProtectionTests(unittest.TestCase):
    def test_historical_artifacts_and_producers_keep_their_bytes(self) -> None:
        for relative, (size, digest) in HISTORICAL.items():
            path = ROOT / relative
            self.assertTrue(path.is_file(), relative)
            self.assertEqual(path.stat().st_size, size, relative)
            self.assertEqual(_sha(path), digest, relative)
        self.assertEqual(_sha(ROOT / "scripts" / "artifact_inventory.py"), SELECTOR_SHA256)
        self.assertEqual(_sha(ROOT / "scripts" / "context_assembly.py"), CONTEXT_SHA256)
        self.assertEqual(_sha(ROOT / "scripts" / "raw_census.py"), CENSUS_SHA256)
        self.assertEqual(_sha(ROOT / "scripts" / "source_snapshot_generation.py"), ORCHESTRATOR_SHA256)

    def test_live_e14_pair_remains_the_single_current_pair(self) -> None:
        records = inventory(ROOT)
        for kind, relative in (("bundle", E14_BUNDLE), ("citation", E14_CITATION)):
            chosen = select_current(records, kind=kind)
            self.assertEqual(chosen["selected_path"], relative)
            self.assertFalse(chosen["acceptance_granted"])
            self.assertFalse(chosen["safe_for_acceptance"])
            with self.assertRaises(SelectionError):
                select_current(records, kind=kind, require_acceptance_safe=True)
        e15_names = {
            "06_eval/context_assembly/live_request_e15.json",
            "06_eval/raw_census/live_citation_sample_e15.json",
        }
        self.assertTrue(e15_names.isdisjoint({row["path"] for row in records}))


if __name__ == "__main__":
    unittest.main(verbosity=2)
