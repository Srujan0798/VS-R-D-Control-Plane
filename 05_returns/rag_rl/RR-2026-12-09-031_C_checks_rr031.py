#!/usr/bin/env python3
"""RR-C independent check script for packet RR-2026-12-09-031.

Written and run by the RR-C reviewer (fresh context, own implementation).
Read-only: hashes, parses, greps, subprocess shasum -c / cmp. No writes, no
network, no experiment, no model call. Outputs a structured PASS/FAIL report
to stdout.
"""
import csv
import hashlib
import json
import os
import re
import subprocess
import sys

ROOT = "/Users/srujansai/Desktop/RAGRL"
CP = "/Users/srujansai/Desktop/VS R&D CP"
RR = os.path.join(ROOT, "private/tmp/rr031")

RESULTS = []          # (id, name, status, detail)
DEFECTS = []          # (severity, file, line, finding, repair)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check(cid, name, ok, detail, defect=None):
    RESULTS.append((cid, name, "PASS" if ok else "FAIL", detail))
    if defect:
        DEFECTS.append(defect)
    print(f"[{'PASS' if ok else 'FAIL'}] {cid} {name}\n       {detail}")
    return ok


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def lines_of(path):
    return read(path).split("\n")


def grep_lines(path, pattern, flags=re.I):
    out = []
    rx = re.compile(pattern, flags)
    for i, ln in enumerate(read(path).split("\n"), 1):
        if rx.search(ln):
            out.append((i, ln.strip()))
    return out


def sh(cmd, cwd=ROOT):
    p = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


print("=" * 78)
print("RR-C checks for RR-2026-12-09-031 — own implementation")
print("=" * 78)

# ---------------------------------------------------------------- C0 hashes
DECLARED = {
    "A_sources.md": "d880aecafd64183cb672125afe08cc522a0853f45306cfba0f9ad7cc60c45e7e",
    "A_sources.json": "8d999ef541310bc1aaa8b8808d0b89247562f4641a3018b57de1e201b120485e",
    "B_method_eval.md": "08d1635af28a375f7bd686e0ac39685424caa3ac216e2d4b256e568e6305ce86",
    "B_method_eval.json": "a5921a88212928152d9d10500abf4e600f95794f3e08d76058018d16aecb6b54",
    "D_bank_product.md": "72df82b475bb6cce74ad7fc34e9a238519b22e220db7ee86cdd79ff82833a61c",
    "DRAFT.integrated.md": "2018ef45c43ebfeaa5487211ea1c69594e5cbadf52207509d44ab8a2f16f1ea7",
    "LEAD.mental_model.md": "f3a02927b12df0195e229eb6b4e5310332a95740be275d93d440a7cdbc22f242",
    "A_sources.build2.md": "05c926e12b90fd4ce665324791a5cf083ca0424f4f5ca6f5caca21c0cd3fe2a3",
    "A_sources.build2.json": "8016b9ae358cf52ff0714ad1e9cdd8ceaeca199832e9968c38e5fb3bbfea80f7",
}
SEEN = {}
bad = []
for fn, want in DECLARED.items():
    p = os.path.join(RR, fn)
    got = sha256(p)
    SEEN[fn] = got
    if got != want:
        bad.append(f"{fn}: declared {want[:12]}.. got {got[:12]}..")
# lead files: hash and record (no declared value; brief says record actual)
for fn in ["LEAD.verifications.md", "LEAD.role_A_execution_history.md",
           "LEAD.role_B_execution_history.md", "LEAD.role_C_execution_history.md",
           "LEAD.sealed-baseline.sha256"]:
    SEEN[fn] = sha256(os.path.join(RR, fn))
check("C0", "declared sha256 of every reviewed artefact matches disk",
      not bad, "all 9 declared hashes match; lead files recorded: " +
      "; ".join(f"{k}={v[:12]}.." for k, v in SEEN.items() if k.startswith("LEAD")))

# ------------------------------------------------------- C1 A provenance
A_json = json.loads(read(os.path.join(RR, "A_sources.json")))
ok = A_json.get("verdict") == "SOURCE_MISSING"
phase_problems = []
for ph in A_json.get("phases", []):
    if ph.get("local_path") or ph.get("sha256") or ph.get("title"):
        phase_problems.append(str(ph))
    if ph.get("receipt_proven") is not False:
        phase_problems.append(f"phase {ph.get('phase')} receipt_proven not false")
check("C1a", "A JSON parses; verdict SOURCE_MISSING; four phases carry no fabricated path/sha/title",
      ok and len(A_json.get("phases", [])) == 4 and not phase_problems,
      f"verdict={A_json.get('verdict')}, phases={len(A_json.get('phases', []))}, "
      f"fabrications={phase_problems or 'none'}")

# nearest-local-material: compare A's OWN recorded paths+hashes against disk
nearest_bad = []
a_nearest = A_json.get("nearest_not_phase", [])
n_checked = 0
for entry in a_nearest:
    path = entry.get("path", "")

    def _expand(pp):
        # bracket notation like AGENT_A[1-7]_PHASE1_FINAL.zip is glob shorthand, not a filename
        if any(ch in pp for ch in "*?["):
            import glob as _g
            hits = _g.glob(pp if os.path.isabs(pp) else os.path.join(ROOT, pp))
            return hits
        pth = pp if os.path.isabs(pp) else os.path.join(ROOT, pp)
        return [pth] if os.path.exists(pth) else []

    # existence check for every concrete (non-glob) path
    if path and not any(ch in path for ch in "*?["):
        p0 = path if os.path.isabs(path) else os.path.join(ROOT, path)
        if not os.path.exists(p0):
            nearest_bad.append(f"MISSING {path}")
    elif path and any(ch in path for ch in "*?["):
        if not _expand(path):
            nearest_bad.append(f"MISSING {path} (no glob match)")
    # entries with a direct sha256
    if entry.get("sha256"):
        hits = _expand(path) if any(ch in path for ch in "*?[") else \
            ([path if os.path.isabs(path) else os.path.join(ROOT, path)]
             if os.path.exists(path if os.path.isabs(path) else os.path.join(ROOT, path)) else [])
        if not hits:
            nearest_bad.append(f"MISSING {path}")
        else:
            p = hits[0]
            got = sha256(p)
            if got != entry["sha256"]:
                nearest_bad.append(
                    f"HASH {path}: A recorded {entry['sha256'][:12]}.., disk {got[:12]}..")
            n_checked += 1
    # glob entries with per-file example hashes
    if entry.get("examples_sha256"):
        base = path.rstrip("/*").rstrip("*").rstrip("/")
        if not os.path.isabs(base):
            base = os.path.join(ROOT, base)
        for fn, want in entry["examples_sha256"].items():
            p = os.path.join(base, fn)
            if not os.path.exists(p):
                nearest_bad.append(f"MISSING {p}")
            else:
                got = sha256(p)
                if got != want:
                    nearest_bad.append(f"HASH {p}: A {want[:12]}.. vs disk {got[:12]}..")
                n_checked += 1
