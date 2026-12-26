#!/usr/bin/env python3
"""RR-C targeted repair-confirmation review — packet RR-2026-12-09-031 (round 2).

Read-only: sha256, json/csv parses, greps, find, cmp, difflib. No writes, no
network, no experiment, no model call. Run:

    python3 private/tmp/rr031/C_checks_rr031_repair.py

Exit 0 always (when it runs to completion); findings are carried in the
CHECKS/PASS/FAIL summary line and in each check's detail.
"""
import csv
import difflib
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RR = HERE                                        # private/tmp/rr031
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CP = os.path.expanduser("~/Desktop/VS R&D CP/05_returns/rag_rl")
PORT = os.path.expanduser("~/Desktop/VS R&D CP/01_portfolio")

RESULTS = []


def check(cid, name, ok, detail):
    ok = bool(ok)
    RESULTS.append((cid, name, ok, detail))
    print("%s %s | %s | %s" % (cid, "PASS" if ok else "FAIL", name, detail))


def read(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read()


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def sh(args, cwd=ROOT):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr)


def grep_lines(path, pattern):
    out = []
    try:
        for i, ln in enumerate(read(path).split("\n"), 1):
            if re.search(pattern, ln, re.I):
                out.append((i, ln))
    except OSError:
        pass
    return out


def rrp(name):
    return os.path.join(RR, name)


# ---------------------------------------------------------------- R01 hashes
EXPECTED = {
    "A_sources.md": "c57a5f087408c975108b2d9c569a9f3cc44c746ca0b1404bd045ff2f1bce7a65",
    "A_sources.json": "e08abd727042ffc25d976382203a3c6e279861ec587cf32ccb7e71ae147b3efe",
    "B_method_eval.md": "ea44ebb883c4f55183c3e5895f0869039f5226258ff195e16c46227c37dadece",
    "B_method_eval.json": "f9c96a01d62c7361782f1b798440bdb0049e81a0455d584a3981b70070c95283",
    "D_bank_product.md": "e8abc3e67f10d90a0795d55a997d02a6cc1ec808ae24b28d171e0a5a5b85301d",
    "DRAFT.integrated.md": "d7c1789e9dc152a9fb22b1d279652312294dca897e279ea04798808d2f466218",
    "LEAD.mental_model.md": "f3a02927b12df0195e229eb6b4e5310332a95740be275d93d440a7cdbc22f242",
    "LEAD.verifications.md": "f54f384c1cfbf27f7f4a28c7e027bb53cbeb6b373420a796359c89a18991a291",
    "LEAD.role_A_execution_history.md": "07233b6348d715b69e661fef5c880853ff57d7920a940d82d3a3c98cd9fc74bd",
    "LEAD.role_B_execution_history.md": "47ef6c91f3144b7e73bbd42b4ec13f10d65fe6fc2b10155c136667112625ba0a",
    "LEAD.role_C_execution_history.md": "6ce4c1f27ad2a8e2a3f856607ddab8fa8c21f305d2859e12dc9aa710ebcdb207",
    "LEAD.sealed-baseline.sha256": "24a3d3a7c0a5e3c0e3e4f41bfbee99b79c9507b1a03b7a4caedaa4b2324067b1",
    "A_sources.build2.md": "05c926e12b90fd4ce665324791a5cf083ca0424f4f5ca6f5caca21c0cd3fe2a3",
    "A_sources.build2.json": "8016b9ae358cf52ff0714ad1e9cdd8ceaeca199832e9968c38e5fb3bbfea80f7",
}
hash_bad = []
for fn, want in EXPECTED.items():
    got = sha256(rrp(fn))
    if got != want:
        hash_bad.append("%s: want %s.. got %s.." % (fn, want[:12], got[:12]))
prep = {
    os.path.join(ROOT, "private/tmp/rr031_lead_prep_section5.md"):
        "2f9b08a45aee2869af5eab666cb4c442ec75923d213e644d059e8cafb29c2cc5",
    os.path.join(ROOT, "private/tmp/rr031_lead_prep_section5b.md"):
        "07275cc8dce34abd77db8e6af985ab8cb38e2eb556deff2f11b881cceb917995",
    os.path.join(ROOT, "private/tmp/rr031_lead_prep_section5c.md"):
        "6d6260742a84d0d92d7bc9eaed5d78c2a7d227acb3c2376248e9260a2d8ff095",
    os.path.join(ROOT, "private/tmp/rr031_seal.sh"):
        "973a6b1282f67f5dae72ad1d8e3150406236d1774afba8ec609d86378b9dec95",
}
for p, want in prep.items():
    if not os.path.exists(p) or sha256(p) != want:
        hash_bad.append("%s: missing or moved" % os.path.basename(p))
check("R01", "every reviewed artefact hashes to the value this verdict is issued on",
      not hash_bad, "14 packet files + 3 prep files + seal script re-hashed; mismatches=%s"
      % (hash_bad or "none"))

# ------------------------------------------------- R02 round-1 files preserved
r1_bad = []
for a, b in [("C_checks_rr031.py", "C_checks_rr031.round1.py"),
             ("C_review.md", "C_review.round1.md"),
             ("C_review.json", "C_review.round1.json")]:
    rc, _ = sh(["cmp", "-s", rrp(a), rrp(b)])
    if rc != 0:
        r1_bad.append("%s differs from its .round1. archive" % a)
r1_want = {
    "C_checks_rr031.round1.py": "ef90873eb49c7af0fe823bfe15bfe8eb5258af094cd5cb1e6d6b2fd06139acbf",
    "C_review.round1.md": "4c671cc707623748419fc4e5789f2ba09d2e0b8abe96650ebdd8f58655da65da",
    "C_review.round1.json": "1f973dcbfae5b4e9699f886a0ded7502b7701daa3dc0243cba3c614f50ffba4d",
}
for fn, want in r1_want.items():
    if sha256(rrp(fn)) != want:
        r1_bad.append("%s hash moved" % fn)
