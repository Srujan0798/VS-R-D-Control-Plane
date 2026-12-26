#!/usr/bin/env python3
"""Build the date-organized canonical call vault (26 hybrid call records).

Derived on 2026-12-23 from the two canonical files:
  - 00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md
  - 00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md
Originals are read-only. Bodies are copied losslessly; nothing is rewritten.
"""
import hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # VS R&D CP
VAULT = os.path.join(ROOT, "00_SOURCE_VAULT")
RAW = os.path.join(VAULT, "02_RAW_CALL_TRANSCRIPTS.md")
REF = os.path.join(VAULT, "03_RAW_REFINED_CALL_TRANSCRIPTS.md")
CALLS = os.path.join(VAULT, "calls")
BUILT_AT = "2026-12-23 20:55 IST"


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sha256_text(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def slug(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "unknown"


def parse_records(path, stop_patterns):
    lines = open(path, encoding="utf-8").read().split("\n")
    starts = [(i, m.group(1)) for i, l in enumerate(lines)
              if (m := re.match(r"^## Record (\d{2}) — ", l))]
    recs = {}
    for idx, (i, num) in enumerate(starts):
        end = starts[idx + 1][0] if idx + 1 < len(starts) else len(lines)
        # stop at a non-record top-level heading after this record (refined file)
        for j in range(i + 1, end):
            if lines[j].startswith("## ") and any(re.match(p, lines[j]) for p in stop_patterns):
                end = j
                break
        recs[int(num)] = {"heading_line": i, "end_line": end, "heading": lines[i],
                          "content": "\n".join(lines[i:end])}
    return recs


raw_text = open(RAW, encoding="utf-8").read()
raw_lines = raw_text.split("\n")
raw_recs = parse_records(RAW, [r"^## (?!Record )"])
ref_recs = parse_records(REF, [r"^## (?!Record )"])

# manifest table rows
manifest = {}
for l in raw_lines:
    if re.match(r"^\| \d+ \|", l):
        c = [x.strip() for x in l.strip("|").split("|")]
        manifest[int(c[0])] = {"datetime": c[1], "counterparty": c[2], "duration": c[3],
                               "audio": c[4].strip("`"), "transcript": c[5].strip("`"),
                               "sha16": c[6].strip("`"), "index_call": c[7]}

assert sorted(raw_recs) == list(range(1, 27)), sorted(raw_recs)
assert sorted(ref_recs) == list(range(1, 27)), sorted(ref_recs)
assert sorted(manifest) == list(range(1, 27)), sorted(manifest)

os.makedirs(CALLS, exist_ok=True)
records_out = []
for n in range(1, 27):
    rr = raw_recs[n]
    fr = ref_recs[n]
    rc = rr["content"]
    rhead = rr["heading"][len("## Record %02d — " % n):]
    parts = rhead.split(" — ")
    dt_raw = parts[0].strip()
    cp = parts[1].strip() if len(parts) > 1 else ""
    fhead = fr["heading"][len("## Record %02d — " % n):]
    # metadata bullets from raw record
    def bullet(label):
        m = re.search(r"^- \*\*" + re.escape(label) + r":\*\* (.*)$", rc, re.M)
        return m.group(1).strip() if m else ""
    b_audio = bullet("Audio")
    b_trans = bullet("Source transcript (copied verbatim from)")
    b_sha = bullet("Source sha256 (verified by me)")
    b_size = bullet("Source size")
    b_tool = bullet("Transcription tool")
    b_diar = bullet("Diarization")
    b_attrib = bullet("Attribution caveat")
    b_event = bullet("Event record")
    b_index = bullet("Index call #")
    b_handling = bullet("Body handling")
    # verbatim block
    m = re.search(r"^<<<BEGIN_VERBATIM record=%02d>>>\n(.*?)\n<<<END_VERBATIM record=%02d>>>$" % (n, n), rc, re.M | re.S)
    assert m, f"no verbatim block for record {n}"
    verbatim = m.group(1)
    assert m.group(0) in rc
    # dir name
    dm = re.match(r"^(\d{4}-\d{2}-\d{2})[ ,]+(?:(\d{2}):(\d{2}))?", dt_raw)
    day = dm.group(1)
    if dm.group(2):
        slot = f"{dm.group(1)}_{dm.group(2)}{dm.group(3)}"
    else:
        slot = f"{dm.group(1)}_meeting"
    dirname = f"{n:02d}_{slot}_{slug(cp)}"
    cdir = os.path.join(CALLS, dirname)
    os.makedirs(cdir, exist_ok=True)

    # audio facts
    audio_rel = manifest[n]["audio"].strip("`")
    audio_abs = None
    audio_exists = False
    audio_size = None
    audio_sha = None
    if audio_rel and audio_rel != "no local audio":
        cand = os.path.join(ROOT, audio_rel)
        if os.path.exists(cand):
            audio_abs = cand
            audio_exists = True
            audio_size = os.path.getsize(cand)
            audio_sha = sha256_file(cand)
    # transcript fact
    trans_rel = manifest[n]["transcript"].strip("`")
    trans_abs = os.path.join(ROOT, trans_rel)
    trans_exists = os.path.exists(trans_abs)
    trans_disk_sha = sha256_file(trans_abs) if trans_exists else None

    title = fhead.split(" — ", 2)[2] if len(fhead.split(" — ")) >= 3 else fhead
    title = title.strip()

    hybrid = []
    hybrid.append(f"# CALL HYBRID — Record {n:02d} — {dt_raw} — {cp}\n")
    hybrid.append("> Canonical date-organized call record in the Vault Stack Control Plane Source Vault.\n"
                  f"> Built {BUILT_AT} losslessly from the two canonical files "
                  "`00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` (verbatim raw) and\n"
                  "> `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md` (refined structured record).\n"
                  "> No source body was edited. Stable record ID: `CALL-%02d` = `Record %02d` in both originals.\n" % (n, n))
    hybrid.append("## 1. Facts & provenance\n")
    hybrid.append(f"- **Record ID:** CALL-{n:02d} (Record {n:02d} in raw and refined canon)")
    hybrid.append(f"- **Index call #:** {b_index or manifest[n]['index_call']}")
    hybrid.append(f"- **Date / time (IST):** {dt_raw}")
    hybrid.append(f"- **Counterparty:** {cp}")
    hybrid.append(f"- **Duration (only if the source states it):** {manifest[n]['duration']}")
    hybrid.append(f"- **Audio original:** `{audio_rel}`" + (f" — present on disk ({audio_size:,} bytes, sha256 `{audio_sha}`)" if audio_exists else " — not present as a local recording file"))
    hybrid.append(f"- **Source transcript (verbatim source):** `{trans_rel}`" + (f" — present on disk" if trans_exists else " — pointer not on disk; see note below"))
    hybrid.append(f"- **Transcript sha256 (record header):** `{b_sha.strip('`')}`")
    hybrid.append(f"- **Source size (record header):** {b_size}")
    hybrid.append(f"- **Transcription tool:** {b_tool}")
    if b_diar:
        hybrid.append(f"- **Diarization:** {b_diar}")
    if b_attrib:
        hybrid.append(f"- **Attribution caveat:** {b_attrib}")
    if b_handling:
        hybrid.append(f"- **Body handling:** {b_handling}")
    if b_event:
        hybrid.append(f"- **Event record:** `{b_event.strip('`')}`")
    hybrid.append(f"- **Refined record title:** {title}")
    if not trans_exists:
        hybrid.append(f"- **Pointer note:** the manifest points to `{trans_rel}`; the verified on-disk canonical copy is recorded in `ATTACHMENTS.md` and `00_INDEX.md` OI-1.")
    hybrid.append("")
    hybrid.append("## 2. Raw transcript — verbatim\n")
    hybrid.append("Everything from the record heading through the END marker is copied as-is from `02_RAW_CALL_TRANSCRIPTS.md`:\n")
    hybrid.append("````markdown")
    hybrid.append(rc.rstrip("\n"))
    hybrid.append("````\n")
    hybrid.append("## 3. Refined structured record\n")
    hybrid.append("Copied as-is from `03_RAW_REFINED_CALL_TRANSCRIPTS.md`:\n")
    hybrid.append("````markdown")
    hybrid.append(fr["content"].rstrip("\n"))
    hybrid.append("````\n")
    hybrid.append("## 4. Provenance & verification\n")
    hybrid.append(f"- Raw canon file: `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` sha256 `{sha256_file(RAW)}` — Record {n:02d} at line {rr['heading_line']+1}.")
    hybrid.append(f"- Refined canon file: `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md` sha256 `{sha256_file(REF)}` — Record {n:02d} at line {fr['heading_line']+1}.")
    hybrid.append(f"- Verbatim body sha256 (as stored inside the raw record, UTF-8, no trailing newline added): `{sha256_text(verbatim)}`.")
    if audio_exists:
        hybrid.append(f"- Audio original on disk: `{audio_rel}` ({audio_size:,} bytes) sha256 `{audio_sha}`.")
    hybrid.append(f"- This hybrid file is a derived index-like merge; the two canon files above remain the source of truth. Manifest: `00_SOURCE_VAULT/calls/CALL_VAULT_MANIFEST.json`.")
    hybrid.append("")
    hybrid_txt = "\n".join(hybrid)
    hpath = os.path.join(cdir, "CALL_HYBRID.md")
    with open(hpath, "w", encoding="utf-8") as f:
        f.write(hybrid_txt)

    # ---- ATTACHMENTS.md ----
    att = [f"# ATTACHMENTS & RELATED SOURCES — Record {n:02d} — {dt_raw} — {cp}\n",
           "Pointers only. No attachment content is copied or edited here; originals stay at their stated paths.\n"]
    att.append("## Original audio / transcript")
    if audio_exists:
        att.append(f"- Audio: `{audio_rel}` ({audio_size:,} bytes) sha256 `{audio_sha}`")
    else:
        att.append(f"- Audio: {audio_rel or 'no local audio'}")
    if trans_exists:
        att.append(f"- Verbatim source transcript: `{trans_rel}` ({os.path.getsize(trans_abs):,} bytes) sha256 `{trans_disk_sha}`")
    else:
        att.append(f"- Manifest transcript pointer: `{trans_rel}` (not present at that path)")
        if n == 14:
            alt = "02_memory/sources/transcripts/provided/2026-12-09/sync_setup_evals_bank_transcript.md"
            ap = os.path.join(ROOT, alt)
            if os.path.exists(ap):
                att.append(f"- Verified on-disk canonical meeting transcript: `{alt}` ({os.path.getsize(ap):,} bytes) sha256 `{sha256_file(ap)}`")
            alt2 = "02_memory/sources/transcripts/provided/2026-12-09/sync_setup_evals_bank_fathom_summary.md"
            ap2 = os.path.join(ROOT, alt2)
            if os.path.exists(ap2):
                att.append(f"- Related summary: `{alt2}` ({os.path.getsize(ap2):,} bytes) sha256 `{sha256_file(ap2)}`")
    if b_event:
        ev = b_event.strip("`")
        ep = os.path.join(ROOT, ev)
        att.append(f"- Event record: `{ev}`" + (f" ({os.path.getsize(ep):,} bytes) sha256 `{sha256_file(ep)}`" if os.path.exists(ep) else " (not found at that path)"))
    att.append("")
    att.append(f"## Dated files in the control-plane source layers for {day}\n")
    any_dated = False
    rec_dir = os.path.join(ROOT, "02_memory/sources/recordings", day)
    if os.path.isdir(rec_dir):
        any_dated = True
        att.append(f"### `02_memory/sources/recordings/{day}/`")
        for fn in sorted(os.listdir(rec_dir)):
            p = os.path.join(rec_dir, fn)
            if os.path.isfile(p) and not fn.startswith("."):
                att.append(f"- `{fn}` — {os.path.getsize(p):,} bytes")
        att.append("")
    wa_root = os.path.join(ROOT, "02_memory/sources/whatsapp")
    if os.path.isdir(wa_root):
        for dn in sorted(os.listdir(wa_root)):
            if dn.startswith(day):
                dp = os.path.join(wa_root, dn)
                if os.path.isdir(dp):
                    any_dated = True
                    att.append(f"### `02_memory/sources/whatsapp/{dn}/`")
                    files = []
                    for r, _, fs in os.walk(dp):
                        for fn in fs:
                            if fn.startswith("."):
                                continue
                            fp = os.path.join(r, fn)
                            files.append((os.path.relpath(fp, dp), os.path.getsize(fp)))
                    files.sort()
                    for rel, sz in files[:25]:
                        att.append(f"- `{rel}` — {sz:,} bytes")
                    if len(files) > 25:
                        att.append(f"- … {len(files)-25} more files (see chats index `00_SOURCE_VAULT/chats/00_CHATS_INDEX.md`)")
                    att.append("")
                elif os.path.isfile(dp) and dn == f"{day}_mediacell_update.txt":
                    any_dated = True
                    att.append(f"### `02_memory/sources/whatsapp/{dn}` — {os.path.getsize(dp):,} bytes")
                    att.append("")
    pr_dir = os.path.join(ROOT, "02_memory/sources/project_reference", day)
    if os.path.isdir(pr_dir):
        any_dated = True
        att.append(f"### `02_memory/sources/project_reference/{day}/`")
        for r, _, fs in os.walk(pr_dir):
            for fn in sorted(fs):
                fp = os.path.join(r, fn)
                att.append(f"- `{os.path.relpath(fp, pr_dir)}` — {os.path.getsize(fp):,} bytes")
        att.append("")
    prov_dir = os.path.join(ROOT, "02_memory/sources/transcripts/provided", day)
    if os.path.isdir(prov_dir):
        any_dated = True
        att.append(f"### `02_memory/sources/transcripts/provided/{day}/`")
        for r, _, fs in os.walk(prov_dir):
            for fn in sorted(fs):
                fp = os.path.join(r, fn)
                att.append(f"- `{os.path.relpath(fp, prov_dir)}` — {os.path.getsize(fp):,} bytes")
        att.append("")
    if n == 14:
        att.append("### Meeting pointer note")
        att.append("- Manifest lists `meetings_vinay/dec9_meeting_transcript.md` (owner-pack pointer, not found on disk). The verified on-disk canonical copy is listed above under §Original audio / transcript.")
        att.append("")
    if not any_dated:
        att.append("- No date-matched files in recordings / whatsapp / project_reference / provided layers.")
        att.append("")
    att.append("Full chat/attachment indices: `00_SOURCE_VAULT/chats/00_CHATS_INDEX.md`, `00_SOURCE_VAULT/attachments/00_ATTACHMENTS_INDEX.md`.")
    att.append("")
    atxt = "\n".join(att)
    with open(os.path.join(cdir, "ATTACHMENTS.md"), "w", encoding="utf-8") as f:
        f.write(atxt)

    records_out.append({
        "record": n, "call_id": f"CALL-{n:02d}", "date_time_ist": dt_raw, "day": day,
        "counterparty": cp, "duration": manifest[n]["duration"],
        "audio": audio_rel, "audio_on_disk": audio_exists, "audio_size": audio_size, "audio_sha256": audio_sha,
        "transcript_manifest_path": trans_rel, "transcript_on_disk": trans_exists, "transcript_disk_sha256": trans_disk_sha,
        "transcript_header_sha256": b_sha, "index_call": b_index or manifest[n]["index_call"],
        "refined_title": title, "dir": f"calls/{dirname}",
        "files": {"CALL_HYBRID.md": {"bytes": os.path.getsize(hpath), "sha256": sha256_file(hpath)},
                  "ATTACHMENTS.md": {"bytes": os.path.getsize(os.path.join(cdir, 'ATTACHMENTS.md')), "sha256": sha256_file(os.path.join(cdir, 'ATTACHMENTS.md'))}},
        "verbatim_body_sha256": sha256_text(verbatim),
    })

# ---- index md ----
idx = []
idx.append("# 00_SOURCE_VAULT/calls — CANONICAL CALL VAULT INDEX (organized by meeting/call date)\n")
idx.append(f"**Built:** {BUILT_AT} by VS-L2-ORCHESTRATOR · **Records:** 26/26 (CALL-01 … CALL-26)\n")
idx.append("**Canonical originals (unchanged):**")
idx.append(f"- `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` — sha256 `{sha256_file(RAW)}`")
idx.append(f"- `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md` — sha256 `{sha256_file(REF)}`")
idx.append("\nEach folder below holds one **hybrid call MD** (`CALL_HYBRID.md`: facts/provenance + verbatim raw record + refined structured record) and `ATTACHMENTS.md` (dated audio/chat/reference pointers). Hybrid files are derived, lossless merges; the two canon files above remain the source of truth. Machine manifest: `CALL_VAULT_MANIFEST.json`.\n")
idx.append("| # | Record ID | Date / time (IST) | Counterparty | Duration (stated) | Folder | CALL_HYBRID.md sha256 (16) | Audio on disk |")
idx.append("|---|---|---|---|---|---|---|---|")
for r in records_out:
    idx.append(f"| {r['record']} | `{r['call_id']}` | {r['date_time_ist']} | {r['counterparty']} | {r['duration']} | `{r['dir'].split('/')[-1]}/` | `{r['files']['CALL_HYBRID.md']['sha256'][:16]}` | {'yes' if r['audio_on_disk'] else 'no (' + ('transcript-only meeting' if 'meeting' in r['dir'] else 'not on disk') + ')'} |")
idx.append("")
idx.append("## Reading order")
idx.append("1. Newest call: `26_2026-12-21_1629_vinay-gahlot/CALL_HYBRID.md`.")
idx.append("2. Project view: refined file §Latest updates by project + `02_memory/knowledge/calls/`.")
idx.append("3. Chats: `00_SOURCE_VAULT/chats/00_CHATS_INDEX.md` (date-ordered; original WhatsApp exports in `02_memory/sources/whatsapp/<date>/`).")
idx.append("4. Attachments: per-call `ATTACHMENTS.md` + `00_SOURCE_VAULT/attachments/00_ATTACHMENTS_INDEX.md`.")
idx.append("\n## Integrity")
idx.append("- All 26 raw record headings matched all 26 refined record headings by record number 01–26.")
idx.append("- Every hybrid embeds the exact raw record text and exact refined record text from the canon files inside code fences; nothing rewritten.")
idx.append("- Speaker attribution caveat: acoustic diarization exists for 20 Dec and 21 Dec calls only; all other records are inference-attributed (stated in each `CALL_HYBRID.md`).")
idx.append("")
ipath = os.path.join(CALLS, "00_CALLS_INDEX.md")
with open(ipath, "w", encoding="utf-8") as f:
    f.write("\n".join(idx))

man = {
    "schema": "vs-rdcp-call-vault-manifest/v1",
    "built_at_ist": BUILT_AT,
    "builder": "VS-L2-ORCHESTRATOR",
    "canonical_sources": {
        "raw": {"path": "00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md", "bytes": os.path.getsize(RAW), "sha256": sha256_file(RAW)},
        "refined": {"path": "00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md", "bytes": os.path.getsize(REF), "sha256": sha256_file(REF)},
    },
    "record_count": len(records_out),
    "index": {"path": "00_SOURCE_VAULT/calls/00_CALLS_INDEX.md", "bytes": os.path.getsize(ipath), "sha256": sha256_file(ipath)},
    "records": records_out,
}
mpath = os.path.join(CALLS, "CALL_VAULT_MANIFEST.json")
with open(mpath, "w", encoding="utf-8") as f:
    json.dump(man, f, indent=2, ensure_ascii=False)

print("built", len(records_out), "call records in", CALLS)
print("index sha256", sha256_file(ipath))
print("manifest sha256", sha256_file(mpath))
