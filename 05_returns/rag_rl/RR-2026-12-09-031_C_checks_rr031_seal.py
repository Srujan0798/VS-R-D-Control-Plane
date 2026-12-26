#!/usr/bin/env python3
"""RR-C seal-time confirmation review — packet RR-2026-12-09-031 (round 3).

Read-only: sha256, json/csv parses, greps, find-equivalent recounts, cmp,
difflib. No writes, no network, no experiment, no model call. Run:

    python3 private/tmp/rr031/C_checks_rr031_seal.py

Prints one line per check, then `CHECKS: N  PASS: N  FAIL: N`. Exit 0 when
every check passes, 1 when any fails.

Design note (why this script does not pin everything): after this verdict the
lead will (a) add a `### 7.4` subsection to the return, (b) add three section-12
artefact-table rows for C's three seal-round files, (c) re-seal (the return's
hash and byte count change), and (d) append a fourth STATUS.log row. Therefore:

  * files that never change again are pinned BY HASH (frozen subject, role
    outputs, archives, build2, mental model, role-B history, sealed baseline,
    prep files, round-1 and round-2 C artefacts, sealed returns, sources);
  * the four lead-owned files that legitimately moved after the round-2 verdict
    (LEAD.verifications.md, LEAD.role_A_execution_history.md,
    LEAD.role_C_execution_history.md, private/tmp/rr031_seal.sh) are checked by
    CONTENT, never by hash, because a hash pin would be stale by construction;
  * the three return copies are compared TO EACH OTHER (mutual cmp, one sha256,
    one byte count); their hash and byte count are recorded as observations at
    run time, never as expected values;
  * the return's section 12 is not required to list C's three new files (it
    will not, by design); the completeness check excludes exactly those three
    and says so;
  * STATUS.log is checked append-only (first 643 lines pinned, the three RR031
    rows present with the required shape); the log is NOT required to end with
    them, because a fourth row will be appended at the re-seal.
"""
import csv
import difflib
import glob
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RR = HERE                                        # private/tmp/rr031
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CP = os.path.expanduser("~/Desktop/VS R&D CP/05_returns/rag_rl")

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


def paragraphs(txt):
    return [p for p in re.split(r"\n\s*\n", txt) if p.strip()]


HEX = re.compile(r"\b[0-9a-f]{64}\b")

# ============================================================== pinned hashes
# The frozen set: files that will never change again.
FROZEN_SUBJECT = {
    "DRAFT.integrated.md": "d7c1789e9dc152a9fb22b1d279652312294dca897e279ea04798808d2f466218",
    "A_sources.md": "c57a5f087408c975108b2d9c569a9f3cc44c746ca0b1404bd045ff2f1bce7a65",
    "A_sources.json": "e08abd727042ffc25d976382203a3c6e279861ec587cf32ccb7e71ae147b3efe",
    "B_method_eval.md": "ea44ebb883c4f55183c3e5895f0869039f5226258ff195e16c46227c37dadece",
    "B_method_eval.json": "f9c96a01d62c7361782f1b798440bdb0049e81a0455d584a3981b70070c95283",
    "D_bank_product.md": "e8abc3e67f10d90a0795d55a997d02a6cc1ec808ae24b28d171e0a5a5b85301d",
}
FROZEN_RECORDS = {
    "A_sources.pre-repair.md": "d880aecafd64183cb672125afe08cc522a0853f45306cfba0f9ad7cc60c45e7e",
    "A_sources.pre-repair.json": "8d999ef541310bc1aaa8b8808d0b89247562f4641a3018b57de1e201b120485e",
    "B_method_eval.pre-repair.md": "08d1635af28a375f7bd686e0ac39685424caa3ac216e2d4b256e568e6305ce86",
    "B_method_eval.pre-repair.json": "a5921a88212928152d9d10500abf4e600f95794f3e08d76058018d16aecb6b54",
    "D_bank_product.pre-repair.md": "72df82b475bb6cce74ad7fc34e9a238519b22e220db7ee86cdd79ff82833a61c",
    "A_sources.build2.md": "05c926e12b90fd4ce665324791a5cf083ca0424f4f5ca6f5caca21c0cd3fe2a3",
    "A_sources.build2.json": "8016b9ae358cf52ff0714ad1e9cdd8ceaeca199832e9968c38e5fb3bbfea80f7",
    "LEAD.mental_model.md": "f3a02927b12df0195e229eb6b4e5310332a95740be275d93d440a7cdbc22f242",
    "LEAD.role_B_execution_history.md": "47ef6c91f3144b7e73bbd42b4ec13f10d65fe6fc2b10155c136667112625ba0a",
    "LEAD.sealed-baseline.sha256": "24a3d3a7c0a5e3c0e3e4f41bfbee99b79c9507b1a03b7a4caedaa4b2324067b1",
}
PREP = {
    os.path.join(ROOT, "private/tmp/rr031_lead_prep_section5.md"):
        "2f9b08a45aee2869af5eab666cb4c442ec75923d213e644d059e8cafb29c2cc5",
    os.path.join(ROOT, "private/tmp/rr031_lead_prep_section5b.md"):
        "07275cc8dce34abd77db8e6af985ab8cb38e2eb556deff2f11b881cceb917995",
    os.path.join(ROOT, "private/tmp/rr031_lead_prep_section5c.md"):
        "6d6260742a84d0d92d7bc9eaed5d78c2a7d227acb3c2376248e9260a2d8ff095",
}
ROUND1 = {
    "C_checks_rr031.py": "ef90873eb49c7af0fe823bfe15bfe8eb5258af094cd5cb1e6d6b2fd06139acbf",
    "C_review.md": "4c671cc707623748419fc4e5789f2ba09d2e0b8abe96650ebdd8f58655da65da",
    "C_review.json": "1f973dcbfae5b4e9699f886a0ded7502b7701daa3dc0243cba3c614f50ffba4d",
}
ROUND1_ARCH = {
    "C_checks_rr031.round1.py": "ef90873eb49c7af0fe823bfe15bfe8eb5258af094cd5cb1e6d6b2fd06139acbf",
    "C_review.round1.md": "4c671cc707623748419fc4e5789f2ba09d2e0b8abe96650ebdd8f58655da65da",
    "C_review.round1.json": "1f973dcbfae5b4e9699f886a0ded7502b7701daa3dc0243cba3c614f50ffba4d",
}
ROUND2 = {
    "C_checks_rr031_repair.py": "6688f8e12f76ebbac7f6bd2ee32ca64e5165e4ca2b7f3e270e713cfb646ec92b",
    "C_review_repair.md": "008560b3ceebd27867721ff5930923eaf982141e12ee2afb1a663aa12302cc2e",
    "C_review_repair.json": "4d336212f304116f9ccbfaf1307b7c3dbf899b4d60a852e2ec4ab06b34eb9f51",
}
SEALED_RETURNS = {
    "RETURN.rr-2026-12-08-027.md": "df1ac6934126736a02d82132256ea92aa83ac9473857d8c0eccabdc1178f778a",
    "RETURN.rr-2026-12-08-028.md": "3cafac6eb4645805c9131371972d33f9ffeb81dc4be5e469d804d822046ae181",
    "RETURN.rr-2026-12-09-029.md": "61e05078eba343fad0db381682bf8e9826e070e6d3eb9ef86a313586a0d88986",
    "RETURN.rr-2026-12-09-030.md": "9e8c73887f59325e25bfc5c7a69036e15bf744eb339ced13d59130d52e19dbda",
}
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
    "private/tmp/rr027/RUNBOOK.15min.rr027.md":
        "95ed06de440f39dcec253a95d45c5686d85b7fb2d1c9a3f42ed213c4fbc138d7",
    "private/tmp/rr027/PILOT.rr027.md":
        "e93e0d91027ea588c03ed4b6e6357e2c3c163d726d5ca0f756140eea34c0c7d9",
}
# Hashes that must never appear as live pointers anywhere.
NEVER_LIVE = ["c5af2bd5d911288ab812b768c1911e06777f3f000f7d76f00163e804720e33bf",
              "f959d8574c2eb9790cc8b6a5841ad7df9a9721479d109be65463e81256b53085",
              "d7a23dc2", "8770a5a2", "22ed963a", "bfd475c1"]