check("R02", "round-1 deliverables and their .round1. archives are byte-identical",
      not r1_bad, "3 cmp pairs clean; archives at %s; problems=%s"
      % ("ef90873e/4c671cc7/1f973dcb", r1_bad or "none"))

# --------------------------------------------------- R03 pre-repair archives
pr_want = {
    "A_sources.pre-repair.md": "d880aecafd64183cb672125afe08cc522a0853f45306cfba0f9ad7cc60c45e7e",
    "A_sources.pre-repair.json": "8d999ef541310bc1aaa8b8808d0b89247562f4641a3018b57de1e201b120485e",
    "B_method_eval.pre-repair.md": "08d1635af28a375f7bd686e0ac39685424caa3ac216e2d4b256e568e6305ce86",
    "B_method_eval.pre-repair.json": "a5921a88212928152d9d10500abf4e600f95794f3e08d76058018d16aecb6b54",
    "D_bank_product.pre-repair.md": "72df82b475bb6cce74ad7fc34e9a238519b22e220db7ee86cdd79ff82833a61c",
}
pr_bad = [fn for fn, want in pr_want.items() if sha256(rrp(fn)) != want]
check("R03", "the five pre-repair role archives are byte-identical to what round 1 recorded",
      not pr_bad, "5 archives re-hashed against round-1 records; problems=%s" % (pr_bad or "none"))

# ------------------------------------------------------ R04 sealed baseline
rc, out = sh(["shasum", "-a", "256", "-c", rrp("LEAD.sealed-baseline.sha256")])
ok_n, fail_n = out.count(": OK"), out.count("FAILED")
check("R04", "LEAD.sealed-baseline.sha256 verifies from the repo root",
      rc == 0 and ok_n == 8 and fail_n == 0, "%d OK, %d FAILED, rc=%d" % (ok_n, fail_n, rc))

# -------------------------------------------------------- R05 freeze manifests
frz = []
for m, want in [(os.path.join(ROOT, "private/boss/engine-freeze-v18-2026-12-06.sha256"), 9),
                (os.path.join(ROOT, "private/boss/keys-freeze-2026-12-03.sha256"), 12)]:
    rc, out = sh(["shasum", "-a", "256", "-c", m])
    frz.append((os.path.basename(m), out.count(": OK"), out.count("FAILED"), rc, want))
rc, out = sh(["shasum", "-a", "256", "-c", "cheaper_ranker_pools.sha256"],
             cwd=os.path.join(ROOT, "private/experiment/n2"))
frz.append(("cheaper_ranker_pools.sha256", out.count(": OK"), out.count("FAILED"), rc, 54))
frz_bad = [f for f in frz if f[1] != f[4] or f[2] != 0 or f[3] != 0]
check("R05", "the three freeze manifests verify unchanged (engine 9 / keys 12 / pools 54)",
      not frz_bad, "; ".join("%s=%d OK" % (f[0], f[1]) for f in frz) +
      ("; problems=%s" % frz_bad if frz_bad else ""))

# ----------------------------------------------------- R06 sealed returns + CP
ret_want = {
    "RETURN.rr-2026-12-08-027.md": "df1ac6934126736a02d82132256ea92aa83ac9473857d8c0eccabdc1178f778a",
    "RETURN.rr-2026-12-08-028.md": "3cafac6eb4645805c9131371972d33f9ffeb81dc4be5e469d804d822046ae181",
    "RETURN.rr-2026-12-09-029.md": "61e05078eba343fad0db381682bf8e9826e070e6d3eb9ef86a313586a0d88986",
    "RETURN.rr-2026-12-09-030.md": "9e8c73887f59325e25bfc5c7a69036e15bf744eb339ced13d59130d52e19dbda",
}
ret_bad = [fn for fn, want in ret_want.items()
           if sha256(os.path.join(ROOT, "experiment", fn)) != want]
cmp_bad = []
for a, b in [("RETURN.rr-2026-12-08-027.md", "RR-2026-12-08-027_return.md"),
             ("RETURN.rr-2026-12-08-028.md", "RR-2026-12-08-028_return.md"),
             ("RETURN.rr-2026-12-09-029.md", "RR-2026-12-09-029_return.md"),
             ("RETURN.rr-2026-12-09-030.md", "RR-2026-12-09-030_return.md")]:
    rc, _ = sh(["cmp", "-s", os.path.join(ROOT, "experiment", a), os.path.join(CP, b)])
    if rc != 0:
        cmp_bad.append(a)
check("R06", "the four sealed returns are unchanged and cmp-clean against their CP copies",
      not ret_bad and not cmp_bad,
      "4 shas match (027 df1ac693, 028 3cafac6e, 029 61e05078, 030 9e8c7388); "
      "cp_cmp_problems=%s" % (cmp_bad or "none"))

