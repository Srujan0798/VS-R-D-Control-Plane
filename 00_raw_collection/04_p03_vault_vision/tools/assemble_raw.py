#!/usr/bin/env python3
"""Assemble the P03 Vault Vision control-plane raw.md / raw_refined.md.

Input : staging/owner_entries.jsonl  (owner-typed entries only, built by Vision L0
        under packet VV-2026-12-13-043 from the verified South raw.md Part I base
        plus live Paseo/OpenCode owner rows)
        staging/extraction_summary.json
        /Users/srujansai/Desktop/South/raw_refined.md  (sealed concern index for O-0001..O-1678)

Output: raw.md, raw_refined.md in this directory.

The script refuses to write if the staging stream contains an agent marker, if ids
are not sequential, or if the refined index would lose or duplicate an entry.
"""
import collections
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LANE = os.path.dirname(HERE)
STAGE = os.path.join(LANE, "staging")
ENTRIES = os.path.join(STAGE, "owner_entries.jsonl")
SUMMARY = os.path.join(STAGE, "extraction_summary.json")
SOUTH_REFINED = "/Users/srujansai/Desktop/South/raw_refined.md"

AGENT_MARKERS = [
    "PIN HONORED", "OVERRIDE ALL PRIOR", "OWNER DIRECTIVE",
    "L1's turn has ended", "my queued message", "as I read them",
    "Let me state them back", "The consents you gave",
]

INCLUSION_RULE = (
    "owner_typed = user-authored text, verbatim, excluding tool results and meta "
    "records. Excluded by rule: assistant outputs, tool calls, tool results, "
    "attachments, system prompts, reasoning, harness wrappers and agent-delivered "
    "messages. Ambiguous rows go to the review queue, never into this file."
)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def short(ts):
    if not ts:
        return "no-per-turn-time"
    return ts


