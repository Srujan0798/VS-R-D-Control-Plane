#!/usr/bin/env python3
"""Execution 13 tests: standard CLI provenance and inventory discovery.

SYNTHETIC cases use a temporary root. LIVE cases read the Execution 13 pair
and the earlier artifacts without rewriting them. This suite does not re-run
older suites. No medical file is opened. No owner anchor is selected.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest.mock import patch

from artifact_inventory import (
    SelectionError,
    inspect_artifact,
    inventory,
    select_current,
)
from context_assembly import (
    SCHEMA,
    AssemblyError,
    assemble,
    emit_traced_bundle,
)
from raw_census import (
    CensusError,
    CITATION_SCHEMA,
    build_citation_from_bundle_file,
    build_traced_citation_from_bundle_file,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE_TEXT = "synthetic source line\n"
BUNDLE_STAMP = "2026-12-25T10:10:00+05:30"
CITATION_STAMP = "2026-12-25T10:11:00+05:30"
E10_BUNDLE = "06_eval/context_assembly/live_request_e10.json"
E10_CITATION = "06_eval/raw_census/live_citation_sample_e10.json"
E12_BUNDLE = "06_eval/context_assembly/e12/live_request_e12.json"
E12_CITATION = "06_eval/raw_census/e12_citation_sample.json"
E13_BUNDLE = "06_eval/context_assembly/live_request_e13.json"
E13_CITATION = "06_eval/raw_census/live_citation_sample_e13.json"
E13_CENSUS = "06_eval/raw_census/e13_census.json"
E13_LOOKUPS = "06_eval/raw_census/e13_lookups.json"
SELECTOR_SHA256 = "3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a"
PROVENANCE_FIELDS = (
    "generated_at",
    "produced_by",
    "producer_source_path",
    "producer_source_sha256",
    "artifact_type",
    "artifact_schema",
    "traceability_is_not_reproducibility",
    "input_lineage",
)
UNCHANGED = {
    "06_eval/context_assembly/live_request_e06.json": (
        85463,
        "f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe",
    ),
    "06_eval/context_assembly/live_request_e07.json": (
        92661,
        "7f1675618f3974f113ad4d8e0d75806c3aceecfbc575473211e45f2e15aef017",
    ),
    "06_eval/context_assembly/live_sample.json": (
        79416,
        "62a2dd67f7c275431cf1f3d32b5f289ddf280ca223eac9d528736bd8a43890f2",
    ),
    "06_eval/raw_census/live_citation_sample.json": (
        3763,
        "1c75e0eb75d284cef9ba2a762a1db8346dc02901f74f68a27ed17bf95cbae754",
    ),
    "06_eval/raw_census/live_citation_sample_e04.json": (
        7118,
        "5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a",
    ),
    "06_eval/raw_census/live_citation_sample_e05.json": (
        7118,
        "5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a",
    ),
    "06_eval/raw_census/live_citation_sample_e05_r2.json": (
        7118,
        "5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a",
    ),
    "06_eval/raw_census/live_citation_sample_e06.json": (
        7118,
        "5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a",
    ),
    "06_eval/raw_census/live_citation_sample_e07.json": (
        7118,
        "5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a",
    ),
    "06_eval/raw_census/live_citation_sample_e08.json": (
        10788,
        "2de62fda6642fa7f997ad6f44ebed870668cc9931a42d8f9d8854eca55b9e7a2",
    ),
    E10_BUNDLE: (
        92661,
        "3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00",
    ),
    E10_CITATION: (
        9018,
        "f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003",
    ),
    E12_BUNDLE: (
        94359,
        "9de37472309526687d04dd997edc328d1041cf716daea9c86d433fdb5781b88a",
    ),
    E12_CITATION: (
        9648,
        "ce390a684510d0ba37853b8ef59b0a4b40607936a3d73fdfaa3b0a62957d654f",
    ),
}


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _aware(stamp: str) -> None:
    parsed = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise AssertionError(f"timestamp is not timezone-aware: {stamp}")


class Fixture:
    def __init__(self, directory: str) -> None:
        self.root = Path(directory)
        (self.root / "06_eval" / "context_assembly").mkdir(parents=True)
        (self.root / "06_eval" / "raw_census").mkdir(parents=True)
        self.source = self.root / "source.md"
        self.source.write_text(SOURCE_TEXT, encoding="utf-8")

    def payload(self) -> dict:
        sha = hashlib.sha256(self.source.read_bytes()).hexdigest()
        return assemble({
            "query": "synthetic standard producer query",
            "project": "control_plane",
            "fixture_label": "SYNTHETIC",
            "source_integrity": [{
                "path": "source.md",
                "status": "PRESENT",
                "sha256": sha,
            }],
            "records": [{
                "record_id": "owner-1",
                "kind": "OWNER_STATED",
                "role": "instruction",
                "text": "Do not send the zip until the owner approves.",
                "project": None,
                "force": True,
                "fixture": "SYNTHETIC",
                "provenance": {
                    "path": "source.md",
                    "sha256": sha,
                    "byte_size": len(SOURCE_TEXT.encode("utf-8")),
                    "line_start": 1,
                    "line_end": 1,
                    "section": "synthetic",
                    "missing": False,
                },
            }],
        })

    def write_json(self, relative: str, payload: dict) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return path


class StandardCliTests(unittest.TestCase):
    def test_bundle_cli_stamps_provenance_and_refuses_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            payload = fixture.payload()
            plain = dict(payload)
            out = fixture.root / "06_eval" / "context_assembly" / "live_request_cli.json"
            argv = ["context_assembly.py", "--root", str(fixture.root), "--out", str(out)]
            with (
                patch("context_assembly.build_live_request", return_value={}),
                patch("context_assembly.assemble", return_value=payload),
                patch.object(sys, "argv", argv),
            ):
                from context_assembly import main
                main()
            self.assertNotIn("generated_at", plain)
            written = json.loads(out.read_text(encoding="utf-8"))
            for field in PROVENANCE_FIELDS:
                self.assertIn(field, written, field)
            self.assertEqual(written["produced_by"], "context_assembly.emit_traced_bundle")
            self.assertEqual(
                written["produced_by"],
                f"{emit_traced_bundle.__module__}.{emit_traced_bundle.__qualname__}",
            )
            self.assertEqual(written["artifact_type"], "context-bundle")
            self.assertEqual(written["artifact_schema"], SCHEMA)
            self.assertTrue(written["traceability_is_not_reproducibility"])
            self.assertEqual(
                written["producer_source_sha256"],
                _sha(ROOT / "scripts" / "context_assembly.py"),
            )
            _aware(written["generated_at"])
            before = out.read_bytes()
            with patch.object(sys, "argv", argv):
                with self.assertRaises(AssemblyError):
                    main()
            self.assertEqual(out.read_bytes(), before)

    def test_citation_cli_stamps_the_bundle_lineage_and_refuses_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            bundle = fixture.write_json(
                "06_eval/context_assembly/live_request_cli.json",
                fixture.payload(),
            )
            census_out = fixture.root / "06_eval" / "raw_census" / "cli_census.json"
            lookups_out = fixture.root / "06_eval" / "raw_census" / "cli_lookups.json"
            citation_out = fixture.root / "06_eval" / "raw_census" / "live_citation_sample_cli.json"
            argv = [
                "raw_census.py",
                "--root", str(fixture.root),
                "--bundle-in", str(bundle),
                "--census-out", str(census_out),
                "--lookups-out", str(lookups_out),
                "--citation-out", str(citation_out),
            ]
            census = {
                "body_included": False,
                "fixture": "SYNTHETIC",
                "counts": {"O": 1, "A": 0, "S": 0, "recognized_records": 1},
            }
            lookups = {"body_included": False, "lookups": []}
            with (
                patch("raw_census.live_outputs", return_value=(census, lookups)),
                patch.object(sys, "argv", argv),
            ):
                from raw_census import main
                main()
            written = json.loads(citation_out.read_text(encoding="utf-8"))
            for field in PROVENANCE_FIELDS:
                self.assertIn(field, written, field)
            self.assertEqual(
                written["produced_by"],
                "raw_census.build_traced_citation_from_bundle_file",
            )
            self.assertEqual(written["artifact_type"], "citation-sample")
            self.assertEqual(written["schema"], CITATION_SCHEMA)
            self.assertEqual(written["source_bundle_path"], "06_eval/context_assembly/live_request_cli.json")
            self.assertEqual(written["source_bundle_schema"], SCHEMA)
            self.assertEqual(written["source_bundle_sha256"], _sha(bundle))
            self.assertEqual(written["input_lineage"], [{
                "path": "06_eval/context_assembly/live_request_cli.json",
                "schema": SCHEMA,
                "sha256": _sha(bundle),
            }])
            self.assertTrue(written["traceability_is_not_reproducibility"])
            self.assertEqual(
                written["producer_source_sha256"],
                _sha(ROOT / "scripts" / "raw_census.py"),
            )
            names = {row["path"] for row in inventory(fixture.root)}
            self.assertIn("06_eval/context_assembly/live_request_cli.json", names)
            self.assertIn("06_eval/raw_census/live_citation_sample_cli.json", names)
            self.assertNotIn("06_eval/raw_census/cli_census.json", names)
            self.assertNotIn("06_eval/raw_census/cli_lookups.json", names)
            before = citation_out.read_bytes()
            with (
                patch("raw_census.live_outputs", return_value=(census, lookups)),
                patch.object(sys, "argv", argv),
            ):
                with self.assertRaises(CensusError):
                    main()
            self.assertEqual(citation_out.read_bytes(), before)
            self.assertTrue(census_out.is_file())
            self.assertTrue(lookups_out.is_file())

    def test_empty_root_cli_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            bundle_out = root / "06_eval" / "context_assembly" / "live_request_cli.json"
            citation_out = root / "06_eval" / "raw_census" / "live_citation_sample_cli.json"
            bundle_proc = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts" / "context_assembly.py"),
                    "--root", str(root),
                    "--out", str(bundle_out),
                ],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(bundle_proc.returncode, 0)
            self.assertFalse(bundle_out.exists())
            cited = ROOT / "scripts" / "test_execution_13.py"
            self.assertTrue(cited.is_file())
            citation_proc = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts" / "raw_census.py"),
                    "--root", str(root),
                    "--bundle-in", str(cited),
                    "--census-out", str(root / "06_eval" / "raw_census" / "cli_census.json"),
                    "--lookups-out", str(root / "06_eval" / "raw_census" / "cli_lookups.json"),
                    "--citation-out", str(citation_out),
                ],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(citation_proc.returncode, 0)
            self.assertFalse(citation_out.exists())

    def test_unstamped_builders_still_omit_provenance(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            payload = fixture.payload()
            self.assertNotIn("generated_at", payload)
            self.assertNotIn("produced_by", payload)
            bundle = fixture.write_json("06_eval/context_assembly/bundle.json", payload)
            sample = build_citation_from_bundle_file(
                bundle, root=fixture.root, fixture="SYNTHETIC"
            )
            self.assertNotIn("generated_at", sample)
            self.assertNotIn("produced_by", sample)


class SelectorRegressionTests(unittest.TestCase):
    def test_stale_source_hash_stays_stale_with_a_stamp(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            payload = fixture.payload()
            from context_assembly import attach_producer_provenance
            stamped = attach_producer_provenance(
                payload,
                produced_by="context_assembly.emit_traced_bundle",
                producer_source=ROOT / "scripts" / "context_assembly.py",
                artifact_type="context-bundle",
                generated_at=BUNDLE_STAMP,
                root=fixture.root,
            )
            path = fixture.write_json("06_eval/context_assembly/live_request_cli.json", stamped)
            self.assertEqual(inspect_artifact(path, fixture.root, kind="bundle")["classification"], "CURRENT")
            fixture.source.write_text(SOURCE_TEXT + "changed\n", encoding="utf-8")
            again = inspect_artifact(path, fixture.root, kind="bundle")
            self.assertEqual(again["classification"], "STALE")
            self.assertEqual(again["generated_at"], BUNDLE_STAMP)

    def test_missing_or_malformed_lineage_is_unknown_or_stale(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            payload = fixture.payload()
            payload["source_integrity"] = []
            missing = fixture.write_json("06_eval/context_assembly/live_request_missing.json", payload)
            self.assertEqual(
                inspect_artifact(missing, fixture.root, kind="bundle")["classification"],
                "UNKNOWN",
            )
            good = fixture.payload()
            bundle = fixture.write_json("06_eval/context_assembly/live_request_good.json", good)
            cited = build_traced_citation_from_bundle_file(
                bundle, root=fixture.root, fixture="SYNTHETIC", generated_at=CITATION_STAMP
            )
            no_path = dict(cited)
            no_path.pop("source_bundle_path")
            unknown = fixture.write_json("06_eval/raw_census/live_citation_sample_unknown.json", no_path)
            self.assertEqual(
                inspect_artifact(unknown, fixture.root, kind="citation")["classification"],
                "UNKNOWN",
            )
            bad_hash = dict(cited)
            bad_hash["source_bundle_sha256"] = "a" * 64
            stale = fixture.write_json("06_eval/raw_census/live_citation_sample_stale.json", bad_hash)
            self.assertEqual(
                inspect_artifact(stale, fixture.root, kind="citation")["classification"],
                "STALE",
            )

    def test_two_current_candidates_stay_ambiguous_unless_a_policy_is_declared(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            from context_assembly import attach_producer_provenance
            first = attach_producer_provenance(
                fixture.payload(),
                produced_by="context_assembly.emit_traced_bundle",
                producer_source=ROOT / "scripts" / "context_assembly.py",
                artifact_type="context-bundle",
                generated_at=BUNDLE_STAMP,
                root=fixture.root,
            )
            second = attach_producer_provenance(
                fixture.payload(),
                produced_by="context_assembly.emit_traced_bundle",
                producer_source=ROOT / "scripts" / "context_assembly.py",
                artifact_type="context-bundle",
                generated_at="2026-12-25T10:12:00+05:30",
                root=fixture.root,
            )
            one = fixture.write_json("06_eval/context_assembly/live_request_one.json", first)
            two = fixture.write_json("06_eval/context_assembly/live_request_two.json", second)
            records = inventory(fixture.root)
            with self.assertRaises(SelectionError) as raised:
                select_current(records, kind="bundle")
            self.assertIn("ambiguous", str(raised.exception))
            chosen = select_current(
                records,
                kind="bundle",
                policy={"expected_path": "06_eval/context_assembly/live_request_one.json"},
            )
            self.assertEqual(chosen["selected_path"], "06_eval/context_assembly/live_request_one.json")
            self.assertFalse(chosen["acceptance_granted"])
            self.assertNotEqual(one, two)

    def test_provenance_cannot_promote_a_failed_check_to_acceptance(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            payload = fixture.payload()
            flipped = False
            for row in payload["checks"]:
                if row["state"] == "PASS":
                    row["state"] = "FAIL"
                    row["safe_for_acceptance"] = False
                    row["reason"] = "provenance must not promote this check"
                    flipped = True
                    break
            self.assertTrue(flipped)
            states = [row["state"] for row in payload["checks"]]
            payload["check_summary"] = {
                "total": len(payload["checks"]),
                "pass": states.count("PASS"),
                "fail": states.count("FAIL"),
                "not_run": states.count("NOT_RUN"),
                "blocked": states.count("BLOCKED"),
                "unresolved": states.count("UNRESOLVED"),
                "safe_for_acceptance": False,
            }
            from context_assembly import attach_producer_provenance
            stamped = attach_producer_provenance(
                payload,
                produced_by="context_assembly.emit_traced_bundle",
                producer_source=ROOT / "scripts" / "context_assembly.py",
                artifact_type="context-bundle",
                generated_at=BUNDLE_STAMP,
                root=fixture.root,
            )
            self.assertFalse(stamped["check_summary"]["safe_for_acceptance"])
            path = fixture.write_json("06_eval/context_assembly/live_request_failed.json", stamped)
            record = inspect_artifact(path, fixture.root, kind="bundle")
            self.assertEqual(record["classification"], "CURRENT")
            self.assertFalse(record["safe_for_acceptance"])
            chosen = select_current([record], kind="bundle")
            self.assertFalse(chosen["acceptance_granted"])
            with self.assertRaises(SelectionError):
                select_current([record], kind="bundle", require_acceptance_safe=True)


class LiveIntegrationTests(unittest.TestCase):
    def test_historical_e10_and_e12_bytes_are_unchanged(self) -> None:
        for rel, (size, digest) in UNCHANGED.items():
            path = ROOT / rel
            data = path.read_bytes()
            self.assertEqual(len(data), size, rel)
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest, rel)
        self.assertEqual(_sha(ROOT / "scripts" / "artifact_inventory.py"), SELECTOR_SHA256)

    def test_inventory_discovers_the_e13_pair_and_does_not_accept_it(self) -> None:
        bundle_path = ROOT / E13_BUNDLE
        citation_path = ROOT / E13_CITATION
        self.assertTrue(bundle_path.is_file(), "Execution 13 bundle was not produced")
        self.assertTrue(citation_path.is_file(), "Execution 13 citation was not produced")
        bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
        citation = json.loads(citation_path.read_text(encoding="utf-8"))
        for field in PROVENANCE_FIELDS:
            self.assertIn(field, bundle, field)
            self.assertIn(field, citation, field)
        self.assertEqual(bundle["produced_by"], "context_assembly.emit_traced_bundle")
        self.assertEqual(citation["produced_by"], "raw_census.build_traced_citation_from_bundle_file")
        self.assertEqual(bundle["producer_source_sha256"], _sha(ROOT / "scripts" / "context_assembly.py"))
        self.assertEqual(citation["producer_source_sha256"], _sha(ROOT / "scripts" / "raw_census.py"))
        self.assertTrue(bundle["traceability_is_not_reproducibility"])
        self.assertTrue(citation["traceability_is_not_reproducibility"])
        self.assertEqual(citation["source_bundle_path"], E13_BUNDLE)
        self.assertEqual(citation["source_bundle_schema"], SCHEMA)
        self.assertEqual(citation["source_bundle_sha256"], _sha(bundle_path))
        self.assertEqual(citation["input_lineage"][0]["path"], E13_BUNDLE)
        self.assertEqual(citation["input_lineage"][0]["sha256"], _sha(bundle_path))
        self.assertEqual(citation["input_lineage"][0]["schema"], SCHEMA)
        names = {row["path"] for row in inventory(ROOT)}
        self.assertIn(E13_BUNDLE, names)
        self.assertIn(E13_CITATION, names)
        self.assertNotIn(E12_BUNDLE, names)
        self.assertNotIn(E12_CITATION, names)
        self.assertNotIn(E13_CENSUS, names)
        self.assertNotIn(E13_LOOKUPS, names)
        inspected = inspect_artifact(bundle_path, ROOT, kind="bundle")
        inspected_citation = inspect_artifact(citation_path, ROOT, kind="citation")
        mismatched = []
        for row in inspected["recorded_sources"]:
            recorded = row.get("sha256")
            if not isinstance(recorded, str) or not recorded:
                continue
            target = ROOT / row["path"]
            if not target.is_file() or _sha(target) != recorded:
                mismatched.append(row["path"])
        if mismatched:
            self.assertEqual(inspected["classification"], "STALE")
            self.assertEqual(inspected_citation["classification"], "STALE")
        else:
            self.assertEqual(inspected["classification"], "CURRENT")
            self.assertEqual(inspected_citation["classification"], "CURRENT")
            records = inventory(ROOT)
            for kind, rel in (("bundle", E13_BUNDLE), ("citation", E13_CITATION)):
                chosen = select_current(records, kind=kind)
                self.assertEqual(chosen["selected_path"], rel)
                self.assertFalse(chosen["acceptance_granted"])
                self.assertTrue(chosen["checks_are_not_acceptance"])
                self.assertFalse(chosen["safe_for_acceptance"])
                with self.assertRaises(SelectionError):
                    select_current(records, kind=kind, require_acceptance_safe=True)
        self.assertFalse(inspected["safe_for_acceptance"])
        self.assertFalse(inspected_citation["safe_for_acceptance"])

    def test_live_cli_refuses_to_overwrite_the_e13_outputs(self) -> None:
        bundle_path = ROOT / E13_BUNDLE
        citation_path = ROOT / E13_CITATION
        before_bundle = bundle_path.read_bytes()
        before_citation = citation_path.read_bytes()
        from context_assembly import main as bundle_main
        with patch.object(sys, "argv", [
            "context_assembly.py",
            "--root", str(ROOT),
            "--out", str(bundle_path),
        ]):
            with self.assertRaises(AssemblyError):
                bundle_main()
        from raw_census import main as citation_main
        with patch.object(sys, "argv", [
            "raw_census.py",
            "--root", str(ROOT),
            "--bundle-in", str(bundle_path),
            "--census-out", str(ROOT / E13_CENSUS),
            "--lookups-out", str(ROOT / E13_LOOKUPS),
            "--citation-out", str(citation_path),
        ]):
            with self.assertRaises(CensusError):
                citation_main()
        self.assertEqual(bundle_path.read_bytes(), before_bundle)
        self.assertEqual(citation_path.read_bytes(), before_citation)


if __name__ == "__main__":
    unittest.main(verbosity=2)