# ------------------------------------------------ R07 sources the draft quotes
SRC = {
    "_inbox_from_L1/RR-2026-12-09-031.json":
        "94ffba402034ac5f6a362edff7becd377c6f221814c3884ef47d72f366813576",
    "_inbox_from_L1/2026-12-09_meeting_vinay_006.json":
        "00e7cea39a0001ef7d0aea0b8a57457c20fcbb99d4d400243c12e8cbd476e559",
    "_inbox_from_L1/2026-12-09_sync_setup_evals_bank_transcript.md":
        "d7c872b5bdd84d88a1fe8c37cc3bbd942caab97a504ed88c6af75a518fb79d63",
    "SEND_TO_VINAY/RAGRL - Checklist coverage - 2026-12-07.csv":
        "2311ed1ca3b4ab3e42b3a47b172ebb384ba1de955f9845b7c6dcafc881c3dd59",
    "harness/EXPERIMENTS.md":
        "fc1570face35edacd935b0db99a30267c93487793e2171f3103df10bfe34cbe1",
    "experiment/PREREG.rr-l17.2026-12-06.md":
        "0ac6d727c017f5a5c3253b4e97e28af9186988bf9ad9e9410605c7cb4bbb16ce",
    "engine/run_checklist.py":
        "87368b4daf1bc270381c038fe80ca0bec24c799d1e8e2a64fb06027c909f6c1b",
    "experiment/RESULTS.timing3.2026-11-18.md":
        "61880072128c5e458dc4333be68d7299e8c9f183a26c99c7da168375dd0ff825",
    "experiment/PREREG.timing3.2026-11-18.md":
        "6cb9e4ef0af1f4fa68490bc93a076c87804a5c1eaeae3a963997730a14d00693",
}
draft_txt = read(rrp("DRAFT.integrated.md"))
src_bad = []
for rel, want in SRC.items():
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p) or sha256(p) != want:
        src_bad.append("%s disk mismatch" % rel)
    if want not in draft_txt:
        src_bad.append("%s sha not quoted in draft" % rel)
check("R07", "every source file the draft quotes re-hashes to the quoted sha256",
      not src_bad, "9 sources re-hashed and cross-quoted; problems=%s" % (src_bad or "none"))

# --------------------------------------------- R08 D1 bounded negative + verdict
a_md = read(rrp("A_sources.md"))
a_json_txt = read(rrp("A_sources.json"))
A_json = json.loads(a_json_txt)
abs_hits = [p for p in ["found anywhere on this machine", "found nowhere",
                        "no copy exists anywhere", "exists nowhere"]
            if p in a_md.lower() or p in a_json_txt.lower()]
d1_ok = (not abs_hits
         and "within RR-A's declared search coverage" in a_md
         and "playwright-mcp" in a_md and ".agentsroom" in a_md and "Machina" in a_md
         and "bounded negative" in a_md
         and "declared search coverage" in read(rrp("D_bank_product.md")))
phase_problems = []
for ph in A_json.get("phases", []):
    if ph.get("local_path") or ph.get("sha256") or ph.get("title"):
        phase_problems.append(str(ph))
    if ph.get("receipt_proven") is not False:
        phase_problems.append("phase %s receipt_proven not false" % ph.get("phase"))
d1_ok = d1_ok and (A_json.get("verdict") == "SOURCE_MISSING"
                   and len(A_json.get("phases", [])) == 4 and not phase_problems
                   and bool(A_json.get("coverage_bounds")))
check("R08", "D1 applied: A's negative is bounded to its declared coverage; verdict/coverage intact",
      d1_ok, "absolute phrases=%s; bounded phrase present=%s; unswept bounds (playwright-mcp/.agentsroom/"
      "Machina) present=%s; verdict=%s; phases=%d; fabrications=%s; coverage_bounds=%d"
      % (abs_hits or "none", "within RR-A's declared search coverage" in a_md,
         all(t in a_md for t in ["playwright-mcp", ".agentsroom", "Machina"]),
         A_json.get("verdict"), len(A_json.get("phases", [])), phase_problems or "none",
         len(A_json.get("coverage_bounds", []))))

# ------------------------------------------- R09 D2 as-of form in A and draft
a_lines = a_md.split("\n")
cell1 = next((l for l in a_lines if "COMMERCIALIZATION_NEXT_2026-12-08.md" in l), "")
cell2 = next((l for l in a_lines if "METHOD_EVOLUTION_AND_COMMERCIALIZATION" in l), "")
d2 = {
    "A md cell1 stamped": all(t in cell1 for t in
                              ["56150b7bdf2ef9d9dda626c7279982c2dfb2f10f7f2ac6f88d23b1aa7a068072",
                               "02:13:59", "re-hash before quoting"]),
    "A md cell2 as-of stamped": all(t in cell2 for t in
                                    ["22c224cdcb01e42a4bda17f27585a74f7b5301bea52e7eb63edb5b57da40eaaf",
                                     "02:33:46", "re-hash before quoting", "05:39:46"]),
    "A md does not carry f29ce8a6": "f29ce8a6" not in a_md,
    "A json carries both stamps + drift value": all(
        t in a_json_txt for t in ["56150b7b", "22c224cd", "re-hash before quoting",
                                  "f29ce8a67dfc7d3f6641a450d51d90faa9d59ddba21d330bf641b98d311759ad",
                                  "05:39:46"]),
    "draft 02:13:59/02:33:46 stamps": all(t in draft_txt for t in ["02:13:59", "02:33:46",
                                                                   "re-hash before quoting"]),
    "draft records 05:39:46 rewrite + value": all(
        t in draft_txt for t in ["05:39:46",
                                 "f29ce8a67dfc7d3f6641a450d51d90faa9d59ddba21d330bf641b98d311759ad"]),
}
d2_bad = [k for k, v in d2.items() if not v]
check("R09", "D2 applied as the as-of form: both A cells stamped, drift declared, draft matches the files",
      not d2_bad, "sub-assertions=%d/%d hold; failures=%s"
      % (len(d2) - len(d2_bad), len(d2), d2_bad or "none"))

