#!/usr/bin/env python3
"""Execution 04 tests: body-free temporal metadata and O/A/S fence integrity.

SYNTHETIC fixtures never read raw.md. The LIVE cases read raw.md and derive
every expected count from HEADER_RE, so no total is hardcoded.

Called by the Execution 04 test command:
`python3 test_execution_04.py` from scripts/.
"""
from __future__ import annotations

import hashlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path

from context_assembly import AssemblyError, assemble
from raw_census import (
    HEADER_RE,
    TIMESTAMP_RULE_SOURCE,
    CensusError,
    _fence_audit,
    _temporal_from_block,
    census_text,
    live_temporal_coverage,
    lookup_oid,
    lookup_oid_file,
    parse_entries,
    read_source,
    scan_headings,
    write_public_json,
)

ROOT = Path(__file__).resolve().parents[1]

BODY = "alpha sentence"
BODY_HASH = hashlib.sha256(BODY.encode("utf-8")).hexdigest()
AGENT_BODY = "agent sentence"
AGENT_HASH = hashlib.sha256(AGENT_BODY.encode("utf-8")).hexdigest()
SUMMARY_BODY = "summary sentence"
SUMMARY_HASH = hashlib.sha256(SUMMARY_BODY.encode("utf-8")).hexdigest()
MISMATCH_HASH = "c" * 64


def _fixture() -> str:
    """Six O records covering every timestamp case, five A and one S covering
    every fence case. No patient content, no medical text."""
    return "\n".join([
        "# synthetic execution 04 fixture",
        "",
        "## O-0001",
        "",
        "2026-01-01 00:00:00 IST",
        f"text sha256 after any marked redaction: `{BODY_HASH}`",
        "~~~~text",
        BODY,
        "~~~~",
        "",
        "## O-0002",
        "",
        "~~~~text",
        "second owner sentence",
        "~~~~",
        "",
        "## O-0003",
        "",
        "2026-01-02 09:15 IST",
        "~~~~text",
        "malformed timestamp record",
        "~~~~",
        "",
        "## O-0004",
        "",
        "2026-01-03 10:00:00 IST",
        "2026-01-04 11:00:00 IST",
        "~~~~text",
        "two timestamp record",
        "~~~~",
        "",
        "## O-0005",
        "",
        "per-turn time unavailable; exported at 2026-01-05 12:00:00 IST; synthetic anchor",
        "~~~~text",
        "anchor record",
        "~~~~",
        "",
        "## O-0006",
        "",
        "2026-01-06T10:00:00.123000+05:30",
        "~~~~text",
        "iso record",
        "~~~~",
        "",
        "## A-0001",
        "",
        f"text sha256 after any marked redaction: `{AGENT_HASH}`",
        "unfenced agent line",
        "",
        "## A-0002",
        "",
        f"text sha256 after any marked redaction: `{AGENT_HASH}`",
        "~~~~text",
        AGENT_BODY,
        "~~~~",
        "",
        "## A-0003",
        "",
        f"text sha256 after any marked redaction: `{MISMATCH_HASH}`",
        "~~~~text",
        "mismatched agent body",
        "~~~~",
        "",
        "## A-0004",
        "",
        "plain agent line with no fence and no hash",
        "",
        "## A-0005",
        "",
        "~~~~text",
        "first fenced body",
        "~~~~",
        "~~~~text",
        "second fenced body",
        "~~~~",
        "",
        "## S-0001",
        "",
        f"text sha256 after any marked redaction: `{SUMMARY_HASH}`",
        "~~~~text",
        SUMMARY_BODY,
        "~~~~",
        "",
    ])


def _census(text: str, **kwargs):
    raw = text.encode("utf-8")
    return census_text(
        text,
        source_path=kwargs.pop("source_path", "synthetic/fixture.md"),
        source_sha256=kwargs.pop("source_sha256", hashlib.sha256(raw).hexdigest()),
        source_byte_size=kwargs.pop("source_byte_size", len(raw)),
        fixture="SYNTHETIC",
        preamble=False,
        **kwargs,
    )


def _lookup(text: str, owner_id: str):
    raw = text.encode("utf-8")
    return lookup_oid(
        text,
        owner_id,
        source_path="synthetic/fixture.md",
        source_sha256=hashlib.sha256(raw).hexdigest(),
        source_byte_size=len(raw),
        fixture="SYNTHETIC",
    )


