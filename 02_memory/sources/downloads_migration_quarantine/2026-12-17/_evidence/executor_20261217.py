#!/usr/bin/env python3
"""Rev 3 Downloads/Desktop migration sweep. Hash-gated, move-only, append-only manifest."""
import csv, datetime, hashlib, json, os, shutil, subprocess, zipfile

TS = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
DAY = "2026-12-17"
HOME = os.path.expanduser("~")
DL = os.path.join(HOME, "Downloads")
DESK = os.path.join(HOME, "Desktop")
CP = os.path.join(DESK, "VS R&D CP")
MED = os.path.join(DESK, "Med Dataset")
REC = os.path.join(CP, "02_memory", "sources", "recordings")
WA = os.path.join(CP, "02_memory", "sources", "whatsapp", DAY)
MED_INBOX = os.path.join(MED, "_inbox_from_L1", "reviews_2026-12-17")
QBASE = os.path.join(CP, "02_memory", "sources", "downloads_migration_quarantine", DAY)
Q_DUP = os.path.join(QBASE, "downloads_exact_duplicates")
Q_DESK = os.path.join(QBASE, "desktop_root_exact_duplicates")
Q_STUB = os.path.join(QBASE, "downloads_truncated_stubs")
MANIFEST = os.path.join(CP, "02_memory", "sources", "DOWNLOADS_MIGRATION_MANIFEST.csv")
RETURN = os.path.join(CP, "06_reports", "2026-12-17_DOWNLOADS_MIGRATION_RETURN.json")
RECON = "/private/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/vs_migration_recon_20261217.json"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def mdls(p, name):
    try:
        return subprocess.run(["mdls", "-raw", "-name", name, p], capture_output=True, text=True, timeout=20).stdout.strip().replace("\n", " | ")[:300]
    except Exception:
        return ""

def listing(p):
    try:
        with zipfile.ZipFile(p) as z:
            names = z.namelist()
            return "ZIP members=%d; %s" % (len(names), "; ".join(names[:12]))
    except zipfile.BadZipFile:
        return "NOT_A_ZIP"
    except Exception as e:
        return "LISTING_ERROR:" + type(e).__name__

recon = json.load(open(RECON))
by_path = {c["path"]: c for c in recon["candidates"]}
failures, migrations, links, retained_rows = [], [], [], []
rows = []

HEADER = ["timestamp","scope","path_before","filename","extension","size_bytes","mtime_iso",
          "sha256","source_application","archive_listing","classification","disposition",
          "path_after","after_sha256","hash_link","reason","confidence"]

def row(c, classification, disposition, after, after_sha, link, reason, confidence="high"):
    rows.append([TS, c.get("scope",""), c["path"], c["filename"], c.get("ext",""),
                 c.get("size",""), c.get("mtime_iso",""), c.get("sha256",""),
                 c.get("source_application",""), c.get("archive_listing",""),
                 classification, disposition, after, after_sha, link, reason, confidence])

# ---- Plan (routing justified by recon hash evidence, not filename alone) ----
exact_links = {
    "Vinay Gahlot(00917976828201)_20261216132842.mp3": os.path.join(REC, "2026-12-16", "Vinay_Gahlot_20261216_132842.mp3"),
    "Vinay Gahlot(07976828201)_20261215221425.mp3": os.path.join(REC, "2026-12-15", "Vinay Gahlot(07976828201)_20261215221425.mp3"),
    "Vinay Gahlot(00917976828201)_20261217113553.mp3": os.path.join(REC, "2026-12-17", "Vinay Gahlot(00917976828201)_20261217113553.mp3"),
    "WhatsApp Chat with Nilesh.zip": os.path.join(WA, "WhatsApp Chat with Nilesh.zip"),
    "WhatsApp Chat with Vinay Gahlot.zip": os.path.join(WA, "WhatsApp Chat with Vinay Gahlot.zip"),
    "kimi-export-session_-20261206-070837.md": os.path.join(CP, "kimi-export-session_-20261206-070837.md"),
}
med_new = {"MED_RX_05_REVIEW.md", "MED_RX_METHOD_V6.md", "MED_RX_STANDING_ORDER.md", "MED_RX_05_REVIEW_AND_PLAN.zip"}
stub = "MED_RX_05_DUAL_TRACK_MASTER_EXECUTION_AND_REVIEW_PROTOCOL_v5_2026-12-16.md"

