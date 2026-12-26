#!/usr/bin/env python3
"""Execution 10 tests: citation lineage is the bundle file that was read.

SYNTHETIC cases use a temporary root. LIVE cases read the artifacts already on
disk and do not rewrite them. No medical file is opened.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from artifact_inventory import SelectionError, inspect_artifact, inventory, select_current
from context_assembly import assemble
from raw_census import (
    CensusError,
    build_citation_from_bundle_file,
    build_citation_sample,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE_TEXT = "synthetic source line\n"
# Bytes measured before this execution's first write, 2026-12-24 23:04:12 IST.
PRESERVED = {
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
}


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Fixture:
    def __init__(self, directory: str) -> None:
        self.root = Path(directory)
        (self.root / "06_eval" / "context_assembly").mkdir(parents=True)
        (self.root / "06_eval" / "raw_census").mkdir(parents=True)
        self.source = self.root / "source.md"
        self.source.write_text(SOURCE_TEXT, encoding="utf-8")

    def payload(self, query: str = "synthetic freshness query") -> dict:
        sha = hashlib.sha256(self.source.read_bytes()).hexdigest()
        return assemble({
            "query": query,
            "project": "control_plane",
            "fixture_label": "SYNTHETIC",
            "source_integrity": [{"path": "source.md", "status": "PRESENT", "sha256": sha}],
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
                    "byte_size": len(SOURCE_TEXT),
                    "line_start": 1,
                    "line_end": 1,
                    "section": "synthetic",
                    "missing": False,
                },
            }],
        })

    def write_bundle(self, name: str, payload: dict | None = None) -> Path:
        body = payload if payload is not None else self.payload()
        path = self.root / "06_eval" / "context_assembly" / name
        path.write_text(
            json.dumps(body, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        return path

    def cite(self, bundle: Path, **kwargs: object) -> dict:
        return build_citation_from_bundle_file(bundle, root=self.root, fixture="SYNTHETIC", **kwargs)

    def write_citation(self, sample: dict, name: str) -> Path:
        path = self.root / "06_eval" / "raw_census" / name
        path.write_text(
            json.dumps(sample, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        return path


def _make_unsafe(payload: dict) -> dict:
    checks = payload["checks"]
    flipped = False
    for row in checks:
        if row["state"] == "PASS":
            row["state"] = "NOT_RUN"
            row["result_count"] = None
            row["safe_for_acceptance"] = False
            row["reason"] = "withheld for the freshness test"
            flipped = True
            break
    if not flipped:
        raise AssertionError("the synthetic bundle had no PASS check to downgrade")
    states = [row["state"] for row in checks]
    payload["check_summary"] = {
        "total": len(checks),
        "pass": states.count("PASS"),
        "fail": states.count("FAIL"),
        "not_run": states.count("NOT_RUN"),
        "blocked": states.count("BLOCKED"),
        "unresolved": states.count("UNRESOLVED"),
        "safe_for_acceptance": False,
    }
    payload["checks_are_not_acceptance"] = True
    return payload


class LineageTests(unittest.TestCase):
    def test_exact_path_and_hash_come_from_the_bytes_read(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            bundle = fixture.write_bundle("bundle.json")
            data = bundle.read_bytes()
            sample = fixture.cite(bundle)
            self.assertEqual(sample["schema"], "raw-oid-citation-sample-2")
            self.assertEqual(
                sample["source_bundle_path"],
                "06_eval/context_assembly/bundle.json",
            )
            self.assertEqual(sample["source_bundle_sha256"], hashlib.sha256(data).hexdigest())
            self.assertEqual(sample["source_bundle_schema"], "context-assembly-2")
            self.assertNotIn("generated_at", sample)
            self.assertNotIn("produced_by", sample)

    def test_inner_sample_does_not_invent_a_path(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            sample = build_citation_sample(fixture.payload(), fixture="SYNTHETIC")
            self.assertNotIn("source_bundle_path", sample)
            self.assertNotIn("source_bundle_sha256", sample)
            self.assertEqual(sample["source_bundle_schema"], "context-assembly-2")

    def test_bundle_modified_after_citation_is_stale(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            bundle = fixture.write_bundle("bundle.json")
            sample = fixture.cite(bundle)
            fixture.write_citation(sample, "live_citation_sample_one.json")
            before = {row["path"]: row["classification"] for row in inventory(fixture.root)}
            self.assertEqual(
                before["06_eval/raw_census/live_citation_sample_one.json"],
                "CURRENT",
            )
            bundle.write_bytes(bundle.read_bytes() + b"\n")
            after = {row["path"]: row for row in inventory(fixture.root)}
            self.assertEqual(
                after["06_eval/raw_census/live_citation_sample_one.json"]["classification"],
                "STALE",
            )
            with self.assertRaises(SelectionError):
                select_current(inventory(fixture.root), kind="citation")

    def test_missing_or_malformed_bundle_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            missing = fixture.root / "06_eval" / "context_assembly" / "absent.json"
            with self.assertRaises(CensusError):
                fixture.cite(missing)
            bad = fixture.root / "06_eval" / "context_assembly" / "bad.json"
            bad.write_text("{", encoding="utf-8")
            with self.assertRaises(CensusError):
                fixture.cite(bad)
            bad.write_text("[1]\n", encoding="utf-8")
            with self.assertRaises(CensusError):
                fixture.cite(bad)
            outside = fixture.root.parent / "outside-bundle.json"
            outside.write_text("{}\n", encoding="utf-8")
            try:
                with self.assertRaises(CensusError):
                    build_citation_from_bundle_file(
                        outside, root=fixture.root, fixture="SYNTHETIC"
                    )
            finally:
                outside.unlink(missing_ok=True)

    def test_malformed_or_foreign_hash_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            first = fixture.write_bundle("first.json", fixture.payload("query one"))
            second = fixture.write_bundle("second.json", fixture.payload("query two"))
            with self.assertRaises(CensusError):
                fixture.cite(first, claimed_sha256="not-a-hash")
            with self.assertRaises(CensusError):
                fixture.cite(first, claimed_sha256=_sha(second))
            sample = fixture.cite(first, claimed_sha256=_sha(first))
            self.assertEqual(sample["source_bundle_sha256"], _sha(first))

    def test_citation_pointing_at_another_bundle_is_not_current(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            first = fixture.write_bundle("first.json", fixture.payload("query one"))
            second = fixture.write_bundle("second.json", fixture.payload("query two"))
            sample = fixture.cite(first)
            sample["source_bundle_path"] = "06_eval/context_assembly/second.json"
            fixture.write_citation(sample, "live_citation_sample_wrong.json")
            row = {
                item["path"]: item for item in inventory(fixture.root)
            }["06_eval/raw_census/live_citation_sample_wrong.json"]
            self.assertEqual(row["classification"], "STALE")
            self.assertNotEqual(row["classification"], "CURRENT")
            self.assertNotEqual(_sha(first), _sha(second))

    def test_missing_lineage_fields_are_not_current(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            bundle = fixture.write_bundle("bundle.json")
            bare = build_citation_sample(json.loads(bundle.read_text(encoding="utf-8")), fixture="SYNTHETIC")
            fixture.write_citation(bare, "live_citation_sample_bare.json")
            broken = fixture.cite(bundle)
            broken["source_bundle_sha256"] = None
            fixture.write_citation(broken, "live_citation_sample_null.json")
            rows = {item["path"]: item["classification"] for item in inventory(fixture.root)}
            self.assertEqual(rows["06_eval/raw_census/live_citation_sample_bare.json"], "UNKNOWN")
            self.assertEqual(rows["06_eval/raw_census/live_citation_sample_null.json"], "UNKNOWN")
            with self.assertRaises(SelectionError):
                select_current(inventory(fixture.root), kind="citation")

    def test_unsafe_checks_stay_current_and_are_not_accepted(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            bundle = fixture.write_bundle("bundle.json", _make_unsafe(fixture.payload()))
            sample = fixture.cite(bundle)
            self.assertFalse(sample["safe_for_acceptance"])
            self.assertTrue(sample["checks_are_not_acceptance"])
            fixture.write_citation(sample, "live_citation_sample_unsafe.json")
            records = inventory(fixture.root)
            by_path = {row["path"]: row for row in records}
            self.assertEqual(
                by_path["06_eval/context_assembly/bundle.json"]["classification"],
                "CURRENT",
            )
            self.assertEqual(
                by_path["06_eval/raw_census/live_citation_sample_unsafe.json"]["classification"],
                "CURRENT",
            )
            chosen = select_current(records, kind="citation")
            self.assertFalse(chosen["acceptance_granted"])
            self.assertFalse(chosen["safe_for_acceptance"])
            with self.assertRaises(SelectionError):
                select_current(records, kind="citation", require_acceptance_safe=True)

    def test_schema_1_citation_stays_historical(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            bundle = fixture.write_bundle("bundle.json")
            sample = fixture.cite(bundle)
            fixture.write_citation(sample, "live_citation_sample_new.json")
            old = {"schema": "raw-oid-citation-sample-1", "fixture": "SYNTHETIC"}
            fixture.write_citation(old, "live_citation_sample_e07.json")
            rows = {item["path"]: item["classification"] for item in inventory(fixture.root)}
            self.assertEqual(rows["06_eval/raw_census/live_citation_sample_e07.json"], "HISTORICAL")
            chosen = select_current(inventory(fixture.root), kind="citation")
            self.assertEqual(
                chosen["selected_path"],
                "06_eval/raw_census/live_citation_sample_new.json",
            )
            self.assertFalse(chosen["acceptance_granted"])

    def test_two_current_citations_are_ambiguous(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            first = fixture.write_bundle("first.json", fixture.payload("query one"))
            second = fixture.write_bundle("second.json", fixture.payload("query two"))
            fixture.write_citation(fixture.cite(first), "live_citation_sample_a.json")
            fixture.write_citation(fixture.cite(second), "live_citation_sample_b.json")
            records = inventory(fixture.root)
            with self.assertRaises(SelectionError) as raised:
                select_current(records, kind="citation")
            self.assertIn("ambiguous", str(raised.exception))
            chosen = select_current(
                records,
                kind="citation",
                policy={"expected_path": "06_eval/raw_census/live_citation_sample_a.json"},
            )
            self.assertEqual(
                chosen["selected_path"],
                "06_eval/raw_census/live_citation_sample_a.json",
            )
            self.assertFalse(chosen["acceptance_granted"])

    def test_generation_stamps_on_the_bundle_are_not_copied(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            payload = fixture.payload()
            payload["generated_at"] = "2099-01-01T00:00:00+05:30"
            payload["produced_by"] = "a later execution"
            bundle = fixture.write_bundle("bundle.json", payload)
            sample = fixture.cite(bundle)
            self.assertNotIn("generated_at", sample)
            self.assertNotIn("produced_by", sample)
            self.assertEqual(sample["source_bundle_sha256"], _sha(bundle))

    def test_cli_without_bundle_in_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            out = root / "06_eval" / "raw_census"
            out.mkdir(parents=True)
            citation = out / "live_citation_sample_cli.json"
            proc = subprocess.run(
                [
                    sys.executable,
                    str(Path(__file__).with_name("raw_census.py")),
                    "--root",
                    str(root),
                    "--census-out",
                    str(out / "census.json"),
                    "--lookups-out",
                    str(out / "lookups.json"),
                    "--citation-out",
                    str(citation),
                ],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertFalse(citation.exists())
            self.assertFalse((out / "census.json").exists())


class LiveChainTests(unittest.TestCase):
    def test_old_artifacts_keep_their_pre_execution_bytes(self) -> None:
        for rel, (size, digest) in PRESERVED.items():
            path = ROOT / rel
            data = path.read_bytes()
            self.assertEqual(len(data), size, rel)
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest, rel)

    def test_e07_citation_stays_historical_and_its_bundle_stays_stale(self) -> None:
        rows = {row["path"]: row for row in inventory(ROOT)}
        self.assertEqual(
            rows["06_eval/raw_census/live_citation_sample_e07.json"]["classification"],
            "HISTORICAL",
        )
        self.assertEqual(
            rows["06_eval/context_assembly/live_request_e07.json"]["classification"],
            "STALE",
        )
        self.assertEqual(
            rows["06_eval/raw_census/live_citation_sample_e08.json"]["classification"],
            "UNKNOWN",
        )

    def test_fresh_chain_is_current_and_not_accepted(self) -> None:
        bundle_rel = "06_eval/context_assembly/live_request_e10.json"
        citation_rel = "06_eval/raw_census/live_citation_sample_e10.json"
        bundle = ROOT / bundle_rel
        citation_path = ROOT / citation_rel
        self.assertTrue(bundle.is_file(), "fresh bundle was not produced")
        self.assertTrue(citation_path.is_file(), "fresh citation was not produced")
        citation = json.loads(citation_path.read_text(encoding="utf-8"))
        self.assertEqual(citation["schema"], "raw-oid-citation-sample-2")
        self.assertEqual(citation["source_bundle_path"], bundle_rel)
        self.assertEqual(citation["source_bundle_sha256"], _sha(bundle))
        self.assertEqual(citation["source_bundle_schema"], "context-assembly-2")
        self.assertNotIn("generated_at", citation)
        self.assertNotIn("produced_by", citation)
        records = inventory(ROOT)
        rows = {row["path"]: row for row in records}
        bundle_row = rows[bundle_rel]
        mismatched = []
        for row in bundle_row["recorded_sources"]:
            recorded = row.get("sha256")
            if not isinstance(recorded, str) or not recorded:
                continue
            target = ROOT / row["path"]
            if not target.is_file() or _sha(target) != recorded:
                mismatched.append(row["path"])
        expected = "STALE" if mismatched else "CURRENT"
        self.assertEqual(bundle_row["classification"], expected)
        self.assertEqual(rows[citation_rel]["classification"], expected)
        current = [row for row in records if row["kind"] == "citation" and row["classification"] == "CURRENT"]
        if len(current) != 1:
            with self.assertRaises(SelectionError):
                select_current(records, kind="citation")
        else:
            chosen = select_current(records, kind="citation")
            self.assertEqual(chosen["selected_path"], current[0]["path"])
            self.assertFalse(chosen["acceptance_granted"])
            self.assertTrue(chosen["checks_are_not_acceptance"])
            if expected == "STALE":
                self.assertNotEqual(chosen["selected_path"], citation_rel)
            if chosen["safe_for_acceptance"] is True:
                self.fail("selected citation is marked safe for acceptance")
            with self.assertRaises(SelectionError):
                select_current(records, kind="citation", require_acceptance_safe=True)
        e12_bundle = inspect_artifact(
            ROOT / "06_eval/context_assembly/e12/live_request_e12.json", ROOT, kind="bundle"
        )
        e12_citation = inspect_artifact(
            ROOT / "06_eval/raw_census/e12_citation_sample.json", ROOT, kind="citation"
        )
        e12_bad = []
        for row in e12_bundle["recorded_sources"]:
            recorded = row.get("sha256")
            if isinstance(recorded, str) and recorded:
                target = ROOT / row["path"]
                if not target.is_file() or _sha(target) != recorded:
                    e12_bad.append(row["path"])
        e12_expected = "STALE" if e12_bad else "CURRENT"
        self.assertEqual(e12_bundle["classification"], e12_expected)
        self.assertEqual(e12_citation["classification"], e12_expected)
        if e12_expected == "CURRENT":
            chosen = select_current([e12_citation], kind="citation")
            self.assertFalse(chosen["acceptance_granted"])
        else:
            with self.assertRaises(SelectionError):
                select_current([e12_citation], kind="citation")
        with self.assertRaises(SelectionError):
            select_current([e12_citation], kind="citation", require_acceptance_safe=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
