#!/usr/bin/env python3
"""Execution 08 tests: schema-2 consumer compatibility and fail-closed integration.

The consumer under test is raw_census.build_citation_sample, the only
non-test reader of a Context Assembly bundle in this workspace. SYNTHETIC cases
build real bundles with assemble() from synthetic lookups, then mutate a copy to
prove the consumer refuses it. The LIVE case runs the real citation path. No
record body and no medical content is read, and no source file is written.
"""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import unittest
from pathlib import Path

from context_assembly import assemble
from evidence_claims import sha256_file
from raw_census import (
    CensusError,
    assert_public,
    build_citation_sample,
    live_outputs,
    lookup_oid,
)

ROOT = Path(__file__).resolve().parents[1]
BODY = "alpha sentence"
BODY_HASH = hashlib.sha256(BODY.encode("utf-8")).hexdigest()


def _sample() -> str:
    return "\n".join([
        "# synthetic fixture",
        "",
        "Cumulative total in this file: 1 entries (`1` owner-typed `O-0001`–`O-0001` + `0` agent/harness `A-0001`–`A-0000` + `0` summary `S-0001`–`S-0000`).",
        "",
        "## O-0001",
        "",
        "2026-01-01 00:00:00 IST",
        f"text sha256 after any marked redaction: `{BODY_HASH}`",
        "~~~~text",
        BODY,
        "~~~~",
        "",
    ])


def _lookup(owner_id: str) -> dict:
    text = _sample()
    raw = text.encode("utf-8")
    return lookup_oid(
        text,
        owner_id,
        source_path="synthetic/fixture.md",
        source_sha256=hashlib.sha256(raw).hexdigest(),
        source_byte_size=len(raw),
        fixture="SYNTHETIC",
    )


def _prov(path: str, line: int = 3) -> dict:
    return {
        "path": path,
        "sha256": "a" * 64,
        "byte_size": 10,
        "line_start": line,
        "line_end": line,
        "section": "synthetic",
        "missing": False,
    }


def _owner_record() -> dict:
    return {
        "record_id": "owner-1",
        "kind": "OWNER_STATED",
        "role": "instruction",
        "text": "Do not send the zip until the owner approves.",
        "project": None,
        "force": True,
        "fixture": "SYNTHETIC",
        "provenance": _prov("synthetic/owner.md"),
    }


def _request(**over) -> dict:
    request = {
        "query": "cite owner record provenance",
        "project": "control_plane",
        "oid_lookups": [_lookup("O-0001")],
        "fixture_label": "SYNTHETIC",
    }
    request.update(over)
    return request


def _bundle(**over) -> dict:
    """A real citation bundle. Both result lists are null because nothing ran."""
    return assemble(_request(**over))


def _failing_bundle() -> dict:
    """A real bundle whose stakeholder-omission check reached a FAIL verdict."""
    return assemble(_request(
        stakeholder_requirements=["hold the external send"],
        dispatch_text="Please proceed with the send now.",
    ))


def _reduction_bundle() -> dict:
    """A real bundle with a non-null reduction result and a promoted statement."""
    return assemble(_request(
        records=[_owner_record()],
        candidate_text="send zip checklist",
        required_phrases=["Do not send the zip"],
    ))


def _by_id(rows: list, check_id: str) -> dict:
    return next(row for row in rows if row["check_id"] == check_id)


def _mutated(bundle: dict) -> dict:
    return copy.deepcopy(bundle)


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


