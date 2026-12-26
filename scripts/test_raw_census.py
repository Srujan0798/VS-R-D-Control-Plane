#!/usr/bin/env python3
"""Census and O-ID lookup tests.

SYNTHETIC fixtures never read raw.md. The LIVE cases read the owner log and
the active-order pointer sentence, located by content rather than a fixed line
number, and they keep record bodies out of the assertions.

Called by the Execution 03 test command:
`python3 test_raw_census.py` from scripts/. No existing test file covers a
heading census, preamble disagreement, or a body-free O-ID lookup.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

from context_assembly import AssemblyError, assemble
from raw_census import (
    HEADER_RE,
    POINTER_RE,
    CensusError,
    census_file,
    census_text,
    locate_pointer_claim,
    lookup_oid,
    lookup_oid_file,
    parse_pointer_claim,
    read_source,
    write_public_json,
)

ROOT = Path(__file__).resolve().parents[1]
BODY = "alpha sentence"
BODY_HASH = hashlib.sha256(BODY.encode("utf-8")).hexdigest()


def _parser_entries(text: str) -> list[dict]:
    path = Path(__file__).resolve().parent / "l2_owner_index" / "parse_raw.py"
    spec = importlib.util.spec_from_file_location("raw_census_test_parse_raw", path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module.parse_entries(text)


def _sample() -> str:
    return "\n".join([
        "# synthetic fixture",
        "",
        "Cumulative total in this file: 9 entries (`1` owner-typed `O-0001`–`O-0001` + `1` agent/harness `A-0001`–`A-0001` + `1` summary `S-0001`–`S-0001`).",
        "",
        "## O-0001",
        "",
        "2026-01-01 00:00:00 IST",
        f"text sha256 after any marked redaction: `{BODY_HASH}`",
        "~~~~text",
        BODY,
        "~~~~",
        "",
        "## A-0001",
        "",
        "~~~~text",
        "agent sentence",
        "~~~~",
        "",
        "## O-0002",
        "",
        "~~~~text",
        "second owner sentence",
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


class SyntheticCensusTests(unittest.TestCase):
    def test_count_comes_from_headings(self) -> None:
        text = _sample()
        result = _census(text)
        found = [match.group(1) for match in HEADER_RE.finditer(text)]
        self.assertEqual(result["fixture"], "SYNTHETIC")
        self.assertEqual(result["counts"]["O"], found.count("O"))
        self.assertEqual(result["counts"]["A"], found.count("A"))
        self.assertEqual(result["counts"]["S"], found.count("S"))
        self.assertEqual(result["counts"]["recognized_records"], len(found))
        self.assertEqual(result["ranges"]["O"]["first_id"], "O-0001")
        self.assertEqual(result["ranges"]["O"]["last_id"], "O-0002")
        self.assertEqual(result["counts"]["O"], 2)
        self.assertNotEqual(result["counts"]["recognized_records"], 9)

    def test_preamble_count_disagreement(self) -> None:
        result = _census(_sample())
        preamble = next(item for item in result["prior_claims"] if item["name"] == "raw_preamble")
        self.assertEqual(preamble["status"], "DISAGREES")
        self.assertFalse(preamble["forced_agreement"])
        self.assertFalse(preamble["sources_edited"])
        self.assertEqual(preamble["fields"]["O_count"]["claimed"], 1)
        self.assertEqual(preamble["fields"]["O_count"]["measured"], 2)
        self.assertEqual(preamble["fields"]["total"]["status"], "DISAGREES")
        self.assertEqual(preamble["o_ids_after_claimed_last"], ["O-0002"])

    def test_pointer_count_disagreement(self) -> None:
        pointer = parse_pointer_claim(
            "through `O-0001`: 1 O + 1 A + 1 S = 3 entries",
            line_number=712,
        )
        result = _census(_sample(), prior_claims=[pointer])
        claim = next(item for item in result["prior_claims"] if item["name"] == "active_order_pointer")
        self.assertEqual(claim["status"], "DISAGREES")
        self.assertFalse(claim["forced_agreement"])
        self.assertEqual(claim["fields"]["O_count"]["claimed"], 1)
        self.assertEqual(claim["fields"]["O_count"]["measured"], 2)
        self.assertEqual(claim["fields"]["O_last_id"]["measured"], "O-0002")
        self.assertEqual(claim["line_number"], 712)

    def test_duplicate_oid_stays_split(self) -> None:
        text = "\n".join([
            "## O-0001",
            "~~~~text",
            "red sentence",
            "~~~~",
            "## O-0001",
            "~~~~text",
            "blue sentence",
            "~~~~",
            "",
        ])
        result = _census(text, preamble=False)
        self.assertEqual(result["counts"]["O"], 2)
        self.assertEqual(result["ranges"]["O"]["unique_id_count"], 1)
        self.assertEqual(result["duplicate_ids"], [{"record_type": "O", "owner_id": "O-0001"}])
        self.assertFalse(result["entry_count_definitive"])
        found = _lookup(text, "O-0001")
        self.assertEqual(found["status"], "DUPLICATE")
        self.assertTrue(found["exists"])
        self.assertIsNone(found["stated_text_sha256"])
        self.assertFalse(found["sequence_reliable"])
        self.assertEqual(len(found["occurrences"]), 2)
        hashes = [item["stated_text_sha256"] for item in found["occurrences"]]
        self.assertEqual(len(set(hashes)), 2)
        self.assertNotEqual(found["occurrences"][0]["line_start"], found["occurrences"][1]["line_start"])

    def test_missing_oid(self) -> None:
        found = _lookup(_sample(), "O-0009")
        self.assertFalse(found["exists"])
        self.assertEqual(found["status"], "MISSING")
        self.assertIsNone(found["stated_text_sha256"])
        self.assertIsNone(found["line_start"])
        self.assertEqual(len(found["source_sha256"]), 64)
        self.assertFalse(found["body_included"])

    def test_exact_line_range_and_body_hash(self) -> None:
        text = _sample()
        lines = text.splitlines()
        found = _lookup(text, "O-0001")
        self.assertEqual(found["status"], "FOUND")
        self.assertEqual(lines[found["line_start"] - 1], "## O-0001")
        self.assertEqual(lines[found["line_end"] - 1], "")
        self.assertEqual(lines[found["line_end"]], "## A-0001")
        self.assertEqual(found["heading_text"], "## O-0001")
        self.assertEqual(found["record_type"], "O")
        self.assertEqual(found["stated_text_sha256"], BODY_HASH)
        self.assertEqual(found["stated_text_sha256"], hashlib.sha256(BODY.encode("utf-8")).hexdigest())
        self.assertTrue(found["embedded_text_sha256_match"])
        self.assertEqual(found["sequence_position"], 1)
        self.assertTrue(found["sequence_reliable"])
        entries = _parser_entries(text)
        self.assertEqual(
            found["stated_text_sha256"],
            hashlib.sha256(entries[0]["text"].encode("utf-8")).hexdigest(),
        )
        self.assertNotIn("text", found)
        self.assertNotIn(BODY, json.dumps(found))

    def test_lookup_is_stable_and_hides_the_body(self) -> None:
        text = _sample()
        first = _lookup(text, "O-0001")
        second = _lookup(text, "O-0001")
        self.assertEqual(first, second)
        self.assertFalse(first["body_included"])
        blob = json.dumps(first)
        self.assertNotIn(BODY, blob)
        self.assertNotIn("second owner sentence", blob)
        self.assertNotIn("~~~~text", blob)

    def test_mutation_changes_hash_and_invalidates_old_provenance(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.md"
            path.write_text(_sample(), encoding="utf-8")
            before_names = sorted(item.name for item in Path(directory).iterdir())
            first = lookup_oid_file(path, "O-0001", fixture="SYNTHETIC")
            mutated = _sample().replace(BODY, "beta sentence")
            path.write_text(mutated, encoding="utf-8")
            second = lookup_oid_file(path, "O-0001", fixture="SYNTHETIC")
            data = path.read_bytes()
            self.assertEqual(before_names, ["fixture.md"])
            self.assertEqual(sorted(item.name for item in Path(directory).iterdir()), ["fixture.md"])
            self.assertNotEqual(second["source_sha256"], first["source_sha256"])
            self.assertNotEqual(second["stated_text_sha256"], first["stated_text_sha256"])
            self.assertEqual(second["source_sha256"], hashlib.sha256(data).hexdigest())
            self.assertEqual(second["source_byte_size"], len(data))
            self.assertNotEqual(hashlib.sha256(data).hexdigest(), first["source_sha256"])
            self.assertNotIn("beta sentence", json.dumps(second))

    def test_malformed_heading_detection(self) -> None:
        text = "\n".join([
            "## O-12",
            "",
            "## o-0004",
            "",
            "## O-0003 trailing",
            "",
            "## O-0001",
            "~~~~text",
            BODY,
            "~~~~",
            "",
        ])
        result = _census(text, preamble=False)
        self.assertEqual(result["counts"]["O"], 1)
        self.assertEqual(len(result["malformed_record_headings"]), 3)
        self.assertIn("O-0003", " ".join(item["heading"] for item in result["malformed_record_headings"]))
        broken = _lookup(text, "O-12")
        self.assertEqual(broken["status"], "MALFORMED")
        self.assertFalse(broken["exists"])
        near = _lookup(text, "O-0003")
        self.assertEqual(near["status"], "AMBIGUOUS")
        self.assertFalse(near["exists"])
        self.assertTrue(near["nearby_malformed_headings"])

    def test_gap_is_separate_from_duplicates(self) -> None:
        text = "\n".join([
            "## O-0001",
            "~~~~text",
            BODY,
            "~~~~",
            "## O-0003",
            "~~~~text",
            "third sentence",
            "~~~~",
            "",
        ])
        result = _census(text, preamble=False)
        self.assertEqual(result["duplicate_ids"], [])
        self.assertEqual(result["gaps"]["O"], ["O-0002"])
        self.assertEqual(result["gap_counts"]["O"], 1)
        self.assertEqual(result["counts"]["O"], 2)

    def test_context_assembly_preserves_oid_provenance(self) -> None:
        text = _sample()
        found = _lookup(text, "O-0001")
        missing = _lookup(text, "O-0009")
        result = assemble({
            "query": "cite owner record provenance",
            "project": "control_plane",
            "oid_lookups": [found, missing],
            "fixture_label": "SYNTHETIC",
        })
        cited = {row["statement_id"]: row for row in result["cited_owner_records"]}
        row = cited["cite-O-0001"]
        citation = row["oid_citation"]
        self.assertEqual(citation["path"], found["source_path"])
        self.assertEqual(citation["source_sha256"], found["source_sha256"])
        self.assertEqual(citation["owner_id"], "O-0001")
        self.assertEqual(citation["line_start"], found["line_start"])
        self.assertEqual(citation["line_end"], found["line_end"])
        self.assertEqual(citation["stated_text_sha256"], found["stated_text_sha256"])
        self.assertFalse(citation["body_included"])
        self.assertEqual(row["status"], "CITED")
        self.assertTrue(row["not_current_truth"])
        self.assertTrue(row["existence_is_not_current_truth"])
        self.assertEqual(row["authority_status"], "UNCLASSIFIED")
        # Execution 04 supersedes the Execution 03 reading: the fixture record
        # carries a parseable per-turn timestamp line, so temporal status is now
        # set. Authority and conflict stay UNCLASSIFIED, and a known timestamp
        # does not promote the record into current_truth.
        self.assertEqual(row["temporal_status"], "PARSED_PER_TURN")
        self.assertEqual(row["conflict_status"], "UNCLASSIFIED")
        self.assertTrue(row["project_scope_unclassified"])
        self.assertIsNone(row["text"])
        self.assertEqual(cited["cite-O-0009"]["status"], "MISSING")
        self.assertEqual(result["current_truth"], [])
        self.assertNotIn(BODY, json.dumps(result))
        leaked = dict(found)
        leaked["body"] = BODY
        with self.assertRaises(AssemblyError):
            assemble({"query": "cite owner record provenance", "oid_lookups": [leaked]})

    def test_no_source_archive_or_second_raw_copy(self) -> None:
        module = Path(__file__).with_name("raw_census.py").read_text(encoding="utf-8")
        parser = Path(__file__).resolve().parent.joinpath("l2_owner_index", "parse_raw.py").read_text(encoding="utf-8")
        self.assertNotIn("raw_source_archive", module)
        self.assertNotIn("parsed_owner_entries", module)
        self.assertIn(r"^~~~~text\n(.*?)\n?^~~~~\s*$", parser)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            fixture = root / "fixture.md"
            fixture.write_text(_sample(), encoding="utf-8")
            census_file(fixture, fixture="SYNTHETIC")
            self.assertEqual([item.name for item in root.iterdir()], ["fixture.md"])
            payload = _census(_sample())
            out = root / "06_eval" / "raw_census" / "census.json"
            write_public_json(out, payload, root=root)
            self.assertEqual(
                sorted(item.name for item in out.parent.iterdir()),
                ["census.json"],
            )
            saved = json.loads(out.read_text(encoding="utf-8"))
            self.assertFalse(saved["body_included"])
            self.assertNotIn(BODY, out.read_text(encoding="utf-8"))
            with self.assertRaises(CensusError):
                write_public_json(out.parent / "raw.json", payload, root=root)
            with self.assertRaises(CensusError):
                write_public_json(root / "raw.md", payload, root=root)
            self.assertFalse((root / "raw.md").exists())


class LiveCensusTests(unittest.TestCase):
    def test_live_heading_census_and_lookups(self) -> None:
        raw = ROOT / "raw.md"
        text, size, digest = read_source(raw)
        order_text = (ROOT / "01_portfolio" / "L2_ACTIVE_ORDER.md").read_text(encoding="utf-8")
        pointer = locate_pointer_claim(order_text)
        result = census_text(
            text,
            source_path="raw.md",
            source_sha256=digest,
            source_byte_size=size,
            prior_claims=[pointer],
            fixture="LIVE",
        )
        found = [match.group(1) for match in HEADER_RE.finditer(text)]
        self.assertEqual(result["fixture"], "LIVE")
        self.assertEqual(result["counts"]["O"], found.count("O"))
        self.assertEqual(result["counts"]["A"], found.count("A"))
        self.assertEqual(result["counts"]["S"], found.count("S"))
        self.assertEqual(result["source"]["sha256"], digest)
        self.assertEqual(result["source"]["byte_size"], size)
        self.assertTrue(result["strict_heading_count_definitive"])
        preamble = next(item for item in result["prior_claims"] if item["name"] == "raw_preamble")
        claim = next(item for item in result["prior_claims"] if item["name"] == "active_order_pointer")
        self.assertEqual(preamble["parse_status"], "parsed")
        self.assertEqual(pointer["parse_status"], "parsed")
        self.assertEqual(preamble["status"], "DISAGREES")
        # The pointer is located by content. Its counts may or may not still
        # match the live file; the comparison reports that, and agreement is
        # never forced.
        self.assertIsNotNone(pointer["line_number"])
        self.assertRegex(order_text.splitlines()[pointer["line_number"] - 1], POINTER_RE)
        self.assertEqual(claim["line_number"], pointer["line_number"])
        self.assertEqual(claim["fields"]["O_count"]["measured"], found.count("O"))
        self.assertEqual(claim["fields"]["O_count"]["claimed"], pointer["claimed"]["O"]["count"])
        self.assertFalse(preamble["forced_agreement"])
        self.assertFalse(claim["forced_agreement"])
        self.assertFalse(claim["sources_edited"])
        self.assertGreater(preamble["o_ids_after_claimed_last_count"], 0)
        self.assertNotIn("~~~~text", json.dumps(result))
        first_id = result["ranges"]["O"]["first_id"]
        last_id = result["ranges"]["O"]["last_id"]
        first = lookup_oid(
            text, first_id,
            source_path="raw.md", source_sha256=digest, source_byte_size=size, fixture="LIVE",
        )
        again = lookup_oid(
            text, first_id,
            source_path="raw.md", source_sha256=digest, source_byte_size=size, fixture="LIVE",
        )
        last = lookup_oid(
            text, last_id,
            source_path="raw.md", source_sha256=digest, source_byte_size=size, fixture="LIVE",
        )
        missing_id = f"O-{int(last_id.split('-')[1]) + 1:04d}"
        missing = lookup_oid(
            text, missing_id,
            source_path="raw.md", source_sha256=digest, source_byte_size=size, fixture="LIVE",
        )
        self.assertEqual(first, again)
        self.assertEqual(first["status"], "FOUND")
        self.assertEqual(last["status"], "FOUND")
        self.assertEqual(first["sequence_position"], 1)
        self.assertEqual(last["sequence_position"], result["counts"]["O"])
        self.assertEqual(missing["status"], "MISSING")
        self.assertIsNone(missing["stated_text_sha256"])
        self.assertNotIn("text", first)
        self.assertNotIn("~~~~text", json.dumps(first))
        self.assertFalse(first["body_included"])
        self.assertFalse(last["body_included"])


if __name__ == "__main__":
    unittest.main()