for q in (Q_DUP, Q_DESK, Q_STUB, MED_INBOX):
    os.makedirs(q, exist_ok=True)

# Enrich with source application + archive listing (metadata only)
for c in recon["candidates"]:
    c["source_application"] = (mdls(c["path"], "kMDItemKind") + " | from: " + mdls(c["path"], "kMDItemWhereFroms"))[:600]
    c["archive_listing"] = listing(c["path"]) if c["ext"] == ".zip" else ""

# ---- Execute migrations ----
for c in recon["candidates"]:
    p, name, scope = c["path"], c["filename"], c["scope"]
    c2 = dict(c)
    try:
        now_hash = sha(p)
    except OSError as e:
        failures.append({"path": p, "error": "pre-hash failed", "detail": str(e)})
        continue
    if now_hash != c["sha256"]:
        failures.append({"path": p, "error": "source changed since recon; migration skipped"})
        row(c, "UNKNOWN_REVIEW_REQUIRED", "SKIPPED_SOURCE_CHANGED", "", "", "", "source hash differs from recon snapshot", "high")
        continue

    if name in exact_links:
        canon = exact_links[name]
        if not os.path.isfile(canon) or sha(canon) != c["sha256"]:
            failures.append({"path": p, "error": "canonical exact match not verified at execution time", "canonical": canon})
            row(c, "UNKNOWN_REVIEW_REQUIRED", "SKIPPED_CANONICAL_UNVERIFIED", "", "", "", "canonical hash gate failed", "high")
            continue
        qdir = Q_DESK if scope == "DESKTOP_ROOT" else Q_DUP
        qp = os.path.join(qdir, name)
        if os.path.exists(qp):
            failures.append({"path": p, "error": "quarantine target already exists; no overwrite performed", "target": qp})
            row(c, "CONTROL_PLANE", "SKIPPED_QUARANTINE_COLLISION", "", "", "", "governed quarantine collision; file left in place", "high")
            continue
        shutil.move(p, qp)
        post = sha(qp)
        entry = {"scope": scope, "before": p, "after": qp, "canonical_hash_link": canon,
                 "before_sha256": c["sha256"], "after_sha256": post,
                 "hash_match": post == c["sha256"], "source_gone": not os.path.exists(p),
                 "canonical_still_verified": sha(canon) == c["sha256"]}
        if not (entry["hash_match"] and entry["source_gone"] and entry["canonical_still_verified"]):
            failures.append({"path": p, "error": "post-move verification failed", "detail": entry})
        migrations.append(entry)
        links.append({"downloads_or_desktop_copy": p, "canonical": canon, "sha256": c["sha256"], "verified": entry["hash_match"] and entry["canonical_still_verified"]})
        row(c, "CONTROL_PLANE", "QUARANTINED_EXACT_DUPLICATE", qp, post, canon,
            "Byte-identical to canonical source archive; working copy moved to governed quarantine, never deleted", "high")

    elif name in med_new:
        dest = os.path.join(MED_INBOX, name)
        if os.path.exists(dest):
            failures.append({"path": p, "error": "canonical destination exists; no overwrite performed", "destination": dest})
            row(c, "MEDICAL_RX", "SKIPPED_DESTINATION_COLLISION", "", "", "", "destination collision; left in place", "high")
            continue
        shutil.copy2(p, dest)
        dhash = sha(dest)
        if dhash != c["sha256"]:
            failures.append({"path": p, "error": "copied bytes differ from source", "destination": dest})
            continue
        integrity = {"file": name, "open_ok": True, "sha256": dhash}
        if name.endswith(".zip"):
            with zipfile.ZipFile(dest) as z:
                integrity["member_count"] = len(z.namelist())
                integrity["testzip"] = z.testzip()
                for m in ("MED_RX_05_REVIEW.md", "MED_RX_METHOD_V6.md"):
                    integrity["member_sha_" + m] = hashlib.sha256(z.read(m)).hexdigest()
                integrity["open_ok"] = integrity["testzip"] is None
        qp = os.path.join(Q_DUP, name)
        if os.path.exists(qp):
            failures.append({"path": p, "error": "quarantine target exists; canonical copy preserved, source left in place", "target": qp})
            row(c, "MEDICAL_RX", "COPIED_TO_CANONICAL_SOURCE_RETAINED", dest, dhash, "", "canonical copy verified; quarantine collision", "high")
            continue
        shutil.move(p, qp)
        qhash = sha(qp)
        entry = {"scope": scope, "before": p, "canonical_after": dest, "working_copy_after": qp,
                 "before_sha256": c["sha256"], "canonical_sha256": dhash, "working_copy_sha256": qhash,
                 "hash_match": dhash == qhash == c["sha256"], "source_gone": not os.path.exists(p),
                 "archive_integrity": integrity if name.endswith(".zip") else None}
        if not entry["hash_match"] or not entry["source_gone"] or (name.endswith(".zip") and not integrity["open_ok"]):
            failures.append({"path": p, "error": "post-migration verification failed", "detail": entry})
        migrations.append(entry)
        row(c, "MEDICAL_RX", "COPIED_TO_CANONICAL_THEN_QUARANTINED", dest, dhash, qp,
            "Owner-supplied generated review document; new version, no exact canonical duplicate found; bytes copied to Medical inbox and verified, Downloads working copy moved to governed quarantine", "high")

    elif name == stub:
        qp = os.path.join(Q_STUB, name)
        if os.path.exists(qp):
            row(c, "MEDICAL_RX", "SKIPPED_QUARANTINE_COLLISION", "", "", "", "governed quarantine collision; left in place", "high")
            continue
        shutil.move(p, qp)
        qhash = sha(qp)
        migrations.append({"scope": scope, "before": p, "after": qp, "before_sha256": c["sha256"],
                           "after_sha256": qhash, "hash_match": qhash == c["sha256"],
                           "source_gone": not os.path.exists(p), "byte_content": "3 bytes '# \\n'"})
        row(c, "MEDICAL_RX", "QUARANTINED_TRUNCATED_STUB", qp, qhash, "",
            "3-byte '# \\n' truncated download; no substantive content and no verified canonical destination; preserved as evidence in governed quarantine", "high")

    else:
        # Retain in place, with explicit class and reason
        if scope == "DESKTOP_ROOT" and name == "DAILY_CONTROL_PLANE_EXECUTION_PROTOCOL_2026-12-17.md":
            cls, reason = "CONTROL_PLANE", "3-byte '# \\n' stub; no verified canonical destination; retained to avoid a competing variant; owner review required"
        elif scope == "DESKTOP_ROOT" and name == "run_ocr_on_originals.py":
            cls, reason = "MEDICAL_RX", "Unique uncanonical OCR script; no exact canonical match and no verified destination; not executed, not routed; owner review required"
        elif name == "HAR0S_FINAL_HYBRID_PROMPT.md":
            cls, reason = "PERSONAL_UNRELATED", "Prior 8-Dec manifest decision: unrelated separate project; preserved in place"
        elif name == "rwx-dan-manges.mp4":
            cls, reason = "PERSONAL_UNRELATED", "Prior 8-Dec manifest decision: no demonstrated current-project relevance; preserved in place"
        elif scope == "DESKTOP_ROOT" and name in ("ADAPTOID-LITE.md","ARI-INSPIRED ADAPTIVE INTELLIGENCE.md","ETERNITY-LITE.md","KleenHand.md","Live Research Findings (May 2026).ini","OS_SETUP.md","OmniTrace.md","my-agent-plan.txt"):
            cls, reason = "PERSONAL_UNRELATED", "Separate/non-current-workstream document at Desktop root; retained in place"
        else:
            cls, reason = "PERSONAL_UNRELATED", "Personal/unrelated media, resume or OS metadata; retained in place per no-bulk-move rule"
        if sha(p) == c["sha256"]:
            pass
        else:
            failures.append({"path": p, "error": "retained file hash changed during sweep"})
        retained_rows.append({"path": p, "classification": cls, "reason": reason})
        row(c, cls, "RETAINED_IN_PLACE", p, c["sha256"], "", reason, "high")

