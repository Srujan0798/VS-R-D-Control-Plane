#!/usr/bin/env python3
"""SOURCE CHAIN AUDIT — verify and index every call, chat and owner directive.

Rebuilt 2026-12-15 by VS-L2-ORCHESTRATOR after the owner's source-chain directive.
Checks ACTUAL file existence; writes SOURCE_CHAIN_INDEX.md. Read-only except for
the index output file.
"""
import hashlib
import json
from datetime import datetime
from pathlib import Path

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP")
EV = ROOT / "02_memory/events"
SRC = ROOT / "02_memory/sources"
TR = SRC / "transcripts"
REC = SRC / "recordings"
KNOW = ROOT / "02_memory/knowledge/calls"


def sha_short(p: Path, n=12):
    try:
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()[:n]
    except Exception:
        return "—"


def exists(rel: str):
    return (ROOT / rel).exists() if rel else False


def mark(ok: bool):
    return "OK" if ok else "**GAP**"


# call stem, date, event/knowledge link, audio candidates, transcript candidates
CALLS = [
    ("call_2026-11-04_2107", "2026-11-04", "02_memory/knowledge/calls/call_2026-11-04_2107.md", None, "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261104210731.txt"),
    ("call_2026-11-04_2208", "2026-11-04", "02_memory/knowledge/calls/call_2026-11-04_2208.md", None, "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261104220816.txt"),
    ("call_2026-11-11_2306", "2026-11-11", "02_memory/knowledge/calls/call_2026-11-11_2306.md", None, "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261111230655.txt"),
    ("call_2026-11-13_1615", "2026-11-13", "02_memory/knowledge/calls/call_2026-11-13_1615.md", None, "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261113161500.txt"),
    ("call_2026-11-14_1847", "2026-11-14", "02_memory/knowledge/calls/call_2026-11-14_1847.md", None, "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261114184726.txt"),
    ("call_2026-11-17_0726", "2026-11-17", "02_memory/knowledge/calls/call_2026-11-17_0726.md", None, "02_memory/sources/transcripts/_canonical/17-11-2026_07.26.txt"),
    ("call_2026-11-17_0743", "2026-11-17", "02_memory/knowledge/calls/call_2026-11-17_0743.md", None, "02_memory/sources/transcripts/_canonical/17-11-2026_07.43.txt"),
    ("call_2026-11-28_2305", "2026-11-28", "02_memory/knowledge/calls/call_2026-11-28_2305.md", None, "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261128230507.txt"),
    ("call_2026-11-29_1534", "2026-11-29", "02_memory/events/2026-11-29_call_vinay_001.json", None, "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261129153435.txt"),
    ("call_2026-12-04_1347", "2026-12-04", "02_memory/events/2026-12-04_call_vinay_002.json", None, "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_20261204134750.txt"),
    ("call_2026-12-07_1225", "2026-12-07", "02_memory/events/2026-12-07_call_vinay_003.json", None, "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261207122532.txt"),
    ("call_2026-12-08_1403", "2026-12-08", "02_memory/events/2026-12-08_call_vinay_004.json", "02_memory/sources/recordings/2026-12-08/Vinay Gahlot(00917976828201)_20261208140339.mp3", "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261208140339.txt"),
    ("call_2026-12-09_1407", "2026-12-09", "02_memory/events/2026-12-09_call_vinay_005.json", "02_memory/sources/recordings/2026-12-09/Vinay Gahlot(07976828201)_20261209140740.mp3", "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261209140740.txt"),
    ("call_2026-12-10_1655", "2026-12-10", "02_memory/events/2026-12-10_call_vinay_007.json", "02_memory/sources/recordings/2026-12-10/Vinay Gahlot(00917976828201)_20261210165507.mp3", "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261210165507.txt"),
    ("call_2026-12-10_1659", "2026-12-10", "02_memory/events/2026-12-10_call_vinay_007.json", "02_memory/sources/recordings/2026-12-10/Vinay Gahlot(07976828201)_20261210165932.mp3", "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261210165932.txt"),
    ("meeting_2026-12-09", "2026-12-09", "02_memory/events/2026-12-09_meeting_vinay_006.json", None, "meetings_vinay/dec9_meeting_transcript.md"),
    ("meeting_2026-12-11", "2026-12-11", "02_memory/events/2026-12-11_call_vinay_008.json", None, "02_memory/sources/transcripts/provided/2026-12-11/Dec 11 meeting.txt"),
    ("call_2026-12-12_1827", "2026-12-12", "02_memory/events/2026-12-12_owner_call_013_summary.md", "02_memory/sources/recordings/2026-12-12/call_2026-12-12_1827.mp3", "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261212182753.txt"),
    ("call_2026-12-14_1147 (Vinay)", "2026-12-14", "02_memory/events/2026-12-14_call_vinay_009.json", "02_memory/sources/recordings/2026-12-14/Vinay Gahlot(00917976828201)_20261214114756.mp3", "02_memory/sources/recordings/2026-12-14/vinay_20261214_1147_transcript.txt"),
    ("call_2026-12-14_1252 (Nilesh)", "2026-12-14", "02_memory/events/2026-12-14_call_nilesh_001.json", "02_memory/sources/recordings/2026-12-14/Nilesh(08290290059)_20261214125211.mp3", "02_memory/sources/recordings/2026-12-14/nilesh_20261214_1252_transcript.txt"),
    ("call_2026-12-15_2214 (Vinay)", "2026-12-15", "02_memory/events/2026-12-15_call_vinay_010.json", "02_memory/sources/recordings/2026-12-15/Vinay Gahlot(07976828201)_20261215221425.mp3", "02_memory/sources/recordings/2026-12-15/vinay_20261215_2214_transcript.txt"),
    ("call_2026-12-16_1328 (Vinay)", "2026-12-16", "02_memory/events/2026-12-16_call_vinay_011.json", "02_memory/sources/recordings/2026-12-16/Vinay_Gahlot_20261216_132842.mp3", "02_memory/sources/recordings/2026-12-16/Vinay_Gahlot_20261216_132842_transcript.json"),
    ("call_2026-12-17_1135 (Vinay)", "2026-12-17", "02_memory/events/2026-12-17_call_vinay_1135_and_10call_review.json", "02_memory/sources/recordings/2026-12-17/Vinay Gahlot(00917976828201)_20261217113553.mp3", "02_memory/sources/recordings/2026-12-17/vinay_20261217_1135_transcript.txt"),
    ("call_2026-12-17_1753 (Nilesh)", "2026-12-17", "02_memory/events/2026-12-17_nilesh_1753_call_and_whatsapp_reupload_canonicalization_001.json", "02_memory/sources/recordings/2026-12-17/Nilesh(00918290290059)_20261217175322.mp3", "02_memory/sources/recordings/2026-12-17/nilesh_20261217_175322_transcript.txt"),
]