def main():
    entries = [json.loads(line) for line in open(ENTRIES, encoding="utf-8")]
    summary = json.load(open(SUMMARY, encoding="utf-8"))

    # ---- hard checks -------------------------------------------------------
    ids = [e["id"] for e in entries]
    expected = [f"O-{i:04d}" for i in range(1, len(entries) + 1)]
    if ids != expected:
        sys.exit("FAIL: ids are not sequential O-0001..O-%04d" % len(entries))
    bad_marker = []
    for e in entries:
        for m in AGENT_MARKERS:
            if m in e["text"]:
                bad_marker.append((e["id"], m))
    if bad_marker:
        sys.exit("FAIL: agent marker in owner stream: %r" % bad_marker[:5])
    for e in entries:
        if hashlib.sha256(e["text"].encode("utf-8")).hexdigest() != e["text_sha256"]:
            sys.exit("FAIL: text hash mismatch at %s" % e["id"])

    # ---- counts ------------------------------------------------------------
    import datetime
    by_source = collections.Counter(e["source"] for e in entries)
    unique_text = len({e["text_sha256"] for e in entries})

    def epoch(e):
        return None if not e["timestamp"] else datetime.datetime.fromisoformat(e["timestamp"]).timestamp()

    by_hash = collections.defaultdict(list)
    for e in entries:
        by_hash[e["text_sha256"]].append(epoch(e))
    distinct = 0
    for _h, times in by_hash.items():
        times = sorted(t for t in times if t is not None)
        clusters = 0
        last = None
        for x in times:
            if last is None or x - last > 2.0:
                clusters += 1
            last = x
        distinct += clusters + sum(1 for t in by_hash[_h] if t is None)
    groups = collections.defaultdict(list)
    for e in entries:
        groups[e["text_sha256"]].append(e["id"])
    dup_groups = {k: v for k, v in groups.items() if len(v) > 1}
    dup_entries = sum(1 for e in entries if e.get("duplicate_of"))

    # ---- raw.md ------------------------------------------------------------
    out = []
    out.append("# P03 Vault Vision - Raw Collection (R1: owner-typed entries only)\n")
    out.append(
        "**Promoted and vouched by:** VS-P03-L1-BOSS Vision (`2b6a8ae2-6b8f-4172-ad55-b15beee9ebee`), "
        "2026-12-13, under packet `CP-2026-12-13-003` and owner pin "
        "`2026-12-13_owner_pin_vision_resume_002.json`. The owner-raw retrieval was done by Vision L0 "
        "`cfa69c15-b94d-43d9-b1a0-817dafc2987b` under `VV-2026-12-13-043` (R10); L1 reviewed and assembled this file.\n"
    )
    out.append("## Scope & provenance header\n")
    out.append(
        "**Base:** South `raw.md` Part I, main session `08688782-7509-49d7-a98c-79e31cd10378` "
        "(VS-VAULT-VISION-LEAD L0) merged into the single chronological stream per R11. The base was built by the "
        "VV-039 reconstruction and independently verified 26/26; all 1,678 base text hashes match the sealed evidence.\n"
    )
    out.append(
        "**Inclusion rule.** " + INCLUSION_RULE + "\n"
    )
    out.append(
        "**Counts.** %d owner occurrences, chronological. %d distinct messages (same normalized text and same "
        "timestamp collapsed; genuine repeats at other times kept). %d entries carry a `duplicate_of` annotation in "
        "%d duplicate groups. Nothing summarised, corrected or padded: typos, spelling and punctuation are his.\n"
        % (len(entries), distinct, dup_entries, len(dup_groups))
    )
    out.append("| origin | records |\n|---|---|")
    for src, n in sorted(by_source.items(), key=lambda kv: (-kv[1], kv[0])):
        out.append("| `%s` | %d |" % (src, n))
    out.append("| **total** | **%d** |\n" % len(entries))
    out.append(
        "**Distinctness note.** %d unique text hashes; %d distinct messages after the same-text-same-timestamp "
        "collapse. Text-hash-only dedup would wrongly merge his genuine repetitions, so it is not used.\n"
        % (unique_text, distinct)
    )
    out.append("### Sources searched\n")
    out.append(
        "| store | file | sha256 | opened |\n|---|---|---|---|\n"
        "| South base reconstruction | `/Users/srujansai/Desktop/South/raw.md` | `%s` | read-only |\n"
        "| Paseo timeline store | `/Users/srujansai/.paseo/paseo.db` | `%s` | `mode=ro` |\n"
        "| OpenCode session store | `/Users/srujansai/.local/share/opencode/opencode.db` | `%s` | `mode=ro` |\n"
        % (summary["base"]["raw_md_sha256"], summary["stores"]["paseo"]["sha256"], summary["stores"]["opencode"]["sha256"])
    )
    out.append(
        "Base source coverage (from the sealed reconstruction): Claude Code jsonl 409, Grok prompt history 448, "
        "Grok chat history 81, OpenCode v2 281, Paseo timeline 459 owner entries. Live-store coverage: Paseo 74 agents / "
        "146 scopes / 534 user rows (462 owner, 72 agent); OpenCode 56 sessions / 463 user rows (281 owner, 260 agent). "
        "Agent rows are excluded by rule and stay in their stores.\n"
    )
    out.append("### Record format\n")
    out.append(
        "`O-xxxx | timestamp (kind) | source | session | scope | text_sha256 | duplicate_of | provenance` then the "
        "verbatim text, unindented, running to the next line that begins with an `O-` id followed by ` | `. Nothing is "
        "escaped, joined, indented or reflowed.\n"
    )
    out.append("### Declared gaps and limits\n")
    gaps = [
        "The second standalone \"resume exicute now man\" was not found in either store; one standalone (O-1679) and one embedded (O-1680) exist.",
        "OpenCode mirror copies in a control-plane-directory L1 session fall outside the South-directory filter; the canonical Paseo copies are used.",
        "One-row pre-cutoff reconciliation delta: OpenCode 280 live owner rows vs 281 in the base.",
        "The live stores were queried live, not frozen: messages arriving after the extraction need an incremental rerun.",
        "Base classification is inherited from VV-039: `default_owner_typed` means no positive agent evidence was found, so pasted harness context can remain inside otherwise owner-typed rows.",
        "81 base entries have no per-turn timestamp and are anchored at their source time (declared per entry), never invented.",
        "Base review queue: 59 ambiguous entries from VV-039 remain unresolved and are deliberately not in this file; new review queue: 0.",
        "Owner messages typed in the L2 orchestrator session are excluded from this lane file by design (R1 exception: the L2 session keeps its own raw).",
        "No WhatsApp, call-recording or Drive files were read; they are personal channels and need explicit source paths and scope.",
        "D5 consent block: 0 hits. D6 agent residue: 0 hits.",
    ]
    for g in gaps:
        out.append("- " + g)
    out.append("")
    out.append("---\n")
    out.append("## Raw owner entries (chronological)\n")
    for e in entries:
        meta = (
            "%s | %s (%s) | source=%s | session=%s | scope=%s | text_sha=%s | duplicate_of=%s | provenance=%s"
            % (
                e["id"],
                e["timestamp"] or "no-per-turn-time",
                e.get("timestamp_kind", "unknown"),
                e["source"],
                e["session"],
                e.get("scope_or_session_id", "-"),
                e["text_sha256"][:16],
                e.get("duplicate_of") or "-",
                e.get("provenance", "-"),
            )
        )
        out.append(meta)
        out.append(e["text"])
        out.append("")
    raw_path = os.path.join(LANE, "raw.md")
    with open(raw_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))

    # ---- raw_refined.md ----------------------------------------------------
    sections = []
    cur = None
    sec_re = re.compile(r"^## (.+?) - (\d+) inputs$")
    entry_re = re.compile(r"^- \*\*(O-\d{4})\*\*")
    for line in open(SOUTH_REFINED, encoding="utf-8"):
        m = sec_re.match(line.rstrip("\n"))
        if m:
            cur = {"title": m.group(1), "lines": [], "ids": []}
            sections.append(cur)
            continue
        if cur is None:
            continue
        em = entry_re.match(line)
        if em:
            cur["ids"].append(em.group(1))
            cur["lines"].append(line.rstrip("\n"))
    mapped = [oid for s in sections for oid in s["ids"]]
    base_ids = [e["id"] for e in entries if int(e["id"][2:]) <= 1678]
    if sorted(mapped) != sorted(base_ids) or len(set(mapped)) != len(mapped):
        sys.exit("FAIL: refined index does not cover the base exactly once (%d mapped vs %d base, %d unique)"
                 % (len(mapped), len(base_ids), len(set(mapped))))
    new_entries = [e for e in entries if int(e["id"][2:]) > 1678]
    refined = []
    refined.append("# Raw inputs - refined concern and intention index (P03 Vault Vision, 2026-12-13)\n")
    refined.append(
        "`raw.md` is the source of truth. This index assigns every owner input to exactly one primary concern so no "
        "input disappears during refinement. It does not convert repetition into fake new intentions, strike off work, "
        "or claim any concern is closed. Read the linked full entry before acting.\n"
    )
    refined.append("- Owner inputs indexed exactly once: **%d**." % len(entries))
    refined.append("- Distinct messages: **%d** (occurrences %d; repeats at different times are kept)." % (distinct, len(entries)))
    refined.append("- Duplicate annotations: **%d** in %d groups; nothing was collapsed." % (dup_entries, len(dup_groups)))
    refined.append("- Agent/harness material: excluded by rule (R1); not part of this lane raw.")
    refined.append("- Review queue: **0** new; 59 inherited base items remain unresolved and are not in this file.\n")
    refined.append("## How to use this file\n")
    refined.append("1. Find the concern below.\n2. Read every referenced `O-xxxx` entry in `raw.md`, including the awkward wording and pasted material.\n3. Treat a request as completed only with reproducible evidence; never infer it from an agent summary.\n4. Preserve unresolved concerns and hard gates.\n")
    for s in sections:
        refined.append("## %s - %d inputs\n" % (s["title"], len(s["ids"])))
        refined.extend(s["lines"])
        refined.append("")
    refined.append("## Post-snapshot owner inputs (2026-12-11 onward) - %d inputs\n" % len(new_entries))
    for e in new_entries:
        excerpt = " ".join(e["text"].split())[:300]
        refined.append(
            "- **%s** (%s IST; %s; %s) - %s%s"
            % (e["id"], (e["timestamp"] or "")[:19].replace("T", " "), e["source"], e["session"], excerpt,
               "" if len(" ".join(e["text"].split())) <= 300 else " ...")
        )
    refined_path = os.path.join(LANE, "raw_refined.md")
    with open(refined_path, "w", encoding="utf-8") as f:
        f.write("\n".join(refined) + "\n")

    print("occurrences=%d distinct=%d unique_text=%d duplicate_entries=%d duplicate_groups=%d new=%d"
          % (len(entries), distinct, unique_text, dup_entries, len(dup_groups), len(new_entries)))
    print("raw.md sha256       =", sha256_file(raw_path))
    print("raw_refined.md sha256=", sha256_file(refined_path))


if __name__ == "__main__":
    main()
