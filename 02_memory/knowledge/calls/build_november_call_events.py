#!/usr/bin/env python3
"""Generate schema-valid call events for the eight November 2026 calls (gap G4).

These eight calls have audio, transcripts and structured `.checked.json` records, but no
individual event JSON in `02_memory/events/`. This script derives one event per call from the
already-verified `.checked.json` record, so no new analysis is invented: every item carries the
timestamp and quote that the checked record already QC'd.

Output conforms strictly to `03_call_ingestion/normalized_call_event.schema.json`
(additionalProperties:false, fixed type/project/routing enums) and is validated before writing.

Type mapping (the schema enum has no DIRECTIVE/COMMITMENT/CONCERN):
  vinay_asks              -> REQUEST
  vinay_concerns          -> FACT        ("Vinay raised a concern: ...")
  srujan_commitments      -> FACT        ("COMMITMENT (Srujan): ...")
  vinay_commitments       -> FACT        ("COMMITMENT (Vinay): ...")
  decisions               -> DECISION
  disagreements_or_friction -> FACT      (topic + both positions + resolution)
  relationship_signals    -> INFERENCE   ("what it means for us" is interpretive)
  how_vinay_wants_results -> FACT        (stated expectation, quote-grounded)
  actionable_findings     -> FACT        (finding + action + owner + check, quote-grounded)
  add_ons                 -> INFERENCE   (idea + analyst rationale)
  checks                  -> OPEN_QUESTION ("Verification required: ...")
  open_questions          -> OPEN_QUESTION
  notes                   -> AMBIGUITY   (ASR uncertainty recorded by the analyst)

Project code mapping: PF->portfolio, VV->vault_vision, RR->rag_rl, MD->medical_dataset.
Unknown/absent -> portfolio.
"""
import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
CALLS = CP / "02_memory/knowledge/calls"
EVENTS = CP / "02_memory/events"
SCHEMA = json.load(open(CP / "03_call_ingestion/normalized_call_event.schema.json"))
VALIDATOR = Draft202012Validator(SCHEMA)

PROJ = {"PF": "portfolio", "VV": "vault_vision", "RR": "rag_rl", "MD": "medical_dataset"}
AUDIO_DIR = CP / "_originals_received_2026-12-03/Vinay"
LW = CP / "02_memory/sources/transcripts/local_whisper"
CANON = CP / "02_memory/sources/transcripts/_canonical"

CALLS_SPEC = [
    ("call_2026-11-04_2107", "2026-11-04", "21:07", "Vinay Gahlot(00917976828201)_20261104210731.mp3",
     "Vinay_Gahlot_00917976828201__20261104210731"),
    ("call_2026-11-04_2208", "2026-11-04", "22:08", "Vinay Gahlot(00917976828201)_20261104220816.mp3",
     "Vinay_Gahlot_00917976828201__20261104220816"),
    ("call_2026-11-11_2306", "2026-11-11", "23:06", "Vinay Gahlot(07976828201)_20261111230655.mp3",
     "Vinay_Gahlot_07976828201__20261111230655"),
    ("call_2026-11-13_1615", "2026-11-13", "16:15", "Vinay Gahlot(07976828201)_20261113161500.mp3",
     "Vinay_Gahlot_07976828201__20261113161500"),
    ("call_2026-11-14_1847", "2026-11-14", "18:47", "Vinay Gahlot(07976828201)_20261114184726.mp3",
     "Vinay_Gahlot_07976828201__20261114184726"),
    ("call_2026-11-17_0726", "2026-11-17", "07:26", "17-11-2026 07.26.m4a", "17-11-2026_07.26"),
    ("call_2026-11-17_0743", "2026-11-17", "07:43", "17-11-2026 07.43.m4a", "17-11-2026_07.43"),
    ("call_2026-11-28_2305", "2026-11-28", "23:05", "Vinay Gahlot(00917976828201)_20261128230507.mp3",
     "Vinay_Gahlot_00917976828201__20261128230507"),
]


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def transcript_source(stem: str) -> str:
    for cand in (LW / f"{stem}.json", LW / f"{stem}.txt", CANON / f"{stem}.txt"):
        if cand.exists():
            return str(cand.relative_to(CP))
    return str((CANON / f"{stem}.txt").relative_to(CP))


def projects_of(rec: dict):
    code = rec.get("project")
    return [PROJ.get(str(code), "portfolio")]


def item(itype, statement, speaker, conf, src, ts, quote, projects, deadline=None, approval=False):
    return {
        "type": itype,
        "statement": statement,
        "speaker": speaker,
        "confidence": conf,
        "evidence": {
            "source": src,
            "pointer": f"ts {ts}" if ts else "record-level (no timestamp in checked record)",
            **({"short_quote": quote} if quote else {}),
        },
        "projects": projects,
        "deadline": deadline,
        "requires_user_approval": approval,
    }