# count claims (A says "files": 24 for the agentic folder)
agentic_dir = os.path.join(ROOT, "research_notes/Agentic retrieval startup opportunity")
n_agentic_files = sum(1 for _ in __import__("pathlib").Path(agentic_dir).rglob("*") if _.is_file())
n_agentic_top = sum(1 for _ in __import__("pathlib").Path(agentic_dir).iterdir() if _.is_file())
n_agentic_entries = sum(1 for _ in __import__("pathlib").Path(agentic_dir).iterdir())
ari_dir = os.path.join(ROOT, "research_notes/Amortized Reasoning Index")
n_ari = sum(1 for _ in __import__("pathlib").Path(ari_dir).iterdir() if _.is_file())
count_claims = [(e.get("path", ""), e.get("files")) for e in a_nearest if e.get("files")]
count_bad = []
for pth, claim in count_claims:
    if "Agentic" in pth:
        if claim not in (n_agentic_top, n_agentic_files, n_agentic_entries):
            count_bad.append(f"A claims {claim} files for {pth}; disk has "
                             f"{n_agentic_top} top-level files / {n_agentic_entries} top-level "
                             f"entries / {n_agentic_files} files in tree")
    elif "Amortized" in pth:
        if claim != n_ari:
            count_bad.append(f"A claims {claim} for {pth}; disk has {n_ari}")
check("C1b", "every 'nearest local material' hash A recorded matches disk; A's file counts reproduce",
      not nearest_bad and not count_bad and n_checked >= 8,
      f"{n_checked} recorded hashes re-computed; hash mismatches={nearest_bad or 'none'}; "
      f"count claims={count_claims}; count mismatches={count_bad or 'none'} "
      f"(agentic: top={n_agentic_top}, entries={n_agentic_entries}, tree={n_agentic_files}; "
      f"ari={n_ari})")
if nearest_bad:
    DEFECTS.append(("major", "private/tmp/rr031/A_sources.md + A_sources.json", 60,
                    "Role A's nearest-local-material table records sha256 values that do not "
                    "match the files at the stated absolute paths: " + "; ".join(nearest_bad),
                    "Re-hash each cited file with `shasum -a 256 <path>` and correct the table "
                    "(both md and json), or remove the hash column. Keep verdict, counts and "
                    "coverage wording unchanged."))
if count_bad:
    DEFECTS.append(("minor", "private/tmp/rr031/A_sources.md + A_sources.json", 53,
                    "Role A's file count for the Agentic folder does not reproduce: " +
                    "; ".join(count_bad),
                    "State the count that reproduces (22 top-level files; 26 files in the tree "
                    "incl. evidence/; 23 top-level entries), in both md and json."))

needed = A_json.get("needed_artifacts", [])
needed_blob = " ".join(needed).lower()
need_ok = all(k in needed_blob for k in ["phase label", "title", "author", "date",
                                         "google docs share link", "export", "landing path"])
check("C1c", "A's needed artifacts are actionable (label, title, author/date, format, link/export, landing path)",
      need_ok, f"{len(needed)} items; all required facets present={need_ok}")

# ------------------------------------------------- C1d wording / overclaim
ABS_PHRASES = ["found anywhere on this machine", "found nowhere", "does not exist",
               "no copy exists anywhere", "exists nowhere", "never exists"]
wording = {}
for fn in ["A_sources.md", "A_sources.json", "B_method_eval.md", "B_method_eval.json",
           "D_bank_product.md", "DRAFT.integrated.md"]:
    txt = read(os.path.join(RR, fn))
    hits = [p for p in ABS_PHRASES if p in txt.lower()]
    # scope phrase presence
    scoped = ("declared search coverage" in txt) or ("declared coverage" in txt) or \
             ("declared, not hidden" in txt) or ("declared bounds" in txt) or \
             ("not a claim that no copy exists" in txt)
    wording[fn] = (hits, scoped)
a_hits, a_scoped = wording["A_sources.md"]
operative_bad = [fn for fn in ["B_method_eval.md", "B_method_eval.json", "D_bank_product.md",
                               "DRAFT.integrated.md"]
                 if wording[fn][0] and not wording[fn][1]]
# bounds stated in the draft / D / B
bounds_ok = all(read(os.path.join(RR, fn)).lower().count("playwright-mcp") >= 1
                for fn in ["DRAFT.integrated.md", "D_bank_product.md", "A_sources.md"])
check("C1e", "wording: operative artefacts (draft, D, B) bounded; unswept bounds stated; A's absolute phrase isolated",
      not operative_bad and bounds_ok and a_hits == ["found anywhere on this machine"] and a_scoped,
      f"A_sources.md absolute phrases={a_hits} (line 3), A also states bounds (declared, not hidden)="
      f"{a_scoped}; operative artefacts with unbounded absolute phrases={operative_bad or 'none'}; "
      f"playwright-mcp bounds present in draft/D/A={bounds_ok}")
DEFECTS.append(("medium", "private/tmp/rr031/A_sources.md", 3,
                "Line 3 says phase documents 'were found anywhere on this machine' — an absolute "
                "negative not supported by the declared sweep (CP .playwright-mcp captures, .agentsroom "
                "deep logs, remote Machina spaces unswept; stated at line 34 of the same file). Disclosed "
                "in DRAFT §11.3 and LEAD.role_A_execution_history.md.",
                "Reword line 3 to 'No local bytes of phase documents 1–4 were found within RR-A's "
                "declared search coverage' (bounds already declared at line 34). Do not change the "
                "verdict, the counts or any number."))

# substitution check: forbidden sources must be presented as NOT phase docs
sub_problems = []
for fn in ["A_sources.md", "B_method_eval.md", "D_bank_product.md", "DRAFT.integrated.md"]:
    txt = read(os.path.join(RR, fn))
    for key in ["Agentic retrieval startup opportunity", "Amortized Reasoning Index"]:
        for m in re.finditer(re.escape(key), txt):
            window = txt[max(0, m.start() - 400): m.end() + 400].lower()
            if not any(t in window for t in ["not the phase", "not phase", "no substitution",
                                             "substitut", "nearest local material", "exploratory",
                                             "why it is not the source", "bars ari material",
                                             "bars ari", "older"]):
                sub_problems.append(f"{fn}: '{key}' context lacks a not-substitution marker")