class NullResultTests(unittest.TestCase):
    """A result that did not exist must not become an empty one."""

    def test_schema_2_null_omissions_is_published_as_null(self) -> None:
        bundle = _bundle()
        self.assertIsNone(bundle["omissions"])
        sample = build_citation_sample(bundle, fixture="SYNTHETIC")
        self.assertIsNone(sample["omissions"])
        self.assertNotEqual(sample["omissions"], [])

    def test_schema_2_null_reductions_is_published_as_null(self) -> None:
        bundle = _bundle()
        self.assertIsNone(bundle["reductions"])
        sample = build_citation_sample(bundle, fixture="SYNTHETIC")
        self.assertIsNone(sample["reductions"])
        self.assertNotEqual(sample["reductions"], [])

    def test_non_null_reductions_survive_unchanged(self) -> None:
        bundle = _reduction_bundle()
        self.assertIsInstance(bundle["reductions"], list)
        self.assertEqual(len(bundle["reductions"]), 1)
        sample = build_citation_sample(bundle, fixture="SYNTHETIC")
        self.assertEqual(sample["reductions"], bundle["reductions"])


class StatePreservationTests(unittest.TestCase):
    """A state the consumer did not receive is never converted."""

    def test_not_run_blocked_and_unresolved_states_are_never_converted(self) -> None:
        bundle = _bundle()
        states = {row["check_id"]: row["state"] for row in bundle["checks"]}
        self.assertIn("NOT_RUN", states.values())
        sample = build_citation_sample(bundle, fixture="SYNTHETIC")
        published = {row["check_id"]: row["state"] for row in sample["checks"]}
        self.assertEqual(published, states)
        for row in sample["checks"]:
            if row["state"] in ("NOT_RUN", "BLOCKED", "UNRESOLVED"):
                self.assertIsNone(row["result_count"])
                self.assertFalse(row["safe_for_acceptance"])

    def test_published_counts_match_the_bundle(self) -> None:
        bundle = _failing_bundle()
        sample = build_citation_sample(bundle, fixture="SYNTHETIC")
        for row in sample["checks"]:
            source = _by_id(bundle["checks"], row["check_id"])
            self.assertEqual(row["result_count"], source["result_count"])
            self.assertEqual(row["items_checked"], source["items_checked"])

    def test_no_check_is_published_as_pass_unless_the_bundle_says_pass(self) -> None:
        bundle = _bundle()
        source_pass = {
            row["check_id"] for row in bundle["checks"] if row["state"] == "PASS"
        }
        sample = build_citation_sample(bundle, fixture="SYNTHETIC")
        published_pass = {
            row["check_id"] for row in sample["checks"] if row["state"] == "PASS"
        }
        self.assertEqual(published_pass, source_pass)
        self.assertTrue(source_pass)


class AcceptanceGuardTests(unittest.TestCase):
    """A check result is never acceptance, and acceptance is never raised here."""

    def test_fail_check_cannot_be_promoted_to_acceptance(self) -> None:
        bundle = _failing_bundle()
        self.assertEqual(_by_id(bundle["checks"], "stakeholder-omission")["state"], "FAIL")
        self.assertFalse(bundle["check_summary"]["safe_for_acceptance"])
        sample = build_citation_sample(bundle, fixture="SYNTHETIC")
        self.assertFalse(sample["safe_for_acceptance"])
        self.assertEqual(
            _by_id(sample["checks"], "stakeholder-omission")["state"], "FAIL"
        )
        lying = _mutated(bundle)
        lying["check_summary"]["safe_for_acceptance"] = True
        with self.assertRaises(CensusError):
            build_citation_sample(lying, fixture="SYNTHETIC")

    def test_safe_for_acceptance_false_is_published_and_cannot_be_overridden(self) -> None:
        bundle = _bundle()
        self.assertFalse(bundle["check_summary"]["safe_for_acceptance"])
        sample = build_citation_sample(bundle, fixture="SYNTHETIC")
        self.assertFalse(sample["safe_for_acceptance"])
        self.assertTrue(sample["checks_are_not_acceptance"])
        self.assertTrue(sample["measurement_is_not_acceptance"])

    def test_summary_that_disagrees_with_the_checks_is_refused(self) -> None:
        bundle = _bundle()
        lying = _mutated(bundle)
        lying["check_summary"]["not_run"] = 0
        with self.assertRaises(CensusError):
            build_citation_sample(lying, fixture="SYNTHETIC")
        lying_total = _mutated(bundle)
        lying_total["check_summary"]["total"] = 99
        with self.assertRaises(CensusError):
            build_citation_sample(lying_total, fixture="SYNTHETIC")


