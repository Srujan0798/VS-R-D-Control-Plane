#!/usr/bin/env python3
"""Execution 14 tests: source-snapshot generation and pair designation.

SYNTHETIC cases use a temporary root and the standard command functions.
The drift hooks change a fixture source around those commands. They do not
interleave a write into a producer's read of the live raw log. LIVE cases
read files already on disk and do not rewrite them.
"""
from __future__ import annotations

import hashlib
import inspect
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from artifact_inventory import (
    SelectionError,
    inspect_artifact,
    inventory,
    select_current,
)
from context_assembly import (
    CONCERNS_PATH,
    SCHEMA,
    SOURCE_ORDER_PATH,
    attach_producer_provenance,
    build_live_request,
)
from source_snapshot_generation import (
    LINEAGE_RELATIVE_PATHS,
    SnapshotError,
    capture_source_snapshot,
    citation_binding,
    lineage_comparison,
    lineage_defect,
    run_drift_safe_generation,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE_TEXT = "synthetic source line\n"
SELECTOR_SHA256 = "3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a"
E13_BUNDLE = "06_eval/context_assembly/live_request_e13.json"
E13_CITATION = "06_eval/raw_census/live_citation_sample_e13.json"
E14_BUNDLE = "06_eval/context_assembly/live_request_e14.json"
E14_CITATION = "06_eval/raw_census/live_citation_sample_e14.json"
E14_CENSUS = "06_eval/raw_census/e14_census.json"
E14_LOOKUPS = "06_eval/raw_census/e14_lookups.json"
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
    "06_eval/raw_census/e13_census.json": (
        8970,
        "d352d9287bee1c14b5272d7e585d5a89445bfc0aa70d85037ae035bfafa19188",
    ),
    "06_eval/raw_census/e13_lookups.json": (
        11974,
        "e01ab036315e77f185c2d3bd861214b0677772a5a35e555ac346ddb26bed2b50",
    ),
}


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _request(root: Path) -> dict:
    source = root / "raw.md"
    present = source.is_file()
    digest = _sha(source) if present else None
    return {
        "query": "synthetic snapshot query",
        "project": "control_plane",
        "fixture_label": "SYNTHETIC",
        "source_integrity": capture_source_snapshot(root),
        "records": [{
            "record_id": "owner-1",
            "kind": "OWNER_STATED",
            "role": "instruction",
            "text": "Do not send the zip until the owner approves.",
            "project": None,
            "force": True,
            "fixture": "SYNTHETIC",
            "provenance": {
                "path": "raw.md",
                "sha256": digest,
                "byte_size": source.stat().st_size if present else None,
                "line_start": 1,
                "line_end": 1,
                "section": "synthetic",
                "missing": not present,
            },
        }],
    }


def _bundle_invoker(root: Path, bundle_out: Path) -> int:
    argv = ["context_assembly.py", "--root", str(root), "--out", str(bundle_out)]
    with (
        patch("context_assembly.build_live_request", _request),
        patch.object(sys, "argv", argv),
    ):
        from context_assembly import main
        main()
    return 0


def _citation_invoker(
    root: Path,
    bundle_out: Path,
    census_out: Path,
    lookups_out: Path,
    citation_out: Path,
) -> int:
    census = {
        "body_included": False,
        "fixture": "SYNTHETIC",
        "counts": {"O": 1, "A": 0, "S": 0, "recognized_records": 1},
    }
    lookups = {"body_included": False, "lookups": []}
    argv = [
        "raw_census.py",
        "--root", str(root),
        "--bundle-in", str(bundle_out),
        "--census-out", str(census_out),
        "--lookups-out", str(lookups_out),
        "--citation-out", str(citation_out),
    ]
    with (
        patch("raw_census.live_outputs", return_value=(census, lookups)),
        patch.object(sys, "argv", argv),
    ):
        from raw_census import main
        main()
    return 0


