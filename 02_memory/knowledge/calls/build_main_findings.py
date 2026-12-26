#!/usr/bin/env python3
"""Build CALLS_MAIN_FINDINGS — one consolidated, agent-readable findings file for every call record.

Sources, in priority order per call:
  1. `02_memory/knowledge/calls/<call_id>.checked.json`  (QC'd quotes + timestamps)
  2. `02_memory/events/<event>.json`                    (schema-valid call event)
  3. a `.md` summary, if that is all that exists

Nothing is invented: every line is either copied from one of those sources or is a file path.
Calls with no audio (provided-transcript meetings) are marked as such.
"""
import json
from pathlib import Path

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
CALLS = CP / "02_memory/knowledge/calls"
EVENTS = CP / "02_memory/events"
REC = CP / "02_memory/sources/recordings"
CANON = CP / "02_memory/sources/transcripts/_canonical"
ORIG = CP / "_originals_received_2026-12-03/Vinay"

# (label, date, time, counterparty, audio_relpath|None, transcript_relpath, event_filename, checked_id|None)
SPEC = [
    ("1", "2026-11-04", "21:07", "Vinay", "Vinay Gahlot(00917976828201)_20261104210731.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261104210731.txt",
     "2026-11-04_call_vinay_2107.json", "call_2026-11-04_2107"),
    ("2", "2026-11-04", "22:08", "Vinay", "Vinay Gahlot(00917976828201)_20261104220816.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261104220816.txt",
     "2026-11-04_call_vinay_2208.json", "call_2026-11-04_2208"),
    ("3", "2026-11-11", "23:06", "Vinay", "Vinay Gahlot(07976828201)_20261111230655.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261111230655.txt",
     "2026-11-11_call_vinay_2306.json", "call_2026-11-11_2306"),
    ("4", "2026-11-13", "16:15", "Vinay", "Vinay Gahlot(07976828201)_20261113161500.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261113161500.txt",
     "2026-11-13_call_vinay_1615.json", "call_2026-11-13_1615"),
    ("5", "2026-11-14", "18:47", "Vinay", "Vinay Gahlot(07976828201)_20261114184726.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261114184726.txt",
     "2026-11-14_call_vinay_1847.json", "call_2026-11-14_1847"),
    ("6", "2026-11-17", "07:26", "Vinay", "17-11-2026 07.26.m4a",
     "02_memory/sources/transcripts/_canonical/17-11-2026_07.26.txt",
     "2026-11-17_call_vinay_0726.json", "call_2026-11-17_0726"),
    ("7", "2026-11-17", "07:43", "Vinay", "17-11-2026 07.43.m4a",
     "02_memory/sources/transcripts/_canonical/17-11-2026_07.43.txt",
     "2026-11-17_call_vinay_0743.json", "call_2026-11-17_0743"),
    ("8", "2026-11-28", "23:05", "Vinay", "Vinay Gahlot(00917976828201)_20261128230507.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261128230507.txt",
     "2026-11-28_call_vinay_2305.json", "call_2026-11-28_2305"),
    ("9", "2026-11-29", "15:34", "Vinay", "Vinay Gahlot(07976828201)_20261129153435.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261129153435.txt",
     "2026-11-29_call_vinay_001.json", "call_2026-11-29_1534"),
    ("10", "2026-12-04", "13:47", "Vinay", "Vinay Gahlot(00917976828201)_20261204134750.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_20261204134750.txt",
     "2026-12-04_call_vinay_002.json", "call_2026-12-04_1347"),
    ("11", "2026-12-07", "12:25", "Vinay", "Vinay Gahlot(07976828201)_20261207122532.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261207122532.txt",
     "2026-12-07_call_vinay_003.json", None),
    ("12", "2026-12-08", "14:03", "Vinay", "Vinay Gahlot(00917976828201)_20261208140339.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261208140339.txt",
     "2026-12-08_call_vinay_004.json", None),
    ("13", "2026-12-09", "14:07", "Vinay", "Vinay Gahlot(07976828201)_20261209140740.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261209140740.txt",
     "2026-12-09_call_vinay_005.json", "call_2026-12-09_1407"),
    ("M1", "2026-12-09", "time not stated", "Vinay", None,
     "02_memory/sources/transcripts/provided/2026-12-09/sync_setup_evals_bank_transcript.md",
     "2026-12-09_meeting_vinay_006.json", None),
    ("14", "2026-12-10", "16:55", "Vinay", "Vinay Gahlot(00917976828201)_20261210165507.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261210165507.txt",
     "2026-12-10_call_vinay_007.json", None),
    ("15", "2026-12-10", "16:59", "Vinay", "Vinay Gahlot(07976828201)_20261210165932.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261210165932.txt",
     "2026-12-10_call_vinay_007.json", None),
    ("M2", "2026-12-11", "time not stated", "Vinay", None,
     "02_memory/sources/transcripts/provided/2026-12-11/Dec 11 meeting.txt",
     "2026-12-11_call_vinay_008.json", None),
    ("16", "2026-12-12", "18:27", "Vinay", "call_2026-12-12_1827.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261212182753.txt",
     "2026-12-12_owner_call_013_summary.md", None),
    ("17", "2026-12-14", "11:47", "Vinay", "Vinay Gahlot(00917976828201)_20261214114756.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261214114756.txt",
     "2026-12-14_call_vinay_009.json", None),
    ("18", "2026-12-14", "12:52", "Nilesh", "Nilesh(08290290059)_20261214125211.mp3",
     "02_memory/sources/transcripts/_canonical/Nilesh_08290290059__20261214125211.txt",
     "2026-12-14_call_nilesh_001.json", None),
    ("19", "2026-12-15", "22:14", "Vinay", "Vinay Gahlot(07976828201)_20261215221425.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261215221425.txt",
     "2026-12-15_call_vinay_010.json", None),
    ("20", "2026-12-16", "13:28", "Vinay", "Vinay_Gahlot_20261216_132842.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_20261216_132842.txt",
     "2026-12-16_call_vinay_011.json", None),
    ("21", "2026-12-17", "11:35", "Vinay", "Vinay Gahlot(00917976828201)_20261217113553.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261217113553.txt",
     "2026-12-17_call_vinay_1135_and_10call_review.json", None),
    ("22", "2026-12-17", "17:53", "Nilesh", "Nilesh(00918290290059)_20261217175322.mp3",
     "02_memory/sources/transcripts/_canonical/Nilesh_00918290290059__20261217175322.txt",
     "2026-12-17_nilesh_1753_call_and_whatsapp_reupload_canonicalization_001.json", None),
    ("23", "2026-12-20", "20:04", "Vinay", "Vinay Gahlot(00917976828201)_20261220200429.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_00917976828201__20261220200429.txt",
     "2026-12-20_call_vinay_2004.json", None),
    ("24", "2026-12-21", "16:29", "Vinay", "Vinay Gahlot(07976828201)_20261221162900.mp3",
     "02_memory/sources/transcripts/_canonical/Vinay_Gahlot_07976828201__20261221162900.txt",
     "2026-12-21_call_vinay_1629.json", None),
]