class TemporalMetadataTests(unittest.TestCase):
    def test_timestamp_present_and_valid(self) -> None:
        text = _fixture()
        temporal = _lookup(text, "O-0001")["temporal"]
        self.assertEqual(temporal["status"], "PARSED_PER_TURN")
        self.assertEqual(temporal["basis"], "per_turn")
        self.assertEqual(temporal["timestamp"], "2026-01-01 00:00:00 IST")
        self.assertTrue(temporal["is_per_turn_event_time"])
        self.assertFalse(temporal["inferred"])
        self.assertEqual(temporal["rule_source"], TIMESTAMP_RULE_SOURCE)
        self.assertEqual(temporal["derived_from"], "cited_record_block_only")
        iso = _lookup(text, "O-0006")["temporal"]
        self.assertEqual(iso["status"], "PARSED_PER_TURN")
        self.assertEqual(iso["basis"], "per_turn_iso")
        self.assertEqual(iso["timestamp"], "2026-01-06T10:00:00.123000+05:30")

    def test_source_anchor_export_is_not_a_per_turn_time(self) -> None:
        temporal = _lookup(_fixture(), "O-0005")["temporal"]
        self.assertEqual(temporal["status"], "PARSED_SOURCE_ANCHOR_EXPORT")
        self.assertEqual(temporal["basis"], "source_anchor_export")
        self.assertEqual(temporal["timestamp"], "2026-01-05 12:00:00 IST")
        self.assertFalse(temporal["is_per_turn_event_time"])
        self.assertIn("per-turn time unavailable", temporal["timestamp_note"])

    def test_timestamp_absent_stays_unknown(self) -> None:
        temporal = _lookup(_fixture(), "O-0002")["temporal"]
        self.assertEqual(temporal["status"], "UNKNOWN")
        self.assertIsNone(temporal["timestamp"])
        self.assertIsNone(temporal["basis"])
        self.assertEqual(temporal["per_turn_candidate_count"], 0)
        self.assertEqual(temporal["anchor_candidate_count"], 0)

    def test_timestamp_malformed_stays_unclassified(self) -> None:
        temporal = _lookup(_fixture(), "O-0003")["temporal"]
        self.assertEqual(temporal["status"], "UNCLASSIFIED")
        self.assertIsNone(temporal["timestamp"])
        self.assertIsNone(temporal["basis"])
        self.assertEqual(temporal["malformed_candidate_count"], 1)

    def test_ambiguous_timestamp_stays_unclassified(self) -> None:
        temporal = _lookup(_fixture(), "O-0004")["temporal"]
        self.assertEqual(temporal["status"], "UNCLASSIFIED")
        self.assertTrue(temporal["ambiguous"])
        self.assertIsNone(temporal["timestamp"])
        self.assertEqual(temporal["per_turn_candidate_count"], 2)

    def test_timestamp_is_derived_from_the_cited_record_only(self) -> None:
        text = _fixture()
        without = _lookup(text, "O-0002")["temporal"]
        self.assertEqual(without["status"], "UNKNOWN")
        self.assertIsNone(without["timestamp"])
        with_time = _lookup(text, "O-0001")["temporal"]
        self.assertEqual(with_time["timestamp"], "2026-01-01 00:00:00 IST")
        # A neighbour with a timestamp does not leak into the record without one,
        # and the same O-ID resolves the same way when the neighbour changes.
        moved = text.replace("2026-01-01 00:00:00 IST", "2027-09-09 23:59:59 IST")
        self.assertIsNone(_lookup(moved, "O-0002")["temporal"]["timestamp"])
        self.assertEqual(
            _lookup(moved, "O-0001")["temporal"]["timestamp"],
            "2027-09-09 23:59:59 IST",
        )

    def test_temporal_metadata_does_not_leak_the_record_body(self) -> None:
        text = _fixture()
        for owner_id in ("O-0001", "O-0002", "O-0003", "O-0004", "O-0005", "O-0006"):
            found = _lookup(text, owner_id)
            blob = json.dumps(found)
            self.assertNotIn(BODY, blob)
            self.assertNotIn("second owner sentence", blob)
            self.assertNotIn("~~~~text", blob)
            self.assertNotIn("text", found)
            self.assertFalse(found["body_included"])
            self.assertFalse(found["temporal"]["body_included"])
            for key in ("text", "body", "record_body", "owner_text", "entries", "block"):
                self.assertNotIn(key, found["temporal"])

    def test_detectors_agree_with_parse_entries(self) -> None:
        text = _fixture()
        scan = scan_headings(text)
        try:
            for row in scan["headings"]:
                if row["kind"] != "O":
                    continue
                entries = parse_entries(f"## {row['owner_id']}\n{row['_block']}")
                self.assertEqual(len(entries), 1)
                entry = entries[0]
                temporal = _temporal_from_block(row["_block"], row["owner_id"])
                if temporal["status"].startswith("PARSED"):
                    self.assertEqual(temporal["timestamp"], entry["timestamp"])
                    self.assertEqual(temporal["basis"], entry["timestamp_basis"])
                else:
                    self.assertIsNone(temporal["timestamp"])
        finally:
            for row in scan["headings"]:
                row.pop("_block", None)

    def test_tripwire_timestamp_note_is_refused_not_emitted(self) -> None:
        text = "\n".join([
            "## O-0001",
            "",
            "per-turn time unavailable; exported at 2026-01-05 12:00:00 IST; patient note",
            "~~~~text",
            "anchor record",
            "~~~~",
            "",
        ])
        raw = text.encode("utf-8")
        with self.assertRaises(CensusError):
            lookup_oid(
                text,
                "O-0001",
                source_path="synthetic/fixture.md",
                source_sha256=hashlib.sha256(raw).hexdigest(),
                source_byte_size=len(raw),
                fixture="SYNTHETIC",
            )


