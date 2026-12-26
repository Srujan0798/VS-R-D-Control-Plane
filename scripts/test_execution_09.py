#!/usr/bin/env python3
"""Execution 09 tests: artifact freshness, lineage and stale-output selection.

The unit under test is scripts/artifact_inventory.py, a read-only inventory with
a fail-closed selector. SYNTHETIC cases build a temporary root with a real
Context Assembly bundle, a real citation sample and a recorded source, then break
one thing at a time. The LIVE cases read the artifacts already on disk and never
write. No record body and no medical content is read, and no artifact is modified.
"""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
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
from context_assembly import assemble
from evidence_claims import sha256_file
from raw_census import build_citation_sample

ROOT = Path(__file__).resolve().parents[1]
SOURCE_TEXT = "synthetic source line\n"


def _load(name: str, filename: str):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _run(case: type[unittest.TestCase]) -> int:
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(case)
    result = unittest.TestResult()
    suite.run(result)
    if result.failures or result.errors:
        raise AssertionError(result.failures + result.errors)
    return result.testsRun


def _recorded_mismatches(record: dict) -> list[str]:
    """Paths whose recorded source hash is not the file now on disk."""
    mismatched: list[str] = []
    for row in record.get("recorded_sources") or []:
        recorded = row.get("sha256")
        if not isinstance(recorded, str) or not recorded:
            continue
        path = row.get("path")
        target = ROOT / path if isinstance(path, str) else None
        live = hashlib.sha256(target.read_bytes()).hexdigest() if target is not None and target.is_file() else None
        if live != recorded:
            mismatched.append(str(path))
    return mismatched


def _assert_single_current_refuses_acceptance(case: unittest.TestCase, records: list[dict]) -> None:
    """One CURRENT artifact may be named. Zero or many refuse. Acceptance stays closed."""
    for kind in ("bundle", "citation"):
        current = [row for row in records if row["kind"] == kind and row["classification"] == "CURRENT"]
        if len(current) != 1:
            with case.assertRaises(SelectionError):
                select_current(records, kind=kind)
            continue
        chosen = select_current(records, kind=kind)
        case.assertEqual(chosen["selected_path"], current[0]["path"])
        case.assertEqual(chosen["sha256"], current[0]["sha256"])
        case.assertFalse(chosen["acceptance_granted"])
        case.assertTrue(chosen["checks_are_not_acceptance"])
        if chosen["safe_for_acceptance"] is not True:
            with case.assertRaises(SelectionError):
                select_current(records, kind=kind, require_acceptance_safe=True)
        else:
            granted = select_current(records, kind=kind, require_acceptance_safe=True)
            case.assertFalse(granted["acceptance_granted"])


