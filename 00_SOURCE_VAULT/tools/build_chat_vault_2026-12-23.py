#!/usr/bin/env python3
"""Build the date-organized canonical chat vault for the Vault Stack Control Plane.

Derived on 2026-12-23 from the preserved WhatsApp exports in
02_memory/sources/whatsapp/. Source exports are read-only and are NOT edited.

For each chat thread (Vinay 1:1, Nilesh 1:1, General group, Medical Dataset group,
RAG RL group) this builds:
  - CHAT_HYBRID.md : facts/provenance + primary (newest, most complete) export verbatim
                     + deduplicated messages that exist only in earlier/superseded
                     exports (e.g. later edited or deleted) + attachment pointers.
  - ATTACHMENTS.md : pointer sheet for media/PDF/docs received in the primary folder.

It also builds the index + attachments index + machine manifest.
"""
import glob
import hashlib
import json
import os
import re
import zipfile

ROOT = "/Users/srujansai/Desktop/VS R&D CP"
WA = os.path.join(ROOT, "02_memory/sources/whatsapp")
VAULT = os.path.join(ROOT, "00_SOURCE_VAULT")
CHATS = os.path.join(VAULT, "chats")
ATT = os.path.join(VAULT, "attachments")
BUILT_AT = "2026-12-23 21:00 IST"


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# WhatsApp export line patterns
LINE_BRACKET = re.compile(
    r"^\[(\d{1,2})/(\d{1,2})/(\d{2,4}),\s*(\d{1,2}):(\d{2})(?::(\d{2}))?\s*([AP]M)?\]\s*(.*)$", re.I)
LINE_DASH = re.compile(
    r"^(\d{1,2})/(\d{1,2})/(\d{2,4}),\s*(\d{1,2}):(\d{2})(?::(\d{2}))?\s*([AP]M)?\s*-\s*(.*)$", re.I)
SENDER_SPLIT = re.compile(r"^([^:]{1,60}?):\s?(.*)$")


def norm_text(t):
    t = t.replace("\u200e", "").replace("\u200f", "").replace("\u202f", " ").replace("\u00a0", " ")
    return t.strip()


def parse_export(text):
    """Return list of message dicts with raw lines, normalized date/time/sender/text."""
    msgs = []
    cur = None
    for ln_no, line in enumerate(text.split("\n"), 1):
        m = LINE_BRACKET.match(line) or LINE_DASH.match(line)
        if m:
            d, mo, y, hh, mm, ss, ap, body = m.groups()
            if len(d) <= 2 and len(y) == 2:
                yyyy = "20" + y
            elif len(y) == 2:
                yyyy = "20" + y
            else:
                yyyy = y
            h = int(hh)
            if ap:
                apu = ap.upper()
                if apu == "PM" and h != 12:
                    h += 12
                if apu == "AM" and h == 12:
                    h = 0
            iso = f"{yyyy}-{int(mo):02d}-{int(d):02d}"
            hhmm = f"{h:02d}:{int(mm):02d}"
            body = norm_text(body)
            sm = SENDER_SPLIT.match(body)
            if sm:
                sender = norm_text(sm.group(1))
                mtext = sm.group(2).strip()
            else:
                sender = "(system)"
                mtext = body
            cur = {"line": ln_no, "date": iso, "time": hhmm, "sender": sender,
                   "text": mtext, "raw": line, "extra": []}
            msgs.append(cur)
        else:
            if cur is not None and line.strip() != "":
                cur["extra"].append(line)
                cur["text"] = (cur["text"] + "\n" + norm_text(line)).strip()
    for m in msgs:
        m["key"] = (m["date"], m["time"], m["sender"], m["text"])
    return msgs


def parse_zip_member(zip_path):
    z = zipfile.ZipFile(zip_path)
    names = [n for n in z.namelist() if n.lower().endswith(".txt")]
    out = []
    for n in names:
        b = z.read(n)
        out.append({"member": n, "bytes": len(b), "sha256": sha256_bytes(b),
                    "text": b.decode("utf-8", "replace")})
    return out