def build(call_id, date, start, audio_name, stem):
    rec = json.load(open(CALLS / f"{call_id}.checked.json"))
    audio = AUDIO_DIR / audio_name
    src = transcript_source(stem)
    V, S = "Vinay Gahlot", "Srujan"
    items, unresolved = [], []

    for a in rec.get("vinay_asks", []):
        st = a["ask"]
        if a.get("how_he_wants_it"):
            st += f" — how he wants it: {a['how_he_wants_it']}"
        items.append(item("REQUEST", st, V, "medium", src, a.get("ts"), a.get("quote"), projects_of(a)))

    for c in rec.get("vinay_concerns", []):
        items.append(item("FACT", f"Vinay raised a concern: {c['concern']}", V, "medium",
                          src, c.get("ts"), c.get("quote"), projects_of(c)))

    for c in rec.get("srujan_commitments", []):
        st = f"COMMITMENT (Srujan): {c['commitment']}"
        items.append(item("FACT", st, S, "medium", src, c.get("ts"), c.get("quote"),
                          projects_of(c), deadline=c.get("due") or None))

    for c in rec.get("vinay_commitments", []):
        st = f"COMMITMENT (Vinay): {c['commitment']}"
        items.append(item("FACT", st, V, "medium", src, c.get("ts"), c.get("quote"),
                          projects_of(c), deadline=c.get("due") or None))

    for d in rec.get("decisions", []):
        st = d["decision"] + (f" (decided by {d['by']})" if d.get("by") else "")
        items.append(item("DECISION", st, V, "medium", src, d.get("ts"), d.get("quote"), projects_of(d)))

    for f in rec.get("disagreements_or_friction", []):
        st = (f"DISAGREEMENT on '{f.get('topic')}': Vinay — {f.get('vinay_position')}; "
              f"Srujan — {f.get('srujan_position')}. Resolution: {f.get('how_resolved')}")
        items.append(item("FACT", st, f"{V} / {S}", "medium", src, f.get("ts"), f.get("quote"), ["portfolio"]))

    for r in rec.get("relationship_signals", []):
        st = f"RELATIONSHIP SIGNAL ({r.get('signal')}): {r.get('what_it_means_for_us')}"
        items.append(item("INFERENCE", st, "analyst inference from call", "medium",
                          src, r.get("ts"), r.get("quote"), ["portfolio"]))

    for h in rec.get("how_vinay_wants_results", []):
        val = h.get("preference") or h.get("expectation")
        items.append(item("FACT", f"Vinay's stated expectation: {val}", V, "medium",
                          src, h.get("ts"), h.get("quote"), projects_of(h)))

    for a in rec.get("actionable_findings", []):
        st = (f"FINDING: {a.get('finding')} | ACTION: {a.get('action')} | "
              f"OWNER: {a.get('owner')} | CHECK: {a.get('check')}")
        items.append(item("FACT", st, "analyst extraction from call", "medium",
                          src, a.get("ts"), a.get("quote"), ["portfolio"]))

    for a in rec.get("add_ons", []):
        st = f"IDEA: {a.get('idea')} | RATIONALE: {a.get('why')}"
        items.append(item("INFERENCE", st, "analyst inference from call", "low",
                          src, a.get("ts"), a.get("quote"), ["portfolio"]))

    for c in rec.get("checks", []):
        items.append(item("OPEN_QUESTION", f"Verification required: {c.get('what_to_verify')}",
                          "unresolved", "medium", src, c.get("ts"), c.get("quote"), ["portfolio"]))

    for q in rec.get("open_questions", []):
        items.append(item("OPEN_QUESTION", q["question"], "unresolved", "medium",
                          src, q.get("ts"), q.get("quote"), ["portfolio"]))
        unresolved.append(q["question"])

    if rec.get("notes"):
        items.append(item("AMBIGUITY", f"ASR/analyst note: {rec['notes']}", "transcription/analyst note",
                          "medium", src, None, None, ["portfolio"]))

    items.append(item(
        "AMBIGUITY",
        "This transcript has no speaker diarization. Speaker labels in this event come from the "
        "call analysis record, not from acoustic separation, and are not proven attributions.",
        "transcription engine note", "high", src, None, None, ["portfolio"]))

    conflicts = []
    for c in rec.get("conflicts_and_reconciliation", []):
        conflicts.append(json.dumps(c, ensure_ascii=False) if not isinstance(c, str) else c)

    ev = {
        "event_id": f"{date}_call_vinay_{start.replace(':', '')}",
        "source": {
            "filename": audio_name,
            "sha256": sha(audio),
            "format": audio.suffix.lstrip(".").lower(),
            "immutable_copy": str(audio.relative_to(CP)),
        },
        "recording_date": f"{date}T{start}:00+05:30",
        "speakers": ["Vinay Gahlot", "Srujan (attribution from call analysis; no diarization)"],
        "items": items,
        "routing": {"rag_rl": "NO_CHANGE", "medical_dataset": "NO_CHANGE", "vault_vision": "NO_CHANGE"},
        "conflicts": conflicts,
        "unresolved_questions": unresolved,
    }
    errs = sorted(VALIDATOR.iter_errors(ev), key=lambda e: list(e.path))
    if errs:
        raise SystemExit(f"SCHEMA FAIL {call_id}: " + "; ".join(
            f"{list(e.path)[:3]} {e.message[:90]}" for e in errs[:5]))
    out = EVENTS / f"{ev['event_id']}.json"
    out.write_text(json.dumps(ev, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return out, len(items), rec.get("summary", "")[:90]


if __name__ == "__main__":
    print("building November call events (schema-validated)...\n")
    for spec in CALLS_SPEC:
        out, n, summ = build(*spec)
        print(f"  OK {out.name:<34} items={n:<3} {summ}")
    print("\ndone.")