class SyntheticRoot:
    """A temporary root holding one source, one bundle and one citation."""

    def __init__(self, directory: str) -> None:
        self.root = Path(directory)
        (self.root / "06_eval" / "context_assembly").mkdir(parents=True)
        (self.root / "06_eval" / "raw_census").mkdir(parents=True)
        self.source = self.root / "source.md"
        self.source.write_text(SOURCE_TEXT, encoding="utf-8")
        self.source_sha = hashlib.sha256(self.source.read_bytes()).hexdigest()

    def bundle_payload(self, *, extra_rows: list | None = None) -> dict:
        # The hash is read at call time, so a bundle written after the source
        # moved records the new bytes and a bundle written before does not.
        sha = hashlib.sha256(self.source.read_bytes()).hexdigest()
        rows = [{"path": "source.md", "status": "PRESENT", "sha256": sha}]
        rows.extend(extra_rows or [])
        return assemble({
            "query": "synthetic freshness query",
            "project": "control_plane",
            "fixture_label": "SYNTHETIC",
            "source_integrity": rows,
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

    def write_bundle(self, name: str = "bundle.json", payload: dict | None = None) -> Path:
        payload = payload if payload is not None else self.bundle_payload()
        path = self.root / "06_eval" / "context_assembly" / name
        path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
        return path

    def write_citation(
        self,
        bundle_path: Path,
        name: str = "live_citation_sample_synthetic.json",
        *,
        with_lineage: bool = True,
    ) -> Path:
        bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
        sample = build_citation_sample(bundle, fixture="SYNTHETIC")
        if with_lineage:
            sample["source_bundle_path"] = str(bundle_path.relative_to(self.root))
            sample["source_bundle_sha256"] = hashlib.sha256(bundle_path.read_bytes()).hexdigest()
            sample["source_bundle_schema"] = bundle["schema"]
        path = self.root / "06_eval" / "raw_census" / name
        path.write_text(json.dumps(sample, indent=2, sort_keys=True), encoding="utf-8")
        return path

    def records(self) -> list:
        return inventory(self.root)


class CurrentSelectionTests(unittest.TestCase):
    """A schema-2 artifact is current only when its own content proves it."""

    def test_current_schema_2_artifact_is_accepted_only_when_metadata_and_lineage_validate(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = SyntheticRoot(directory)
            bundle_path = fixture.write_bundle()
            citation_path = fixture.write_citation(bundle_path)
            records = fixture.records()
            by_path = {row["path"]: row for row in records}
            self.assertEqual(by_path[str(bundle_path.relative_to(fixture.root))]["classification"], "CURRENT")
            self.assertEqual(by_path[str(citation_path.relative_to(fixture.root))]["classification"], "CURRENT")

            chosen = select_current(records, kind="bundle")
            self.assertEqual(chosen["schema"], BUNDLE_SCHEMA)
            self.assertFalse(chosen["acceptance_granted"])
            self.assertTrue(chosen["checks_are_not_acceptance"])

            # Break the recorded lineage: the source changes after the artifact was written.
            fixture.source.write_text("synthetic source line changed\n", encoding="utf-8")
            records = fixture.records()
            by_path = {row["path"]: row for row in records}
            self.assertEqual(by_path[str(bundle_path.relative_to(fixture.root))]["classification"], "STALE")
            self.assertEqual(by_path[str(citation_path.relative_to(fixture.root))]["classification"], "STALE")
            with self.assertRaises(SelectionError):
                select_current(records, kind="bundle")
            with self.assertRaises(SelectionError):
                select_current(records, kind="citation")

    def test_schema_1_historical_artifact_is_not_selected_as_current(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = SyntheticRoot(directory)
            payload = fixture.bundle_payload()
            payload["schema"] = "context-assembly-1"
            payload.pop("checks", None)
            payload.pop("check_summary", None)
            payload.pop("checks_are_not_acceptance", None)
            old_path = fixture.write_bundle("old_bundle.json", payload)
            records = fixture.records()
            by_path = {row["path"]: row for row in records}
            old = by_path[str(old_path.relative_to(fixture.root))]
            self.assertEqual(old["classification"], "HISTORICAL")
            with self.assertRaises(SelectionError):
                select_current(records, kind="bundle")
            with self.assertRaises(SelectionError):
                select_current(records, kind="bundle", policy={"expected_path": old["path"]})

    def test_missing_or_ambiguous_lineage_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = SyntheticRoot(directory)
            no_lineage = fixture.bundle_payload()
            no_lineage.pop("source_integrity", None)
            no_lineage_path = fixture.write_bundle("no_lineage.json", no_lineage)

            good_path = fixture.write_bundle("good.json")
            citation_without_lineage = fixture.write_citation(
                good_path, "live_citation_sample_nolineage.json", with_lineage=False
            )
            records = fixture.records()
            by_path = {row["path"]: row for row in records}
            self.assertEqual(
                by_path[str(no_lineage_path.relative_to(fixture.root))]["classification"], "UNKNOWN"
            )
            self.assertEqual(
                by_path[str(citation_without_lineage.relative_to(fixture.root))]["classification"],
                "UNKNOWN",
            )
            chosen = select_current(records, kind="bundle")
            self.assertEqual(chosen["selected_path"], str(good_path.relative_to(fixture.root)))
            with self.assertRaises(SelectionError):
                select_current(records, kind="citation")

    def test_a_citation_whose_source_bundle_is_not_current_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = SyntheticRoot(directory)
            bundle_path = fixture.write_bundle()
            citation_path = fixture.write_citation(bundle_path)
            self.assertEqual(
                {row["path"]: row for row in fixture.records()}[
                    str(citation_path.relative_to(fixture.root))
                ]["classification"],
                "CURRENT",
            )
            # Rewrite the bundle without touching the citation: the recorded bundle
            # hash no longer matches, so the citation cannot stay current.
            payload = fixture.bundle_payload()
            payload["query"] = "synthetic freshness query, rewritten"
            fixture.write_bundle("bundle.json", payload)
            citation = {
                row["path"]: row for row in fixture.records()
            }[str(citation_path.relative_to(fixture.root))]
            self.assertEqual(citation["classification"], "STALE")
            with self.assertRaises(SelectionError):
                select_current(fixture.records(), kind="citation")


class FreshnessSignalTests(unittest.TestCase):
    """Neither a timestamp nor a filename may establish freshness."""

    def test_timestamp_alone_cannot_establish_freshness(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = SyntheticRoot(directory)
            good_path = fixture.write_bundle("good.json")
            stale_payload = fixture.bundle_payload()
            stale_payload["generated_at"] = "2099-01-01T00:00:00+05:30"
            stale_payload["produced_by"] = "a later execution"
            stale_path = fixture.write_bundle("stale.json", stale_payload)
            fixture.source.write_text("the source moved on\n", encoding="utf-8")
            # Re-record the good bundle against the moved source so only the
            # stale-named artifact carries a broken lineage.
            good_payload = fixture.bundle_payload()
            fixture.write_bundle("good.json", good_payload)

            now = os.stat(good_path).st_mtime + 10_000
            os.utime(stale_path, (now, now))
            records = fixture.records()
            by_path = {row["path"]: row for row in records}
            stale = by_path[str(stale_path.relative_to(fixture.root))]
            good = by_path[str(good_path.relative_to(fixture.root))]

            self.assertEqual(stale["classification"], "STALE")
            self.assertEqual(good["classification"], "CURRENT")
            self.assertGreater(os.stat(stale_path).st_mtime, os.stat(good_path).st_mtime)
            self.assertTrue(stale["mtime_is_not_a_freshness_signal"])
            chosen = select_current(records, kind="bundle")
            self.assertEqual(chosen["selected_path"], str(good_path.relative_to(fixture.root)))

    def test_two_current_candidates_fail_as_ambiguous_unless_a_policy_is_declared(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = SyntheticRoot(directory)
            first = fixture.write_bundle("bundle_a.json")
            # The second candidate must differ in content, so a sha256 policy can
            # name exactly one. Two byte-identical artifacts stay ambiguous even
            # under a hash policy, and the selector refuses rather than picking one.
            second_payload = fixture.bundle_payload()
            second_payload["query"] = "synthetic freshness query, second candidate"
            second = fixture.write_bundle("bundle_b.json", second_payload)
            records = fixture.records()
            with self.assertRaises(SelectionError) as caught:
                select_current(records, kind="bundle")
            self.assertIn("ambiguous", str(caught.exception))

            chosen = select_current(
                records, kind="bundle", policy={"expected_path": str(second.relative_to(fixture.root))}
            )
            self.assertEqual(chosen["selected_path"], str(second.relative_to(fixture.root)))
            chosen_sha = select_current(
                records,
                kind="bundle",
                policy={"expected_sha256": hashlib.sha256(first.read_bytes()).hexdigest()},
            )
            self.assertEqual(chosen_sha["selected_path"], str(first.relative_to(fixture.root)))
            with self.assertRaises(SelectionError):
                select_current(records, kind="bundle", policy={"expected_path": "nope.json"})
            with self.assertRaises(SelectionError):
                select_current(records, kind="bundle", policy={"expected_sha256": "0" * 64})
            with self.assertRaises(SelectionError):
                select_current(
                    records,
                    kind="bundle",
                    policy={"expected_path": "a", "expected_sha256": "b"},
                )


class CheckStateTests(unittest.TestCase):
    """Malformed, missing, blocked or unsafe check state is never promoted."""

    def test_malformed_or_missing_check_state_cannot_be_promoted(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = SyntheticRoot(directory)
            broken = fixture.bundle_payload()
            broken["checks"][0]["state"] = "CLEAN"
            broken_path = fixture.write_bundle("broken.json", broken)

            missing = fixture.bundle_payload()
            missing.pop("checks")
            missing_path = fixture.write_bundle("missing.json", missing)

            lying = fixture.bundle_payload()
            lying["check_summary"]["safe_for_acceptance"] = True
            lying_path = fixture.write_bundle("lying.json", lying)

            records = fixture.records()
            by_path = {row["path"]: row for row in records}
            for path in (broken_path, missing_path, lying_path):
                with self.subTest(path.name):
                    self.assertEqual(
                        by_path[str(path.relative_to(fixture.root))]["classification"], "INVALID"
                    )
            with self.assertRaises(SelectionError):
                select_current(records, kind="bundle")

    def test_blocked_and_unsafe_check_state_is_reported_and_never_upgraded(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = SyntheticRoot(directory)
            payload = fixture.bundle_payload(
                extra_rows=[{"path": "blocked.md", "status": "BLOCKED"}]
            )
            path = fixture.write_bundle("blocked.json", payload)
            records = fixture.records()
            record = {row["path"]: row for row in records}[str(path.relative_to(fixture.root))]
            self.assertEqual(record["classification"], "CURRENT")
            self.assertFalse(record["safe_for_acceptance"])
            self.assertIn("BLOCKED", record["check_states"].values())

            chosen = select_current(records, kind="bundle")
            self.assertFalse(chosen["safe_for_acceptance"])
            self.assertFalse(chosen["acceptance_granted"])
            self.assertTrue(chosen["checks_are_not_acceptance"])
            with self.assertRaises(SelectionError):
                select_current(records, kind="bundle", require_acceptance_safe=True)


class PreservationTests(unittest.TestCase):
    """The inventory reads, classifies and refuses; it never rewrites."""

    def test_inventory_and_selection_write_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = SyntheticRoot(directory)
            bundle_path = fixture.write_bundle()
            citation_path = fixture.write_citation(bundle_path)
            before = {
                str(p.relative_to(fixture.root)): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted(fixture.root.rglob("*"))
                if p.is_file()
            }
            records = fixture.records()
            select_current(records, kind="bundle")
            select_current(records, kind="citation")
            after = {
                str(p.relative_to(fixture.root)): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted(fixture.root.rglob("*"))
                if p.is_file()
            }
            self.assertEqual(before, after)

    def test_a_historical_artifact_stays_historical_across_runs(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = SyntheticRoot(directory)
            payload = fixture.bundle_payload()
            payload["schema"] = "context-assembly-1"
            payload.pop("checks", None)
            payload.pop("check_summary", None)
            payload.pop("checks_are_not_acceptance", None)
            path = fixture.write_bundle("old.json", payload)
            first = {row["path"]: row["classification"] for row in fixture.records()}
            second = {row["path"]: row["classification"] for row in fixture.records()}
            self.assertEqual(first, second)
            self.assertEqual(first[str(path.relative_to(fixture.root))], "HISTORICAL")
            with self.assertRaises(SelectionError):
                select_current(
                    fixture.records(),
                    kind="bundle",
                    policy={"expected_path": str(path.relative_to(fixture.root))},
                )

    def test_the_command_line_refuses_instead_of_guessing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = SyntheticRoot(directory)
            fixture.write_bundle()
            script = Path(__file__).with_name("artifact_inventory.py")
            result = subprocess.run(
                [sys.executable, str(script), "--root", str(fixture.root), "--select", "bundle"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            payload = json.loads(result.stdout)
            self.assertIn("selected_path", payload)
            self.assertFalse(payload["acceptance_granted"])

            empty = subprocess.run(
                [sys.executable, str(script), "--root", str(fixture.root), "--select", "citation"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(empty.returncode, 1)
            self.assertIsNone(json.loads(empty.stdout)["selected"])


class LiveInventoryTests(unittest.TestCase):
    """LIVE. Reads the artifacts already on disk. Writes nothing."""

    def test_live_artifacts_are_classified_from_recorded_content(self) -> None:
        records = inventory(ROOT)
        by_path = {row["path"]: row for row in records}
        self.assertGreaterEqual(len(records), 10)
        self.assertEqual(
            by_path["06_eval/context_assembly/live_sample.json"]["classification"], "HISTORICAL"
        )
        for name in (
            "live_citation_sample.json",
            "live_citation_sample_e04.json",
            "live_citation_sample_e05.json",
            "live_citation_sample_e05_r2.json",
            "live_citation_sample_e06.json",
            "live_citation_sample_e07.json",
        ):
            with self.subTest(name):
                self.assertEqual(
                    by_path[f"06_eval/raw_census/{name}"]["classification"], "HISTORICAL"
                )
        e08 = by_path["06_eval/raw_census/live_citation_sample_e08.json"]
        self.assertEqual(e08["classification"], "UNKNOWN")
        self.assertEqual(e08["schema"], CITATION_SCHEMA)
        self.assertFalse(e08["safe_for_acceptance"])
        self.assertTrue(any("lineage" in reason for reason in e08["reasons"]))

    def test_the_schema_2_bundle_is_not_current_while_its_recorded_source_has_moved(self) -> None:
        record = inspect_artifact(
            ROOT / "06_eval" / "context_assembly" / "live_request_e07.json", ROOT, kind="bundle"
        )
        recorded = {
            row["path"]: row["sha256"] for row in record["recorded_sources"] if row.get("sha256")
        }
        order = "01_portfolio/L2_ACTIVE_ORDER.md"
        self.assertIn(order, recorded)
        live = sha256_file(ROOT / order)
        if live != recorded[order]:
            self.assertEqual(record["classification"], "STALE")
            self.assertTrue(any(order in reason for reason in record["reasons"]))
        else:
            self.assertIn(record["classification"], ("CURRENT", "UNKNOWN", "STALE"))

    def test_the_live_current_chain_is_selected_by_lineage_and_not_accepted(self) -> None:
        """A current artifact is fresh. Currency is not acceptance."""
        bundle_rel = "06_eval/context_assembly/live_request_e10.json"
        citation_rel = "06_eval/raw_census/live_citation_sample_e10.json"
        bundle_sha = hashlib.sha256((ROOT / bundle_rel).read_bytes()).hexdigest()
        records = inventory(ROOT)
        by_path = {row["path"]: row for row in records}
        bundle = by_path[bundle_rel]
        citation = by_path[citation_rel]
        self.assertEqual(bundle["schema"], BUNDLE_SCHEMA)
        self.assertEqual(citation["schema"], CITATION_SCHEMA)
        mismatched = _recorded_mismatches(bundle)
        expected = "STALE" if mismatched else "CURRENT"
        self.assertEqual(bundle["classification"], expected)
        self.assertEqual(citation["classification"], expected)
        self.assertEqual(bundle["sha256"], bundle_sha)
        self.assertEqual(citation["source_bundle_path"], bundle_rel)
        self.assertEqual(citation["source_bundle_sha256"], bundle_sha)
        self.assertEqual(citation["source_bundle_schema"], BUNDLE_SCHEMA)
        self.assertIsNone(bundle["generated_at"])
        self.assertIsNone(citation["generated_at"])
        self.assertIsNone(bundle["produced_by"])
        self.assertIsNone(citation["produced_by"])
        self.assertTrue(bundle["has_checks"])
        self.assertTrue(citation["has_checks"])
        self.assertTrue(bundle["checks_are_not_acceptance"])
        self.assertTrue(citation["checks_are_not_acceptance"])
        self.assertEqual(
            bundle["check_summary"]["safe_for_acceptance"],
            all(state == "PASS" for state in bundle["check_states"].values()),
        )
        _assert_single_current_refuses_acceptance(self, records)
        if expected == "STALE":
            for kind in ("bundle", "citation"):
                current = [
                    row["path"]
                    for row in records
                    if row["kind"] == kind and row["classification"] == "CURRENT"
                ]
                self.assertNotIn(bundle_rel if kind == "bundle" else citation_rel, current)
        e12_bundle_rel = "06_eval/context_assembly/e12/live_request_e12.json"
        e12_citation_rel = "06_eval/raw_census/e12_citation_sample.json"
        e12_bundle = inspect_artifact(ROOT / e12_bundle_rel, ROOT, kind="bundle")
        e12_citation = inspect_artifact(ROOT / e12_citation_rel, ROOT, kind="citation")
        e12_expected = "STALE" if _recorded_mismatches(e12_bundle) else "CURRENT"
        self.assertEqual(e12_bundle["classification"], e12_expected)
        self.assertEqual(e12_citation["classification"], e12_expected)
        self.assertNotIn(e12_bundle_rel, by_path)
        self.assertNotIn(e12_citation_rel, by_path)
        if e12_expected == "CURRENT":
            chosen = select_current([e12_citation], kind="citation")
            self.assertEqual(chosen["selected_path"], e12_citation_rel)
            self.assertFalse(chosen["acceptance_granted"])
        else:
            with self.assertRaises(SelectionError):
                select_current([e12_citation], kind="citation")
        with self.assertRaises(SelectionError):
            select_current([e12_citation], kind="citation", require_acceptance_safe=True)
        self.assertNotEqual(
            by_path["06_eval/context_assembly/live_sample.json"]["classification"], "CURRENT"
        )
        self.assertNotEqual(
            by_path["06_eval/raw_census/live_citation_sample_e08.json"]["classification"],
            "CURRENT",
        )

    def test_live_inventory_does_not_mutate_anything(self) -> None:
        watched = [
            "raw.md",
            "01_portfolio/L2_ACTIVE_ORDER.md",
            "01_portfolio/OWNER_INSTRUCTION_REGISTER.md",
            "01_portfolio/portfolio_state.yaml",
            "01_portfolio/project_registry.yaml",
            "06_eval/evidence_claims/claims.jsonl",
            "09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md",
            "scripts/execution_gate.py",
            "06_eval/context_assembly/live_request_e07.json",
            "06_eval/raw_census/live_citation_sample_e08.json",
        ]
        before = {rel: sha256_file(ROOT / rel) for rel in watched}
        inventory(ROOT)
        after = {rel: sha256_file(ROOT / rel) for rel in watched}
        self.assertEqual(before, after)


class RegressionTests(unittest.TestCase):
    """Prior suites are executed here, not asserted by comment."""

    def test_prior_execution_suites_still_pass(self) -> None:
        e02 = _load("e09_context_suite", "test_context_assembly.py")
        self.assertEqual(_run(e02.ContextAssemblyTests), 14)
        e03 = _load("e09_census_suite", "test_raw_census.py")
        self.assertEqual(_run(e03.SyntheticCensusTests), 12)


if __name__ == "__main__":
    unittest.main(verbosity=2)