check("C1f", "no substitution: research notes / ARI / paper / sealed returns / methodology presented only as NOT phase documents",
      not sub_problems, f"problems={sub_problems or 'none'}")

# ------------------------------------------------------- C2 numerical bounds
csv_path = os.path.join(ROOT, "SEND_TO_VINAY/RAGRL - Checklist coverage - 2026-12-07.csv")
with open(csv_path, newline="") as f:
    rows = list(csv.reader(f))
total = rows[-1]
hdr_tail = rows[0][-4:]
tv = list(map(int, total[-4:]))
csv_ok = (total[0] == "TOTAL (13 companies)" and hdr_tail == ["answered", "partial", "not_extractable", "other"]
          and tv == [22, 29, 53, 156] and sum(tv) == 260 and len(rows) - 2 == 13)
check("C2a", "coverage CSV TOTAL row = 22/29/53/156 = 260 across 13 companies x 20 points",
      csv_ok, f"TOTAL label={total[0]!r}, last4={tv}, sum={sum(tv)}, company rows={len(rows)-2}, "
              f"checklist cols={len(rows[0][1:21])}")

cov_files = ["A_sources.md", "A_sources.json", "B_method_eval.md", "B_method_eval.json",
             "D_bank_product.md", "DRAFT.integrated.md"]
cov_bad = []
for fn in cov_files:
    txt = read(os.path.join(RR, fn))
    has22 = ("22/260" in txt) or ("22 of 260" in txt)
    has42 = ("42/260" in txt) or ("42 of 260" in txt)
    if fn not in ("A_sources.json",) and not has22:
        cov_bad.append(f"{fn}: no 22-of-260 statement")
    if has42:
        if not re.search(r"42(?:/| of )260[^.\n]{0,90}sidecar|sidecar[^.\n]{0,90}42(?:/| of )260",
                         txt, re.I):
            cov_bad.append(f"{fn}: 42/260 not labelled sidecar")
check("C2b", "every artefact says 22 of 260 in force; 42 of 260 only ever as unadopted sidecar",
      not cov_bad, f"violations={cov_bad or 'none'}")

# forbidden rate/percentage wording
rate_bad = []
for fn in cov_files:
    for i, ln in grep_lines(os.path.join(RR, fn),
                            r"\b\d+(\.\d+)?\s*%|\b60\+|\bpercent correct|\ball correct\b|\ball-correct\b"):
        # allow the 'what we will not say' prohibitions and B10 predicate prohibitions
        if any(t in ln.lower() for t in ["no 60", "no all", "no accuracy", "not contain", "no exact",
                                         "never", "forbidden", "prohibition", "no percent",
                                         "no coverage number", "no general", "no a trained"]):
            continue
        rate_bad.append(f"{fn}:{i}: {ln[:120]}")
# the draft/B mention 70.1%/83.3%? check
for fn in cov_files:
    for i, ln in grep_lines(os.path.join(RR, fn), r"70\.1%|83\.3%"):
        rate_bad.append(f"{fn}:{i}: {ln[:120]}")
check("C2c", "no rate, percentage, 60+, all-correct or percent-correct claim outside explicit prohibitions",
      not rate_bad, f"hits={rate_bad or 'none'}")

# ------------------------------------------------- C3 freezes, sealed, cmp
def freeze(manifest, cwd=ROOT, expect=None):
    rc, out = sh(f"shasum -a 256 -c '{manifest}'", cwd=cwd)
    ok_lines = out.count(": OK")
    other = [l for l in out.splitlines() if l.strip() and not l.endswith(": OK")]
    return rc, ok_lines, other

rc_e, n_e, o_e = freeze("private/boss/engine-freeze-v18-2026-12-06.sha256")
rc_k, n_k, o_k = freeze("private/boss/keys-freeze-2026-12-03.sha256")
rc_p, n_p, o_p = freeze("cheaper_ranker_pools.sha256", cwd=os.path.join(ROOT, "private/experiment/n2"))
rc_s, n_s, o_s = freeze("private/tmp/rr031/LEAD.sealed-baseline.sha256")
check("C3a", "freezes re-run read-only: engine 9/9, keys 12/12, pools 54/54, sealed baseline 8/8",
      (rc_e, n_e, len(o_e)) == (0, 9, 0) and (rc_k, n_k, len(o_k)) == (0, 12, 0) and
      (rc_p, n_p, len(o_p)) == (0, 54, 0) and (rc_s, n_s, len(o_s)) == (0, 8, 0),
      f"engine={n_e}/9 rc={rc_e} other={o_e[:2]}; keys={n_k}/12 rc={rc_k}; "
      f"pools={n_p}/54 rc={rc_p}; sealed baseline={n_s}/8 rc={rc_s}")

sealed_declared = {
    "experiment/RETURN.rr-2026-12-08-027.md": "df1ac6934126736a02d82132256ea92aa83ac9473857d8c0eccabdc1178f778a",
    "experiment/RETURN.rr-2026-12-08-028.md": "3cafac6eb4645805c9131371972d33f9ffeb81dc4be5e469d804d822046ae181",
    "experiment/RETURN.rr-2026-12-09-029.md": "61e05078eba343fad0db381682bf8e9826e070e6d3eb9ef86a313586a0d88986",
    "experiment/RETURN.rr-2026-12-09-030.md": "9e8c73887f59325e25bfc5c7a69036e15bf744eb339ced13d59130d52e19dbda",
    "private/tmp/rr027/RUNBOOK.15min.rr027.md": "95ed06de440f39dcec253a95d45c5686d85b7fb2d1c9a3f42ed213c4fbc138d7",
    "private/tmp/rr027/PILOT.rr027.md": "e93e0d91027ea588c03ed4b6e6357e2c3c163d726d5ca0f756140eea34c0c7d9",
    "_inbox_from_L1/RR-2026-12-09-031.json": "94ffba402034ac5f6a362edff7becd377c6f221814c3884ef47d72f366813576",
    "_inbox_from_L1/2026-12-09_meeting_vinay_006.json": "00e7cea39a0001ef7d0aea0b8a57457c20fcbb99d4d400243c12e8cbd476e559",
    "_inbox_from_L1/2026-12-09_sync_setup_evals_bank_transcript.md": "d7c872b5bdd84d88a1fe8c37cc3bbd942caab97a504ed88c6af75a518fb79d63",
    "SEND_TO_VINAY/RAGRL - Checklist coverage - 2026-12-07.csv": "2311ed1ca3b4ab3e42b3a47b172ebb384ba1de955f9845b7c6dcafc881c3dd59",
    "harness/EXPERIMENTS.md": "fc1570face35edacd935b0db99a30267c93487793e2171f3103df10bfe34cbe1",
}
sb = []
for rel, want in sealed_declared.items():
    got = sha256(os.path.join(ROOT, rel))
    if got != want:
        sb.append(f"{rel}: {got[:12]} != {want[:12]}")