def file_sha_short(p):
    return sha256_file(p)[:10]


# ------------------------------------------------------------------ inventory
# Explicit thread -> list of source variants. A source is a text file path or a zip+member.
THREADS = {
    "vinay-1to1": {
        "title": "Vinay Gahlot ↔ Srujan (1:1)",
        "slug": "vinay-gahlot-1to1",
        "sources": [
            "02_memory/sources/whatsapp/2026-12-23/owner_ingest_2008/vinay/WhatsApp Chat with Vinay Gahlot.txt",
            "02_memory/sources/whatsapp/2026-12-18/vinay_reupload_2209/WhatsApp Chat with Vinay Gahlot.txt",
            "02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Vinay Gahlot.txt",
            "02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Vinay Gahlot_reupload_1831.txt",
            "02_memory/sources/whatsapp/2026-12-15/WhatsApp Chat with Vinay Gahlot.txt",
            "02_memory/sources/whatsapp/2026-12-14/overnight_ingest/vinay/WhatsApp Chat with Vinay Gahlot.txt",
            "02_memory/sources/whatsapp/2026-12-12/WhatsApp_Chat_with_Vinay_Gahlot.txt",
            "02_memory/sources/whatsapp/2026-12-10/WhatsApp Chat with Vinay Gahlot.txt",
            "02_memory/sources/whatsapp/2026-12-10-R2/WhatsApp_Chat_with_Vinay_Gahlot.txt",
            "02_memory/sources/whatsapp/_chat_2026-12-07.txt",
            "02_memory/sources/whatsapp/_chat_2026-12-05.txt",
            "02_memory/sources/whatsapp/_chat.txt",
            "02_memory/sources/whatsapp/2026-12-08_mediacell_update.txt",
        ],
        "primary_dir": "02_memory/sources/whatsapp/2026-12-23/owner_ingest_2008/vinay",
    },
    "nilesh-1to1": {
        "title": "Nilesh ↔ Srujan (1:1)",
        "slug": "nilesh-1to1",
        "sources": [
            "02_memory/sources/whatsapp/2026-12-23/owner_ingest_2008/nilesh/WhatsApp Chat with Nilesh.txt",
            "02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Nilesh.txt",
            "02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Nilesh_reupload_1831.txt",
            "02_memory/sources/whatsapp/2026-12-15/WhatsApp Chat with Nilesh.txt",
            "02_memory/sources/whatsapp/2026-12-14/overnight_ingest/nilesh/WhatsApp Chat with Nilesh.txt",
        ],
        "primary_dir": "02_memory/sources/whatsapp/2026-12-23/owner_ingest_2008/nilesh",
    },
    "general-group": {
        "title": "Vault Stack — General group",
        "slug": "general-group",
        "sources": [
            "02_memory/sources/whatsapp/2026-12-10-R2/WhatsApp_Chat_with_General.txt",
            "02_memory/sources/whatsapp/pasted_2026-11-30_to_12-01_new_chat.txt",
        ],
        "zip_variants": [
            ("02_memory/sources/whatsapp/community/2026-12-07/WhatsApp Chat with General.zip", "WhatsApp Chat with General.txt"),
        ],
        "primary_dir": "02_memory/sources/whatsapp/2026-12-10-R2",
    },
    "medical-dataset-group": {
        "title": "Vault Stack — Medical Dataset group",
        "slug": "medical-dataset-group",
        "sources": [
            "02_memory/sources/whatsapp/2026-12-10-R2/WhatsApp_Chat_with_Medical_Dataset_Medical.txt",
        ],
        "primary_dir": "02_memory/sources/whatsapp/2026-12-10-R2",
    },
    "rag-rl-group": {
        "title": "Vault Stack — RAG RL group",
        "slug": "rag-rl-group",
        "sources": [
            "02_memory/sources/whatsapp/2026-12-10-R2/WhatsApp_Chat_with_RAG_RL_RAG.txt",
        ],
        "primary_dir": "02_memory/sources/whatsapp/2026-12-10-R2",
    },
}