class RejectionTests(unittest.TestCase):
    """Malformed, missing or older input is refused, never reinterpreted."""

    def test_schema_1_bundle_is_refused_not_reinterpreted(self) -> None:
        bundle = _bundle()
        self.assertEqual(bundle["schema"], "context-assembly-2")
        old = _mutated(bundle)
        old["schema"] = "context-assembly-1"
        with self.assertRaises(CensusError) as caught:
            build_citation_sample(old, fixture="SYNTHETIC")
        self.assertIn("context-assembly-2", str(caught.exception))
        unversioned = _mutated(bundle)
        del unversioned["schema"]
        with self.assertRaises(CensusError):
            build_citation_sample(unversioned, fixture="SYNTHETIC")

    def test_bundle_without_checks_is_refused(self) -> None:
        bundle = _bundle()
        missing = _mutated(bundle)
        del missing["checks"]
        with self.assertRaises(CensusError):
            build_citation_sample(missing, fixture="SYNTHETIC")
        empty = _mutated(bundle)
        empty["checks"] = []
        with self.assertRaises(CensusError):
            build_citation_sample(empty, fixture="SYNTHETIC")

    def test_malformed_check_row_is_refused(self) -> None:
        bundle = _bundle()
        target = _by_id(bundle["checks"], "source-path-integrity")
        self.assertEqual(target["state"], "NOT_RUN")

        def broken(**changes) -> dict:
            broken_bundle = _mutated(bundle)
            row = _by_id(broken_bundle["checks"], "source-path-integrity")
            for key, value in changes.items():
                if value is ...:
                    row.pop(key, None)
                else:
                    row[key] = value
            return broken_bundle

        cases = {
            "unknown state": broken(state="CLEAN"),
            "no check_id": broken(check_id=...),
            "no purpose": broken(purpose=...),
            "evidence not a list": broken(evidence="none"),
            "safe flag disagrees": broken(safe_for_acceptance=True),
            "row is not an object": _mutated(bundle),
        }
        cases["row is not an object"]["checks"][0] = "not-an-object"
        for label, candidate in cases.items():
            with self.subTest(label):
                with self.assertRaises(CensusError):
                    build_citation_sample(candidate, fixture="SYNTHETIC")

    def test_count_discipline_is_enforced_at_the_consumer(self) -> None:
        bundle = _bundle()
        with_count = _mutated(bundle)
        _by_id(with_count["checks"], "source-path-integrity")["result_count"] = 0
        with self.assertRaises(CensusError):
            build_citation_sample(with_count, fixture="SYNTHETIC")

        verdict_without_count = _mutated(bundle)
        row = _by_id(verdict_without_count["checks"], "contradiction-detection")
        row["result_count"] = None
        with self.assertRaises(CensusError):
            build_citation_sample(verdict_without_count, fixture="SYNTHETIC")

    def test_checks_are_not_acceptance_must_be_true(self) -> None:
        bundle = _bundle()
        self.assertTrue(bundle["checks_are_not_acceptance"])
        lying = _mutated(bundle)
        lying["checks_are_not_acceptance"] = False
        with self.assertRaises(CensusError):
            build_citation_sample(lying, fixture="SYNTHETIC")

    def test_missing_schema_2_key_is_refused(self) -> None:
        bundle = _bundle()
        for key in (
            "omissions",
            "reductions",
            "excluded_from_current_truth",
            "current_truth",
            "cited_owner_records",
        ):
            with self.subTest(key):
                candidate = _mutated(bundle)
                del candidate[key]
                with self.assertRaises(CensusError):
                    build_citation_sample(candidate, fixture="SYNTHETIC")

    def test_unsafe_current_truth_row_is_refused(self) -> None:
        bundle = _bundle()
        self.assertEqual(bundle["current_truth"], [])
        rows = {
            "blocked": {
                "statement_id": "blocked-1",
                "status": "BLOCKED",
                "not_current_truth": False,
                "text": "a sentence",
                "provenance": _prov("synthetic/a.md"),
            },
            "ambiguous": {
                "statement_id": "ambiguous-1",
                "status": "AMBIGUOUS",
                "not_current_truth": False,
                "text": "a sentence",
                "provenance": _prov("synthetic/b.md"),
            },
            "unresolved": {
                "statement_id": "unresolved-1",
                "status": "UNRESOLVED",
                "not_current_truth": False,
                "text": "a sentence",
                "provenance": _prov("synthetic/c.md"),
            },
            "textless": {
                "statement_id": "textless-1",
                "status": "CURRENT",
                "not_current_truth": False,
                "text": None,
                "provenance": _prov("synthetic/d.md"),
            },
            "flagged not current": {
                "statement_id": "flagged-1",
                "status": "CURRENT",
                "not_current_truth": True,
                "text": "a sentence",
                "provenance": _prov("synthetic/e.md"),
            },
            "missing source": {
                "statement_id": "missing-1",
                "status": "CURRENT",
                "not_current_truth": False,
                "text": "a sentence",
                "provenance": {**_prov("synthetic/f.md"), "missing": True},
            },
            "no statement id": {
                "status": "CURRENT",
                "not_current_truth": False,
                "text": "a sentence",
                "provenance": _prov("synthetic/g.md"),
            },
        }
        for label, row in rows.items():
            with self.subTest(label):
                candidate = _mutated(bundle)
                candidate["current_truth"] = [row]
                with self.assertRaises(CensusError):
                    build_citation_sample(candidate, fixture="SYNTHETIC")

    def test_statement_cannot_be_both_current_and_excluded(self) -> None:
        bundle = _bundle()
        self.assertTrue(bundle["excluded_from_current_truth"])
        candidate = _mutated(bundle)
        excluded_id = candidate["excluded_from_current_truth"][0]["statement_id"]
        candidate["current_truth"] = [{
            "statement_id": excluded_id,
            "status": "CURRENT",
            "not_current_truth": False,
            "text": "a sentence",
            "provenance": _prov("synthetic/h.md"),
        }]
        with self.assertRaises(CensusError):
            build_citation_sample(candidate, fixture="SYNTHETIC")

    def test_cited_row_without_oid_citation_is_refused(self) -> None:
        bundle = _bundle()
        self.assertTrue(bundle["cited_owner_records"])
        candidate = _mutated(bundle)
        candidate["cited_owner_records"][0]["oid_citation"] = None
        with self.assertRaises(CensusError):
            build_citation_sample(candidate, fixture="SYNTHETIC")

    def test_citation_body_is_still_refused(self) -> None:
        bundle = _bundle()
        candidate = _mutated(bundle)
        candidate["cited_owner_records"][0]["text"] = BODY
        with self.assertRaises(CensusError):
            build_citation_sample(candidate, fixture="SYNTHETIC")