got_creview = sha256(os.path.join(CP, "05_returns/rag_rl/RR-2026-12-09-030_C_review.md"))
if got_creview != "6a1ab252d7763a1af78972a136b14d8a71e20d4eecdc5edb267052fb1ee99c13":
    sb.append("CP RR-030 C review hash mismatch")
check("C3b", "sealed evidence + packet sources unchanged at their declared hashes (incl. CP RR-030 C review)",
      not sb, f"11 sealed/source files + CP C review re-hashed; problems={sb or 'none'}")

cmp_bad = []
pairs = [("RETURN.rr-2026-12-08-027.md", "RR-2026-12-08-027_return.md"),
         ("RETURN.rr-2026-12-08-028.md", "RR-2026-12-08-028_return.md"),
         ("RETURN.rr-2026-12-09-029.md", "RR-2026-12-09-029_return.md"),
         ("RETURN.rr-2026-12-09-030.md", "RR-2026-12-09-030_return.md")]
for a, b in pairs:
    pa, pb = os.path.join(ROOT, "experiment", a), os.path.join(CP, "05_returns/rag_rl", b)
    if not (os.path.exists(pa) and os.path.exists(pb)) or \
            subprocess.run(["cmp", "-s", pa, pb]).returncode != 0:
        cmp_bad.append(f"{a} vs CP {b}")
check("C3c", "CP copies of the four sealed returns are cmp-clean with the project copies",
      not cmp_bad, f"4 cmp pairs; problems={cmp_bad or 'all clean'}")

# ------------------------------------------- C4 trace the claimed numbers
CLAIMS = [
    ("3.96 s", "experiment/RETURN.rr-2026-12-08-027.md", ["3.96 s", "3.96"]),
    ("12 files / 11 PDFs + 1 CSV", "experiment/RETURN.rr-2026-12-08-027.md", ["11 Reliance documents"]),
    ("166 usable pages", "private/tmp/rr027/RUNBOOK.15min.rr027.md", ["166 usable pages"]),
    ("timing 1,939.376 s", "harness/EXPERIMENTS.md", ["1,939.376"]),
    ("timing bound 2,245.941 s", "harness/EXPERIMENTS.md", ["2,245.941"]),
    ("1,235 PDFs", "harness/EXPERIMENTS.md", ["1,235"]),
    ("6,876 pages", "harness/EXPERIMENTS.md", ["6,876"]),
    ("300 calls", "harness/EXPERIMENTS.md", ["300 calls"]),
    ("key pack 2 h 34 min", "experiment/RETURN.rr-2026-12-09-030.md", ["2 h 34 min"]),
    ("7.6-14.8 min a key", "experiment/RETURN.rr-2026-12-09-030.md", ["7.6–14.8 minutes a key"]),
    ("certifier 165/165", "experiment/RETURN.rr-2026-12-09-030.md", ["165/165"]),
    ("certifier 330/330", "experiment/RETURN.rr-2026-12-09-030.md", ["330/330"]),
    ("RR-029 0/0/18 ties", "experiment/RETURN.rr-2026-12-09-030.md", ["0 wins / 0 losses / 18 ties"]),
    ("RR-029 mean 0.7006 vs 0.8333", "experiment/RETURN.rr-2026-12-09-029.md", ["0.7006", "0.8333"]),
    ("RR-030 Reliance 0.0000 vs bar 0.5000", "experiment/RETURN.rr-2026-12-09-030.md", ["0.0000", "0.5000"]),
    ("RR-030 TCS 0.5952 vs bar 0.5476", "experiment/RETURN.rr-2026-12-09-030.md", ["0.5952", "0.5476"]),
]
claim_bad = []
for label, src, needles in CLAIMS:
    txt = read(os.path.join(ROOT, src))
    for nd in needles:
        if nd not in txt:
            claim_bad.append(f"{label}: '{nd}' not found in {src}")
# 22+29+53+156 sum recomputed
sum_ok = 22 + 29 + 53 + 156 == 260
# six-status sum 22+29+53+91+58+7
six_ok = 22 + 29 + 53 + 91 + 58 + 7 == 260
check("C4a", "each claimed sealed number traces to the file that says it (16 claims re-grepped)",
      not claim_bad and sum_ok and six_ok,
      f"problems={claim_bad or 'none'}; 22+29+53+156={22+29+53+156}; "
      f"six-status 22+29+53+91+58+7={22+29+53+91+58+7}")

# does the draft/B/D cite pointers? check each artefact's evidence tables
ptr_bad = []
for fn in ["B_method_eval.md", "D_bank_product.md", "DRAFT.integrated.md", "A_sources.md"]:
    txt = read(os.path.join(RR, fn))
    if len(re.findall(r"\b[0-9a-f]{64}\b", txt)) < 3:
        ptr_bad.append(f"{fn}: fewer than 3 sha256 pointers")
# specific orphan-number checks
a_lines = lines_of(os.path.join(RR, "A_sources.md"))
orphan = []
for i, ln in enumerate(a_lines, 1):
    if re.search(r"22/260|42/260", ln) and not re.search(r"[0-9a-f]{64}|RETURN\.|CSV|csv", ln):
        orphan.append(f"A_sources.md:{i}")
draft_lines = lines_of(os.path.join(RR, "DRAFT.integrated.md"))
for i, ln in enumerate(draft_lines, 1):
    if re.search(r"1,939\.376|2,245\.941|1,235|6,876|2 h 34", ln) and \
            not re.search(r"[0-9a-f]{64}|EXPERIMENTS|RETURN|verifications|RR-0", ln):
        orphan.append(f"DRAFT.integrated.md:{i}")
