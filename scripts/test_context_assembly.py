#!/usr/bin/env python3
"""Regression tests for the read-only context assembler.

Cases 1-10 use SYNTHETIC fixtures in temporary strings. They do not read
raw.md, medical pages, or the live checkpoint store. One extra case checks
that parse_entries is reused on a synthetic O-block.
"""
from __future__ import annotations

import json
import unittest

from context_assembly import assemble


def _prov(path: str, line: int, sha: str | None = "ab" * 32) -> dict:
    return {
        "path": path,
        "sha256": sha,
        "byte_size": 10,
        "line_start": line,
        "line_end": line,
        "section": "fixture",
        "missing": False,
    }


OWNER = (
    "Do not send the zip. Keep every concern, and ship the practical checklist "
    "with the original wording intact."
)


def _base(**overrides):
    request = {
        "query": "send zip concern checklist wording",
        "project": "control_plane",
        "fixture_label": "SYNTHETIC",
        "required_phrases": ["Do not send the zip", "every concern", "practical checklist"],
        "records": [
            {
                "record_id": "owner-1",
                "kind": "OWNER_STATED",
                "role": "instruction",
                "text": OWNER,
                "project": "control_plane",
                "fixture": "SYNTHETIC",
                "provenance": _prov("synthetic/owner.md", 3),
            },
            {
                "record_id": "worry",
                "kind": "OWNER_STATED",
                "role": "concern",
                "concern_facet": "emotional",
                "text": "I am worried the checklist will be ignored.",
                "project": "control_plane",
                "fixture": "SYNTHETIC",
                "provenance": _prov("synthetic/owner.md", 4),
            },
            {
                "record_id": "objective",
                "kind": "OWNER_STATED",
                "role": "concern",
                "concern_facet": "practical",
                "text": "Ship the practical checklist with every required phrase.",
                "project": "control_plane",
                "fixture": "SYNTHETIC",
                "provenance": _prov("synthetic/owner.md", 5),
            },
        ],
    }
    request.update(overrides)
    return request


