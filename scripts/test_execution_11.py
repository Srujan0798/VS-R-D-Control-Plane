#!/usr/bin/env python3
"""Execution 11 tests: live regression truth and drift-safe freshness.

SYNTHETIC cases use a temporary root. LIVE cases read the Execution 10 chain
already on disk and do not rewrite it. This suite does not re-run older suites.
No medical file is opened. No owner anchor is selected.
"""
from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from artifact_inventory import (
    BUNDLE_SCHEMA,
    CITATION_SCHEMA,
    SelectionError,
    inspect_artifact,
    inventory,
    select_current,
)
from context_assembly import CONCERNS_PATH, EXPECTED_ABSENT, assemble
from raw_census import build_citation_from_bundle_file, build_citation_sample

ROOT = Path(__file__).resolve().parents[1]
SOURCE_TEXT = "synthetic source line\n"
BUNDLE_REL = "06_eval/context_assembly/live_request_e10.json"
CITATION_REL = "06_eval/raw_census/live_citation_sample_e10.json"
ORDER_REL = "01_portfolio/L2_ACTIVE_ORDER.md"


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _recorded_mismatches(record: dict) -> list[str]:
    mismatched: list[str] = []
    for row in record.get("recorded_sources") or []:
        recorded = row.get("sha256")
        if not isinstance(recorded, str) or not recorded:
            continue
        path = row.get("path")
        target = ROOT / path if isinstance(path, str) else None
        live = _sha(target) if target is not None and target.is_file() else None
        if live != recorded:
            mismatched.append(str(path))
    return mismatched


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
                    "byte_size": len(SOURCE_TEXT.encode("utf-8")),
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

    def cite(self, bundle: Path) -> dict:
        return build_citation_from_bundle_file(bundle, root=self.root, fixture="SYNTHETIC")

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


class LiveRevalidationTests(unittest.TestCase):
    """LIVE. Reads the Execution 10 chain. Writes nothing."""

    def test_live_e10_chain_is_current_by_lineage_and_not_accepted(self) -> None:
        order = ROOT / ORDER_REL
        order_before = _sha(order)
        bundle_path = ROOT / BUNDLE_REL
        citation_path = ROOT / CITATION_REL
        bundle_sha = _sha(bundle_path)
        citation_sha = _sha(citation_path)
        citation = json.loads(citation_path.read_text(encoding="utf-8"))
        self.assertEqual(citation["schema"], CITATION_SCHEMA)
        self.assertEqual(citation["source_bundle_path"], BUNDLE_REL)
        self.assertEqual(citation["source_bundle_sha256"], bundle_sha)
        self.assertEqual(citation["source_bundle_schema"], BUNDLE_SCHEMA)
        self.assertNotIn("generated_at", citation)
        self.assertNotIn("produced_by", citation)
        self.assertTrue(citation["checks_are_not_acceptance"])
        records = inventory(ROOT)
        by_path = {row["path"]: row for row in records}
        mismatched = _recorded_mismatches(by_path[BUNDLE_REL])
        expected = "STALE" if mismatched else "CURRENT"
        self.assertEqual(by_path[BUNDLE_REL]["classification"], expected)
        self.assertEqual(by_path[BUNDLE_REL]["schema"], BUNDLE_SCHEMA)
        self.assertEqual(by_path[BUNDLE_REL]["sha256"], bundle_sha)
        self.assertEqual(by_path[CITATION_REL]["classification"], expected)
        self.assertEqual(by_path[CITATION_REL]["schema"], CITATION_SCHEMA)
        self.assertEqual(by_path[CITATION_REL]["sha256"], citation_sha)
        self.assertFalse(by_path[CITATION_REL]["safe_for_acceptance"])
        for kind, rel in (("bundle", BUNDLE_REL), ("citation", CITATION_REL)):
            current = [
                row for row in records
                if row["kind"] == kind and row["classification"] == "CURRENT"
            ]
            if len(current) != 1:
                with self.assertRaises(SelectionError):
                    select_current(records, kind=kind)
                continue
            chosen = select_current(records, kind=kind)
            self.assertEqual(chosen["selected_path"], current[0]["path"])
            if expected == "STALE":
                self.assertNotEqual(chosen["selected_path"], rel)
            self.assertFalse(chosen["acceptance_granted"])
            self.assertTrue(chosen["checks_are_not_acceptance"])
            if chosen["safe_for_acceptance"] is not True:
                with self.assertRaises(SelectionError):
                    select_current(records, kind=kind, require_acceptance_safe=True)
            else:
                granted = select_current(records, kind=kind, require_acceptance_safe=True)
                self.assertFalse(granted["acceptance_granted"])
        e12_bundle = inspect_artifact(
            ROOT / "06_eval/context_assembly/e12/live_request_e12.json", ROOT, kind="bundle"
        )
        e12_citation = inspect_artifact(
            ROOT / "06_eval/raw_census/e12_citation_sample.json", ROOT, kind="citation"
        )
        e12_expected = "STALE" if _recorded_mismatches(e12_bundle) else "CURRENT"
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
        order_after = _sha(order)
        if order_before != order_after:
            self.fail(
                "race: the active order hash changed during live revalidation; "
                "currentness is not claimed"
            )
        bundle_after = _sha(bundle_path)
        if bundle_after != bundle_sha:
            self.fail(
                "race: the recorded bundle hash changed during live revalidation; "
                "currentness is not claimed"
            )

    def test_live_source_rows_match_disk_without_opening_unhashed_sources(self) -> None:
        order_before = _sha(ROOT / ORDER_REL)
        record = next(row for row in inventory(ROOT) if row["path"] == BUNDLE_REL)
        hashed = 0
        seen_order = False
        mismatches = []
        for row in record["recorded_sources"]:
            path = row.get("path")
            recorded = row.get("sha256")
            if isinstance(recorded, str) and recorded:
                hashed += 1
                target = ROOT / path
                self.assertTrue(target.is_file(), path)
                if path == ORDER_REL:
                    seen_order = True
                if _sha(target) != recorded:
                    mismatches.append(path)
                elif path == ORDER_REL:
                    self.assertEqual(recorded, order_before)
            else:
                self.assertIn(row.get("status"), ("BLOCKED", "EXPECTED_ABSENT"))
                self.assertFalse(recorded)
        if mismatches:
            self.assertEqual(record["classification"], "STALE")
        else:
            self.assertEqual(record["classification"], "CURRENT")
        self.assertGreater(hashed, 0)
        self.assertTrue(seen_order)
        concerns = str(CONCERNS_PATH)
        by_source = {row["path"]: row for row in record["recorded_sources"]}
        self.assertEqual(by_source[concerns]["status"], "BLOCKED")
        self.assertFalse(by_source[concerns].get("sha256"))
        for relative in EXPECTED_ABSENT:
            self.assertEqual(by_source[relative]["status"], "EXPECTED_ABSENT")
            self.assertFalse((ROOT / relative).exists())
            self.assertFalse(by_source[relative].get("sha256"))
        if _sha(ROOT / ORDER_REL) != order_before:
            self.fail(
                "race: the active order hash changed while source rows were checked; "
                "currentness is not claimed"
            )


