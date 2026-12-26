#!/usr/bin/env python3
"""Execution 07 tests: check states, blocked evidence and acceptance-state integrity.

SYNTHETIC cases build their own requests and never touch the control plane.
The LIVE cases read the active order through build_live_request. No record body
and no medical content is read, and no source file is written.
"""
from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

from context_assembly import (
    CHECK_STATES,
    AssemblyError,
    _check,
    assemble,
    build_live_request,
)
from evidence_claims import sha256_file

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "context-assembly-2"


def _prov(path: str, line: int = 1, sha: str | None = "a" * 64) -> dict:
    return {
        "path": path,
        "sha256": sha,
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
        "provenance": _prov("synthetic/owner.md", 3),
    }


def _base(**over) -> dict:
    request = {
        "query": "synthetic check state query",
        "records": [_owner_record()],
    }
    request.update(over)
    return request


def _by_id(result: dict, check_id: str) -> dict:
    return next(row for row in result["checks"] if row["check_id"] == check_id)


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


class CheckStateTests(unittest.TestCase):
    """SYNTHETIC. One check state per case."""

    def test_successful_check_with_zero_findings_is_pass(self) -> None:
        result = assemble(_base(
            source_integrity=[
                {"path": "synthetic/a.md", "status": "PRESENT", "sha256": "b" * 64},
                {"path": "synthetic/b.md", "status": "EXPECTED_ABSENT"},
            ],
            stakeholder_requirements=["hold the external send"],
            dispatch_text="Please hold the external send until the owner approves.",
        ))
        integrity = _by_id(result, "source-path-integrity")
        self.assertEqual(integrity["state"], "PASS")
        self.assertEqual(integrity["result_count"], 0)
        self.assertEqual(integrity["items_checked"], 2)
        self.assertTrue(integrity["safe_for_acceptance"])
        omission = _by_id(result, "stakeholder-omission")
        self.assertEqual(omission["state"], "PASS")
        self.assertEqual(omission["result_count"], 0)
        self.assertTrue(omission["safe_for_acceptance"])
        self.assertIsNotNone(result["omissions"])

    def test_successful_check_with_findings_is_fail(self) -> None:
        result = assemble(_base(
            records=[_owner_record(), {
                "record_id": "count-a",
                "kind": "SOURCE_EVIDENCE",
                "role": "fact",
                "text": "The checklist count is 4.",
                "project": None,
                "fixture": "SYNTHETIC",
                "contradicts": ["count-b"],
                "provenance": _prov("synthetic/a.md", 1),
            }, {
                "record_id": "count-b",
                "kind": "SOURCE_EVIDENCE",
                "role": "fact",
                "text": "The checklist count is 12.",
                "project": None,
                "fixture": "SYNTHETIC",
                "provenance": _prov("synthetic/b.md", 2),
            }],
            stakeholder_requirements=["hold the external send"],
            dispatch_text="Rerank the local notes and write a summary.",
        ))
        contradiction = _by_id(result, "contradiction-detection")
        self.assertEqual(contradiction["state"], "FAIL")
        self.assertEqual(contradiction["result_count"], 1)
        self.assertFalse(contradiction["safe_for_acceptance"])
        omission = _by_id(result, "stakeholder-omission")
        self.assertEqual(omission["state"], "FAIL")
        self.assertEqual(omission["result_count"], 1)
        self.assertEqual(len(result["omissions"]), 1)

    def test_check_that_cannot_run_due_to_ambiguous_evidence_is_not_run(self) -> None:
        result = assemble(_base(
            stakeholder_requirements=["without date", "let me know any blockers are there"],
            dispatch_text=None,
            dispatch_anchor={
                "anchor_status": "AMBIGUOUS",
                "anchor_resolution_method": "unresolved_ambiguous",
                "anchor_candidate_count": 24,
            },
        ))
        omission = _by_id(result, "stakeholder-omission")
        self.assertEqual(omission["state"], "NOT_RUN")
        self.assertIsNone(omission["result_count"])
        self.assertFalse(omission["safe_for_acceptance"])
        self.assertIn("unresolved_ambiguous", omission["reason"])
        self.assertIsNone(result["omissions"])

    def test_check_blocked_by_a_missing_source_is_blocked(self) -> None:
        result = assemble(_base(source_integrity=[
            {"path": "synthetic/present.md", "status": "PRESENT", "sha256": "b" * 64},
            {
                "path": "synthetic/concerns.md",
                "status": "BLOCKED",
                "sha256": None,
                "reason": "ordered path absent and the index names no usable relocation",
            },
        ]))
        integrity = _by_id(result, "source-path-integrity")
        self.assertEqual(integrity["state"], "BLOCKED")
        self.assertIsNone(integrity["result_count"])
        self.assertFalse(integrity["safe_for_acceptance"])
        self.assertEqual(integrity["evidence"][0]["path"], "synthetic/concerns.md")

        protected = assemble(_base(
            stakeholder_requirements=["without date"],
            dispatch_text=None,
            dispatch_anchor={
                "anchor_status": "UNRESOLVED",
                "anchor_resolution_method": "unresolved_protected_range",
                "anchor_candidate_count": 24,
            },
        ))
        self.assertEqual(_by_id(protected, "stakeholder-omission")["state"], "BLOCKED")

    def test_check_with_stale_or_unresolved_evidence_is_unresolved(self) -> None:
        ambiguous_side = assemble(_base(records=[_owner_record(), {
            "record_id": "left",
            "kind": "SOURCE_EVIDENCE",
            "role": "fact",
            "text": "The count is 4.",
            "project": None,
            "fixture": "SYNTHETIC",
            "contradicts": ["right"],
            "provenance": _prov("synthetic/left.md", 1),
        }, {
            "record_id": "right",
            "kind": "SOURCE_EVIDENCE",
            "role": "fact",
            "text": None,
            "citation_only": True,
            "status_hint": "AMBIGUOUS",
            "project": None,
            "fixture": "SYNTHETIC",
            "provenance": _prov("synthetic/right.md", 2),
        }]))
        contradiction = _by_id(ambiguous_side, "contradiction-detection")
        self.assertEqual(contradiction["state"], "UNRESOLVED")
        self.assertIsNone(contradiction["result_count"])
        self.assertEqual(len(ambiguous_side["contradictions_unevaluated"]), 1)
        self.assertEqual(ambiguous_side["contradictions"], [])

        unmeasured = assemble(_base(file_claims=[{
            "claim_id": "snap-unmeasured",
            "statement": "no comparable measurement exists",
            "evidence_path": "synthetic/unmeasured.md",
            "live_exists": True,
            "fixture": "SYNTHETIC",
        }]))
        claim_check = _by_id(unmeasured, "evidence-claim-measurement")
        self.assertEqual(claim_check["state"], "UNRESOLVED")
        self.assertIsNone(claim_check["result_count"])

        stale_anchor = assemble(_base(records=[{
            "record_id": "anchored-stale",
            "kind": "SOURCE_EVIDENCE",
            "role": "fact",
            "text": "an anchored sentence that no longer matches",
            "status_hint": "STALE",
            "project": None,
            "force": True,
            "fixture": "SYNTHETIC",
            "provenance": {**_prov("synthetic/order.md", 9), "anchor_status": "LOCATED"},
        }]))
        self.assertEqual(_by_id(stale_anchor, "anchored-evidence-currency")["state"], "UNRESOLVED")

    def test_not_run_check_never_reports_a_zero_or_a_pass(self) -> None:
        result = assemble(_base(
            stakeholder_requirements=["without date"],
            dispatch_text=None,
            dispatch_anchor={
                "anchor_status": "AMBIGUOUS",
                "anchor_resolution_method": "unresolved_ambiguous",
                "anchor_candidate_count": 24,
            },
        ))
        for row in result["checks"]:
            self.assertIn(row["state"], CHECK_STATES)
            if row["state"] in ("PASS", "FAIL"):
                self.assertIsInstance(row["result_count"], int)
            else:
                self.assertIsNone(row["result_count"])
                self.assertFalse(row["safe_for_acceptance"])
        self.assertIsNone(result["omissions"])
        self.assertIsNone(result["reductions"])
        self.assertFalse(result["check_summary"]["safe_for_acceptance"])

    def test_check_builder_refuses_a_count_without_a_verdict(self) -> None:
        with self.assertRaises(AssemblyError):
            _check("x", "purpose", "NOT_RUN", result_count=0)
        with self.assertRaises(AssemblyError):
            _check("x", "purpose", "BLOCKED", result_count=0)
        with self.assertRaises(AssemblyError):
            _check("x", "purpose", "PASS")
        with self.assertRaises(AssemblyError):
            _check("x", "purpose", "CLEAN", result_count=0)
        built = _check("x", "purpose", "FAIL", result_count=2)
        self.assertEqual(built["result_count"], 2)
        self.assertFalse(built["safe_for_acceptance"])

    def test_check_summary_matches_the_checks(self) -> None:
        result = assemble(_base())
        summary = result["check_summary"]
        self.assertEqual(summary["total"], len(result["checks"]))
        for state, key in (
            ("PASS", "pass"),
            ("FAIL", "fail"),
            ("NOT_RUN", "not_run"),
            ("BLOCKED", "blocked"),
            ("UNRESOLVED", "unresolved"),
        ):
            self.assertEqual(
                summary[key], sum(1 for row in result["checks"] if row["state"] == state)
            )
        self.assertEqual(
            summary["safe_for_acceptance"],
            all(row["state"] == "PASS" for row in result["checks"]),
        )
        self.assertTrue(result["checks_are_not_acceptance"])
        self.assertEqual(result["schema"], SCHEMA)

    def test_evidence_references_are_preserved_through_the_output(self) -> None:
        result = assemble(_base(
            records=[_owner_record(), {
                "record_id": "count-a",
                "kind": "SOURCE_EVIDENCE",
                "role": "fact",
                "text": "The checklist count is 4.",
                "project": None,
                "fixture": "SYNTHETIC",
                "contradicts": ["count-b"],
                "provenance": _prov("synthetic/a.md", 1),
            }, {
                "record_id": "count-b",
                "kind": "SOURCE_EVIDENCE",
                "role": "fact",
                "text": "The checklist count is 12.",
                "project": None,
                "fixture": "SYNTHETIC",
                "provenance": _prov("synthetic/b.md", 2),
            }],
            file_claims=[{
                "claim_id": "snap-stale",
                "statement": "the stored hash is old",
                "evidence_path": "synthetic/stale.md",
                "evidence_bytes": 10,
                "evidence_sha256": "11" * 32,
                "live_exists": True,
                "live_size": 20,
                "live_sha256": "22" * 32,
                "fixture": "SYNTHETIC",
            }],
        ))
        statement_ids = {row["statement_id"] for row in result["statements"]}
        contradiction = _by_id(result, "contradiction-detection")
        self.assertTrue(contradiction["evidence"])
        for item in contradiction["evidence"]:
            self.assertIn(item["left"], statement_ids)
            self.assertIn(item["right"], statement_ids)
        claim_check = _by_id(result, "evidence-claim-measurement")
        self.assertTrue(claim_check["evidence"])
        self.assertEqual(claim_check["evidence"][0]["claim_id"], "snap-stale")
        self.assertEqual(claim_check["evidence"][0]["measurement"], "STALE")
        self.assertEqual(claim_check["evidence"][0]["path"], "synthetic/stale.md")

    def test_excluded_statements_are_accounted_for_with_a_reason(self) -> None:
        result = assemble(_base(records=[_owner_record(), {
            "record_id": "ambiguous-anchor",
            "kind": "SOURCE_EVIDENCE",
            "role": "fact",
            "text": None,
            "citation_only": True,
            "status_hint": "AMBIGUOUS",
            "project": None,
            "force": True,
            "fixture": "SYNTHETIC",
            "provenance": _prov("synthetic/order.md", 417),
        }]))
        excluded = result["excluded_from_current_truth"]
        self.assertEqual(len(excluded), 1)
        self.assertEqual(excluded[0]["statement_id"], "ambiguous-anchor")
        self.assertEqual(excluded[0]["status"], "AMBIGUOUS")
        self.assertTrue(excluded[0]["reason"])
        self.assertEqual(
            len(excluded),
            sum(1 for row in result["statements"] if row["not_current_truth"]),
        )