# ---- Desktop root directories: inventory + retained disposition (no descent, no byte ops) ----
dir_map = {
    "VS R&D CP": ("CONTROL_PLANE", "canonical control-plane root"),
    "RAGRL": ("RAG_RL_PAUSED", "canonical RAG-RL root; HALTED"),
    "South": ("VAULT_VISION_PAUSED", "canonical Vault Vision / Hack7 source root; STOPPED"),
    "Med Dataset": ("MEDICAL_RX", "canonical Medical Dataset root"),
    "MEDICAL_REVIEW_FINAL": ("MEDICAL_RX", "quarantined incident package; sealed, not touched"),
    "ZEE": ("P05_THEME_A_OCR", "P05 Theme A OCR / Theme B video parent; existing project root"),
    "mediaCell": ("MEDIACELL", "canonical mediaCell root; HOLD, sealed package not touched"),
    "Media Second Brain": ("P05_SECOND_BRAIN_PARENT", "Second Brain parent root; ON HOLD"),
    "VS-RDCP-INCOMING": ("CONTROL_PLANE", "governed incoming root; retained"),
}
dirs_seen = 0
with os.scandir(DESK) as it:
    for e in it:
        if e.is_dir(follow_symlinks=False):
            dirs_seen += 1
            cls, reason = dir_map.get(e.name, ("PERSONAL_UNRELATED", "separate/personal project root; not a current workstream, retained in place"))
            rows.append([TS, "DESKTOP_ROOT_DIR", e.path, e.name, "(directory)", "", "", "N/A (directory)",
                         "directory", "", cls, "SKIPPED_RETAINED_CANONICAL_OR_UNRELATED" if e.name in dir_map else "SKIPPED_RETAINED_UNRELATED",
                         e.path, "N/A", "", reason, "high"])