class CitationTemporalTests(unittest.TestCase):
    def _assembled(self, text: str):
        found = _lookup(text, "O-0001")
        return assemble({
            "query": "cite owner record provenance",
            "project": "control_plane",
            "oid_lookups": [found],
            "fixture_label": "SYNTHETIC",
        }), found

    def test_citation_keeps_original_provenance_and_adds_temporal(self) -> None:
        text = _fixture()
        result, found = self._assembled(text)
        row = result["cited_owner_records"][0]
        citation = row["oid_citation"]
        self.assertEqual(citation["path"], found["source_path"])
        self.assertEqual(citation["source_sha256"], found["source_sha256"])
        self.assertEqual(citation["owner_id"], "O-0001")
        self.assertEqual(citation["line_start"], found["line_start"])
        self.assertEqual(citation["line_end"], found["line_end"])
        self.assertEqual(citation["stated_text_sha256"], found["stated_text_sha256"])
        self.assertFalse(citation["body_included"])
        self.assertEqual(citation["temporal"], found["temporal"])
        self.assertEqual(row["temporal_status"], "PARSED_PER_TURN")

    def test_known_timestamp_does_not_promote_the_record(self) -> None:
        result, _ = self._assembled(_fixture())
        row = result["cited_owner_records"][0]
        self.assertEqual(row["status"], "CITED")
        self.assertTrue(row["not_current_truth"])
        self.assertTrue(row["existence_is_not_current_truth"])
        self.assertEqual(result["current_truth"], [])

    def test_authority_and_conflict_stay_unclassified(self) -> None:
        result, _ = self._assembled(_fixture())
        row = result["cited_owner_records"][0]
        self.assertEqual(row["authority_status"], "UNCLASSIFIED")
        self.assertEqual(row["conflict_status"], "UNCLASSIFIED")
        self.assertTrue(row["project_scope_unclassified"])

    def test_citation_without_temporal_stays_unclassified(self) -> None:
        found = _lookup(_fixture(), "O-0001")
        stripped = dict(found)
        stripped.pop("temporal", None)
        result = assemble({
            "query": "cite owner record provenance",
            "project": "control_plane",
            "oid_lookups": [stripped],
            "fixture_label": "SYNTHETIC",
        })
        row = result["cited_owner_records"][0]
        self.assertEqual(row["temporal_status"], "UNCLASSIFIED")
        self.assertIsNone(row["oid_citation"]["temporal"])
        self.assertTrue(row["not_current_truth"])

    def test_citation_still_refuses_a_body(self) -> None:
        found = _lookup(_fixture(), "O-0001")
        leaked = dict(found)
        leaked["body"] = BODY
        with self.assertRaises(AssemblyError):
            assemble({"query": "cite owner record provenance", "oid_lookups": [leaked]})