# --------------------------------------------------------- R10 D3 count
import pathlib
agentic = os.path.join(ROOT, "research_notes/Agentic retrieval startup opportunity")
n_top = sum(1 for p in pathlib.Path(agentic).iterdir() if p.is_file())
n_entries = sum(1 for p in pathlib.Path(agentic).iterdir())
n_tree = sum(1 for p in pathlib.Path(agentic).rglob("*") if p.is_file())
count_claims = [(e.get("path", ""), e.get("files")) for e in A_json.get("nearest_not_phase", [])
                if e.get("files")]
count_bad = []
for pth, claim in count_claims:
    if "Agentic" in pth:
        if claim != n_top:
            count_bad.append("A claims %s for Agentic; disk top-level files=%d" % (claim, n_top))
    elif "Amortized" in pth:
        ari = os.path.join(ROOT, "research_notes/Amortized Reasoning Index")
        n_ari = sum(1 for p in pathlib.Path(ari).iterdir() if p.is_file())
        if claim != n_ari:
            count_bad.append("A claims %s for ARI; disk=%d" % (claim, n_ari))
d3_ok = ("22 top-level files" in a_md and "22 top-level files" in a_json_txt
         and "26 files in the tree" in a_md and not count_bad)
check("R10", "D3 applied: the Agentic count reproduces from disk and is stated with its basis",
      d3_ok, "find-equivalent recount: top=%d, entries=%d, tree=%d; A states 22 top-level + 26 in tree=%s; "
      "count mismatches=%s" % (n_top, n_entries, n_tree,
                               ("22 top-level files" in a_md and "26 files in the tree" in a_md),
                               count_bad or "none"))

# ------------------------------------------------- R11 D4 nine no longer credited
B_TXT = read(rrp("B_method_eval.md")) + read(rrp("B_method_eval.json"))
NINE = [
    ("three freeze manifests", r"three freeze\s+manifests"),
    ("result schema", r"result.schema"),
    ("figure equality after normalisation", r"normalis|figure equality"),
    ("refusal display order as a check", r"refusal-first ordering|refusals displayed before"),
    ("zero answers = PASS", r"zero answers"),
    ("import scan", r"import scan"),
    ("sentence-scoped co-occurrence", r"sentence-scoped|co-occurrence"),
    ("April 2025 specifics", r"April 2025"),
    ("timing numbers (1,939.376 etc.)", r"1,939\.376"),
]
in_b = [label for label, pat in NINE if re.search(pat, B_TXT, re.I)]
MARKERS = ["not encoded", "not sourced", "not from role b", "not part of role b", "does not carry",
           "does not enforce", "no machine predicate", "open item", "design intent", "our rule",
           "recorded here as", "inference", "rr-027", "rr-030", "experiments.md", "results.",
           "prereg.", "runbook", "verifications", "sealed", "carried forward", "re-read",
           "no on-disk", "no such branch", "vacuously", "closest encoded gate", "not the three",
           "b04 freezes the key and the document manifest", "credited to role b's map that the",
           "either carries its gate id", "not encoded as predicates"]
draft_lines = draft_txt.split("\n")


def marker_window(i):
    """Table rows: the row plus neighbours (cells are single-line). Prose: the
    whole paragraph, so an attribution stated at the paragraph's head counts."""
    ln = draft_lines[i]
    if ln.lstrip().startswith("|"):
        return " ".join(draft_lines[max(0, i - 1):i + 2]).lower()
    s = i
    while s > 0 and draft_lines[s - 1].strip():
        s -= 1
    e = i
    while e + 1 < len(draft_lines) and draft_lines[e + 1].strip():
        e += 1
    return " ".join(draft_lines[s:e + 1]).lower()


unmarked = []
for label, pat in NINE:
    hits = [i for i, ln in enumerate(draft_lines) if re.search(pat, ln, re.I)]
    for i in hits:
        window = marker_window(i)
        if not any(m in window for m in MARKERS):
            unmarked.append("%s at draft line %d: %s" % (label, i + 1, draft_lines[i][:90]))
check("R11", "D4 applied: none of the nine commitments is still credited to role B's map",
      not in_b and not unmarked,
      "nine needles absent from both B files=%s; draft lines without a not-encoded/source marker=%s"
      % (not in_b, unmarked or "none"))

# ---------------------------------------------------------- R12 D5 count prose
rb_txt = read(rrp("LEAD.role_B_execution_history.md"))
d5_ok = ("only after three failed" not in rb_txt
         and re.search(r"five attempts", rb_txt, re.I) is not None
         and rb_txt.count("| 0 |") >= 1 and "| 5 |" in rb_txt
         and "produced no artefact" in rb_txt)
check("R12", "D5 applied: role-B prose matches the table (five non-producing sessions, sixth delivered)",
      d5_ok, "'only after three failed' absent=%s; 'five attempts' present=%s; table rows 0 and 5 "
      "present=%s; 'produced no artefact' present=%s"
      % ("only after three failed" not in rb_txt,
         re.search(r"five attempts", rb_txt, re.I) is not None,
         rb_txt.count("| 0 |") >= 1 and "| 5 |" in rb_txt, "produced no artefact" in rb_txt))

# ------------------------------------------------------------ R13 D6 pointers
line77 = a_lines[76] if len(a_lines) >= 76 else ""
ptr_lines = [l for l in a_lines if "22/260" in l or "42/260" in l]
ptr_ok = bool(ptr_lines) and all(
    re.search(r"[0-9a-f]{64}", l) for l in ptr_lines) and \
    "2311ed1ca3b4ab3e42b3a47b172ebb384ba1de955f9845b7c6dcafc881c3dd59" in a_md and \
    "94ffba402034ac5f6a362edff7becd377c6f221814c3884ef47d72f366813576" in a_md and \
    "df1ac6934126736a02d82132256ea92aa83ac9473857d8c0eccabdc1178f778a" in a_md and \
    "61e05078eba343fad0db381682bf8e9826e070e6d3eb9ef86a313586a0d88986" in a_md