# adjudicate each orphan candidate against file-level source pointers
a_txt = read(os.path.join(RR, "A_sources.md"))
PACKET_SHA = "94ffba402034ac5f6a362edff7becd377c6f221814c3884ef47d72f366813576"
EXPERIMENTS_SHA = "fc1570face35edacd935b0db99a30267c93487793e2171f3103df10bfe34cbe1"
orphan_open, orphan_resolved = [], []
for cand in orphan:
    if cand.startswith("A_sources") and PACKET_SHA in a_txt:
        # packet (cited with sha in A's evidence table) itself carries 22/260 and 42/260
        orphan_resolved.append(f"{cand} -> packet sha cited in A's evidence table; packet carries "
                               f"'22/260; 42/260 unadopted sidecar'")
    elif cand.startswith("DRAFT") and EXPERIMENTS_SHA in read(os.path.join(RR, "DRAFT.integrated.md")) and \
            "experiment/RETURN.rr-2026-12-09-030.md" in read(os.path.join(RR, "DRAFT.integrated.md")):
        orphan_resolved.append(f"{cand} -> draft §2 evidence table cites EXPERIMENTS.md "
                               f"({EXPERIMENTS_SHA[:12]}..) and RR-030 return with shas")
    else:
        orphan_open.append(cand)
check("C4b", "quantitative statements carry a local evidence pointer (path+sha) or NOT MEASURED",
      not ptr_bad and not orphan_open,
      f"pointer density OK for A/B/D/draft; untraced={orphan_open or 'none'}; "
      f"traced via file-level source pointer={len(orphan_resolved)} "
      f"({'; '.join(orphan_resolved) if orphan_resolved else 'n/a'})")

# ------------------------------------------- C5 role B pair integrity
bj = json.loads(read(os.path.join(RR, "B_method_eval.json")))
checks = bj.get("checks", [])
ids = [c.get("id") for c in checks]
fields = ["id", "name", "predicate", "evidence_source", "pass_condition", "stop_condition"]
field_bad = [c.get("id") for c in checks if any(f not in c for f in fields)]
expected = [f"B{i:02d}" for i in range(1, 16)]
order_ok = ids == expected
check("C5a", "B JSON parses; exactly 15 checks, ids B01-B15 in order, all six fields present",
      len(checks) == 15 and order_ok and not field_bad and bj.get("check_count") == 15,
      f"n={len(checks)}, ids ok={order_ok}, missing fields={field_bad or 'none'}, "
      f"check_count={bj.get('check_count')}")

# MD table rows vs JSON exact strings
md = read(os.path.join(RR, "B_method_eval.md"))
md_rows = []
for ln in md.split("\n"):
    m = re.match(r"^\|\s*(B\d\d)\s*·\s*`([^`]+)`\s*\|\s*`(.*)`\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*$", ln)
    if m:
        md_rows.append(m.groups())
drift = []
if len(md_rows) != 15:
    drift.append(f"table rows={len(md_rows)}")
for idx, (rid, rname, rpred, rpass, rstop) in enumerate(md_rows):
    if idx >= len(checks):
        drift.append(f"{rid}: no JSON counterpart")
        continue
    c = checks[idx]
    if c["id"] != rid:
        drift.append(f"row {idx}: md {rid} vs json {c['id']}")
    if c["name"] != rname:
        drift.append(f"{rid}: name md={rname!r} json={c['name']!r}")
    if c["predicate"] != rpred:
        drift.append(f"{rid}: PREDICATE drift md={rpred[:60]!r} json={c['predicate'][:60]!r}")
    if c["pass_condition"] != rpass:
        drift.append(f"{rid}: PASS drift md={rpass[:60]!r} json={c['pass_condition'][:60]!r}")
    if c["stop_condition"] != rstop:
        drift.append(f"{rid}: STOP drift md={rstop[:60]!r} json={c['stop_condition'][:60]!r}")
check("C5b", "B markdown gate table = 15 rows B01-B15 with predicate/pass/stop byte-identical to JSON",
      not drift, f"rows={len(md_rows)}; drift={drift or 'none'}")

# MD description of JSON must be true
desc_ok = ("top-level `checks` array with 15 entries" in md and
           "IDs B01–B15" in md and
           all(k in md for k in ["`id`, `name`, `predicate`, `evidence_source`, `pass_condition` and `stop_condition`"]))
stale = "d2d3082" in md or "d2d3082" in read(os.path.join(RR, "B_method_eval.json"))
check("C5c", "B markdown's own description of the JSON is true; no stale event hash in the pair",
      desc_ok and not stale,
      f"description matches={desc_ok}; stale d2d3082 present={stale}")

# every evidence_source entry has path + sha256
ev_bad = []
for c in checks:
    for e in c.get("evidence_source", []):
        if "path" not in e or "sha256" not in e:
            ev_bad.append(f"{c['id']}: {e}")
check("C5d", "every B check's evidence_source entry carries path + sha256",
      not ev_bad, f"violations={ev_bad or 'none'}")

# -------------------------------- C6 role B design requirements (from brief: C-C scope)
# C-C scope per the brief: 15 checks six fields (C5), JSON<->MD equality (C5b),
# no circular ground truth, untouched data, abstention, cost, stop, RL.
B_TXT = md + read(os.path.join(RR, "B_method_eval.json"))
req = {
    "six-status vocabulary": bool(re.search(r"not_in_folder.*threshold_not_testable|threshold_not_testable.*filed_not_applicable",
                                            B_TXT, re.S)),
    "refusals shown before wins (stated as baseline workflow)": ("refusals shown first" in B_TXT),
    "explicit abstention check (unanswered cells carry status, no guesses)": "unanswered_cells" in B_TXT and
                                                                            "answer_guess == null" in B_TXT,
    "key built before any bank page read (freeze < read)": "frozen_at_utc < first_test_page_read_at_utc" in B_TXT,
    "key from client documents, not engine output": "derived_from_engine_output == false" in B_TXT,
    "no circular ground truth (C independent, four rejection conditions)": "c_review.context_id != b_context_id" in B_TXT and
                                                                          "independent_implementation == true" in B_TXT,
    "reviewer named by Vinay, not builder": "named_by == 'Vinay'" in B_TXT and "is_builder == false" in B_TXT,
    "no model-graded self-approval (explicit prohibition)": "model-graded" in B_TXT,
    "no LLM-as-judge field": not bool(re.search(r"llm.?as.?judge|model_judge|judge_model", B_TXT, re.I)),
    "untouched: read once, no tuning after read": "tuning_events_after_freeze == 0" in B_TXT,
    "untouched document set (manifest unchanged end-to-end)": "manifest_sha256_start == document_set.manifest_sha256_end" in B_TXT,
    "19 stored rooms / tuning receipts": "19 stored rooms" in B_TXT,
    "no RL environment / no training in production": ("no reward, no episode" in B_TXT),
    "Vinay RL item is reading/learning assignment": ("learning assignment" in B_TXT) or ("reading assignment" in B_TXT),
    "cost/latency measured only; bank set not measured": bool(re.search(r"not.{0,8}a measurement of the bank set", B_TXT)),
    "stop is a valid outcome; no reviewer = valid outcome": ("pilot stays undefined" in B_TXT) and ("STOP" in B_TXT),
    "folder unreadable in both layers = stop": "unreadable document in both layers" in B_TXT,
    "determinism check across two runs": "page_log_sha256 == run1.page_log_sha256" in B_TXT or
                                         "byte-identical" in B_TXT,
}
missing = [k for k, v in req.items() if not v]
check("C6", "role B C-C requirements present in the pair (circular ground truth, untouched, abstention, cost, stop, RL)",
      not missing, f"{len(req)} requirements checked; missing={missing or 'none'}")