class FenceAuditTests(unittest.TestCase):
    def test_fence_audit_covers_o_a_and_s(self) -> None:
        result = _census(_fixture())
        audit = result["fence_audit"]
        self.assertEqual(set(audit), {"O", "A", "S"})
        self.assertEqual(audit["O"]["records"], 6)
        self.assertEqual(audit["A"]["records"], 5)
        self.assertEqual(audit["S"]["records"], 1)

    def test_missing_fences_are_counted(self) -> None:
        audit = _census(_fixture())["fence_audit"]["A"]
        self.assertEqual(audit["missing_fence"], 2)
        self.assertEqual(audit["one_fence"], 2)
        self.assertEqual(audit["multiple_fences"], 1)

    def test_multiple_fences_are_counted(self) -> None:
        audit = _census(_fixture())["fence_audit"]["A"]
        self.assertEqual(audit["multiple_fences"], 1)
        self.assertEqual(audit["ambiguous_records"], 3)

    def test_embedded_hash_match_mismatch_and_absent(self) -> None:
        audit = _census(_fixture())["fence_audit"]["A"]
        self.assertEqual(audit["embedded_match"], 1)
        self.assertEqual(audit["embedded_mismatch"], 1)
        self.assertEqual(audit["embedded_absent"], 3)
        self.assertEqual(audit["embedded_present_unverifiable"], 1)
        self.assertEqual(audit["embedded_hash_line_absent"], 2)

    def test_audit_invariants_hold_for_every_type(self) -> None:
        audit = _census(_fixture())["fence_audit"]
        for kind in "OAS":
            row = audit[kind]
            self.assertEqual(
                row["one_fence"] + row["missing_fence"] + row["multiple_fences"],
                row["records"],
            )
            self.assertEqual(
                row["ambiguous_records"], row["missing_fence"] + row["multiple_fences"]
            )
            self.assertEqual(
                row["embedded_absent"],
                row["embedded_present_unverifiable"] + row["embedded_hash_line_absent"],
            )

    def test_o_audit_keeps_the_execution_03_keys(self) -> None:
        result = _census(_fixture())
        self.assertEqual(result["o_fence_audit"], result["fence_audit"]["O"])
        for key in (
            "one_fence",
            "missing_fence",
            "multiple_fences",
            "embedded_match",
            "embedded_mismatch",
            "embedded_absent",
        ):
            self.assertIn(key, result["o_fence_audit"])
        self.assertEqual(result["o_fence_audit"]["one_fence"], 6)
        self.assertEqual(result["o_fence_audit"]["embedded_match"], 1)

    def test_fence_audit_emits_no_body(self) -> None:
        result = _census(_fixture())
        blob = json.dumps(result)
        self.assertNotIn(BODY, blob)
        self.assertNotIn(AGENT_BODY, blob)
        self.assertNotIn(SUMMARY_BODY, blob)
        self.assertNotIn("~~~~text", blob)
        self.assertNotIn("unfenced agent line", blob)
        self.assertFalse(result["body_included"])


