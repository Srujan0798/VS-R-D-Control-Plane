#!/usr/bin/env python3
"""WE-04 / WE-08 Commercial & Production Gate Scorecard + Counterparty Jargon Lint.

Evaluates WE-09..WE-15 (all 7 portfolio project lanes) across 8 objective gates.
Generates:
  - 01_portfolio/COMMERCIAL_AND_PRODUCTION_GATE_SCORECARD_2026-12-29.json
  - 01_portfolio/COMMERCIAL_AND_PRODUCTION_GATE_SCORECARD_2026-12-29.md
  - 06_reports/2026-12-29_STAKEHOLDER_EXECUTIVE_BRIEF_DRAFT_DO_NOT_SEND.md

Runs strict Counterparty Jargon Lint on the stakeholder-facing draft and exits 1
if any banned internal control-plane term appears in it.
Never prints secrets, never accesses restricted medical contents (G-PHI), and
enforces O-1253 (a lane is SELLABLE only if all 8 gates PASS).
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
OUT_JSON = CP / "01_portfolio" / "COMMERCIAL_AND_PRODUCTION_GATE_SCORECARD_2026-12-29.json"
OUT_MD = CP / "01_portfolio" / "COMMERCIAL_AND_PRODUCTION_GATE_SCORECARD_2026-12-29.md"
BRIEF_MD = CP / "06_reports" / "2026-12-29_STAKEHOLDER_EXECUTIVE_BRIEF_DRAFT_DO_NOT_SEND.md"

IST = timezone(timedelta(hours=5, minutes=30))

GATES = [
    "G1_SOURCE_PROVENANCE",
    "G2_RIGHTS_AND_LICENSE",
    "G3_INDEPENDENT_GOLD_EVAL",
    "G4_RUNNABLE_LOCAL_PIPELINE",
    "G5_PRODUCTION_HOST_AND_TLS",
    "G6_SECURITY_GPHI_HYGIENE",
    "G7_UNIT_ECONOMICS_MEASURED",
    "G8_STAKEHOLDER_SIGN_OFF",
]

# Banned internal terms in stakeholder/CEO-facing output (Playbook §1 + WE-03/WE-04)
BANNED_JARGON_PATTERNS = [
    r"\bHack7\b",
    r"\bL1-[A-Z]+\b",
    r"\bL0-[A-Z]+\b",
    r"\bL1\b",
    r"\bL0\b",
    r"\bL2\b",
    r"\bWEP\b",
    r"\bWECP\b",
    r"\bWE-\d{2}\b",
    r"\bWorkspace Elite\b",
    r"\bcontrol plane\b",
    r"\bsha256\b",
    r"\bO-\d{4}\b",
    r"\bctx_[0-9a-f]+\b",
    r"\btask_[0-9a-f]+\b",
    r"\bopencode\b",
    r"\bcodex\b",
    r"\borca\b",
    r"\bG-PHI\b",
    r"\bMED-RX-05\b",
    r"\bVV-\d{3}\b",
    r"\bRR-\d{3}\b",
    r"\bMD-\d{3}\b",
    r"\bengine v18\b",
    r"\bSTATUS\.log\b",
    r"\bBACKLOG\.md\b",
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


LANES = [
    {
        "we_id": "WE-09",
        "project": "ZEE Theme B — Video RAG / Content Intelligence",
        "gates": {
            "G1_SOURCE_PROVENANCE": ("PASS", "O-1252, O-1254, 3 Vinay docx, Calls 27/28 hashed in Source Vault"),
            "G2_RIGHTS_AND_LICENSE": ("BLOCKED", "Full-film Hindi TV serial corpus rights-gated; 4 local MP4s authorized for pipeline fixtures only"),
            "G3_INDEPENDENT_GOLD_EVAL": ("NOT_MEASURED", "6/6 client exit metrics NOT MEASURED; no independent unseen human gold holdout"),
            "G4_RUNNABLE_LOCAL_PIPELINE": ("PASS", "V1 taxonomy/graph validators exit 0; V2 5-stage local CLI + latency benches present on disk"),
            "G5_PRODUCTION_HOST_AND_TLS": ("BLOCKED", "Shared vaultstackai box ~99% GPU (2026-12-28 snapshot); ngrok inspect:true; no dedicated TLS domain gate D2"),
            "G6_SECURITY_GPHI_HYGIENE": ("PARTIAL", "0 unpacked RX files in ZEE; duplicate unopened WhatsApp ZIP quarantined pending owner cleanup"),
            "G7_UNIT_ECONOMICS_MEASURED": ("NOT_MEASURED", "Local fixture query latency measured; full-hour GPU indexing cost/hour NOT MEASURED"),
            "G8_STAKEHOLDER_SIGN_OFF": ("BLOCKED", "No client acceptance on real Hindi TV serials"),
        },
        "revenue_blocker": "Rights-cleared Hindi TV episode cut + independent human gold set + dedicated compute budget.",
    },
    {
        "we_id": "WE-10",
        "project": "South / Vault Vision (Indic OCR & Harness Host)",
        "gates": {
            "G1_SOURCE_PROVENANCE": ("PASS", "Call 3/4/10 records + AksharDrishti assets documented"),
            "G2_RIGHTS_AND_LICENSE": ("PASS", "Bodhan rejected; Apache-2.0 / MIT open-source base path selected"),
            "G3_INDEPENDENT_GOLD_EVAL": ("NOT_MEASURED", "No fresh benchmark run post-migration; intern labelling pack unsent"),
            "G4_RUNNABLE_LOCAL_PIPELINE": ("PARTIAL", "38/38 capability registry paths verified; launcher opencode-coupled; top-level seal_core.py absent"),
            "G5_PRODUCTION_HOST_AND_TLS": ("BLOCKED", "No production host cutover; local disk tight (~16 GB harness/)"),
            "G6_SECURITY_GPHI_HYGIENE": ("PARTIAL", "No secrets printed; untracked harness/ needs isolation review"),
            "G7_UNIT_ECONOMICS_MEASURED": ("NOT_MEASURED", "Cost per 1,000 OCR pages NOT MEASURED"),
            "G8_STAKEHOLDER_SIGN_OFF": ("BLOCKED", "SOP/sample pack unsent; fine-tuning GPU run pending"),
        },
        "revenue_blocker": "Decouple launcher, run clean held-out OCR benchmark, ship intern labelling pack.",
    },
    {
        "we_id": "WE-11",
        "project": "ZEE Theme A — Contract OCR / Master Rights",
        "gates": {
            "G1_SOURCE_PROVENANCE": ("PASS", "12 unique executed PDFs hashed (14 files = 2 exact duplicates); Call 27 verified"),
            "G2_RIGHTS_AND_LICENSE": ("BLOCKED", "type_of_rights controlled vocabulary BLOCKED_ON_VINAY"),
            "G3_INDEPENDENT_GOLD_EVAL": ("NOT_MEASURED", "Human gold worksheet 0/168; attached CSV is own engine output (ta-engine-1.1.0), not gold"),
            "G4_RUNNABLE_LOCAL_PIPELINE": ("PASS", "Live TA-V1.3 serves on vaultstackai:8766; TA-V1.4 tested locally"),
            "G5_PRODUCTION_HOST_AND_TLS": ("PARTIAL", "Live ngrok tunnel active; shared host load high; TA-V1.3->V1.4 cut-over owner-gated"),
            "G6_SECURITY_GPHI_HYGIENE": ("PASS", "Access-gated endpoint; no secrets printed"),
            "G7_UNIT_ECONOMICS_MEASURED": ("NOT_MEASURED", "Cost per 1,000 contract pages NOT MEASURED"),
            "G8_STAKEHOLDER_SIGN_OFF": ("BLOCKED", "No signed legal-team gold acceptance; draft rows 85/139 unsupported span history"),
        },
        "revenue_blocker": "Vinay type_of_rights vocabulary + independent 168-cell human gold review.",
    },
    {
        "we_id": "WE-12",
        "project": "Media Second Brain (P05)",
        "gates": {
            "G1_SOURCE_PROVENANCE": ("PASS", "P05-VC2 return dual-path written; frozen eval v3 sealed"),
            "G2_RIGHTS_AND_LICENSE": ("BLOCKED", "No client dataset received; PDF of requirements never received"),
            "G3_INDEPENDENT_GOLD_EVAL": ("PARTIAL", "Frozen synthetic eval v3 17/17 PASS; zero real client data eval"),
            "G4_RUNNABLE_LOCAL_PIPELINE": ("PARTIAL", "VERIFIER_V2.VERIFY.py 13/13 PASS; D4/D5 canonicalizers not wired natively"),
            "G5_PRODUCTION_HOST_AND_TLS": ("NOT_STARTED", "No production deployment target defined"),
            "G6_SECURITY_GPHI_HYGIENE": ("PASS", "Cleanly separated from MediaCell; 0 secrets"),
            "G7_UNIT_ECONOMICS_MEASURED": ("NOT_MEASURED", "Operating cost per show/season NOT MEASURED"),
            "G8_STAKEHOLDER_SIGN_OFF": ("BLOCKED", "Proposal folder flagged by owner as not yet senior-ready"),
        },
        "revenue_blocker": "Client data + native ingestion wiring + senior-ready proposal approval.",
    },
    {
        "we_id": "WE-13",
        "project": "Medical Dataset (Owner-Gated Clinical Lane)",
        "gates": {
            "G1_SOURCE_PROVENANCE": ("PASS", "Track 1 audio hashes matched locally; clinical files isolated outside CP"),
            "G2_RIGHTS_AND_LICENSE": ("OWNER_GATED", "Clinical/patient consent and release rulings strictly owner-only"),
            "G3_INDEPENDENT_GOLD_EVAL": ("BLOCKED", "Track 2 approved_boxes=0; owner visual + clinical review pending"),
            "G4_RUNNABLE_LOCAL_PIPELINE": ("PARTIAL", "Track 2 pages_pass 3/5; A-vs-B redaction ruling open"),
            "G5_PRODUCTION_HOST_AND_TLS": ("BLOCKED", "Not cleared for hosted or external processing"),
            "G6_SECURITY_GPHI_HYGIENE": ("BLOCKED", "Prior MEDICAL_REVIEW_FINAL incident still OPEN pending owner closure"),
            "G7_UNIT_ECONOMICS_MEASURED": ("NOT_MEASURED", "NOT MEASURED"),
            "G8_STAKEHOLDER_SIGN_OFF": ("OWNER_GATED", "Blocked on owner visual/clinical rulings"),
        },
        "revenue_blocker": "Owner clinical/privacy sign-off and incident closure before any external sharing.",
    },
    {
        "we_id": "WE-14",
        "project": "MediaCell (P04 Closeout)",
        "gates": {
            "G1_SOURCE_PROVENANCE": ("PASS", "MANIFEST.sha256 1,244/1,244 OK; both ZIPs pass unzip -t"),
            "G2_RIGHTS_AND_LICENSE": ("BLOCKED", "10/10 rights dimensions missing for dataset licensing"),
            "G3_INDEPENDENT_GOLD_EVAL": ("NOT_MEASURED", "Exploratory outreach list; no conversion/buyer validation yet"),
            "G4_RUNNABLE_LOCAL_PIPELINE": ("PASS", "Closeout package verified on disk; lane stood down"),
            "G5_PRODUCTION_HOST_AND_TLS": ("NOT_STARTED", "No software service required (static deliverable)"),
            "G6_SECURITY_GPHI_HYGIENE": ("PASS", "Verified clean archive; DO_NOT_SEND gate held"),
            "G7_UNIT_ECONOMICS_MEASURED": ("NOT_MEASURED", "Unit pricing with Vinay; willingness-to-pay NOT MEASURED"),
            "G8_STAKEHOLDER_SIGN_OFF": ("OWNER_GATED", "External send held strictly for owner"),
        },
        "revenue_blocker": "Owner send decision + 10 missing rights dimensions before dataset sale.",
    },
    {
        "we_id": "WE-15",
        "project": "RAG-RL (HOLD)",
        "gates": {
            "G1_SOURCE_PROVENANCE": ("PASS", "34 root backup files intact; branch HEAD preserved"),
            "G2_RIGHTS_AND_LICENSE": ("PARTIAL", "Public financial filings used historically; commercial bank terms undefined"),
            "G3_INDEPENDENT_GOLD_EVAL": ("PARTIAL", "Prior checklist runs preserved; RL policy did not yet beat BM25 zero-wrong bar"),
            "G4_RUNNABLE_LOCAL_PIPELINE": ("PARTIAL", "Historic scripts preserved; lane on owner HOLD"),
            "G5_PRODUCTION_HOST_AND_TLS": ("NOT_STARTED", "HOLD — no active deployment"),
            "G6_SECURITY_GPHI_HYGIENE": ("PASS", "Preserved read-only"),
            "G7_UNIT_ECONOMICS_MEASURED": ("NOT_MEASURED", "Current 10k-doc run cost NOT MEASURED post-HOLD"),
            "G8_STAKEHOLDER_SIGN_OFF": ("OWNER_GATED", "Owner directive: HOLD"),
        },
        "revenue_blocker": "Owner HOLD; reopen only when video/contract lanes stabilize or CEO prioritizes bank demo.",
    },
]

# Plain-English 5-part CEO brief draft (Playbook §1). ZERO internal jargon allowed!
STAKEHOLDER_BRIEF = """# Portfolio Update Draft — Plain-English Summary (DO NOT SEND WITHOUT OWNER APPROVAL)