# Seal-script hashes: no claim-bearing file may quote any of them (the return's
# section 12 says the seal script's own hash is printed at seal).
SEAL_HASH_PREFIXES = ["5eae43c0", "973a6b12", "05c7b052"]

# ==================================================== S01 frozen subject bytes
bad = []
for fn, want in FROZEN_SUBJECT.items():
    got = sha256(rrp(fn))
    if got != want:
        bad.append("%s: want %s.. got %s.." % (fn, want[:12], got[:12]))
dsize = os.path.getsize(rrp("DRAFT.integrated.md"))
if dsize != 70530:
    bad.append("draft bytes=%d want 70530" % dsize)
check("S01", "the frozen subject is byte-identical to the bytes round 2 verified "
      "(draft + A + B + D, draft 70,530 bytes)",
      not bad, "6 files re-hashed against the round-2 pins; draft bytes=%d; problems=%s"
      % (dsize, bad or "none"))

# ==================================================== S02 frozen lead records
bad = []
for fn, want in FROZEN_RECORDS.items():
    if sha256(rrp(fn)) != want:
        bad.append(fn)
for p, want in PREP.items():
    if not os.path.exists(p) or sha256(p) != want:
        bad.append(os.path.basename(p))
check("S02", "the frozen lead records (5 pre-repair archives, build2 pair, mental "
      "model, role-B history, sealed baseline, 3 prep files) are unchanged",
      not bad, "13 files re-hashed against the round-2 pins; problems=%s" % (bad or "none"))

# ==================================================== S03 round-1 preserved
bad = []
for a, b in [("C_checks_rr031.py", "C_checks_rr031.round1.py"),
             ("C_review.md", "C_review.round1.md"),
             ("C_review.json", "C_review.round1.json")]:
    rc, _ = sh(["cmp", "-s", rrp(a), rrp(b)])
    if rc != 0:
        bad.append("%s differs from its .round1. archive" % a)
for fn, want in list(ROUND1.items()) + list(ROUND1_ARCH.items()):
    if sha256(rrp(fn)) != want:
        bad.append("%s hash moved" % fn)
l1 = read(rrp("C_review.md")).rstrip("\n").split("\n")[-1]
l2 = read(rrp("C_review.round1.md")).rstrip("\n").split("\n")[-1]
if l1 != "VERDICT: REJECTED" or l2 != "VERDICT: REJECTED":
    bad.append("round-1 last line wrong: %r / %r" % (l1, l2))
check("S03", "round-1 deliverables and their .round1. archives are byte-identical "
      "and still end in VERDICT: REJECTED",
      not bad, "3 cmp pairs clean; 6 hashes match (ef90873e/4c671cc7/1f973dcb); "
      "last lines=%r; problems=%s" % (l1, bad or "none"))

# ==================================================== S04 round-2 preserved
bad = []
for fn, want in ROUND2.items():
    if sha256(rrp(fn)) != want:
        bad.append("%s hash moved" % fn)
l2r = read(rrp("C_review_repair.md")).rstrip("\n").split("\n")[-1]
if l2r != "VERDICT: VERIFIED":
    bad.append("round-2 last line=%r" % l2r)
# There are no .round2. archives by design: the round-2 files are pinned above
# and their hashes are the ones LEAD.verifications.md section 15 records.
ver2 = read(rrp("LEAD.verifications.md"))
for want in ROUND2.values():
    if want not in ver2:
        bad.append("verifications section 15 does not quote %s.." % want[:12])
check("S04", "round-2 deliverables are unchanged (pinned by hash; no .round2. "
      "archives exist by design) and section 15 quotes exactly those hashes",
      not bad, "3 hashes match (6688f8e1/008560b3/4d336212); md last line=%r; "
      "section-15 cross-quote=%s; problems=%s"
      % (l2r, all(w in ver2 for w in ROUND2.values()), bad or "none"))

# ==================================================== S05 sealed baseline
rc, out = sh(["shasum", "-a", "256", "-c", rrp("LEAD.sealed-baseline.sha256")])
ok_n, fail_n = out.count(": OK"), out.count("FAILED")
check("S05", "LEAD.sealed-baseline.sha256 still verifies 8/8 from the repo root",
      rc == 0 and ok_n == 8 and fail_n == 0, "%d OK, %d FAILED, rc=%d" % (ok_n, fail_n, rc))

# ==================================================== S06 freeze manifests
frz = []
for m, want in [(os.path.join(ROOT, "private/boss/engine-freeze-v18-2026-12-06.sha256"), 9),
                (os.path.join(ROOT, "private/boss/keys-freeze-2026-12-03.sha256"), 12)]:
    rc, out = sh(["shasum", "-a", "256", "-c", m])
    frz.append((os.path.basename(m), out.count(": OK"), out.count("FAILED"), rc, want))
rc, out = sh(["shasum", "-a", "256", "-c", "cheaper_ranker_pools.sha256"],
             cwd=os.path.join(ROOT, "private/experiment/n2"))
frz.append(("cheaper_ranker_pools.sha256", out.count(": OK"), out.count("FAILED"), rc, 54))
frz_bad = [f for f in frz if f[1] != f[4] or f[2] != 0 or f[3] != 0]
check("S06", "the three freeze manifests verify unchanged (engine 9 / keys 12 / pools 54)",
      not frz_bad, "; ".join("%s=%d OK" % (f[0], f[1]) for f in frz) +
      ("; problems=%s" % frz_bad if frz_bad else ""))

# ==================================================== S07 sealed returns
bad = [fn for fn, want in SEALED_RETURNS.items()
       if sha256(os.path.join(ROOT, "experiment", fn)) != want]
cmp_bad = []
for a, b in [("RETURN.rr-2026-12-08-027.md", "RR-2026-12-08-027_return.md"),
             ("RETURN.rr-2026-12-08-028.md", "RR-2026-12-08-028_return.md"),
             ("RETURN.rr-2026-12-09-029.md", "RR-2026-12-09-029_return.md"),
             ("RETURN.rr-2026-12-09-030.md", "RR-2026-12-09-030_return.md")]:
    rc, _ = sh(["cmp", "-s", os.path.join(ROOT, "experiment", a), os.path.join(CP, b)])
    if rc != 0:
        cmp_bad.append(a)
check("S07", "the four sealed prior returns are unchanged and cmp-clean against "
      "their CP copies",
      not bad and not cmp_bad,
      "4 shas match (027 df1ac693, 028 3cafac6e, 029 61e05078, 030 9e8c7388); "
      "cp_cmp_problems=%s" % (cmp_bad or "none"))

# ==================================================== the three return copies
SRC_RET = rrp("RR-2026-12-09-031_return.md")
EXP_RET = os.path.join(ROOT, "experiment/RETURN.rr-2026-12-09-031.md")
CP_RET = os.path.join(CP, "RR-2026-12-09-031_return.md")
copies = [("private/tmp/rr031/RR-2026-12-09-031_return.md", SRC_RET),
          ("experiment/RETURN.rr-2026-12-09-031.md", EXP_RET),
          ("VS R&D CP/05_returns/rag_rl/RR-2026-12-09-031_return.md", CP_RET)]