class ProvenanceTests(unittest.TestCase):
    def test_source_hash_invalidates_old_provenance_after_mutation(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.md"
            path.write_text(_fixture(), encoding="utf-8")
            first = lookup_oid_file(path, "O-0001", fixture="SYNTHETIC")
            mutated = _fixture().replace(BODY, "beta sentence")
            path.write_text(mutated, encoding="utf-8")
            second = lookup_oid_file(path, "O-0001", fixture="SYNTHETIC")
            data = path.read_bytes()
            self.assertNotEqual(second["source_sha256"], first["source_sha256"])
            self.assertNotEqual(second["stated_text_sha256"], first["stated_text_sha256"])
            self.assertEqual(second["source_sha256"], hashlib.sha256(data).hexdigest())
            self.assertEqual(second["source_byte_size"], len(data))
            self.assertEqual(second["temporal"]["timestamp"], "2026-01-01 00:00:00 IST")
            self.assertNotIn("beta sentence", json.dumps(second))
            self.assertEqual(sorted(item.name for item in Path(directory).iterdir()), ["fixture.md"])

    def test_no_body_text_in_public_json(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            payload = _census(_fixture())
            out = root / "06_eval" / "raw_census" / "census.json"
            write_public_json(out, payload, root=root)
            written = out.read_text(encoding="utf-8")
            self.assertNotIn(BODY, written)
            self.assertNotIn(AGENT_BODY, written)
            self.assertNotIn(SUMMARY_BODY, written)
            self.assertNotIn("~~~~text", written)
            self.assertFalse(json.loads(written)["body_included"])


class RegressionTests(unittest.TestCase):
    def _run_module(self, name: str, case_name: str | None = None):
        path = Path(__file__).with_name(name)
        spec = importlib.util.spec_from_file_location(f"regression_{name}", path)
        module = importlib.util.module_from_spec(spec)
        assert spec and spec.loader
        spec.loader.exec_module(module)
        if case_name is None:
            suite = unittest.defaultTestLoader.loadTestsFromModule(module)
        else:
            suite = unittest.defaultTestLoader.loadTestsFromTestCase(getattr(module, case_name))
        return unittest.TextTestRunner(verbosity=0, stream=io.StringIO()).run(suite)

    def test_execution_01_and_02_behaviour_still_holds(self) -> None:
        result = self._run_module("test_context_assembly.py")
        self.assertGreater(result.testsRun, 0)
        self.assertEqual(result.failures, [])
        self.assertEqual(result.errors, [])

    def test_execution_03_synthetic_census_and_lookup_still_holds(self) -> None:
        result = self._run_module("test_raw_census.py", "SyntheticCensusTests")
        self.assertGreater(result.testsRun, 0)
        self.assertEqual(result.failures, [])
        self.assertEqual(result.errors, [])


class LiveExecution04Tests(unittest.TestCase):
    def test_live_fence_audit_derives_from_live_headings(self) -> None:
        text, size, digest = read_source(ROOT / "raw.md")
        found = [match.group(1) for match in HEADER_RE.finditer(text)]
        result = census_text(
            text,
            source_path="raw.md",
            source_sha256=digest,
            source_byte_size=size,
            fixture="LIVE",
            preamble=False,
        )
        for kind in "OAS":
            self.assertEqual(result["counts"][kind], found.count(kind))
            audit = result["fence_audit"][kind]
            self.assertEqual(audit["records"], found.count(kind))
            self.assertEqual(
                audit["one_fence"] + audit["missing_fence"] + audit["multiple_fences"],
                audit["records"],
            )
            self.assertEqual(
                audit["ambiguous_records"], audit["missing_fence"] + audit["multiple_fences"]
            )
            self.assertEqual(
                audit["embedded_absent"],
                audit["embedded_present_unverifiable"] + audit["embedded_hash_line_absent"],
            )
        self.assertEqual(result["o_fence_audit"], result["fence_audit"]["O"])
        self.assertNotIn("~~~~text", json.dumps(result))

    def test_live_temporal_coverage_matches_live_o_count(self) -> None:
        text, _size, _digest = read_source(ROOT / "raw.md")
        expected = sum(1 for match in HEADER_RE.finditer(text) if match.group(1) == "O")
        coverage = live_temporal_coverage(ROOT)
        self.assertEqual(coverage["o_records_scanned"], expected)
        self.assertEqual(sum(coverage["status_counts"].values()), expected)
        self.assertFalse(coverage["inferred"])
        self.assertEqual(coverage["derived_from"], "cited_record_block_only")
        self.assertNotIn("~~~~text", json.dumps(coverage))

    def test_live_lookup_temporal_is_body_free(self) -> None:
        text, size, digest = read_source(ROOT / "raw.md")
        first = lookup_oid(
            text,
            "O-0001",
            source_path="raw.md",
            source_sha256=digest,
            source_byte_size=size,
            fixture="LIVE",
        )
        temporal = first["temporal"]
        self.assertIn(
            temporal["status"],
            {"PARSED_PER_TURN", "PARSED_SOURCE_ANCHOR_EXPORT", "UNKNOWN", "UNCLASSIFIED"},
        )
        self.assertFalse(temporal["inferred"])
        self.assertEqual(temporal["derived_from"], "cited_record_block_only")
        self.assertFalse(first["body_included"])
        self.assertNotIn("~~~~text", json.dumps(first))
        self.assertNotIn("text", first)


if __name__ == "__main__":
    unittest.main()