check("R13", "D6 applied: every 22/260–42/260 line in A carries an inline path+sha pointer",
      ptr_ok, "%d figure line(s) in A; all carry a 64-hex pointer=%s; CSV/packet/RR-027/RR-029 shas "
      "present in A=%s" % (len(ptr_lines), all(re.search(r"[0-9a-f]{64}", l) for l in ptr_lines),
                           all(s in a_md for s in
                               ["2311ed1ca3b4ab3e42b3a47b172ebb384ba1de955f9845b7c6dcafc881c3dd59",
                                "94ffba402034ac5f6a362edff7becd377c6f221814c3884ef47d72f366813576"])))

# ------------------------------------------------------ R14/R15 B pair integrity
bj = json.loads(read(rrp("B_method_eval.json")))
checks_b = bj.get("checks", [])
ids = [c.get("id") for c in checks_b]
fields = ["id", "name", "predicate", "evidence_source", "pass_condition", "stop_condition"]
field_bad = [c.get("id") for c in checks_b if any(f not in c for f in fields)]
r14_ok = (len(checks_b) == 15 and ids == ["B%02d" % i for i in range(1, 16)]
          and not field_bad and bj.get("check_count") == 15)
check("R14", "B JSON parses: exactly 15 checks, ids B01–B15 in order, all six fields present",
      r14_ok, "n=%d, ids_ok=%s, missing_fields=%s, check_count=%s"
      % (len(checks_b), ids == ["B%02d" % i for i in range(1, 16)], field_bad or "none",
         bj.get("check_count")))

b_md_txt = read(rrp("B_method_eval.md"))
md_rows = []
for ln in b_md_txt.split("\n"):
    m = re.match(r"^\|\s*(B\d\d)\s*·\s*`([^`]+)`\s*\|\s*`(.*)`\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*$", ln)
    if m:
        md_rows.append(m.groups())
drift = []
if len(md_rows) != 15:
    drift.append("table rows=%d" % len(md_rows))
for idx, (rid, rname, rpred, rpass, rstop) in enumerate(md_rows):
    if idx >= len(checks_b):
        drift.append("%s: no JSON counterpart" % rid)
        continue
    c = checks_b[idx]
    if c["id"] != rid:
        drift.append("%s vs %s" % (rid, c["id"]))
    if c["predicate"].strip() != rpred.strip():
        drift.append("%s predicate" % rid)
    if c["pass_condition"].strip() != rpass.strip():
        drift.append("%s pass" % rid)
    if c["stop_condition"].strip() != rstop.strip():
        drift.append("%s stop" % rid)
check("R15", "B markdown gate table is byte-identical to the B JSON predicate/pass/stop cells",
      not drift, "%d rows parsed; drift=%s" % (len(md_rows), drift or "none"))

# ------------------------------------------ R16 B/D changes are pointer-only
HEX = re.compile(r"\b[0-9a-f]{64}\b")


def strip_hex(s):
    return HEX.sub("SHA", s)


ptr_bad = []
ptr_report = []
for cur, pre in [("B_method_eval.md", "B_method_eval.pre-repair.md"),
                 ("B_method_eval.json", "B_method_eval.pre-repair.json"),
                 ("D_bank_product.md", "D_bank_product.pre-repair.md")]:
    a = read(rrp(pre)).split("\n")
    b = read(rrp(cur)).split("\n")
    sm = difflib.SequenceMatcher(None, a, b)
    changed = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        changed += (i2 - i1) + (j2 - j1)
        left, right = "\n".join(a[i1:i2]), "\n".join(b[j1:j2])
        if strip_hex(left) != strip_hex(right):
            ptr_bad.append("%s: non-pointer change at pre-repair line %d (%s)" % (cur, i1 + 1, tag))
    ptr_report.append("%s: %d changed line(s)" % (cur, changed))
check("R16", "role B and role D differ from their pre-repair archives only by sha256 pointer values",
      not ptr_bad, "; ".join(ptr_report) + "; non-pointer changes=%s" % (ptr_bad or "none"))

# --------------------------------------------- R17 draft cross-reference freshness
# Hashes that must never appear as live pointers (superseded role outputs).
NEVER_LIVE = ["c5af2bd5d911288ab812b768c1911e06777f3f000f7d76f00163e804720e33bf",
              "f959d8574c2eb9790cc8b6a5841ad7df9a9721479d109be65463e81256b53085",
              "d7a23dc2", "8770a5a2", "22ed963a", "bfd475c1"]
# Pre-repair archive identities: legitimate only inside a paragraph that says so.
ARCHIVE_ONLY = ["d880aecafd64183cb672125afe08cc522a0853f45306cfba0f9ad7cc60c45e7e",
                "8d999ef541310bc1aaa8b8808d0b89247562f4641a3018b57de1e201b120485e"]


def paragraphs(txt):
    return [p for p in re.split(r"\n\s*\n", txt) if p.strip()]


xref_bad = []
for want in [EXPECTED["A_sources.md"], EXPECTED["A_sources.json"],
             EXPECTED["B_method_eval.md"], EXPECTED["B_method_eval.json"],
             EXPECTED["D_bank_product.md"]]:
    if want not in draft_txt:
        xref_bad.append("draft does not quote %s.." % want[:12])
for stale in NEVER_LIVE:
    if stale in draft_txt:
        xref_bad.append("draft still quotes superseded %s.." % stale[:12])
for stale in ARCHIVE_ONLY:
    for para in paragraphs(draft_txt):
        if stale in para and "pre-repair" not in para.lower():
            xref_bad.append("draft quotes archive hash %s.. outside a pre-repair context"
                            % stale[:12])
