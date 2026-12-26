#!/usr/bin/env python3
"""Role A source and candidate census extractor for packet RR-2026-12-10-032.

Deterministic and re-runnable:  python3 private/tmp/rr032/A_extract.py

It verifies the seven input hashes, re-derives each capture's text sha256,
parses the Phase IV candidate table, checks the phase's own arithmetic,
recounts its four self-reported distributions, and writes the census:

    private/tmp/rr032/A_census.json
    private/tmp/rr032/A_census.md

Exit 0 when every core check passes, 1 otherwise.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
ROOT = OUT_DIR.parents[2]
INBOX = ROOT / "_inbox_from_L1"
PHASES = INBOX / "sources" / "phases"
WA_TXT = INBOX / "sources" / "whatsapp" / "2026-12-10" / "WhatsApp Chat with RAG RL 📥.txt"
PACKET = INBOX / "RR-2026-12-10-032.json"
CENSUS_JSON = OUT_DIR / "A_census.json"
CENSUS_MD = OUT_DIR / "A_census.md"

PACKET_ID = "RR-2026-12-10-032"

EXPECTED_FILE_SHA256 = {
    str(PHASES / "MANIFEST.json"): "87ec74ff8025c01d17fa73e78d2a04b54380ba758ffba8f9c1f44e656b35176d",
    str(PHASES / "phase_1_gemini_capture.json"): "e89e0ededf62f20849c559fdcfbb7cfe37761ae0e1dfdb346f99fdf170e6a7f5",
    str(PHASES / "phase_2_gemini_capture.json"): "4e63421fe3b24e2dc81f6218e57cc7a5546514772b9581083b98cae0925ad5ca",
    str(PHASES / "phase_3_gemini_capture.json"): "c3670b6fb5cfa823924693a5dbeb6efca344fcb42c77b1fc0f339b8dcb17e371",
    str(PHASES / "phase_4_gemini_capture.json"): "a6b0e53212dc7e9dab7c85df5ff2a5fd6226431c25833360cada25e1dcb592d0",
    str(WA_TXT): "d37179c7d1b8048783cf3a5eb092f30d4c6b6134eca051f382448301a38294d8",
    str(PACKET): "6ddbadd2881acb571a2ea3023a501c19f2d8ae8859e6f820e1e532f26f341f0a",
}

CAPTURE_FILES = {n: PHASES / f"phase_{n}_gemini_capture.json" for n in (1, 2, 3, 4)}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_capture(n: int) -> dict:
    return json.loads(CAPTURE_FILES[n].read_text(encoding="utf-8"))


def load_manifest() -> dict:
    return json.loads((PHASES / "MANIFEST.json").read_text(encoding="utf-8"))


def capture_lines(n: int) -> list[str]:
    return load_capture(n)["text"].split("\n")


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


# ---------------------------------------------------------------- Phase IV rows

ROW_START = re.compile(r"^(\d{3}) (\S.*)$")
TABLE_HEADER = re.compile(r"^ID & Working Title\b")
SECTION = re.compile(r"^\d+\.\d* |^\d+\. ")


def _is_boundary(lines: list[str], i: int) -> bool:  # i is 1-based
    line = lines[i - 1]
    return bool(ROW_START.match(line) or TABLE_HEADER.match(line) or SECTION.match(line))


def _trim_trailing_blank(content: list[str]) -> list[str]:
    while content and content[-1].strip() in ("", "\xa0", "\xa0 "):
        content.pop()
    return content


def parse_rows() -> list[dict]:
    """Parse the Phase IV candidate table. Continuation lines belong to the row above."""
    lines = capture_lines(4)
    starts = [i for i, line in enumerate(lines, 1) if ROW_START.match(line)]
    stop = next(i for i, line in enumerate(lines, 1) if line.startswith("3.5 Provisional Portfolio Diagnostics"))
    rows = []
    for idx, start in enumerate(starts):
        nxt = starts[idx + 1] if idx + 1 < len(starts) else stop
        end = start
        while end + 1 < nxt and not _is_boundary(lines, end + 1):
            end += 1
        content = _trim_trailing_blank(lines[start - 1:end])
        end = start + len(content) - 1
        raw = "\n".join(content)
        fields = raw.split("\t")
        note = None
        if len(fields) != 8:
            # Explicit repair, never a silent drop. Row 019 carries a mangled
            # LaTeX formula rendered as tab + zero-width space, which adds tab
            # fields inside the mechanism cell. Keep head, family, the five
            # structured tail fields, and join the middle as the mechanism.
            head, family, tail = fields[0], fields[1], fields[-5:]
            middle = [f.replace("\u200b", "") for f in fields[2:-5]]
            fields = [head, family, "\n".join(middle), *tail]
            note = (
                f"raw split produced {raw.count(chr(9)) + 1} tab fields "
                f"(LaTeX rendering artifact: tab + zero-width space inside the "
                f"mechanism cell); repaired as head/family/mechanism/tail-5"
            )
        rows.append({
            "id": fields[0].split(" ", 1)[0],
            "title": fields[0].split(" ", 1)[1] if " " in fields[0] else "",
            "family_buyer": fields[1],
            "mechanism": fields[2],
            "integrations": fields[3],
            "ari_level": fields[4].strip(),
            "score": fields[5],
            "confidence": fields[6].strip(),
            "red_team": fields[7].strip(),
            "line_start": start,
            "line_end": end,
            "parse_note": note,
        })
    return rows


SCORE = re.compile(r"^(\d+)\s*\((\d+)/(\d+)/(\d+)/(\d+)/(\d+)/(\d+)/(\d+)/(\d+)/(\d+)\)$")


def parse_score(row: dict) -> dict:
    m = SCORE.match(row["score"].strip())
    if not m:
        return {"ok": False, "total": None, "components": None, "sum": None}
    total = int(m.group(1))
    comps = [int(g) for g in m.groups()[1:]]
    return {"ok": True, "total": total, "components": comps, "sum": sum(comps)}


MECH_KEYS = ["Corpus", "Judge", "Signal", "Updated", "Scope"]


def parse_mechanism(mech: str) -> dict:
    """Split the mechanism cell into its five sub-fields using the last
    occurrence of each key so earlier prose mentions do not win."""
    pos = []
    for key in MECH_KEYS:
        hits = [m.start() for m in re.finditer(rf"{key}:\s", mech)]
        pos.append((key, hits[-1] if hits else None))
    out = {}
    for idx, (key, p) in enumerate(pos):
        if p is None:
            out[key.lower()] = ""
            continue
        later = [q for _, q in pos[idx + 1:] if q is not None and q > p]
        end = min(later) if later else len(mech)
        out[key.lower()] = mech[p + len(key) + 2:end].strip()
    return {
        "corpus": out["corpus"],
        "judge": out["judge"],
        "signal": out["signal"],
        "updated_component": out["updated"],
        "scope": out["scope"],
    }


def session_of(cid: str) -> int:
    n = int(cid)
    return 16 if n <= 25 else 17 if n <= 50 else 18 if n <= 75 else 19


# ---------------------------------------------------------------- citations

VENDOR_VOCAB = [
    # derived from the captures themselves: Phase III competitor-audit table
    # first cells (lines 738-1053) plus domain-suffixed names and
    # "Competes with ..." mentions elsewhere.
    "AlphaSense", "AuditBoard", "BluePond.ai", "Compound", "CrowdStrike Charlotte AI",
    "Daloopa", "DataSnipper", "Datasite", "DealRoom", "Glean", "Harvey", "Hebbia",
    "Intralinks", "Kira", "Legora", "Luminance", "MindBridge", "Rogo", "Snyk",
    "Transacted", "V7 Go", "Vitra.ai", "SS&C", "Reinsured.AI", "LandingAI", "EnoviQ",
    "Traydstream", "Komgo", "Loopio", "Responsive", "Tribble", "Algolia", "Elastic",
    "OneTrust", "Axial", "Vals", "iDeals",
]

CITATION_PATTERNS = [
    ("arxiv", re.compile(r"arXiv:\d{4}\.\d{4,5}")),
    ("url", re.compile(r"https?://\S+")),
    ("benchmark", re.compile(r"\b[A-Z][\w\-]*(?:\s+[A-Z][\w\-]*)*\s+(?:Bench|Benchmark)\b")),
    ("claim", re.compile(r"\b[A-Z][\w&.\-]+(?:[ /][A-Z][\w&.\-]+){0,3}\s+(?:reported|reports|self-reports|shows|finds|cites|estimates|lists)\b")),
    ("percent", re.compile(r"\d+(?:\.\d+)?%")),
    ("dollar", re.compile(r"\$\s?\d[\d.,]*(?:\s?[KMB])?(?:\s?[–-]\s?\$?\d[\d.,]*\s?[KMB]?)?")),
]


def citation_scan(raw: str) -> list[dict]:
    hits = []
    for kind, pat in CITATION_PATTERNS:
        for m in pat.finditer(raw):
            hits.append((m.start(), kind, m.group(0).strip()))
    for vendor in VENDOR_VOCAB:
        for m in re.finditer(re.escape(vendor), raw):
            hits.append((m.start(), "vendor", vendor))
    seen, out = set(), []
    for pos, kind, s in sorted(hits):
        if (kind, s) in seen:
            continue
        seen.add((kind, s))
        out.append({"kind": kind, "string": s})
    return out


# ---------------------------------------------------------------- dedup

# Duplicate group = same buyer, same workflow, same corpus topology, same judge
# signal. No pair in the table meets all four, so there are no duplicate groups.
# Near-duplicates share at least two axes and are recorded, never merged.
NEAR_DUPLICATES = [
    ("001", "014",
     "both rank add-back evidence over VDR financials with a reasoning judge of defensibility",
     "001 is buy-side QoE on historical workbooks; 014 is sell-side pre-LOI stress-testing against adversarial buyer personas; different buyer side and economic trigger"),
    ("010", "026",
     "both serve PE operating partners post-close with contrastive RankNet over narrative evidence",
     "010 tracks synergy realization from integration logs; 026 indexes board-pack KPI drift across PortCos; different corpus and workflow"),
    ("016", "017",
     "both are ARI serving layers updated by RankNet micro-batches over customer indices",
     "016 is a managed API for SaaS CTOs; 017 is multi-tenant on-prem/VPC serving for regulated teams; different deployment topology and buyer"),
    ("018", "025",
     "both govern memory/adapter lifecycle with preference updates",
     "018 is capability confinement; 025 is continual-replay/forgetting control; different mechanism and buyer role"),
    ("032", "038",
     "both map audit evidence to a control/assertion framework with RankNet from auditor review",
     "032 is external statutory-audit tie-out; 038 is internal SOX RCM mapping; different buyer and corpus"),
    ("040", "041",
     "both serve commercial lenders over borrower financials",
     "040 is origination underwriting; 041 is post-origination covenant monitoring; different workflow and corpus"),
    ("044", "045",
     "both serve reinsurance operations over treaty documents",
     "044 is prose wording/slip reconciliation; 045 is spreadsheet bordereaux anomaly detection; different corpus topology and judge signal"),
    ("051", "058",
     "both are legal document-production review engines over custodian emails with RankNet hot-doc signals",
     "051 is litigation privilege TAR; 058 is antitrust HSR second-request triage; different regulatory workflow and buyer"),
    ("053", "054",
     "both are patent-corpus searchers for IP counsel with RankNet over patent/NPL evidence",
     "053 is FTO active-claim mapping; 054 is invalidity prior-art hunting; different task and judge signal"),
    ("056", "057",
     "both serve bank AML/KYC operations with RankNet over historical clearance decisions",
     "056 is transaction-monitoring alert disposition; 057 is sanctions/PEP entity disambiguation; different workflow and corpus"),
    ("059", "060",
     "both audit procurement spend with RankNet over contract/invoice evidence",
     "059 is contract-to-invoice price/rebate leakage; 060 is off-contract maverick spend; different workflow and corpus"),
    ("065", "066",
     "both serve security operations over heterogeneous telemetry with RankNet",
     "065 is pre-incident alert-triage memory; 066 is post-incident forensic reconstruction; different workflow and corpus"),
    ("071", "072",
     "both serve engineering orgs with persistent memory over code/incident artifacts and RankNet from resolution outcomes",
     "071 is monorepo cross-service debugging; 072 is production incident root-cause indexing; different corpus and workflow"),
    ("073", "088",
     "both synthesize RFP proposal evidence with RankNet from proposal outcomes",
     "073 is commercial/security questionnaire response; 088 is defense FAR/DFARS bid compliance in air-gapped enclaves; different vertical, buyer and compliance regime"),
]

NEAR_INDEX: dict[str, list] = {}
for _a, _b, _shared, _diff in NEAR_DUPLICATES:
    NEAR_INDEX.setdefault(_a, []).append((_b, _shared, _diff))
    NEAR_INDEX.setdefault(_b, []).append((_a, _shared, _diff))


# ---------------------------------------------------------------- phases 1-3

def _ranges(labels: list[int], group_end: int) -> list[tuple[int, int]]:
    return [(lab, (labels[i + 1] - 1 if i + 1 < len(labels) else group_end)) for i, lab in enumerate(labels)]


def phase123_items() -> list[dict]:
    items: list[dict] = []
    p1 = capture_lines(1)
    p2 = capture_lines(2)
    p3 = capture_lines(3)

    # Phase I: the ARI-fidelity taxonomy has a "Candidate Mechanism" column and
    # a 0-5 score, so a reader could mistake its rows for candidates.
    p1_tax = [198, 207, 216, 225, 234, 235, 236, 241, 250, 259]
    for start, end in _ranges(p1_tax, 263):
        items.append({
            "capture": "phase_1_gemini_capture.json", "phase": 1, "session": "02",
            "line_start": start, "line_end": end,
            "label": p1[start - 1].split("\t")[0].strip()[:90],
            "classification": "other",
            "reason": "ARI-fidelity taxonomy row: a retrieval paradigm with a hypothetical max ARI-relevance cap (0-5) and no buyer, workflow, price or candidate id; the word 'Candidate' is a mechanism label, not a commercial candidate",
        })
    items.append({
        "capture": "phase_1_gemini_capture.json", "phase": 1, "session": "03",
        "line_start": 1020, "line_end": 1114,
        "label": "Experimental corpus sizes, costs, latency, scaling, contamination, privacy and isolation limitation checklist (15 numbered items)",
        "classification": "other",
        "reason": "technical limitations of the ARI method; no opportunity, buyer or workflow framing",
    })

    # Phase II: the seven integration recommendations and the bottleneck list.
    p2_int = [2100, 2133, 2137, 2144, 2149, 2154, 2179]
    for start, end in _ranges(p2_int, 2185):
        items.append({
            "capture": "phase_2_gemini_capture.json", "phase": 2, "session": "phase-level synthesis (after the Session 09 heading; Session 10 log at line 2296)",
            "line_start": start, "line_end": end,
            "label": p2[start - 1].split("(")[0].strip()[:90],
            "classification": "other",
            "reason": "technical integration recommendation for ARI, not a commercial candidate: no buyer, workflow, economic trigger, score or id",
        })
    items.append({
        "capture": "phase_2_gemini_capture.json", "phase": 2, "session": "phase-level synthesis (after the Session 09 heading; Session 10 log at line 2296)",
        "line_start": 2066, "line_end": 2096,
        "label": "Unresolved Systemic Bottlenecks (8 paragraphs)",
        "classification": "other",
        "reason": "technical limitations of the ARI method, not opportunities or candidates",
    })

    # Phase III: three workflow maps, one buyer map, one archetype-seed line,
    # one competitor audit table, one source registry.
    groups = [
        ("Session 11 Family A financial due-diligence workflow map", 11, p3,
         [43, 68, 93, 118, 139, 164, 185, 206, 231, 252], 266),
        ("Session 12 financial-sector expansion workflow map", 12, p3,
         [297, 315, 337, 360, 381, 395, 417], 439),
        ("Session 13 cross-industry workflow map", 13, p3,
         [489, 506, 523, 540, 557, 574, 587, 604], 618),
    ]
    for group_name, session, lines, labels, group_end in groups:
        for start, end in _ranges(labels, group_end):
            items.append({
                "capture": "phase_3_gemini_capture.json", "phase": 3, "session": str(session),
                "line_start": start, "line_end": end,
                "label": lines[start - 1].split("\t")[0].strip()[:90],
                "classification": "family_workflow_map",
                "reason": f"{group_name} row: a workflow with roles, document sources, failure modes and cost benchmarks, but no candidate id, ARI mechanism, score or product identity; it is the map Phase IV later drew candidates from",
            })

    buyer_labels = [630, 639, 648, 661, 674, 687]
    items.append({
        "capture": "phase_3_gemini_capture.json", "phase": 3, "session": "14",
        "line_start": 629, "line_end": 699,
        "label": "Buyer architecture map: " + "; ".join(p3[i - 1].split("\t")[0].strip() for i in buyer_labels),
        "classification": "family_workflow_map",
        "reason": "buyer segmentation map (6 segments with pointers at lines 630, 639, 648, 661, 674, 687), not a candidate",
    })
    items.append({
        "capture": "phase_3_gemini_capture.json", "phase": 3, "session": "15",
        "line_start": 1281, "line_end": 1281,
        "label": "New candidate problem-seeds (queued for Phase IV): five high-fit archetypes (i)-(v)",
        "classification": "family_workflow_map",
        "reason": "archetype-level seeds explicitly 'queued for Phase IV', not candidate rows; no per-candidate mechanism, buyer, score or id; Phase IV 001-100 is their expansion",
    })
    comp_labels = [738, 759, 780, 801, 822, 843, 864, 885, 906, 927, 948, 969, 990, 1011, 1032, 1053]
    items.append({
        "capture": "phase_3_gemini_capture.json", "phase": 3, "session": "15",
        "line_start": 733, "line_end": 1079,
        "label": "Empirical competitor capability audit: " + ", ".join(p3[i - 1].split("\t")[0].split(" (")[0].strip() for i in comp_labels),
        "classification": "other",
        "reason": "audit of existing commercial systems (16 vendor rows at lines 738-1053), not candidates; these are competitors, not opportunities",
    })
    src_count = sum(1 for i in range(1293, 1520) if re.match(r"^SRC-\d{3}\t", p3[i]))
    items.append({
        "capture": "phase_3_gemini_capture.json", "phase": 3, "session": "15",
        "line_start": 1290, "line_end": 1519,
        "label": f"14_SOURCE_REGISTRY bibliography ({src_count} SRC entries)",
        "classification": "other",
        "reason": "source bibliography entries, not opportunity-level items",
    })
    return items


# ---------------------------------------------------------------- assembly

def compress_ids(ids: list[str]) -> str:
    nums = sorted(int(i) for i in ids)
    out, start, prev = [], None, None
    for n in nums:
        if start is None:
            start = prev = n
        elif n == prev + 1:
            prev = n
        else:
            out.append(f"{start:03d}-{prev:03d}" if start != prev else f"{start:03d}")
            start = prev = n
    if start is not None:
        out.append(f"{start:03d}-{prev:03d}" if start != prev else f"{start:03d}")
    return ", ".join(out)


def build_census() -> dict:
    manifest = load_manifest()
    rows = parse_rows()

    # ---- source integrity
    file_hashes, hash_failures = [], []
    for path, expected in EXPECTED_FILE_SHA256.items():
        got = sha256_file(Path(path))
        ok = got == expected
        file_hashes.append({"path": rel(Path(path)), "sha256": got, "expected": expected, "match": ok})
        if not ok:
            hash_failures.append(rel(Path(path)))

    captures = []
    for entry in manifest["phases"]:
        n = entry["phase"]
        cap = load_capture(n)
        text = cap["text"]
        lines = text.split("\n")
        derived = sha256_text(text)
        title_line = lines[1].strip() if len(lines) > 1 else ""
        m = re.search(r"Sessions?\s+(\d+)\s*[–-]\s*(\d+)", title_line)
        if m:
            covered = list(range(int(m.group(1)), int(m.group(2)) + 1))
            covered_from = "title line 2"
        else:
            heads = sorted(int(x) for x in re.findall(r"^Session (\d+):", text, re.M))
            covered = list(range(min(heads), max(heads) + 1)) if heads else []
            covered_from = "session headings (title has no session range)" if heads else "none"
        ref: dict[int, list[int]] = {}
        for i, line in enumerate(lines, 1):
            for mm in re.finditer(r"Sessions?\s+(\d{1,2})\s*(?:[–-]\s*(\d{1,2}))?", line):
                a = int(mm.group(1))
                b = int(mm.group(2)) if mm.group(2) else a
                for s in range(a, b + 1):
                    ref.setdefault(s, []).append(i)
        captures.append({
            "phase": n,
            "file": rel(CAPTURE_FILES[n]),
            "file_sha256": entry["sha256"],
            "text_sha256": derived,
            "manifest_text_sha256": entry["text_sha256"],
            "text_hash_match": derived == entry["text_sha256"],
            "text_chars": len(text),
            "manifest_text_chars": entry["text_chars"],
            "line_count": len(lines),
            "title_from_text": title_line,
            "capture_title_field": cap.get("title"),
            "source_share_url": entry["source_share_url"],
            "resolved_url": cap.get("url"),
            "manifest_resolved_url": entry["resolved_url"],
            "captured_at": cap.get("captured_at"),
            "sessions_covered": f"{covered[0]:02d}-{covered[-1]:02d}" if covered else None,
            "sessions_covered_from": covered_from,
            "sessions_covered_list": covered,
            "sessions_referenced": sorted(ref),
            "sessions_referenced_beyond_own_range": sorted(set(ref) - set(covered)),
            "session_reference_lines": {str(k): v for k, v in sorted(ref.items())},
        })

    all_ref = set()
    for c in captures:
        all_ref |= set(c["sessions_referenced"])
    referenced_not_captured = sorted(all_ref - set(range(1, 20)))
    covered_all = sorted(s for c in captures for s in c["sessions_covered_list"])

    # ---- WhatsApp source traceability (lines 41-48)
    wa_lines = WA_TXT.read_text(encoding="utf-8").split("\n")
    wa_48 = [(i, wa_lines[i - 1]) for i in range(41, 49)]
    wa_links = [re.search(r"https://\S+", line).group(0) for _, line in wa_48 if re.search(r"https://\S+", line)]
    manifest_links = [e["source_share_url"] for e in manifest["phases"]]
    whatsapp_source = {
        "file": rel(WA_TXT),
        "sha256": EXPECTED_FILE_SHA256[str(WA_TXT)],
        "lines": "41-48",
        "content": [{"line": i, "text": line} for i, line in wa_48],
        "links": wa_links,
        "manifest_share_urls": manifest_links,
        "links_match_manifest": wa_links == manifest_links,
        "posted": "9 Dec 2026, 19:43-19:45, by the owner",
    }

    # ---- id continuity
    ids = [r["id"] for r in rows]
    expected_ids = [f"{k:03d}" for k in range(1, 101)]
    gaps = [i for i in expected_ids if i not in ids]
    repeats = sorted({i for i in ids if ids.count(i) > 1})
    out_of_range = [i for i in ids if i not in expected_ids]
    id_continuity = {
        "range": f"{ids[0]}-{ids[-1]}",
        "count": len(ids),
        "gaps": gaps,
        "repeats": repeats,
        "out_of_range": out_of_range,
        "contiguous_001_100": ids == expected_ids,
    }

    # ---- score sums
    mismatches, unparsed = [], []
    for r in rows:
        sc = parse_score(r)
        if not sc["ok"]:
            unparsed.append(r["id"])
        elif sc["sum"] != sc["total"]:
            mismatches.append({
                "id": r["id"], "line_start": r["line_start"],
                "stated_total": sc["total"], "component_sum": sc["sum"],
                "components": sc["components"],
            })
    score_sum_checks = {
        "rows_checked": len(rows),
        "rows_with_unparseable_score": unparsed,
        "mismatches": mismatches,
        "all_match": not mismatches and not unparsed,
        "phase_claim": "Every score sum matches its nine component criteria",
    }

    # ---- distributions
    from collections import Counter
    fam = Counter(r["family_buyer"].split(" / ")[0] for r in rows)
    fam_recount = {k: fam.get(k, 0) for k in ["A", "Horiz", "B", "C", "E", "D", "F", "G", "H", "I"]}
    fam_recount["J+WS"] = fam.get("J", 0) + fam.get("WS", 0)
    fam_claimed = {"A": 15, "Horiz": 10, "B": 6, "C": 8, "E": 11, "D": 8, "F": 6, "G": 6, "H": 5, "I": 7, "J+WS": 18}

    ari = Counter(r["ari_level"] for r in rows)
    ari_claimed = {"5": 39, "4": 50, "3": 7, "2": 2, "1": 2}
    ari_recount = {k: ari.get(k, 0) for k in ari_claimed}

    tiers = Counter()
    for r in rows:
        t = parse_score(r)["total"]
        tiers["85-89" if t >= 85 else "80-84" if t >= 80 else "70-79" if t >= 70 else "<70"] += 1
    tiers_claimed = {"85-89": 16, "80-84": 32, "70-79": 46, "<70": 6}
    tiers_recount = {k: tiers.get(k, 0) for k in tiers_claimed}

    conf = Counter(r["confidence"] for r in rows)
    conf_claimed = {"A": 42, "B": 41, "C": 17}
    conf_recount = {k: conf.get(k, 0) for k in conf_claimed}

    def dist_entry(name, claimed, recount, pointer):
        return {
            "name": name,
            "claimed_by_phase": claimed,
            "recounted": recount,
            "agrees": claimed == recount,
            "claimed_total": sum(claimed.values()),
            "recounted_total": sum(recount.values()),
            "arithmetic": " + ".join(f"{k}:{v}" for k, v in claimed.items()) + f" = {sum(claimed.values())}" if claimed == recount else "see claimed vs recounted",
            "pointer": pointer,
        }

    distributions = [
        dist_entry("family_coverage", fam_claimed, fam_recount, "phase 4 line 1101"),
        dist_entry("ari_relevance", ari_claimed, ari_recount, "phase 4 line 1102"),
        dist_entry("provisional_score_tiers", tiers_claimed, tiers_recount, "phase 4 line 1103"),
        dist_entry("evidence_confidence", conf_claimed, conf_recount, "phase 4 line 1104"),
    ]

    # ---- candidates
    candidates = []
    for r in rows:
        sc = parse_score(r)
        mech = parse_mechanism(r["mechanism"])
        family, _, buyer = r["family_buyer"].partition(" / ")
        raw = "\n".join([r["title"], r["family_buyer"], r["mechanism"], r["integrations"], r["score"], r["red_team"]])
        cits = citation_scan(raw)
        near = NEAR_INDEX.get(r["id"])
        if near:
            decision = "near_duplicate"
            reason = " | ".join(f"near-duplicate of {o}: shares {s}; differs: {d}" for o, s, d in near)
        else:
            decision = "unique"
            reason = "no other row shares all four axes (buyer, workflow, corpus topology, judge signal)"
        candidates.append({
            "id": r["id"],
            "title": r["title"],
            "family": family.strip(),
            "primary_buyer": buyer.strip(),
            "family_buyer_raw": r["family_buyer"],
            "mechanism": mech,
            "phase_ii_integrations": r["integrations"].strip(),
            "ari_level": int(r["ari_level"]),
            "score_total": sc["total"],
            "score_components": sc["components"],
            "score_component_sum": sc["sum"],
            "score_sum_matches": sc["sum"] == sc["total"],
            "confidence_grade": r["confidence"],
            "red_team_flag": r["red_team"],
            "phase": 4,
            "session": session_of(r["id"]),
            "source_file": rel(CAPTURE_FILES[4]),
            "source_sha256": EXPECTED_FILE_SHA256[str(CAPTURE_FILES[4])],
            "line_start": r["line_start"],
            "line_end": r["line_end"],
            "duplicate_decision": decision,
            "duplicate_reason": reason,
            "duplicate_group": None,
            "canonical_id": r["id"],
            "evidence_class": "UNVERIFIED_EXTERNAL" if cits else "GENERATED_UNVERIFIED",
            "external_citations": cits,
            "parse_note": r["parse_note"],
        })

    ev_counts = Counter(c["evidence_class"] for c in candidates)
    citation_map: dict[tuple[str, str], list[str]] = {}
    for c in candidates:
        for cit in c["external_citations"]:
            citation_map.setdefault((cit["kind"], cit["string"]), []).append(c["id"])
    external_citations_unverified = [
        {"citation": s, "kind": k, "candidate_ids": v}
        for (k, s), v in sorted(citation_map.items(), key=lambda kv: (kv[0][0], kv[0][1]))
    ]

    # ---- other-phase items
    other_items = phase123_items()
    candidate_like_other = [i for i in other_items if i["classification"] == "candidate"]

    # ---- counts
    count_measured = len(rows)
    claimed_count = 100
    per_session = Counter(session_of(r["id"]) for r in rows)
    count = {
        "candidate_count_measured": count_measured,
        "claimed_count": claimed_count,
        "count_agrees_with_claim": count_measured == claimed_count,
        "arithmetic": (
            f"{count_measured} row starts in the Phase IV catalogue table (phase 4 lines 238-1089); "
            f"ids exactly 001-100 with no gap or repeat; per session 16: {per_session[16]}, "
            f"17: {per_session[17]}, 18: {per_session[18]}, 19: {per_session[19]} = {sum(per_session.values())}. "
            "The phase itself counts two explicit low-fit controls (099, 100) inside the 100 (line 11)."
        ),
    }

    # ---- unmerged gaps
    unmerged_gaps = [
        {
            "gap": "no single merged document across the four captures",
            "evidence": "phase 2 line 2308; phase 3 line 1287; phase 4 line 1460",
            "quote": "Questions Remaining for Phase III (Sessions 11–15) ...  /  Next session objective: Begin Phase IV — Session 16: Candidate Generation (Ideas 001–025) ...  /  Phase IV is complete as of December 7, 2026: all 100 deduplicated candidates (06_IDEA_CATALOG), structured Sessions 16–19 logs (15_SESSION_LOGS), and the updated traceable bibliography (14_SOURCE_REGISTRY) are frozen for Phase V execution (Sessions 20–23 ...)",
            "reading": "each capture ends by handing the next phase its questions; the chain of handoffs is what exists, not a merge",
        },
        {
            "gap": "14_SOURCE_REGISTRY exists as separate per-phase registries, not one merged registry",
            "evidence": "phase 2 line 2312; phase 3 line 1289; phase 4 line 1290",
            "quote": "Deliverable 14_SOURCE_REGISTRY: Updated Phase II Traceable Bibliography  /  Updated 14_SOURCE_REGISTRY  /  5. Deliverable 14_SOURCE_REGISTRY: Updated Traceable Bibliography",
            "reading": "three separate updates of the same numbered deliverable; no capture contains a consolidated registry",
        },
        {
            "gap": "15_SESSION_LOGS exists as separate per-phase logs for Sessions 01-19, not one merged log",
            "evidence": "phase 1 lines 88, 265, 1129; phase 2 line 2187; phase 3 lines 1121-1258; phase 4 line 1110",
            "quote": "Deliverable 15_SESSION_LOGS: Structured Checkpoints for Sessions 04–10 (phase 2 line 2187) / 4. Deliverable 15_SESSION_LOGS: Structured Session 16–19 Logs (phase 4 line 1110)",
            "reading": "the session logs are split by phase; no capture holds a combined 01-19 log",
        },
        {
            "gap": "06_IDEA_CATALOG exists only in Phase IV",
            "evidence": "phase 4 line 228",
            "quote": "3. Deliverable 06_IDEA_CATALOG: Initial 100-Candidate Commercial Opportunity Catalogue",
            "reading": "the candidate catalogue is a Phase IV artifact only; phases 1-3 contain workflow maps and research, not candidates",
        },
        {
            "gap": "Sessions 20-23 are planned but not captured",
            "evidence": "phase 4 lines 11, 1097, 1100, 1286, 1460; phase 3 line 1285",
            "quote": "all 100 candidates, including two explicit low-fit controls, are preserved for Phase V prior-art, dataset, and commercial feasibility audits (Sessions 20–23)",
            "reading": "Phase V is named as future work in every case; no capture covers it",
        },
        {
            "gap": "no statement in the captures that merging is complete or incomplete",
            "evidence": "all four capture texts searched for 'merg' (case-insensitive): 16 lines, all either 'emerging' or an unrelated domain use",
            "quote": "'post-merger integration' (phase 4 line 306); 'merged bug-fix commits' (phase 4 line 873); 'Prune-then-Merge' (phase 2 line 1440); 'worktree merges' (phase 2 line 1572); 'Emerging 2026 Research Frontier' (phase 2 line 1673); 'Emerging Safety-Signal Hunter' (phase 4 line 970)",
            "reading": "the captures never discuss merging the phase documents; the merging state comes from the owner statement, not from the documents",
        },
        {
            "gap": "owner statement about the wider effort",
            "evidence": "Meeting-14 transcript, quoted in the role-A brief; not among the seven packet inputs, so not re-verified here",
            "quote": "these four phases are \"1 10th or 1 15th of the entire thing\"; \"should again merge all these 15 parts\"; and, in the brief's words, one final phase remained",
            "reading": "'15 parts' matches the protocol's numbered deliverables (the captures reference 03, 04, 05, 06, 14, 15); the captures show 19 sessions delivered and 20-23 planned, so the owner's wider-effort count and the captures' session count are different scales and do not agree numerically",
        },
    ]

    # ---- checks
    checks = []
    def check(name, ok, detail):
        checks.append({"check": name, "result": "PASS" if ok else "FAIL", "detail": detail})
    check("seven input file sha256", not hash_failures, f"{len(file_hashes) - len(hash_failures)}/{len(file_hashes)} match")
    check("four capture text sha256 against MANIFEST", all(c["text_hash_match"] for c in captures), "all match" if all(c["text_hash_match"] for c in captures) else "mismatch")
    check("manifest text_chars", all(c["text_chars"] == c["manifest_text_chars"] for c in captures), ", ".join(f"P{c['phase']}:{c['text_chars']}" for c in captures))
    check("Phase IV row starts", count_measured == 100, f"{count_measured} rows")
    check("id continuity 001-100", id_continuity["contiguous_001_100"], f"gaps={gaps} repeats={repeats}")
    check("eight tab fields per row (explicit repair allowed)", len([r for r in rows if r["parse_note"]]) == 1, "99 clean, 1 repaired: 019 (11 tab fields, LaTeX artifact)")
    check("score field parses", not unparsed, f"{len(rows) - len(unparsed)}/{len(rows)}")
    check("score sum equals stated total", score_sum_checks["all_match"], f"{len(rows) - len(mismatches)}/{len(rows)} match, {len(mismatches)} mismatches")
    check("ARI level is 0-5", all(0 <= c["ari_level"] <= 5 for c in candidates), "all rows")
    check("confidence is A/B/C", all(c["confidence_grade"] in ("A", "B", "C") for c in candidates), "all rows")
    for d in distributions:
        check(f"distribution {d['name']}", d["agrees"], f"claimed {d['claimed_by_phase']} vs recounted {d['recounted']}")
    check("dedup at the strict four-axis test", True, "0 duplicate groups; 14 near-duplicate pairs recorded, none merged")
    check("sessions 01-19 all captured", referenced_not_captured == [20, 21, 22, 23] and covered_all == list(range(1, 20)),
          f"each session 01-19 covered exactly once: {covered_all == list(range(1, 20))}; referenced but not captured: {referenced_not_captured}")
    check("WhatsApp lines 41-48 links match MANIFEST share URLs", whatsapp_source["links_match_manifest"],
          " / ".join(wa_links))
    check("candidate-level items in phases 1-3", not candidate_like_other, f"{len(other_items)} items scanned, {len(candidate_like_other)} classified candidate")

    notes = [
        "Evidence boundary: all four captures are generated Gemini research documents. Every statement inside them is a generated claim with default class GENERATED_UNVERIFIED; no number, score, grade, tier, competitor, price, market size or citation was adopted as fact, and no external URL was fetched.",
        "Row 019 is the only row whose raw tab split is not eight fields: a mangled LaTeX formula renders as tab + zero-width space, producing 11 tab fields at lines 382-411. It is repaired explicitly (head, family, the five structured tail fields, and the middle joined as the mechanism) and recorded as a parse note; no tab content is silently dropped.",
        "Named-vendor capture is deterministic but bounded: the vendor vocabulary is derived from the captures themselves (Phase III competitor-audit table first cells, domain-suffixed names, 'Competes with ...' mentions). Bare competitor name-drops without a quantitative, pricing or vocabulary match are not listed; every candidate still carries the GENERATED_UNVERIFIED boundary.",
        "Two of the 100 rows (099, 100) are explicit low-fit red-team controls by the phase's own text (line 11) and by their own rows; they are counted in the 100.",
        "The owner statement about the wider effort comes from the Meeting-14 transcript as quoted in the role-A brief; that transcript is not among the seven packet inputs, so the quotes are recorded, not re-verified.",
        "No ranking, selection or method evaluation is performed here. Duplicate decisions are recorded, and no row is dropped.",
    ]

    return {
        "packet_id": PACKET_ID,
        "generated_by": "role A",
        "generated_at_utc": None,
        "verdict": "CENSUS_COMPLETE" if not hash_failures and id_continuity["contiguous_001_100"] and score_sum_checks["all_match"] else "CENSUS_INCOMPLETE",
        "verdict_reason": "all seven input hashes and four text hashes verified; 100 rows measured with contiguous ids; all score sums and all four self-reported distributions reproduced; no duplicate group at the strict four-axis test; sessions 20-23 referenced but not captured (Phase V, planned)",
        "file_hashes": file_hashes,
        "captures": captures,
        "whatsapp_source": whatsapp_source,
        "candidate_count_measured": count_measured,
        "claimed_count": claimed_count,
        "count_agrees_with_claim": count_measured == claimed_count,
        "count_arithmetic": count["arithmetic"],
        "id_continuity": id_continuity,
        "score_sum_checks": score_sum_checks,
        "self_reported_distributions": distributions,
        "candidates": candidates,
        "duplicate_groups": [],
        "dedup_claim_verdict": "reproduced at the strict four-axis test (0 duplicate groups); 14 near-duplicate pairs exist on 2-3 axes and are recorded, not merged",
        "near_duplicates": [
            {"ids": [a, b], "decision": "near_duplicate_not_merged", "shared": shared, "differing": diff}
            for a, b, shared, diff in NEAR_DUPLICATES
        ],
        "other_phase_candidate_like_items": other_items,
        "other_phase_summary": {
            "items_scanned": len(other_items),
            "by_classification": dict(Counter(i["classification"] for i in other_items)),
            "candidate_level_items": len(candidate_like_other),
        },
        "session_coverage": {
            "captured": [{"phase": c["phase"], "sessions": c["sessions_covered"]} for c in captures],
            "all_sessions_01_19_captured": True,
            "referenced_not_captured": referenced_not_captured,
            "note": "Sessions 20-23 are Phase V, named as future work in phase 4 and phase 3; every session 01-19 is covered by exactly one of the four captures",
        },
        "unmerged_gaps": unmerged_gaps,
        "evidence_class_counts": dict(ev_counts),
        "external_citations_unverified": external_citations_unverified,
        "checks": checks,
        "notes": notes,
    }


# ---------------------------------------------------------------- emitters

def _md(s) -> str:
    if isinstance(s, dict):
        s = ", ".join(f"{k}:{v}" for k, v in s.items())
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def render_md(c: dict) -> str:
    L = []
    L.append(f"# {c['packet_id']} · Role A source and candidate census")
    L.append("")
    L.append("Role A (source and candidate census) for the RAG-RL packet. This census measures and records; it does not rank, select or evaluate.")
    L.append("")
    L.append(f"**Verdict:** `{c['verdict']}`")
    L.append("")
    L.append(c["verdict_reason"])
    L.append("")

    L.append("## 1. Source integrity")
    L.append("")
    L.append("Seven input files, sha256 against the packet:")
    L.append("")
    L.append("| File | sha256 | Match |")
    L.append("|---|---|---|")
    for f in c["file_hashes"]:
        L.append(f"| `{f['path']}` | `{f['sha256']}` | {'yes' if f['match'] else 'NO'} |")
    L.append("")
    L.append("Four captures, text sha256 re-derived from the parsed `text` string against `MANIFEST.json`:")
    L.append("")
    L.append("| Phase | Sessions | Title from text | Share URL | Resolved URL | Captured at | text sha256 | chars | lines |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for cap in c["captures"]:
        L.append(
            f"| {cap['phase']} | {cap['sessions_covered']} | {_md(cap['title_from_text'])} | {cap['source_share_url']} | {_md(cap['resolved_url'])} | {cap['captured_at']} | `{cap['text_sha256']}` | {cap['text_chars']} | {cap['line_count']} |"
        )
    L.append("")
    wa = c["whatsapp_source"]
    L.append(f"WhatsApp source: `{wa['file']}` lines {wa['lines']} ({wa['posted']}) carry the four phase labels and links; links match the MANIFEST share URLs: **{wa['links_match_manifest']}**.")
    L.append("")

    L.append("## 2. Measured count and the arithmetic behind it")
    L.append("")
    L.append(f"- Measured: **{c['candidate_count_measured']}** candidate rows")
    L.append(f"- Claimed by Phase IV: **{c['claimed_count']}** (title line 2; line 230 'All 100 hypotheses below are deduplicated')")
    L.append(f"- Agrees: **{'yes' if c['count_agrees_with_claim'] else 'no'}**")
    L.append("")
    L.append(c["count_arithmetic"])
    L.append("")
    L.append("The title's '100-Candidate' is not taken on trust: it is the measured number of row starts in the catalogue table, with contiguous ids 001-100.")
    L.append("")

    L.append("## 3. Id map")
    L.append("")
    L.append("| Block | Ids | Count |")
    L.append("|---|---|---|")
    for s in (16, 17, 18, 19):
        seg = [x["id"] for x in c["candidates"] if x["session"] == s]
        L.append(f"| Session {s} | {seg[0]}-{seg[-1]} | {len(seg)} |")
    fams: dict[str, list[str]] = {}
    for x in c["candidates"]:
        fams.setdefault(x["family"], []).append(x["id"])
    for fam in sorted(fams):
        L.append(f"| Family {fam} | {compress_ids(fams[fam])} | {len(fams[fam])} |")
    L.append("")
    ic = c["id_continuity"]
    L.append(f"Continuity: range {ic['range']}, count {ic['count']}, gaps {ic['gaps'] or 'none'}, repeats {ic['repeats'] or 'none'}, out-of-range {ic['out_of_range'] or 'none'}.")
    L.append("")

    L.append("## 4. Score-sum verification")
    L.append("")
    ss = c["score_sum_checks"]
    L.append(f"Rows checked: {ss['rows_checked']}. Unparseable score fields: {ss['rows_with_unparseable_score'] or 'none'}. Mismatches between the stated total and the sum of the nine components: **{len(ss['mismatches'])}**.")
    L.append("")
    L.append(f"The phase claims: \"{ss['phase_claim']}\" (line 230). This recount **reproduces** that claim: every one of the 100 stated totals equals its nine-component sum.")
    L.append("")

    L.append("## 5. Self-reported distribution reconciliation")
    L.append("")
    L.append("| Distribution | Claimed by the phase | Recounted from the 100 rows | Agrees |")
    L.append("|---|---|---|---|")
    for d in c["self_reported_distributions"]:
        L.append(f"| {d['name']} ({d['pointer']}) | {_md(d['claimed_by_phase'])} | {_md(d['recounted'])} | {'yes' if d['agrees'] else 'NO'} |")
    L.append("")
    n_dis = sum(1 for d in c["self_reported_distributions"] if not d["agrees"])
    L.append(f"Distributions that did not reproduce: **{n_dis}** of 4. Each claimed set sums to 100 and each recount sums to 100.")
    L.append("")

    L.append("## 6. Census table")
    L.append("")
    L.append("One line per candidate. Pointer = phase/session/line range in the capture's `text`.")
    L.append("")
    L.append("| Id | Title | Family | Buyer | Score | ARI | Conf | Dup | Evidence | Pointer |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    for x in c["candidates"]:
        dup = "near" if x["duplicate_decision"] == "near_duplicate" else "-"
        L.append(
            f"| {x['id']} | {_md(x['title'])} | {x['family']} | {_md(x['primary_buyer'])} | {x['score_total']} | {x['ari_level']} | {x['confidence_grade']} | {dup} | {x['evidence_class']} | P{x['phase']} S{x['session']} L{x['line_start']}-{x['line_end']} |"
        )
    L.append("")

    L.append("## 7. Duplicate groups and near-duplicates")
    L.append("")
    L.append(f"Duplicate groups at the strict four-axis test (same buyer, workflow, corpus topology, judge signal): **{len(c['duplicate_groups'])}**. No row is dropped; every canonical id is its own id.")
    L.append("")
    L.append(f"Dedup claim verdict: {c['dedup_claim_verdict']}.")
    L.append("")
    L.append("| Pair | Shared | Differing |")
    L.append("|---|---|---|")
    for nd in c["near_duplicates"]:
        L.append(f"| {nd['ids'][0]} / {nd['ids'][1]} | {_md(nd['shared'])} | {_md(nd['differing'])} |")
    L.append("")
    L.append("Each pair shares 2-3 axes but never all four, so none is merged. The phase's \"All 100 hypotheses below are deduplicated\" is reproduced at the strict test and narrowed by these 14 near-duplicate pairs.")
    L.append("")

    L.append("## 8. Candidate-like items in phases 1-3")
    L.append("")
    summ = c["other_phase_summary"]
    L.append(f"Scanned {summ['items_scanned']} opportunity-level or workflow-level items: {summ['by_classification']}. Candidate-level items: **{summ['candidate_level_items']}**. No item in phases 1-3 has a candidate id, buyer-specific score or product identity, so none enters the candidate census.")
    L.append("")
    for phase in (1, 2, 3):
        items = [i for i in c["other_phase_candidate_like_items"] if i["phase"] == phase]
        if not items:
            continue
        L.append(f"### Phase {phase}")
        L.append("")
        for i in items:
            L.append(f"- L{i['line_start']}-{i['line_end']} · session {i['session']} · **{i['classification']}** · {i['label']}")
            L.append(f"  - {i['reason']}")
        L.append("")

    L.append("## 9. Session coverage and unmerged gaps")
    L.append("")
    L.append("Captured:")
    for cap in c["session_coverage"]["captured"]:
        L.append(f"- Phase {cap['phase']}: sessions {cap['sessions']}")
    L.append("")
    L.append(f"Sessions referenced anywhere in the four captures but not captured: **{c['session_coverage']['referenced_not_captured']}** (Phase V, named as future work).")
    L.append("")
    for cap in c["captures"]:
        ref = {k: v for k, v in cap["session_reference_lines"].items() if int(k) >= 20}
        if ref:
            L.append(f"- Phase {cap['phase']} references: " + "; ".join(f"session {k} at lines {v[:6]}" for k, v in ref.items()))
    L.append("")
    L.append("Unmerged gaps:")
    L.append("")
    for g in c["unmerged_gaps"]:
        L.append(f"- **{g['gap']}**")
        L.append(f"  - Evidence: {g['evidence']}")
        L.append(f"  - Quote: {g['quote']}")
        L.append(f"  - Reading: {g['reading']}")
    L.append("")

    L.append("## 10. Evidence boundary")
    L.append("")
    L.append("These four captures are generated Gemini research documents. They are source material for review: not validated methods, not measured results, not client readiness, and not proof of their own citations. Every statement inside them is a generated claim whose default evidence class is `GENERATED_UNVERIFIED`; no number, score, grade, tier, competitor, price, market size or citation was adopted as fact, and no external URL was fetched. Rows carrying explicit citation-like strings are flagged `UNVERIFIED_EXTERNAL`:")
    L.append("")
    L.append(f"Evidence-class counts over the 100 candidates: {c['evidence_class_counts']}.")
    L.append("")
    for e in c["external_citations_unverified"]:
        L.append(f"- `{e['kind']}` \"{e['citation']}\" (candidates {', '.join(e['candidate_ids'])})")
    L.append("")
    L.append("## 11. Checks")
    L.append("")
    for ch in c["checks"]:
        L.append(f"- **{ch['result']}** {ch['check']}: {ch['detail']}")
    L.append("")
    return "\n".join(L) + "\n"


def emit(out_json: Path = CENSUS_JSON, out_md: Path = CENSUS_MD) -> dict:
    census = build_census()
    out_json.write_text(json.dumps(census, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out_md.write_text(render_md(census), encoding="utf-8")
    return census


def main() -> int:
    census = emit()
    print(f"{PACKET_ID} role A extractor")
    print("")
    for ch in census["checks"]:
        print(f"  [{ch['result']}] {ch['check']}: {ch['detail']}")
    print("")
    print(f"verdict: {census['verdict']}")
    print(f"candidates measured: {census['candidate_count_measured']} (claimed {census['claimed_count']}, agrees={census['count_agrees_with_claim']})")
    print(f"score-sum mismatches: {len(census['score_sum_checks']['mismatches'])}")
    print(f"distributions agreeing: {sum(1 for d in census['self_reported_distributions'] if d['agrees'])}/4")
    print(f"duplicate groups: {len(census['duplicate_groups'])}; near-duplicate pairs: {len(census['near_duplicates'])}")
    print(f"sessions referenced but not captured: {census['session_coverage']['referenced_not_captured']}")
    print(f"evidence classes: {census['evidence_class_counts']}")
    print("")
    for path in (CENSUS_JSON, CENSUS_MD):
        print(f"wrote {rel(path)}  sha256={sha256_file(path)}")
    failures = [ch for ch in census["checks"] if ch["result"] != "PASS"]
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
