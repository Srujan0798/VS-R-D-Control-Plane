#!/usr/bin/env python3
"""Lead-owned verifier for the canonical owner proposal.

Checks two things and nothing else:

1. the proposal contains every section the 003A packet asked for, and
2. the proposal contains none of the withdrawn or forbidden material.

The forbidden list is the point. Earlier cost figures were withdrawn as
unsourced, the legacy architecture scorecard was withdrawn as arithmetically
inconsistent, the v1 evaluation figures are stale, and no pricing, KPI, pilot
or accuracy claim may appear in this document.

Run from the workspace root:

    python3 07_proposal/verify_proposal.py
"""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROPOSAL = ROOT / "07_proposal" / "P05_OWNER_PROPOSAL_DRAFT.md"

REQUIRED_SECTIONS = [
    "## 1. The problem, as I actually understand it",
    "## 2. The first slice, precisely",
    "## 3. The workflow it has to fit",
    "## 4. How it is built",
    "## 5. Databases and retrieval, per capability",
    "## 6. Who owns what",
    "## 7. What exists today, and what does not",
    "## 8. How it gets judged",
    "## 9. What I need from you and from the client",
    "## 10. Open decisions",
    "## 11. Pricing",
    "## 12. What this document does not claim",
]

# Phrases that must not appear. Each entry is (pattern, why, deny_context).
# deny_context lists words that, when found shortly BEFORE the match, mean the
# match is a disclaimer rather than a claim. Without this, the document's own
# "no cost estimate" and "I cannot make the model guaranteed-correct" lines
# would be flagged as the violations they are denying.
FORBIDDEN = [
    (r"10\s*/\s*10", "stale v1 evaluation figure", []),
    (r"0\.34\s*ms", "stale v1 latency figure", []),
    (r"0\.389\s*ms", "stale v1 latency figure", []),
    (r"sub-?millisecond", "stale v1 latency figure", []),
    (r"100%\s+deterministic", "stale v1 determinism claim", []),
    (r"no hallucination", "unfounded no-hallucination claim", []),
    (r"hallucination[- ]risk", "unfounded no-hallucination claim", []),
    (r"star\s+score", "withdrawn architecture scorecard", []),
    (r"\bstars?\s+rated\b", "withdrawn architecture scorecard", []),
    (r"\b90\s*%", "unsourced percentage claim", []),
    (r"\b\d{2,}\s*%", "unsourced percentage claim", []),
    (r"\bKPI\b", "KPI commitment", []),
    (r"\bSLAs?\b", "SLA commitment", []),
    (r"[₹$€£]\s?\d", "price or currency figure", []),
    (r"\bRs\.?\s*\d", "price or currency figure", []),
    (r"\bper\s+(month|week|hour|day|seat|user)\b", "rate card", []),
    (r"\b\d[\d,.]*\s*(USD|INR|EUR|GBP)\b", "price or currency figure", []),
    (r"\bcost\s+(estimate|model|figure)s?\b", "withdrawn cost model", ["no ", "not ", "any earlier", "withdrawn"]),
    (r"\bpilot\s+(is|has been|will be|starts)", "pilot commitment", []),
    (r"\bguarantee[sd]?\b", "guarantee claim", ["no ", "not ", "cannot", "never", "without"]),
    (r"\b100%\s+accurate\b", "accuracy claim", []),
    (r"\bproduction[- ]ready\b", "readiness claim", []),
]

# Words that, when they appear close before a match, mark it as a denial.
DENY_MARKERS = (
    "no ",
    "not ",
    "cannot",
    "never",
    "without",
    "any earlier",
    "withdrawn",
    "does not",
    "deliberately contains no",
)


def _is_disclaimer(text: str, start: int, deny_context: list[str]) -> bool:
    """True when the match is inside a denial rather than an assertion."""
    if not deny_context:
        return False
    window = text[max(0, start - 90) : start].lower()
    return any(marker in window for marker in DENY_MARKERS)

# Strings that MUST appear, so the document cannot quietly lose its boundaries.
REQUIRED_MARKERS = [
    "PRICING: NOT SET — OWNED BY VINAY",
    "PROPOSAL_ONLY",
    "Fabricated throughout",
    "Not sent",
    "does not claim",
]


def main() -> int:
    if not PROPOSAL.is_file():
        print(f"FAIL: proposal not found at {PROPOSAL}")
        return 1
    text = PROPOSAL.read_text(encoding="utf-8")
    failures: list[str] = []

    for section in REQUIRED_SECTIONS:
        if section not in text:
            failures.append(f"missing required section: {section}")

    for marker in REQUIRED_MARKERS:
        if marker not in text:
            failures.append(f"missing required marker: {marker!r}")

    for pattern, why, deny_context in FORBIDDEN:
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            if _is_disclaimer(text, match.start(), deny_context):
                continue
            line = text[: match.start()].count("\n") + 1
            snippet = text[max(0, match.start() - 40) : match.end() + 40].replace("\n", " ")
            failures.append(f"forbidden ({why}) at line {line}: ...{snippet}...")

    print("=== P05 OWNER PROPOSAL VERIFICATION ===")
    print(f"proposal: {PROPOSAL.relative_to(ROOT)}")
    print(f"required sections: {len(REQUIRED_SECTIONS)}; required markers: {len(REQUIRED_MARKERS)}")
    print(f"forbidden patterns checked: {len(FORBIDDEN)}")
    if failures:
        print(f"FAILURES: {len(failures)}")
        for failure in failures:
            print(f"  - {failure}")
        print("VERDICT: FAIL")
        return 1
    print("FAILURES: 0")
    print("VERDICT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