class FreshnessFixtureTests(unittest.TestCase):
    """SYNTHETIC. Temporary roots only."""

    def test_source_byte_change_classifies_the_citation_stale(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            bundle = fixture.write_bundle("bundle.json")
            fixture.write_citation(fixture.cite(bundle), "live_citation_sample_e11.json")
            before = {row["path"]: row["classification"] for row in inventory(fixture.root)}
            self.assertEqual(before["06_eval/context_assembly/bundle.json"], "CURRENT")
            self.assertEqual(
                before["06_eval/raw_census/live_citation_sample_e11.json"], "CURRENT"
            )
            fixture.source.write_bytes(fixture.source.read_bytes() + b"\nchanged\n")
            after = {row["path"]: row["classification"] for row in inventory(fixture.root)}
            self.assertEqual(after["06_eval/context_assembly/bundle.json"], "STALE")
            self.assertEqual(
                after["06_eval/raw_census/live_citation_sample_e11.json"], "STALE"
            )
            with self.assertRaises(SelectionError):
                select_current(inventory(fixture.root), kind="citation")
            with self.assertRaises(SelectionError):
                select_current(inventory(fixture.root), kind="bundle")

    def test_bundle_byte_change_classifies_the_citation_stale(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            bundle = fixture.write_bundle("bundle.json")
            sample = fixture.cite(bundle)
            fixture.write_citation(sample, "live_citation_sample_e11.json")
            recorded = sample["source_bundle_sha256"]
            bundle.write_bytes(bundle.read_bytes() + b"\n")
            self.assertNotEqual(_sha(bundle), recorded)
            rows = {row["path"]: row["classification"] for row in inventory(fixture.root)}
            self.assertEqual(
                rows["06_eval/raw_census/live_citation_sample_e11.json"], "STALE"
            )
            with self.assertRaises(SelectionError):
                select_current(inventory(fixture.root), kind="citation")

    def test_missing_lineage_is_unknown(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            bundle = fixture.write_bundle("bundle.json")
            bare = build_citation_sample(
                json.loads(bundle.read_text(encoding="utf-8")), fixture="SYNTHETIC"
            )
            self.assertNotIn("source_bundle_path", bare)
            self.assertNotIn("source_bundle_sha256", bare)
            fixture.write_citation(bare, "live_citation_sample_bare.json")
            broken = fixture.cite(bundle)
            broken["source_bundle_sha256"] = None
            fixture.write_citation(broken, "live_citation_sample_null.json")
            rows = {row["path"]: row["classification"] for row in inventory(fixture.root)}
            self.assertEqual(
                rows["06_eval/raw_census/live_citation_sample_bare.json"], "UNKNOWN"
            )
            self.assertEqual(
                rows["06_eval/raw_census/live_citation_sample_null.json"], "UNKNOWN"
            )
            with self.assertRaises(SelectionError):
                select_current(inventory(fixture.root), kind="citation")

    def test_malformed_lineage_is_not_current(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            bundle = fixture.write_bundle("bundle.json")
            foreign = fixture.cite(bundle)
            foreign["source_bundle_sha256"] = "not-a-hash"
            fixture.write_citation(foreign, "live_citation_sample_foreign.json")
            wrong = fixture.cite(bundle)
            wrong["source_bundle_sha256"] = "0" * 64
            fixture.write_citation(wrong, "live_citation_sample_wrong.json")
            untyped = fixture.cite(bundle)
            untyped["source_bundle_path"] = 12
            fixture.write_citation(untyped, "live_citation_sample_untyped.json")
            rows = {row["path"]: row["classification"] for row in inventory(fixture.root)}
            self.assertEqual(
                rows["06_eval/raw_census/live_citation_sample_foreign.json"], "STALE"
            )
            self.assertEqual(
                rows["06_eval/raw_census/live_citation_sample_wrong.json"], "STALE"
            )
            self.assertEqual(
                rows["06_eval/raw_census/live_citation_sample_untyped.json"], "UNKNOWN"
            )
            for name in rows:
                if name.startswith("06_eval/raw_census/"):
                    self.assertNotEqual(rows[name], "CURRENT")
            with self.assertRaises(SelectionError):
                select_current(inventory(fixture.root), kind="citation")

    def test_unsafe_checks_are_current_without_acceptance(self) -> None:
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
                by_path["06_eval/context_assembly/bundle.json"]["classification"], "CURRENT"
            )
            self.assertEqual(
                by_path["06_eval/raw_census/live_citation_sample_unsafe.json"]["classification"],
                "CURRENT",
            )
            self.assertFalse(
                by_path["06_eval/raw_census/live_citation_sample_unsafe.json"]["safe_for_acceptance"]
            )
            chosen = select_current(records, kind="citation")
            self.assertFalse(chosen["acceptance_granted"])
            self.assertTrue(chosen["checks_are_not_acceptance"])
            self.assertFalse(chosen["safe_for_acceptance"])
            with self.assertRaises(SelectionError):
                select_current(records, kind="citation", require_acceptance_safe=True)

    def test_multiple_current_candidates_are_refused(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            first = fixture.write_bundle("first.json", fixture.payload("query one"))
            second = fixture.write_bundle("second.json", fixture.payload("query two"))
            fixture.write_citation(fixture.cite(first), "live_citation_sample_a.json")
            fixture.write_citation(fixture.cite(second), "live_citation_sample_b.json")
            historical = {"schema": "raw-oid-citation-sample-1", "fixture": "SYNTHETIC"}
            fixture.write_citation(historical, "live_citation_sample_old.json")
            records = inventory(fixture.root)
            by_path = {row["path"]: row["classification"] for row in records}
            self.assertEqual(by_path["06_eval/context_assembly/first.json"], "CURRENT")
            self.assertEqual(by_path["06_eval/context_assembly/second.json"], "CURRENT")
            self.assertEqual(
                by_path["06_eval/raw_census/live_citation_sample_a.json"], "CURRENT"
            )
            self.assertEqual(
                by_path["06_eval/raw_census/live_citation_sample_b.json"], "CURRENT"
            )
            self.assertEqual(
                by_path["06_eval/raw_census/live_citation_sample_old.json"], "HISTORICAL"
            )
            with self.assertRaises(SelectionError) as bundles:
                select_current(records, kind="bundle")
            self.assertIn("ambiguous", str(bundles.exception))
            with self.assertRaises(SelectionError) as citations:
                select_current(records, kind="citation")
            self.assertIn("ambiguous", str(citations.exception))
            chosen = select_current(
                records,
                kind="citation",
                policy={"expected_path": "06_eval/raw_census/live_citation_sample_a.json"},
            )
            self.assertEqual(
                chosen["selected_path"], "06_eval/raw_census/live_citation_sample_a.json"
            )
            self.assertFalse(chosen["acceptance_granted"])
            with self.assertRaises(SelectionError):
                select_current(
                    records,
                    kind="citation",
                    policy={
                        "expected_path": "06_eval/raw_census/live_citation_sample_a.json",
                        "expected_sha256": chosen["sha256"],
                    },
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