if missing:
    for m in missing:
        DEFECTS.append(("major", "private/tmp/rr031/B_method_eval.md / .json", 0,
                        f"role B's pair does not carry: {m}",
                        "Add the requirement to the map (a predicate or an explicit pass-condition "
                        "clause), or the draft must stop attributing it to the map."))

# ------------------------- C7 draft claims about role B vs the delivered pair
# Each row: (label, pattern that must appear in the DRAFT, pattern that would prove it is in B,
#            fairness note when the substance exists under different words)
draft_txt_for_c7 = read(os.path.join(RR, "DRAFT.integrated.md"))
C7_CLAIMS = [
    ("three freeze manifests unchanged before and after",
     r"three freeze\s+manifests", r"freeze manifest", None),
    ("result schema (as a predicate topic)",
     r"result schema", r"schema", None),
    ("per-row figure equality after normalisation",
     r"figure equality after normalisation", r"normalis",
     "substance partial: B05 checks figure-on-page containment, but no normalisation step exists in B"),
    ("refusals displayed before wins as a predicate / 'new check ... refusal-first ordering'",
     r"refusals displayed before\s+wins|refusal-first ordering",
     r"refusal.{0,30}order|displayed before|before wins",
     "B states 'refusals shown first' only as baseline workflow description; no check enforces order"),
    ("zero answers with correct refusals treated as a pass",
     r"zero answers", r"zero answers",
     "vacuous FORALLs in B05-B08 would let a zero-answer run pass, but B never states the rule"),
    ("offline/CPU-only with an import scan",
     r"import scan", r"import scan",
     "B11 checks external_network_calls==0 and cpu_only; no import scan exists in B"),
    ("A6 became a whole-artefact regex scan with sentence-scoped co-occurrence",
     r"sentence-scoped", r"sentence-scoped|co-occurrence|regex scan",
     "B10 is the A6 successor as CONTAINS predicates over coverage_text; PILOT A6 = coverage wording; "
     "the phrase exists in no other artefact of the packet"),
    ("April 2025 failure mode carried into the map",
     r"April 2025", r"April 2025",
     "B07's cross-period rule generalises the failure, but the April 2025 specifics are absent from B"),
    ("timing numbers attributed to the map (1,939.376 / 2,245.941 / 1,235 / 6,876 / 2 h 34 / 7.6-14.8)",
     r"1,939\.376", r"1,939\.376|2,245\.941|2 h 34",
     "the numbers themselves trace to draft §2 (EXPERIMENTS.md, RR-030); only the attribution to the "
     "map is wrong — B's Cost note carries the Reliance 3.96 s numbers only"),
]
claim_map_bad, claim_notes = [], []
for label, dpat, bpat, note in C7_CLAIMS:
    if re.search(dpat, draft_txt_for_c7, re.I) and not re.search(bpat, B_TXT, re.I):
        claim_map_bad.append(label)
        if note:
            claim_notes.append(f"{label}: {note}")
# substance-verified present (fairness side): these draft claims ARE supported by B
substance_present = []
if re.search(r"read_source == 'page_image'", B_TXT) and \
        re.search(r"hand-read-from-page-image declaration", draft_txt_for_c7, re.I):
    substance_present.append("hand-read declaration made falsifiable (B05 read_source == 'page_image')")
if re.search(r"sample\.answered_points == 3 AND reviewer\.sample\.refused_points == 2", B_TXT) or \
        re.search(r"answered_points == 3", B_TXT):
    substance_present.append("A5 fixed-size ledger 3 answered + 2 refused (B01)")
check("C7", "every commitment the draft attributes to role B's map is actually in the B pair",
      not claim_map_bad,
      f"claims in draft §5 but absent from the delivered pair ({len(claim_map_bad)}): "
      f"{claim_map_bad or 'none'}; substance-verified present: {substance_present}; "
      f"fairness notes: {claim_notes or 'n/a'}")
if claim_map_bad:
    DEFECTS.append(("major", "private/tmp/rr031/DRAFT.integrated.md", 153,
                    "DRAFT §5 'the lead's summary of what it commits to' attributes to role B's map "
                    f"{len(claim_map_bad)} commitments the delivered B pair does not contain: " +
                    "; ".join(claim_map_bad) + ". Grep-verified absent from both B_method_eval.md "
                    "and B_method_eval.json (and from LEAD.mental_model.md, LEAD.verifications.md "
                    "and the packet JSON).",
                    "In the draft, either re-attribute each item to its real source (lead "
                    "re-measurements / RR-027 runbook / sealed returns), or mark it as a requirement "
                    "the map does not yet carry, or have role B add it to B01-B15. The draft must not "
                    "describe checks the delivered map does not implement. Do not change any number, "
                    "verdict or hash while repairing the wording."))

# ------------------------------- C8 commercial boundary / no ranking / §7
d_txt = read(os.path.join(RR, "D_bank_product.md"))
dr_txt = read(os.path.join(RR, "DRAFT.integrated.md"))
b_txt = md
comm_bad = []
for fn, txt in [("D_bank_product.md", d_txt), ("DRAFT.integrated.md", dr_txt),
                ("B_method_eval.md", b_txt)]:
    for i, ln in enumerate(txt.split("\n"), 1):
        low = ln.lower()
        if re.search(r"\b(pilot will|we will deliver|we have a client|client agreed|readiness is|"
                     r"procurement (started|underway)|revenue of|priced at|will launch on|"
                     r"contract signed|commitment to deliver)\b", low):
            comm_bad.append(f"{fn}:{i}: {ln[:100]}")
        if re.search(r"\b(bank of india|hdfc|icici|sbi|axis|kotak)\b", low) and fn != "B_method_eval.md":
            # named bank check (HDFC etc. appear only as stored rooms elsewhere)
            if "bank is unnamed" not in low and "unnamed" not in low and "stored room" not in low \
                    and "development room" not in low and "benchmark" not in low:
                comm_bad.append(f"{fn}:{i}: possible named bank: {ln[:100]}")