class EvidencePreservationTests(unittest.TestCase):
    """References, reasons and accounting survive the consumer."""

    def test_evidence_and_reasons_survive_the_consumer(self) -> None:
        bundle = _bundle()
        sample = build_citation_sample(bundle, fixture="SYNTHETIC")
        self.assertEqual(len(sample["checks"]), len(bundle["checks"]))
        for row in sample["checks"]:
            source = _by_id(bundle["checks"], row["check_id"])
            self.assertEqual(row["evidence"], source["evidence"])
            self.assertEqual(row["reason"], source["reason"])
            self.assertEqual(row["purpose"], source["purpose"])
        omission = _by_id(sample["checks"], "stakeholder-omission")
        self.assertTrue(omission["evidence"])
        self.assertIsNotNone(omission["reason"])

    def test_exclusion_accounting_survives_the_consumer(self) -> None:
        bundle = _bundle()
        self.assertTrue(bundle["excluded_from_current_truth"])
        sample = build_citation_sample(bundle, fixture="SYNTHETIC")
        self.assertEqual(
            sample["excluded_from_current_truth"],
            bundle["excluded_from_current_truth"],
        )
        for row in sample["excluded_from_current_truth"]:
            self.assertIn("reason", row)
            self.assertTrue(row["reason"])

    def test_current_truth_is_published_when_the_bundle_is_consistent(self) -> None:
        bundle = _reduction_bundle()
        promoted = [row["statement_id"] for row in bundle["current_truth"]]
        self.assertEqual(promoted, ["owner-1"])
        sample = build_citation_sample(bundle, fixture="SYNTHETIC")
        self.assertEqual(sample["current_truth_ids"], ["owner-1"])
        cited = {row["statement_id"]: row for row in sample["cited_owner_records"]}
        self.assertIn("cite-O-0001", cited)
        self.assertEqual(
            cited["cite-O-0001"]["oid_citation"],
            next(
                row["oid_citation"]
                for row in bundle["cited_owner_records"]
                if row["statement_id"] == "cite-O-0001"
            ),
        )


