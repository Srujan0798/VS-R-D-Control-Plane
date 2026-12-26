#!/usr/bin/env python3
"""Execution 12 tests: producer provenance on newly emitted artifacts.

SYNTHETIC cases use a temporary root. LIVE cases read the Execution 10 chain
and the Execution 12 artifacts without rewriting them. This suite does not
re-run older suites. No medical file is opened. No owner anchor is selected.
"""
from __future__ import annotations

import hashlib
import json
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
    AssemblyError,
    SCHEMA,
    assemble,
    attach_producer_provenance,
    emit_traced_bundle,
)
from raw_census import (
    CensusError,
    CITATION_SCHEMA,
    CITATION_SOURCE_SCHEMA,
    build_citation_from_bundle_file,
    build_citation_sample,
    build_traced_citation_from_bundle_file,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE_TEXT = "synthetic source line\n"
BUNDLE_STAMP = "2026-12-25T09:30:00+05:30"
CITATION_STAMP = "2026-12-25T09:31:00+05:30"
E10_BUNDLE = "06_eval/context_assembly/live_request_e10.json"
E10_CITATION = "06_eval/raw_census/live_citation_sample_e10.json"
E12_BUNDLE = "06_eval/context_assembly/e12/live_request_e12.json"
E12_CITATION = "06_eval/raw_census/e12_citation_sample.json"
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

    def payload(self, query: str = "synthetic provenance query") -> dict:
        sha = hashlib.sha256(self.source.read_bytes()).hexdigest()
        return assemble({
            "query": query,
            "project": "control_plane",
            "fixture_label": "SYNTHETIC",
            "source_integrity": [{
                "path": "source.md",
                "status": "PRESENT",
                "sha256": sha,
                "reason": "kept off the provenance copy",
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

    def stamp_bundle(self, payload: dict | None = None, stamp: str = BUNDLE_STAMP) -> dict:
        body = payload if payload is not None else self.payload()
        return attach_producer_provenance(
            body,
            produced_by="context_assembly.emit_traced_bundle",
            producer_source=Path(emit_traced_bundle.__code__.co_filename),
            artifact_type="context-bundle",
            generated_at=stamp,
            root=self.root,
        )

    def write_bundle(self, name: str, payload: dict) -> Path:
        path = self.root / "06_eval" / "context_assembly" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps(payload, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        return path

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
            row["state"] = "FAIL"
            row["safe_for_acceptance"] = False
            row["reason"] = "provenance must not promote this check"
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


class ProvenanceContractTests(unittest.TestCase):
    def test_new_bundle_carries_parseable_provenance_and_copied_lineage(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            original = fixture.payload()
            stamped = fixture.stamp_bundle(original)
            self.assertNotIn("generated_at", original)
            self.assertEqual(stamped["schema"], SCHEMA)
            self.assertEqual(stamped["artifact_schema"], SCHEMA)
            self.assertEqual(stamped["artifact_type"], "context-bundle")
            self.assertEqual(stamped["produced_by"], "context_assembly.emit_traced_bundle")
            self.assertTrue(stamped["traceability_is_not_reproducibility"])
            _aware(stamped["generated_at"])
            self.assertEqual(
                [(row["path"], row["status"], row["sha256"]) for row in stamped["input_lineage"]],
                [("source.md", "PRESENT", original["source_integrity"][0]["sha256"])],
            )
            self.assertNotIn("reason", stamped["input_lineage"][0])
            producer = Path(emit_traced_bundle.__code__.co_filename)
            self.assertEqual(stamped["producer_source_sha256"], _sha(producer))
            self.assertNotEqual(
                stamped["producer_source_sha256"],
                stamped["input_lineage"][0]["sha256"],
            )

    def test_naive_or_date_only_timestamp_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            payload = fixture.payload()
            for stamp in ("2026-12-25T09:30:00", "2026-12-25", "09:30:00+05:30"):
                with self.assertRaises(AssemblyError):
                    fixture.stamp_bundle(payload, stamp)
            zulu = fixture.stamp_bundle(fixture.payload(), "2026-12-25T04:00:00Z")
            _aware(zulu["generated_at"])
            self.assertEqual(zulu["generated_at"], "2026-12-25T04:00:00Z")

    def test_emit_traced_bundle_names_its_own_entry_point(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            payload = fixture.payload()
            with (
                patch("context_assembly.build_live_request", return_value={}),
                patch("context_assembly.assemble", return_value=payload),
            ):
                stamped = emit_traced_bundle(fixture.root, generated_at=BUNDLE_STAMP)
            self.assertEqual(stamped["produced_by"], "context_assembly.emit_traced_bundle")
            self.assertEqual(
                stamped["produced_by"],
                f"{emit_traced_bundle.__module__}.{emit_traced_bundle.__qualname__}",
            )
            self.assertNotIn("generated_at", payload)
            self.assertEqual(
                stamped["producer_source_path"].rsplit("/", 1)[-1],
                "context_assembly.py",
            )

    def test_traced_citation_records_the_bundle_path_schema_and_hash(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            stamped = fixture.stamp_bundle()
            bundle = fixture.write_bundle("e12/live_request_e12.json", stamped)
            plain = build_citation_from_bundle_file(
                bundle, root=fixture.root, fixture="SYNTHETIC"
            )
            self.assertNotIn("generated_at", plain)
            self.assertNotIn("produced_by", plain)
            cited = build_traced_citation_from_bundle_file(
                bundle,
                root=fixture.root,
                fixture="SYNTHETIC",
                generated_at=CITATION_STAMP,
            )
            relative = bundle.relative_to(fixture.root).as_posix()
            self.assertEqual(cited["schema"], CITATION_SCHEMA)
            self.assertEqual(cited["artifact_schema"], CITATION_SCHEMA)
            self.assertEqual(cited["artifact_type"], "citation-sample")
            self.assertEqual(
                cited["produced_by"],
                "raw_census.build_traced_citation_from_bundle_file",
            )
            self.assertEqual(
                cited["produced_by"],
                f"{build_traced_citation_from_bundle_file.__module__}."
                f"{build_traced_citation_from_bundle_file.__qualname__}",
            )
            self.assertEqual(cited["source_bundle_path"], relative)
            self.assertEqual(cited["source_bundle_schema"], CITATION_SOURCE_SCHEMA)
            self.assertEqual(cited["source_bundle_sha256"], _sha(bundle))
            self.assertEqual(cited["input_lineage"], [{
                "path": relative,
                "schema": CITATION_SOURCE_SCHEMA,
                "sha256": _sha(bundle),
            }])
            self.assertNotIn("source_integrity", cited)
            self.assertNotEqual(cited["generated_at"], stamped["generated_at"])
            self.assertEqual(
                cited["producer_source_sha256"],
                _sha(Path(build_traced_citation_from_bundle_file.__code__.co_filename)),
            )
            self.assertTrue(cited["traceability_is_not_reproducibility"])
            _aware(cited["generated_at"])

    def test_missing_or_malformed_lineage_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            payload = fixture.payload()
            bare = build_citation_sample(payload, fixture="SYNTHETIC")
            with self.assertRaises(AssemblyError):
                attach_producer_provenance(
                    bare,
                    produced_by="raw_census.build_traced_citation_from_bundle_file",
                    producer_source=Path(build_traced_citation_from_bundle_file.__code__.co_filename),
                    artifact_type="citation-sample",
                    generated_at=CITATION_STAMP,
                    root=fixture.root,
                )
            present = fixture.payload()
            present["source_integrity"][0]["sha256"] = None
            with self.assertRaises(AssemblyError):
                fixture.stamp_bundle(present)
            blocked = fixture.payload()
            blocked["source_integrity"] = [{
                "path": "missing.md",
                "status": "BLOCKED",
                "sha256": "a" * 64,
            }]
            with self.assertRaises(AssemblyError):
                fixture.stamp_bundle(blocked)
            bundle = fixture.write_bundle("bundle.json", fixture.stamp_bundle())
            foreign = build_traced_citation_from_bundle_file(
                bundle, root=fixture.root, fixture="SYNTHETIC", generated_at=CITATION_STAMP
            )
            foreign["source_bundle_sha256"] = "not-a-hash"
            foreign["input_lineage"][0]["sha256"] = "not-a-hash"
            fixture.write_citation(foreign, "live_citation_sample_foreign.json")
            untyped = build_traced_citation_from_bundle_file(
                bundle, root=fixture.root, fixture="SYNTHETIC", generated_at=CITATION_STAMP
            )
            untyped["source_bundle_path"] = None
            fixture.write_citation(untyped, "live_citation_sample_untyped.json")
            rows = {row["path"]: row["classification"] for row in inventory(fixture.root)}
            self.assertEqual(
                rows["06_eval/raw_census/live_citation_sample_foreign.json"], "STALE"
            )
            self.assertEqual(
                rows["06_eval/raw_census/live_citation_sample_untyped.json"], "UNKNOWN"
            )
            with self.assertRaises(CensusError):
                build_traced_citation_from_bundle_file(
                    fixture.root / "missing.json",
                    root=fixture.root,
                    fixture="SYNTHETIC",
                )

    def test_source_or_bundle_mutation_stays_stale_despite_a_later_stamp(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            bundle = fixture.write_bundle("bundle.json", fixture.stamp_bundle())
            cited = build_traced_citation_from_bundle_file(
                bundle,
                root=fixture.root,
                fixture="SYNTHETIC",
                generated_at="2099-01-01T00:00:00+05:30",
            )
            fixture.write_citation(cited, "live_citation_sample_e12.json")
            before = {row["path"]: row["classification"] for row in inventory(fixture.root)}
            self.assertEqual(before["06_eval/context_assembly/bundle.json"], "CURRENT")
            self.assertEqual(
                before["06_eval/raw_census/live_citation_sample_e12.json"], "CURRENT"
            )
            fixture.source.write_bytes(fixture.source.read_bytes() + b"\nchanged\n")
            after = {row["path"]: row for row in inventory(fixture.root)}
            self.assertEqual(after["06_eval/context_assembly/bundle.json"]["classification"], "STALE")
            self.assertEqual(
                after["06_eval/raw_census/live_citation_sample_e12.json"]["classification"],
                "STALE",
            )
            self.assertEqual(
                after["06_eval/context_assembly/bundle.json"]["generated_at"],
                BUNDLE_STAMP,
            )
            reloaded = json.loads(
                (fixture.root / "06_eval/raw_census/live_citation_sample_e12.json").read_text(
                    encoding="utf-8"
                )
            )
            self.assertEqual(reloaded["generated_at"], "2099-01-01T00:00:00+05:30")
            bundle.write_bytes(bundle.read_bytes() + b" ")
            moved = {
                row["path"]: row["classification"] for row in inventory(fixture.root)
            }
            self.assertEqual(
                moved["06_eval/raw_census/live_citation_sample_e12.json"], "STALE"
            )

    def test_two_current_candidates_stay_ambiguous(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            first = fixture.write_bundle(
                "first.json", fixture.stamp_bundle(fixture.payload("query one"), BUNDLE_STAMP)
            )
            second = fixture.write_bundle(
                "second.json",
                fixture.stamp_bundle(fixture.payload("query two"), "2099-01-01T00:00:00+05:30"),
            )
            fixture.write_citation(
                build_traced_citation_from_bundle_file(
                    first, root=fixture.root, fixture="SYNTHETIC", generated_at=CITATION_STAMP
                ),
                "live_citation_sample_a.json",
            )
            fixture.write_citation(
                build_traced_citation_from_bundle_file(
                    second,
                    root=fixture.root,
                    fixture="SYNTHETIC",
                    generated_at="2099-01-01T00:00:01+05:30",
                ),
                "live_citation_sample_b.json",
            )
            records = inventory(fixture.root)
            with self.assertRaises(SelectionError) as bundles:
                select_current(records, kind="bundle")
            self.assertIn("ambiguous", str(bundles.exception))
            with self.assertRaises(SelectionError) as citations:
                select_current(records, kind="citation")
            self.assertIn("ambiguous", str(citations.exception))
            chosen = select_current(
                records,
                kind="bundle",
                policy={"expected_path": "06_eval/context_assembly/first.json"},
            )
            self.assertEqual(chosen["selected_path"], "06_eval/context_assembly/first.json")
            self.assertFalse(chosen["acceptance_granted"])

    def test_provenance_cannot_promote_failed_or_historical_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            unsafe = fixture.stamp_bundle(_make_unsafe(fixture.payload()))
            self.assertFalse(unsafe["check_summary"]["safe_for_acceptance"])
            self.assertTrue(unsafe["traceability_is_not_reproducibility"])
            bundle = fixture.write_bundle("bundle.json", unsafe)
            cited = build_traced_citation_from_bundle_file(
                bundle, root=fixture.root, fixture="SYNTHETIC", generated_at=CITATION_STAMP
            )
            self.assertFalse(cited["safe_for_acceptance"])
            fixture.write_citation(cited, "live_citation_sample_unsafe.json")
            records = inventory(fixture.root)
            chosen = select_current(records, kind="citation")
            self.assertFalse(chosen["acceptance_granted"])
            self.assertFalse(chosen["safe_for_acceptance"])
            with self.assertRaises(SelectionError):
                select_current(records, kind="citation", require_acceptance_safe=True)
            historical = fixture.payload()
            historical["schema"] = "context-assembly-1"
            historical.pop("checks", None)
            historical.pop("check_summary", None)
            historical.pop("checks_are_not_acceptance", None)
            stamped = fixture.stamp_bundle(historical)
            self.assertEqual(stamped["artifact_schema"], "context-assembly-1")
            path = fixture.write_bundle("old.json", stamped)
            record = inspect_artifact(path, fixture.root, kind="bundle")
            self.assertEqual(record["classification"], "HISTORICAL")
            self.assertEqual(record["generated_at"], BUNDLE_STAMP)
            with self.assertRaises(SelectionError):
                select_current([record], kind="bundle")

    def test_a_second_stamp_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            once = fixture.stamp_bundle()
            with self.assertRaises(AssemblyError):
                fixture.stamp_bundle(once)

    def test_filenames_outside_the_inventory_globs_are_not_silent_current_winners(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(directory)
            bundle = fixture.write_bundle(
                "e12/live_request_e12.json", fixture.stamp_bundle()
            )
            cited = build_traced_citation_from_bundle_file(
                bundle, root=fixture.root, fixture="SYNTHETIC", generated_at=CITATION_STAMP
            )
            fixture.write_citation(cited, "e12_citation_sample.json")
            self.assertEqual(inventory(fixture.root), [])
            with self.assertRaises(SelectionError):
                select_current(inventory(fixture.root), kind="bundle")
            explicit = inspect_artifact(bundle, fixture.root, kind="bundle")
            self.assertEqual(explicit["classification"], "CURRENT")
            self.assertEqual(explicit["produced_by"], "context_assembly.emit_traced_bundle")


class LiveProvenanceTests(unittest.TestCase):
    def test_historical_and_e10_bytes_are_unchanged_and_unstamped(self) -> None:
        for rel, (size, digest) in UNCHANGED.items():
            path = ROOT / rel
            data = path.read_bytes()
            self.assertEqual(len(data), size, rel)
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest, rel)
            payload = json.loads(data.decode("utf-8"))
            self.assertNotIn("generated_at", payload, rel)
            self.assertNotIn("produced_by", payload, rel)
            self.assertNotIn("producer_source_sha256", payload, rel)
            self.assertNotIn("input_lineage", payload, rel)

    def test_e10_classification_follows_recorded_hashes(self) -> None:
        bundle = inspect_artifact(ROOT / E10_BUNDLE, ROOT, kind="bundle")
        citation = inspect_artifact(ROOT / E10_CITATION, ROOT, kind="citation")
        mismatched = []
        for row in bundle["recorded_sources"]:
            recorded = row.get("sha256")
            if not isinstance(recorded, str) or not recorded:
                continue
            target = ROOT / row["path"]
            if not target.is_file() or _sha(target) != recorded:
                mismatched.append(row["path"])
        if mismatched:
            self.assertEqual(bundle["classification"], "STALE")
            self.assertEqual(citation["classification"], "STALE")
        else:
            self.assertEqual(bundle["classification"], "CURRENT")
            self.assertEqual(citation["classification"], "CURRENT")
        self.assertIsNone(bundle["generated_at"])
        self.assertIsNone(citation["produced_by"])
        names = {row["path"] for row in inventory(ROOT)}
        self.assertNotIn(E12_BUNDLE, names)
        self.assertNotIn(E12_CITATION, names)

    def test_live_e12_artifacts_match_their_entry_points_and_are_not_accepted(self) -> None:
        bundle_path = ROOT / E12_BUNDLE
        citation_path = ROOT / E12_CITATION
        self.assertTrue(bundle_path.is_file(), "Execution 12 bundle was not produced")
        self.assertTrue(citation_path.is_file(), "Execution 12 citation was not produced")
        bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
        citation = json.loads(citation_path.read_text(encoding="utf-8"))
        self.assertEqual(bundle["produced_by"], "context_assembly.emit_traced_bundle")
        self.assertEqual(
            citation["produced_by"], "raw_census.build_traced_citation_from_bundle_file"
        )
        self.assertEqual(bundle["producer_source_path"], "scripts/context_assembly.py")
        self.assertEqual(citation["producer_source_path"], "scripts/raw_census.py")
        # The stamp is the producer file at emission. A later edit does not rewrite it.
        self.assertEqual(
            bundle["producer_source_sha256"],
            "f425227991b38c618c21266ac7b9c2a2cddf03c09a00a4825f2924801ab87f8c",
        )
        self.assertEqual(
            citation["producer_source_sha256"],
            "e1b333d549be72530a25a89a3385b925da28d254f202f2544f2c803192933c00",
        )
        self.assertEqual(bundle["artifact_type"], "context-bundle")
        self.assertEqual(citation["artifact_type"], "citation-sample")
        self.assertEqual(bundle["artifact_schema"], bundle["schema"])
        self.assertEqual(citation["artifact_schema"], citation["schema"])
        self.assertEqual(bundle["schema"], SCHEMA)
        self.assertEqual(citation["schema"], CITATION_SCHEMA)
        self.assertTrue(bundle["traceability_is_not_reproducibility"])
        self.assertTrue(citation["traceability_is_not_reproducibility"])
        _aware(bundle["generated_at"])
        _aware(citation["generated_at"])
        self.assertEqual(citation["source_bundle_path"], E12_BUNDLE)
        self.assertEqual(citation["source_bundle_schema"], SCHEMA)
        self.assertEqual(citation["source_bundle_sha256"], _sha(bundle_path))
        self.assertEqual(citation["input_lineage"][0]["sha256"], _sha(bundle_path))
        lineage = {
            (row["path"], row["status"], row["sha256"]) for row in bundle["input_lineage"]
        }
        recorded = {
            (row["path"], row["status"], row["sha256"]) for row in bundle["source_integrity"]
        }
        self.assertEqual(lineage, recorded)
        inspected_bundle = inspect_artifact(bundle_path, ROOT, kind="bundle")
        inspected_citation = inspect_artifact(citation_path, ROOT, kind="citation")
        hashed = [row for row in bundle["source_integrity"] if isinstance(row.get("sha256"), str)]
        matches = all(
            (ROOT / row["path"]).is_file() and _sha(ROOT / row["path"]) == row["sha256"]
            for row in hashed
        )
        self.assertTrue(hashed)
        if matches:
            self.assertEqual(inspected_bundle["classification"], "CURRENT")
            self.assertEqual(inspected_citation["classification"], "CURRENT")
            chosen = select_current([inspected_citation], kind="citation")
            self.assertEqual(chosen["selected_path"], E12_CITATION)
            self.assertFalse(chosen["acceptance_granted"])
            self.assertTrue(chosen["checks_are_not_acceptance"])
            self.assertFalse(chosen["safe_for_acceptance"])
        else:
            self.assertEqual(inspected_bundle["classification"], "STALE")
            self.assertEqual(inspected_citation["classification"], "STALE")
            with self.assertRaises(SelectionError):
                select_current([inspected_citation], kind="citation")
        with self.assertRaises(SelectionError):
            select_current([inspected_citation], kind="citation", require_acceptance_safe=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