ret_sha = {}
ret_bytes = {}
copy_bad = []
for label, p in copies:
    if not os.path.exists(p):
        copy_bad.append("%s missing" % label)
        continue
    ret_sha[label] = sha256(p)
    ret_bytes[label] = os.path.getsize(p)
if not copy_bad:
    rc1, _ = sh(["cmp", "-s", SRC_RET, EXP_RET])
    rc2, _ = sh(["cmp", "-s", SRC_RET, CP_RET])
    rc3, _ = sh(["cmp", "-s", EXP_RET, CP_RET])
    if rc1 or rc2 or rc3:
        copy_bad.append("cmp rc=%d/%d/%d" % (rc1, rc2, rc3))
    if len(set(ret_sha.values())) != 1:
        copy_bad.append("sha256 diverges: %s" % sorted(set(ret_sha.values())))
    if len(set(ret_bytes.values())) != 1:
        copy_bad.append("byte counts diverge: %s" % sorted(set(ret_bytes.values())))
OBSERVED_RETURN_SHA = ret_sha.get(copies[0][0], "missing")
OBSERVED_RETURN_BYTES = ret_bytes.get(copies[0][0], 0)
check("S08", "the three return copies are byte-identical to EACH OTHER (mutual cmp, "
      "one sha256, one byte count) — hash and byte count recorded as run-time "
      "observations, NOT pinned expectations",
      not copy_bad,
      "observed sha256=%s, bytes=%d (observation only, will change at the final "
      "re-seal); problems=%s" % (OBSERVED_RETURN_SHA, OBSERVED_RETURN_BYTES,
                                 copy_bad or "none"))

ret = read(SRC_RET)
ret_norm = re.sub(r"\s+", " ", ret)
ret_lines = ret.split("\n")

# ==================================================== S09 return structure
heads = [(i + 1, l) for i, l in enumerate(ret_lines) if l.startswith("## ")]
nums = []
for _, h in heads:
    m = re.match(r"## (\d+)\.", h)
    nums.append(m.group(1) if m else "?")
sec12 = any(h.startswith("## 12.") for _, h in heads)
sub7 = re.findall(r"^### 7\.\d", ret, re.M)
struct_bad = []
if len(heads) != 13 or nums != [str(i) for i in range(1, 14)]:
    struct_bad.append("headings=%s" % nums)
if not sec12:
    struct_bad.append("no section 12")
for s in ["### 7.1", "### 7.2", "### 7.3"]:
    if s not in ret:
        struct_bad.append("missing %s" % s)
# ### 7.4 is deliberately NOT required: the lead adds it after this verdict.
check("S09", "the return still has its 13 numbered ## sections (1..13), section 12, "
      "and 7.1/7.2/7.3; ### 7.4 is NOT required (it is added after this verdict)",
      not struct_bad,
      "headings=%s; ### 7.4 present=%s (not required); problems=%s"
      % (nums, "### 7.4" in ret, struct_bad or "none"))

# ==================================================== S10 section 12 hex rows
i12 = next(i for i, h in heads if h.startswith("## 12."))
sec12_lines = []
for l in ret_lines[i12:]:
    if l.startswith("## ") and not l.startswith("## 12."):
        break
    sec12_lines.append(l)


def resolve(path):
    if path.startswith("VS R&D CP"):
        return os.path.expanduser("~/Desktop/" + path)
    return os.path.join(ROOT, path)


hex_row_bad = []
hex_rows = 0
for l in sec12_lines:
    m = re.match(r"^\| `([^`]+)` \| `([0-9a-f]{64})`", l)
    if not m:
        continue
    hex_rows += 1
    path, want = m.group(1), m.group(2)
    full = resolve(path)
    if not os.path.exists(full):
        hex_row_bad.append("%s missing on disk" % path)
    elif sha256(full) != want:
        hex_row_bad.append("%s: row %s.. disk %s.." % (path, want[:12], sha256(full)[:12]))
check("S10", "every section-12 row that carries a sha256 equals the file's current "
      "hash on disk (includes the rows for LEAD.verifications.md, role_A, role_C "
      "and the five role outputs)",
      not hex_row_bad, "%d hex rows checked; mismatches=%s" % (hex_rows, hex_row_bad or "none"))

# ==================================================== S11 section 12 completeness
# C's three new seal-round files are EXCLUDED by design: the lead adds their rows
# only after this verdict lands (each will say its hash is printed at seal).
REQUIRED_ROWS = [
    "private/tmp/rr031/RR-2026-12-09-031_return.md",
    "experiment/RETURN.rr-2026-12-09-031.md",
    "VS R&D CP/05_returns/rag_rl/RR-2026-12-09-031_return.md",
    "private/tmp/rr031/DRAFT.integrated.md",
    "private/tmp/rr031/LEAD.verifications.md",
    "private/tmp/rr031/LEAD.role_B_execution_history.md",
    "private/tmp/rr031/LEAD.role_A_execution_history.md",
    "private/tmp/rr031/LEAD.role_C_execution_history.md",
    "private/tmp/rr031/A_sources.md",
    "private/tmp/rr031/A_sources.json",
    "private/tmp/rr031/A_sources.pre-repair.md",
    "private/tmp/rr031/A_sources.pre-repair.json",
    "private/tmp/rr031/A_sources.build2.md",
    "private/tmp/rr031/A_sources.build2.json",
    "private/tmp/rr031/B_method_eval.md",
    "private/tmp/rr031/B_method_eval.json",
    "private/tmp/rr031/B_method_eval.pre-repair.md",
    "private/tmp/rr031/B_method_eval.pre-repair.json",
    "private/tmp/rr031/D_bank_product.md",
    "private/tmp/rr031/D_bank_product.pre-repair.md",
    "private/tmp/rr031/LEAD.mental_model.md",
    "private/tmp/rr031/LEAD.sealed-baseline.sha256",
    "private/tmp/rr031/C_checks_rr031.py",
    "private/tmp/rr031/C_review.md",
    "private/tmp/rr031/C_review.json",
    "private/tmp/rr031/C_checks_rr031.round1.py",
    "private/tmp/rr031/C_review.round1.md",
    "private/tmp/rr031/C_review.round1.json",
    "private/tmp/rr031_lead_prep_section5.md",
    "private/tmp/rr031_lead_prep_section5b.md",
    "private/tmp/rr031_lead_prep_section5c.md",
    "private/tmp/rr031/C_checks_rr031_repair.py",
    "private/tmp/rr031/C_review_repair.md",
    "private/tmp/rr031/C_review_repair.json",
    "private/tmp/rr031_seal.sh",
    "private/tmp/rr031/STATUS.rr031.rows.txt",
]
row_cells = []
for l in sec12_lines:
    m = re.match(r"^\| `([^`]+)` \|", l)
    if m:
        row_cells.append(m.group(1))
missing_rows = [p for p in REQUIRED_ROWS if p not in row_cells]
excluded = ["private/tmp/rr031/C_checks_rr031_seal.py",
            "private/tmp/rr031/C_review_seal.md",
            "private/tmp/rr031/C_review_seal.json"]
check("S11", "section 12 lists every artefact row it must — EXCLUDING exactly C's "
      "three new seal-round files (C_checks_rr031_seal.py, C_review_seal.md, "
      "C_review_seal.json), which the lead adds only after this verdict",
      not missing_rows,
      "%d rows present, %d required (36, three new files excluded by design); "
      "missing=%s" % (len(row_cells), len(REQUIRED_ROWS), missing_rows or "none"))