**Status:** Draft prepared on 29 December 2026 for owner review. Do not send externally without approval.

## 1. Video Content Intelligence & Search (Media Client)

- **Business Goal:** Help editorial and programming teams find exact scenes, track characters, analyze narrative mood, and draft length-exact episode synopses with clickable timecode citations.
- **Plain-English Method:** We built a shared, timestamp-accurate evidence store so one processing pass powers shot search, filtering, character/story links, and cited synopses. Missing attributes are explicitly marked unknown rather than guessed.
- **Verified Progress & Honest Gaps:** The local pipeline runs end-to-end on four authorized test videos (non-TV fixtures), passing taxonomy validation (100 test queries across 5 classes), deterministic three-valued filtering, local cache-hit re-runs, and sub-800 ms local query latency. **However, no real Hindi TV serial accuracy metric has been measured yet** — Recall, shot-boundary overlap, emotion agreement, language quality, editor time saved, and per-hour GPU indexing cost remain unmeasured until we receive authorized episodes and human-reviewed answer keys.
- **Next Steps to Sellable Pilot:** Run our next local multimodal iteration (audio segmentation, visual cues, multi-shot narrative links, and editor cut-list exports), then execute a measured pilot on approved episodes.
- **Decisions Needed:** (1) Cleared sample Hindi TV episodes, (2) a small human-graded relevance set, and (3) a dedicated compute budget separate from the shared GPU box.

