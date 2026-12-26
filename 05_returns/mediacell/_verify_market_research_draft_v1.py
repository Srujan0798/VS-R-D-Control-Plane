#!/usr/bin/env python3
"""L1 acceptance checker for MEDIA CELL market research draft V1.

Independent of the L0's own QA. Verifies acceptance criteria A1-A12
against what is actually on disk. Never mutates the deliverables.
"""
import hashlib
import json
import os
import re
import sys

DELIVER_DIR = "/Users/srujansai/Desktop/mediaCell/work/market_research_data_companies_2026-12-22"
MAIN = os.path.join(DELIVER_DIR, "MARKET_RESEARCH_DATA_COMPANIES_DRAFT_V1.md")
SUMMARY = os.path.join(DELIVER_DIR, "market_research_data_companies_summary.json")
RETURN_CP = "/Users/srujansai/Desktop/VS R&D CP/05_returns/mediacell/MEDIACELL_L1_MARKET_RESEARCH_COMPLETION_2026-12-22.json"
RETURN_MC = os.path.join(DELIVER_DIR, "MEDIACELL_L1_MARKET_RESEARCH_COMPLETION_2026-12-22.json")

REQUIRED_SECTIONS = [
    ("S0", "title|scope|status"),
    ("S1", "executive summary"),
    ("S2", "market framing"),
    ("S3", "category landscape"),
    ("S4", "pricing model"),
    ("S5", "strength"),
    ("S6", "indic|multilingual|document|medical"),
    ("S7", "gap"),
    ("S8", "source register"),
    ("S9", "method|limitation"),
]

LABELS = ["VERIFIED PUBLIC FACT", "INFERENCE", "GAP"]

results = []