# ==================================================== S12 verifications content
ver_bad = []
for needle in ["## 15.", "CHECKS: 27  PASS: 27  FAIL: 0"] + list(ROUND2.values()) + \
              ["VERDICT: VERIFIED"]:
    if needle not in ver2:
        ver_bad.append("missing %s" % (needle[:40] + ("…" if len(needle) > 40 else "")))
for stale in ["c5af2bd5", "f959d857", "d7a23dc2", "8770a5a2", "22ed963a"]:
    if stale in ver2:
        ver_bad.append("stale %s still present" % stale)
check("S12", "LEAD.verifications.md (checked by content, not hash) carries section 15 "
      "with the 27/27/0 result, C's three round-2 hashes and VERDICT: VERIFIED, and "
      "carries none of the five stale hashes",
      not ver_bad, "sha256 observed=%s.. (observation only); problems=%s"
      % (sha256(rrp("LEAD.verifications.md"))[:12], ver_bad or "none"))

# ==================================================== S13 role_A content
ra = read(rrp("LEAD.role_A_execution_history.md"))
ra_bad = []
for needle in ["c57a5f087408c975", "e08abd727042ffc2", "13,801", "11,624"]:
    if needle not in ra:
        ra_bad.append("missing %s" % needle)
for stale in ["c5af2bd5", "f959d857"]:
    if stale in ra:
        ra_bad.append("stale %s still present" % stale)
# the corrected byte counts must be the TRUE sizes of the two A files
true_sizes = (os.path.getsize(rrp("A_sources.md")), os.path.getsize(rrp("A_sources.json")))
if true_sizes != (13801, 11624):
    ra_bad.append("A file sizes on disk are %s, not 13,801/11,624" % (true_sizes,))
check("S13", "LEAD.role_A_execution_history.md (content, not hash) carries the corrected "
      "canonical hashes c57a5f08../e08abd72.. with byte counts 13,801/11,624 that equal "
      "the true sizes of the pinned A files, and no stale role-A hash",
      not ra_bad, "sha256 observed=%s.. (observation only); A bytes on disk=%d/%d; "
      "problems=%s" % (sha256(rrp("LEAD.role_A_execution_history.md"))[:12],
                       true_sizes[0], true_sizes[1], ra_bad or "none"))

# ==================================================== S14 role_C content
rc_hist = read(rrp("LEAD.role_C_execution_history.md"))
rc_bad = []
for needle in ["VERIFIED", "2c8f53f6"] + list(ROUND2.values()):
    if needle not in rc_hist:
        rc_bad.append("missing %s" % (needle[:40] + ("…" if len(needle) > 40 else "")))
check("S14", "LEAD.role_C_execution_history.md (content, not hash) records the "
      "round-2 VERIFIED verdict, C's three file hashes and the cancelled-session row",
      not rc_bad, "sha256 observed=%s.. (observation only); problems=%s"
      % (sha256(rrp("LEAD.role_C_execution_history.md"))[:12], rc_bad or "none"))

# ==================================================== S15 seal script structure
seal_path = os.path.join(ROOT, "private/tmp/rr031_seal.sh")
seal_txt = read(seal_path)
seal_now = sha256(seal_path)
sl_bad = []
steps = re.findall(r"=== (\d+)\.", seal_txt)
if steps != [str(i) for i in range(1, 10)]:
    sl_bad.append("numbered steps=%s" % steps)
if "SEAL SEQUENCE COMPLETE" not in seal_txt:
    sl_bad.append("missing SEAL SEQUENCE COMPLETE marker")
for dest in ["private/tmp/rr031/RR-2026-12-09-031_return.md",
             "experiment/RETURN.rr-2026-12-09-031.md",
             "VS R&D CP/05_returns/rag_rl/RR-2026-12-09-031_return.md"]:
    if dest not in seal_txt:
        sl_bad.append("destination missing: %s" % dest)
n_cmp = len(re.findall(r'^cmp "', seal_txt, re.M))   # "$SRC" vs "$EXP", "$SRC" vs "$CP", "$EXP" vs "$CP"
n_shasum3 = len(re.findall(r'^shasum -a 256 "\$SRC" "\$EXP" "\$CP"$', seal_txt, re.M))
n_wc3 = len(re.findall(r'^wc -c "\$SRC" "\$EXP" "\$CP"$', seal_txt, re.M))
n_cp = len(re.findall(r'^cp "\$SRC"', seal_txt, re.M))
if n_cmp != 3:
    sl_bad.append("cmp comparisons=%d want 3" % n_cmp)
if n_shasum3 != 1:
    sl_bad.append("three-way sha256 calls=%d want 1" % n_shasum3)
if n_wc3 != 1:
    sl_bad.append("three-way byte counts=%d want 1" % n_wc3)
if n_cp != 2:
    sl_bad.append("cp copies=%d want 2" % n_cp)
n_rows = seal_txt.count("STATUS.rr031.rows.txt")
if n_rows != 1:
    sl_bad.append("STATUS.rr031.rows.txt mentions=%d want exactly 1" % n_rows)
# no claim-bearing file may quote any seal-script hash
claim_files = [SRC_RET, EXP_RET, CP_RET,
               rrp("A_sources.md"), rrp("A_sources.json"),
               rrp("B_method_eval.md"), rrp("B_method_eval.json"),
               rrp("D_bank_product.md"), rrp("DRAFT.integrated.md"),
               rrp("LEAD.mental_model.md"), rrp("LEAD.verifications.md"),
               rrp("LEAD.role_A_execution_history.md"),
               rrp("LEAD.role_B_execution_history.md"),
               rrp("LEAD.role_C_execution_history.md"),
               rrp("STATUS.rr031.rows.txt"),
               os.path.join(ROOT, "STATUS.log")]
quoted = []
for p in claim_files:
    if not os.path.exists(p):
        continue
    t = read(p)
    for pref in SEAL_HASH_PREFIXES + [seal_now[:8]]:
        if pref in t:
            quoted.append("%s quotes %s" % (os.path.basename(p), pref))
# the return's own section-10 sentence and section-12 row must agree. NB: the
# return's section 7.3 quotes the OLD phrase "with its sha256" while describing
# defect D8 — that is a defect record, not a claim, so only the operative
# section-10 sentence and the section-12 row are judged here.
s10_ok = any("listed in the §12 artefact table; its own hash is printed at seal" in l
             for l in ret_lines)
seal_row12 = next((l for l in sec12_lines if l.startswith("| `private/tmp/rr031_seal.sh`")), "")
if not s10_ok:
    sl_bad.append("return section-10 seal sentence missing/changed")
if not seal_row12.rstrip().endswith("its own hash is printed at seal |") or \
        HEX.search(seal_row12) is not None:
    sl_bad.append("return section-12 seal row missing or carries a hex")
check("S15", "the seal script is judged STRUCTURALLY (its hash is not a claim "
      "anywhere): exactly 9 numbered steps, the completion marker, the three "
      "destinations, 3 cmp + one three-way sha256 + one three-way byte count + 2 "
      "copies, exactly one STATUS.rr031.rows.txt mention, no claim file quotes any "
      "seal hash, and the return's section-10 sentence agrees with its section-12 row",
      not sl_bad and not quoted,
      "observed seal-script sha256=%s (recorded as an observation, not an "
      "expectation); steps=%s; rows.txt mentions=%d; files quoting a seal hash=%s; "
      "problems=%s" % (seal_now, steps, n_rows, quoted or "none", sl_bad or "none"))

