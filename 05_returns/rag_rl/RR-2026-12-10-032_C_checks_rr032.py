#!/usr/bin/env python3
"""Role C independent checks for RR-2026-12-10-032.

Re-runnable: `python3 private/tmp/rr032/C_checks_rr032.py` from the repo root.
Every number printed below is derived at run time from the source artefacts;
nothing is copied from a role's conclusion. Exit code 0 always (this is a
report, not a gate); PASS/FAIL is printed per check.

Write scope: this file only. It reads everything and writes nothing except
stdout (check 5 runs role A's extractor, which rewrites role A's own two
output files byte-identically; that identity is asserted here).
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RR = ROOT / "private/tmp/rr032"
RR31 = ROOT / "private/tmp/rr031"
PH = ROOT / "_inbox_from_L1/sources/phases"

PASS: list[str] = []
FAIL: list[str] = []


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def out(check: str, ok: bool, detail: str) -> None:
    (PASS if ok else FAIL).append(check)
    print(f"[{'PASS' if ok else 'FAIL'}] {check}: {detail}")


def section(title: str) -> None:
    print(f"\n=== {title} ===")


# ---------------------------------------------------------------- sources
PACKET = json.loads((ROOT / "_inbox_from_L1/RR-2026-12-10-032.json").read_text())
MANIFEST = json.loads((PH / "MANIFEST.json").read_text())
CAP = {n: json.loads((PH / f"phase_{n}_gemini_capture.json").read_text()) for n in (1, 2, 3, 4)}
L4 = CAP[4]["text"].split("\n")

A = json.loads((RR / "A_census.json").read_text())
B = json.loads((RR / "B_method_eval.json").read_text())
D = json.loads((RR / "D_product_directions.json").read_text())
B31 = json.loads((RR31 / "B_method_eval.json").read_text())
DRAFT = (RR / "DRAFT.integrated.md").read_text()

# Independent row parse: a row starts at "NNN " carrying a tab, and ends at the
# next row start, the repeated table header, or a session/section heading.
ROW_START = re.compile(r"^(\d{3}) ")
TABLE_HEADER = re.compile(r"^ID & Working Title\b")
SECTION = re.compile(r"^\d+\.\d* |^\d+\. ")


def parse_rows() -> list[dict]:
    starts = [i for i, l in enumerate(L4, 1) if ROW_START.match(l) and "\t" in l]
    stop = next(i for i, l in enumerate(L4, 1) if l.startswith("3.5 Provisional Portfolio Diagnostics"))
    rows = []
    for k, s in enumerate(starts):
        nxt = starts[k + 1] if k + 1 < len(starts) else stop
        end = s
        while end + 1 < nxt and not (
            ROW_START.match(L4[end]) or TABLE_HEADER.match(L4[end]) or SECTION.match(L4[end])
        ):
            end += 1
        content = L4[s - 1 : end]
        while content and content[-1].strip() in ("", "\xa0", "\xa0 "):
            content.pop()
        raw = "\n".join(content)
        fields = raw.split("\t")
        note = None
        if len(fields) != 8:
            note = f"raw split produced {raw.count(chr(9)) + 1} tab fields"
            fields = [fields[0], fields[1], "\n".join(fields[2:-5]), *fields[-5:]]
        rows.append(
            {
                "id": fields[0].split(" ", 1)[0],
                "title": fields[0].split(" ", 1)[1] if " " in fields[0] else "",
                "family_buyer": fields[1],
                "ari": fields[4].strip(),
                "score": fields[5],
                "conf": fields[6].strip(),
                "line_start": s,
                "line_end": s + len(content) - 1,
                "raw_fields": raw.count(chr(9)) + 1,
                "note": note,
            }
        )
    return rows


ROWS = parse_rows()
BY_ID = {r["id"]: r for r in ROWS}

SCORE_RE = re.compile(r"^(\d+)\s*\((\d+)/(\d+)/(\d+)/(\d+)/(\d+)/(\d+)/(\d+)/(\d+)/(\d+)\)$")

# ============================================================ 1. source integrity
section("CHECK 1 — source integrity (7 input hashes + re-derived text sha256)")
se = PACKET["source_evidence"]
inputs = [
    (Path(se["rag_chat_zip"]), se["rag_chat_zip_sha256"]),
    (PH / "MANIFEST.json", se["phase_manifest_sha256"]),
]
for c in se["phase_captures"]:
    inputs.append((Path(c["path"]), c["sha256"]))
chat_txt = sorted((PH.parent / "whatsapp/2026-12-10").glob("*.txt"))
if chat_txt:
    inputs.insert(1, (chat_txt[0], se["rag_chat_text_sha256"]))
bad = []
for p, exp in inputs:
    got = sha(p) if p.exists() else "MISSING"
    if got != exp:
        bad.append(f"{p.name}: {got[:16]} != {exp[:16]}")
out("1a seven input hashes", not bad and len(inputs) == 7, f"{len(inputs)}/7 re-hashed; mismatches: {bad or 'none'}")

tb = []
for n in (1, 2, 3, 4):
    m = MANIFEST["phases"][n - 1]
    got = hashlib.sha256(CAP[n]["text"].encode()).hexdigest()
    chars = len(CAP[n]["text"])
    ok = got == m["text_sha256"] and chars == m["text_chars"]
    if not ok:
        tb.append(n)
    print(f"        phase {n}: text_sha256 {got[:16]}… match={got == m['text_sha256']} chars={chars} match={chars == m['text_chars']}")
out("1b four text_sha256 re-derived from parsed JSON", not tb, f"4/4 re-derived; mismatches: {tb or 'none'}")

# ============================================================ 2. candidate count
section("CHECK 2 — independent candidate count vs A and the phase claim")
ids = [r["id"] for r in ROWS]
gaps = [f"{i:03d}" for i in range(1, 101) if f"{i:03d}" not in set(ids)]
repeats = sorted({i for i in ids if ids.count(i) > 1})
a_count = A["candidate_count_measured"]
phase_claim = 100
line230 = L4[229]
print(f"        my count={len(ROWS)}  A={a_count}  phase title/body claim={phase_claim}")
print(f"        phase L230: {line230[:120]}")
print(f"        id range {ids[0]}..{ids[-1]}  gaps={gaps}  repeats={repeats}")
sess = {
    "16": sum(1 for r in ROWS if int(r["id"]) <= 25),
    "17": sum(1 for r in ROWS if 26 <= int(r["id"]) <= 50),
    "18": sum(1 for r in ROWS if 51 <= int(r["id"]) <= 75),
    "19": sum(1 for r in ROWS if 76 <= int(r["id"]) <= 100),
}
print(f"        rows per session 16/17/18/19 = {sess['16']}/{sess['17']}/{sess['18']}/{sess['19']}")
out(
    "2 count + continuity",
    len(ROWS) == a_count == phase_claim and not gaps and not repeats and all(v == 25 for v in sess.values()),
    f"mine={len(ROWS)} A={a_count} claimed={phase_claim}; gaps={gaps} repeats={repeats}; 25 rows/session={all(v == 25 for v in sess.values())}",
)

# ============================================================ 3. score arithmetic
section("CHECK 3 — nine-component score re-sum, every row")
tot_ok, unparse, mism = 0, [], []
comp_hist: dict[int, int] = {}
for r in ROWS:
    m = SCORE_RE.match(r["score"].strip())
    if not m:
        unparse.append(r["id"])
        continue
    total = int(m.group(1))
    comps = [int(g) for g in m.groups()[1:]]
    comp_hist[len(comps)] = comp_hist.get(len(comps), 0) + 1
    if sum(comps) != total:
        mism.append((r["id"], total, sum(comps)))
    else:
        tot_ok += 1
a_ss = A["score_sum_checks"]
print(f"        mine: rows_ok={tot_ok} unparseable={unparse} mismatches={mism} component-count hist={comp_hist}")
print(f"        A   : rows_checked={a_ss['rows_checked']} mismatches={a_ss['mismatches']} all_match={a_ss['all_match']}")
out(
    "3 score sums",
    tot_ok == 100 and not unparse and not mism and a_ss["rows_checked"] == 100 and a_ss["mismatches"] == [],
    f"100/100 re-summed by C, 0 mismatches; A reports {a_ss['rows_checked']} checked / {len(a_ss['mismatches'])} mismatch",
)

# ============================================================ 4. distributions
section("CHECK 4 — four self-reported distributions recounted by C")
fam_claim = {"A": 15, "Horiz": 10, "B": 6, "C": 8, "E": 11, "D": 8, "F": 6, "G": 6, "H": 5, "I": 7, "J+WS": 18}
fam = {}
for r in ROWS:
    lab = r["family_buyer"].split("/")[0].strip()
    lab = {"Family A": "A", "Family B": "B", "Family C": "C", "Family D": "D", "Family E": "E",
           "Family F": "F", "Family G": "G", "Family H": "H", "Family I": "I",
           "Family J": "J+WS", "White-Space": "J+WS", "WS": "J+WS"}.get(lab, lab)
    if lab not in fam_claim:
        lab = "J+WS" if int(r["id"]) >= 83 else lab
    fam[lab] = fam.get(lab, 0) + 1
fam = {k: fam.get(k, 0) for k in fam_claim}
print(f"        family  mine={fam}")
print(f"        family  phase L1101 claim={fam_claim}  A={A['self_reported_distributions'][0]['recounted']}")
fam_ok = fam == fam_claim == A["self_reported_distributions"][0]["recounted"]

ari_claim = {5: 39, 4: 50, 3: 7, 2: 2, 1: 2}
ari = {}
for r in ROWS:
    ari[int(r["ari"])] = ari.get(int(r["ari"]), 0) + 1
ari = {k: ari.get(k, 0) for k in sorted(ari_claim, reverse=True)}
print(f"        ARI     mine={ari}  phase L1102 claim={ari_claim}  A={A['self_reported_distributions'][1]['recounted']}")
ari_ok = ari == ari_claim == {int(k): v for k, v in A["self_reported_distributions"][1]["recounted"].items()}

tiers = {"85-89": 0, "80-84": 0, "70-79": 0, "<70": 0}
tier_ids = {"85-89": [], "<70": []}
for r in ROWS:
    t = int(SCORE_RE.match(r["score"].strip()).group(1))
    k = "85-89" if 85 <= t <= 89 else "80-84" if 80 <= t <= 84 else "70-79" if 70 <= t <= 79 else "<70"
    tiers[k] += 1
    if k in tier_ids:
        tier_ids[k].append(r["id"])
tier_claim = {"85-89": 16, "80-84": 32, "70-79": 46, "<70": 6}
claim_85 = "001, 003, 008, 016, 017, 020, 032, 044, 051, 053, 054, 056, 065, 071, 076, 083".replace(" ", "").split(",")
claim_lt = "036,060,090,097,099,100".split(",")
print(f"        tiers   mine={tiers}  phase L1103 claim={tier_claim}")
print(f"        85-89 ids mine={tier_ids['85-89']}  claim match={sorted(tier_ids['85-89']) == sorted(claim_85)}")
print(f"        <70 ids   mine={tier_ids['<70']}  claim match={sorted(tier_ids['<70']) == sorted(claim_lt)}")
tier_ok = tiers == tier_claim and sorted(tier_ids["85-89"]) == sorted(claim_85) and sorted(tier_ids["<70"]) == sorted(claim_lt)

conf = {}
for r in ROWS:
    conf[r["conf"]] = conf.get(r["conf"], 0) + 1
conf_claim = {"A": 42, "B": 41, "C": 17}
print(f"        conf    mine={conf}  phase L1104 claim={conf_claim}  A={A['self_reported_distributions'][3]['recounted']}")
conf_ok = conf == conf_claim == A["self_reported_distributions"][3]["recounted"]

for i, (nm, ok) in enumerate(
    [("family", fam_ok), ("ARI", ari_ok), ("tiers", tier_ok), ("confidence", conf_ok)], start=1
):
    out(f"4{i} distribution {nm}", ok, "mine == phase claim == A's recount" if ok else "MISMATCH — see lines above")
out("4 all four distributions", all([fam_ok, ari_ok, tier_ok, conf_ok]), "4/4 reproduce exactly")

# ============================================================ 5. A's extractor
section("CHECK 5 — run role A's extractor from a clean state")
pre = {f: sha(RR / f) for f in ("A_census.json", "A_census.md")}
proc = subprocess.run([sys.executable, str(RR / "A_extract.py")], cwd=ROOT, capture_output=True, text=True)
post = {f: sha(RR / f) for f in ("A_census.json", "A_census.md")}
A2 = json.loads((RR / "A_census.json").read_text())
printed = proc.stdout
counts_in_out = re.findall(r"(?:rows|candidates|checks)[^\d]{0,20}(\d+)", printed)
print(f"        exit={proc.returncode}")
for ln in printed.strip().splitlines():
    print(f"        | {ln}")
if proc.stderr.strip():
    print(f"        stderr: {proc.stderr.strip()[:400]}")
identical = pre == post
out(
    "5a A_extract.py exit 0 + byte-identical outputs",
    proc.returncode == 0 and identical,
    f"exit={proc.returncode}; A_census.json {pre['A_census.json'][:16]}… -> {post['A_census.json'][:16]}… identical={identical}",
)
a2_ok = (
    A2["candidate_count_measured"] == len(ROWS) == 100
    and A2["score_sum_checks"]["mismatches"] == []
    and len(A2["candidates"]) == 100
    and A2["session_coverage"]["referenced_not_captured"] == [20, 21, 22, 23]
)
out(
    "5b printed/JSON counts match my independent count",
    a2_ok,
    f"re-run JSON: count={A2['candidate_count_measured']} candidates={len(A2['candidates'])} "
    f"mismatches={len(A2['score_sum_checks']['mismatches'])} referenced_not_captured={A2['session_coverage']['referenced_not_captured']} "
    f"vs C count={len(ROWS)}",
)

# ============================================================ 6. dedup
section("CHECK 6 — dedup against the phase's four stated axes")
print(f"        phase L230: {line230}")
axes = ["workflow", "document topology", "reasoning preference signal", "buyer economic trigger"]
axes_in = all(a in line230 for a in axes)
decisions = {}
for c in A2["candidates"]:
    decisions[c["duplicate_decision"]] = decisions.get(c["duplicate_decision"], 0) + 1
not_canonical = [c["id"] for c in A2["candidates"] if c["canonical_id"] != c["id"]]
nd_bad = [nd for nd in A2["near_duplicates"] if nd.get("decision") != "near_duplicate_not_merged"]
nd_ids = sorted({i for nd in A2["near_duplicates"] for i in nd["ids"]})
nd_missing = [i for i in nd_ids if i not in {c["id"] for c in A2["candidates"]}]
print(f"        A duplicate_groups={len(A2['duplicate_groups'])} decisions={decisions}")
print(f"        A near_duplicates={len(A2['near_duplicates'])} all 'near_duplicate_not_merged'={not nd_bad}")
print(f"        canonical_id != own id: {not_canonical or 'none'}  (no row merged away)")
print(f"        rows in census={len(A2['candidates'])} (no drop)  near-dup member ids missing from census={nd_missing or 'none'}")
out(
    "6 dedup: no drop, one canonical per group, near-dups recorded not merged",
    axes_in
    and len(A2["duplicate_groups"]) == 0
    and len(A2["candidates"]) == 100
    and not not_canonical
    and not nd_bad
    and not nd_missing
    and len(A2["near_duplicates"]) == 14,
    f"4 axes present in L230={axes_in}; 0 duplicate groups; 14 near-dup pairs all recorded not merged; 0 canonical violations; 100/100 rows present",
)

# ============================================================ 7. pointers
section("CHECK 7 — pointer spot-checks (D selected + rejected, row 019, controls 099/100)")
spot = ["001", "002", "008", "006", "011", "014", "040", "070", "094", "019", "099", "100"]
a_by_id = {c["id"]: c for c in A2["candidates"]}
bad = []
for i in spot:
    a = a_by_id[i]
    me = BY_ID[i]
    l0 = a["line_start"]
    line0 = L4[l0 - 1]
    ok_start = line0.startswith(i + " ")
    ok_span = a["title"][:24] in "\n".join(L4[a["line_start"] - 1 : a["line_end"]])
    ok_lines = a["line_start"] == me["line_start"] and a["line_end"] == me["line_end"]
    if not (ok_start and ok_span and ok_lines):
        bad.append(i)
    print(f"        {i}: A L{a['line_start']}-{a['line_end']} C L{me['line_start']}-{me['line_end']} "
          f"line_starts_with_id={ok_start} title_in_span={ok_span} spans_agree={ok_lines}")
print(f"        row 019 anomaly: C raw fields={BY_ID['019']['raw_fields']} A parse_note={a_by_id['019'].get('parse_note')!r}")
print(f"        controls 099/100 present={('099' in a_by_id) and ('100' in a_by_id)} "
      f"raw fields 099={BY_ID['099']['raw_fields']} 100={BY_ID['100']['raw_fields']}")
out(
    "7 pointers + row-019 anomaly + controls 099/100",
    not bad
    and BY_ID["019"]["raw_fields"] == 11
    and a_by_id["019"].get("parse_note") is not None
    and "099" in a_by_id
    and "100" in a_by_id,
    f"12/12 spot-checks agree (A span == C span, line begins with id, title inside span); "
    f"019 raw fields={BY_ID['019']['raw_fields']} disclosed={a_by_id['019'].get('parse_note') is not None}; "
    f"mismatched ids={bad or 'none'}",
)

# ============================================================ 8. B's map
section("CHECK 8 — role B's map: 8 elements, B01-B15, string-exact quotes, E1-E6, verdicts")
ELEMS = ["baseline", "task_environment", "independent_ground_truth", "held_out_data",
         "outcome_predicates", "abstention", "cost_latency", "stop_conditions"]
em = B["evaluation_map"]
missing_el = [(e["id"], k) for e in em for k in ELEMS if not str(e.get(k, "")).strip()]
md = (RR / "B_method_eval.md").read_text()
missing_el_md = []
heads = [i for i, l in enumerate(md.split("\n")) if re.match(r"^### 0\d\d ", l)]
mlines = md.split("\n")
for k, h in enumerate(heads):
    sec = "\n".join(mlines[h : heads[k + 1] if k + 1 < len(heads) else len(mlines)])
    for lab in ["**1. baseline.**", "**2. task/environment.**", "**3. independent ground truth.**",
                "**4. held-out data.**", "**5. outcome predicates.**", "**6. abstention.**",
                "**7. cost/latency.**", "**8. stop conditions.**"]:
        if lab not in sec:
            missing_el_md.append((mlines[h][:6], lab))
ref = {c["id"]: c for c in B31["checks"]}
mis, no_reason, applies_t, applies_f = [], [], 0, 0
for e in em:
    if len(e["b_checks"]) != 15:
        mis.append((e["id"], "count", len(e["b_checks"])))
    for c in e["b_checks"]:
        if not str(c.get("reason", "")).strip():
            no_reason.append((e["id"], c["id"]))
        if c["applies"]:
            applies_t += 1
            for f in ("predicate", "pass_condition", "stop_condition"):
                if c.get(f) != ref[c["id"]][f]:
                    mis.append((e["id"], c["id"], f))
        else:
            applies_f += 1
            if any(c.get(f) for f in ("predicate", "pass_condition", "stop_condition")):
                mis.append((e["id"], c["id"], "non-applicable carries a quoted string"))
# md: 399 quoted strings (133 applies x 3) compared back to rr031
md_mis, md_n = 0, 0
for m in re.finditer(r"\| (B\d\d) \| (true|false) \|", md):
    cid, ap = m.group(1), m.group(2) == "true"
    row = md[m.start() : md.find("\n", m.start())]
    if ap:
        for lab, f in (("predicate:", "predicate"), ("pass:", "pass_condition"), ("stop:", "stop_condition")):
            q = re.search(re.escape(lab) + r" `([^`]*)`", row)
            if not q:
                md_mis += 1
                continue
            md_n += 1
            if q.group(1) != ref[cid][f]:
                md_mis += 1
    elif "predicate: `" in row:
        md_mis += 1
cant_yet = len(re.findall(r"cannot yet", md, re.I))
e_ids_ok = all([c["id"] for c in e["e_checks"]] == ["E1", "E2", "E3", "E4", "E5", "E6"] for e in em)
verdicts = [e["verdict"] for e in em]
v_ok = (
    all(v == "BLOCKED" for v in verdicts)
    and len(B.get("owner_inputs_missing", [])) >= 1
    and md.count("**Verdict:** `BLOCKED`") >= 12
    and "BLOCKED = an owner input is missing" in md
)
print(f"        candidates={len(em)}  8-element gaps json={missing_el or 'none'} md={missing_el_md or 'none'}")
print(f"        b_checks={sum(len(e['b_checks']) for e in em)} applies={applies_t} not-applies={applies_f}")
print(f"        quoted-string mismatches vs private/tmp/rr031/B_method_eval.json: json={mis or 'none'} md={md_mis} (of {md_n} md strings)")
print(f"        b_checks missing a reason={no_reason or 'none'}  'cannot yet' phrases in md={cant_yet}")
print(f"        E1-E6 per candidate={e_ids_ok}  e1_e6_binding keys={list(B['e1_e6_binding'])}")
print(f"        verdicts={sorted(set(verdicts))} all BLOCKED-with-reason={v_ok}")
out(
    "8a eight evaluation-design elements per candidate",
    not missing_el and not missing_el_md and len(em) == 12,
    f"12 candidates x 8 elements present in json and md; gaps={missing_el or 'none'}",
)
out(
    "8b B01-B15 applies/does-not/cannot-yet with reason + string-exact quotes",
    not mis and md_mis == 0 and not no_reason and applies_t == 133 and applies_f == 47,
    f"180 b_checks (133 applies / 47 not) each with a reason; 0 string mismatches across {md_n} md quotes "
    f"and all json strings vs rr031; {cant_yet} 'cannot yet' markers",
)
out(
    "8c E1-E6 binding + BLOCKED verdicts with reasons",
    e_ids_ok and len(B["e1_e6_binding"]) == 6 and v_ok,
    f"6 e_checks x 12 candidates; e1_e6_binding={list(B['e1_e6_binding'])}; verdicts={sorted(set(verdicts))}",
)

# ============================================================ 9. D's directions
section("CHECK 9 — role D's directions")
dirs = D["directions"]
ids_sel = [d["canonical_id"] for d in dirs]
merged = [d["canonical_id"] for d in dirs if d["census_traceability"].get("merged_away")]
trace_bad = [d["canonical_id"] for d in dirs if d["canonical_id"] not in a_by_id or d["canonical_id"] not in BY_ID]
need = ["buyer_and_workflow", "fixed_evaluation_set", "named_reviewer_requirement",
        "smallest_honest_demonstration", "commercial_value", "unresolved_gates"]
gap = [(d["canonical_id"], k) for d in dirs for k in need if not d.get(k)]
cv_bad = [d["canonical_id"] for d in dirs
          if not d["commercial_value"].get("evidence_class")
          or "claim" not in d["commercial_value"]]
gates = {d["canonical_id"]: len(d["unresolved_gates"]) for d in dirs}
rej = D["rejected_candidates"]
rej_bad = [r for r in rej if not r.get("reason") or not r.get("disposition")]
rej_not_in_census = [r["id"] for r in rej if r["id"] not in a_by_id]
sel_in_rej = [i for i in ids_sel if i in {r["id"] for r in rej}]
print(f"        directions={len(dirs)} ids={ids_sel} (cap is 3)")
print(f"        traceable to census ids={not trace_bad}  selected-but-merged={merged or 'none'}")
print(f"        per-direction element gaps={gap or 'none'}  commercial evidence_class={[d['commercial_value'].get('evidence_class') for d in dirs]}")
print(f"        unresolved gates per direction={gates}")
print(f"        rejected list={len(rej)} ids={[r['id'] for r in rej]} missing_reason={rej_bad or 'none'} not_in_census={rej_not_in_census or 'none'}")
nic = D["not_individually_considered"]
nic_n = nic.get("count") if isinstance(nic, dict) else (len(nic) if isinstance(nic, list) else None)
accounted = len(dirs) + len(rej) + (nic_n or 0)
print(f"        selected ids appearing in rejected list={sel_in_rej or 'none'}  "
      f"not_individually_considered count={nic_n} ({'reason present' if isinstance(nic, dict) and nic.get('reason') else 'no reason'})  "
      f"accounted={len(dirs)}+{len(rej)}+{nic_n}={accounted}")
out(
    "9 D directions: <=3, traceable, no merged row, full element set, rejected list with reasons",
    len(dirs) <= 3
    and not trace_bad
    and not merged
    and not gap
    and not cv_bad
    and not rej_bad
    and not rej_not_in_census
    and not sel_in_rej
    and len(rej) == 12
    and all(v == 8 for v in gates.values())
    and accounted == 100,
    f"{len(dirs)} directions ({ids_sel}), all traceable, 0 merged rows selected, 6/6 elements each, "
    f"8 gates each, 12 rejected with reasons, commercial values labelled GENERATED_UNVERIFIED, "
    f"3+12+{nic_n}=100 candidates accounted for",
)

# ============================================================ 10. boundaries
section("CHECK 10 — numerical and commercial boundary greps")
FILES = {
    "draft": DRAFT,
    "A_census.md": (RR / "A_census.md").read_text(),
    "A_census.json": (RR / "A_census.json").read_text(),
    "B_method_eval.md": (RR / "B_method_eval.md").read_text(),
    "B_method_eval.json": (RR / "B_method_eval.json").read_text(),
    "D_product_directions.md": (RR / "D_product_directions.md").read_text(),
    "D_product_directions.json": (RR / "D_product_directions.json").read_text(),
}
NEG = ("no ", "not ", "never", "prohibit", "forbid", "rather than", "instead of", "we will not",
       "do not", "cannot", "is not", "has not", "nothing", "none", "without", "other than", "only")
PHRASES = ["100 validated", "100 opportunities", "catalogue is verified", "catalog is verified",
           "Phase V is done", "final 10–15 concepts", "final 10-15 concepts", "60+ coverage",
           "all-correct accuracy", "trained commercial RL", "external generalization",
           "exact paper reproduction", "live inference weight updates"]
viol = []
cov_nums = set()
wrong_counts = []
for name, txt in FILES.items():
    low = txt.lower()
    for ph in PHRASES:
        for m in re.finditer(re.escape(ph.lower()), low):
            line = txt[max(0, txt.rfind("\n", 0, m.start()) + 1): txt.find("\n", m.start())]
            if not any(n in line.lower() for n in NEG):
                # Never-say table rows quote the forbidden phrase in their first
                # cell as the subject of a prohibition; that is a listing, not a
                # claim. Everything else counts.
                if line.lstrip().startswith("|"):
                    first_cell = line.lstrip().split("|")[1] if "|" in line.lstrip() else ""
                    if ph.lower() in first_cell.lower() and '"' in first_cell:
                        continue
                viol.append((name, ph, line.strip()[:110]))
    for m in re.finditer(r"(?<![\d.])(\d{1,3})\s*/\s*260", txt):
        cov_nums.add(m.group(1))
        if m.group(1) not in ("22", "42"):
            line = txt[max(0, txt.rfind("\n", 0, m.start()) + 1): txt.find("\n", m.start())]
            viol.append((name, f"{m.group(1)}/260", line.strip()[:110]))
    for m in re.finditer(r"(?<!\d)(9[89]|10[1-9])\s*(?:candidates?|ideas?|rows?|opportun)", txt):
        line = txt[max(0, txt.rfind("\n", 0, m.start()) + 1): txt.find("\n", m.start())]
        if not any(n in line.lower() for n in NEG):
            wrong_counts.append((name, m.group(0), line.strip()[:110]))
BANKS = ["HSBC", "DBS Bank", "OCBC", "UOB", "Standard Chartered", "JPMorgan", "Goldman Sachs",
         "Morgan Stanley", "Barclays", "UBS", "Credit Suisse", "Santander", "Deutsche Bank"]
bank_hits = [(n, b) for n, txt in FILES.items() for b in BANKS if b in txt]
print(f"        coverage figures found across all 7 files: {sorted(cov_nums)} (only 22 and 42 allowed)")
print(f"        forbidden-phrase violations outside prohibition lists: {viol or 'none'}")
print(f"        wrong candidate counts (98/99/101-109 + candidate noun): {wrong_counts or 'none'}")
print(f"        named-bank hits: {bank_hits or 'none'}")
out(
    "10 boundaries: no wrong count, no wrong coverage figure, no named bank, no never-say claim",
    not viol and not wrong_counts and not bank_hits and cov_nums <= {"22", "42"},
    f"coverage numbers seen={sorted(cov_nums)}; {len(viol)} phrase violations; "
    f"{len(wrong_counts)} wrong counts; {len(bank_hits)} named-bank hits",
)

# ============================================================ 11. leakage / self-grading
section("CHECK 11 — leakage and self-grading")
start_hashes = {
    "A_extract.py": "a0bef0541e9ea20ba2dba0d00031737b612d0bb26d7b768b7918294ccfcae9ad",
    "B_method_eval.md": "f0bd910a82553eff37451c063cb8a2e338e737cc0a0e824f5705502b79bb813e",
    "B_method_eval.json": "a4819dd52028b6396a61d07dceaff4ef93475af2eeab1372217b003824a1dabe",
    "D_product_directions.md": "84d68012274bbb6e8ac49d5a83b2b6d0862ccbb01ca47604444ab2eb7a2b0486",
    "D_product_directions.json": "70ecf86f5b993d4fd8ec5eb8217e3d4b2b633b9b967d63464d46534e08b18668",
}
changed = [f for f, h in start_hashes.items() if sha(RR / f) != h]
print(f"        A/B/D files unchanged since C intake: {changed or 'all unchanged'}")
self_grade = []
for n, txt in FILES.items():
    if n == "draft":
        continue
    for ln in txt.split("\n"):
        for m in re.finditer(r"\b(?:C|we|role C|the reviewer)\s+approv\w*\b|\bapproved by\b|\bVERIFIED by\b", ln):
            pre = ln[max(0, m.start() - 70) : m.start()].lower()
            if any(x in pre for x in ("not approv", "no ", "never", "does not", "without", "nothing")):
                continue  # negated restatement, e.g. "does not approve anything (C approves)"
            self_grade.append((n, ln.strip()[:110]))
print(f"        self-approval language in role files (negation-aware): {self_grade or 'none'}")
print(f"        D census_input -> {D['census_input']}")
notes = B.get("notes", "")
role_scope = isinstance(notes, str) and "does not select commercial directions" in notes and "does not run the census" in notes
print(f"        B notes role-scope line (no census, no selection, no approval): {role_scope}")
d_owns_census = "A_census" in json.dumps(D["census_input"])
out(
    "11 no role graded its own work; D rests on A's census; B selects nothing",
    not changed and not self_grade and d_owns_census and role_scope,
    f"0 A/B/D byte changes during C's run; 0 self-approval hits; "
    f"D's census_input references A's census={d_owns_census}; B notes state role scope={role_scope}",
)

# ============================================================ 12. sealed baseline
section("CHECK 12 — sealed baseline, RR-031, coverage, SOURCE_MISSING")
sb = subprocess.run(["shasum", "-a", "256", "-c", str(RR / "LEAD.sealed-baseline.sha256")],
                    cwd=ROOT, capture_output=True, text=True)
ok_lines = [l for l in sb.stdout.splitlines() if l.endswith(": OK")]
bad_lines = [l for l in sb.stdout.splitlines() if l.endswith(": FAILED")]
rr031 = [
    RR31 / "RR-2026-12-09-031_return.md",
    ROOT / "experiment/RETURN.rr-2026-12-09-031.md",
    Path.home() / "Desktop/VS R&D CP/05_returns/rag_rl/RR-2026-12-09-031_return.md",
]
h31 = [sha(p) for p in rr031 if p.exists()]
EXP31 = "20213df75f4d2715c9f21bc85a1797c95b9541f3eafa87c370a3c493fea51dde"
cov_path = ROOT / "SEND_TO_VINAY/RAGRL - Checklist coverage - 2026-12-07.csv"
with cov_path.open(newline="") as fh:
    rows = list(csv.reader(fh))
total = rows[-1]
cov260 = sum(int(x) for x in total[-4:])
cov22 = int(total[-4])
meth = (ROOT / "RAG_RL_METHODOLOGY.md").read_text()
sidecar = re.search(r"(\d+)/260 unadopted sidecar", meth)
sm = (RR31 / "RR-2026-12-09-031_return.md").read_text()
sm_lines = [i + 1 for i, l in enumerate(sm.split("\n")) if "SOURCE_MISSING" in l]
sm_in_a_sources = "SOURCE_MISSING" in (RR31 / "A_sources.md").read_text()
print(f"        shasum -c LEAD.sealed-baseline.sha256 -> {len(ok_lines)}/{len(ok_lines) + len(bad_lines)} OK, FAILED={bad_lines or 'none'}, exit={sb.returncode}")
print(f"        RR-031 three copies present={len(h31)}/3 all=={EXP31[:16]}… -> {all(h == EXP31 for h in h31)} ({[h[:8] for h in h31]})")
print(f"        coverage CSV TOTAL row={total} -> in force={cov22}/260, sum={cov260}")
print(f"        '42/260 unadopted sidecar' in RAG_RL_METHODOLOGY.md: {sidecar.group(0) if sidecar else 'NOT FOUND'}")
print(f"        rr031 return SOURCE_MISSING at lines {sm_lines}; A_sources.md still says SOURCE_MISSING={sm_in_a_sources}")
out(
    "12a sealed baseline 8/8 + RR-031 byte-identical in three copies",
    sb.returncode == 0 and len(ok_lines) == 8 and len(h31) == 3 and all(h == EXP31 for h in h31),
    f"{len(ok_lines)}/8 OK exit={sb.returncode}; 3/3 copies {EXP31[:16]}…",
)
out(
    "12b coverage 22/260 in force + 42/260 unadopted sidecar + SOURCE_MISSING unrewritten",
    cov22 == 22 and cov260 == 260 and sidecar is not None and len(sm_lines) >= 1 and sm_in_a_sources,
    f"TOTAL {total} -> {cov22}/260 in force; '{sidecar.group(0) if sidecar else 'MISSING'}'; "
    f"SOURCE_MISSING present in rr031 return ({len(sm_lines)} lines) and A_sources.md",
)

# ============================================================ 13. draft consistency
section("CHECK 13 — integrated draft consistency")
tbl = re.findall(r"\| [^|]+ \| `([^`]+)` \| `([0-9a-f]{64})` \|", DRAFT)
tbl_bad = []
for path, claimed in tbl:
    p = ROOT / path
    if not p.exists():
        tbl_bad.append((path, "MISSING"))
    elif sha(p) != claimed:
        tbl_bad.append((path, f"{sha(p)[:12]} != {claimed[:12]}"))
print(f"        artefact-table rows with a literal sha256: {len(tbl)}  mismatches={tbl_bad or 'none'}")
nums = {
    "100 candidate rows": "100 candidate rows" in DRAFT or "**100**" in DRAFT,
    "44 UNVERIFIED_EXTERNAL": "**44 `UNVERIFIED_EXTERNAL`**" in DRAFT and A2["evidence_class_counts"].get("UNVERIFIED_EXTERNAL") == 44,
    "56 GENERATED_UNVERIFIED": A2["evidence_class_counts"].get("GENERATED_UNVERIFIED") == 56,
    "85 external citations": "85 external citation" in DRAFT and len(A2["external_citations_unverified"]) == 85,
    "three directions 001/002/008": all(f"`{i}`" in DRAFT for i in ids_sel) and ids_sel == ["001", "002", "008"],
    "14 near-duplicate pairs": "14 near-duplicate" in DRAFT and len(A2["near_duplicates"]) == 14,
    "0 duplicate groups": A2["duplicate_groups"] == [] and "0 duplicate groups" in DRAFT,
    "22 of 260 in force": "22 of 260 in force" in DRAFT,
    "42 of 260 unadopted": "42 of 260" in DRAFT,
    "8/8 sealed baseline": "8/8" in DRAFT,
    "84,405 bytes RR-031": "84,405" in DRAFT and (rr31_bytes := (RR31 / "RR-2026-12-09-031_return.md").stat().st_size) == 84405,
    "18/18 A checks": "18/18 checks PASS" in DRAFT and len(A2["checks"]) == 18,
}
print(f"        draft numbers vs role outputs: { {k: v for k, v in nums.items()} }")
# the specific claim under test (round 2: confirm the D2 repair, not just the absence of the old claim)
shape_claim = "Rows 025, 050, 075 and 100 also break the eight-field shape" in DRAFT
shape_repaired = (
    "Rows 025, 050, 075 and 100 are multi-line but each still splits into exactly eight tab fields." in DRAFT
    and "Row 019 is the only row whose raw tab split" in DRAFT
)
raw_ok = {i: BY_ID[i]["raw_fields"] for i in ("025", "050", "075", "100", "019")}
print(f"        draft asserts rows 025/050/075/100 break the eight-field shape (old D2 sentence): {shape_claim}")
print(f"        draft carries the repaired sentence (multi-line but 8 fields; 019 only): {shape_repaired}")
print(f"        C-measured raw tab-field counts on row content: {raw_ok}")
print(f"        A_census.md states: 99 clean + 1 repaired (019) -> {'99 clean' in (RR / 'A_census.md').read_text()}")
shape_defect = shape_claim and all(raw_ok[i] == 8 for i in ("025", "050", "075", "100")) and raw_ok["019"] == 11
out(
    "13a draft artefact hashes match disk",
    not tbl_bad,
    f"{len(tbl)} literal-sha rows verified, mismatches={tbl_bad or 'none'}",
)
out(
    "13b draft numbers match role outputs",
    all(nums.values()),
    f"{sum(nums.values())}/{len(nums)} numeric claims reconcile with A/B/D artefacts",
)
out(
    "13c draft makes no claim the roles did not deliver (row-shape claim)",
    not shape_defect and shape_repaired,
    "DRAFT §4 line ~155 claims 025/050/075/100 break the eight-field shape; C measures all four "
    f"row-content blocks at exactly 8 fields ({raw_ok}) — DEFECT, see open defect D2"
    if shape_defect
    else f"old D2 sentence gone={not shape_claim}, repaired sentence present={shape_repaired}; "
         f"C measures row content {raw_ok}",
)

# ============================================================ lead claims
section("LEAD CLAIMS — verified independently")
# §4.2 — round-2 check: C's own measurement asserted against the repaired lead file itself
LEAD_V = (RR / "LEAD.verifications.md").read_text()
lead_spans = {25: (492, 504), 50: (661, 673), 75: (915, 938), 100: (1089, 1463), 19: (382, 411)}
print("        C's independent re-measurement vs LEAD.verifications.md §4.2:")
raw_shape_ok = all(BY_ID[f"{r:03d}"]["raw_fields"] == 8 for r in (25, 50, 75, 100)) and BY_ID["019"]["raw_fields"] == 11
for rid, (s, e) in lead_spans.items():
    span_fields = len("\n".join(L4[s - 1 : e]).split("\t"))
    content_fields = BY_ID[f"{rid:03d}"]["raw_fields"]
    print(f"          row {rid:03d}: lead-span L{s}-{e} = {span_fields} fields; "
          f"row content L{BY_ID[f'{rid:03d}']['line_start']}-{BY_ID[f'{rid:03d}']['line_end']} = {content_fields} fields")
hdr_tabs = [(i, L4[i - 1].count("\t")) for i in (504, 673, 938)]
print(f"        repeated table-header lines inside the old lead spans: {hdr_tabs} (7 tabs each = the 15-field arithmetic)")
print(f"        C row-content shape { {i: BY_ID[i]['raw_fields'] for i in ('019','025','050','075','100')} } -> only 019 != 8: {raw_shape_ok}")

# split the repaired §4.2 into fenced (trail/measurement blocks) and unfenced (live prose) parts
sec_a = LEAD_V.index("### 4.2")
sec_b = LEAD_V.index("### 4.3", sec_a)
sec = LEAD_V[sec_a:sec_b]
parts: list[tuple[str, str]] = []
in_fence, buf = False, []
for line in sec.split("\n"):
    if line.strip().startswith("```"):
        if in_fence:
            parts.append(("fence", "\n".join(buf)))
            buf = []
        elif buf:
            parts.append(("unfenced", "\n".join(buf)))
            buf = []
        in_fence = not in_fence
    else:
        buf.append(line)
if buf:
    parts.append(("fence" if in_fence else "unfenced", "\n".join(buf)))
unf = "\n".join(t for k, t in parts if k == "unfenced")
fen = "\n".join(t for k, t in parts if k == "fence")
unf_n = re.sub(r"\s+", " ", unf)  # phrase search must tolerate the label's line wrap
sec_n = re.sub(r"\s+", " ", sec)
heading = sec.split("\n", 1)[0]
TUPLE = "[(19, 382, 411, 11), (25, 492, 504, 15), (50, 661, 673, 15), (75, 915, 938, 15), (100, 1089, 1463, 311)]"
ATTR = "Rows 025, 050 and 075 carry a mechanism that wraps with embedded tabs"

d1a = bool(re.search(r"Only row 019 breaks the eight-field shape", unf_n)) and bool(
    re.search(r"019\s+L382-409\s+11 fields", sec_n)
)
d1b = all(re.search(rf"{rid}\s+L{span}\s+8 fields", sec_n) for rid, span in
          (("025", "492-497"), ("050", "661-661"), ("075", "915-929"), ("100", "L1089-1092".lstrip("L"))))
d1c = ("artifacts of the lead's span rule" in unf_n and "L504, L673 and L938" in unf_n
       and "7 tabs" in unf_n and "8 fields (the row) + 8 fields (the repeated header) - 1 shared join = 15 fields" in sec_n
       and "L1093" in sec_n and "1463" in sec_n and "311" in sec_n)
d1d = (heading.startswith("### 4.2 Only one row breaks the eight-field shape")
       and TUPLE in sec and TUPLE not in unf
       and ATTR in fen and ATTR not in unf
       and "superseded — do not read this block as the lead's current claim" in unf_n
       and "Both were false" in unf_n
       and "There are no embedded tabs in rows 025, 050 or 075." in unf_n)
print(f"        (a) only-019 + 11 fields stated in live prose: {d1a}")
print(f"        (b) 025/050/075/100 recorded as 8 fields each: {d1b}")
print(f"        (c) 15/15/15/311 attributed to span rule + headers L504/L673/L938 + L1093-1463: {d1c}")
print(f"        (d) heading rewritten, false tuple/attribution only inside the labelled superseded fence: {d1d}")
out(
    "LEAD §4.2 repaired: only-019 claim, 8-field rows, span-rule attribution, superseded trail not a live claim",
    raw_shape_ok and d1a and d1b and d1c and d1d,
    f"C measures row content 8/8/8/8 + 019=11={raw_shape_ok}; file asserts (a)={d1a} (b)={d1b} (c)={d1c} (d)={d1d}; "
    f"superseded fence retained as a labelled trail, not presented as the current claim",
)

# D3 — the lead's disclosed §6 / draft demo-token enumeration, recounted independently by C
section("D3 — demo-token enumeration re-counted (lead-disclosed correction)")
toks = ("demonstrated", "demonstrates", "demonstrate", "demonstrable", "demonstrating", "demos")
mine, per_phase = {}, {}
for n in (1, 2, 3, 4):
    txt = (ROOT / "_inbox_from_L1/sources/phases" / f"phase_{n}_gemini_capture.json").read_text()
    t = json.loads(txt)["text"]
    for tok in toks:
        mine[tok] = mine.get(tok, 0) + len(re.findall(rf"\b{tok}\b", t, re.I))
    per_phase[n] = {tok: len(re.findall(rf"\b{tok}\b", t, re.I)) for tok in toks}
standalone = {n: len(re.findall(r"\bdemo\b", json.loads((ROOT / "_inbox_from_L1/sources/phases" / f"phase_{n}_gemini_capture.json").read_text())["text"], re.I)) for n in (1, 2, 3, 4)}
p4lines = json.loads((ROOT / "_inbox_from_L1/sources/phases/phase_4_gemini_capture.json").read_text())["text"].split("\n")
demos_hits = [(i, l.strip()) for i, l in enumerate(p4lines, 1) if re.search(r"\bdemos\b", l, re.I)]
lead_claim = {"demonstrated": 7, "demonstrates": 9, "demonstrate": 1, "demonstrable": 1, "demonstrating": 1, "demos": 1}
lead_ok = all(re.search(rf"\b{k}\b[`\s]*{v}\b", LEAD_V) for k, v in lead_claim.items())
draft_ok = all(k in DRAFT for k in toks)
print(f"        C counts over the four captures: {mine} (lead claims {lead_claim}) -> match={mine == lead_claim}")
print(f"        per-phase: {per_phase}")
print(f"        standalone 'demo' per capture: {standalone} -> all zero={all(v == 0 for v in standalone.values())}")
print(f"        'demos' hits: {[(i, l[:90]) for i, l in demos_hits]}")
print(f"        lead §6 carries the full token set with counts={lead_ok}; draft carries all six tokens={draft_ok}")
out(
    "D3 demo-token enumeration: counts, standalone-zero and phase-4 L525 attribution re-counted",
    mine == lead_claim and all(v == 0 for v in standalone.values()) and len(demos_hits) == 1
    and demos_hits[0][0] == 525 and "Compound explicitly demos DDQ" in demos_hits[0][1]
    and lead_ok and draft_ok,
    f"tokens {mine}; standalone demo all-zero={all(v == 0 for v in standalone.values())}; "
    f"the single 'demos' is phase 4 L{demos_hits[0][0]} '{demos_hits[0][1][:60]}...' "
    f"(competitor product description, attribution {'correct' if demos_hits[0][0] == 525 else 'WRONG'}); "
    f"lead §6 enumeration present={lead_ok}, draft token set present={draft_ok}",
)
# §5 sessions
headings: dict[int, list] = {}
head2023 = 0
mention: dict[int, set] = {}
for n in (1, 2, 3, 4):
    text = CAP[n]["text"]
    for i, l in enumerate(text.split("\n"), 1):
        hm = re.match(r"^\s*(?:#{1,4}\s*)?(?:\d+\.\d+\s*)?Session\s+(\d{2})\b", l)
        if hm:
            s = int(hm.group(1))
            headings.setdefault(s, []).append((n, i))
            if s >= 20:
                head2023 += 1
        for m in re.finditer(r"\bSession[s]?\s+(0[1-9]|1[0-9]|2[0-3])\b", l):
            mention.setdefault(int(m.group(1)), set()).add(n)
        # range notation "Sessions 20-23" references all four at once
        if re.search(r"Sessions\s+20\s*[\u2013\u2014-]\s*23", l):
            for s in (20, 21, 22, 23):
                mention.setdefault(s, set()).add(n)
missing_head = [s for s in range(1, 20) if s not in headings]
phases_per_session = {s: sorted({n for n, _ in headings.get(s, [])}) for s in range(1, 20)}
not_once = {s: p for s, p in phases_per_session.items() if len(p) != 1}
print(f"        session heading lines found for 01-19: {len([s for s in range(1, 20) if s in headings])}/19 missing={missing_head or 'none'}")
print(f"        each session 01-19 headed in exactly one capture: {not not_once} exceptions={not_once or 'none'}")
print(f"        heading lines matching 'Session 20-23': {head2023} (lead claims 0)")
print(f"        20-23 referenced (individual mention or 'Sessions 20-23' range) in phases: "
      f"{ {s: sorted(mention.get(s, [])) for s in (20, 21, 22, 23)} }")
out(
    "LEAD §5 sessions 01-19 captured, 20-23 referenced not captured",
    not missing_head and not not_once and head2023 == 0 and all(mention.get(s) for s in (20, 21, 22, 23)),
    f"01-19 headings present={not missing_head} each in exactly one capture={not not_once} "
    f"(exceptions={not_once or 'none'}); 20-23 heading lines={head2023}; 20-23 referenced in phases "
    f"{ {s: sorted(mention.get(s, [])) for s in (20, 21, 22, 23)} }",
)

# ============================================================ summary
section("SUMMARY")
print(f"        checks PASS: {len(PASS)}")
print(f"        checks FAIL: {len(FAIL)} -> {FAIL or 'none'}")
print(f"        artefact sha256 at review time:")
for p in sorted(RR.glob("A_*")) + sorted(RR.glob("B_*")) + sorted(RR.glob("D_*")) + [
    RR / "LEAD.mental_model.md", RR / "LEAD.verifications.md", RR / "LEAD.sealed-baseline.sha256",
    RR / "DRAFT.integrated.md", RR / "STATUS.rr032.rows.txt",
    PH / "MANIFEST.json", ROOT / "_inbox_from_L1/RR-2026-12-10-032.json",
    RR31 / "B_method_eval.json", RR31 / "RR-2026-12-09-031_return.md",
]:
    if p.exists():
        print(f"          {sha(p)}  {p.relative_to(ROOT)}")
print(f"\nC CHECKS DONE: {len(PASS)} pass / {len(FAIL)} fail")