class LiveCitationTests(unittest.TestCase):
    """LIVE. Reads the owner log through the citation path. Writes nothing."""

    def _live_sample(self) -> dict:
        _, bundle = live_outputs(ROOT)
        citation = assemble({
            "query": "cite owner record provenance",
            "project": "control_plane",
            "oid_lookups": bundle["lookups"],
            "fixture_label": "LIVE",
        })
        return build_citation_sample(citation, fixture="LIVE")

    def test_live_citation_sample_is_fail_closed(self) -> None:
        sample = self._live_sample()
        self.assertEqual(sample["schema"], "raw-oid-citation-sample-2")
        self.assertEqual(sample["source_bundle_schema"], "context-assembly-2")
        self.assertFalse(sample["safe_for_acceptance"])
        self.assertIsNone(sample["omissions"])
        self.assertIsNone(sample["reductions"])
        self.assertEqual(sample["current_truth_ids"], [])
        not_run = [row for row in sample["checks"] if row["state"] == "NOT_RUN"]
        self.assertTrue(not_run)
        for row in not_run:
            self.assertIsNone(row["result_count"])

    def test_live_citation_sample_passes_the_public_guard(self) -> None:
        sample = self._live_sample()
        assert_public(sample)
        self.assertFalse(sample["body_included"])
        self.assertTrue(sample["cited_owner_records"])
        for row in sample["cited_owner_records"]:
            self.assertNotIn("text", row)
            self.assertFalse(row["body_included"])

    def test_live_build_does_not_mutate_sources(self) -> None:
        watched = [
            "raw.md",
            "01_portfolio/L2_ACTIVE_ORDER.md",
            "01_portfolio/OWNER_INSTRUCTION_REGISTER.md",
            "01_portfolio/portfolio_state.yaml",
            "01_portfolio/project_registry.yaml",
            "06_eval/evidence_claims/claims.jsonl",
            "09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md",
            "scripts/execution_gate.py",
        ]
        before = {rel: sha256_file(ROOT / rel) for rel in watched}
        self._live_sample()
        after = {rel: sha256_file(ROOT / rel) for rel in watched}
        self.assertEqual(before, after)


class RegressionTests(unittest.TestCase):
    """Prior suites are executed here, not asserted by comment."""

    def test_prior_execution_suites_still_pass(self) -> None:
        e02 = _load("e08_context_suite", "test_context_assembly.py")
        self.assertEqual(_run(e02.ContextAssemblyTests), 14)
        e03 = _load("e08_census_suite", "test_raw_census.py")
        self.assertEqual(_run(e03.SyntheticCensusTests), 12)


if __name__ == "__main__":
    unittest.main(verbosity=2)
