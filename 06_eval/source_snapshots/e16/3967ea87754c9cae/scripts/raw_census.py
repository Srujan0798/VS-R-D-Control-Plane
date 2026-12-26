#!/usr/bin/env python3
"""Read-only census and exact O-ID lookup for the owner raw log.

Reuses HEADER_RE and parse_entries from parse_raw.py. Does not call
parse_raw.main, does not write raw.md, and does not put record bodies in public
results.

Callers: scripts/test_raw_census.py and scripts/test_execution_04.py import the
functions. The CLI in main() writes only under 06_eval/raw_census/.
context_assembly.assemble consumes the lookup dicts through oid_lookups and does
not import this module at load time.

Execution 04 added two things. The fence audit now covers O, A and S, still
hash-only, and separates an embedded hash that could not be verified from an
absent one. Each O-ID lookup also carries body-free temporal metadata whose
timestamp value comes from parse_entries applied to the cited record block only;
nothing is inferred from mtime, a neighbouring record, the current date, or
synthesis.

parse_raw.parse_entries skips A and S and returns the record body. Its main()
writes staging JSON. The body parse_entries returns inside _temporal_from_block
is dropped before the function returns.

Execution 08 made the citation sample a fail-closed consumer of the Context
Assembly bundle. build_citation_sample refuses a bundle that is not
context-assembly-2, refuses one whose checks are missing, malformed or disagree
with their own summary, and refuses to publish current truth that carries
blocked, ambiguous, unresolved, textless or source-less evidence. Check states,
counts, evidence, reasons, null omissions and null reductions are copied through
unchanged, so a consumer can no longer turn an unavailable result into a clean
one.

Execution 10 records which file those bytes came from.
build_citation_from_bundle_file reads one bundle file, hashes those exact
bytes, and copies that path, hash and schema onto the citation. It does not
infer them from a filename, a timestamp or the schema string alone. A missing,
malformed or mismatched file is refused before a citation is returned. The
citation schema stays raw-oid-citation-sample-2, which is the version the
Execution 09 selector already treats as current.

Execution 12 adds build_traced_citation_from_bundle_file. It calls the
Execution 10 builder, then records the code path and producer-file hash on
that new citation only. build_citation_from_bundle_file still returns an
unstamped sample, and a timestamp still does not choose or refresh the file.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
from pathlib import Path
from typing import Any


def _load_parse_raw():
    path = Path(__file__).resolve().parent / "l2_owner_index" / "parse_raw.py"
    spec = importlib.util.spec_from_file_location("raw_census_parse_raw", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_PARSE_RAW = _load_parse_raw()
HEADER_RE = _PARSE_RAW.HEADER_RE
parse_entries = _PARSE_RAW.parse_entries
LINE_HEADER_RE = re.compile(r"^## ([OAS])-(\d{4})\s*$")
LOOSE_RECORD_RE = re.compile(r"^##\s*([A-Za-z])-(\d+)(.*)$")
FENCE_RE = re.compile(r"^~~~~text\n(.*?)\n?^~~~~\s*$", re.M | re.S)
EMBEDDED_HASH_RE = re.compile(
    r"^text sha256 after any marked redaction: `?([0-9a-f]{64})`?",
    re.M,
)
OID_RE = re.compile(r"^O-(\d{4})$")
NUM = r"`?([\d,]+)`?"
DASH = r"\s*[–-]\s*"
# Temporal metadata. parse_entries stays authoritative for the timestamp value.
# The detectors below mirror its three rules only to count candidate lines, so a
# second timestamp line or an unparseable timestamp-like line is reported instead
# of being silently resolved to the first match.
TIMESTAMP_RULE_SOURCE = "scripts/l2_owner_index/parse_raw.py parse_entries"
TEMPORAL_SCHEMA = "raw-oid-temporal-1"
# Line-anchored mirrors of the three parse_entries timestamp rules. They are not
# compiled with re.M because a leading `\s*` under MULTILINE can start a match on
# a blank line and drift the offset. These detectors only count candidate lines;
# parse_entries stays authoritative for the value.
PER_TURN_IST_LINE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} IST)\s*$")
PER_TURN_ISO_LINE_RE = re.compile(
    r"^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?[+-]\d{2}:\d{2})\s*$"
)
ANCHOR_EXPORT_LINE_RE = re.compile(
    r"^(per-turn time unavailable; exported at (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} IST);.*)$"
)
LOOSE_TIMESTAMP_LINE_RE = re.compile(r"^\s*\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}.*$")
CUMULATIVE_RE = re.compile(
    rf"Cumulative total in this file:\s*(?:\*\*)?\s*{NUM}\s+entries"
    rf".*?"
    rf"{NUM}\s+owner-typed\s+`O-(\d{{4}})`{DASH}`O-(\d{{4}})`"
    rf"\s*\+\s*{NUM}\s+agent/harness\s+`A-(\d{{4}})`{DASH}`A-(\d{{4}})`"
    rf"\s*\+\s*{NUM}\s+summary\s+`S-(\d{{4}})`{DASH}`S-(\d{{4}})`",
    re.S,
)
POINTER_RE = re.compile(
    r"through `(O-\d{4})`:\s*`?([\d,]+)`?\s+O\s+\+\s*`?([\d,]+)`?\s+A"
    r"\s+\+\s*`?([\d,]+)`?\s+S\s+=\s*`?([\d,]+)`?\s+entries"
    r"(?:,\s*`?([\d,]+)`?\s+bytes,\s*SHA-256\s+`([0-9a-f]{64})`)?"
)
# Loose detector for a pointer-like line that the strict rule rejects. It only
# classifies a candidate line; it never produces a claim.
POINTER_CANDIDATE_RE = re.compile(r"through\s+`?O-\d+`?.*?\bentries\b", re.I)
SCHEMA = "raw-census-1"
LOOKUP_SCHEMA = "raw-oid-lookup-1"
CITATION_SCHEMA = "raw-oid-citation-sample-2"
# The only Context Assembly bundle version this consumer accepts. A schema-1
# bundle is rejected, never reinterpreted.
CITATION_SOURCE_SCHEMA = "context-assembly-2"
# Statuses a consumer must never publish as current truth, whatever a bundle says.
UNSAFE_CURRENT_STATUSES = frozenset({"BLOCKED", "AMBIGUOUS", "UNRESOLVED"})
FORBIDDEN_KEYS = frozenset({
    "text",
    "body",
    "record_body",
    "owner_text",
    "entries",
    "block",
})
TRIPWIRE = ("~~~~text", "gender", "alias no", "entry no", "patient")


class CensusError(ValueError):
    """The census input is unusable or a public result would leak a body."""


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _parse_int(value: str) -> int:
    return int(value.replace(",", ""))


def _line_count(text: str) -> int:
    if text == "":
        return 0
    newlines = text.count("\n")
    if text.endswith("\n"):
        return newlines
    return newlines + 1


def _line_no(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def _heading_text(text: str, start: int) -> str:
    end = text.find("\n", start)
    if end < 0:
        end = len(text)
    return text[start:end].replace("\r", "")[:120]


def _body_fingerprint(block: str) -> dict[str, Any]:
    fences = list(FENCE_RE.finditer(block))
    embedded = EMBEDDED_HASH_RE.search(block)
    embedded_hash = embedded.group(1) if embedded else None
    if len(fences) != 1:
        return {
            "stated_text_sha256": None,
            "stated_text_bytes": None,
            "fence_count": len(fences),
            "embedded_text_sha256": embedded_hash,
            "embedded_text_sha256_match": None,
        }
    body = fences[0].group(1)
    digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
    match: bool | None
    if embedded_hash is None:
        match = None
    else:
        match = digest == embedded_hash
    return {
        "stated_text_sha256": digest,
        "stated_text_bytes": len(body.encode("utf-8")),
        "fence_count": 1,
        "embedded_text_sha256": embedded_hash,
        "embedded_text_sha256_match": match,
    }


def _temporal_from_block(block: str, owner_id: str) -> dict[str, Any]:
    """Body-free temporal metadata for one cited O-record.

    The timestamp value comes from parse_entries, the rule this control plane
    already recognizes, applied to the cited record block only. The body that
    parse_entries returns is dropped here and never leaves this function. Nothing
    is taken from file mtime, a neighbouring record, the current date, or
    synthesis.
    """
    entries = parse_entries(f"## {owner_id}\n{block}")
    entry = entries[0] if len(entries) == 1 else {}
    entry.pop("text", None)
    timestamp = entry.get("timestamp")
    basis = entry.get("timestamp_basis")
    note = entry.get("timestamp_note")

    per_turn = 0
    anchor = 0
    malformed: list[str] = []
    for line in block.split("\n"):
        if PER_TURN_IST_LINE_RE.match(line) or PER_TURN_ISO_LINE_RE.match(line):
            per_turn += 1
            continue
        if ANCHOR_EXPORT_LINE_RE.match(line):
            anchor += 1
            continue
        if LOOSE_TIMESTAMP_LINE_RE.match(line):
            malformed.append(line)
    ambiguous = (per_turn + anchor) > 1 or len(entries) != 1

    if len(entries) != 1:
        status = "UNCLASSIFIED"
        reason = "cited record did not resolve to exactly one parsed entry"
        value: str | None = None
        basis_out: str | None = None
    elif ambiguous:
        status = "UNCLASSIFIED"
        reason = "more than one timestamp line in the cited record"
        value = None
        basis_out = None
    elif timestamp and basis in ("per_turn", "per_turn_iso"):
        status = "PARSED_PER_TURN"
        reason = "per-turn timestamp line parsed from the cited record"
        value = timestamp
        basis_out = basis
    elif timestamp and basis == "source_anchor_export":
        status = "PARSED_SOURCE_ANCHOR_EXPORT"
        reason = "source anchor export time parsed from the cited record; not a per-turn event time"
        value = timestamp
        basis_out = basis
    elif malformed:
        status = "UNCLASSIFIED"
        reason = "a timestamp-like line in the cited record failed the parse rule"
        value = None
        basis_out = None
    else:
        status = "UNKNOWN"
        reason = "no timestamp line in the cited record"
        value = None
        basis_out = None
    return {
        "schema": TEMPORAL_SCHEMA,
        "status": status,
        "reason": reason,
        "timestamp": value,
        "basis": basis_out,
        "timestamp_note": note if status == "PARSED_SOURCE_ANCHOR_EXPORT" else None,
        "is_per_turn_event_time": status == "PARSED_PER_TURN",
        "rule_source": TIMESTAMP_RULE_SOURCE,
        "derived_from": "cited_record_block_only",
        "inferred": False,
        "per_turn_candidate_count": per_turn,
        "anchor_candidate_count": anchor,
        "malformed_candidate_count": len(malformed),
        "ambiguous": ambiguous,
        "body_included": False,
    }


def _id_num(owner_id: str) -> int:
    return int(owner_id.split("-", 1)[1])


def scan_headings(text: str) -> dict[str, Any]:
    """Index strict O/A/S headings. Blocks stay inside this process."""
    matches = list(HEADER_RE.finditer(text))
    last_line = _line_count(text)
    headings = []
    for index, match in enumerate(matches):
        kind, num = match.group(1), match.group(2)
        start_line = _line_no(text, match.start())
        block_end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        if index + 1 < len(matches):
            end_line = _line_no(text, matches[index + 1].start()) - 1
        else:
            end_line = last_line
        if end_line < start_line:
            end_line = start_line
        headings.append({
            "kind": kind,
            "number": int(num),
            "owner_id": f"{kind}-{num}",
            "line_start": start_line,
            "line_end": end_line,
            "heading_text": _heading_text(text, match.start()),
            "sequence_in_file": index + 1,
            "_block": text[match.end():block_end],
        })
    malformed = []
    unrecognized_lines = []
    deeper_hash_lines = 0
    hash_marks_not_at_line_start = 0
    for number, line in enumerate(text.splitlines(), 1):
        if "##" in line and not line.startswith("##"):
            hash_marks_not_at_line_start += 1
        if LINE_HEADER_RE.match(line):
            continue
        loose = LOOSE_RECORD_RE.match(line)
        if loose and loose.group(1).upper() in {"O", "A", "S"}:
            malformed.append({
                "line": number,
                "heading": line[:120],
                "reason": "looks like an O/A/S id and fails the four-digit heading rule",
            })
            continue
        if line.startswith("## ") or line.startswith("##\t"):
            unrecognized_lines.append(number)
        elif line.startswith("##"):
            deeper_hash_lines += 1
    return {
        "headings": headings,
        "malformed": malformed,
        "unrecognized_lines": unrecognized_lines,
        "deeper_hash_lines": deeper_hash_lines,
        "hash_marks_not_at_line_start": hash_marks_not_at_line_start,
        "line_count": last_line,
    }


def _type_report(headings: list[dict[str, Any]], kind: str) -> dict[str, Any]:
    rows = [row for row in headings if row["kind"] == kind]
    ids = [row["owner_id"] for row in rows]
    counts: dict[str, int] = {}
    for owner_id in ids:
        counts[owner_id] = counts.get(owner_id, 0) + 1
    duplicates = sorted(owner_id for owner_id, count in counts.items() if count > 1)
    numbers = {_id_num(owner_id) for owner_id in counts}
    gaps = []
    if numbers:
        for number in range(min(numbers), max(numbers) + 1):
            if number not in numbers:
                gaps.append(f"{kind}-{number:04d}")
    return {
        "heading_count": len(rows),
        "unique_id_count": len(counts),
        "first_id": rows[0]["owner_id"] if rows else None,
        "last_id": rows[-1]["owner_id"] if rows else None,
        "first_line": rows[0]["line_start"] if rows else None,
        "last_line": rows[-1]["line_start"] if rows else None,
        "numeric_min": f"{kind}-{min(numbers):04d}" if numbers else None,
        "numeric_max": f"{kind}-{max(numbers):04d}" if numbers else None,
        "duplicate_ids": duplicates,
        "gaps": gaps[:100],
        "gap_count": len(gaps),
        "file_order_matches_numeric_ends": (
            bool(rows)
            and rows[0]["owner_id"] == f"{kind}-{min(numbers):04d}"
            and rows[-1]["owner_id"] == f"{kind}-{max(numbers):04d}"
        ),
    }


def extract_preamble_claim(text: str) -> dict[str, Any]:
    """Parse the cumulative count sentence before the first strict record."""
    match = HEADER_RE.search(text)
    head = text[: match.start()] if match else text[:8000]
    found = CUMULATIVE_RE.search(head)
    if not found:
        return {
            "name": "raw_preamble",
            "parse_status": "unparsed",
            "claimed": None,
            "reason": "no cumulative O/A/S sentence before the first strict record heading",
        }
    total, o_count, o_first, o_last, a_count, a_first, a_last, s_count, s_first, s_last = found.groups()
    return {
        "name": "raw_preamble",
        "parse_status": "parsed",
        "claimed": {
            "total": _parse_int(total),
            "O": {
                "count": _parse_int(o_count),
                "first_id": f"O-{o_first}",
                "last_id": f"O-{o_last}",
            },
            "A": {
                "count": _parse_int(a_count),
                "first_id": f"A-{a_first}",
                "last_id": f"A-{a_last}",
            },
            "S": {
                "count": _parse_int(s_count),
                "first_id": f"S-{s_first}",
                "last_id": f"S-{s_last}",
            },
        },
        "reason": "cumulative sentence before the first strict record heading",
    }


def parse_pointer_claim(line: str, *, line_number: int | None = None) -> dict[str, Any]:
    found = POINTER_RE.search(line)
    if not found:
        return {
            "name": "active_order_pointer",
            "parse_status": "unparsed",
            "line_number": line_number,
            "claimed": None,
            "reason": "pointer line has no O + A + S entry sentence",
        }
    last_o, o_count, a_count, s_count, total, byte_size, digest = found.groups()
    claimed: dict[str, Any] = {
        "total": _parse_int(total),
        "through_id": last_o,
        "O": {"count": _parse_int(o_count), "last_id": last_o},
        "A": {"count": _parse_int(a_count)},
        "S": {"count": _parse_int(s_count)},
    }
    if byte_size is not None:
        claimed["byte_size"] = _parse_int(byte_size)
    if digest is not None:
        claimed["sha256"] = digest
    return {
        "name": "active_order_pointer",
        "parse_status": "parsed",
        "line_number": line_number,
        "claimed": claimed,
        "reason": "entry-count sentence parsed from the supplied pointer line",
    }


def locate_pointer_claim(order_text: str) -> dict[str, Any]:
    """Find the O + A + S pointer sentence by content, not by line number.

    The active order is edited by other sessions, so a fixed line index goes
    stale. This scans every line with the existing POINTER_RE and records the
    matched line number. Exactly one match is parsed by parse_pointer_claim.
    Zero matches stay unparsed and more than one match is ambiguous; neither is
    resolved by choosing a line.
    """
    lines = order_text.splitlines()
    matches: list[int] = []
    candidates: list[int] = []
    for number, line in enumerate(lines, 1):
        if POINTER_RE.search(line):
            matches.append(number)
        elif POINTER_CANDIDATE_RE.search(line):
            candidates.append(number)
    if len(matches) == 1:
        number = matches[0]
        claim = parse_pointer_claim(lines[number - 1], line_number=number)
        claim["pointer_candidates"] = matches
        claim["malformed_candidates"] = candidates
        claim["discovery"] = "content_addressed"
        return claim
    if len(matches) > 1:
        parse_status = "ambiguous"
        reason = f"{len(matches)} strict pointer sentences; the active pointer is ambiguous"
        line_number = None
    elif candidates:
        parse_status = "unparsed"
        reason = "a pointer-like line exists but does not match the strict O + A + S rule"
        line_number = candidates[0] if len(candidates) == 1 else None
    else:
        parse_status = "unparsed"
        reason = "no O + A + S pointer sentence in the active order"
        line_number = None
    return {
        "name": "active_order_pointer",
        "parse_status": parse_status,
        "line_number": line_number,
        "claimed": None,
        "reason": reason,
        "pointer_candidates": matches,
        "malformed_candidates": candidates,
        "discovery": "content_addressed",
    }


def _measured_view(reports: dict[str, dict[str, Any]], source: dict[str, Any]) -> dict[str, Any]:
    view: dict[str, Any] = {"total": sum(reports[kind]["heading_count"] for kind in "OAS")}
    for kind in "OAS":
        view[kind] = {
            "count": reports[kind]["heading_count"],
            "first_id": reports[kind]["first_id"],
            "last_id": reports[kind]["last_id"],
        }
    view["byte_size"] = source.get("byte_size")
    view["sha256"] = source.get("sha256")
    return view


def _field(claimed: Any, measured: Any) -> dict[str, Any]:
    return {
        "claimed": claimed,
        "measured": measured,
        "status": "AGREES" if claimed == measured else "DISAGREES",
    }


def compare_claim(
    measured: dict[str, Any],
    claim: dict[str, Any],
    observed_o_ids: list[str] | None = None,
) -> dict[str, Any]:
    """Compare one prior sentence with the heading census. Do not edit either side."""
    base: dict[str, Any] = {
        "name": claim.get("name"),
        "parse_status": claim.get("parse_status"),
        "line_number": claim.get("line_number"),
        "forced_agreement": False,
        "sources_edited": False,
    }
    if claim.get("parse_status") != "parsed" or not claim.get("claimed"):
        base.update({
            "status": "UNRESOLVED",
            "reason": claim.get("reason") or "prior claim could not be parsed",
            "fields": {},
        })
        return base
    claimed = claim["claimed"]
    fields: dict[str, Any] = {
        "total": _field(claimed.get("total"), measured.get("total")),
    }
    for kind in "OAS":
        left = claimed.get(kind) or {}
        right = measured.get(kind) or {}
        fields[f"{kind}_count"] = _field(left.get("count"), right.get("count"))
        if left.get("first_id") is not None:
            fields[f"{kind}_first_id"] = _field(left.get("first_id"), right.get("first_id"))
        if left.get("last_id") is not None:
            fields[f"{kind}_last_id"] = _field(left.get("last_id"), right.get("last_id"))
    if claimed.get("byte_size") is not None:
        fields["byte_size"] = _field(claimed.get("byte_size"), measured.get("byte_size"))
    if claimed.get("sha256") is not None:
        fields["sha256"] = _field(claimed.get("sha256"), measured.get("sha256"))
    status = "AGREES" if all(item["status"] == "AGREES" for item in fields.values()) else "DISAGREES"
    o_claimed_last = (claimed.get("O") or {}).get("last_id")
    extra_after: list[str] = []
    if isinstance(o_claimed_last, str) and o_claimed_last.startswith("O-") and observed_o_ids:
        limit = _id_num(o_claimed_last)
        extra_after = [owner_id for owner_id in observed_o_ids if _id_num(owner_id) > limit]
    base.update({
        "status": status,
        "reason": claim.get("reason"),
        "fields": fields,
        "o_ids_after_claimed_last": extra_after[:50],
        "o_ids_after_claimed_last_count": len(extra_after),
    })
    return base


def _fence_audit(headings: list[dict[str, Any]], kind: str) -> dict[str, int]:
    """Hash-only fence integrity for one record type. No body is emitted.

    The six Execution 03 keys keep their original meaning. Three keys were added
    so an unverifiable embedded hash is not confused with an absent one:
    `embedded_present_unverifiable`, `embedded_hash_line_absent`, and
    `ambiguous_records`. `embedded_absent` still counts every record whose
    embedded hash could not be checked, and equals the two new keys added
    together.
    """
    audit = {
        "records": 0,
        "one_fence": 0,
        "missing_fence": 0,
        "multiple_fences": 0,
        "embedded_match": 0,
        "embedded_mismatch": 0,
        "embedded_absent": 0,
        "embedded_present_unverifiable": 0,
        "embedded_hash_line_absent": 0,
        "ambiguous_records": 0,
    }
    for row in headings:
        if row["kind"] != kind or "_block" not in row:
            continue
        fingerprint = _body_fingerprint(row["_block"])
        audit["records"] += 1
        fence_count = fingerprint["fence_count"]
        if fence_count == 1:
            audit["one_fence"] += 1
        elif fence_count == 0:
            audit["missing_fence"] += 1
        else:
            audit["multiple_fences"] += 1
        if fence_count != 1:
            audit["ambiguous_records"] += 1
        match = fingerprint["embedded_text_sha256_match"]
        if match is True:
            audit["embedded_match"] += 1
        elif match is False:
            audit["embedded_mismatch"] += 1
        else:
            audit["embedded_absent"] += 1
            if fingerprint["embedded_text_sha256"] is None:
                audit["embedded_hash_line_absent"] += 1
            else:
                audit["embedded_present_unverifiable"] += 1
    return audit


def census_from_scan(
    scan: dict[str, Any],
    *,
    source_path: str,
    source_sha256: str,
    source_byte_size: int,
    prior_claims: list[dict[str, Any]] | None = None,
    fixture: str,
) -> dict[str, Any]:
    headings = scan["headings"]
    reports = {kind: _type_report(headings, kind) for kind in "OAS"}
    source = {
        "path": source_path,
        "sha256": source_sha256,
        "byte_size": source_byte_size,
    }
    measured = _measured_view(reports, source)
    observed_o_ids = [row["owner_id"] for row in headings if row["kind"] == "O"]
    comparisons = [
        compare_claim(measured, claim, observed_o_ids)
        for claim in (prior_claims or [])
    ]
    fence_audit = {kind: _fence_audit(headings, kind) for kind in "OAS"}
    duplicate_ids = [
        {"record_type": kind, "owner_id": owner_id}
        for kind in "OAS"
        for owner_id in reports[kind]["duplicate_ids"]
    ]
    malformed = scan["malformed"]
    unrecognized = scan["unrecognized_lines"]
    entry_count_definitive = not duplicate_ids and not malformed
    if entry_count_definitive:
        entry_reason = "strict headings are unique and no malformed O/A/S heading was found"
    else:
        entry_reason = "duplicate ids or malformed O/A/S headings make a single entry total incomplete"
    result = {
        "schema": SCHEMA,
        "fixture": fixture,
        "read_only": True,
        "body_included": False,
        "measurement_is_not_acceptance": True,
        "writes_sources": False,
        "heading_rule_source": "scripts/l2_owner_index/parse_raw.py HEADER_RE",
        "source": source,
        "line_count": scan["line_count"],
        "counts": {
            "O": reports["O"]["heading_count"],
            "A": reports["A"]["heading_count"],
            "S": reports["S"]["heading_count"],
            "recognized_records": measured["total"],
            "unique_ids": sum(reports[kind]["unique_id_count"] for kind in "OAS"),
        },
        "ranges": reports,
        "duplicate_ids": duplicate_ids,
        "gaps": {kind: reports[kind]["gaps"] for kind in "OAS"},
        "gap_counts": {kind: reports[kind]["gap_count"] for kind in "OAS"},
        "fence_audit": fence_audit,
        "o_fence_audit": fence_audit["O"],
        "fence_audit_note": (
            "hash-only; no body is stored. embedded_present_unverifiable separates an "
            "embedded hash that could not be checked from an absent one."
        ),
        "malformed_record_headings": malformed,
        "unrecognized_h2": {
            "count": len(unrecognized),
            "reason": "level-2 markdown headings that are not strict O/A/S record ids; excluded from the record count",
            "heading_text_included": False,
            "sample_line_numbers": unrecognized[:8],
        },
        "deeper_hash_lines": {
            "count": scan["deeper_hash_lines"],
            "reason": "lines that start with more than two hash marks, or with hash marks and no space; excluded from the record count",
            "heading_text_included": False,
        },
        "hash_marks_not_at_line_start": {
            "count": scan["hash_marks_not_at_line_start"],
            "reason": "hash marks after the first column; the record rule requires the mark at the start of the line",
            "heading_text_included": False,
        },
        "prior_claims": comparisons,
        "strict_heading_count_definitive": True,
        "entry_count_definitive": entry_count_definitive,
        "entry_count_definitive_reason": entry_reason,
        "copies_created": [],
    }
    assert_public(result)
    return result


def census_text(
    text: str,
    *,
    source_path: str,
    source_sha256: str,
    source_byte_size: int,
    prior_claims: list[dict[str, Any]] | None = None,
    fixture: str,
    preamble: bool = True,
) -> dict[str, Any]:
    claims = list(prior_claims or [])
    if preamble:
        claims = [extract_preamble_claim(text), *claims]
    scan = scan_headings(text)
    try:
        return census_from_scan(
            scan,
            source_path=source_path,
            source_sha256=source_sha256,
            source_byte_size=source_byte_size,
            prior_claims=claims,
            fixture=fixture,
        )
    finally:
        for row in scan["headings"]:
            row.pop("_block", None)


def _temporal_undetermined(status: str, reason: str) -> dict[str, Any]:
    return {
        "schema": TEMPORAL_SCHEMA,
        "status": status,
        "reason": reason,
        "timestamp": None,
        "basis": None,
        "timestamp_note": None,
        "is_per_turn_event_time": False,
        "rule_source": TIMESTAMP_RULE_SOURCE,
        "derived_from": "cited_record_block_only",
        "inferred": False,
        "per_turn_candidate_count": 0,
        "anchor_candidate_count": 0,
        "malformed_candidate_count": 0,
        "ambiguous": status == "UNCLASSIFIED",
        "body_included": False,
    }


def _occurrence(row: dict[str, Any], fingerprint: dict[str, Any], type_position: int) -> dict[str, Any]:
    return {
        "owner_id": row["owner_id"],
        "record_type": row["kind"],
        "line_start": row["line_start"],
        "line_end": row["line_end"],
        "heading_text": row["heading_text"],
        "sequence_in_type": type_position,
        "sequence_in_file": row["sequence_in_file"],
        "stated_text_sha256": fingerprint["stated_text_sha256"],
        "stated_text_bytes": fingerprint["stated_text_bytes"],
        "fence_count": fingerprint["fence_count"],
        "embedded_text_sha256": fingerprint["embedded_text_sha256"],
        "embedded_text_sha256_match": fingerprint["embedded_text_sha256_match"],
        "temporal": _temporal_from_block(row["_block"], row["owner_id"]),
        "body_included": False,
    }


def lookup_oid(
    text: str,
    requested_id: str,
    *,
    source_path: str,
    source_sha256: str,
    source_byte_size: int,
    fixture: str,
) -> dict[str, Any]:
    """Return provenance for one O-ID. The body is hashed and discarded."""
    scan = scan_headings(text)
    try:
        return _lookup_from_scan(
            scan,
            requested_id,
            source_path=source_path,
            source_sha256=source_sha256,
            source_byte_size=source_byte_size,
            fixture=fixture,
        )
    finally:
        for row in scan["headings"]:
            row.pop("_block", None)


def _lookup_from_scan(
    scan: dict[str, Any],
    requested_id: str,
    *,
    source_path: str,
    source_sha256: str,
    source_byte_size: int,
    fixture: str,
) -> dict[str, Any]:
    base: dict[str, Any] = {
        "schema": LOOKUP_SCHEMA,
        "requested_id": requested_id,
        "source_path": source_path,
        "source_sha256": source_sha256,
        "source_byte_size": source_byte_size,
        "body_included": False,
        "fixture": fixture,
        "measurement_is_not_acceptance": True,
        "exists": False,
        "line_start": None,
        "line_end": None,
        "heading_text": None,
        "record_type": None,
        "stated_text_sha256": None,
        "stated_text_bytes": None,
        "sequence_position": None,
        "sequence_in_file": None,
        "sequence_reliable": False,
        "fence_count": None,
        "embedded_text_sha256": None,
        "embedded_text_sha256_match": None,
        "temporal": _temporal_undetermined("UNKNOWN", "no cited record block was resolved"),
        "occurrences": [],
    }
    if not OID_RE.match(requested_id):
        base.update({
            "status": "MALFORMED",
            "reason": "requested id is not an O-ID with four digits",
        })
        assert_public(base)
        return base
    o_rows = [row for row in scan["headings"] if row["kind"] == "O"]
    positions = {id(row): index + 1 for index, row in enumerate(o_rows)}
    hits = [row for row in o_rows if row["owner_id"] == requested_id]
    nearby = [item for item in scan["malformed"] if requested_id in item["heading"]]
    if not hits:
        base.update({
            "status": "AMBIGUOUS" if nearby else "MISSING",
            "reason": (
                "strict heading is absent and a malformed heading mentions this id"
                if nearby else "no strict heading has this O-ID"
            ),
            "nearby_malformed_headings": nearby,
        })
        assert_public(base)
        return base
    occurrences = []
    for row in hits:
        fingerprint = _body_fingerprint(row["_block"])
        occurrences.append(_occurrence(row, fingerprint, positions[id(row)]))
    if len(hits) > 1:
        base.update({
            "exists": True,
            "status": "DUPLICATE",
            "record_type": "O",
            "sequence_reliable": False,
            "reason": "this O-ID has more than one strict heading; ranges stay separate",
            "occurrences": occurrences,
            "temporal": _temporal_undetermined(
                "UNCLASSIFIED",
                "more than one strict heading carries this O-ID; the cited record is ambiguous",
            ),
            "stated_text_sha256": None,
        })
        assert_public(base)
        return base
    one = occurrences[0]
    ambiguous_fence = one["fence_count"] != 1
    base.update({
        "exists": True,
        "status": "AMBIGUOUS" if ambiguous_fence else "FOUND",
        "reason": (
            "unique strict heading with one fenced body"
            if not ambiguous_fence else "unique heading without exactly one fenced body"
        ),
        "record_type": "O",
        "line_start": one["line_start"],
        "line_end": one["line_end"],
        "heading_text": one["heading_text"],
        "stated_text_sha256": None if ambiguous_fence else one["stated_text_sha256"],
        "stated_text_bytes": None if ambiguous_fence else one["stated_text_bytes"],
        "sequence_position": one["sequence_in_type"],
        "sequence_in_file": one["sequence_in_file"],
        "sequence_reliable": True,
        "fence_count": one["fence_count"],
        "embedded_text_sha256": one["embedded_text_sha256"],
        "embedded_text_sha256_match": one["embedded_text_sha256_match"],
        "temporal": one["temporal"],
        "occurrences": occurrences,
    })
    assert_public(base)
    return base


def read_source(path: Path) -> tuple[str, int, str]:
    data = path.read_bytes()
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise CensusError(f"{path} is not utf-8; census refused to guess a count") from exc
    return text, len(data), _sha256_bytes(data)


def census_file(
    path: Path,
    *,
    prior_claims: list[dict[str, Any]] | None = None,
    fixture: str,
) -> dict[str, Any]:
    text, size, digest = read_source(path)
    return census_text(
        text,
        source_path=str(path),
        source_sha256=digest,
        source_byte_size=size,
        prior_claims=prior_claims,
        fixture=fixture,
    )


def lookup_oid_file(path: Path, requested_id: str, *, fixture: str) -> dict[str, Any]:
    text, size, digest = read_source(path)
    return lookup_oid(
        text,
        requested_id,
        source_path=str(path),
        source_sha256=digest,
        source_byte_size=size,
        fixture=fixture,
    )


def assert_public(value: Any, trail: str = "$") -> None:
    if isinstance(value, dict):
        for key, item in value.items():
            if key in FORBIDDEN_KEYS:
                raise CensusError(f"{trail}.{key} is a body field")
            if key == "body_included" and item is not False:
                raise CensusError(f"{trail}.body_included must be false")
            assert_public(item, f"{trail}.{key}")
        return
    if isinstance(value, list):
        for index, item in enumerate(value):
            assert_public(item, f"{trail}[{index}]")
        return
    if isinstance(value, str):
        folded = value.casefold()
        for needle in TRIPWIRE:
            if needle in folded:
                raise CensusError(f"{trail} contains a withheld marker")
        if len(value) > 300:
            raise CensusError(f"{trail} is too long for a public census field")


def _public_destination(path: Path, *, root: Path) -> Path:
    destination = Path(path).resolve()
    allowed = root.resolve() / "06_eval" / "raw_census"
    if destination.parent != allowed:
        raise CensusError(f"refusing to write outside {allowed}")
    if destination.suffix != ".json":
        raise CensusError("public census output must be json")
    if destination.name.casefold().startswith("raw"):
        raise CensusError("refusing to create a raw copy")
    return destination


def write_public_json(path: Path, payload: dict[str, Any], *, root: Path) -> None:
    assert_public(payload)
    destination = _public_destination(path, root=root)
    if destination.exists():
        raise CensusError("refusing to overwrite an existing output")
    encoded = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    assert_public(json.loads(encoded))
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        raise CensusError("refusing to overwrite an existing output")
    destination.write_text(encoded, encoding="utf-8")


def live_outputs(root: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    """Build the live census and body-free lookups."""
    raw = root / "raw.md"
    text, size, digest = read_source(raw)
    order_text = (root / "01_portfolio" / "L2_ACTIVE_ORDER.md").read_text(encoding="utf-8")
    pointer = locate_pointer_claim(order_text)
    census = census_text(
        text,
        source_path="raw.md",
        source_sha256=digest,
        source_byte_size=size,
        prior_claims=[pointer],
        fixture="LIVE",
    )
    o_report = census["ranges"]["O"]
    requested: list[str] = []
    if o_report["first_id"]:
        requested.append(o_report["first_id"])
    preamble = next(item for item in census["prior_claims"] if item["name"] == "raw_preamble")
    claimed_last = ((preamble.get("fields") or {}).get("O_last_id") or {}).get("claimed")
    if isinstance(claimed_last, str) and claimed_last not in requested:
        requested.append(claimed_last)
    if o_report["last_id"] and o_report["last_id"] not in requested:
        requested.append(o_report["last_id"])
    if o_report["last_id"]:
        requested.append(f"O-{_id_num(o_report['last_id']) + 1:04d}")
    requested.append("O-12")
    lookups = [
        lookup_oid(
            text,
            owner_id,
            source_path="raw.md",
            source_sha256=digest,
            source_byte_size=size,
            fixture="LIVE",
        )
        for owner_id in requested
    ]
    bundle = {
        "schema": "raw-oid-lookup-set-1",
        "fixture": "LIVE",
        "body_included": False,
        "measurement_is_not_acceptance": True,
        "source": census["source"],
        "requested_ids": requested,
        "lookups": lookups,
    }
    assert_public(bundle)
    return census, bundle


def live_temporal_coverage(root: Path) -> dict[str, Any]:
    """Body-free timestamp coverage across every strict O heading."""
    raw = root / "raw.md"
    text, size, digest = read_source(raw)
    scan = scan_headings(text)
    try:
        status_counts: dict[str, int] = {}
        basis_counts: dict[str, int] = {}
        samples: dict[str, list[dict[str, Any]]] = {}
        malformed_lines = 0
        records_with_malformed = 0
        ambiguous_records = 0
        for row in scan["headings"]:
            if row["kind"] != "O" or "_block" not in row:
                continue
            temporal = _temporal_from_block(row["_block"], row["owner_id"])
            status = temporal["status"]
            status_counts[status] = status_counts.get(status, 0) + 1
            basis = temporal["basis"] or "none"
            basis_counts[basis] = basis_counts.get(basis, 0) + 1
            malformed_lines += temporal["malformed_candidate_count"]
            if temporal["malformed_candidate_count"]:
                records_with_malformed += 1
            if temporal["ambiguous"]:
                ambiguous_records += 1
            bucket = samples.setdefault(status, [])
            if len(bucket) < 5:
                bucket.append({
                    "owner_id": row["owner_id"],
                    "line_start": row["line_start"],
                    "line_end": row["line_end"],
                    "status": status,
                    "basis": temporal["basis"],
                    "timestamp": temporal["timestamp"],
                    "timestamp_note": temporal["timestamp_note"],
                    "is_per_turn_event_time": temporal["is_per_turn_event_time"],
                    "body_included": False,
                })
        coverage = {
            "schema": "raw-oid-temporal-coverage-1",
            "fixture": "LIVE",
            "body_included": False,
            "measurement_is_not_acceptance": True,
            "rule_source": TIMESTAMP_RULE_SOURCE,
            "derived_from": "cited_record_block_only",
            "inferred": False,
            "source": {"path": "raw.md", "sha256": digest, "byte_size": size},
            "o_records_scanned": sum(status_counts.values()),
            "status_counts": status_counts,
            "basis_counts": basis_counts,
            "malformed_candidate_lines": malformed_lines,
            "records_with_malformed_candidates": records_with_malformed,
            "ambiguous_records": ambiguous_records,
            "samples": samples,
        }
        assert_public(coverage)
        return coverage
    finally:
        for row in scan["headings"]:
            row.pop("_block", None)


E03_SOURCE_BYTES = 7305892
E03_SOURCE_SHA256 = "11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a"
PROVENANCE_PROTECTED = (
    "raw.md",
    "raw_refined.md",
    "01_portfolio/L2_ACTIVE_ORDER.md",
    "01_portfolio/OWNER_INSTRUCTION_REGISTER.md",
    "01_portfolio/portfolio_state.yaml",
    "04_dispatch/TASK_CHECKPOINT_STORE.json",
    "06_eval/evidence_claims/claims.jsonl",
    "scripts/evidence_claims.py",
    "scripts/execution_gate.py",
    "09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md",
    "06_reports/2026-12-18_ULTIMATE_EVOLUTION_EXECUTION_01.md",
    "06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_02.md",
    "06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_03.md",
    "06_eval/context_assembly/live_sample.json",
    "06_eval/raw_census/live_census.json",
    "06_eval/raw_census/live_lookups.json",
    "06_eval/raw_census/live_citation_sample.json",
)


def live_provenance_record(root: Path) -> dict[str, Any]:
    """Source-hash and protected-file provenance. Reads only; writes nothing here."""
    data = (root / "raw.md").read_bytes()
    digest = _sha256_bytes(data)
    prefix_sha = _sha256_bytes(data[:E03_SOURCE_BYTES])
    rows = []
    for rel in PROVENANCE_PROTECTED:
        path = root / rel
        if not path.is_file():
            rows.append({"path": rel, "present": False, "byte_size": None, "sha256": None})
            continue
        blob = path.read_bytes()
        rows.append({
            "path": rel,
            "present": True,
            "byte_size": len(blob),
            "sha256": _sha256_bytes(blob),
        })
    record = {
        "schema": "raw-provenance-record-1",
        "fixture": "LIVE",
        "body_included": False,
        "measurement_is_not_acceptance": True,
        "source": {"path": "raw.md", "sha256": digest, "byte_size": len(data)},
        "prior_snapshot": {
            "label": "Execution 03 report section 1",
            "byte_size": E03_SOURCE_BYTES,
            "sha256": E03_SOURCE_SHA256,
            "prefix_sha256": prefix_sha,
            "prior_prefix_still_intact": prefix_sha == E03_SOURCE_SHA256,
            "appended_bytes": len(data) - E03_SOURCE_BYTES,
        },
        "protected_files": rows,
    }
    assert_public(record)
    return record


def build_citation_sample(citation: dict[str, Any], *, fixture: str = "LIVE") -> dict[str, Any]:
    """Turn a Context Assembly bundle into a public citation sample.

    Execution 08. The sample used to publish `current_truth_ids` on its own, so a
    bundle whose checks never ran read as a clean result. This consumer now
    refuses a bundle that is not context-assembly-2, refuses one whose checks are
    missing, malformed or disagree with their own summary, and refuses to publish
    current truth that carries blocked, ambiguous, unresolved, textless or
    source-less evidence. States, counts, evidence, reasons, null omissions and
    null reductions are copied through unchanged: a state this consumer did not
    receive is never converted, and safe_for_acceptance is never raised here.

    This function does not record which file was read. A traceable citation is
    built by build_citation_from_bundle_file, which hashes the bytes it read.
    """
    from context_assembly import CHECK_STATES

    if not isinstance(citation, dict):
        raise CensusError("citation bundle must be an object")
    schema = citation.get("schema")
    if schema != CITATION_SOURCE_SCHEMA:
        raise CensusError(f"refusing a bundle that is not {CITATION_SOURCE_SCHEMA}: {schema!r}")
    if citation.get("checks_are_not_acceptance") is not True:
        raise CensusError("the bundle must state that its checks are not acceptance")

    checks = citation.get("checks")
    if not isinstance(checks, list) or not checks:
        raise CensusError("the bundle carries no checks, so no result may be read as clean")
    states: list[str] = []
    for index, row in enumerate(checks):
        if not isinstance(row, dict):
            raise CensusError(f"checks[{index}] is not an object")
        check_id = row.get("check_id")
        if not isinstance(check_id, str) or not check_id:
            raise CensusError(f"checks[{index}] carries no check_id")
        if not isinstance(row.get("purpose"), str) or not row["purpose"]:
            raise CensusError(f"{check_id}: a check must state its purpose")
        state = row.get("state")
        if state not in CHECK_STATES:
            raise CensusError(f"{check_id}: unknown check state {state!r}")
        count = row.get("result_count")
        reached_verdict = state in ("PASS", "FAIL")
        if reached_verdict and (not isinstance(count, int) or isinstance(count, bool)):
            raise CensusError(f"{check_id}: a check that reached a verdict needs a result_count")
        if not reached_verdict and count is not None:
            raise CensusError(f"{check_id}: a check without a verdict must not report a count")
        if row.get("safe_for_acceptance") is not (state == "PASS"):
            raise CensusError(f"{check_id}: safe_for_acceptance disagrees with the state")
        if not isinstance(row.get("evidence"), list):
            raise CensusError(f"{check_id}: evidence must be a list")
        states.append(state)

    summary = citation.get("check_summary")
    if not isinstance(summary, dict):
        raise CensusError("the bundle carries no check_summary")
    expected = {
        "total": len(checks),
        "pass": states.count("PASS"),
        "fail": states.count("FAIL"),
        "not_run": states.count("NOT_RUN"),
        "blocked": states.count("BLOCKED"),
        "unresolved": states.count("UNRESOLVED"),
    }
    for key, value in expected.items():
        if summary.get(key) != value:
            raise CensusError(f"check_summary.{key} disagrees with the checks")
    safe = all(state == "PASS" for state in states)
    if summary.get("safe_for_acceptance") is not safe:
        raise CensusError("check_summary.safe_for_acceptance disagrees with the checks")

    for key in (
        "omissions",
        "reductions",
        "excluded_from_current_truth",
        "current_truth",
        "cited_owner_records",
    ):
        if key not in citation:
            raise CensusError(f"the bundle carries no {key}")
    omissions = citation["omissions"]
    reductions = citation["reductions"]
    if omissions is not None and not isinstance(omissions, list):
        raise CensusError("omissions must be null or a list")
    if reductions is not None and not isinstance(reductions, list):
        raise CensusError("reductions must be null or a list")
    excluded = citation["excluded_from_current_truth"]
    if not isinstance(excluded, list):
        raise CensusError("excluded_from_current_truth must be a list")

    current_truth = citation["current_truth"]
    if not isinstance(current_truth, list):
        raise CensusError("current_truth must be a list")
    for row in current_truth:
        if not isinstance(row, dict):
            raise CensusError("a current_truth row is not an object")
        if not isinstance(row.get("statement_id"), str) or not row["statement_id"]:
            raise CensusError("a current_truth row carries no statement_id")
        statement_id = row.get("statement_id")
        status = row.get("status")
        if status in UNSAFE_CURRENT_STATUSES:
            raise CensusError(
                f"refusing to publish {statement_id} as current truth: status {status}"
            )
        if row.get("not_current_truth"):
            raise CensusError(
                f"refusing to publish {statement_id}: the bundle marks it not current truth"
            )
        if row.get("text") is None:
            raise CensusError(
                f"refusing to publish {statement_id}: a textless statement is not current truth"
            )
        if (row.get("provenance") or {}).get("missing"):
            raise CensusError(f"refusing to publish {statement_id}: its source is missing")

    current_ids = [row["statement_id"] for row in current_truth]
    excluded_ids = {
        row.get("statement_id") for row in excluded if isinstance(row, dict)
    }
    overlap = sorted(set(current_ids) & excluded_ids)
    if overlap:
        raise CensusError(f"a statement is published as current truth and excluded: {overlap}")

    cited_rows = []
    for row in citation["cited_owner_records"]:
        if not isinstance(row, dict):
            raise CensusError("a cited_owner_records row is not an object")
        if not isinstance(row.get("statement_id"), str) or not row["statement_id"]:
            raise CensusError("a cited record carries no statement_id")
        if isinstance(row.get("text"), str) and row["text"]:
            raise CensusError("citation carried a record body")
        if not isinstance(row.get("oid_citation"), dict):
            raise CensusError(f"{row['statement_id']}: a cited record must keep its oid_citation")
        cited_rows.append({
            "statement_id": row["statement_id"],
            "status": row["status"],
            "not_current_truth": row["not_current_truth"],
            "existence_is_not_current_truth": row.get("existence_is_not_current_truth"),
            "authority_status": row.get("authority_status"),
            "temporal_status": row.get("temporal_status"),
            "conflict_status": row.get("conflict_status"),
            "project_scope_unclassified": row.get("project_scope_unclassified"),
            "oid_citation": row["oid_citation"],
            "fixture": row.get("fixture"),
            "body_included": False,
        })

    return {
        "schema": CITATION_SCHEMA,
        "fixture": fixture,
        "body_included": False,
        "measurement_is_not_acceptance": True,
        "source_bundle_schema": schema,
        "checks_are_not_acceptance": True,
        "safe_for_acceptance": summary["safe_for_acceptance"],
        "check_summary": dict(summary),
        "checks": [
            {
                "check_id": row["check_id"],
                "purpose": row["purpose"],
                "state": row["state"],
                "result_count": row.get("result_count"),
                "items_checked": row.get("items_checked"),
                "evidence": list(row["evidence"]),
                "reason": row.get("reason"),
                "safe_for_acceptance": row["safe_for_acceptance"],
            }
            for row in checks
        ],
        "omissions": omissions,
        "reductions": reductions,
        "excluded_from_current_truth": list(excluded),
        "current_truth_ids": [row["statement_id"] for row in current_truth],
        "cited_owner_records": cited_rows,
    }


def build_citation_from_bundle_file(
    bundle_path: Path,
    *,
    root: Path,
    fixture: str = "LIVE",
    claimed_sha256: str | None = None,
) -> dict[str, Any]:
    """Cite one bundle file from the bytes just read.

    The recorded path is the path that was opened, relative to `root`. The
    recorded hash is SHA-256 of those bytes, computed here. A claimed hash, when
    the caller supplies one, must be that digest or the call refuses. The bundle
    is then parsed from the same bytes. No filename, timestamp or schema is
    consulted to choose a different file.
    """
    root = Path(root).resolve()
    requested = Path(bundle_path)
    if not requested.is_absolute():
        requested = root / requested
    try:
        resolved = requested.resolve()
        relative = resolved.relative_to(root).as_posix()
    except ValueError as exc:
        raise CensusError("source bundle path is outside the root") from exc
    if not resolved.is_file():
        raise CensusError(f"source bundle is missing: {relative}")
    data = resolved.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if claimed_sha256 is not None:
        if (
            not isinstance(claimed_sha256, str)
            or re.fullmatch(r"[0-9a-f]{64}", claimed_sha256) is None
        ):
            raise CensusError("claimed source bundle hash is malformed")
        if claimed_sha256 != digest:
            raise CensusError(
                "claimed source bundle hash does not match the bytes read"
            )
    try:
        payload = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise CensusError(f"source bundle is malformed json: {exc}") from exc
    if not isinstance(payload, dict):
        raise CensusError("source bundle is not a json object")
    sample = build_citation_sample(payload, fixture=fixture)
    sample["source_bundle_path"] = relative
    sample["source_bundle_sha256"] = digest
    sample["source_bundle_schema"] = payload.get("schema")
    if sample.get("schema") != CITATION_SCHEMA:
        raise CensusError("citation schema version was not recorded")
    if sample.get("source_bundle_schema") != CITATION_SOURCE_SCHEMA:
        raise CensusError("source bundle schema was not taken from the bytes read")
    if "generated_at" in sample or "produced_by" in sample:
        raise CensusError("citation lineage must not carry a generation stamp")
    return sample


def build_traced_citation_from_bundle_file(
    bundle_path: Path,
    *,
    root: Path,
    fixture: str = "LIVE",
    claimed_sha256: str | None = None,
    generated_at: str | None = None,
) -> dict[str, Any]:
    """Cite one bundle file, then name the function that emitted the citation.

    The path, hash, and schema come from build_citation_from_bundle_file.
    This wrapper does not replace that hash with a timestamp or a producer id.
    """
    sample = build_citation_from_bundle_file(
        bundle_path,
        root=root,
        fixture=fixture,
        claimed_sha256=claimed_sha256,
    )
    from context_assembly import AssemblyError, attach_producer_provenance

    try:
        return attach_producer_provenance(
            sample,
            produced_by="raw_census.build_traced_citation_from_bundle_file",
            producer_source=Path(__file__),
            artifact_type="citation-sample",
            generated_at=generated_at,
            root=root,
        )
    except AssemblyError as exc:
        raise CensusError(str(exc)) from exc


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Read-only raw census and O-ID lookup")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--census-out", type=Path, required=True)
    parser.add_argument("--lookups-out", type=Path, required=True)
    parser.add_argument("--citation-out", type=Path, required=True)
    parser.add_argument(
        "--bundle-in",
        type=Path,
        required=True,
        help="Context Assembly bundle file the citation is built from",
    )
    parser.add_argument("--temporal-out", type=Path, default=None)
    parser.add_argument("--provenance-out", type=Path, default=None)
    args = parser.parse_args()
    root = args.root.resolve()
    outputs = [args.census_out, args.lookups_out, args.citation_out]
    if args.temporal_out is not None:
        outputs.append(args.temporal_out)
    if args.provenance_out is not None:
        outputs.append(args.provenance_out)
    destinations = [_public_destination(path, root=root) for path in outputs]
    if len(set(destinations)) != len(destinations):
        raise CensusError("refusing to write one output path twice")
    for destination in destinations:
        if destination.exists():
            raise CensusError("refusing to overwrite an existing output")
    # Refuse a citation before any file is written. A missing or mismatched
    # bundle must not leave a census beside an unlineaged sample.
    citation_out = build_traced_citation_from_bundle_file(
        args.bundle_in, root=root, fixture="LIVE"
    )
    census, bundle = live_outputs(root)
    for destination in destinations:
        if destination.exists():
            raise CensusError("refusing to overwrite an existing output")
    write_public_json(args.census_out, census, root=root)
    write_public_json(args.lookups_out, bundle, root=root)
    write_public_json(args.citation_out, citation_out, root=root)
    if args.temporal_out is not None:
        write_public_json(args.temporal_out, live_temporal_coverage(root), root=root)
    if args.provenance_out is not None:
        write_public_json(args.provenance_out, live_provenance_record(root), root=root)
    counts = census["counts"]
    print(
        "census"
        f" O={counts['O']} A={counts['A']} S={counts['S']}"
        f" recognized={counts['recognized_records']}"
        f" lookups={len(bundle['lookups'])}"
    )


if __name__ == "__main__":
    main()