## 2. Contract Extraction & Rights Review (Media Client)

- **Business Goal:** Digitize legacy media contracts so legal teams can verify key rights clauses and jump directly to the supporting page.
- **Verified Progress & Honest Gaps:** Twelve unique executed PDFs are verified (two duplicate copies removed from counts). The current live demo endpoint stays online. Accuracy against an independent human legal review has **not** been measured yet because the sample spreadsheet provided is an earlier engine output, not human-labeled ground truth.
- **Decisions Needed:** Approved vocabulary for the rights-type column and a human-reviewed evaluation sheet.

## 3. Creative Memory Prototype, Indic OCR, and Dataset Outreach

- **Creative Memory Prototype:** Local verification tests pass on synthetic fixtures, but no client requirements PDF or production data has arrived yet.
- **Open-License Indic OCR:** Restrictive-license bases were rejected in favor of fully open commercializable alternatives. A clean held-out benchmark and intern labeling packet are queued next.
- **Media/Music Dataset Outreach:** The research archive passed integrity checks and remains held for owner review before any outreach. Ten rights dimensions remain incomplete.
- **Financial Document Verification:** Preserved on hold per current portfolio priority.

*Note on readiness: None of the product lines above is claimed as production-ready or commercially complete until independent human-graded accuracy, rights clearance, and unit cost measurements are completed.*
"""


def lint_brief(text: str) -> list[dict]:
    hits = []
    for pat in BANNED_JARGON_PATTERNS:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            line_no = text.count("\n", 0, m.start()) + 1
            hits.append({"pattern": pat, "match": m.group(0), "line": line_no})
    return hits


def main() -> int:
    evaluated = []
    summary_counts = {"SELLABLE": 0, "NOT_SELLABLE": 0}
    gate_pass_totals = {g: 0 for g in GATES}

    for lane in LANES:
        gate_states = {}
        blocking = []
        pass_count = 0
        for g in GATES:
            status, detail = lane["gates"][g]
            gate_states[g] = {"status": status, "detail": detail}
            if status == "PASS":
                pass_count += 1
                gate_pass_totals[g] += 1
            else:
                blocking.append(f"{g}={status}")
        verdict = "SELLABLE" if pass_count == len(GATES) else "NOT_SELLABLE"
        summary_counts[verdict] += 1
        evaluated.append({
            "we_id": lane["we_id"],
            "project": lane["project"],
            "verdict": verdict,
            "gates_passed": pass_count,
            "gates_total": len(GATES),
            "blocking_gates": blocking,
            "revenue_blocker": lane["revenue_blocker"],
            "gates": gate_states,
        })

    BRIEF_MD.parent.mkdir(parents=True, exist_ok=True)
    BRIEF_MD.write_text(STAKEHOLDER_BRIEF, encoding="utf-8")
    lint_hits = lint_brief(STAKEHOLDER_BRIEF)

    now = datetime.now(IST).isoformat(timespec="seconds")
    payload = {
        "schema_version": "we-04-08-commercial-gates-v1",
        "generated_at": now,
        "standing_rule": "O-1253 (SELLABLE only when 8/8 gates PASS)",
        "verdict_counts": summary_counts,
        "gate_pass_totals": gate_pass_totals,
        "stakeholder_brief_path": str(BRIEF_MD),
        "stakeholder_brief_sha256": sha256_file(BRIEF_MD),
        "counterparty_jargon_lint": {
            "patterns_checked": len(BANNED_JARGON_PATTERNS),
            "hit_count": len(lint_hits),
            "passed": len(lint_hits) == 0,
            "hits": lint_hits,
        },
        "lanes": evaluated,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    md = [
        "# WE-04 / WE-08 Commercial & Production Gate Scorecard (2026-12-29)",
        "",
        f"- **Generated:** `{now}`",
        f"- **Commercial Verdict:** `{summary_counts['SELLABLE']} SELLABLE / {summary_counts['NOT_SELLABLE']} NOT_SELLABLE` (`O-1253`: 8/8 gates required)",
        f"- **Counterparty Jargon Lint:** `{'PASS' if not lint_hits else 'FAIL'}` (`{len(lint_hits)}` hits across `{len(BANNED_JARGON_PATTERNS)}` banned patterns) on `{BRIEF_MD}`",
        "",
        "| WE | Project | Passed | Verdict | Revenue Blocker |",
        "|---|---|---:|---|---|",
    ]
    for e in evaluated:
        md.append(
            f"| `{e['we_id']}` | {e['project']} | {e['gates_passed']}/{e['gates_total']} | "
            f"`{e['verdict']}` | {e['revenue_blocker']} |"
        )
    md.extend(["", "## Gate Matrix (G1..G8)", ""])
    header = "| WE | " + " | ".join(g.split("_")[0] for g in GATES) + " |"
    sep = "|---|" + "|".join("---" for _ in GATES) + "|"
    md.extend([header, sep])
    for e in evaluated:
        row = f"| `{e['we_id']}` | " + " | ".join(f"`{e['gates'][g]['status']}`" for g in GATES) + " |"
        md.append(row)
    md.extend([
        "",
        "Gate legend: `G1` Source Provenance, `G2` Rights & License, `G3` Independent Gold Eval, "
        "`G4` Runnable Local Pipeline, `G5` Production Host & TLS, `G6` Security/G-PHI Hygiene, "
        "`G7` Unit Economics Measured, `G8` Stakeholder Sign-Off.",
    ])
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")

    print(json.dumps({
        "ok": len(lint_hits) == 0,
        "verdict_counts": summary_counts,
        "jargon_lint_hits": len(lint_hits),
        "jargon_hits": lint_hits,
        "out_json": str(OUT_JSON),
        "out_json_sha256": sha256_file(OUT_JSON),
        "out_md": str(OUT_MD),
        "out_md_sha256": sha256_file(OUT_MD),
        "brief_md": str(BRIEF_MD),
        "brief_md_sha256": sha256_file(BRIEF_MD),
    }, indent=2))
    return 0 if len(lint_hits) == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