for fn, needs in [("B_method_eval.md", [EXPECTED["A_sources.md"]]),
                  ("B_method_eval.json", [EXPECTED["A_sources.md"]]),
                  ("D_bank_product.md", [EXPECTED["A_sources.md"]])]:
    t = read(rrp(fn))
    for n in needs:
        if n not in t:
            xref_bad.append("%s missing current pointer %s.." % (fn, n[:12]))
    for stale in NEVER_LIVE[:2] + ["d880aeca"]:
        if stale in t:
            xref_bad.append("%s still carries superseded pointer %s.." % (fn, stale[:12]))
check("R17", "the draft and the B/D pair quote the current A/B/D hashes and no superseded ones",
      not xref_bad, "current hashes quoted, superseded absent; problems=%s" % (xref_bad or "none"))

# ------------------------------------------------------------ R18 bank boundary
d_txt = read(rrp("D_bank_product.md"))
b_txt = b_md_txt
comm_bad = []
for fn, txt in [("DRAFT.integrated.md", draft_txt), ("D_bank_product.md", d_txt),
                ("B_method_eval.md", b_txt)]:
    for i, ln in enumerate(txt.split("\n"), 1):
        low = ln.lower()
        if re.search(r"\b(pilot will|we will deliver|we have a client|client agreed|readiness is|"
                     r"procurement (started|underway)|revenue of|priced at|will launch on|"
                     r"contract signed|commitment to deliver)\b", low):
            comm_bad.append("%s:%d: %s" % (fn, i, ln[:90]))
no_demo = all(("no demo has been scheduled" in t) or ("no new demo is scheduled" in t)
              or ("No new demo is scheduled" in t) for t in [d_txt, draft_txt, b_txt])
named_bank = []
for fn, txt in [("DRAFT.integrated.md", draft_txt), ("D_bank_product.md", d_txt)]:
    for i, ln in enumerate(txt.split("\n"), 1):
        low = ln.lower()
        if re.search(r"\b(bank of india|hdfc|icici|sbi|axis|kotak)\b", low) and \
                not any(t in low for t in ["unnamed", "stored room", "development room", "benchmark"]):
            named_bank.append("%s:%d" % (fn, i))
sg_ok = (re.search(r"one demo, shown and liked", draft_txt, re.I) is not None
         and re.search(r"liked Singapore demo", draft_txt, re.I) is not None
         and re.search(r"unnamed large bank", draft_txt, re.I) is not None)
check("R18", "bank boundary held: unnamed bank, one liked earlier Singapore demo, no new demo, "
      "no readiness/revenue/price/date/procurement claim",
      not comm_bad and no_demo and not named_bank and sg_ok,
      "commitment-claim violations=%s; no-demo statement in D+draft+B=%s; named-bank hits=%s; "
      "unnamed-bank + one-liked-Singapore-demo statements=%s"
      % (comm_bad or "none", no_demo, named_bank or "none", sg_ok))

# ------------------------------------------- R19 rates / 60+ / all-correct
cov_files = ["A_sources.md", "A_sources.json", "B_method_eval.md", "B_method_eval.json",
             "D_bank_product.md", "DRAFT.integrated.md"]
rate_bad = []
for fn in cov_files:
    for i, ln in grep_lines(rrp(fn), r"\b\d+(\.\d+)?\s*%|\b60\+|\bpercent correct|\ball correct\b|\ball-correct\b"):
        if any(t in ln.lower() for t in ["no 60", "no all", "no accuracy", "not contain", "no exact",
                                         "never", "forbidden", "prohibition", "no percent",
                                         "no coverage number", "no general", "no a trained",
                                         "carries no", "no coverage-promise"]):
            continue
        rate_bad.append("%s:%d: %s" % (fn, i, ln[:100]))
    for i, ln in grep_lines(rrp(fn), r"70\.1%|83\.3%"):
        rate_bad.append("%s:%d: %s" % (fn, i, ln[:100]))
check("R19", "no rate, percentage, 60+ or all-correct claim outside an explicit prohibition",
      not rate_bad, "hits=%s" % (rate_bad or "none"))

# ------------------------------------------- R20 22/260 + 42/260 sidecar + CSV
csv_path = os.path.join(ROOT, "SEND_TO_VINAY/RAGRL - Checklist coverage - 2026-12-07.csv")
with open(csv_path, newline="") as f:
    rows = list(csv.reader(f))
total = rows[-1]
tv = list(map(int, total[-4:]))
csv_ok = (total[0] == "TOTAL (13 companies)" and tv == [22, 29, 53, 156]
          and sum(tv) == 260 and len(rows) - 2 == 13)
cov_bad = []
for fn in cov_files:
    txt = read(rrp(fn))
    has22 = ("22/260" in txt) or ("22 of 260" in txt)
    has42 = ("42/260" in txt) or ("42 of 260" in txt)
    if fn not in ("A_sources.json",) and not has22:
        cov_bad.append("%s: no 22-of-260 statement" % fn)
    if has42 and not re.search(r"42(?:/| of )260[^.\n]{0,90}sidecar|sidecar[^.\n]{0,90}42(?:/| of )260",
                               txt, re.I):
        cov_bad.append("%s: 42/260 not labelled sidecar" % fn)
check("R20", "22/260 in force everywhere; 42/260 only ever as the unadopted sidecar; CSV TOTAL reproduces",
      csv_ok and not cov_bad,
      "CSV TOTAL=%s sum=%d companies=%d; coverage violations=%s"
      % (tv, sum(tv), len(rows) - 2, cov_bad or "none"))