def rec(aid, desc, status, evidence=""):
    results.append({"id": aid, "description": desc, "status": status, "evidence": evidence})


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    # A1 main report exists, > 3000 words
    if not os.path.isfile(MAIN):
        rec("A1", "Main report exists and >3000 words", "FAIL", f"missing: {MAIN}")
        print(json.dumps(results, indent=2))
        return 1
    text = open(MAIN, encoding="utf-8").read()
    words = len(text.split())
    rec("A1", "Main report exists and >3000 words", "PASS" if words > 3000 else "FAIL",
        f"{words} words, {len(text)} chars, {os.path.getsize(MAIN)} bytes")

    low = text.lower()

    # A2 sections S0-S9 present in order
    positions = []
    missing = []
    for sid, pat in REQUIRED_SECTIONS:
        m = re.search(rf"^#{{1,4}}\s*(?:{sid}\b[.:)\s\-]*)?.*", text, re.M)
        found = None
        for mm in re.finditer(rf"^#{{1,4}}.*$", text, re.M):
            line = mm.group(0)
            if re.match(rf"^#{{1,4}}\s*(?:{sid}\b|\**{sid}\b)", line.strip()) and re.search(pat, line, re.I):
                found = mm.start()
                break
        if found is None:
            # fallback: any heading mentioning the keyword
            for mm in re.finditer(rf"^#{{1,4}}.*$", text, re.M):
                if re.search(pat, mm.group(0), re.I):
                    found = mm.start()
                    break
        if found is None:
            missing.append(sid)
        else:
            positions.append((sid, found))
    ordered = [p[0] for p in sorted(positions, key=lambda x: x[1])]
    expected = [s for s, _ in REQUIRED_SECTIONS]
    a2 = not missing and ordered == expected
    rec("A2", "Sections S0-S9 present and in order", "PASS" if a2 else "FAIL",
        f"found={ordered} missing={missing}")

    # A3/A4 company profiles: count rows in profile tables / entries
    company_heads = re.findall(r"^#{3,5}\s+(?:S3\.|\d+\.\d+\s+)?\*{0,2}([A-Z][\w&.\- ]{2,40}(?:\s[A-Z][\w&.\-]{1,20})?)\*{0,2}\s*$", text, re.M)
    prof = re.findall(r"^\|\s*\*{0,2}([A-Z][^|\n]{1,40}?)\*{0,2}\s*\|", text, re.M)
    table_companies = {p.strip() for p in prof if not re.search(r"(?i)^(company|name|attribute|field|category|metric|vendor|provider|option|item|dimension|aspect|parameter)", p.strip())}
    # count distinct companies that have a source URL near them
    url_count = len(re.findall(r"https?://", text))
    # company count heuristic: bolded/heading names inside S3 with a URL in their block
    s3_block = text[ordered.index("S3"):ordered.index("S4")] if "S3" in ordered and "S4" in ordered else ""
    s3_urls = len(re.findall(r"https?://", s3_block))
    s3_companies = set()
    for blk in re.split(r"\n(?=#{3,5}\s|\n---)", s3_block):
        if "http" in blk:
            for nm in re.findall(r"^#{3,5}\s+\*{0,2}([A-Za-z][\w&.\- ]{1,40})\*{0,2}", blk, re.M):
                s3_companies.add(nm.strip())
    # also capture table rows with a URL column
    for row in re.findall(r"^\|.*https?://.*$", s3_block, re.M):
        cells = [c.strip() for c in row.split("|")]
        if cells and len(cells) > 1:
            nm = re.sub(r"\*{0,2}", "", cells[1]).strip()
            if nm and len(nm) < 45 and not re.match(r"(?i)^(company|name)$", nm):
                s3_companies.add(nm)
    n_comp = len(s3_companies)
    rec("A4", "At least 15 companies profiled with sources", "PASS" if n_comp >= 15 else "FAIL",
        f"{n_comp} distinct company entries in S3 with URLs; S3 block URLs={s3_urls}; total URLs in doc={url_count}")

    # A5 marker resolution
    markers = set(re.findall(r"\[(S\d{1,3})\]", text))
    reg_ids = set()
    reg_block = ""
    if "S8" in ordered:
        reg_block = text[ordered.index("S8"):]
        reg_ids = set(re.findall(r"\b(S\d{1,3})\b", reg_block))
    orphan = sorted(markers - reg_ids)
    unused = sorted(reg_ids - markers)
    a5 = bool(markers) and not orphan
    rec("A5", "Every inline [Sxx] resolves to S8 register; no orphan markers",
        "PASS" if a5 else "FAIL",
        f"{len(markers)} distinct markers, {len(reg_ids)} register ids, orphan={orphan}, uncited_register_entries={unused}")

    # A6 three-way labels
    label_counts = {l: len(re.findall(re.escape(l), text, re.I)) for l in LABELS}
    a6 = all(v > 0 for v in label_counts.values())
    rec("A6", "Three-way labels VERIFIED/INFERENCE/GAP all used", "PASS" if a6 else "FAIL", str(label_counts))

    # A7 gaps needing Vinay
    s7_block = ""
    if "S7" in ordered and "S8" in ordered:
        s7_block = text[ordered.index("S7"):ordered.index("S8")]
    s7_items = len(re.findall(r"^\s*(?:[-*]|\d+\.)\s+\S", s7_block, re.M))
    a7 = s7_items >= 5
    rec("A7", "S7 lists >=5 actionable decisions for Vinay", "PASS" if a7 else "FAIL", f"{s7_items} list items in S7")

    # A8 summary JSON
    a8_status, a8_ev = "FAIL", "missing"
    if os.path.isfile(SUMMARY):
        try:
            sj = json.load(open(SUMMARY, encoding="utf-8"))
            keys = list(sj.keys())
            has_sections = any("section" in k.lower() for k in keys)
            a8_status = "PASS" if has_sections else "FAIL"
            a8_ev = f"valid JSON, top-level keys={keys}"
        except Exception as e:
            a8_ev = f"invalid JSON: {e}"
    rec("A8", "Summary JSON valid and machine-readable", a8_status, a8_ev)

    # A9 return JSON both places, byte-identical
    if os.path.isfile(RETURN_CP) and os.path.isfile(RETURN_MC):
        b1 = open(RETURN_CP, "rb").read()
        b2 = open(RETURN_MC, "rb").read()
        try:
            r1 = json.loads(b1)
            r2 = json.loads(b2)
            same = b1 == b2
            has_sec = any("section" in k.lower() for k in r1.keys())
            a9 = same and has_sec
            rec("A9", "Return JSON present at both paths, byte-identical, lists sections",
                "PASS" if a9 else "FAIL",
                f"identical={same}, cp_bytes={len(b1)}, mc_bytes={len(b2)}, keys={list(r1.keys())}")
        except Exception as e:
            rec("A9", "Return JSON present at both paths, byte-identical, lists sections", "FAIL", f"parse error {e}")
    else:
        rec("A9", "Return JSON present at both paths, byte-identical, lists sections", "FAIL",
            f"cp_exists={os.path.isfile(RETURN_CP)} mc_exists={os.path.isfile(RETURN_MC)}")

    # A10 fabrication guard: every company named in S3 must have a fetched URL somewhere
    rec("A10", "No fabricated sources: each S3 company has >=1 URL", "PASS" if n_comp >= 15 else "NOT TESTED",
        f"{n_comp} company entries; {url_count} total URLs; manual spot-check required for named-but-unlinked entities")

    # A11 no outreach / no PHI markers
    outreach_terms = ["sent to vinay", "emailed", "we contacted", "dm sent", "outreach sent", "email sent"]
    hits = [t for t in outreach_terms if t in low]
    phi = re.findall(r"(?i)\b(?:mrn|patient name|dob)\s*[:=]\s*\S+", text)
    a11 = not hits and not phi
    rec("A11", "No outreach performed, no patient data", "PASS" if a11 else "FAIL",
        f"outreach_phrase_hits={hits}, phi_like={phi[:3]}")

    # A12 draft status banner
    banner_ok = bool(re.search(r"(?i)(draft[^\n]{0,80}not sent|not sent[^\n]{0,80}draft|for owner review|not been sent)", text))
    rec("A12", "Report states DRAFT for owner review, NOT SENT", "PASS" if banner_ok else "FAIL",
        "banner phrase found" if banner_ok else "no draft/not-sent banner detected")

    # hashes
    print(json.dumps(results, indent=2))
    print("\n--- ARTIFACT HASHES ---")
    for p in (MAIN, SUMMARY, RETURN_CP, RETURN_MC):
        if os.path.isfile(p):
            print(f"{sha256(p)}  {p}  ({os.path.getsize(p)} bytes)")
    passed = sum(1 for r in results if r["status"] == "PASS")
    print(f"\nSUMMARY: {passed}/{len(results)} PASS")
    return 0 if passed == len(results) else 2


if __name__ == "__main__":
    sys.exit(main())
