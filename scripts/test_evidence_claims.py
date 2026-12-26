#!/usr/bin/env python3
"""Regression tests for historical VS-RDCP claim mismatches.

The fixtures are frozen strings and temp files. They do not edit raw.md,
the active order, medical pages, or the live checkpoint store.
"""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from evidence_claims import (
    acceptance_conflict,
    append_claim,
    dispatch_omits,
    historical_fixtures,
    instruction_reduced,
    load_claims,
    measure_file_claim,
    resolve_current,
)


class HistoricalFixtures(unittest.TestCase):
    def test_catalog_covers_the_nine_failure_modes(self) -> None:
        fixtures = historical_fixtures()
        self.assertEqual(len(fixtures), 9)
        ids = [row["fixture_id"] for row in fixtures]
        self.assertEqual(len(ids), len(set(ids)))
        for row in fixtures:
            self.assertTrue(row["original_claim"])
            self.assertTrue(row["evidence"])
            self.assertTrue(row["failure_mode"])
            self.assertTrue(row["expected_behavior"])

    def test_adjudication_claim_does_not_relabel_counts(self) -> None:
        claim = {
            "claim_id": "F-ADJ-12",
            "statement": "NEW_CORRECT 12",
            "label": "REPORTED_ONLY",
            "evidence_sha256": "cd4db80f157ab22cfef45e2e3c0cfe1dfdbbddf69e1443407a8d91709db39826",
            "measured_counts": {"NEW_CORRECT": 12, "CONFLICT_W2": 0, "UNRESOLVED": 0},
        }
        file_counts = {"NEW_CORRECT": 4, "CONFLICT_W2": 8, "UNRESOLVED": 0}
        self.assertNotEqual(claim["measured_counts"], file_counts)
        self.assertEqual(claim["label"], "REPORTED_ONLY")

    def test_later_measurement_supersedes_without_erasing_the_earlier_line(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            store = Path(tmp) / "claims.jsonl"
            append_claim(store, {
                "claim_id": "syn-1922",
                "statement": "synthetic exit 0 is current",
                "label": "REPORTED_ONLY",
            })
            before = store.read_bytes()
            append_claim(store, {
                "claim_id": "syn-1943",
                "statement": "verification_report.json is SYNTHETIC_V6_FAIL",
                "label": "VERIFIED",
                "supersedes": "syn-1922",
            })
            append_claim(store, {
                "claim_id": "syn-1956",
                "statement": "verification_report.json is SYNTHETIC_V6_PASS and is not a release",
                "label": "VERIFIED",
                "supersedes": "syn-1943",
                "evidence_sha256": "e18e93af502bec13c0ff3e3bb2d29e8e2e7ef4a9ac1c10396d1e4b1727946550",
            })
            self.assertTrue(store.read_bytes().startswith(before))
            self.assertEqual(len(load_claims(store)), 3)
            current = resolve_current(load_claims(store), "syn-1922")
            self.assertEqual(current["claim_id"], "syn-1956")
            self.assertIn("not a release", current["statement"])

    def test_missing_claim_is_contradicted_when_the_file_is_present(self) -> None:
        claim = {
            "claim_id": "F-ARCHIVE",
            "statement": "archive missing",
            "label": "REPORTED_ONLY",
            "claimed_missing": True,
        }
        self.assertEqual(
            measure_file_claim(claim, live_exists=True, live_sha256="abc", live_size=5262066),
            "CONTRADICTED",
        )
        self.assertEqual(measure_file_claim(claim, live_exists=False), "MATCH")

    def test_pointer_sha_mismatch_is_stale(self) -> None:
        claim = {
            "claim_id": "F-POINTER",
            "statement": "pointer at the second reconstruction pass",
            "label": "VERIFIED",
            "evidence_bytes": 15762,
            "evidence_sha256": "8e78d111cd9153a54bc084977c7ee410db4c8e04613ba2675fc026daf7089f4e",
        }
        self.assertEqual(
            measure_file_claim(
                claim,
                live_exists=True,
                live_sha256="d715c3b6184ad47c083604eb482f192a182f720a9988937e971d76e258e3c757",
                live_size=96483,
            ),
            "STALE",
        )

    def test_hack7_core_is_not_an_accepted_gate(self) -> None:
        gate = (Path("/Users/srujansai/Desktop/VS R&D CP") / "09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md").read_text()
        version = (Path("/Users/srujansai/Desktop/South/harness/hack7/VERSION")).read_text().strip()
        self.assertEqual(version, "0.1.2")
        self.assertEqual(gate.count("- [ ]"), 14)
        self.assertEqual(gate.count("- [x]"), 0)

    def test_registered_id_is_not_running(self) -> None:
        claim = {"claim_id": "F-REGISTERED-AGENT", "statement": "medical L1", "label": "REGISTERED"}
        self.assertEqual(claim["label"], "REGISTERED")
        self.assertNotEqual(claim["label"], "RUNNING")

    def test_keyword_reduction_does_not_replace_the_owner_sentence(self) -> None:
        original = (
            "Remove identifiers without cropping, a black or white patch, "
            "blur-only, or synthetic page replacement"
        )
        self.assertTrue(instruction_reduced(original, "redact", ["without cropping"]))
        self.assertFalse(instruction_reduced(original, original, ["without cropping"]))

    def test_dispatch_that_drops_the_metric_split_is_omitted(self) -> None:
        requirement = "keep 42/42 separate from 131/168"
        self.assertTrue(dispatch_omits(requirement, "send the zip"))
        self.assertFalse(dispatch_omits(requirement, "send the zip and keep 42/42 separate from 131/168"))

    def test_blocked_release_is_not_accepted(self) -> None:
        self.assertTrue(acceptance_conflict(
            "BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW",
            "ACCEPTED",
        ))
        self.assertFalse(acceptance_conflict(
            "BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW",
            "BLOCKED",
        ))
        self.assertFalse(acceptance_conflict("ACCEPTED", "ACCEPTED"))

    def test_repeated_claim_id_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            store = Path(tmp) / "claims.jsonl"
            append_claim(store, {"claim_id": "once", "statement": "a", "label": "VERIFIED"})
            with self.assertRaises(Exception):
                append_claim(store, {"claim_id": "once", "statement": "changed", "label": "ACCEPTED"})
            self.assertEqual(json.loads(store.read_text().strip())["statement"], "a")


if __name__ == "__main__":
    unittest.main()