# ------------------------------------------------------------ R21 nothing ranked
rank_bad = []
for fn, txt in [("D_bank_product.md", d_txt), ("DRAFT.integrated.md", draft_txt)]:
    for i, ln in enumerate(txt.split("\n"), 1):
        if re.search(r"\btop three\b|\bwe recommend (phase|idea)|best three|our top ", ln, re.I):
            rank_bad.append("%s:%d: %s" % (fn, i, ln[:90]))
        if re.search(r"\brank(ed|ing)? (the |our )?(phases|ideas|directions)\b", ln, re.I) and \
                not re.search(r"no |not |nothing|cannot|without|only if|unranked|do not|rank nothing",
                              ln, re.I):
            rank_bad.append("%s:%d: %s" % (fn, i, ln[:90]))
check("R21", "nothing ranked: no top-three and no ranking/synthesis of phase content in D or the draft",
      not rank_bad, "violations=%s" % (rank_bad or "none"))

# ------------------------------------------- R22 §7 pending/non-self-approval, §9
# NB: split on the exact heading line — a plain "## 7." substring also matches
# inside "### 7.1" and would truncate the section before its first subsection.
m7 = re.search(r"^## 7\..*?(?=^## 8\.)", draft_txt, re.S | re.M)
sec7 = m7.group(0) if m7 else ""
sec7_norm = re.sub(r"\s+", " ", sec7)
s7_ok = ("VERIFIED or REJECTED" in sec7_norm
         and re.search(r"No role approves its own candidate", sec7_norm, re.I) is not None
         and "First pass — REJECTED" in sec7_norm
         and "`private/tmp/rr031/C_review.md`" in sec7_norm
         and "4c671cc707623748419fc4e5789f2ba09d2e0b8abe96650ebdd8f58655da65da" in sec7_norm
         and "rejection conditions were adjudicated NOT triggered" in sec7_norm)
m9 = re.search(r"^## 9\..*?(?=^## 10\.)", draft_txt, re.S | re.M)
sec9 = m9.group(0) if m9 else ""
s9_ok = ("Protocol L" in sec9 and "Protocol C" in sec9 and "not started here" in sec9)
trial_hits = []
for m in re.finditer(r"trial (?:has )?started|trial started|demo has been scheduled|we started a|"
                     r"started a (?:pilot|trial|demo)", draft_txt, re.I):
    pre = draft_txt[max(0, m.start() - 25):m.start()].lower()
    post = draft_txt[m.end():m.end() + 40].lower()
    if re.search(r"\b(no|not|never|without|if|before|until)\b[^.]{0,20}$", pre) or \
            re.search(r"^\s*(and all|,|\.|—)", post) or "no demo" in pre or "not started" in post:
        continue
    trial_hits.append(draft_txt[max(0, m.start() - 60):m.end() + 40].replace("\n", " "))
check("R22", "§7 records the first-pass REJECTED verdict and the non-self-approval rule; "
      "§9 protocols marked not started; no affirmative trial-started claim",
      s7_ok and s9_ok and not trial_hits,
      "§7 verdict-record+self-approval+round-1 sha=%s; §9 Protocol L/C not-started=%s; "
      "affirmative trial-started claims=%s" % (s7_ok, s9_ok, trial_hits or "none"))

# ------------------------------------------------------ R23 disclosures intact
rc_hist = read(rrp("LEAD.role_C_execution_history.md"))
disc = {
    "role-B five attempts": "five attempts" in draft_txt,
    "role-B three observed states": ("three distinct" in draft_txt or "three states" in draft_txt),
    "role-B stale reported hash 02535daa": "02535daa" in draft_txt,
    "role-A late build2 + 02:36": "A_sources.build2.md" in draft_txt and "02:36" in draft_txt,
    "role-C five attempts, first four died, 429s": (
        ("Role C needed five attempts" in draft_txt or "first four died" in draft_txt)
        and "429" in draft_txt
        and rc_hist.count("**errored before writing anything**") == 3
        and "Variant unavailable" in rc_hist),
    "cancelled session disclosed, no r2 files": ("no `C_review_r2.*`" in draft_txt
                                                 or "no C_review_r2" in draft_txt),
    "lead D edit 6a24086a -> 72df82b4": "6a24086a" in draft_txt and "72df82b4" in draft_txt,
    "final A/B/D hashes in draft": all(EXPECTED[f] in draft_txt for f in
                                       ["A_sources.md", "A_sources.json", "B_method_eval.md",
                                        "B_method_eval.json", "D_bank_product.md"]),
    "round-1 verdict + sha quoted": ("4c671cc707623748419fc4e5789f2ba09d2e0b8abe96650ebdd8f58655da65da"
                                     in draft_txt and "28 checks" in draft_txt
                                     and "26\nPASS, 2 FAIL (C1b, C7)" in draft_txt),
    "role-C history records the cancellation": re.search(r"cancel", rc_hist, re.I) is not None,
}
disc_bad = [k for k, v in disc.items() if not v]
count_claims = re.findall(r"(\d+) checks", draft_txt)
counts_ok = all(c in ("15", "14", "28") for c in count_claims) and "B01–B15" in draft_txt \
    and "other 14 checks" in draft_txt \
    and "28 checks" in read(rrp("C_review.round1.md"))
check("R23", "disclosures and count claims hold: role histories, final hashes, round-1 record, "
      "15-gate count",
      not disc_bad and counts_ok,
      "disclosure needles missing=%s; 'N checks' claims=%s (15=role-B gate count, 14=B12's "
      "'other 14', 28=round-1 C script, both cross-verified); problems=%s"
      % (disc_bad or "none", count_claims, [] if counts_ok else ["count claims"]))