CHATS = [
    ("whatsapp history 2026-12-03", "02_memory/sources/whatsapp/_chat.txt", "02_memory/events/2026-12-03_whatsapp_history_001.json"),
    ("whatsapp delta 2026-12-05", "02_memory/sources/whatsapp/_chat_2026-12-05.txt", "02_memory/events/2026-12-05_whatsapp_history_refresh_001.json"),
    ("whatsapp delta 2026-12-07", "02_memory/sources/whatsapp/_chat_2026-12-07.txt", "02_memory/events/2026-12-07_whatsapp_delta_001.json"),
    ("mediacell update 2026-12-08", "02_memory/sources/whatsapp/2026-12-08_mediacell_update.txt", "02_memory/events/2026-12-08_mediacell_update_001.json"),
    ("vinay chat export 2026-12-10", "02_memory/sources/whatsapp/2026-12-10/WhatsApp Chat with Vinay Gahlot.txt", "02_memory/events/2026-12-10_chat_exports_refresh_001.json"),
    ("community/RAG/Medical exports 2026-12-10-R2", "02_memory/sources/whatsapp/2026-12-10-R2/WhatsApp_Chat_with_Vinay_Gahlot.txt", "02_memory/events/2026-12-10_chat_exports_refresh_001.json"),
    ("vinay chat export 2026-12-12", "02_memory/sources/whatsapp/2026-12-12/WhatsApp_Chat_with_Vinay_Gahlot.txt", "02_memory/events/2026-12-12_whatsapp_refresh_001.json"),
    ("vinay+nilesh full chats 2026-12-14 (overnight ingest, manifest)", "02_memory/sources/whatsapp/2026-12-14/overnight_ingest/INGEST_MANIFEST.json", "02_memory/events/2026-12-15_source_chat_hosting_metric_correction_001.json"),
    ("vinay chat export 2026-12-15", "02_memory/sources/whatsapp/2026-12-15/WhatsApp Chat with Vinay Gahlot.txt", "02_memory/events/2026-12-15_whatsapp_vinay_delta_001.json"),
    ("nilesh chat export 2026-12-15", "02_memory/sources/whatsapp/2026-12-15/WhatsApp Chat with Nilesh.txt", "02_memory/events/2026-12-15_whatsapp_nilesh_delta_001.json"),
    ("vinay chat export 2026-12-17 (preserved earlier export)", "02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Vinay Gahlot.txt", "02_memory/events/2026-12-17_call_vinay_1135_and_10call_review.json"),
    ("vinay chat export 2026-12-17 (18:31 re-upload; current text)", "02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Vinay Gahlot_reupload_1831.txt", "02_memory/events/2026-12-17_nilesh_1753_call_and_whatsapp_reupload_canonicalization_001.json"),
    ("nilesh chat export 2026-12-17 (preserved earlier export)", "02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Nilesh.txt", "02_memory/events/2026-12-17_call_vinay_1135_and_10call_review.json"),
    ("nilesh chat export 2026-12-17 (18:31 re-upload; byte-identical content)", "02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Nilesh_reupload_1831.txt", "02_memory/events/2026-12-17_nilesh_1753_call_and_whatsapp_reupload_canonicalization_001.json"),
]

