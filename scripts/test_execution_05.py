#!/usr/bin/env python3
"""Execution 05 tests: content-addressed pointer and context source-path integrity.

SYNTHETIC cases build their own order text and temporary roots. The LIVE cases
read the active order and the bounded live request. No record body and no
medical content is read.
"""
from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

from context_assembly import (
    CONCERNS_PATH,
    SOURCE_VAULT_INDEX,
    assemble,
    build_live_request,
    resolve_source_path,
)
from evidence_claims import sha256_file
from raw_census import (
    POINTER_RE,
    compare_claim,
    locate_pointer_claim,
    parse_pointer_claim,
)

ROOT = Path(__file__).resolve().parents[1]
POINTER = (
    "Raw owner memory was append-only updated through `O-1052`: 1,052 O + 1,098 A + 18 S"
    " = 2,168 entries, 7,305,892 bytes, SHA-256"
    " `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a`"
)
MEASURED = {
    "total": 2168,
    "O": {"count": 1052, "first_id": "O-0001", "last_id": "O-1052"},
    "A": {"count": 1098, "first_id": "A-0001", "last_id": "A-1098"},
    "S": {"count": 18, "first_id": "S-0001", "last_id": "S-0018"},
    "byte_size": 7305892,
    "sha256": "11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a",
}


def _order(*, lines: int = 10, pointer_at: tuple[int, ...] = (5,), text: str = POINTER) -> str:
    rows = [f"filler line {number}" for number in range(1, lines + 1)]
    for number in pointer_at:
        rows[number - 1] = text
    return "\n".join(rows) + "\n"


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


class PointerDiscoveryTests(unittest.TestCase):
    def test_pointer_is_found_after_moving_across_lines(self) -> None:
        early = locate_pointer_claim(_order(lines=10, pointer_at=(3,)))
        late = locate_pointer_claim(_order(lines=40, pointer_at=(37,)))
        self.assertEqual(early["line_number"], 3)
        self.assertEqual(late["line_number"], 37)
        self.assertEqual(early["parse_status"], "parsed")
        self.assertEqual(late["parse_status"], "parsed")
        self.assertEqual(late["claimed"]["O"]["count"], 1052)
        self.assertEqual(late["discovery"], "content_addressed")

    def test_missing_pointer_stays_unresolved(self) -> None:
        claim = locate_pointer_claim(_order(pointer_at=()))
        self.assertEqual(claim["parse_status"], "unparsed")
        self.assertIsNone(claim["line_number"])
        self.assertEqual(claim["pointer_candidates"], [])
        compared = compare_claim(MEASURED, claim)
        self.assertEqual(compared["status"], "UNRESOLVED")
        self.assertFalse(compared["forced_agreement"])
        self.assertFalse(compared["sources_edited"])

    def test_multiple_pointer_matches_are_ambiguous(self) -> None:
        claim = locate_pointer_claim(_order(lines=10, pointer_at=(3, 8)))
        self.assertEqual(claim["parse_status"], "ambiguous")
        self.assertIsNone(claim["line_number"])
        self.assertEqual(claim["pointer_candidates"], [3, 8])
        self.assertEqual(compare_claim(MEASURED, claim)["status"], "UNRESOLVED")

    def test_pointer_text_changed_is_evidence_sensitive(self) -> None:
        changed = POINTER.replace("1,052 O", "1,100 O")
        claim = locate_pointer_claim(_order(pointer_at=(4,), text=changed))
        self.assertEqual(claim["line_number"], 4)
        compared = compare_claim(MEASURED, claim)
        self.assertEqual(compared["fields"]["O_count"]["claimed"], 1100)
        self.assertEqual(compared["fields"]["O_count"]["status"], "DISAGREES")
        self.assertEqual(compared["status"], "DISAGREES")
        self.assertFalse(compared["forced_agreement"])
        self.assertFalse(compared["sources_edited"])
        unchanged = compare_claim(MEASURED, locate_pointer_claim(_order(pointer_at=(4,))))
        self.assertEqual(unchanged["status"], "AGREES")

    def test_malformed_pointer_candidate_is_reported_not_parsed(self) -> None:
        text = _order(lines=6, pointer_at=(), text="").replace(
            "filler line 4",
            "through `O-12`: 1 O + 1 A + 1 S = 3 entries",
        )
        claim = locate_pointer_claim(text)
        self.assertEqual(claim["parse_status"], "unparsed")
        self.assertEqual(claim["pointer_candidates"], [])
        self.assertEqual(claim["malformed_candidates"], [4])
        self.assertEqual(claim["line_number"], 4)
        self.assertIsNone(claim["claimed"])

    def test_parse_pointer_claim_behaviour_is_unchanged(self) -> None:
        claim = parse_pointer_claim(POINTER, line_number=9)
        self.assertEqual(claim["line_number"], 9)
        self.assertEqual(claim["parse_status"], "parsed")
        self.assertEqual(claim["claimed"]["total"], 2168)
        self.assertEqual(claim["claimed"]["O"]["last_id"], "O-1052")

    def test_live_pointer_is_located_by_content(self) -> None:
        lines = (ROOT / "01_portfolio" / "L2_ACTIVE_ORDER.md").read_text(encoding="utf-8").splitlines()
        claim = locate_pointer_claim("\n".join(lines))
        self.assertEqual(claim["discovery"], "content_addressed")
        self.assertEqual(claim["parse_status"], "parsed")
        self.assertIsNotNone(claim["line_number"])
        self.assertRegex(lines[claim["line_number"] - 1], POINTER_RE)
        self.assertIn(claim["line_number"], claim["pointer_candidates"])


