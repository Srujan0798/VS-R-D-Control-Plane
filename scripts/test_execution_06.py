#!/usr/bin/env python3
"""Execution 06 tests: uniqueness-aware anchored-slice resolution.

SYNTHETIC cases build their own line lists and never touch the control plane.
The LIVE cases read the active order through build_live_request. No record body
and no medical content is read, and no source file is written.
"""
from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

from context_assembly import (
    ANCHOR_POLICIES,
    AssemblyError,
    WITHHELD_ORDER_RANGE,
    _anchored_slice,
    assemble,
    build_live_request,
    resolve_anchor,
)
from evidence_claims import sha256_file
from raw_census import POINTER_RE, compare_claim, locate_pointer_claim

ROOT = Path(__file__).resolve().parents[1]


def _lines(count: int, marks: dict[int, str] | None = None) -> list[str]:
    rows = [f"filler line {number}" for number in range(1, count + 1)]
    for number, text in (marks or {}).items():
        rows[number - 1] = text
    return rows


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


class AnchorResolutionTests(unittest.TestCase):
    """SYNTHETIC. Resolution behaviour on constructed line lists."""

    def test_unique_anchor_resolves_without_a_policy(self) -> None:
        lines = _lines(20, {15: "BETA sentence"})
        detail = resolve_anchor(lines, r"BETA sentence", 1)
        self.assertEqual(detail["anchor_status"], "LOCATED")
        self.assertEqual(detail["line_start"], 15)
        self.assertEqual(detail["line_end"], 15)
        self.assertEqual(detail["text"], "BETA sentence")
        self.assertIsNone(detail["status_hint"])
        self.assertEqual(detail["anchor_candidate_count"], 1)
        self.assertEqual(detail["anchor_candidate_lines"], [15])
        self.assertEqual(detail["anchor_first_line"], 15)
        self.assertEqual(detail["anchor_last_line"], 15)
        self.assertEqual(detail["anchor_resolution_method"], "unique_match")
        self.assertEqual(detail["anchor_policy"], "unique")
        self.assertEqual(detail["matched_text_bytes"], len(b"BETA sentence"))
        self.assertEqual(len(detail["matched_text_sha256"]), 64)

    def test_repeated_anchor_without_a_policy_is_ambiguous(self) -> None:
        lines = _lines(20, {5: "ALPHA sentence", 10: "ALPHA sentence"})
        detail = resolve_anchor(lines, r"ALPHA sentence", 1)
        self.assertEqual(detail["anchor_status"], "AMBIGUOUS")
        self.assertEqual(detail["status_hint"], "AMBIGUOUS")
        self.assertIsNone(detail["text"])
        self.assertIsNone(detail["line_start"])
        self.assertIsNone(detail["line_end"])
        self.assertIsNone(detail["matched_text_sha256"])
        self.assertIsNone(detail["matched_text_bytes"])
        self.assertEqual(detail["anchor_candidate_count"], 2)
        self.assertEqual(detail["anchor_candidate_lines"], [5, 10])
        self.assertEqual(detail["anchor_first_line"], 5)
        self.assertEqual(detail["anchor_last_line"], 10)
        self.assertEqual(detail["anchor_resolution_method"], "unresolved_ambiguous")

    def test_no_silent_first_match_fallback(self) -> None:
        lines = _lines(30, {3: "ALPHA sentence", 11: "ALPHA sentence", 27: "ALPHA sentence"})
        detail = resolve_anchor(lines, r"ALPHA sentence", 1)
        self.assertEqual(detail["anchor_status"], "AMBIGUOUS")
        self.assertIsNone(detail["text"])
        self.assertIsNone(detail["line_start"])
        self.assertNotEqual(detail["line_start"], 3)
        self.assertEqual(detail["anchor_candidate_lines"], [3, 11, 27])
        start, end, text, state = _anchored_slice(lines, r"ALPHA sentence", 1)
        self.assertIsNone(text)
        self.assertIsNone(start)
        self.assertIsNone(end)
        self.assertEqual(state, "AMBIGUOUS")

    def test_repeated_anchor_with_an_explicit_valid_policy(self) -> None:
        lines = _lines(20, {5: "ALPHA sentence", 10: "ALPHA sentence"})
        first = resolve_anchor(
            lines, r"ALPHA sentence", 1, policy="first", reason="the audited 18 Dec sentence"
        )
        last = resolve_anchor(
            lines, r"ALPHA sentence", 1, policy="last", reason="newest occurrence governs"
        )
        indexed = resolve_anchor(
            lines, r"ALPHA sentence", 1, policy="index", index=2, reason="second occurrence"
        )
        pinned = resolve_anchor(
            lines, r"ALPHA sentence", 1, policy="line", line=10, reason="pinned to the audited line"
        )
        self.assertEqual(
            (first["anchor_status"], first["line_start"], first["anchor_resolution_method"]),
            ("LOCATED", 5, "policy_first"),
        )
        self.assertEqual(
            (last["anchor_status"], last["line_start"], last["anchor_resolution_method"]),
            ("LOCATED", 10, "policy_last"),
        )
        self.assertEqual(
            (indexed["anchor_status"], indexed["line_start"], indexed["anchor_resolution_method"]),
            ("LOCATED", 10, "policy_index"),
        )
        self.assertEqual(
            (pinned["anchor_status"], pinned["line_start"], pinned["anchor_resolution_method"]),
            ("LOCATED", 10, "policy_line"),
        )
        for detail in (first, last, indexed, pinned):
            self.assertEqual(detail["text"], "ALPHA sentence")
            self.assertEqual(detail["anchor_candidate_count"], 2)
            self.assertEqual(detail["anchor_candidate_lines"], [5, 10])
            self.assertIsNone(detail["status_hint"])
            self.assertIsNotNone(detail["anchor_policy_reason"])
            self.assertEqual(len(detail["matched_text_sha256"]), 64)

    def test_policy_selecting_a_nonexistent_candidate_is_unresolved(self) -> None:
        lines = _lines(20, {5: "ALPHA sentence", 10: "ALPHA sentence"})
        misses = (
            {"policy": "index", "index": 3},
            {"policy": "index", "index": 0},
            {"policy": "index", "index": -1},
            {"policy": "line", "line": 6},
            {"policy": "line", "line": 99},
        )
        for kwargs in misses:
            detail = resolve_anchor(lines, r"ALPHA sentence", 1, reason="deliberate miss", **kwargs)
            self.assertEqual(detail["anchor_status"], "UNRESOLVED")
            self.assertEqual(detail["status_hint"], "UNRESOLVED")
            self.assertIsNone(detail["text"])
            self.assertIsNone(detail["line_start"])
            self.assertIsNone(detail["matched_text_sha256"])
            self.assertEqual(detail["anchor_resolution_method"], "unresolved_policy_no_candidate")
            self.assertEqual(detail["anchor_candidate_lines"], [5, 10])

    def test_missing_anchor_is_not_found_and_invents_nothing(self) -> None:
        lines = _lines(20, {5: "ALPHA sentence"})
        detail = resolve_anchor(lines, r"GAMMA sentence", 1)
        self.assertEqual(detail["anchor_status"], "ANCHOR_NOT_FOUND")
        self.assertEqual(detail["status_hint"], "STALE")
        self.assertIsNone(detail["text"])
        self.assertIsNone(detail["line_start"])
        self.assertEqual(detail["anchor_candidate_count"], 0)
        self.assertEqual(detail["anchor_candidate_lines"], [])
        self.assertIsNone(detail["anchor_first_line"])
        self.assertIsNone(detail["anchor_last_line"])
        self.assertEqual(detail["anchor_resolution_method"], "unresolved_missing")

    def test_anchor_text_changed_changes_the_candidate_set(self) -> None:
        lines = _lines(20, {5: "ALPHA sentence", 10: "ALPHA sentence"})
        before = resolve_anchor(lines, r"^ALPHA sentence$", 1)
        self.assertEqual(before["anchor_status"], "AMBIGUOUS")
        self.assertEqual(before["anchor_candidate_lines"], [5, 10])
        lines[9] = "ALPHA sentence, amended by the owner"
        after = resolve_anchor(lines, r"^ALPHA sentence$", 1)
        self.assertEqual(after["anchor_candidate_lines"], [5])
        self.assertEqual(after["anchor_status"], "LOCATED")
        self.assertEqual(after["line_start"], 5)
        self.assertEqual(after["anchor_resolution_method"], "unique_match")
        self.assertEqual(after["text"], "ALPHA sentence")
        lines[4] = "ALPHA sentence, also amended"
        gone = resolve_anchor(lines, r"^ALPHA sentence$", 1)
        self.assertEqual(gone["anchor_status"], "ANCHOR_NOT_FOUND")
        self.assertIsNone(gone["text"])
        self.assertEqual(gone["anchor_candidate_lines"], [])

    def test_candidate_lines_move_after_a_source_rewrite(self) -> None:
        lines = _lines(20, {5: "ALPHA sentence"})
        before = resolve_anchor(lines, r"ALPHA sentence", 1)
        rewritten = ["inserted header line"] * 7 + lines
        after = resolve_anchor(rewritten, r"ALPHA sentence", 1)
        self.assertEqual(before["line_start"], 5)
        self.assertEqual(after["line_start"], 12)
        self.assertEqual(after["anchor_candidate_lines"], [12])
        self.assertEqual(after["anchor_status"], "LOCATED")
        self.assertEqual(after["text"], "ALPHA sentence")
        self.assertEqual(before["matched_text_sha256"], after["matched_text_sha256"])

    def test_candidate_provenance_records_every_location(self) -> None:
        lines = _lines(40, {4: "ALPHA", 9: "ALPHA", 30: "ALPHA"})
        detail = resolve_anchor(lines, r"ALPHA", 2)
        self.assertEqual(detail["anchor_candidate_count"], 3)
        self.assertEqual(detail["anchor_candidate_lines"], [4, 9, 30])
        self.assertEqual(detail["anchor_first_line"], 4)
        self.assertEqual(detail["anchor_last_line"], 30)
        self.assertEqual(detail["anchor_pattern"], "ALPHA")
        self.assertEqual(detail["anchor_policy"], "unique")
        self.assertEqual(detail["anchor_policy_index"], None)
        self.assertEqual(detail["anchor_policy_line"], None)
        self.assertEqual(detail["anchor_policy_reason"], None)
        self.assertEqual(detail["anchor_status"], "AMBIGUOUS")

    def test_span_is_clamped_to_the_end_of_the_source(self) -> None:
        lines = _lines(10, {10: "ALPHA sentence"})
        detail = resolve_anchor(lines, r"ALPHA sentence", 5)
        self.assertEqual(detail["line_start"], 10)
        self.assertEqual(detail["line_end"], 10)
        self.assertEqual(detail["text"], "ALPHA sentence")

    def test_selection_inside_a_protected_range_is_refused(self) -> None:
        lines = _lines(30, {5: "ALPHA sentence", 12: "ALPHA sentence"})
        detail = resolve_anchor(
            lines,
            r"ALPHA sentence",
            1,
            policy="index",
            index=2,
            reason="second occurrence",
            protected_ranges=((10, 20),),
        )
        self.assertEqual(detail["anchor_status"], "UNRESOLVED")
        self.assertEqual(detail["status_hint"], "UNRESOLVED")
        self.assertEqual(detail["anchor_resolution_method"], "unresolved_protected_range")
        self.assertIsNone(detail["text"])
        self.assertIsNone(detail["line_start"])
        self.assertEqual(detail["anchor_candidate_lines"], [5, 12])
        self.assertEqual(detail["anchor_protected_ranges"], [[10, 20]])
        unique_inside = resolve_anchor(
            _lines(30, {12: "ALPHA sentence"}),
            r"ALPHA sentence",
            1,
            protected_ranges=((10, 20),),
        )
        self.assertEqual(unique_inside["anchor_status"], "UNRESOLVED")
        self.assertIsNone(unique_inside["text"])
        outside = resolve_anchor(
            _lines(30, {5: "ALPHA sentence"}),
            r"ALPHA sentence",
            1,
            protected_ranges=((10, 20),),
        )
        self.assertEqual(outside["anchor_status"], "LOCATED")
        self.assertEqual(outside["line_start"], 5)
        self.assertEqual(outside["text"], "ALPHA sentence")


