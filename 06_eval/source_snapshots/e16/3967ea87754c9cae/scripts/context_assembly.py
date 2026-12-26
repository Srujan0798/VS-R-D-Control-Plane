#!/usr/bin/env python3
"""Read-only Context Assembly Engine.

parse_raw.parse_entries can read O-blocks. Its main() writes a staging dump and
expects a frozen id range. assemble_index.py writes the 17 Dec O-0001..O-1040
index. refined_crossref.main writes a heading map. None of them accept a
context query, apply a project boundary, or call the reduction and omission
checks. evidence_claims.py stores file measurements and exposes
instruction_reduced, dispatch_omits, measure_file_claim, and resolve_current.
It does not build a context result.

This module imports those functions. It does not call their writers, does not
append to the claim log, and does not modify raw.md, the active order, the
checkpoint store, or portfolio YAML.

An O-ID lookup dict can be cited through oid_lookups. The citation keeps the
source path, source hash, O-ID, line range, and stated_text_sha256. Existence
of the record does not put it in current_truth.

Execution 04 added body-free temporal metadata to that citation. The timestamp
value is produced by raw_census from the cited record block only. A known
timestamp does not promote the record: authority and conflict stay
UNCLASSIFIED, and a cited record stays outside current_truth.

Execution 06 made anchored-slice resolution uniqueness-aware. Every matching
line is recorded, a single match resolves on its own, and more than one match
resolves only when the caller declares an explicit policy and a reason.
Otherwise the anchor is AMBIGUOUS and no text is produced. The first match is
never used as a silent default.

Execution 07 added explicit check states. Every verification check reports
PASS, FAIL, NOT_RUN, BLOCKED or UNRESOLVED, and reports a result count only
when it reached a verdict. A check that did not run never reports a zero.
Schema context-assembly-2 adds `checks`, `check_summary`,
`excluded_from_current_truth` and `contradictions_unevaluated`, and `omissions`
and `reductions` are null when their check did not run.

Execution 12 stamps a newly emitted bundle with the code path that wrote it,
the hash of that producer file, and a copy of the source-lineage hashes already
on the bundle. Those fields do not decide freshness or acceptance, and they
are not a reproducible-build identifier. assemble() itself stays unstamped.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any

from evidence_claims import (
    dispatch_omits,
    instruction_reduced,
    load_claims,
    measure_file_claim,
    resolve_current,
    sha256_file,
)


def _load_parse_entries():
    """Import parse_entries without running parse_raw.main or adding a package."""
    path = Path(__file__).resolve().parent / "l2_owner_index" / "parse_raw.py"
    spec = importlib.util.spec_from_file_location("l2_owner_index_parse_raw", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.parse_entries


parse_entries = _load_parse_entries()

SCHEMA = "context-assembly-2"
KINDS = frozenset({
    "OWNER_STATED",
    "STAKEHOLDER_STATED",
    "SOURCE_EVIDENCE",
    "SYNTHESIS",
    "UNKNOWN",
})
ROLES = frozenset({
    "instruction",
    "concern",
    "fact",
    "event",
    "synthesis",
    "constraint",
    "commitment",
    "decision",
    "unknown",
})
NOT_CURRENT = frozenset({
    "STALE",
    "CONTRADICTED",
    "MISSING",
    "UNKNOWN",
    "PRESENT_WITHHELD",
    "SUPERSEDED",
    "UNRESOLVED",
    "ABSENT",
    "CITED",
    "AMBIGUOUS",
    "DUPLICATE",
    "MALFORMED",
    "BLOCKED",
})
CHECK_STATES = frozenset({"PASS", "FAIL", "NOT_RUN", "BLOCKED", "UNRESOLVED"})
# Why a statement is kept out of current truth. Consumers read this instead of
# inferring a reason from a shorter list.
EXCLUSION_REASONS = {
    "STALE": "the stored measurement no longer matches the live file",
    "CONTRADICTED": "a named counter-record disagrees; both stay visible",
    "MISSING": "the cited source is absent and no text was invented",
    "UNKNOWN": "the engine refused to fill the statement in",
    "PRESENT_WITHHELD": "the content is withheld by policy",
    "SUPERSEDED": "a later claim supersedes this one",
    "UNRESOLVED": "the evidence could not be resolved to a single source",
    "ABSENT": "the claimed evidence file does not exist",
    "CITED": "existence, hashes and line ranges are evidence, not an asserted sentence",
    "AMBIGUOUS": "the anchor matched more than one line and no policy was declared",
    "DUPLICATE": "the cited record id appears more than once",
    "MALFORMED": "the cited record heading is malformed",
    "BLOCKED": "the source is blocked and no authoritative relocation exists",
}
_TOKEN = re.compile(r"[a-z0-9]{4,}")
_WITHHOLD = re.compile(
    r"gender|alias\s*no|entry\s*no|patient identity|phone|\bwa000\b",
    re.IGNORECASE,
)


class AssemblyError(ValueError):
    """The request is missing a field or asks the engine to invent a source."""


# Source paths used by build_live_request. The source-vault index is the only
# authority consulted when an ordered path has moved.
SOURCE_VAULT_INDEX = Path("00_SOURCE_VAULT") / "00_INDEX.md"
SOURCE_ORDER_PATH = Path("01_portfolio") / "L2_ACTIVE_ORDER.md"
CONCERNS_PATH = Path("00_governance") / "OWNER_CONCERNS_AS_RULES_2026-12-13.md"
EXPECTED_ABSENT = frozenset({"06_reports/2026-12-18_NIGHT_SEND_PACK.md"})

# Anchored-slice resolution. "unique" is the default and resolves only when
# exactly one line matches. The other policies are explicit selections and
# require a reason, so a repeated anchor can never be resolved silently.
ANCHOR_POLICIES = frozenset({"unique", "first", "last", "index", "line"})
ANCHOR_POLICY_NEEDS_REASON = frozenset({"first", "last", "index", "line"})
# The order range this control plane declares withheld. Anchor resolution
# refuses to emit text from inside it, whatever policy is declared, so a policy
# can never pull protected content into evidence.
WITHHELD_ORDER_RANGE = (720, 738)
# Anchor evidence that survives into statement provenance.
ANCHOR_PROVENANCE_KEYS = (
    "anchor_status",
    "anchor_pattern",
    "anchor_policy",
    "anchor_policy_index",
    "anchor_policy_line",
    "anchor_policy_reason",
    "anchor_candidate_count",
    "anchor_candidate_lines",
    "anchor_first_line",
    "anchor_last_line",
    "anchor_malformed_candidate_lines",
    "anchor_protected_ranges",
    "anchor_resolution_method",
    "matched_text_sha256",
    "matched_text_bytes",
)


def _backticked_paths(text: str) -> list[str]:
    return [item.strip() for item in re.findall(r"`([^`\n]+)`", text)]


def authoritative_relocation(root: Path, relative: str) -> dict[str, Any]:
    """Look for a source-vault index line that names this filename.

    Only 00_SOURCE_VAULT/00_INDEX.md is consulted. An archive path is never
    returned, and a filename with more than one existing candidate stays
    ambiguous instead of being resolved by preference.
    """
    index = root / SOURCE_VAULT_INDEX
    name = Path(relative).name
    if not index.is_file():
        return {"status": "INDEX_ABSENT", "candidates": [], "index_path": str(SOURCE_VAULT_INDEX)}
    candidates: list[str] = []
    for line in index.read_text(encoding="utf-8").splitlines():
        for item in _backticked_paths(line):
            if Path(item).name == name and item != relative and (root / item).is_file():
                candidates.append(item)
    unique = sorted(set(candidates))
    if len(unique) == 1:
        return {"status": "MAPPED", "candidates": unique, "index_path": str(SOURCE_VAULT_INDEX)}
    if len(unique) > 1:
        return {"status": "AMBIGUOUS", "candidates": unique, "index_path": str(SOURCE_VAULT_INDEX)}
    return {"status": "NO_MAPPING", "candidates": [], "index_path": str(SOURCE_VAULT_INDEX)}


def resolve_source_path(root: Path, relative: str) -> dict[str, Any]:
    """Classify one source path without moving, copying or rewriting it.

    PRESENT: the ordered path is a file.
    RELOCATED: the ordered path is absent and the source-vault index names
    exactly one existing alternative.
    BLOCKED: absent with no authoritative mapping. An archive copy is not read.
    EXPECTED_ABSENT: a path this request deliberately treats as missing.
    """
    root = root.resolve()
    ordered = root / relative
    row: dict[str, Any] = {
        "path": relative,
        "ordered_path_present": ordered.is_file(),
        "status": "UNKNOWN",
        "resolved_path": None,
        "resolution": None,
        "byte_size": None,
        "sha256": None,
        "archive_used": False,
        "index": None,
        "reason": None,
    }
    if relative in EXPECTED_ABSENT and not ordered.is_file():
        row["status"] = "EXPECTED_ABSENT"
        row["reason"] = "this request deliberately records this path as missing"
        return row
    if ordered.is_file():
        row["status"] = "PRESENT"
        row["resolved_path"] = relative
        row["resolution"] = "ordered_path"
        row["byte_size"], row["sha256"] = sha256_file(ordered)
        return row
    mapping = authoritative_relocation(root, relative)
    row["index"] = mapping
    if mapping["status"] == "MAPPED":
        target = mapping["candidates"][0]
        row["status"] = "RELOCATED"
        row["resolved_path"] = target
        row["resolution"] = "source_vault_index"
        row["byte_size"], row["sha256"] = sha256_file(root / target)
        row["reason"] = "ordered path absent; the source-vault index names this alternative"
        return row
    row["status"] = "BLOCKED"
    if mapping["status"] == "AMBIGUOUS":
        row["reason"] = "ordered path absent and the source-vault index names more than one candidate"
    else:
        row["reason"] = (
            "ordered path absent and the source-vault index names no usable relocation; "
            "archive copies are not read"
        )
    return row


def resolve_anchor(
    lines: list[str],
    pattern: str,
    span: int,
    *,
    policy: str = "unique",
    index: int | None = None,
    line: int | None = None,
    reason: str | None = None,
    protected_ranges: tuple[tuple[int, int], ...] = (),
) -> dict[str, Any]:
    """Resolve one anchor by content, uniqueness-aware and fail-closed.

    Every matching line is recorded. Exactly one match resolves without a
    policy. More than one match resolves only when the caller declares an
    explicit policy and a reason; otherwise the anchor is AMBIGUOUS and no text
    is produced. A declared policy that cannot select one of the recorded
    candidates is UNRESOLVED. No match at all is ANCHOR_NOT_FOUND. A selection
    whose span touches a protected range is UNRESOLVED and emits no text. The
    first match is never used as a silent default, and no text is ever invented.
    """
    if policy not in ANCHOR_POLICIES:
        raise AssemblyError(f"unknown anchor policy {policy!r}")
    if policy in ANCHOR_POLICY_NEEDS_REASON and not (isinstance(reason, str) and reason.strip()):
        raise AssemblyError(f"anchor policy {policy!r} requires a reason")
    rx = re.compile(pattern)
    candidates = [number for number, text in enumerate(lines, 1) if rx.search(text)]
    detail: dict[str, Any] = {
        "anchor_pattern": pattern,
        "anchor_policy": policy,
        "anchor_policy_index": index,
        "anchor_policy_line": line,
        "anchor_policy_reason": reason,
        "anchor_candidate_count": len(candidates),
        "anchor_candidate_lines": candidates,
        "anchor_first_line": candidates[0] if candidates else None,
        "anchor_last_line": candidates[-1] if candidates else None,
        "anchor_protected_ranges": [list(item) for item in protected_ranges],
        "anchor_status": None,
        "anchor_resolution_method": None,
        "status_hint": None,
        "line_start": None,
        "line_end": None,
        "text": None,
        "matched_text_sha256": None,
        "matched_text_bytes": None,
    }

    def unresolved(state: str, hint: str, method: str) -> dict[str, Any]:
        detail.update(
            anchor_status=state,
            anchor_resolution_method=method,
            status_hint=hint,
        )
        return detail

    if not candidates:
        return unresolved("ANCHOR_NOT_FOUND", "STALE", "unresolved_missing")
    chosen: int | None = None
    method = ""
    if policy == "unique":
        if len(candidates) != 1:
            return unresolved("AMBIGUOUS", "AMBIGUOUS", "unresolved_ambiguous")
        chosen = candidates[0]
        method = "unique_match"
    elif policy == "first":
        chosen = candidates[0]
        method = "policy_first"
    elif policy == "last":
        chosen = candidates[-1]
        method = "policy_last"
    elif policy == "index":
        if not (isinstance(index, int) and not isinstance(index, bool) and 1 <= index <= len(candidates)):
            return unresolved("UNRESOLVED", "UNRESOLVED", "unresolved_policy_no_candidate")
        chosen = candidates[index - 1]
        method = "policy_index"
    else:  # policy == "line"
        if not (isinstance(line, int) and not isinstance(line, bool) and line in candidates):
            return unresolved("UNRESOLVED", "UNRESOLVED", "unresolved_policy_no_candidate")
        chosen = line
        method = "policy_line"
    end = min(chosen + span - 1, len(lines))
    for low, high in protected_ranges:
        if chosen <= high and low <= end:
            return unresolved("UNRESOLVED", "UNRESOLVED", "unresolved_protected_range")
    text = "\n".join(lines[chosen - 1:end]).strip()
    detail.update(
        anchor_status="LOCATED",
        anchor_resolution_method=method,
        status_hint=None,
        line_start=chosen,
        line_end=end,
        text=text,
        matched_text_sha256=_sha256_text(text),
        matched_text_bytes=len(text.encode("utf-8")),
    )
    return detail


def _anchored_slice(
    lines: list[str],
    pattern: str,
    span: int,
    *,
    policy: str = "unique",
    index: int | None = None,
    line: int | None = None,
    reason: str | None = None,
    protected_ranges: tuple[tuple[int, int], ...] = (),
) -> tuple[int | None, int | None, str | None, str]:
    """Resolve an anchor and return (start, end, text, state). No silent first match."""
    detail = resolve_anchor(
        lines,
        pattern,
        span,
        policy=policy,
        index=index,
        line=line,
        reason=reason,
        protected_ranges=protected_ranges,
    )
    return detail["line_start"], detail["line_end"], detail["text"], detail["anchor_status"]


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _tokens(text: str) -> set[str]:
    return set(_TOKEN.findall(text.casefold()))


def _provenance(record: dict[str, Any]) -> dict[str, Any]:
    raw = record.get("provenance") or {}
    if not isinstance(raw, dict):
        raise AssemblyError(f"{record.get('record_id')}: provenance must be an object")
    path = raw.get("path")
    missing = bool(raw.get("missing"))
    if not path and not missing:
        raise AssemblyError(f"{record.get('record_id')}: provenance needs a path or missing=true")
    sha = raw.get("sha256")
    provenance = {
        "path": path,
        "sha256": sha,
        "sha256_status": "present" if sha else ("missing" if missing else "unknown"),
        "byte_size": raw.get("byte_size"),
        "line_start": raw.get("line_start"),
        "line_end": raw.get("line_end"),
        "section": raw.get("section"),
        "missing": missing,
    }
    if "stated_text_sha256" in raw:
        provenance["stated_text_sha256"] = raw.get("stated_text_sha256")
    if raw.get("owner_id"):
        provenance["owner_id"] = raw.get("owner_id")
    if "body_included" in raw:
        provenance["body_included"] = raw.get("body_included")
    for key in ANCHOR_PROVENANCE_KEYS:
        if key in raw:
            provenance[key] = raw[key]
    return provenance


def _lost_phrases(original: str, stored: str, phrases: list[str]) -> list[str]:
    folded = stored.casefold()
    lost = []
    for phrase in phrases:
        if phrase.casefold() in original.casefold() and phrase.casefold() not in folded:
            lost.append(phrase)
    return lost


def record_from_oid_lookup(lookup: dict[str, Any]) -> dict[str, Any]:
    """Cite one body-free O-ID lookup. Existence is not current truth."""
    if lookup.get("body_included") is not False:
        raise AssemblyError("O-ID lookup must set body_included false")
    for key in ("text", "body", "record_body", "owner_text"):
        value = lookup.get(key)
        if isinstance(value, str) and value:
            raise AssemblyError("O-ID lookup carried a record body")
    owner_id = lookup.get("requested_id")
    if not isinstance(owner_id, str) or not owner_id:
        raise AssemblyError("O-ID lookup needs requested_id")
    status = {
        "FOUND": "CITED",
        "MISSING": "MISSING",
        "DUPLICATE": "DUPLICATE",
        "MALFORMED": "MALFORMED",
        "AMBIGUOUS": "AMBIGUOUS",
    }.get(str(lookup.get("status")), "UNKNOWN")
    temporal = lookup.get("temporal")
    if not isinstance(temporal, dict):
        temporal = None
    raw_temporal_status = temporal.get("status") if temporal else None
    temporal_status = (
        str(raw_temporal_status)
        if isinstance(raw_temporal_status, str) and raw_temporal_status
        else "UNCLASSIFIED"
    )
    return {
        "record_id": f"cite-{owner_id}",
        "kind": "SOURCE_EVIDENCE",
        "role": "fact",
        "text": None,
        "citation_only": True,
        "force": True,
        "status_hint": status,
        "project": None,
        "authority_status": "UNCLASSIFIED",
        "temporal_status": temporal_status,
        "conflict_status": "UNCLASSIFIED",
        "existence_is_not_current_truth": True,
        "temporal": temporal,
        "fixture": lookup.get("fixture"),
        "provenance": {
            "path": lookup.get("source_path"),
            "sha256": lookup.get("source_sha256"),
            "byte_size": lookup.get("source_byte_size"),
            "line_start": lookup.get("line_start"),
            "line_end": lookup.get("line_end"),
            "section": owner_id,
            "owner_id": owner_id,
            "stated_text_sha256": lookup.get("stated_text_sha256"),
            "missing": status == "MISSING",
            "body_included": False,
        },
    }


def records_from_owner_log(text: str, *, source_path: str, citation_only: bool = False) -> list[dict[str, Any]]:
    """Turn parse_entries output into assembly records. Does not write staging JSON."""
    records = []
    for entry in parse_entries(text):
        body = entry.get("text") or ""
        records.append({
            "record_id": entry["owner_id"],
            "kind": "OWNER_STATED",
            "role": "instruction",
            "text": body,
            "project": None,
            "citation_only": citation_only,
            "provenance": {
                "path": source_path,
                "sha256": entry.get("stated_text_sha256"),
                "byte_size": len(body.encode("utf-8")),
                "line_start": entry.get("line"),
                "line_end": entry.get("line"),
                "section": entry["owner_id"],
                "missing": False,
            },
        })
    return records


def _relevant(record: dict[str, Any], query_tokens: set[str], anchor_ids: set[str]) -> bool:
    if record.get("force") or record["record_id"] in anchor_ids:
        return True
    if record.get("role") == "constraint" and query_tokens & _tokens(record.get("text") or ""):
        return True
    return bool(query_tokens & _tokens(record.get("text") or ""))


def _statement_from_record(record: dict[str, Any], *, status: str) -> dict[str, Any]:
    provenance = _provenance(record)
    original = record.get("text")
    citation_only = bool(record.get("citation_only"))
    withheld = status == "PRESENT_WITHHELD" or (
        isinstance(original, str) and _WITHHOLD.search(original) and record.get("withhold_sensitive")
    )
    if withheld:
        status = "PRESENT_WITHHELD"
        text_out = None
    elif provenance["missing"] and not original:
        status = "MISSING" if provenance["path"] else "UNKNOWN"
        text_out = None
    elif provenance["missing"] and original:
        raise AssemblyError(
            f"{record['record_id']}: missing source cannot carry invented text"
        )
    elif citation_only:
        text_out = None
        if isinstance(original, str) and original:
            provenance["stated_text_sha256"] = provenance["sha256"] or _sha256_text(original)
            provenance["stated_text_bytes"] = len(original.encode("utf-8"))
            if not provenance["sha256"]:
                provenance["sha256"] = provenance["stated_text_sha256"]
                provenance["sha256_status"] = "present"
    else:
        if original is None:
            status = "UNKNOWN"
        text_out = original
    if text_out is None and status not in NOT_CURRENT:
        # File presence, a hash and a line range are evidence, not an asserted
        # sentence. Existence alone must never read as current truth.
        status = "CITED"
    statement = {
        "statement_id": record["record_id"],
        "kind": record["kind"],
        "role": record["role"],
        "text": text_out,
        "concern_facet": record.get("concern_facet"),
        "project": record.get("project"),
        "wording_preserved": (not citation_only) and text_out == original and original is not None,
        "citation_only": citation_only or text_out is None,
        "status": status,
        "not_current_truth": status in NOT_CURRENT,
        "measurement_is_not_acceptance": True,
        "provenance": provenance,
        "fixture": record.get("fixture"),
    }
    if record.get("existence_is_not_current_truth"):
        statement["existence_is_not_current_truth"] = True
        statement["authority_status"] = record.get("authority_status", "UNCLASSIFIED")
        statement["temporal_status"] = record.get("temporal_status", "UNCLASSIFIED")
        statement["conflict_status"] = record.get("conflict_status", "UNCLASSIFIED")
        statement["project_scope_unclassified"] = record.get("project") is None
    owner_id = provenance.get("owner_id")
    if owner_id:
        statement["text"] = None
        statement["wording_preserved"] = False
        statement["citation_only"] = True
        statement["oid_citation"] = {
            "path": provenance.get("path"),
            "source_sha256": provenance.get("sha256"),
            "owner_id": owner_id,
            "line_start": provenance.get("line_start"),
            "line_end": provenance.get("line_end"),
            "stated_text_sha256": provenance.get("stated_text_sha256"),
            "temporal": record.get("temporal"),
            "body_included": False,
        }
    return statement


def _check(
    check_id: str,
    purpose: str,
    state: str,
    *,
    result_count: int | None = None,
    items_checked: int | None = None,
    evidence: list[dict[str, Any]] | None = None,
    reason: str | None = None,
) -> dict[str, Any]:
    """Build one check report. A count exists only when a verdict exists.

    A check that reached a verdict must report how many findings it produced.
    A check that did not reach one must not report a count at all, because a
    zero would read as a clean result.
    """
    if state not in CHECK_STATES:
        raise AssemblyError(f"unknown check state {state!r}")
    reached_verdict = state in ("PASS", "FAIL")
    if reached_verdict and result_count is None:
        raise AssemblyError(f"{check_id}: a check that reached a verdict needs a result_count")
    if not reached_verdict and result_count is not None:
        raise AssemblyError(f"{check_id}: a check without a verdict must not report a count")
    return {
        "check_id": check_id,
        "purpose": purpose,
        "state": state,
        "result_count": result_count,
        "items_checked": items_checked,
        "evidence": list(evidence or []),
        "reason": reason,
        "safe_for_acceptance": state == "PASS",
    }


def _status_for(record: dict[str, Any], contradicted: set[str]) -> str:
    provenance = record.get("provenance") or {}
    if record.get("status_hint"):
        return str(record["status_hint"])
    if provenance.get("missing"):
        return "MISSING" if provenance.get("path") else "UNKNOWN"
    if record["record_id"] in contradicted:
        return "CONTRADICTED"
    return "CURRENT"


def assemble(request: dict[str, Any]) -> dict[str, Any]:
    """Return a traceable context bundle. Does not write files."""
    if not isinstance(request, dict):
        raise AssemblyError("request must be an object")
    query = request.get("query")
    if not isinstance(query, str) or not query.strip():
        raise AssemblyError("query is required")
    project = request.get("project")
    records = list(request.get("records") or [])
    if request.get("owner_log_text") is not None:
        records.extend(records_from_owner_log(
            request["owner_log_text"],
            source_path=request.get("owner_log_path") or "synthetic-owner-log",
            citation_only=bool(request.get("owner_log_citation_only")),
        ))
    for lookup in request.get("oid_lookups") or []:
        records.append(record_from_oid_lookup(lookup))
    for record in records:
        if record.get("kind") not in KINDS:
            raise AssemblyError(f"unknown kind on {record.get('record_id')}")
        if record.get("role") not in ROLES:
            raise AssemblyError(f"unknown role on {record.get('record_id')}")
        if "record_id" not in record:
            raise AssemblyError("record_id is required")

    by_id = {row["record_id"]: row for row in records}
    if len(by_id) != len(records):
        raise AssemblyError("duplicate record_id")

    contradicted: set[str] = set()
    pairs: list[dict[str, str]] = []
    for record in records:
        for other in record.get("contradicts") or []:
            if other not in by_id:
                pairs.append({
                    "left": record["record_id"],
                    "right": other,
                    "status": "UNKNOWN",
                    "note": "named counter-record is not in the request",
                })
                continue
            contradicted.add(record["record_id"])
            contradicted.add(other)
            pairs.append({
                "left": record["record_id"],
                "right": other,
                "status": "CONTRADICTED",
                "note": "both records stay visible; neither is chosen",
            })

    query_tokens = _tokens(query)
    anchor_ids = set(request.get("anchor_ids") or [])
    included: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    for record in records:
        if project and record.get("project") not in (None, project):
            excluded.append({
                "record_id": record["record_id"],
                "project": record.get("project"),
                "reason": "project boundary",
            })
            continue
        partner = record["record_id"] in contradicted
        if partner or _relevant(record, query_tokens, anchor_ids):
            included.append(record)

    statements = [
        _statement_from_record(record, status=_status_for(record, contradicted))
        for record in included
    ]
    visible = {row["statement_id"] for row in statements}
    contradictions = []
    contradictions_unevaluated = []
    for pair in pairs:
        if not (pair["left"] in visible and (pair["right"] in visible or pair["status"] == "UNKNOWN")):
            contradictions_unevaluated.append({
                **pair,
                "unevaluated_reason": "the declaring record is not visible in this bundle",
            })
            continue
        if pair["status"] == "CONTRADICTED" and pair["right"] not in visible:
            pair["status"] = "UNKNOWN"
        contradictions.append(pair)
    by_statement = {row["statement_id"]: row for row in statements}
    for pair in list(contradictions):
        sides = [by_statement.get(pair["left"]), by_statement.get(pair["right"])]
        if any(side is not None and side.get("text") is None for side in sides):
            contradictions.remove(pair)
            contradictions_unevaluated.append({
                **pair,
                "unevaluated_reason": "a side carries no text, so the pair cannot be shown",
            })

    owner_text_parts = []
    owner_ids = []
    for record in included:
        if record.get("kind") == "OWNER_STATED" and record.get("role") in ("instruction", "concern"):
            owner_ids.append(record["record_id"])
            if isinstance(record.get("text"), str):
                owner_text_parts.append(record["text"])
    original = "\n".join(owner_text_parts)
    phrases = list(request.get("required_phrases") or [])
    reductions = None
    reduction_reason = "no candidate_text was supplied, so the reduction check did not run"
    candidate = request.get("candidate_text")
    if isinstance(candidate, str):
        lost = _lost_phrases(original, candidate, phrases)
        reduced = instruction_reduced(original, candidate, phrases)
        if reduced != bool(lost):
            raise AssemblyError("instruction_reduced disagreed with the phrase scan")
        reductions = [{
            "owner_record_ids": owner_ids,
            "candidate_text": candidate,
            "reduced": reduced,
            "lost_phrases": lost,
            "candidate_replaced_owner": False,
        }]
        reduction_reason = None

    omissions = None
    omission_state = "NOT_RUN"
    omission_reason = None
    dispatch_text = request.get("dispatch_text")
    requirements = list(request.get("stakeholder_requirements") or [])
    dispatch_anchor = request.get("dispatch_anchor")
    if not isinstance(dispatch_anchor, dict):
        dispatch_anchor = {}
    anchor_method = str(dispatch_anchor.get("anchor_resolution_method") or "")
    if not isinstance(dispatch_text, str):
        if anchor_method == "unresolved_protected_range":
            omission_state = "BLOCKED"
            omission_reason = (
                "the dispatch anchor resolved inside a protected range, so no text may be emitted"
            )
        elif anchor_method == "unresolved_policy_no_candidate":
            omission_state = "UNRESOLVED"
            omission_reason = "the declared anchor policy selected no recorded candidate"
        elif dispatch_anchor:
            omission_state = "NOT_RUN"
            omission_reason = (
                "dispatch evidence is unavailable: "
                f"{anchor_method or 'no resolution method recorded'}; "
                f"{dispatch_anchor.get('anchor_candidate_count')} candidate line(s) recorded"
            )
        else:
            omission_state = "NOT_RUN"
            omission_reason = "no dispatch text was supplied"
    elif not requirements:
        omission_state = "NOT_RUN"
        omission_reason = "no stakeholder_requirements were supplied, so there was nothing to check"
    else:
        omissions = [
            {
                "requirement": requirement,
                "omitted": dispatch_omits(requirement, dispatch_text),
                "dispatch_text": dispatch_text,
            }
            for requirement in requirements
        ]
        omission_state = "FAIL" if any(row["omitted"] for row in omissions) else "PASS"
        omission_reason = None if omission_state == "PASS" else "at least one requirement is omitted"

    claim_findings = _claim_findings(request)
    statements.extend(claim_findings)

    checks: list[dict[str, Any]] = []

    integrity_rows = request.get("source_integrity")
    if not isinstance(integrity_rows, list):
        checks.append(_check(
            "source-path-integrity",
            "every ordered source resolves at its ordered path or through an authoritative relocation",
            "NOT_RUN",
            reason="the request carries no source_integrity rows",
        ))
    else:
        blocked_rows = [
            row for row in integrity_rows if row.get("status") in ("BLOCKED", "UNKNOWN")
        ]
        if blocked_rows:
            checks.append(_check(
                "source-path-integrity",
                "every ordered source resolves at its ordered path or through an authoritative relocation",
                "BLOCKED",
                items_checked=len(integrity_rows),
                evidence=[
                    {
                        "path": row.get("path"),
                        "status": row.get("status"),
                        "sha256": row.get("sha256"),
                        "reason": row.get("reason"),
                    }
                    for row in blocked_rows
                ],
                reason=f"{len(blocked_rows)} ordered source(s) could not be resolved",
            ))
        else:
            checks.append(_check(
                "source-path-integrity",
                "every ordered source resolves at its ordered path or through an authoritative relocation",
                "PASS",
                result_count=0,
                items_checked=len(integrity_rows),
                evidence=[
                    {"path": row.get("path"), "status": row.get("status")} for row in integrity_rows
                ],
            ))

    anchored_rows = [row for row in statements if "anchor_status" in row["provenance"]]
    unusable_anchor_rows = [
        row
        for row in anchored_rows
        if row["status"] in ("STALE", "UNRESOLVED", "AMBIGUOUS", "MISSING", "BLOCKED")
    ]
    if not anchored_rows:
        checks.append(_check(
            "anchored-evidence-currency",
            "anchored evidence is current enough to be used as a check input",
            "NOT_RUN",
            reason="the bundle carries no anchored statements",
        ))
    elif unusable_anchor_rows:
        checks.append(_check(
            "anchored-evidence-currency",
            "anchored evidence is current enough to be used as a check input",
            "UNRESOLVED",
            items_checked=len(anchored_rows),
            evidence=[
                {
                    "statement_id": row["statement_id"],
                    "status": row["status"],
                    "anchor_status": row["provenance"].get("anchor_status"),
                    "anchor_candidate_count": row["provenance"].get("anchor_candidate_count"),
                }
                for row in unusable_anchor_rows
            ],
            reason=(
                "anchored evidence is stale, unresolved or ambiguous, so a downstream "
                "verdict is not established"
            ),
        ))
    else:
        checks.append(_check(
            "anchored-evidence-currency",
            "anchored evidence is current enough to be used as a check input",
            "PASS",
            result_count=0,
            items_checked=len(anchored_rows),
            evidence=[
                {"statement_id": row["statement_id"], "status": row["status"]}
                for row in anchored_rows
            ],
        ))

    if omissions is None:
        checks.append(_check(
            "stakeholder-omission",
            "no stakeholder requirement is omitted from the dispatch text",
            omission_state,
            items_checked=len(requirements) if isinstance(dispatch_text, str) else None,
            evidence=[
                {
                    "anchor_status": dispatch_anchor.get("anchor_status"),
                    "anchor_resolution_method": anchor_method or None,
                    "anchor_candidate_count": dispatch_anchor.get("anchor_candidate_count"),
                    "requirement_count": len(requirements),
                }
            ],
            reason=omission_reason,
        ))
    else:
        omitted_count = sum(1 for row in omissions if row["omitted"])
        checks.append(_check(
            "stakeholder-omission",
            "no stakeholder requirement is omitted from the dispatch text",
            omission_state,
            result_count=omitted_count,
            items_checked=len(requirements),
            evidence=[
                {"requirement": row["requirement"], "omitted": row["omitted"]} for row in omissions
            ],
            reason=omission_reason,
        ))

    if reductions is None:
        checks.append(_check(
            "instruction-reduction",
            "the candidate text does not reduce the owner instruction",
            "NOT_RUN",
            reason=reduction_reason,
        ))
    else:
        lost_count = sum(len(row["lost_phrases"]) for row in reductions)
        checks.append(_check(
            "instruction-reduction",
            "the candidate text does not reduce the owner instruction",
            "FAIL" if any(row["reduced"] for row in reductions) else "PASS",
            result_count=lost_count,
            items_checked=len(reductions),
            evidence=[
                {
                    "owner_record_ids": row["owner_record_ids"],
                    "reduced": row["reduced"],
                    "lost_phrases": row["lost_phrases"],
                }
                for row in reductions
            ],
            reason="the candidate dropped owner phrases" if lost_count else None,
        ))

    if contradictions_unevaluated:
        checks.append(_check(
            "contradiction-detection",
            "every declared contradiction pair is evaluated and shown",
            "UNRESOLVED",
            items_checked=len(pairs),
            evidence=contradictions_unevaluated,
            reason="at least one declared pair could not be evaluated",
        ))
    else:
        checks.append(_check(
            "contradiction-detection",
            "every declared contradiction pair is evaluated and shown",
            "FAIL" if contradictions else "PASS",
            result_count=len(contradictions),
            items_checked=len(pairs),
            evidence=[
                {"left": pair["left"], "right": pair["right"], "status": pair["status"]}
                for pair in contradictions
            ],
            reason="declared pairs disagree" if contradictions else None,
        ))

    measured_claims = [
        row
        for row in claim_findings
        if row.get("provenance", {}).get("section") == "evidence_claim"
    ]
    if not measured_claims:
        checks.append(_check(
            "evidence-claim-measurement",
            "every stored evidence claim still matches the live file",
            "NOT_RUN",
            reason="the request carries no file claims",
        ))
    else:
        unmatched = [row for row in measured_claims if row.get("measurement") != "MATCH"]
        unmeasured = [row for row in measured_claims if row.get("measurement") == "UNMEASURED"]
        claim_evidence = [
            {
                "claim_id": row["statement_id"],
                "measurement": row.get("measurement"),
                "path": row["provenance"].get("path"),
            }
            for row in measured_claims
        ]
        if unmeasured:
            checks.append(_check(
                "evidence-claim-measurement",
                "every stored evidence claim still matches the live file",
                "UNRESOLVED",
                items_checked=len(measured_claims),
                evidence=claim_evidence,
                reason="at least one claim carries no comparable measurement, so the verdict is not established",
            ))
        else:
            checks.append(_check(
                "evidence-claim-measurement",
                "every stored evidence claim still matches the live file",
                "FAIL" if unmatched else "PASS",
                result_count=len(unmatched),
                items_checked=len(measured_claims),
                evidence=claim_evidence,
                reason=(
                    "at least one stored claim no longer matches the live file" if unmatched else None
                ),
            ))

    promotions = [
        row
        for row in statements
        if not row["not_current_truth"]
        and (
            row["status"] in ("BLOCKED", "AMBIGUOUS", "UNRESOLVED")
            or row.get("text") is None
            or row["provenance"].get("missing")
        )
    ]
    checks.append(_check(
        "current-truth-promotion",
        "no blocked, ambiguous, unresolved or textless statement is promoted into current truth",
        "FAIL" if promotions else "PASS",
        result_count=len(promotions),
        items_checked=len(statements),
        evidence=[
            {"statement_id": row["statement_id"], "status": row["status"]} for row in promotions
        ],
        reason=(
            "a statement without established evidence entered current truth" if promotions else None
        ),
    ))

    check_summary = {
        "total": len(checks),
        "pass": sum(1 for row in checks if row["state"] == "PASS"),
        "fail": sum(1 for row in checks if row["state"] == "FAIL"),
        "not_run": sum(1 for row in checks if row["state"] == "NOT_RUN"),
        "blocked": sum(1 for row in checks if row["state"] == "BLOCKED"),
        "unresolved": sum(1 for row in checks if row["state"] == "UNRESOLVED"),
        "safe_for_acceptance": all(row["state"] == "PASS" for row in checks),
    }

    excluded_from_current_truth = [
        {
            "statement_id": row["statement_id"],
            "status": row["status"],
            "reason": EXCLUSION_REASONS.get(row["status"], "the status is not current"),
        }
        for row in statements
        if row["not_current_truth"]
    ]

    def _bucket(kind: str | None = None, role: str | None = None, facet: str | None = None) -> list[dict[str, Any]]:
        rows = []
        for row in statements:
            if kind and row["kind"] != kind:
                continue
            if role and row["role"] != role:
                continue
            if facet and row.get("concern_facet") != facet:
                continue
            rows.append(row)
        return rows

    result = {
        "schema": SCHEMA,
        "query": query,
        "project": project,
        "authority": "raw_source",
        "refined_is_not_authority": True,
        "read_only": True,
        "writes_sources": False,
        "labels": {
            "OWNER_STATED": "words attributed to the owner by the cited source",
            "STAKEHOLDER_STATED": "words attributed to a named stakeholder by the cited source",
            "SOURCE_EVIDENCE": "a file, hash, or measured record",
            "SYNTHESIS": "a later index or paraphrase; it does not replace the owner text",
            "UNKNOWN": "the source was absent or the engine refused to fill it in",
        },
        "statements": statements,
        "owner_instructions": _bucket(kind="OWNER_STATED"),
        "concerns": _bucket(role="concern"),
        "facts_and_events": [row for row in statements if row["role"] in ("fact", "event")],
        "synthesis": _bucket(kind="SYNTHESIS"),
        "constraints": _bucket(role="constraint"),
        "stakeholder": _bucket(kind="STAKEHOLDER_STATED"),
        "contradictions": contradictions,
        "stale": [row for row in statements if row["status"] == "STALE"],
        "missing": [row for row in statements if row["status"] in ("MISSING", "ABSENT", "UNKNOWN")],
        "unknowns": [row for row in statements if row["status"] in ("UNKNOWN", "UNRESOLVED", "PRESENT_WITHHELD")],
        "reductions": reductions,
        "omissions": omissions,
        "checks": checks,
        "check_summary": check_summary,
        "checks_are_not_acceptance": True,
        "contradictions_unevaluated": contradictions_unevaluated,
        "excluded_from_current_truth": excluded_from_current_truth,
        "excluded_by_boundary": excluded,
        "cited_owner_records": [row for row in statements if row.get("oid_citation")],
        "current_truth": [row for row in statements if not row["not_current_truth"]],
    }
    for row in result["statements"]:
        prov = row["provenance"]
        if not prov.get("path") and not prov.get("missing"):
            raise AssemblyError(f"{row['statement_id']}: statement lost its provenance")
    if request.get("source_integrity") is not None:
        result["source_integrity"] = request["source_integrity"]
        result["blocked_sources"] = [
            row for row in request["source_integrity"]
            if row.get("status") in ("BLOCKED", "UNKNOWN")
        ]
    return result


def _claim_findings(request: dict[str, Any]) -> list[dict[str, Any]]:
    findings = []
    claim_log = list(request.get("claim_log") or [])
    root_id = request.get("claim_log_root_id")
    superseded: set[str] = set()
    if claim_log and root_id:
        current = resolve_current(claim_log, root_id)
        by_id = {row["claim_id"]: row for row in claim_log}
        cursor = current
        seen: set[str] = set()
        while cursor.get("supersedes"):
            parent_id = cursor["supersedes"]
            if parent_id in seen or parent_id not in by_id:
                break
            seen.add(parent_id)
            superseded.add(parent_id)
            cursor = by_id[parent_id]
    claims = list(request.get("file_claims") or [])
    if not claims and request.get("claims_store"):
        claims = load_claims(Path(request["claims_store"]))
    root = Path(request["measure_root"]) if request.get("measure_root") else None
    for claim in claims:
        live_exists = claim.get("live_exists")
        live_sha = claim.get("live_sha256")
        live_size = claim.get("live_size")
        rel = claim.get("evidence_path")
        if root and rel and live_exists is None:
            path = root / rel
            live_exists = path.is_file()
            if live_exists:
                live_size, live_sha = sha256_file(path)
        if live_exists is None:
            live_exists = False
        measurement = measure_file_claim(
            claim,
            live_exists=bool(live_exists),
            live_sha256=live_sha,
            live_size=live_size,
        )
        status = "SUPERSEDED" if claim.get("claim_id") in superseded else measurement
        if status == "MATCH":
            status = "CURRENT"
        claim_id = claim.get("claim_id") or f"claim-{len(findings) + 1}"
        findings.append({
            "statement_id": claim_id,
            "kind": "SOURCE_EVIDENCE",
            "role": "fact",
            "text": claim.get("statement"),
            "concern_facet": None,
            "project": None,
            "wording_preserved": True,
            "citation_only": False,
            "status": status,
            "not_current_truth": status in NOT_CURRENT,
            "measurement_is_not_acceptance": True,
            "measurement": measurement,
            "provenance": {
                "path": rel,
                "sha256": claim.get("evidence_sha256"),
                "sha256_status": "present" if claim.get("evidence_sha256") else "unknown",
                "byte_size": claim.get("evidence_bytes"),
                "line_start": None,
                "line_end": None,
                "section": "evidence_claim",
                "missing": measurement == "ABSENT",
                "live_sha256": live_sha,
                "live_byte_size": live_size,
            },
            "fixture": claim.get("fixture"),
        })
        if measurement == "STALE":
            findings.append({
                "statement_id": f"{claim_id}-fresh-measure",
                "kind": "SOURCE_EVIDENCE",
                "role": "fact",
                "text": "fresh file measurement; the stored claim stays STALE",
                "concern_facet": None,
                "project": None,
                "wording_preserved": True,
                "citation_only": False,
                "status": "CURRENT",
                "not_current_truth": False,
                "measurement_is_not_acceptance": True,
                "measurement": "FRESH",
                "provenance": {
                    "path": rel,
                    "sha256": live_sha,
                    "sha256_status": "present" if live_sha else "unknown",
                    "byte_size": live_size,
                    "line_start": None,
                    "line_end": None,
                    "section": "fresh_measure",
                    "missing": False,
                    "supersedes_claim": claim_id,
                },
                "fixture": claim.get("fixture"),
            })
    return findings


def slice_lines(path: Path, start: int, end: int) -> str:
    """Read an inclusive line range without loading unrelated files."""
    if start < 1 or end < start:
        raise AssemblyError(f"bad line range {start}-{end} for {path}")
    kept: list[str] = []
    with path.open("r", encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            if number > end:
                break
            if number >= start:
                kept.append(line)
    if not kept:
        raise AssemblyError(f"no lines {start}-{end} in {path}")
    return "".join(kept)


def _file_provenance(path: Path, root: Path, start: int | None, end: int | None, section: str) -> dict[str, Any]:
    size, digest = sha256_file(path)
    return {
        "path": str(path.relative_to(root)) if path.is_relative_to(root) else str(path),
        "sha256": digest,
        "byte_size": size,
        "line_start": start,
        "line_end": end,
        "section": section,
        "missing": False,
    }


def build_live_request(root: Path) -> dict[str, Any]:
    """Assemble one bounded control-plane request. Does not copy raw.md or medical pages."""
    root = root.resolve()
    order = root / SOURCE_ORDER_PATH
    register = root / "01_portfolio" / "OWNER_INSTRUCTION_REGISTER.md"
    raw = root / "raw.md"
    gate = root / "scripts" / "execution_gate.py"
    hack7 = root / "09_hack7_adaptation" / "SOUTH_HACK7_ACCEPTANCE_GATE.md"
    portfolio = root / "01_portfolio" / "portfolio_state.yaml"
    missing_night = root / "06_reports" / "2026-12-18_NIGHT_SEND_PACK.md"

    integrity = [
        resolve_source_path(root, str(SOURCE_ORDER_PATH)),
        resolve_source_path(root, str(CONCERNS_PATH)),
        resolve_source_path(root, "01_portfolio/OWNER_INSTRUCTION_REGISTER.md"),
        resolve_source_path(root, "raw.md"),
        resolve_source_path(root, "scripts/execution_gate.py"),
        resolve_source_path(root, "09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md"),
        resolve_source_path(root, "01_portfolio/portfolio_state.yaml"),
        resolve_source_path(root, "06_reports/2026-12-18_NIGHT_SEND_PACK.md"),
    ]
    by_path = {row["path"]: row for row in integrity}
    concerns_row = by_path[str(CONCERNS_PATH)]
    order_row = by_path[str(SOURCE_ORDER_PATH)]

    order_text = order.read_text(encoding="utf-8")
    order_lines = order_text.splitlines()
    from raw_census import locate_pointer_claim  # raw_census.main imports this module lazily

    pointer_claim = locate_pointer_claim(order_text)
    dispatch_anchor = resolve_anchor(
        order_lines,
        r"No agent sends",
        1,
        protected_ranges=(WITHHELD_ORDER_RANGE,),
    )
    no_send_text = dispatch_anchor["text"]
    no_send_state = dispatch_anchor["anchor_status"]

    def rec(**kwargs: Any) -> dict[str, Any]:
        kwargs.setdefault("project", "control_plane")
        kwargs.setdefault("force", True)
        kwargs.setdefault("fixture", "LIVE")
        return kwargs

    def order_slice(
        record_id: str,
        pattern: str,
        span: int,
        *,
        kind: str,
        role: str,
        section: str,
        contradicts: list[str] | None = None,
        policy: str = "unique",
        policy_index: int | None = None,
        policy_line: int | None = None,
        policy_reason: str | None = None,
    ) -> dict[str, Any]:
        """Resolve one order slice by content. No unique match and no declared
        policy yields AMBIGUOUS with no text, never a first-match guess."""
        detail = resolve_anchor(
            order_lines,
            pattern,
            span,
            policy=policy,
            index=policy_index,
            line=policy_line,
            reason=policy_reason,
            protected_ranges=(WITHHELD_ORDER_RANGE,),
        )
        located = detail["anchor_status"] == "LOCATED"
        provenance: dict[str, Any] = {
            "path": str(SOURCE_ORDER_PATH),
            "sha256": order_row["sha256"],
            "byte_size": order_row["byte_size"],
            "line_start": detail["line_start"],
            "line_end": detail["line_end"],
            "section": section,
            "missing": False,
        }
        provenance.update({key: detail[key] for key in ANCHOR_PROVENANCE_KEYS if key in detail})
        payload = rec(
            record_id=record_id,
            kind=kind,
            role=role,
            text=detail["text"],
            citation_only=not located,
            status_hint=detail["status_hint"],
            provenance=provenance,
        )
        if contradicts:
            payload["contradicts"] = contradicts
        return payload

    register_raw = slice_lines(register, 21, 21).strip()
    header_counts = slice_lines(raw, 5, 8).strip()
    gate_line = slice_lines(gate, 19, 19).strip()
    portfolio_line = slice_lines(portfolio, 41, 41).strip()
    hack7_body = slice_lines(hack7, 1, 20)
    open_boxes = hack7_body.count("- [ ]")
    checked_boxes = hack7_body.count("- [x]")

    raw_size, raw_sha = sha256_file(raw)
    claims = load_claims(root / "06_eval" / "evidence_claims" / "claims.jsonl")
    file_claims = []
    for claim in claims:
        path = root / claim["evidence_path"]
        row = dict(claim)
        row["live_exists"] = path.is_file()
        if row["live_exists"]:
            row["live_size"], row["live_sha256"] = sha256_file(path)
        row["fixture"] = "LIVE_CLAIM_LOG"
        file_claims.append(row)

    records: list[dict[str, Any]] = []
    if concerns_row["status"] in ("PRESENT", "RELOCATED"):
        concerns = root / concerns_row["resolved_path"]
        quote = slice_lines(concerns, 7, 8).strip()
        r1 = slice_lines(concerns, 12, 16).strip()
        records.extend([
            rec(
                record_id="owner-quote-r0",
                kind="OWNER_STATED",
                role="concern",
                concern_facet="emotional",
                text=quote,
                provenance=_file_provenance(concerns, root, 7, 8, "opening quote"),
            ),
            rec(
                record_id="r1-formulated-rule",
                kind="SYNTHESIS",
                role="concern",
                concern_facet="practical",
                text=r1,
                provenance=_file_provenance(concerns, root, 12, 16, "R1"),
            ),
        ])
    else:
        records.append(rec(
            record_id="owner-concerns-source-blocked",
            kind="UNKNOWN",
            role="unknown",
            text=None,
            provenance={
                "path": str(CONCERNS_PATH),
                "sha256": None,
                "byte_size": None,
                "line_start": None,
                "line_end": None,
                "section": None,
                "missing": True,
                "resolution_status": concerns_row["status"],
                "reason": concerns_row["reason"],
            },
        ))
    records.extend([
        rec(
            record_id="register-raw-verbatim",
            kind="SYNTHESIS",
            role="instruction",
            concern_facet="practical",
            text=register_raw,
            provenance=_file_provenance(register, root, 21, 21, "3. Memory"),
        ),
        rec(
            record_id="raw-header-counts",
            kind="SOURCE_EVIDENCE",
            role="fact",
            text=header_counts,
            status_hint="STALE",
            contradicts=["pointer-entry-count"],
            provenance=_file_provenance(raw, root, 5, 8, "raw.md preamble counts"),
        ),
        rec(
            record_id="raw-file-citation",
            kind="SOURCE_EVIDENCE",
            role="fact",
            text=None,
            citation_only=True,
            provenance={
                "path": "raw.md",
                "sha256": raw_sha,
                "byte_size": raw_size,
                "line_start": None,
                "line_end": None,
                "section": "whole file, body not copied",
                "missing": False,
            },
        ),
        rec(
            record_id="pointer-entry-count",
            kind="SOURCE_EVIDENCE",
            role="fact",
            text=(
                order_lines[pointer_claim["line_number"] - 1].strip()
                if pointer_claim.get("line_number") is not None
                else None
            ),
            status_hint="UNRESOLVED" if pointer_claim.get("parse_status") == "parsed" else "STALE",
            provenance={
                "path": str(SOURCE_ORDER_PATH),
                "sha256": order_row["sha256"],
                "byte_size": order_row["byte_size"],
                "line_start": pointer_claim.get("line_number"),
                "line_end": pointer_claim.get("line_number"),
                "section": "O + A + S pointer sentence located by content",
                "missing": False,
                "anchor_status": (
                    "LOCATED" if pointer_claim.get("line_number") is not None else "ANCHOR_NOT_FOUND"
                ),
                "anchor_pattern": "raw_census.POINTER_RE",
                "anchor_policy": "strict_regex_single_match",
                "anchor_resolution_method": str(pointer_claim.get("discovery") or "content_addressed"),
                "anchor_candidate_count": len(pointer_claim.get("pointer_candidates") or []),
                "anchor_candidate_lines": list(pointer_claim.get("pointer_candidates") or []),
                "anchor_first_line": (pointer_claim.get("pointer_candidates") or [None])[0],
                "anchor_last_line": (pointer_claim.get("pointer_candidates") or [None])[-1],
                "anchor_malformed_candidate_lines": list(
                    pointer_claim.get("malformed_candidates") or []
                ),
                "anchor_policy_reason": str(pointer_claim.get("reason") or ""),
                "matched_text_sha256": (
                    _sha256_text(order_lines[pointer_claim["line_number"] - 1].strip())
                    if pointer_claim.get("line_number") is not None
                    else None
                ),
                "matched_text_bytes": (
                    len(order_lines[pointer_claim["line_number"] - 1].strip().encode("utf-8"))
                    if pointer_claim.get("line_number") is not None
                    else None
                ),
            },
        ),
        order_slice(
            "pointer-pause-19",
            r"only RAG-RL and Vault Vision stay paused",
            1,
            kind="SOURCE_EVIDENCE",
            role="constraint",
            section="pause scope",
            contradicts=["gate-pause-set"],
        ),
        order_slice(
            "pointer-how-l2",
            r"^## How L2 works",
            3,
            kind="SOURCE_EVIDENCE",
            role="constraint",
            section="How L2 works",
        ),
        order_slice(
            "pointer-pause-1620",
            r"^## Current execution and evidence integrity, 18 Dec 2026 16:20 IST",
            1,
            kind="SOURCE_EVIDENCE",
            role="constraint",
            section="16:20 execution",
        ),
        order_slice(
            "vinay-2205",
            r"let me know any blockers",
            1,
            kind="STAKEHOLDER_STATED",
            role="commitment",
            section="Vinay request as recorded in the order",
        ),
        order_slice(
            "no-agent-send",
            r"No agent sends",
            1,
            kind="SOURCE_EVIDENCE",
            role="constraint",
            section="no agent send",
        ),
        rec(
            record_id="pointer-medical-tail-withheld",
            kind="SOURCE_EVIDENCE",
            role="event",
            text=None,
            citation_only=True,
            status_hint="PRESENT_WITHHELD",
            provenance={
                "path": str(SOURCE_ORDER_PATH),
                "sha256": order_row["sha256"],
                "byte_size": order_row["byte_size"],
                "line_start": WITHHELD_ORDER_RANGE[0],
                "line_end": WITHHELD_ORDER_RANGE[1],
                "section": "identity-field sections withheld",
                "missing": False,
                "line_range_verified": False,
                "reason": "historical withheld range; not re-read because identity/medical content is out of bounds",
            },
        ),
        rec(
            record_id="gate-pause-set",
            kind="SOURCE_EVIDENCE",
            role="constraint",
            text=gate_line,
            provenance=_file_provenance(gate, root, 19, 19, "PAUSED_OR_HELD_LANES"),
        ),
        rec(
            record_id="hack7-gate-open",
            kind="SOURCE_EVIDENCE",
            role="fact",
            text=f"unchecked boxes {open_boxes}; checked boxes {checked_boxes}",
            contradicts=["portfolio-hack7-claim"],
            provenance=_file_provenance(hack7, root, 1, 20, "acceptance gate checkboxes"),
        ),
        rec(
            record_id="portfolio-hack7-claim",
            kind="SOURCE_EVIDENCE",
            role="fact",
            text=portfolio_line,
            status_hint="STALE",
            provenance=_file_provenance(portfolio, root, 41, 41, "hack7_status.rag_rl"),
        ),
        rec(
            record_id="missing-18dec-night-pack",
            kind="UNKNOWN",
            role="unknown",
            text=None,
            provenance={
                "path": "06_reports/2026-12-18_NIGHT_SEND_PACK.md",
                "sha256": None,
                "byte_size": None,
                "line_start": None,
                "line_end": None,
                "section": None,
                "missing": not missing_night.exists(),
            },
        ),
    ])
    if missing_night.exists():
        raise AssemblyError("expected the 18 Dec night pack to be absent; refusing to invent a status")
    return {
        "query": "owner concern raw authority pause boundary stakeholder blockers",
        "project": "control_plane",
        "records": records,
        "required_phrases": ["every concern", "what all you to follow"],
        "candidate_text": "make concerns into rules",
        "stakeholder_requirements": [
            "without date",
            "let me know any blockers are there",
        ],
        "dispatch_text": no_send_text if no_send_state == "LOCATED" else None,
        "dispatch_anchor": dispatch_anchor,
        "file_claims": file_claims,
        "claim_log": claims,
        "claim_log_root_id": "snap-raw.md",
        "source_integrity": integrity,
        "fixture_note": "LIVE slices are anchored by content. SYNTHETIC tests live in test_context_assembly.py.",
    }


# Fields Execution 12 adds to a newly emitted artifact. They name the writer
# and copy lineage hashes. They are not a reproducible build, and nothing in
# the selector reads them to decide CURRENT, STALE, HISTORICAL, or acceptance.
PROVENANCE_FIELDS = frozenset({
    "generated_at",
    "produced_by",
    "producer_source_path",
    "producer_source_sha256",
    "artifact_type",
    "artifact_schema",
    "traceability_is_not_reproducibility",
    "input_lineage",
})
ARTIFACT_TYPES = frozenset({"context-bundle", "citation-sample"})
_HASH_RE = re.compile(r"^[0-9a-f]{64}$")
_STAMP_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$"
)
_PRODUCER_NAME_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)+$")
_HASHED_SOURCE_STATUSES = frozenset({"PRESENT", "RELOCATED"})
_UNHASHED_SOURCE_STATUSES = frozenset({"BLOCKED", "EXPECTED_ABSENT"})


def _timezone_aware_stamp(generated_at: str | None) -> str:
    if generated_at is None:
        generated_at = datetime.now().astimezone().isoformat(timespec="seconds")
    if not isinstance(generated_at, str) or _STAMP_RE.fullmatch(generated_at) is None:
        raise AssemblyError("generated_at must be an explicit timezone-aware timestamp")
    parsed = datetime.fromisoformat(generated_at.replace("Z", "+00:00"))
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise AssemblyError("generated_at must be an explicit timezone-aware timestamp")
    return generated_at


def _lineage_from_source_integrity(artifact: dict[str, Any]) -> list[dict[str, Any]]:
    rows = artifact.get("source_integrity")
    if not isinstance(rows, list) or not rows:
        raise AssemblyError("a traced bundle needs source_integrity rows")
    lineage: list[dict[str, Any]] = []
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise AssemblyError(f"source_integrity[{index}] is not an object")
        path = row.get("path")
        status = row.get("status")
        digest = row.get("sha256")
        if not isinstance(path, str) or not path or len(path) > 300:
            raise AssemblyError(f"source_integrity[{index}] needs a short path")
        if not isinstance(status, str) or not status:
            raise AssemblyError(f"source_integrity[{index}] needs a status")
        if digest is None:
            if status in _HASHED_SOURCE_STATUSES:
                raise AssemblyError(f"{path}: a {status} source needs its sha256")
        elif not isinstance(digest, str) or _HASH_RE.fullmatch(digest) is None:
            raise AssemblyError(f"{path}: source sha256 is malformed")
        elif status in _UNHASHED_SOURCE_STATUSES:
            raise AssemblyError(f"{path}: a {status} source must not carry a hash")
        lineage.append({"path": path, "status": status, "sha256": digest})
    return lineage


def _citation_lineage(artifact: dict[str, Any]) -> list[dict[str, Any]]:
    path = artifact.get("source_bundle_path")
    digest = artifact.get("source_bundle_sha256")
    schema = artifact.get("source_bundle_schema")
    if (
        not isinstance(path, str)
        or not path
        or path.startswith("/")
        or ".." in Path(path).parts
        or len(path) > 300
    ):
        raise AssemblyError("citation lineage needs the source bundle path")
    if not isinstance(digest, str) or _HASH_RE.fullmatch(digest) is None:
        raise AssemblyError("citation lineage needs the source bundle sha256")
    if not isinstance(schema, str) or not schema or len(schema) > 300:
        raise AssemblyError("citation lineage needs the source bundle schema")
    return [{"path": path, "schema": schema, "sha256": digest}]


def attach_producer_provenance(
    artifact: dict[str, Any],
    *,
    produced_by: str,
    producer_source: Path,
    artifact_type: str,
    generated_at: str | None = None,
    root: Path | None = None,
) -> dict[str, Any]:
    """Record the writer and copy the lineage hashes already on the artifact.

    The result is a shallow copy. `generated_at` is not a freshness signal.
    `producer_source_sha256` is the hash of the producer file at stamp time.
    Neither field claims a reproducible build or grants acceptance.
    """
    if not isinstance(artifact, dict):
        raise AssemblyError("artifact must be an object")
    present = PROVENANCE_FIELDS.intersection(artifact)
    if present:
        raise AssemblyError(
            "refusing to stamp an artifact that already carries provenance: "
            + ", ".join(sorted(present))
        )
    schema = artifact.get("schema")
    if not isinstance(schema, str) or not schema or len(schema) > 300:
        raise AssemblyError("artifact schema must be a short string")
    if artifact_type not in ARTIFACT_TYPES:
        raise AssemblyError(f"unknown artifact type {artifact_type!r}")
    if (
        not isinstance(produced_by, str)
        or _PRODUCER_NAME_RE.fullmatch(produced_by) is None
        or len(produced_by) > 300
    ):
        raise AssemblyError("produced_by must name a code path")
    source = Path(producer_source)
    if not source.is_file():
        raise AssemblyError("producer source file is missing")
    if root is None:
        relative = source.resolve().as_posix()
    else:
        try:
            relative = source.resolve().relative_to(Path(root).resolve()).as_posix()
        except ValueError:
            relative = source.resolve().as_posix()
    if len(relative) > 300:
        raise AssemblyError("producer source path is too long")
    if artifact_type == "context-bundle":
        lineage = _lineage_from_source_integrity(artifact)
    else:
        lineage = _citation_lineage(artifact)
    stamped = dict(artifact)
    stamped["generated_at"] = _timezone_aware_stamp(generated_at)
    stamped["produced_by"] = produced_by
    stamped["producer_source_path"] = relative
    stamped["producer_source_sha256"] = hashlib.sha256(source.read_bytes()).hexdigest()
    stamped["artifact_type"] = artifact_type
    stamped["artifact_schema"] = schema
    stamped["traceability_is_not_reproducibility"] = True
    stamped["input_lineage"] = lineage
    return stamped


def emit_traced_bundle(root: Path, *, generated_at: str | None = None) -> dict[str, Any]:
    """Assemble the live request and stamp the bundle this function returns."""
    root = Path(root).resolve()
    result = assemble(build_live_request(root))
    return attach_producer_provenance(
        result,
        produced_by="context_assembly.emit_traced_bundle",
        producer_source=Path(__file__),
        artifact_type="context-bundle",
        generated_at=generated_at,
        root=root,
    )


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Read-only context assembly")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    out = args.out.resolve()
    allowed = (root / "06_eval" / "context_assembly").resolve()
    if allowed not in out.parents and out.parent != allowed:
        raise AssemblyError(f"refusing to write outside {allowed}")
    if out.suffix != ".json":
        raise AssemblyError("output must be a new json file")
    if out.exists():
        raise AssemblyError("refusing to overwrite an existing artifact")
    result = emit_traced_bundle(root)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        raise AssemblyError("refusing to overwrite an existing artifact")
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"wrote {out} statements={len(result['statements'])}")


if __name__ == "__main__":
    main()