class ContextSourceIntegrityTests(unittest.TestCase):
    def test_missing_source_is_reported_and_stays_blocked(self) -> None:
        result = assemble(build_live_request(ROOT))
        blocked = {row["path"]: row for row in result["blocked_sources"]}
        self.assertIn(str(CONCERNS_PATH), blocked)
        row = blocked[str(CONCERNS_PATH)]
        self.assertEqual(row["status"], "BLOCKED")
        self.assertIsNone(row["resolved_path"])
        self.assertFalse(row["archive_used"])
        statement = next(
            item for item in result["statements"]
            if item["statement_id"] == "owner-concerns-source-blocked"
        )
        self.assertEqual(statement["status"], "MISSING")
        self.assertTrue(statement["not_current_truth"])
        self.assertIsNone(statement["text"])
        self.assertEqual(statement["provenance"]["path"], str(CONCERNS_PATH))

    def test_authoritative_relocation_only_when_index_supports_it(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / SOURCE_VAULT_INDEX).parent.mkdir(parents=True)
            target = root / "canonical" / CONCERNS_PATH.name
            target.parent.mkdir(parents=True)
            target.write_text("concern rules", encoding="utf-8")
            row = resolve_source_path(root, str(CONCERNS_PATH))
            self.assertEqual(row["status"], "BLOCKED")
            (root / SOURCE_VAULT_INDEX).write_text(
                f"| Concern rules | `canonical/{CONCERNS_PATH.name}` | CANONICAL |\n",
                encoding="utf-8",
            )
            row = resolve_source_path(root, str(CONCERNS_PATH))
            self.assertEqual(row["status"], "RELOCATED")
            self.assertEqual(row["resolved_path"], f"canonical/{CONCERNS_PATH.name}")
            self.assertEqual(row["resolution"], "source_vault_index")
            second = root / "other" / CONCERNS_PATH.name
            second.parent.mkdir(parents=True)
            second.write_text("second candidate", encoding="utf-8")
            (root / SOURCE_VAULT_INDEX).write_text(
                f"`canonical/{CONCERNS_PATH.name}` and `other/{CONCERNS_PATH.name}`\n",
                encoding="utf-8",
            )
            row = resolve_source_path(root, str(CONCERNS_PATH))
            self.assertEqual(row["status"], "BLOCKED")
            self.assertIsNone(row["resolved_path"])

    def test_archive_copy_does_not_silently_resolve(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            archive = root / "_archive_2026-12-23" / "protocols_retired_2026-12-23" / CONCERNS_PATH.name
            archive.parent.mkdir(parents=True)
            archive.write_text("archived concern", encoding="utf-8")
            (root / SOURCE_VAULT_INDEX).parent.mkdir(parents=True)
            (root / SOURCE_VAULT_INDEX).write_text("# index\n", encoding="utf-8")
            row = resolve_source_path(root, str(CONCERNS_PATH))
            self.assertEqual(row["status"], "BLOCKED")
            self.assertIsNone(row["resolved_path"])
            self.assertFalse(row["archive_used"])

    def test_live_request_does_not_mutate_sources(self) -> None:
        watched = [
            "raw.md",
            "01_portfolio/OWNER_INSTRUCTION_REGISTER.md",
            "01_portfolio/portfolio_state.yaml",
            "09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md",
            "scripts/execution_gate.py",
        ]
        before = {rel: sha256_file(ROOT / rel) for rel in watched}
        assemble(build_live_request(ROOT))
        after = {rel: sha256_file(ROOT / rel) for rel in watched}
        self.assertEqual(before, after)

    def test_prior_execution_suites_still_pass(self) -> None:
        e02 = _load("e05_context_suite", "test_context_assembly.py")
        self.assertEqual(_run(e02.ContextAssemblyTests), 14)
        e03 = _load("e05_census_suite", "test_raw_census.py")
        self.assertEqual(_run(e03.SyntheticCensusTests), 12)


if __name__ == "__main__":
    unittest.main()