os.makedirs(CHATS, exist_ok=True)
os.makedirs(ATT, exist_ok=True)

manifest = {
    "schema": "vs-rdcp-chat-vault-manifest/v1",
    "built_at_ist": BUILT_AT,
    "builder": "VS-L2-ORCHESTRATOR",
    "notes": "Source exports untouched. Hybrids are derived: primary export verbatim + deduplicated variant-only messages.",
    "threads": [],
}

thread_index_rows = []
for tid, t in THREADS.items():
    variants = []
    for rel in t["sources"]:
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            raise SystemExit(f"missing source {rel}")
        raw = open(p, "rb").read()
        text = raw.decode("utf-8", "replace")
        msgs = parse_export(text)
        variants.append({
            "kind": "file", "path": rel, "bytes": len(raw), "sha256": sha256_bytes(raw),
            "text": text, "msgs": msgs,
            "first": msgs[0]["date"] if msgs else None, "last": msgs[-1]["date"] if msgs else None,
            "lines": text.count("\n") + 1,
        })
    for zrel, member in t.get("zip_variants", []):
        zp = os.path.join(ROOT, zrel)
        if not os.path.exists(zp):
            continue
        for zm in parse_zip_member(zp):
            if zm["member"] != member:
                continue
            text = zm["text"]
            msgs = parse_export(text)
            variants.append({
                "kind": "zip-member", "path": zrel, "member": member, "bytes": zm["bytes"],
                "sha256": zm["sha256"], "text": text, "msgs": msgs,
                "first": msgs[0]["date"] if msgs else None, "last": msgs[-1]["date"] if msgs else None,
                "lines": text.count("\n") + 1,
            })

    # primary = newest last message date, then most messages, then a real file over a zip member, then bytes
    variants_sorted = sorted(variants, key=lambda v: (v["last"] or "", len(v["msgs"]), v["kind"] == "file", v["bytes"]), reverse=True)
    primary = variants_sorted[0]
    others = variants_sorted[1:]
    pkeys = {m["key"] for m in primary["msgs"]}
    # timestamps in primary for detecting same-timestamp different-text
    p_ts = {(m["date"], m["time"], m["sender"]) for m in primary["msgs"]}

    # union of unique messages from variants, dedup by key with source attribution
    seen = {}
    for v in others:
        for m in v["msgs"]:
            if m["key"] in pkeys:
                continue
            if m["key"] not in seen:
                seen[m["key"]] = {"date": m["date"], "time": m["time"], "sender": m["sender"],
                                  "text": m["text"], "sources": [], "edited_alt": False}
            src_label = v["path"] + ("::" + v["member"] if v["kind"] == "zip-member" else "")
            if src_label not in seen[m["key"]]["sources"]:
                seen[m["key"]]["sources"].append(src_label)
    unique_variant = sorted(seen.values(), key=lambda x: (x["date"], x["time"], x["sender"], x["text"]))
    for u in unique_variant:
        if (u["date"], u["time"], u["sender"]) in p_ts:
            u["edited_alt"] = True

    last_date = primary["last"] or "unknown"
    dirname = f"{last_date}_{t['slug']}"
    cdir = os.path.join(CHATS, dirname)
    os.makedirs(cdir, exist_ok=True)

    first = min((m["date"] for m in primary["msgs"]), default=None)
    last = max((m["date"] for m in primary["msgs"]), default=None)
    senders = sorted({m["sender"] for m in primary["msgs"]})

    # participants count (exclude system)
    msg_count = len(primary["msgs"])

    md = []
    md.append(f"# CHAT HYBRID — {t['title']} — through {last}\n")
    md.append("> Canonical date-organized chat record in the Vault Stack Control Plane Source Vault.\n"
              f"> Built {BUILT_AT} by VS-L2-ORCHESTRATOR. Source exports are preserved untouched; this file is derived.\n"
              "> The primary export is copied verbatim; variant-only lines from earlier/superseded exports follow, deduplicated.\n")
    md.append("## 1. Facts & provenance\n")
    md.append(f"- **Thread ID:** `CHAT-{tid}`")
    md.append(f"- **Thread:** {t['title']}")
    md.append(f"- **Coverage (primary export):** {first} → {last}")
    md.append(f"- **Messages in primary export (parsed):** {msg_count}")
    md.append(f"- **Senders in primary:** {', '.join(senders)}")
    md.append(f"- **Primary (newest, most complete) export:** `{primary['path']}` — {primary['bytes']:,} bytes, sha256 `{primary['sha256']}`")
    md.append(f"- **Variant-only messages preserved (not in primary, deduplicated):** {len(unique_variant)} (of which same-timestamp alternative text: {sum(1 for u in unique_variant if u['edited_alt'])})")
    md.append("")
    md.append("### Source variants merged (all preserved on disk, untouched)\n")
    md.append("| Role | Path | Format | Coverage | Msgs | Bytes | sha256 (16) | Variant-only msgs |")
    md.append("|---|---|---|---|---|---|---|---|")
    for v in variants_sorted:
        role = "PRIMARY" if v is primary else "variant"
        if v["kind"] == "zip-member":
            label = f"`{v['path']}` → `{v['member']}`"
            fmt = "zip member txt"
        else:
            label = f"`{v['path']}`"
            fmt = "pasted excerpt" if "pasted" in v["path"] or "mediacell_update" in v["path"] or v["path"].startswith("02_memory/sources/whatsapp/_chat") else "WhatsApp txt"
        vk = {m["key"] for m in v["msgs"]}
        only = sum(1 for k in vk if k not in pkeys) if v is not primary else 0
        md.append(f"| {role} | {label} | {fmt} | {v['first']} → {v['last']} | {len(v['msgs'])} | {v['bytes']:,} | `{v['sha256'][:16]}` | {only if v is not primary else '—'} |")
    md.append("")
    md.append("## 2. Primary export — verbatim\n")
    md.append("Everything between the fences is the untouched primary export text (no edits):\n")
    md.append("````text")
    md.append(primary["text"].rstrip("\n"))
    md.append("````\n")

    md.append("## 3. Messages present only in earlier / superseded exports\n")
    if unique_variant:
        md.append("These lines are absent from the primary export (WhatsApp edits, deletes, or format-difference lines). They are preserved here verbatim and deduplicated; each entry lists the source exports that contain it. `ALT` = same timestamp/sender as a primary message but different text (edited/superseded version).\n")
        md.append("| # | Date | Time | Sender | Flag | Text | Seen in variants |")
        md.append("|---|---|---|---|---|---|---|")
        for i, u in enumerate(unique_variant, 1):
            txt = u["text"].replace("|", "\\|").replace("\n", " ⏎ ")
            srcs = "; ".join(s.replace("02_memory/sources/whatsapp/", "") for s in u["sources"])
            md.append(f"| {i} | {u['date']} | {u['time']} | {u['sender'].replace('|', '/')} | {'ALT' if u['edited_alt'] else ''} | {txt} | {srcs} |")
    else:
        md.append("None — every parsed message in every variant is present in the primary export.")
    md.append("")

    # attachments from primary dir
    pdir = os.path.join(ROOT, t["primary_dir"])
    media = []
    for fn in sorted(os.listdir(pdir)):
        if fn.startswith("."):
            continue
        p = os.path.join(pdir, fn)
        if not os.path.isfile(p):
            continue
        if fn.lower().endswith((".txt", ".zip")) and ("Chat" in fn or fn.endswith(".zip")):
            continue
        if fn == "SHA256SUMS.txt":
            continue
        media.append((fn, os.path.getsize(p)))
    md.append("## 4. Attachments received in this thread's primary export folder\n")
    md.append(f"Folder: `{t['primary_dir']}/` — pointer sheet `ATTACHMENTS.md` in this folder; full index `00_SOURCE_VAULT/attachments/00_ATTACHMENTS_INDEX.md`.\n")
    if media:
        md.append("| File | Bytes |")
        md.append("|---|---|")
        for fn, sz in media:
            md.append(f"| `{fn}` | {sz:,} |")
    else:
        md.append("No media files in the primary folder.")
    md.append("")
    md.append("## 5. Integrity\n")
    md.append(f"- Primary export sha256: `{primary['sha256']}` ({primary['bytes']:,} bytes).")
    md.append(f"- Variant exports: {len(others)} files/members, all preserved. No source file was modified, moved or deleted by this build.")
    md.append(f"- Machine manifest: `00_SOURCE_VAULT/chats/CHAT_VAULT_MANIFEST.json`.")
    md.append("")
    with open(os.path.join(cdir, "CHAT_HYBRID.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    # ATTACHMENTS.md per thread
    amd = [f"# ATTACHMENTS — {t['title']} — through {last}\n",
           "Pointers only; originals stay in place.\n",
           f"Primary folder: `{t['primary_dir']}/`\n"]
    if media:
        amd.append("| File | Bytes | sha256 |")
        amd.append("|---|---|---|")
        for fn, sz in media:
            p = os.path.join(pdir, fn)
            amd.append(f"| `{fn}` | {sz:,} | `{sha256_file(p)}` |")
    else:
        amd.append("No media files in primary folder.")
    amd.append("")
    amd.append(f"Chat text: `00_SOURCE_VAULT/chats/{dirname}/CHAT_HYBRID.md`.")
    amd.append("")
    with open(os.path.join(cdir, "ATTACHMENTS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(amd))

    thread_meta = {
        "thread_id": f"CHAT-{tid}",
        "title": t["title"],
        "dir": f"chats/{dirname}",
        "coverage": {"first": first, "last": last},
        "primary": {"path": primary["path"], "bytes": primary["bytes"], "sha256": primary["sha256"],
                    "msgs": msg_count, "senders": senders},
        "variants": [{"path": v["path"], **({"member": v["member"]} if v["kind"] == "zip-member" else {}),
                      "bytes": v["bytes"], "sha256": v["sha256"], "msgs": len(v["msgs"]),
                      "first": v["first"], "last": v["last"]} for v in others],
        "variant_only_messages": len(unique_variant),
        "variant_only_alt_text": sum(1 for u in unique_variant if u["edited_alt"]),
        "files": {
            "CHAT_HYBRID.md": {"bytes": os.path.getsize(os.path.join(cdir, "CHAT_HYBRID.md")),
                               "sha256": sha256_file(os.path.join(cdir, "CHAT_HYBRID.md"))},
            "ATTACHMENTS.md": {"bytes": os.path.getsize(os.path.join(cdir, "ATTACHMENTS.md")),
                               "sha256": sha256_file(os.path.join(cdir, "ATTACHMENTS.md"))},
        },
        "attachments": [{"file": fn, "bytes": sz} for fn, sz in media],
    }
    manifest["threads"].append(thread_meta)
    thread_index_rows.append(thread_meta)

# ------------------------------------------------------------------ index
idx = []
idx.append("# 00_SOURCE_VAULT/chats — CANONICAL CHAT VAULT INDEX (organized by thread, dated through last message)\n")
idx.append(f"**Built:** {BUILT_AT} by VS-L2-ORCHESTRATOR · **Threads:** {len(thread_index_rows)}\n")
idx.append("Sources are the preserved WhatsApp exports under `02_memory/sources/whatsapp/` (untouched). Each folder holds a **hybrid chat MD** (`CHAT_HYBRID.md`: provenance + primary newest export verbatim + deduplicated messages found only in earlier/superseded exports + attachment table) and `ATTACHMENTS.md`.\n")
idx.append("| Thread | Folder | Coverage | Primary messages | Variants merged | Variant-only preserved | CHAT_HYBRID.md sha256 (16) |")
idx.append("|---|---|---|---|---|---|---|")
for m in thread_index_rows:
    idx.append(f"| {m['title']} | `{m['dir'].split('/')[-1]}/` | {m['coverage']['first']} → {m['coverage']['last']} | {m['primary']['msgs']} | {len(m['variants'])} | {m['variant_only_messages']} ({m['variant_only_alt_text']} alt) | `{m['files']['CHAT_HYBRID.md']['sha256'][:16]}` |")
idx.append("")
idx.append("## How to read")
idx.append("1. Newest state of each conversation: the PRIMARY export inside each `CHAT_HYBRID.md` §2 (the latest cumulative export).")
idx.append("2. Edited/deleted messages and format differences: §3 (variant-only lines with their source exports).")
idx.append("3. Files received in chat: each thread's `ATTACHMENTS.md` and `00_SOURCE_VAULT/attachments/00_ATTACHMENTS_INDEX.md`.")
idx.append("4. Calls remain in `00_SOURCE_VAULT/calls/` (`00_CALLS_INDEX.md`); transcripts canon in `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` + `03_RAW_REFINED_CALL_TRANSCRIPTS.md`.")
idx.append("")
idx.append("## Notes")
idx.append("- The Vinay 1:1 thread merges 13 exports (`2026-12-10` → `2026-12-23 14:31`; includes the two earliest `_chat*.txt` exports in bracket format and the 8 Dec MediaCell-update paste). Older exports contain messages later edited/deleted in WhatsApp; they are preserved in §3, not discarded.")
idx.append("- The Nilesh 1:1 thread merges 5 exports (latest through 2026-12-23 14:58).")
idx.append("- Group threads: General (2 sources + zip member), Medical Dataset group, RAG RL group — single exports from 2026-12-10-R2.")
idx.append("- Attachment text extractions `DOC-20261216-WA0001..0005.txt` are PDF-to-text extracts; originals remain `.pdf`/`.docx` in the same folder.")
idx.append("")
with open(os.path.join(CHATS, "CHATS_INDEX.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(idx))
manifest["index"] = {"path": "00_SOURCE_VAULT/chats/CHATS_INDEX.md",
                     "bytes": os.path.getsize(os.path.join(CHATS, "CHATS_INDEX.md")),
                     "sha256": sha256_file(os.path.join(CHATS, "CHATS_INDEX.md"))}
with open(os.path.join(CHATS, "CHAT_VAULT_MANIFEST.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=2, ensure_ascii=False)

# ------------------------------------------------------------------ attachments index
al = []
al.append("# 00_SOURCE_VAULT/attachments — CANONICAL ATTACHMENTS INDEX\n")
al.append(f"**Built:** {BUILT_AT} by VS-L2-ORCHESTRATOR\n")
al.append("Attachments stay at their original locations; this index points to them and to the per-record pointer sheets.\n")
al.append("## 1. Per-call attachment sheets (date-ordered)\n")
calls_man = json.load(open(os.path.join(VAULT, "calls/CALL_VAULT_MANIFEST.json")))
al.append("| Record | Date / time (IST) | Counterparty | Attachment sheet |")
al.append("|---|---|---|---|")
for r in calls_man["records"]:
    al.append(f"| {r['record']} | {r['date_time_ist']} | {r['counterparty']} | `calls/{r['dir'].split('/')[-1]}/ATTACHMENTS.md` |")
al.append("")
al.append("## 2. Per-chat-thread attachments\n")
al.append("| Thread | Coverage | Primary folder | Files | Sheet |")
al.append("|---|---|---|---|---|")
for m in thread_index_rows:
    folder = None
    for tid, t in THREADS.items():
        if t["title"] == m["title"]:
            folder = t["primary_dir"]
    al.append(f"| {m['title']} | {m['coverage']['first']} → {m['coverage']['last']} | `{folder}/` | {len(m['attachments'])} | `{m['dir']}/ATTACHMENTS.md` |")
al.append("")
al.append("## 3. Dated attachment folders in the control plane\n")
pr = os.path.join(ROOT, "02_memory/sources/project_reference")
if os.path.isdir(pr):
    al.append("### `02_memory/sources/project_reference/<date>/`\n")
    al.append("| Date folder | Files | Bytes total |")
    al.append("|---|---|---|")
    for dn in sorted(os.listdir(pr)):
        dp = os.path.join(pr, dn)
        if not os.path.isdir(dp):
            continue
        fs = [os.path.join(r, fn) for r, _, fns in os.walk(dp) for fn in fns if not fn.startswith(".")]
        al.append(f"| `{dn}/` | {len(fs)} | {sum(os.path.getsize(x) for x in fs):,} |")
    al.append("")
wa_dates = sorted({d for d in os.listdir(WA) if re.match(r"^\d{4}-\d{2}-\d{2}", d)})
al.append("### `02_memory/sources/whatsapp/<date>/` (immutable chat exports + received media)\n")
al.append("| Date folder | Files | Bytes total |")
al.append("|---|---|---|")
for dn in wa_dates:
    dp = os.path.join(WA, dn)
    fs = [os.path.join(r, fn) for r, _, fns in os.walk(dp) for fn in fns if not fn.startswith(".")] if os.path.isdir(dp) else [dp]
    al.append(f"| `{dn}{'/' if os.path.isdir(dp) else ''}` | {len(fs)} | {sum(os.path.getsize(x) for x in fs) if os.path.isdir(dp) else os.path.getsize(dp):,} |")
al.append("")
al.append("### `02_memory/sources/recordings/<date>/` (audio originals; hashes appear in per-call `ATTACHMENTS.md`)\n")
rec = os.path.join(ROOT, "02_memory/sources/recordings")
if os.path.isdir(rec):
    al.append("| Date folder | Files | Bytes total |")
    al.append("|---|---|---|")
    for dn in sorted(os.listdir(rec)):
        dp = os.path.join(rec, dn)
        if os.path.isdir(dp) and not dn.startswith("_"):
            fs = [os.path.join(r, fn) for r, _, fns in os.walk(dp) for fn in fns if not fn.startswith(".")]
            al.append(f"| `{dn}/` | {len(fs)} | {sum(os.path.getsize(x) for x in fs):,} |")
    al.append("")
al.append("### `_originals_received_2026-12-03/` (original Nov–Dec WhatsApp audio/chat drops)\n")
orig = os.path.join(ROOT, "_originals_received_2026-12-03")
if os.path.isdir(orig):
    fs = [os.path.join(r, fn) for r, _, fns in os.walk(orig) for fn in fns if not fn.startswith(".")]
    al.append(f"- {len(fs)} files, {sum(os.path.getsize(x) for x in fs):,} bytes; manifest `_originals_received_2026-12-03/SHA256SUMS.txt`.\n")
with open(os.path.join(ATT, "00_ATTACHMENTS_INDEX.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(al))

print("threads:", len(thread_index_rows))
for m in thread_index_rows:
    print(" ", m["dir"], "| primary msgs", m["primary"]["msgs"], "| coverage", m["coverage"],
          "| variants", len(m["variants"]), "| variant-only", m["variant_only_messages"],
          "| alt", m["variant_only_alt_text"], "| hybrid sha", m["files"]["CHAT_HYBRID.md"]["sha256"][:16])
print("index sha", manifest["index"]["sha256"], "bytes", manifest["index"]["bytes"])
print("manifest sha", sha256_file(os.path.join(CHATS, "CHAT_VAULT_MANIFEST.json")))
print("attachments index sha", sha256_file(os.path.join(ATT, "00_ATTACHMENTS_INDEX.md")))