class ContextAssemblyTests(unittest.TestCase):
    def test_01_owner_wording_is_preserved(self) -> None:
        result = assemble(_base())
        texts = [row["text"] for row in result["owner_instructions"]]
        self.assertIn(OWNER, texts)
        owner = next(row for row in result["statements"] if row["statement_id"] == "owner-1")
        self.assertEqual(owner["text"], OWNER)
        self.assertTrue(owner["wording_preserved"])
        self.assertEqual(owner["kind"], "OWNER_STATED")
        self.assertEqual(owner["fixture"], "SYNTHETIC")

    def test_02_keyword_reduction_does_not_replace_the_instruction(self) -> None:
        result = assemble(_base(candidate_text="send zip checklist"))
        owner = next(row for row in result["owner_instructions"] if row["statement_id"] == "owner-1")
        self.assertEqual(owner["text"], OWNER)
        self.assertEqual(len(result["reductions"]), 1)
        self.assertTrue(result["reductions"][0]["reduced"])
        self.assertIn("Do not send the zip", result["reductions"][0]["lost_phrases"])
        self.assertFalse(result["reductions"][0]["candidate_replaced_owner"])
        self.assertNotEqual(owner["text"], "send zip checklist")

    def test_03_emotional_concern_and_practical_objective_both_survive(self) -> None:
        result = assemble(_base())
        facets = {row["concern_facet"] for row in result["concerns"]}
        self.assertIn("emotional", facets)
        self.assertIn("practical", facets)
        worry = next(row for row in result["concerns"] if row["statement_id"] == "worry")
        objective = next(row for row in result["concerns"] if row["statement_id"] == "objective")
        self.assertIn("worried", worry["text"])
        self.assertIn("practical checklist", objective["text"])

    def test_04_project_boundary_drops_unrelated_material(self) -> None:
        request = _base(project="vault_vision")
        request["records"].append({
            "record_id": "rag-note",
            "kind": "SOURCE_EVIDENCE",
            "role": "fact",
            "text": "Vault vision checklist wording for a retrieval ranking experiment.",
            "project": "rag_rl",
            "fixture": "SYNTHETIC",
            "provenance": _prov("synthetic/rag.md", 9),
        })
        request["records"].append({
            "record_id": "vision-note",
            "kind": "SOURCE_EVIDENCE",
            "role": "fact",
            "text": "Indic OCR checklist wording stays inside vault vision.",
            "project": "vault_vision",
            "fixture": "SYNTHETIC",
            "provenance": _prov("synthetic/vision.md", 2),
        })
        result = assemble(request)
        ids = {row["statement_id"] for row in result["statements"]}
        self.assertNotIn("rag-note", ids)
        self.assertIn("vision-note", ids)
        excluded_ids = {row["record_id"] for row in result["excluded_by_boundary"]}
        self.assertIn("rag-note", excluded_ids)
        blob = json.dumps(result)
        self.assertNotIn("retrieval ranking experiment", blob)

    def test_05_stakeholder_omission_is_detected(self) -> None:
        result = assemble(_base(
            stakeholder_requirements=["hold the external send until the owner approves"],
            dispatch_text="Rerank the local notes and write a summary.",
            records=_base()["records"] + [{
                "record_id": "vinay-ask",
                "kind": "STAKEHOLDER_STATED",
                "role": "commitment",
                "text": "Hold the external send until the owner approves.",
                "project": "control_plane",
                "fixture": "SYNTHETIC",
                "provenance": _prov("synthetic/stakeholder.md", 11),
            }],
        ))
        self.assertTrue(result["omissions"][0]["omitted"])
        stakeholder = result["stakeholder"][0]
        self.assertEqual(stakeholder["kind"], "STAKEHOLDER_STATED")
        self.assertIn("external send", stakeholder["text"])

    def test_06_contradictions_remain_visible(self) -> None:
        request = _base()
        request["records"].extend([
            {
                "record_id": "count-a",
                "kind": "SOURCE_EVIDENCE",
                "role": "fact",
                "text": "The checklist count is 4.",
                "project": "control_plane",
                "fixture": "SYNTHETIC",
                "contradicts": ["count-b"],
                "provenance": _prov("synthetic/a.md", 1),
            },
            {
                "record_id": "count-b",
                "kind": "SOURCE_EVIDENCE",
                "role": "fact",
                "text": "The checklist count is 12.",
                "project": "control_plane",
                "fixture": "SYNTHETIC",
                "provenance": _prov("synthetic/b.md", 2),
            },
        ])
        result = assemble(request)
        texts = {row["statement_id"]: row["text"] for row in result["statements"]}
        self.assertEqual(texts["count-a"], "The checklist count is 4.")
        self.assertEqual(texts["count-b"], "The checklist count is 12.")
        self.assertEqual(result["contradictions"][0]["status"], "CONTRADICTED")
        current_ids = {row["statement_id"] for row in result["current_truth"]}
        self.assertNotIn("count-a", current_ids)
        self.assertNotIn("count-b", current_ids)

    def test_07_stale_claim_is_not_promoted(self) -> None:
        result = assemble(_base(file_claims=[{
            "claim_id": "snap-old",
            "statement": "the file is still the old hash",
            "evidence_path": "synthetic/old.md",
            "evidence_bytes": 10,
            "evidence_sha256": "11" * 32,
            "live_exists": True,
            "live_size": 20,
            "live_sha256": "22" * 32,
            "fixture": "SYNTHETIC",
        }]))
        stale = next(row for row in result["stale"] if row["statement_id"] == "snap-old")
        self.assertEqual(stale["status"], "STALE")
        self.assertTrue(stale["not_current_truth"])
        self.assertEqual(stale["provenance"]["sha256"], "11" * 32)
        fresh = next(row for row in result["statements"] if row["statement_id"] == "snap-old-fresh-measure")
        self.assertEqual(fresh["provenance"]["sha256"], "22" * 32)
        self.assertTrue(fresh["measurement_is_not_acceptance"])
        current_ids = {row["statement_id"] for row in result["current_truth"]}
        self.assertNotIn("snap-old", current_ids)
        self.assertIn("snap-old-fresh-measure", current_ids)

    def test_08_raw_source_is_referenced_not_duplicated(self) -> None:
        body = "RAW-BODY-SENTINEL do not copy this owner paragraph into the result."
        result = assemble(_base(records=[{
            "record_id": "raw-cite",
            "kind": "SOURCE_EVIDENCE",
            "role": "fact",
            "text": body,
            "citation_only": True,
            "project": "control_plane",
            "force": True,
            "fixture": "SYNTHETIC",
            "provenance": _prov("synthetic/raw.md", 100, sha=None),
        }]))
        blob = json.dumps(result)
        self.assertNotIn("RAW-BODY-SENTINEL", blob)
        cite = result["statements"][0]
        self.assertIsNone(cite["text"])
        self.assertTrue(cite["citation_only"])
        self.assertEqual(cite["provenance"]["path"], "synthetic/raw.md")
        self.assertEqual(cite["provenance"]["line_start"], 100)
        self.assertEqual(len(cite["provenance"]["stated_text_sha256"]), 64)

    def test_09_missing_source_is_not_invented(self) -> None:
        result = assemble(_base(records=[{
            "record_id": "gone",
            "kind": "UNKNOWN",
            "role": "unknown",
            "text": None,
            "project": "control_plane",
            "force": True,
            "fixture": "SYNTHETIC",
            "provenance": {
                "path": "synthetic/does-not-exist.md",
                "sha256": None,
                "byte_size": None,
                "line_start": None,
                "line_end": None,
                "section": None,
                "missing": True,
            },
        }]))
        row = result["statements"][0]
        self.assertEqual(row["status"], "MISSING")
        self.assertIsNone(row["text"])
        self.assertIn(row, result["missing"])
        self.assertNotIn("probably says", json.dumps(result))

    def test_10_every_statement_keeps_provenance(self) -> None:
        result = assemble(_base(candidate_text="send zip checklist"))
        self.assertGreaterEqual(len(result["statements"]), 3)
        for row in result["statements"]:
            prov = row["provenance"]
            self.assertTrue(prov.get("path") or prov.get("missing"))
            self.assertIn(prov["sha256_status"], ("present", "unknown", "missing"))
            if prov["sha256_status"] == "present":
                self.assertTrue(prov["sha256"])
            self.assertIn(row["kind"], {
                "OWNER_STATED",
                "STAKEHOLDER_STATED",
                "SOURCE_EVIDENCE",
                "SYNTHESIS",
                "UNKNOWN",
            })

    def test_synthesis_does_not_replace_owner_text(self) -> None:
        request = _base()
        request["records"].append({
            "record_id": "refined",
            "kind": "SYNTHESIS",
            "role": "synthesis",
            "text": "A shorter paraphrase of the checklist.",
            "project": "control_plane",
            "fixture": "SYNTHETIC",
            "provenance": _prov("synthetic/raw_refined.md", 8),
        })
        result = assemble(request)
        self.assertEqual(result["authority"], "raw_source")
        self.assertTrue(result["refined_is_not_authority"])
        self.assertEqual(result["synthesis"][0]["kind"], "SYNTHESIS")
        owner = next(row for row in result["owner_instructions"] if row["statement_id"] == "owner-1")
        self.assertEqual(owner["text"], OWNER)

    def test_parse_entries_reuse_on_synthetic_owner_block(self) -> None:
        log = "\n".join([
            "## O-0007",
            "2026-01-01 00:00:00 IST",
            "source: synthetic",
            "classification: default_owner_typed",
            "~~~~text",
            "Keep the synthetic owner sentence exactly.",
            "~~~~",
            "",
        ])
        result = assemble({
            "query": "synthetic owner sentence",
            "owner_log_text": log,
            "owner_log_path": "synthetic/raw.md",
            "fixture_label": "SYNTHETIC",
        })
        row = result["owner_instructions"][0]
        self.assertEqual(row["statement_id"], "O-0007")
        self.assertEqual(row["text"], "Keep the synthetic owner sentence exactly.")
        self.assertEqual(row["kind"], "OWNER_STATED")
        self.assertEqual(row["provenance"]["path"], "synthetic/raw.md")
        self.assertEqual(row["provenance"]["section"], "O-0007")

    def test_unrelated_claim_is_not_marked_superseded(self) -> None:
        result = assemble(_base(
            claim_log=[
                {"claim_id": "older", "statement": "old", "label": "VERIFIED"},
                {
                    "claim_id": "newer",
                    "statement": "new",
                    "label": "VERIFIED",
                    "supersedes": "older",
                },
                {"claim_id": "side", "statement": "side file", "label": "VERIFIED"},
            ],
            claim_log_root_id="older",
            file_claims=[
                {
                    "claim_id": "older",
                    "statement": "old hash",
                    "evidence_path": "synthetic/older.md",
                    "evidence_sha256": "11" * 32,
                    "evidence_bytes": 1,
                    "live_exists": True,
                    "live_sha256": "11" * 32,
                    "live_size": 1,
                    "fixture": "SYNTHETIC",
                },
                {
                    "claim_id": "side",
                    "statement": "side hash",
                    "evidence_path": "synthetic/side.md",
                    "evidence_sha256": "33" * 32,
                    "evidence_bytes": 3,
                    "live_exists": True,
                    "live_sha256": "33" * 32,
                    "live_size": 3,
                    "fixture": "SYNTHETIC",
                },
            ],
        ))
        older = next(row for row in result["statements"] if row["statement_id"] == "older")
        side = next(row for row in result["statements"] if row["statement_id"] == "side")
        self.assertEqual(older["status"], "SUPERSEDED")
        self.assertEqual(side["status"], "CURRENT")
        self.assertEqual(side["measurement"], "MATCH")
        self.assertTrue(side["measurement_is_not_acceptance"])

    def test_invented_text_on_a_missing_source_is_refused(self) -> None:
        with self.assertRaises(Exception):
            assemble(_base(records=[{
                "record_id": "invented",
                "kind": "OWNER_STATED",
                "role": "instruction",
                "text": "The owner definitely said this, though the file is gone.",
                "project": "control_plane",
                "force": True,
                "fixture": "SYNTHETIC",
                "provenance": {
                    "path": "synthetic/missing.md",
                    "sha256": None,
                    "missing": True,
                },
            }]))


if __name__ == "__main__":
    unittest.main()