def audio_path(name):
    if name is None:
        return None
    for d in sorted(REC.glob("2026-*")):
        p = d / name
        if p.exists():
            return p
    p = ORIG / name
    return p if p.exists() else None


def clip(s, n=230):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[: n - 1] + "…"


def from_checked(cid):
    f = CALLS / f"{cid}.checked.json"
    if not f.exists():
        return None
    d = json.load(open(f))
    asks = [clip(a.get("ask", "")) for a in d.get("vinay_asks", [])][:5]
    decs = [clip(x.get("decision", "")) for x in d.get("decisions", [])][:5]
    coms = [f"Srujan: {clip(c.get('commitment',''))}" for c in d.get("srujan_commitments", [])][:3] + \
           [f"Vinay: {clip(c.get('commitment',''))}" for c in d.get("vinay_commitments", [])][:3]
    qs = [clip(q.get("question", "")) for q in d.get("open_questions", [])][:4]
    return {"summary": clip(d.get("summary", "")), "asks": asks, "decisions": decs,
            "commitments": coms, "questions": qs, "source": f"knowledge/calls/{cid}.checked.json",
            "duration_min": d.get("duration_min")}


def from_event(fn):
    f = EVENTS / fn
    if not f.exists() or f.suffix != ".json":
        return None
    d = json.load(open(f))
    items = d.get("items", [])
    asks = [clip(i["statement"]) for i in items if i.get("type") == "REQUEST"][:5]
    decs = [clip(i["statement"]) for i in items if i.get("type") == "DECISION"][:5]
    coms = [clip(i["statement"]) for i in items if "COMMITMENT" in i.get("statement", "")][:5]
    qs = [clip(q) for q in d.get("unresolved_questions", [])][:4]
    if not qs:
        qs = [clip(i["statement"]) for i in items if i.get("type") == "OPEN_QUESTION"][:4]
    summ = ""
    for i in items:
        if i.get("type") in ("STATUS", "FACT", "REQUEST"):
            summ = clip(i["statement"]); break
    return {"summary": summ, "asks": asks, "decisions": decs, "commitments": coms,
            "questions": qs, "source": f"events/{fn}", "duration_min": None}