# ==================================================== S16 printed-at-seal backing
# Conditional by design: it validates any section-12 row that claims a hash is
# printed at seal — including the three rows the lead will add for C's new files.
pats_rows = []
for l in sec12_lines:
    m = re.match(r"^\| `([^`]+)` \| (.*)$", l)
    if m and "printed at seal" in m.group(2):
        pats_rows.append(m.group(1))
unbacked = []
for path in pats_rows:
    base = os.path.basename(path)
    if path not in seal_txt and base not in seal_txt:
        unbacked.append(path)
check("S16", "every section-12 row that claims 'its own hash is printed at seal' is "
      "backed by the seal script actually hashing that file (conditional check: it "
      "also covers the three rows the lead will add for C's seal-round files, so the "
      "script must hash those at the final seal)",
      not unbacked, "%d print-at-seal rows=%s; unbacked=%s"
      % (len(pats_rows), [os.path.basename(p) for p in pats_rows], unbacked or "none"))

# ==================================================== S17 STATUS.log append-only
status_path = os.path.join(ROOT, "STATUS.log")
status = read(status_path)
s_lines = status.split("\n")
if s_lines and s_lines[-1] == "":
    s_lines = s_lines[:-1]
st_bad = []
if len(s_lines) < 646:
    st_bad.append("log has %d lines, want >= 646" % len(s_lines))
first643 = ("\n".join(s_lines[:643]) + "\n").encode("utf-8")
h643 = hashlib.sha256(first643).hexdigest()
if h643 != "2852ef9f7f0a00d75e900b86591fe5522884ff09d13dfa8d56c53321e1521448":
    st_bad.append("first 643 lines hash=%s.." % h643[:12])
shape = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2} \| .+ \| .+ \| returned 0$")
rr_rows = s_lines[643:646]
for i, l in enumerate(rr_rows):
    if not shape.match(l):
        st_bad.append("line %d does not match the row shape" % (644 + i))
    if "RR-2026-12-09-031" not in l:
        st_bad.append("line %d is not an RR031 row" % (644 + i))
# rows.txt: the three appended rows, verbatim findable in the log; the log is NOT
# required to end with them (a fourth row comes at the re-seal).
rows_txt_p = rrp("STATUS.rr031.rows.txt")
rows_txt_ok = False
rows_detail = "rows.txt missing"
if os.path.exists(rows_txt_p):
    rt = [l for l in read(rows_txt_p).split("\n") if l.strip()]
    in_log = all(l in status for l in rt)
    shapes = all(shape.match(l) for l in rt)
    rows_txt_ok = len(rt) >= 3 and in_log and shapes and \
        all("RR-2026-12-09-031" in l for l in rt)
    rows_detail = "%d lines, all shaped=%s, all found in log=%s" % (len(rt), shapes, in_log)
if not rows_txt_ok:
    st_bad.append("rows.txt: " + rows_detail)
check("S17", "STATUS.log is append-only: the first 643 lines still hash to "
      "2852ef9f…, the three RR031 rows (644-646) are present with the "
      "YYYY-MM-DD HH:MM | step | text | returned 0 shape, rows.txt carries them — "
      "and the log is NOT required to end with them (a fourth row follows the re-seal)",
      not st_bad, "log lines=%d (>=646); first643 sha=%s..; rows.txt: %s; "
      "problems=%s" % (len(s_lines), h643[:12], rows_detail, st_bad or "none"))

# ==================================================== S18 CP role copies
cp_bad = []
for fn in ["A_sources.md", "A_sources.json", "B_method_eval.md", "B_method_eval.json",
           "D_bank_product.md"]:
    cp = os.path.join(CP, "RR-2026-12-09-031_%s" % fn)
    rc, _ = sh(["cmp", "-s", rrp(fn), cp])
    if rc != 0:
        cp_bad.append(fn)
check("S18", "the five CP role copies still cmp clean against the canonical role files",
      not cp_bad, "5 cmp comparisons; problems=%s" % (cp_bad or "none"))

# ==================================================== S19 A_sources.json
a_json_txt = read(rrp("A_sources.json"))
A_json = None
a_bad = []
try:
    A_json = json.loads(a_json_txt)
except Exception as e:                                   # noqa: BLE001
    a_bad.append("parse error: %s" % e)
if A_json is not None:
    if A_json.get("verdict") != "SOURCE_MISSING":
        a_bad.append("verdict=%r" % A_json.get("verdict"))
    phases = A_json.get("phases", [])
    if len(phases) != 4:
        a_bad.append("phases=%d" % len(phases))
    for ph in phases:
        if ph.get("local_path") or ph.get("sha256") or ph.get("title") or \
                ph.get("receipt_proven") is not False:
            a_bad.append("phase %s fabricates a receipt" % ph.get("phase"))
    if not A_json.get("coverage_bounds"):
        a_bad.append("coverage_bounds empty")
check("S19", "A_sources.json still parses and still reports SOURCE_MISSING with four "
      "receipt-proven-false phases and declared coverage bounds",
      not a_bad, "verdict=%s; phases=%d; problems=%s"
      % (A_json.get("verdict") if A_json else "n/a",
         len(A_json.get("phases", [])) if A_json else 0, a_bad or "none"))

# ==================================================== S20 movement legitimacy
mv_bad = []
# (a) section 15 records the round-2 verdict and C's three hashes — present (S12)
# (b) role_A's correction points at the TRUE pinned values, with true byte counts
if FROZEN_SUBJECT["A_sources.md"][:16] not in ra or \
        FROZEN_SUBJECT["A_sources.json"][:16] not in ra:
    mv_bad.append("role_A does not carry the pinned A hashes")
# (c) role_C row 7 records the verdict and C's hashes — present (S14)
# (d) the seal script's rows.txt line exists because section 12 claims it prints it
if n_rows != 1 or "private/tmp/rr031/STATUS.rr031.rows.txt" not in \
        [m.group(1) for m in
         (re.match(r"^\| `([^`]+)` \|", l) for l in sec12_lines) if m]:
    mv_bad.append("rows.txt not both claimed in section 12 and hashed by the script")
# (e) no role output and no subject byte moved: the frozen pins in S01/S02 hold
# (f) the moved files are lead-owned records, not role outputs (roles = A/B/D)
role_outputs = ["A_sources.md", "A_sources.json", "B_method_eval.md",
                "B_method_eval.json", "D_bank_product.md"]
if any(sha256(rrp(f)) != FROZEN_SUBJECT[f] for f in role_outputs):
    mv_bad.append("a role output moved")
check("S20", "the four post-verdict movements are LEGITIMATE: section 15 records the "
      "round-2 verdict and C's exact hashes; role_A's corrected rows point at the "
      "pinned true A hashes with true byte counts; role_C records the verdict; the "
      "seal script's single rows.txt line backs the section-12 claim that needs it; "
      "and no subject or role-output byte moved",
      not mv_bad, "moved-file observations: verifications=%s.. role_A=%s.. role_C=%s.. "
      "seal.sh=%s..; problems=%s"
      % (sha256(rrp("LEAD.verifications.md"))[:12],
         sha256(rrp("LEAD.role_A_execution_history.md"))[:12],
         sha256(rrp("LEAD.role_C_execution_history.md"))[:12],
         seal_now[:12], mv_bad or "none"))

# ==================================================== S21 return cross-references
x_bad = []
for want in [FROZEN_SUBJECT["A_sources.md"], FROZEN_SUBJECT["A_sources.json"],
             FROZEN_SUBJECT["B_method_eval.md"], FROZEN_SUBJECT["B_method_eval.json"],
             FROZEN_SUBJECT["D_bank_product.md"], FROZEN_SUBJECT["DRAFT.integrated.md"]]:
    if want not in ret:
        x_bad.append("return does not quote %s.." % want[:12])