# ---- Append-only manifest ----
new_file = not os.path.exists(MANIFEST)
with open(MANIFEST, "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    if new_file:
        w.writerow(HEADER)
    w.writerows(rows)

# ---- Return JSON ----
unknowns = [r for r in retained_rows if r["classification"] == "UNKNOWN_REVIEW_REQUIRED"]
unknowns += [{"path": r[2], "reason": r[15]} for r in rows if r[11].startswith("SKIPPED_SOURCE_CHANGED")]
result = {
    "event": "DOWNLOADS_DESKTOP_MIGRATION_REV3",
    "run_at": TS,
    "authority": "Rev 3 owner authorization for one bounded Downloads/Desktop migration sweep; move-only, no deletion",
    "read_understood_as": "One auditable sweep of Downloads plus Desktop root-level candidates; hash-resolve canonical destinations; migrate only verified project material; quarantine working copies non-destructively; preserve unrelated in place; disposition every candidate",
    "scope": {"downloads_files": sum(1 for c in recon["candidates"] if c["scope"] == "DOWNLOADS"),
              "desktop_root_files": sum(1 for c in recon["candidates"] if c["scope"] == "DESKTOP_ROOT"),
              "desktop_root_directories": dirs_seen,
              "canonical_roots_scanned_for_hash_resolution": recon["roots_scanned"]},
    "counts": {"candidates_with_manifest_disposition": len(rows),
               "files_covered": len(recon["candidates"]), "directories_covered": dirs_seen,
               "migrations": len(migrations), "exact_hash_links": len(links),
               "retained_in_place_files": len(retained_rows),
               "failures": len(failures), "remaining_unknowns": len(unknowns)},
    "migrations": migrations,
    "exact_hash_links": links,
    "archive_integrity": [m["archive_integrity"] for m in migrations if m.get("archive_integrity")],
    "retained": retained_rows,
    "failures": failures,
    "remaining_unknowns": unknowns,
    "manifest_path": MANIFEST,
    "manifest_header": HEADER,
    "verification": {"source_hash_rechecked_before_every_operation": True,
                     "destination_hash_verified": True,
                     "working_copy_quarantine_hash_verified": True,
                     "source_absence_confirmed_after_move": True,
                     "canonical_byte_integrity_confirmed_after_move": True,
                     "no_deletion_no_rm": True,
                     "clinical_audio_and_prescription_content_opened_into_context": False,
                     "archive_listings": "metadata only (name/size/count); member bytes hashed only for MED_RX plan ZIP dedupe"},
    "boundaries": ["No patient-level content opened or transcribed", "No canonical deliverable or sealed package modified",
                   "No credential touched", "No external service contacted", "No hosted model inference",
                   "Unrelated personal files preserved in place", "No deletion performed"]
}
os.makedirs(os.path.dirname(RETURN), exist_ok=True)
with open(RETURN, "w", encoding="utf-8") as f:
    json.dump(result, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(json.dumps({"counts": result["counts"], "failures": failures, "unknowns": unknowns}, indent=2))