class NoPromotionTests(unittest.TestCase):
    """SYNTHETIC and LIVE. Blocked, ambiguous and textless evidence stays out of current truth."""

    def test_blocked_and_ambiguous_statements_are_not_promoted(self) -> None:
        result = assemble(_base(records=[_owner_record(), {
            "record_id": "blocked-source",
            "kind": "SOURCE_EVIDENCE",
            "role": "fact",
            "text": None,
            "citation_only": True,
            "status_hint": "BLOCKED",
            "project": None,
            "force": True,
            "fixture": "SYNTHETIC",
            "provenance": _prov("synthetic/blocked.md", 1),
        }, {
            "record_id": "ambiguous-anchor",
            "kind": "SOURCE_EVIDENCE",
            "role": "fact",
            "text": None,
            "citation_only": True,
            "status_hint": "AMBIGUOUS",
            "project": None,
            "force": True,
            "fixture": "SYNTHETIC",
            "provenance": _prov("synthetic/order.md", 417),
        }]))
        statement_ids = {row["statement_id"] for row in result["statements"]}
        self.assertIn("blocked-source", statement_ids)
        self.assertIn("ambiguous-anchor", statement_ids)
        current_ids = {row["statement_id"] for row in result["current_truth"]}
        self.assertNotIn("blocked-source", current_ids)
        self.assertNotIn("ambiguous-anchor", current_ids)
        promotion = _by_id(result, "current-truth-promotion")
        self.assertEqual(promotion["state"], "PASS")
        self.assertEqual(promotion["result_count"], 0)

    def test_textless_statement_is_never_current_truth(self) -> None:
        result = assemble(_base(records=[_owner_record(), {
            "record_id": "file-citation",
            "kind": "SOURCE_EVIDENCE",
            "role": "fact",
            "text": None,
            "citation_only": True,
            "project": None,
            "fixture": "SYNTHETIC",
            "force": True,
            "provenance": _prov("synthetic/raw.md", 100),
        }]))
        citation = next(row for row in result["statements"] if row["statement_id"] == "file-citation")
        self.assertIsNone(citation["text"])
        self.assertEqual(citation["status"], "CITED")
        self.assertTrue(citation["not_current_truth"])
        self.assertNotIn("file-citation", {row["statement_id"] for row in result["current_truth"]})

    def test_live_bundle_promotes_nothing_without_evidence(self) -> None:
        result = assemble(build_live_request(ROOT))
        for row in result["current_truth"]:
            self.assertNotIn(row["status"], ("BLOCKED", "AMBIGUOUS", "UNRESOLVED"))
            self.assertIsNotNone(row["text"])
            self.assertFalse(row["provenance"].get("missing"))
        promotion = _by_id(result, "current-truth-promotion")
        self.assertEqual(promotion["state"], "PASS")
        self.assertEqual(promotion["result_count"], 0)
        self.assertEqual(promotion["items_checked"], len(result["statements"]))