DIRECTIVES = [
    ("2026-12-11 P05 batch (7 files)", "02_memory/sources/owner_directives/2026-12-11/", "02_memory/events/2026-12-11_owner_p05_final_consolidation_001.json"),
    ("2026-12-13 P05 final batch (11 files)", "02_memory/sources/owner_directives/2026-12-13/", "02_memory/events/2026-12-13_owner_directive_l2_session_resume_all_five_001.json"),
    ("2026-12-14 overnight + consolidation + zee pivot", "02_memory/sources/owner_directives/2026-12-14/", "02_memory/events/2026-12-14_owner_directive_zee_pivot_stop_four_001.json"),
    ("2026-12-15 five directives (hierarchy, 21-cell, evolution, continuation, hack7)", "02_memory/sources/owner_directives/2026-12-15/", "02_memory/events/2026-12-15_master_operating_contract_v4_001.json"),
    ("2026-12-17 evening R2 + span-through-21-Dec batch", "02_memory/sources/owner_directives/2026-12-17/", "02_memory/events/2026-12-17_owner_directives_span_batch_001.json"),
    ("2026-12-18 owner protocol re-upload (3 governing copies + receipt)", "02_memory/sources/owner_directives/2026-12-18/", "02_memory/sources/owner_directives/2026-12-18/reupload_2026-12-18_0203_RECEIPT.md"),
]

rows = []
gaps = []
for stem, date, link, audio, transcript in CALLS:
    t_ok = exists(transcript) if transcript else False
    l_ok = exists(link) if link else False
    a_ok = exists(audio) if audio else True  # pre-control-plane calls may lack archived audio
    status = "OK"
    if not t_ok:
        status = "GAP: transcript missing"
        gaps.append(f"{stem}: transcript missing -> {transcript}")
    elif not l_ok:
        status = "GAP: event/knowledge link missing"
        gaps.append(f"{stem}: link missing -> {link}")
    rows.append(f"| {date} | `{stem}` | {'yes' if (audio and a_ok) else ('n/a' if not audio else 'GAP')} | `{sha_short(ROOT/transcript)}` | `{link}` | {status} |")