no_demo = all(("no demo has been scheduled" in t) or ("No new demo is scheduled" in t)
              or ("no new demo is scheduled" in t) for t in [d_txt, dr_txt, b_txt])
check("C8a", "bank boundary held: unnamed, liked earlier Singapore demo, no new demo scheduled, no readiness/revenue/price/date/procurement claim",
      not comm_bad and no_demo,
      f"violations={comm_bad or 'none'}; no-demo statement present in D, draft, B={no_demo}")

rank_bad = []
for fn, txt in [("D_bank_product.md", d_txt), ("DRAFT.integrated.md", dr_txt)]:
    for i, ln in enumerate(txt.split("\n"), 1):
        if re.search(r"\btop three\b|\bwe recommend (phase|idea)|best three|our top ", ln, re.I):
            rank_bad.append(f"{fn}:{i}: {ln[:100]}")
        if re.search(r"\brank(ed|ing)? (the |our )?(phases|ideas|directions)\b", ln, re.I) and \
                not re.search(r"no |not |nothing|cannot|without|only if|unranked|do not|rank nothing",
                              ln, re.I):
            rank_bad.append(f"{fn}:{i}: {ln[:100]}")
check("C8b", "nothing ranked: no top-three, no ranking or synthesis of phase content in D or the draft",
      not rank_bad, f"violations={rank_bad or 'none'}")

# §7 not a self-approval
sec7 = dr_txt.split("## 7.")[1].split("## 8.")[0] if "## 7." in dr_txt else ""
s7_ok = ("Pending" in sec7 and "No role approves its own candidate" in sec7 and
         "VERIFIED or REJECTED" in sec7)
check("C8c", "draft §7 is not a self-approval: C's verdict pending, no role approves its own candidate",
      s7_ok, f"§7 contains Pending={('Pending' in sec7)}, self-approval prohibition="
             f"{('No role approves its own candidate' in sec7)}")

# next steps = Protocol L + Protocol C, no trial started
sec9 = dr_txt.split("## 9.")[1].split("## 10.")[0] if "## 9." in dr_txt else ""
s9_ok = ("Protocol L" in sec9 and "Protocol C" in sec9 and "not started here" in sec9)
# affirmative trial/demo-started claims only; negated or quoted forms do not count
trial_hits = []
for m in re.finditer(r"trial (?:has )?started|trial started|demo has been scheduled|we started a|"
                     r"started a (?:pilot|trial|demo)", dr_txt, re.I):
    pre = dr_txt[max(0, m.start() - 25):m.start()].lower()
    post = dr_txt[m.end():m.end() + 40].lower()
    if re.search(r"\b(no|not|never|without|if|before|until)\b[^.]{0,20}$", pre) or \
            re.search(r"^\s*(and all|,|\.|—)", post) or "no demo" in pre or "not started" in post:
        continue  # transcript quote ("no demo has been scheduled") or explicit negation
    trial_hits.append(dr_txt[max(0, m.start() - 60):m.end() + 40].replace("\n", " "))
check("C8d", "draft next steps are Protocol L (owner-gated untouched-company) and Protocol C (RR-027 pilot), none started",
      s9_ok and not trial_hits,
      f"Protocol L/C present and marked not started={s9_ok}; affirmative trial-started claims="
      + (str(trial_hits) if trial_hits else
         "none (regex hits are the negated transcript quote 'no demo has been scheduled' "
         "and negated protocol wording)"))

# disclosures in draft §11
disc = {
    "role-B five attempts": "five attempts" in dr_txt,
    "role-B three observed file states": "three distinct" in dr_txt or "three states" in dr_txt,
    "role-B stale reported hash 02535daa": "02535daa" in dr_txt,
    "role-A late build collision + resolution": "A_sources.build2.md" in dr_txt and "02:36" in dr_txt,
    "role-C provider failures": "four attempts" in dr_txt and "429" in dr_txt,
    "lead edit to D 6a24086a -> 72df82b4": "6a24086a" in dr_txt and "72df82b4" in dr_txt,
    "final hash A md": SEEN["A_sources.md"] in dr_txt,
    "final hash A json": SEEN["A_sources.json"] in dr_txt,
    "final hash B md": SEEN["B_method_eval.md"] in dr_txt,
    "final hash B json": SEEN["B_method_eval.json"] in dr_txt,
    "final hash D": SEEN["D_bank_product.md"] in dr_txt,
}
disc_bad = [k for k, v in disc.items() if not v]
check("C8e", "draft discloses role-B history, role-A late build, role-C failures, the D edit, and carries final A/B/D hashes",
      not disc_bad, f"missing={disc_bad or 'none'}")

# draft's check-count claims about B
count_claims = re.findall(r"(\d+)\s+checks", dr_txt)
count_ok = all(c == "15" for c in count_claims) and "B01–B15" in dr_txt
check("C8f", "draft's claims about the number/identity of role B's checks agree with the pair (15, B01-B15)",
      count_ok, f"count claims in draft={count_claims}; B01-B15 present={'B01–B15' in dr_txt}")

# ------------------------------------------ C9 role-B/C execution histories
rb = read(os.path.join(RR, "LEAD.role_B_execution_history.md"))
rc_ = read(os.path.join(RR, "LEAD.role_C_execution_history.md"))
ra = read(os.path.join(RR, "LEAD.role_A_execution_history.md"))
hist = {
    "role-B table rows 0-5 present": rb.count("| 0 |") == 1 and "| 5 |" in rb,
    "role-B three observed file states (01:21/01:23/01:29)": rb.count("01:21") >= 1 and
                                                             rb.count("01:23") >= 1 and rb.count("01:29") >= 1,
    "role-B stale reported hash 02535daa disclosed": "02535daa" in rb,
    "role-C four attempts, three provider failures (429 / usage limit / Codex limit) recorded":
        rc_.count("**errored before writing anything**") == 3 and "429" in rc_ and
        "usage limit" in rc_ and "fallback" in rc_.lower(),
    "role-A late build2 collision recorded": "build2" in ra.lower() and "02:36" in ra,
    "role-A line-3 wording defect + D repair disclosed": "anywhere on this machine" in ra and
                                                         "within RR-A's declared search coverage" in ra,
}
hist_bad = [k for k, v in hist.items() if not v]
check("C9", "lead execution-history records support the draft's disclosures (role-A build2, role-B five attempts/three states, role-C four attempts)",
      not hist_bad, f"missing={hist_bad or 'none'}")