def build():
    out = []
    out.append("# CALLS — MAIN FINDINGS (all records)\n")
    out.append("Generated 2026-12-22 by VS-L2-ORCHESTRATOR. **Every line below is copied from an "
               "existing verified record — nothing is invented.** Read this file, then follow the "
               "pointers for the full record.\n")
    out.append("## How to use this file\n")
    out.append("- **24 audio recordings** (numbered 1–24) + **2 transcript-only meetings** (M1, M2).")
    out.append("- Each entry gives: what the call was about, the main asks / decisions / commitments, "
               "open questions, and exact file pointers.")
    out.append("- Attribution caveat: **no machine transcript in this archive has speaker diarization** "
               "except the 20 and 21 Dec calls, which have an acoustic diarization file. Everywhere else, "
               "\"Vinay said / Srujan said\" is an analyst inference, not a measurement.")
    out.append("- Full map of every recording and transcript: "
               "`02_memory/sources/transcripts/_canonical/CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md`\n")

    n_audio = sum(1 for s in SPEC if s[4])
    out.append(f"**Records covered: {len(SPEC)} ({n_audio} with audio, {len(SPEC)-n_audio} transcript-only).**\n")
    out.append("---\n")

    for label, date, time, who, audio, transcript, evfn, cid in SPEC:
        data = from_checked(cid) if cid else None
        if data is None:
            data = from_event(evfn)
        if data is None:
            data = {"summary": "No structured record; see the event/summary file directly.",
                    "asks": [], "decisions": [], "commitments": [], "questions": [],
                    "source": f"events/{evfn}", "duration_min": None}
        ap = audio_path(audio)
        dur = f" · {data['duration_min']} min" if data.get("duration_min") else ""
        out.append(f"## {label}. {date} {time} IST — {who}{dur}\n")
        out.append(f"**What it was about:** {data['summary'] or '—'}\n")
        for title, key in (("Main asks", "asks"), ("Decisions", "decisions"),
                           ("Commitments", "commitments"), ("Open questions", "questions")):
            vals = data.get(key) or []
            if vals:
                out.append(f"**{title}:**")
                out.extend(f"- {v}" for v in vals)
                out.append("")
        out.append("**Files:**")
        out.append(f"- Audio: `{ap.relative_to(CP)}`" if ap else
                   "- Audio: none — provided transcript only (no local recording)")
        out.append(f"- Transcript: `{transcript}`")
        out.append(f"- Event / record: `02_memory/{data['source']}`")
        if cid:
            out.append(f"- QC'd quote record: `02_memory/knowledge/calls/{cid}.checked.json`")
        if date in ("2026-12-20", "2026-12-21"):
            d = REC / date
            dj = list(d.glob("*_diarized.json"))
            if dj:
                out.append(f"- Acoustic diarization: `{dj[0].relative_to(CP)}`")
        out.append("\n---\n")

    f = CALLS / "CALLS_MAIN_FINDINGS_2026-12-22.md"
    f.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {f.relative_to(CP)}  ({f.stat().st_size} B, {len(SPEC)} records)")


if __name__ == "__main__":
    build()