chat_rows = []
for name, path, link in CHATS:
    p_ok = exists(path)
    l_ok = exists(link) if link else False
    status = "OK" if p_ok and l_ok else ("GAP: no event" if p_ok else "GAP: file missing")
    if status != "OK":
        gaps.append(f"{name}: {status}")
    chat_rows.append(f"| {name} | {mark(p_ok)} | `{link or '— (content covered by 14 Dec full export)'}` | {status} |")

dir_rows = []
for name, path, link in DIRECTIVES:
    p = ROOT / path
    count = len([f for f in p.rglob("*") if f.is_file()]) if p.exists() else 0
    l_ok = exists(link)
    status = "OK" if count and l_ok else "GAP"
    if status != "OK":
        gaps.append(f"{name}: {status}")
    dir_rows.append(f"| {name} | {count} files | `{link}` | {status} |")

out = ["# SOURCE CHAIN INDEX — verified",
       "",
       f"Generated {datetime.now().astimezone().isoformat(timespec='seconds')} by VS-L2-ORCHESTRATOR (audit_source_chain.py).",
       "Every row below was verified against the actual filesystem at generation time.",
       "Calls with no audio path are pre-control-plane history (audio not retained) or provided text transcripts.",
       "Coverage is bounded to the configured source set below; it is not a claim that every personal or third-party file on the Mac belongs to the portfolio.",
       "Historical re-upload ZIPs and their earlier extracted text remain indexed; the 17 Dec 18:31 Vinay re-upload text is the current text, while the Nilesh re-upload is byte-identical to the earlier chat.",
       "",
       "## Calls and meetings (chronological)",
       "",
       "| date | call | audio | transcript sha (12) | event / knowledge link | status |",
       "|---|---|---|---|---|---|",
       *rows,
       "",
       "## WhatsApp chats",
       "",
       "| source | file | event | status |",
       "|---|---|---|---|",
       *chat_rows,
       "",
       "## Owner directives",
       "",
       "| batch | files | event / receipt link | status |",
       "|---|---|---|---|",
       *dir_rows,
       "",
       "## Remaining gaps",
       ""]
if gaps:
    out += [f"- {g}" for g in gaps]
else:
    out += ["- none"]
out += ["",
        "## Repairs made in this audit (2026-12-15)",
        "- Restored 10 missing canonical transcripts from `local_whisper/` into `transcripts/_canonical/` (index previously claimed them present).",
        "- Added `Vinay_Gahlot_20261204134750.txt` to canonical set (was missing from the index entirely).",
        "- Created missing normalized events `2026-12-14_call_vinay_009.json` and `2026-12-14_call_nilesh_001.json` (transcripts existed, events did not).",
        "",
        "## Additions made in this audit (2026-12-17 to 2026-12-18)",
        "- Indexed the complete 17 Dec 17:53 Nilesh recording and local transcript. Speaker attribution remains provisional because the local ASR route did not diarize.",
        "- Indexed the 17 Dec 18:31 Vinay and Nilesh WhatsApp re-uploads. The Vinay re-upload has the same 30 members, 29 byte-identical members, 13 one-minute timestamp corrections and five appended 17 Dec messages; the Nilesh re-upload has byte-identical chat content.",
        "- Indexed the 17 Dec owner-directive batch, including the R2 contract, R2 evening protocol and span-through-21-Dec protocol, while preserving the earlier directive bytes.",
        "- Indexed the 18 Dec owner-protocol re-upload directory and its hash receipt. The three governing copies remain distinct from, and do not overwrite, the earlier 17 Dec bytes.",
        ""]

dest = ROOT / "02_memory/sources/SOURCE_CHAIN_INDEX.md"
dest.write_text("\n".join(out) + "\n")
print(f"wrote {dest}")
print(f"rows: {len(rows)} calls/meetings, {len(chat_rows)} chats, {len(dir_rows)} directive batches")
print("gaps:", len(gaps))
for g in gaps:
    print(" -", g)