class Fixture:
    def __init__(self, directory: str) -> None:
        self.root = Path(directory)
        self.bundle = self.root / E14_BUNDLE
        self.census = self.root / E14_CENSUS
        self.lookups = self.root / E14_LOOKUPS
        self.citation = self.root / E14_CITATION
        self.historical = self.root / "06_eval" / "context_assembly" / "live_request_e10.json"
        self.historical.parent.mkdir(parents=True)
        self.historical.write_bytes(b"historical-e10-bytes\n")
        (self.root / "raw.md").write_text(SOURCE_TEXT, encoding="utf-8")
        self.citation_calls = 0

    def run(self, **kwargs):
        def citation(*args):
            self.citation_calls += 1
            return _citation_invoker(*args)

        return run_drift_safe_generation(
            self.root,
            bundle_out=self.bundle,
            census_out=self.census,
            lookups_out=self.lookups,
            citation_out=self.citation,
            bundle_invoker=kwargs.pop("bundle_invoker", _bundle_invoker),
            citation_invoker=kwargs.pop("citation_invoker", citation),
            **kwargs,
        )


class SnapshotGenerationTests(unittest.TestCase):
    def test_snapshot_paths_match_the_producer(self) -> None:
        source = inspect.getsource(build_live_request)
        constant_paths = {str(SOURCE_ORDER_PATH), str(CONCERNS_PATH)}
        for relative in LINEAGE_RELATIVE_PATHS:
            if relative in constant_paths:
                continue
            self.assertIn(f'"{relative}"', source)
        self.assertIn("SOURCE_ORDER_PATH", source)
        self.assertIn("CONCERNS_PATH", source)
        self.assertEqual(len(LINEAGE_RELATIVE_PATHS), 8)
        self.assertEqual(len(constant_paths), 2)

    def test_standard_cli_designates_one_pair_and_binds_the_citation(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            result = fixture.run()
            self.assertEqual(result["current_designation"], "CURRENT", result["refusal_reason"])
            self.assertTrue(result["snapshot_consistent"])
            self.assertEqual(result["snapshot_before"], result["snapshot_after_bundle"])
            self.assertEqual(result["snapshot_before"], result["snapshot_after_citation"])
            self.assertTrue(result["citation_binds"])
            self.assertEqual(result["bundle_returncode"], 0)
            self.assertEqual(result["citation_returncode"], 0)
            self.assertEqual(result["acceptance_probe"], "refused")
            self.assertFalse(result["acceptance_granted"])
            bundle = json.loads(fixture.bundle.read_text(encoding="utf-8"))
            citation = json.loads(fixture.citation.read_text(encoding="utf-8"))
            self.assertEqual(bundle["produced_by"], "context_assembly.emit_traced_bundle")
            self.assertEqual(
                citation["produced_by"],
                "raw_census.build_traced_citation_from_bundle_file",
            )
            self.assertTrue(bundle["traceability_is_not_reproducibility"])
            self.assertTrue(citation["traceability_is_not_reproducibility"])
            self.assertEqual(bundle["input_lineage"], result["snapshot_before"])
            binding = citation_binding(fixture.root, fixture.citation, fixture.bundle)
            self.assertTrue(binding["binds"])
            self.assertEqual(citation["source_bundle_path"], E14_BUNDLE)
            self.assertEqual(citation["source_bundle_schema"], SCHEMA)
            self.assertEqual(citation["source_bundle_sha256"], _sha(fixture.bundle))
            self.assertEqual(citation["schema"], "raw-oid-citation-sample-2")
            names = {row["path"] for row in inventory(fixture.root)}
            self.assertIn(E14_BUNDLE, names)
            self.assertIn(E14_CITATION, names)
            self.assertNotIn(E14_CENSUS, names)
            self.assertNotIn(E14_LOOKUPS, names)
            chosen = select_current(inventory(fixture.root), kind="bundle")
            cited = select_current(inventory(fixture.root), kind="citation")
            self.assertEqual(chosen["selected_path"], E14_BUNDLE)
            self.assertEqual(cited["selected_path"], E14_CITATION)
            self.assertFalse(chosen["acceptance_granted"])
            self.assertFalse(cited["safe_for_acceptance"])
            with self.assertRaises(SelectionError):
                select_current(inventory(fixture.root), kind="bundle", require_acceptance_safe=True)
            self.assertEqual(fixture.historical.read_bytes(), b"historical-e10-bytes\n")

    def test_drift_before_the_bundle_command_refuses_current(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)

            def mutate() -> None:
                (fixture.root / "raw.md").write_text(SOURCE_TEXT + "changed\n", encoding="utf-8")

            result = fixture.run(before_bundle=mutate)
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertFalse(result["snapshot_consistent"])
            self.assertEqual(result["refusal_reason"], "bundle_stale")
            self.assertFalse(result["citation_attempted"])
            self.assertEqual(fixture.citation_calls, 0)
            self.assertFalse(fixture.citation.exists())
            self.assertEqual(result["bundle_classification"], "QUARANTINED")
            self.assertEqual(len(result["quarantined"]), 1)
            kept = fixture.root / result["quarantined"][0]["to"]
            self.assertEqual(_sha(kept), result["quarantined"][0]["sha256"])
            names = {row["path"] for row in inventory(fixture.root)}
            self.assertNotIn(E14_BUNDLE, names)
            self.assertTrue(
                all(row["classification"] != "CURRENT" for row in inventory(fixture.root))
            )
            self.assertEqual(fixture.historical.read_bytes(), b"historical-e10-bytes\n")

    def test_drift_between_bundle_and_citation_does_not_cite(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)

            def mutate() -> None:
                (fixture.root / "raw.md").write_text(SOURCE_TEXT + "between\n", encoding="utf-8")

            result = fixture.run(after_bundle=mutate)
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertEqual(result["refusal_reason"], "between_stale")
            self.assertFalse(result["citation_attempted"])
            self.assertEqual(fixture.citation_calls, 0)
            self.assertFalse(fixture.citation.exists())
            self.assertTrue(fixture.bundle.is_file())
            self.assertEqual(
                inspect_artifact(fixture.bundle, fixture.root, kind="bundle")["classification"],
                "STALE",
            )
            self.assertEqual(fixture.historical.read_bytes(), b"historical-e10-bytes\n")

    def test_drift_after_both_outputs_is_not_current(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)

            def mutate() -> None:
                (fixture.root / "raw.md").write_text(SOURCE_TEXT + "after\n", encoding="utf-8")

            result = fixture.run(after_citation=mutate)
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertEqual(result["refusal_reason"], "citation_stale")
            self.assertTrue(fixture.bundle.is_file())
            self.assertTrue(fixture.citation.is_file())
            self.assertEqual(result["bundle_classification"], "STALE")
            self.assertEqual(result["citation_classification"], "STALE")
            self.assertEqual(result["quarantined"], [])
            records = inventory(fixture.root)
            self.assertTrue(all(row["classification"] != "CURRENT" for row in records))
            with self.assertRaises(SelectionError):
                select_current(records, kind="bundle")
            self.assertEqual(fixture.historical.read_bytes(), b"historical-e10-bytes\n")

    def test_existing_output_is_left_untouched(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            fixture.bundle.parent.mkdir(parents=True, exist_ok=True)
            fixture.bundle.write_bytes(b"already-there\n")
            called = {"bundle": 0}

            def bundle_invoker(root: Path, bundle_out: Path) -> int:
                called["bundle"] += 1
                return 0

            result = fixture.run(bundle_invoker=bundle_invoker)
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertEqual(result["refusal_reason"], "destination_exists")
            self.assertEqual(called["bundle"], 0)
            self.assertEqual(fixture.citation_calls, 0)
            self.assertEqual(fixture.bundle.read_bytes(), b"already-there\n")
            self.assertFalse(fixture.citation.exists())

    def test_protected_destination_is_refused_before_a_command(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with self.assertRaises(SnapshotError):
                run_drift_safe_generation(
                    root,
                    bundle_out=root / "06_eval/context_assembly/live_request_e13.json",
                    census_out=root / E14_CENSUS,
                    lookups_out=root / E14_LOOKUPS,
                    citation_out=root / E14_CITATION,
                )
            self.assertFalse((root / "06_eval/context_assembly/live_request_e13.json").exists())

    def test_default_cli_on_an_empty_root_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            bundle = root / E14_BUNDLE
            citation = root / E14_CITATION
            result = run_drift_safe_generation(
                root,
                bundle_out=bundle,
                census_out=root / E14_CENSUS,
                lookups_out=root / E14_LOOKUPS,
                citation_out=citation,
            )
            self.assertEqual(result["current_designation"], "REFUSED")
            self.assertEqual(result["refusal_reason"], "bundle_command_failed")
            self.assertNotEqual(result["bundle_returncode"], 0)
            self.assertFalse(bundle.exists())
            self.assertFalse(citation.exists())
            self.assertFalse(result["citation_attempted"])

    def test_lineage_shapes_refuse_designation(self) -> None:
        self.assertEqual(lineage_defect(None), "missing")
        self.assertEqual(lineage_defect([]), "missing")
        self.assertEqual(lineage_defect("raw.md"), "malformed")
        self.assertEqual(
            lineage_defect([{"path": "raw.md", "status": "MAYBE", "sha256": None}]),
            "unknown",
        )
        fresh = [{"path": "raw.md", "status": "PRESENT", "sha256": "ab" * 32}]
        stale = [{"path": "raw.md", "status": "PRESENT", "sha256": "cd" * 32}]
        self.assertEqual(lineage_comparison(stale, fresh), "stale")
        self.assertIsNone(lineage_comparison(fresh, list(fresh)))
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)

            def wrong_hash(root: Path, bundle_out: Path) -> int:
                request = _request(root)
                for row in request["source_integrity"]:
                    if row["path"] == "raw.md":
                        row["sha256"] = "ab" * 32
                argv = ["context_assembly.py", "--root", str(root), "--out", str(bundle_out)]
                with (
                    patch("context_assembly.build_live_request", return_value=request),
                    patch.object(sys, "argv", argv),
                ):
                    from context_assembly import main
                    main()
                return 0

            stale_result = fixture.run(bundle_invoker=wrong_hash)
            self.assertEqual(stale_result["current_designation"], "REFUSED")
            self.assertEqual(stale_result["refusal_reason"], "bundle_lineage_stale")
            self.assertNotEqual(stale_result["bundle_classification"], "CURRENT")
            self.assertEqual(fixture.citation_calls, 0)

            missing = Fixture(tempfile.mkdtemp())
            try:
                def missing_lineage(root: Path, bundle_out: Path) -> int:
                    bundle_out.parent.mkdir(parents=True, exist_ok=True)
                    bundle_out.write_text("{}\n", encoding="utf-8")
                    return 0

                missing_result = missing.run(bundle_invoker=missing_lineage)
                self.assertEqual(missing_result["refusal_reason"], "bundle_lineage_missing")
                self.assertNotEqual(missing_result["bundle_classification"], "CURRENT")
            finally:
                import shutil
                shutil.rmtree(missing.root)

            unknown = Fixture(tempfile.mkdtemp())
            try:
                def unknown_status(root: Path, bundle_out: Path) -> int:
                    request = _request(root)
                    request["source_integrity"][0]["status"] = "MAYBE"
                    request["source_integrity"][0]["sha256"] = None
                    argv = ["context_assembly.py", "--root", str(root), "--out", str(bundle_out)]
                    with (
                        patch("context_assembly.build_live_request", return_value=request),
                        patch.object(sys, "argv", argv),
                    ):
                        from context_assembly import main
                        main()
                    return 0

                unknown_result = unknown.run(bundle_invoker=unknown_status)
                self.assertEqual(unknown_result["refusal_reason"], "bundle_lineage_unknown")
                self.assertEqual(unknown.citation_calls, 0)
            finally:
                import shutil
                shutil.rmtree(unknown.root)

    def test_two_current_candidates_stay_ambiguous(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            payload = _request(fixture.root)
            from context_assembly import assemble
            stamped = attach_producer_provenance(
                assemble(payload),
                produced_by="context_assembly.emit_traced_bundle",
                producer_source=ROOT / "scripts" / "context_assembly.py",
                artifact_type="context-bundle",
                generated_at="2026-12-25T12:00:00+05:30",
                root=fixture.root,
            )
            one = fixture.root / "06_eval/context_assembly/live_request_one.json"
            two = fixture.root / "06_eval/context_assembly/live_request_two.json"
            encoded = json.dumps(stamped, indent=2, sort_keys=True) + "\n"
            one.write_text(encoded, encoding="utf-8")
            two.write_text(encoded, encoding="utf-8")
            records = inventory(fixture.root)
            with self.assertRaises(SelectionError) as raised:
                select_current(records, kind="bundle")
            self.assertIn("ambiguous", str(raised.exception))
            chosen = select_current(
                records,
                kind="bundle",
                policy={"expected_path": "06_eval/context_assembly/live_request_one.json"},
            )
            self.assertEqual(
                chosen["selected_path"],
                "06_eval/context_assembly/live_request_one.json",
            )
            self.assertFalse(chosen["acceptance_granted"])
            with self.assertRaises(SelectionError):
                select_current(records, kind="bundle", require_acceptance_safe=True)


class LivePairTests(unittest.TestCase):
    def test_historical_e10_e12_and_e13_bytes_are_unchanged(self) -> None:
        for rel, (size, digest) in HISTORICAL.items():
            path = ROOT / rel
            data = path.read_bytes()
            self.assertEqual(len(data), size, rel)
            self.assertEqual(_sha(path), digest, rel)
        self.assertEqual(_sha(ROOT / "scripts" / "artifact_inventory.py"), SELECTOR_SHA256)
        self.assertEqual(
            _sha(ROOT / "scripts" / "context_assembly.py"),
            "08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a",
        )
        self.assertEqual(
            _sha(ROOT / "scripts" / "raw_census.py"),
            "35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28",
        )

    def test_e13_pair_stays_stale_when_its_recorded_source_has_moved(self) -> None:
        bundle = inspect_artifact(ROOT / E13_BUNDLE, ROOT, kind="bundle")
        citation = inspect_artifact(ROOT / E13_CITATION, ROOT, kind="citation")
        mismatched = [
            row["path"]
            for row in bundle["recorded_sources"]
            if isinstance(row.get("sha256"), str)
            and (not (ROOT / row["path"]).is_file() or _sha(ROOT / row["path"]) != row["sha256"])
        ]
        self.assertTrue(mismatched)
        self.assertEqual(bundle["classification"], "STALE")
        self.assertEqual(citation["classification"], "STALE")
        self.assertFalse(bundle["safe_for_acceptance"])
        self.assertFalse(citation["safe_for_acceptance"])

    def test_live_e14_pair_is_the_single_current_pair_and_is_not_accepted(self) -> None:
        bundle_path = ROOT / E14_BUNDLE
        citation_path = ROOT / E14_CITATION
        self.assertTrue(bundle_path.is_file(), "Execution 14 bundle was not produced")
        self.assertTrue(citation_path.is_file(), "Execution 14 citation was not produced")
        bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
        citation = json.loads(citation_path.read_text(encoding="utf-8"))
        self.assertEqual(bundle["produced_by"], "context_assembly.emit_traced_bundle")
        self.assertEqual(
            citation["produced_by"], "raw_census.build_traced_citation_from_bundle_file"
        )
        self.assertEqual(bundle["schema"], SCHEMA)
        self.assertEqual(citation["source_bundle_path"], E14_BUNDLE)
        self.assertEqual(citation["source_bundle_schema"], SCHEMA)
        self.assertEqual(citation["source_bundle_sha256"], _sha(bundle_path))
        self.assertTrue(bundle["traceability_is_not_reproducibility"])
        self.assertTrue(citation["traceability_is_not_reproducibility"])
        fresh = capture_source_snapshot(ROOT)
        self.assertEqual(bundle["input_lineage"], fresh)
        binding = citation_binding(ROOT, citation_path, bundle_path)
        self.assertTrue(binding["binds"])
        records = inventory(ROOT)
        names = {row["path"] for row in records}
        self.assertIn(E14_BUNDLE, names)
        self.assertIn(E14_CITATION, names)
        self.assertNotIn("06_eval/context_assembly/e12/live_request_e12.json", names)
        self.assertNotIn("06_eval/raw_census/e12_citation_sample.json", names)
        self.assertNotIn(E14_CENSUS, names)
        self.assertNotIn(E14_LOOKUPS, names)
        inspected = inspect_artifact(bundle_path, ROOT, kind="bundle")
        inspected_citation = inspect_artifact(citation_path, ROOT, kind="citation")
        self.assertEqual(inspected["classification"], "CURRENT")
        self.assertEqual(inspected_citation["classification"], "CURRENT")
        for kind, rel in (("bundle", E14_BUNDLE), ("citation", E14_CITATION)):
            chosen = select_current(records, kind=kind)
            self.assertEqual(chosen["selected_path"], rel)
            self.assertFalse(chosen["acceptance_granted"])
            self.assertFalse(chosen["safe_for_acceptance"])
            with self.assertRaises(SelectionError):
                select_current(records, kind=kind, require_acceptance_safe=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