draft_txt = read(rrp("DRAFT.integrated.md"))
for stale in NEVER_LIVE:
    if stale in ret:
        x_bad.append("return quotes superseded %s.." % stale[:12])
    if stale in draft_txt:
        x_bad.append("draft quotes superseded %s.." % stale[:12])
for arch in ["d880ecaf", "8d999ef5"]:
    for para in paragraphs(ret):
        if arch in para and "pre-repair" not in para.lower():
            x_bad.append("return quotes archive %s outside a pre-repair context" % arch)
for fn, t in [("B_method_eval.md", read(rrp("B_method_eval.md"))),
              ("B_method_eval.json", read(rrp("B_method_eval.json"))),
              ("D_bank_product.md", read(rrp("D_bank_product.md")))]:
    if FROZEN_SUBJECT["A_sources.md"] not in t:
        x_bad.append("%s missing current A pointer" % fn)
    for stale in ["c5af2bd5", "f959d857", "d880aeca"]:
        if stale in t:
            x_bad.append("%s carries stale pointer %s" % (fn, stale))
check("S21", "the return, the draft and the B/D pair quote the current A/B/D/draft "
      "hashes and no superseded ones; the two pre-repair archive hashes appear only "
      "inside pre-repair paragraphs",
      not x_bad, "current hashes quoted; problems=%s" % (x_bad or "none"))

# ==================================================== S22 nine-needle attribution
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
MARKERS = ["not encoded", "not sourced", "not from role b", "not part of role b",
           "does not carry", "does not enforce", "no machine predicate", "open item",
           "design intent", "our rule", "recorded here as", "inference", "rr-027",
           "rr-030", "experiments.md", "results.", "prereg.", "runbook", "verifications",
           "sealed", "carried forward", "re-read", "no on-disk", "no such branch",
           "vacuously", "closest encoded gate", "not the three",
           "b04 freezes the key and the document manifest",
           "credited to role b's map that the", "either carries its gate id",
           "not encoded as predicates", "true source", "not in the map", "not credit",
           "baseline property", "not a predicate", "measured by the lead",
           "not part of role b's pair", "status in b's pair", "element | true source",
           "carried forward from the sealed", "re-read from the sealed"]


def window_of(lines, i):
    ln = lines[i]
    if ln.lstrip().startswith("|"):
        return " ".join(lines[max(0, i - 1):i + 2]).lower()
    s = i
    while s > 0 and lines[s - 1].strip():
        s -= 1
    e = i
    while e + 1 < len(lines) and lines[e + 1].strip():
        e += 1
    return " ".join(lines[s:e + 1]).lower()


nine_bad = []
for where, lines in [("draft", draft_txt.split("\n")), ("return", ret_lines)]:
    for label, pat in NINE:
        for i, ln in enumerate(lines):
            if re.search(pat, ln, re.I):
                w = window_of(lines, i)
                if not any(m in w for m in MARKERS):
                    nine_bad.append("%s at %s line %d: %s"
                                    % (label, where, i + 1, ln[:80]))
check("S22", "none of the nine commitments is credited to role B's map — absent from "
      "both B files, and every occurrence in the draft and in the return sits in a "
      "window that names the true source or says not-encoded",
      not in_b and not nine_bad,
      "nine needles absent from B files=%s; unmarked occurrences=%s"
      % (not in_b, nine_bad or "none"))

# ==================================================== S23 boundary scan (return)
b_bad = []
# (a) no named bank client
for i, ln in enumerate(ret_lines, 1):
    low = ln.lower()
    if re.search(r"\b(bank of india|hdfc|icici|\bsbi\b|axis bank|kotak)\b", low) and \
            not any(t in low for t in ["unnamed", "stored room", "development room",
                                       "benchmark"]):
        b_bad.append("named bank at line %d" % i)
# (b) no affirmative commitment / readiness / revenue / price / date claim
for i, ln in enumerate(ret_lines, 1):
    if re.search(r"\b(pilot will|we will deliver|we have a client|client agreed|"
                 r"readiness is|procurement (started|underway)|revenue of|priced at|"
                 r"will launch on|contract signed|commitment to deliver)\b",
                 ln.lower()):
        b_bad.append("commitment claim at line %d: %s" % (i, ln[:80]))
# (c) no rate / percentage / 60+ / all-correct claim outside a prohibition
NEG = ["no 60", "no all", "no accuracy", "not contain", "no exact", "never", "forbidden",
       "prohibition", "no percent", "no coverage number", "no general", "no a trained",
       "carries no", "no coverage-promise", "not measured", "no rate"]
for i, ln in enumerate(ret_lines, 1):
    if re.search(r"\b\d+(\.\d+)?\s*%|\b60\+|\bpercent correct\b|\ball[- ]correct\b", ln, re.I):
        if not any(t in ln.lower() for t in NEG):
            b_bad.append("rate/60+/all-correct at line %d: %s" % (i, ln[:90]))
    if re.search(r"70\.1%|83\.3%", ln):
        b_bad.append("forbidden percentage at line %d" % i)
# (d) coverage numbers: only 22 and 260's 42, and every 42/260 occurrence must
# either carry the sidecar/unadopted label in its row or paragraph, or make no
# coverage claim at all (e.g. the D6 defect-history row, which merely points at
# the figures). File-level sidecar labelling is asserted separately in S26.
cov_hits = re.findall(r"\b(\d+)(?:/| of )260\b", ret)
bad_cov = sorted({v for v in cov_hits if v not in ("22", "42")})
if bad_cov:
    b_bad.append("coverage values other than 22/42: %s" % bad_cov)
for i, ln in enumerate(ret_lines, 1):
    if re.search(r"\b42(?:/| of )260\b", ln):
        w = window_of(ret_lines, i - 1)
        labelled = re.search(r"sidecar|unadopted", w, re.I) is not None
        claims = re.search(r"in force|coverage (?:is|of)|covered by|we cover|"
                           r"in-scope coverage", w, re.I) is not None
        if claims and not labelled:
            b_bad.append("42/260 claimed in force without a sidecar label at line %d"
                         % i)
# (e) training / readiness / revenue / procurement paragraphs must be negated
NEG_P = ["no ", "not ", "never", "nothing", "unsupported", "without", "n't", "nor "]
for pat, label in [(r"\btrain", "training"), (r"\breadiness\b", "readiness"),
                   (r"\brevenue\b", "revenue"), (r"\bprocurement\b", "procurement")]:
    for para in paragraphs(ret):
        if re.search(pat, para, re.I):
            low = " " + para.lower().replace("\n", " ")
            if not any(m in low for m in NEG_P):
                b_bad.append("unnegated %s claim: %s" % (label, para[:90]))
# (f) no affirmative trial/demo-started claim, nothing ranked
for m in re.finditer(r"trial (?:has )?started|trial started|demo has been scheduled|"
                     r"we started a|started a (?:pilot|trial|demo)", ret, re.I):
    pre = ret[max(0, m.start() - 25):m.start()].lower()
    post = ret[m.end():m.end() + 40].lower()
    if re.search(r"\b(no|not|never|without|if|before|until)\b[^.]{0,20}$", pre) or \
            re.search(r"^\s*(and all|,|\.|—)", post) or "no demo" in pre or \
            "not started" in post:
        continue
    b_bad.append("affirmative trial-started claim: %s"
                 % ret[max(0, m.start() - 60):m.end() + 40].replace("\n", " "))