class AnchorPolicyGuardTests(unittest.TestCase):
    """SYNTHETIC. A declared policy must be auditable."""

    def test_explicit_policy_requires_a_reason(self) -> None:
        lines = _lines(10, {3: "ALPHA"})
        for policy in ("first", "last", "index", "line"):
            with self.assertRaises(AssemblyError):
                resolve_anchor(lines, r"ALPHA", 1, policy=policy)
            with self.assertRaises(AssemblyError):
                resolve_anchor(lines, r"ALPHA", 1, policy=policy, reason="   ")

    def test_unknown_policy_is_refused(self) -> None:
        lines = _lines(10, {3: "ALPHA"})
        with self.assertRaises(AssemblyError):
            resolve_anchor(lines, r"ALPHA", 1, policy="newest", reason="not a declared policy")

    def test_declared_policies_are_the_documented_set(self) -> None:
        self.assertEqual(ANCHOR_POLICIES, frozenset({"unique", "first", "last", "index", "line"}))


class LiveAnchorTests(unittest.TestCase):
    """LIVE. Reads the active order through build_live_request. Writes nothing."""

    def test_live_repeated_anchor_is_not_silently_resolved(self) -> None:
        result = assemble(build_live_request(ROOT))
        statement = next(
            row for row in result["statements"] if row["statement_id"] == "no-agent-send"
        )
        self.assertEqual(statement["status"], "AMBIGUOUS")
        self.assertTrue(statement["not_current_truth"])
        self.assertIsNone(statement["text"])
        prov = statement["provenance"]
        self.assertEqual(prov["anchor_status"], "AMBIGUOUS")
        self.assertEqual(prov["anchor_resolution_method"], "unresolved_ambiguous")
        self.assertEqual(prov["anchor_policy"], "unique")
        self.assertGreater(prov["anchor_candidate_count"], 1)
        self.assertEqual(prov["anchor_candidate_count"], len(prov["anchor_candidate_lines"]))
        self.assertEqual(prov["anchor_first_line"], prov["anchor_candidate_lines"][0])
        self.assertEqual(prov["anchor_last_line"], prov["anchor_candidate_lines"][-1])
        self.assertIsNone(prov["line_start"])
        self.assertIsNone(prov["matched_text_sha256"])

    def test_live_unique_anchors_still_resolve_with_full_provenance(self) -> None:
        request = build_live_request(ROOT)
        rows = {record["record_id"]: record for record in request["records"]}
        for record_id in ("pointer-pause-19", "pointer-how-l2", "pointer-pause-1620", "vinay-2205"):
            prov = rows[record_id]["provenance"]
            self.assertEqual(prov["anchor_status"], "LOCATED")
            self.assertEqual(prov["anchor_candidate_count"], 1)
            self.assertEqual(prov["anchor_resolution_method"], "unique_match")
            self.assertEqual(prov["anchor_candidate_lines"], [prov["line_start"]])
            self.assertIsNotNone(prov["matched_text_sha256"])
            self.assertGreater(prov["matched_text_bytes"], 0)
            self.assertIsNotNone(rows[record_id]["text"])

    def test_live_request_carries_no_invented_dispatch_text(self) -> None:
        request = build_live_request(ROOT)
        self.assertIsNone(request["dispatch_text"])
        result = assemble(request)
        # Execution 07 changed the schema: a check that did not run reports
        # null, never a zero that would read as a clean result.
        self.assertIsNone(result["omissions"])
        check = next(
            row for row in result["checks"] if row["check_id"] == "stakeholder-omission"
        )
        self.assertEqual(check["state"], "NOT_RUN")
        self.assertIsNone(check["result_count"])
        self.assertFalse(check["safe_for_acceptance"])

    def test_live_anchor_provenance_reaches_statements(self) -> None:
        result = assemble(build_live_request(ROOT))
        anchored = [
            row for row in result["statements"] if "anchor_status" in row["provenance"]
        ]
        self.assertGreaterEqual(len(anchored), 6)
        for row in anchored:
            prov = row["provenance"]
            for key in (
                "anchor_pattern",
                "anchor_policy",
                "anchor_candidate_count",
                "anchor_candidate_lines",
                "anchor_first_line",
                "anchor_last_line",
                "anchor_resolution_method",
            ):
                self.assertIn(key, prov)
            self.assertEqual(prov["anchor_candidate_count"], len(prov["anchor_candidate_lines"]))

    def test_live_pointer_behaviour_is_unchanged(self) -> None:
        order_text = (ROOT / "01_portfolio" / "L2_ACTIVE_ORDER.md").read_text(encoding="utf-8")
        lines = order_text.splitlines()
        claim = locate_pointer_claim(order_text)
        self.assertEqual(claim["parse_status"], "parsed")
        self.assertEqual(claim["discovery"], "content_addressed")
        self.assertEqual(len(claim["pointer_candidates"]), 1)
        self.assertRegex(lines[claim["line_number"] - 1], POINTER_RE)
        compared = compare_claim({"total": 1}, claim)
        self.assertFalse(compared["forced_agreement"])
        self.assertFalse(compared["sources_edited"])
        self.assertEqual(compared["status"], "DISAGREES")
        rows = {record["record_id"]: record for record in build_live_request(ROOT)["records"]}
        prov = rows["pointer-entry-count"]["provenance"]
        self.assertEqual(prov["anchor_candidate_lines"], claim["pointer_candidates"])
        self.assertEqual(prov["anchor_malformed_candidate_lines"], claim["malformed_candidates"])
        self.assertEqual(prov["anchor_status"], "LOCATED")

    def test_live_request_does_not_mutate_sources(self) -> None:
        watched = [
            "raw.md",
            "01_portfolio/L2_ACTIVE_ORDER.md",
            "01_portfolio/OWNER_INSTRUCTION_REGISTER.md",
            "01_portfolio/portfolio_state.yaml",
            "09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md",
            "scripts/execution_gate.py",
        ]
        before = {rel: sha256_file(ROOT / rel) for rel in watched}
        assemble(build_live_request(ROOT))
        after = {rel: sha256_file(ROOT / rel) for rel in watched}
        self.assertEqual(before, after)

    def test_live_protected_range_is_recorded_and_enforced(self) -> None:
        request = build_live_request(ROOT)
        rows = {record["record_id"]: record for record in request["records"]}
        prov = rows["no-agent-send"]["provenance"]
        low, high = WITHHELD_ORDER_RANGE
        self.assertEqual(WITHHELD_ORDER_RANGE, (720, 738))
        self.assertEqual(prov["anchor_protected_ranges"], [[720, 738]])
        self.assertEqual(prov["anchor_policy"], "unique")
        candidates = prov["anchor_candidate_lines"]
        self.assertEqual(prov["anchor_candidate_count"], len(candidates))
        if candidates:
            self.assertEqual(prov["anchor_first_line"], candidates[0])
            self.assertEqual(prov["anchor_last_line"], candidates[-1])
        # A non-unique set is not an owner choice. No candidate is promoted.
        if prov["anchor_status"] != "LOCATED":
            if (
                rows["no-agent-send"]["text"] is not None
                or prov["matched_text_sha256"] is not None
                or prov["line_start"] is not None
            ):
                self.fail("unresolved no-agent-send anchor emitted text, a hash, or a line")
            self.assertIn(
                prov["anchor_status"], ("AMBIGUOUS", "ANCHOR_NOT_FOUND", "UNRESOLVED")
            )
        else:
            start = prov["line_start"]
            end = prov["line_end"]
            self.assertIsInstance(start, int)
            self.assertIsInstance(end, int)
            self.assertFalse(start <= high and low <= end)
        withheld = rows["pointer-medical-tail-withheld"]
        if withheld["text"] is not None:
            self.fail("withheld record emitted text")
        self.assertTrue(withheld["citation_only"])
        self.assertEqual(
            (withheld["provenance"]["line_start"], withheld["provenance"]["line_end"]),
            (low, high),
        )

    def test_live_policy_cannot_pull_withheld_text(self) -> None:
        order_lines = (ROOT / "01_portfolio" / "L2_ACTIVE_ORDER.md").read_text(
            encoding="utf-8"
        ).splitlines()
        low, high = WITHHELD_ORDER_RANGE
        self.assertEqual((low, high), (720, 738))
        self.assertGreaterEqual(len(order_lines), high)
        discovered = resolve_anchor(
            order_lines,
            r"No agent sends",
            1,
            protected_ranges=(WITHHELD_ORDER_RANGE,),
        )
        self.assertEqual(discovered["anchor_policy"], "unique")
        self.assertEqual(discovered["anchor_protected_ranges"], [[low, high]])
        candidates = discovered["anchor_candidate_lines"]
        self.assertEqual(discovered["anchor_candidate_count"], len(candidates))
        if candidates:
            self.assertEqual(discovered["anchor_first_line"], candidates[0])
            self.assertEqual(discovered["anchor_last_line"], candidates[-1])
        if len(candidates) != 1:
            self.assertIn(
                discovered["anchor_status"], ("AMBIGUOUS", "ANCHOR_NOT_FOUND", "UNRESOLVED")
            )
            if discovered["text"] is not None or discovered["line_start"] is not None:
                self.fail("ambiguous live anchor emitted text or a line")
        elif discovered["line_start"] is not None:
            start = discovered["line_start"]
            end = discovered["line_end"]
            self.assertFalse(start <= high and low <= end)
        for offset, line_no in enumerate(candidates, start=1):
            if not (low <= line_no <= high):
                continue
            probe = resolve_anchor(
                order_lines,
                r"No agent sends",
                1,
                policy="index",
                index=offset,
                reason="probe of a live candidate inside the recorded withheld range",
                protected_ranges=(WITHHELD_ORDER_RANGE,),
            )
            self.assertEqual(probe["anchor_status"], "UNRESOLVED")
            self.assertEqual(probe["anchor_resolution_method"], "unresolved_protected_range")
            if (
                probe["text"] is not None
                or probe["matched_text_sha256"] is not None
                or probe["line_start"] is not None
            ):
                self.fail("withheld-range probe emitted text, a hash, or a line")
        # The live candidate set can sit entirely outside the range. A memory
        # copy gets one synthetic match on the first withheld line so the
        # refusal is exercised without reading or choosing an order line.
        planted = list(order_lines)
        planted[low - 1] = "No agent sends synthetic range probe"
        refused = resolve_anchor(
            planted,
            r"No agent sends",
            1,
            policy="line",
            line=low,
            reason="synthetic probe planted on the recorded withheld line",
            protected_ranges=(WITHHELD_ORDER_RANGE,),
        )
        self.assertIn(low, refused["anchor_candidate_lines"])
        self.assertEqual(refused["anchor_policy"], "line")
        self.assertEqual(refused["anchor_status"], "UNRESOLVED")
        self.assertEqual(refused["anchor_resolution_method"], "unresolved_protected_range")
        if (
            refused["text"] is not None
            or refused["matched_text_sha256"] is not None
            or refused["line_start"] is not None
            or refused["line_end"] is not None
        ):
            self.fail("synthetic withheld-line probe emitted text, a hash, or a line")


class RegressionTests(unittest.TestCase):
    """Prior suites are executed here, not asserted by comment."""

    def test_prior_execution_suites_still_pass(self) -> None:
        e02 = _load("e06_context_suite", "test_context_assembly.py")
        self.assertEqual(_run(e02.ContextAssemblyTests), 14)
        e03 = _load("e06_census_suite", "test_raw_census.py")
        self.assertEqual(_run(e03.SyntheticCensusTests), 12)


if __name__ == "__main__":
    unittest.main()