# --------------------------------------- R24 REPAIR-1: f29ce8a6 location claim
old_phrase = "recorded inside the stamp" in draft_txt
new_sentence_429 = ("The 05:39:46 rewrite is recorded in both A files' stamps, and "
                    "`A_sources.json` also carries the `f29ce8a6" in draft_txt)
new_sentence_11 = ("is recorded as the 05:39:46 rewrite in both A files' stamps, and "
                   "`A_sources.json` also carries the" in draft_txt)
facts_ok = ("05:39:46" in a_md and "f29ce8a6" not in a_md
            and "05:39:46" in a_json_txt and "f29ce8a6" in a_json_txt)
r24_ok = (not old_phrase and new_sentence_429 and new_sentence_11 and facts_ok)
check("R24", "REPAIR-1 verified: the draft's two D2 sentences now state exactly where each value lives",
      r24_ok,
      "A_sources.md has 05:39:46=%s, has f29ce8a6=%s; A_sources.json has both=%s; "
      "draft has old claim 'recorded inside the stamp'=%s; new sentence at §7.1 D2 row=%s; "
      "new sentence at §11 item 10=%s"
      % ("05:39:46" in a_md, "f29ce8a6" in a_md, facts_ok, old_phrase, new_sentence_429,
         new_sentence_11))

# ----------------------------------------- R25 REPAIR-2: §10 vs §12 seal script
line559 = next((l for l in draft_lines if "listed in the §12 artefact table" in l), "")
seal_row = next((l for l in draft_lines if l.startswith("| `private/tmp/rr031_seal.sh`")), "")
r25_ok = (line559 != ""
          and "listed in the §12 artefact table; its own hash is printed at seal" in line559
          and "with its sha256" not in draft_txt
          and seal_row != "" and seal_row.rstrip().endswith("its own hash is printed at seal |")
          and HEX.search(seal_row) is None)
check("R25", "REPAIR-2 verified: §10's seal-script sentence agrees with the unchanged §12 row",
      r25_ok,
      "§10 line=%d states '%s'; 'with its sha256' absent from draft=%s; §12 row line=%d ends "
      "'its own hash is printed at seal'=%s; §12 row carries no 64-hex=%s"
      % (draft_lines.index(line559) + 1 if line559 else 0,
         (line559[:110] + "…") if line559 else "MISSING", "with its sha256" not in draft_txt,
         draft_lines.index(seal_row) + 1 if seal_row else 0,
         bool(seal_row) and seal_row.rstrip().endswith("its own hash is printed at seal |"),
         bool(seal_row) and HEX.search(seal_row) is None))

# -------------------------------------- R26 seal-script hash adjudication
seal_path = os.path.join(ROOT, "private/tmp/rr031_seal.sh")
seal_now = sha256(seal_path)
quoted = []
for fn in ["A_sources.md", "A_sources.json", "B_method_eval.md", "B_method_eval.json",
           "D_bank_product.md", "DRAFT.integrated.md"]:
    t = read(rrp(fn))
    if "05c7b052" in t or "973a6b12" in t:
        quoted.append(fn)
r26_ok = (seal_now == "973a6b1282f67f5dae72ad1d8e3150406236d1774afba8ec609d86378b9dec95"
          and not quoted and "printed at seal" in seal_row)
check("R26", "seal script: briefed 05c7b052 superseded by a post-brief edit (05:53:52); no operative "
      "claim quotes any seal hash; §12 prints it at seal",
      r26_ok, "disk=%s.. (briefed 05c7b052..); files quoting a seal hash=%s; §12 prints at seal=%s"
      % (seal_now[:12], quoted or "none", "printed at seal" in seal_row))

# ------------------------------------------------------- R27 process facts
proc_bad = []
b2_ok = all(t in draft_txt for t in ["05c926e12b90fd4ce665324791a5cf083ca0424f4f5ca6f5caca21c0cd3fe2a3",
                                     "8016b9ae358cf52ff0714ad1e9cdd8ceaeca199832e9968c38e5fb3bbfea80f7",
                                     "not canonical"])
if not b2_ok:
    proc_bad.append("build2 not disclosed as not-canonical")
prep_ok = all(t in draft_txt for t in ["rr031_lead_prep_section5.md",
                                       "rr031_lead_prep_section5b.md",
                                       "rr031_lead_prep_section5c.md"])
if not prep_ok:
    proc_bad.append("prep files not disclosed")
stray = [os.path.basename(p) for p in glob.glob(os.path.join(RR, "*r2*"))
         if "round1" not in os.path.basename(p)]
stray += [os.path.basename(p) for p in glob.glob(os.path.join(RR, "C_review_r2*"))]
if stray:
    proc_bad.append("stray r2 files: %s" % stray)
cp_bad = []
for fn in ["A_sources.md", "A_sources.json", "B_method_eval.md", "B_method_eval.json",
           "D_bank_product.md"]:
    cp = os.path.join(CP, "RR-2026-12-09-031_%s" % fn)
    if not os.path.exists(cp) or sha256(cp) != EXPECTED[fn]:
        cp_bad.append(fn)
if cp_bad:
    proc_bad.append("CP copies differ: %s" % cp_bad)
check("R27", "process facts: build2 disclosed and not canonical, prep files disclosed, no stray r2 "
      "files, CP copies of A/B/D byte-identical to local",
      not proc_bad, "problems=%s" % (proc_bad or "none"))

# ------------------------------------------------------------------ summary
n = len(RESULTS)
npass = sum(1 for r in RESULTS if r[2])
nfail = n - npass
print("")
print("CHECKS: %d  PASS: %d  FAIL: %d" % (n, npass, nfail))
for cid, name, ok, detail in RESULTS:
    if not ok:
        print("FAILED %s %s :: %s" % (cid, name, detail))
sys.exit(0)