for i, ln in enumerate(ret_lines, 1):
    if re.search(r"\btop three\b|\bwe recommend (phase|idea)|best three|our top ", ln, re.I):
        b_bad.append("ranking claim at line %d" % i)
# (g) the one earlier-demo boundary sentence must bound the named evidence company
if "must not be read across to the bank" not in ret:
    b_bad.append("Reliance evidence not bounded away from the bank")
if "no demo has been scheduled" not in ret:
    b_bad.append("no-demo statement missing")
check("S23", "the return holds the commercial boundary: no named bank client, no "
      "affirmative commitment/readiness/revenue claim, no rate/percentage/60+/"
      "all-correct claim outside a prohibition, coverage numbers only 22 and 42 of "
      "260 (42 always the sidecar), training/readiness/revenue/procurement only in "
      "negation, no trial-started claim, nothing ranked",
      not b_bad, "coverage values=%s; problems=%s"
      % (sorted(set(cov_hits)), b_bad or "none"))

# ==================================================== S24 disclosures & counts
d_bad = []
needles_raw = ["CHECKS: 27  PASS: 27  FAIL: 0"]
needles_norm = [
    "First pass — REJECTED", "28 checks", "VERDICT: VERIFIED",
    ROUND1["C_review.md"], ROUND2["C_checks_rr031_repair.py"],
    ROUND2["C_review_repair.md"], ROUND2["C_review_repair.json"],
    "five attempts", "first four died", "Role C needed five attempts", "429",
    FROZEN_RECORDS["A_sources.build2.md"], "not canonical",
    "rr031_lead_prep_section5.md", "rr031_lead_prep_section5b.md",
    "rr031_lead_prep_section5c.md", "C_review_r2", "02535daa",
    "6a24086a", "72df82b4", "2c8f53f6", "B01–B15", "SOURCE_MISSING",
    "no demo has been scheduled", "No role approves its own candidate",
]
for n in needles_raw:
    if n not in ret:
        d_bad.append("missing raw %s" % n[:40])
for n in needles_norm:
    if n not in ret_norm:
        d_bad.append("missing %s" % n[:50])
n_checks = re.findall(r"(\d+) checks", ret_norm)
# 15 = role-B gate count, 14 = B12's "other 14", 28 = round-1 C script,
# 27 = round-2 C script, 30 = round-3 C script (quoted only at the fill).
if not all(c in ("15", "14", "28", "27", "30") for c in n_checks):
    d_bad.append("'N checks' claims=%s" % n_checks)
stray = [os.path.basename(p) for p in glob.glob(os.path.join(RR, "*r2*"))
         if "round1" not in os.path.basename(p)]
if stray:
    d_bad.append("stray r2 files: %s" % stray)
check("S24", "every disclosure and count claim in the return holds: round-1 record "
      "(28 checks, REJECTED, 4c671cc7), round-2 record (27/27/0, three hashes, "
      "VERIFIED), role-B five attempts, role-C five attempts with the first four "
      "dead and the 429s, build2 not canonical, prep files, no stray r2 files, "
      "B01–B15, SOURCE_MISSING, no-demo, no-role-approves-own-candidate",
      not d_bad, "'N checks' claims=%s; problems=%s" % (n_checks, d_bad or "none"))

# ==================================================== S25 return hex audit
known = {}


def add_known(p):
    if os.path.exists(p):
        known[sha256(p)] = p


for fn in list(FROZEN_SUBJECT) + list(FROZEN_RECORDS) + list(ROUND1) + \
        list(ROUND1_ARCH) + list(ROUND2):
    add_known(rrp(fn))
for p in PREP:
    add_known(p)
for fn in SEALED_RETURNS:
    add_known(os.path.join(ROOT, "experiment", fn))
for rel in SRC:
    add_known(os.path.join(ROOT, rel))
add_known(rows_txt_p)
add_known(os.path.join(CP, "RR-2026-12-09-030_C_review.md"))
add_known(SRC_RET)
add_known(EXP_RET)
add_known(CP_RET)
# C's own three seal-round files (they exist by the time this script runs)
for fn in ["C_checks_rr031_seal.py", "C_review_seal.md", "C_review_seal.json"]:
    add_known(rrp(fn))
# The four lead-owned files that moved after the round-2 verdict are NOT pinned
# anywhere in this script — but the return's section 12 correctly quotes their
# CURRENT hashes, so those hashes must resolve against the disk as observed at
# run time (a runtime observation, not an expected value).
for fn in ["LEAD.verifications.md", "LEAD.role_A_execution_history.md",
           "LEAD.role_C_execution_history.md"]:
    add_known(rrp(fn))
add_known(seal_path)
ASOF = {  # disclosed as-of values, never re-hashed (L1 steering: as-of is not a defect)
    "56150b7bdf2ef9d9dda626c7279982c2dfb2f10f7f2ac6f88d23b1aa7a068072": "CP memo as-of 02:13:59",
    "22c224cdcb01e42a4bda17f27585a74f7b5301bea52e7eb63edb5b57da40eaaf": "CP memo as-of 02:33:46",
    "f29ce8a67dfc7d3f6641a450d51d90faa9d59ddba21d330bf641b98d311759ad": "CP memo as-of 05:39:46",
    "95f09bae2e40fe569f293b63e89c982737fa574f28dd2b68f46f66d06c7d10d5":
        "the return's pre-fill bytes, observed at this review",
}
HISTORICAL = {
    "53cffd0317e24ad29e8b84b4e03d573ba7e6f14172364c5a66dc58a6ef1792a7":
        "the cancelled re-review session's input draft (disclosed)",
    "6a24086a8d4bc128fbe801aa1a939877486d7bc762dd9623ef84391c297460ee":
        "role D's file as role D wrote it, before the lead's disclosed edit (disclosed)",
    "d2d3082720f54cf090ae560d3911213d8717b523c63ca2a1d4b531acef67f72f":
        "the meeting json's superseded value, explicitly labelled superseding (disclosed)",
}
hex_bad = []
hex_seen = set(HEX.findall(ret))
for h in sorted(hex_seen):
    if h in known or h in ASOF or h in HISTORICAL:
        continue
    hex_bad.append(h)
check("S25", "every 64-hex in the return resolves: it equals a current file on disk, "
      "or is a disclosed as-of value, or is an explicitly labelled historical/superseded "
      "value, or is one of C's three seal-round files hashed at run time",
      not hex_bad,
      "%d distinct hexes: %d current-on-disk, %d as-of, %d historical, unresolved=%s"
      % (len(hex_seen),
         sum(1 for h in hex_seen if h in known),
         sum(1 for h in hex_seen if h in ASOF),
         sum(1 for h in hex_seen if h in HISTORICAL),
         hex_bad or "none"))

# ==================================================== S26 coverage CSV + claims
csv_path = os.path.join(ROOT, "SEND_TO_VINAY/RAGRL - Checklist coverage - 2026-12-07.csv")
with open(csv_path, newline="") as f:
    rows = list(csv.reader(f))
total = rows[-1]
tv = list(map(int, total[-4:]))
csv_ok = (total[0] == "TOTAL (13 companies)" and tv == [22, 29, 53, 156]
          and sum(tv) == 260 and len(rows) - 2 == 13)
cov_bad = []
if not ("22 of 260" in ret or "22/260" in ret):
    cov_bad.append("return has no 22-of-260 statement")
if sorted({v for v in re.findall(r"\b(\d+)(?:/| of )260\b", ret)}) != ["22", "42"]:
    cov_bad.append("coverage values=%s"
                   % sorted({v for v in re.findall(r"\b(\d+)(?:/| of )260\b", ret)}))