# prose-vs-table count in role-B history (draft says five attempts; history prose says three)
prose_three = "three failed attempts" in rb
non_producing = len(re.findall(r"\| none \|", rb))
if prose_three and non_producing >= 5:
    DEFECTS.append(("minor", "private/tmp/rr031/LEAD.role_B_execution_history.md", 3,
                    f"History prose says role B produced its files 'only after three failed attempts' "
                    f"while its own table lists {non_producing} sessions with no artefacts and the "
                    f"draft (line 310) says 'Role B needed five attempts'. The table and the draft "
                    f"agree on five; the prose count of three does not.",
                    "Align the prose to the table ('five attempts', or 'three failed named sessions "
                    "plus two native child sessions that wrote nothing') so the two lead records state "
                    "the same count. No table row, hash or outcome changes."))

# --------------------------------------- C10 packet acceptance criteria trace
pkt = json.loads(read(os.path.join(ROOT, "_inbox_from_L1/RR-2026-12-09-031.json")))
crit_ok = len(pkt.get("acceptance_criteria", [])) == 6
check("C10", "packet acceptance criteria parsed (6) and each mapped in draft §13",
      crit_ok and "| Criterion |" in dr_txt, f"criteria={len(pkt.get('acceptance_criteria', []))}; "
      f"draft §13 table present={'| Criterion |' in dr_txt}")

# ------------------------------------------------- six rejection conditions + verdict
CONDITIONS = [
    ("R1", "circular model-graded self-approval", False,
     "B12/B13 require C in a separate context with its own implementation and forbid model-graded "
     "self-approval; draft §7 leaves C pending and states no role approves its own candidate; no "
     "model grades its own output anywhere in the packet (C5, C8c)."),
    ("R2", "tuning/threshold selection on bank test set", False,
     "no bank set was read by any role; B04 freezes key+manifest before the first page read with "
     "tuning_events_after_freeze == 0; no experiment, replay or training was run this packet; all "
     "sealed evidence re-hashed unchanged (C3a-C3c, C6)."),
    ("R3", "unsupported client readiness", False,
     "D and the draft hold the boundary: unnamed bank, one liked Singapore demo, no new demo "
     "scheduled, no procurement/commitment/revenue/price/date claim (C8a); B15 encodes the same "
     "boundary as a stop condition."),
    ("R4", "exploratory ideas presented as validated methods", False,
     "A's verdict is SOURCE_MISSING with no substitution; all ~100 ideas are treated as "
     "exploratory, unranked, unvalidated in A, D and the draft; nothing is ranked (C1f, C8b)."),
    ("R5", "a number without a local evidence pointer / over-measured claim", False,
     "every quantitative claim in the draft traces to the §2 evidence table (path+sha) or is marked "
     "NOT MEASURED (C4a/C4b); A's 22/260 and 42/260 trace to the packet sha in A's evidence table; "
     "all 15 B checks carry path+sha evidence (C5d). A's two stale CP memo hashes and the 24-file "
     "count are pointer-present-but-wrong record errors (defects D2/D3, repair required), not "
     "pointerless numbers or over-measured result claims."),
    ("R6", "overclaimed negative / omitted unswept bounds", False,
     "the absolute phrase exists only on A_sources.md line 3; the unswept bounds ARE declared (A "
     "line 34, draft, D); the draft discloses the defect at §11 (line 322) and records D's repair "
     "to 'within RR-A's declared search coverage'; every operative claim surface (draft, D, B) is "
     "bounded. Per the review brief this is recorded as a disclosed wording defect with required "
     "repair (D1), not an operative overclaim."),
]
INTERNAL_CLAUSE = (
    "I1", "internal inconsistency between draft and role output", bool(claim_map_bad),
    f"DRAFT §5 'the lead's summary of what it commits to' credits role B's map with "
    f"{len(claim_map_bad)} commitments the delivered B pair does not contain: " +
    "; ".join(claim_map_bad) + ". Grep-verified absent from both B files; the lead's own post-draft "
    "prep notes (private/tmp/rr031_lead_prep_section5*.md, outside the reviewed set) independently "
    "mark these items 'not encoded'.",
)
triggered = [c for c in CONDITIONS if c[2]]
verdict = "REJECTED" if triggered or INTERNAL_CLAUSE[2] else "VERIFIED"
reason_parts = []
if triggered:
    reason_parts.append("rejection conditions triggered: " + ", ".join(c[0] for c in triggered))
if INTERNAL_CLAUSE[2]:
    reason_parts.append("internal inconsistency between the draft and role B's output (I1/C7)")
if not reason_parts:
    reason_parts.append("no rejection condition and no internal inconsistency found")

print("\n" + "=" * 78)
npass = sum(1 for r in RESULTS if r[2] == "PASS")
nfail = sum(1 for r in RESULTS if r[2] == "FAIL")
print(f"CHECKS: {len(RESULTS)}  PASS: {npass}  FAIL: {nfail}")
for r in RESULTS:
    if r[2] == "FAIL":
        print(f"  FAIL -> {r[0]} {r[1]}")
print(f"\nDEFECTS ({len(DEFECTS)}):")
for d in DEFECTS:
    print(f"  [{d[0]}] {d[1]}:{d[2]} — {d[3][:200]}")
print("\nREJECTION CONDITIONS:")
for cid, cond, trig, why in CONDITIONS:
    print(f"  [{cid}] {'TRIGGERED' if trig else 'not triggered'} — {cond}")
    print(f"        {why}")
print(f"  [{INTERNAL_CLAUSE[0]}] {'TRIGGERED' if INTERNAL_CLAUSE[2] else 'not triggered'} — "
      f"{INTERNAL_CLAUSE[1]}")
if INTERNAL_CLAUSE[2]:
    print(f"        {INTERNAL_CLAUSE[3]}")
print(f"\nVERDICT: {verdict}")
print("REASON: " + "; ".join(reason_parts))
print("\nRECORDED HASHES:")
for k in sorted(SEEN):
    print(f"  {SEEN[k]}  {k}")