class LiveCheckStateTests(unittest.TestCase):
    """LIVE. Reads the active order through build_live_request. Writes nothing."""

    def test_live_checks_report_every_state_without_a_false_zero(self) -> None:
        result = assemble(build_live_request(ROOT))
        self.assertEqual(result["schema"], SCHEMA)
        states = {row["check_id"]: row["state"] for row in result["checks"]}
        self.assertEqual(states["source-path-integrity"], "BLOCKED")
        self.assertEqual(states["stakeholder-omission"], "NOT_RUN")
        self.assertIsNone(_by_id(result, "stakeholder-omission")["result_count"])
        self.assertIsNone(result["omissions"])
        for row in result["checks"]:
            if row["state"] not in ("PASS", "FAIL"):
                self.assertIsNone(row["result_count"])
                self.assertFalse(row["safe_for_acceptance"])
        self.assertFalse(result["check_summary"]["safe_for_acceptance"])

    def test_live_check_evidence_references_resolve(self) -> None:
        result = assemble(build_live_request(ROOT))
        statement_ids = {row["statement_id"] for row in result["statements"]}
        for row in result["checks"]:
            self.assertIsInstance(row["evidence"], list)
            for item in row["evidence"]:
                if "statement_id" in item:
                    self.assertIn(item["statement_id"], statement_ids)
                if "claim_id" in item:
                    self.assertIn(item["claim_id"], statement_ids)
                if "path" in item:
                    self.assertIsInstance(item["path"], str)

    def test_live_request_does_not_mutate_sources(self) -> None:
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
        assemble(build_live_request(ROOT))
        after = {rel: sha256_file(ROOT / rel) for rel in watched}
        self.assertEqual(before, after)


class RegressionTests(unittest.TestCase):
    """Prior suites are executed here, not asserted by comment."""

    def test_prior_execution_suites_still_pass(self) -> None:
        e02 = _load("e07_context_suite", "test_context_assembly.py")
        self.assertEqual(_run(e02.ContextAssemblyTests), 14)
        e03 = _load("e07_census_suite", "test_raw_census.py")
        self.assertEqual(_run(e03.SyntheticCensusTests), 12)


if __name__ == "__main__":
    unittest.main()