if not re.search(r"42(?:/| of )260[^.\n]{0,90}sidecar|sidecar[^.\n]{0,90}42(?:/| of )260",
                 ret, re.I):
    cov_bad.append("42/260 not labelled sidecar anywhere")
check("S26", "the coverage CSV TOTAL row still reproduces 22/29/53/156 = 260 across 13 "
      "companies, and the return's only coverage figures are 22 of 260 in force and "
      "42 of 260 as the unadopted sidecar",
      csv_ok and not cov_bad,
      "CSV TOTAL=%s sum=%d companies=%d; problems=%s"
      % (tv, sum(tv), len(rows) - 2, cov_bad or "none"))

# ==================================================== S27 B pair integrity
bj = json.loads(read(rrp("B_method_eval.json")))
checks_b = bj.get("checks", [])
ids = [c.get("id") for c in checks_b]
fields = ["id", "name", "predicate", "evidence_source", "pass_condition", "stop_condition"]
field_bad = [c.get("id") for c in checks_b if any(f not in c for f in fields)]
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
b_ok = (len(checks_b) == 15 and ids == ["B%02d" % i for i in range(1, 16)]
        and not field_bad and bj.get("check_count") == 15 and not drift)
check("S27", "the B pair is intact: JSON parses with exactly 15 checks (B01–B15, six "
      "fields each, check_count=15) and the markdown gate table matches it cell for cell",
      b_ok, "n=%d, ids_ok=%s, missing_fields=%s, table drift=%s"
      % (len(checks_b), ids == ["B%02d" % i for i in range(1, 16)],
         field_bad or "none", drift or "none"))

# ==================================================== S28 B/D pointer-only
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
            ptr_bad.append("%s: non-pointer change at pre-repair line %d (%s)"
                           % (cur, i1 + 1, tag))
    ptr_report.append("%s: %d changed line(s)" % (cur, changed))
check("S28", "role B and role D still differ from their pre-repair archives only by "
      "sha256 pointer values (no cascade from the seal-round movement)",
      not ptr_bad, "; ".join(ptr_report) + "; non-pointer changes=%s"
      % (ptr_bad or "none"))

# ==================================================== S29 A-side repairs hold
a_md = read(rrp("A_sources.md"))
abs_hits = [p for p in ["found anywhere on this machine", "found nowhere",
                        "no copy exists anywhere", "exists nowhere"]
            if p in a_md.lower() or p in a_json_txt.lower()]
ptr_lines = [l for l in a_md.split("\n") if "22/260" in l or "42/260" in l]
agentic = os.path.join(ROOT, "research_notes/Agentic retrieval startup opportunity")
count_top = sum(1 for p in pathlib.Path(agentic).iterdir() if p.is_file())
rep1_ok = ("recorded inside the stamp" not in draft_txt
           and "The 05:39:46 rewrite is recorded in both A files' stamps, and "
               "`A_sources.json` also carries the `f29ce8a6" in draft_txt
           and "is recorded as the 05:39:46 rewrite in both A files' stamps, and "
               "`A_sources.json` also carries the" in draft_txt
           and "05:39:46" in a_md and "f29ce8a6" not in a_md
           and "05:39:46" in a_json_txt and "f29ce8a6" in a_json_txt)
a_side = (not abs_hits
          and "within RR-A's declared search coverage" in a_md
          and all(t in a_md for t in ["playwright-mcp", ".agentsroom", "Machina"])
          and "bounded negative" in a_md
          and A_json.get("verdict") == "SOURCE_MISSING"
          and len(A_json.get("phases", [])) == 4
          and bool(A_json.get("coverage_bounds"))
          and "22 top-level files" in a_md and "26 files in the tree" in a_md
          and count_top == 22
          and bool(ptr_lines) and all(re.search(r"[0-9a-f]{64}", l) for l in ptr_lines)
          and rep1_ok)
check("S29", "A-side repairs still hold on these bytes: D1 bounded negative (no "
      "absolute phrase, three unswept bounds), D2 as-of stamps with the f29ce8a6 "
      "location claim correct in both draft sentences, D3 the 22/26 recount, D6 "
      "inline pointers on every 22/260–42/260 line, and repair-1 verified",
      a_side, "absolute phrases=%s; bounded=%s; unswept bounds=%s; verdict=%s; "
      "top-level recount=%d; figure lines=%d all pointered=%s; repair-1=%s"
      % (abs_hits or "none", "within RR-A's declared search coverage" in a_md,
         all(t in a_md for t in ["playwright-mcp", ".agentsroom", "Machina"]),
         A_json.get("verdict"), count_top, len(ptr_lines),
         all(re.search(r"[0-9a-f]{64}", l) for l in ptr_lines) if ptr_lines else False,
         rep1_ok))

# ==================================================== S30 B-side + repair-2
draft_lines = draft_txt.split("\n")
line559 = next((l for l in draft_lines
                if "listed in the §12 artefact table" in l), "")
seal_row_d = next((l for l in draft_lines if l.startswith("| `private/tmp/rr031_seal.sh`")), "")
rep2_ok = (line559 != ""
           and "listed in the §12 artefact table; its own hash is printed at seal" in line559
           and "with its sha256" not in draft_txt
           and seal_row_d.rstrip().endswith("its own hash is printed at seal |")
           and HEX.search(seal_row_d) is None)
d5_ok = ("only after three failed" not in read(rrp("LEAD.role_B_execution_history.md"))
         and re.search(r"five attempts", read(rrp("LEAD.role_B_execution_history.md")),
                       re.I) is not None
         and "five attempts" in draft_txt)
trial_ok = True
for m in re.finditer(r"trial (?:has )?started|trial started|demo has been scheduled|"
                     r"we started a|started a (?:pilot|trial|demo)", draft_txt, re.I):
    pre = draft_txt[max(0, m.start() - 25):m.start()].lower()
    post = draft_txt[m.end():m.end() + 40].lower()
    if re.search(r"\b(no|not|never|without|if|before|until)\b[^.]{0,20}$", pre) or \
            re.search(r"^\s*(and all|,|\.|—)", post) or "no demo" in pre or \
            "not started" in post:
        continue
    trial_ok = False
stray2 = [os.path.basename(p) for p in glob.glob(os.path.join(RR, "*r2*"))
          if "round1" not in os.path.basename(p)]
check("S30", "B-side and repair-2 still hold: D4 nine not credited (see S22), D5 "
      "role-B prose matches the table, repair-2 (return/draft section-10 sentence "
      "agrees with the section-12 row, no 'with its sha256'), no affirmative "
      "trial-started claim in the draft, no stray r2 files",
      rep2_ok and d5_ok and trial_ok and not stray2 and not in_b and not nine_bad,
      "repair-2=%s; D5=%s; draft trial claims ok=%s; stray=%s; nine unmarked=%s"
      % (rep2_ok, d5_ok, trial_ok, stray2 or "none", nine_bad or "none"))

# ==================================================== summary
n = len(RESULTS)
npass = sum(1 for r in RESULTS if r[2])
nfail = n - npass
print("")
print("CHECKS: %d  PASS: %d  FAIL: %d" % (n, npass, nfail))
for cid, name, ok, detail in RESULTS:
    if not ok:
        print("FAILED %s %s :: %s" % (cid, name, detail))
print("OBSERVED return sha256=%s bytes=%d (observation, not an expectation)"
      % (OBSERVED_RETURN_SHA, OBSERVED_RETURN_BYTES))
print("OBSERVED seal script sha256=%s (observation, not an expectation)" % seal_now)
sys.exit(0 if nfail == 0 else 1)
