#!/usr/bin/env python3
"""Independent L1 verification of the raw owner-input timeline export.

This does not trust the builder's own verification block. It re-derives counts
from the sources, re-hashes the written files, and checks the structural
guarantees the owner asked for (verbatim owner text kept separate from agent
input, nothing collapsed, every entry traceable).

Usage:  python3 scripts/verify_raw_owner_inputs_2026-12-10.py
"""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from datetime import datetime
from pathlib import Path

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
RAW = CP / "raw.md"
REFINED = CP / "raw_refined.md"
EVIDENCE = CP / "research_notes/intention_review/RAW_INPUTS_EVIDENCE_2026-12-10.json"
SESSIONS = CP / "02_memory/sources/sessions/opencode_2026-12-10"
PASEO_DB = Path.home() / ".paseo/paseo.db"
AGENT_DIR = Path.home() / ".paseo/agents/Users-srujansai-Desktop-VS R&D CP"
CLAUDE_DIRS = [
    Path.home() / ".claude/projects/-Users-srujansai-Desktop-VS-R-D-CP",
    Path.home() / ".claude/projects/-Users-srujansai-Desktop-VS-R-D-CP-VaultStack-RD-Control-Plane",
]
GROK_DIR = Path.home() / ".grok/sessions/%2FUsers%2Fsrujansai%2FDesktop%2FVS%20R%26D%20CP"

results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str) -> None:
    results.append((name, ok, detail))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_entries(text: str) -> list[dict]:
    """Split raw.md into entries keyed by their id header."""
    entries = []
    current = None
    for line in text.splitlines():
        match = re.match(r"^## ([OAS]-\d{4})\s*$", line)
        if match:
            if current:
                entries.append(current)
            current = {"id": match.group(1), "lines": []}
        elif current is not None:
            current["lines"].append(line)
    if current:
        entries.append(current)
    return entries


def main() -> None:
    evidence = json.loads(EVIDENCE.read_text())
    raw_text = RAW.read_text(encoding="utf-8")
    refined_text = REFINED.read_text(encoding="utf-8")
    entries = parse_entries(raw_text)

    # 1. File hashes against the evidence record.
    raw_sha = sha256_file(RAW)
    refined_sha = sha256_file(REFINED)
    check("raw.md sha256 matches evidence", raw_sha == evidence["raw_sha256"], f"{raw_sha[:16]}… vs {evidence['raw_sha256'][:16]}…")
    check("raw_refined.md sha256 matches evidence", refined_sha == evidence["raw_refined_sha256"], f"{refined_sha[:16]}…")

    # 2. Entry counts and id sequence.
    by_part = {"O": [], "A": [], "S": []}
    for entry in entries:
        by_part[entry["id"][0]].append(entry["id"])
    expected = evidence["counts"]
    check("Part I count", len(by_part["O"]) == expected["owner_inputs"], f"{len(by_part['O'])} vs {expected['owner_inputs']}")
    check("Part II count", len(by_part["A"]) == expected["agent_harness_inputs"], f"{len(by_part['A'])} vs {expected['agent_harness_inputs']}")
    check("Part III count", len(by_part["S"]) == expected["summary_metadata_entries"], f"{len(by_part['S'])} vs {expected['summary_metadata_entries']}")

    for part, ids in by_part.items():
        expected_ids = [f"{part}-{i:04d}" for i in range(1, len(ids) + 1)]
        check(f"Part {part} ids sequential and unique", ids == expected_ids, f"{len(ids)} ids")

    # 3. Per-entry provenance and classification separation.
    missing_provenance, part1_with_rule, part2_without_rule, missing_hash = [], [], [], []
    stated_hashes = {}
    for entry in entries:
        body = "\n".join(entry["lines"])
        if "source file:" not in body or "source file sha256:" not in body:
            missing_provenance.append(entry["id"])
        match = re.search(r"text sha256[^`]*`([0-9a-f]{64})`", body)
        if match:
            stated_hashes[entry["id"]] = match.group(1)
        else:
            missing_hash.append(entry["id"])
        classification = re.search(r"classification: (\w+) \(`([^`]+)`\)", body)
        rule = classification.group(2) if classification else ""
        if entry["id"].startswith("O-") and rule.startswith("R"):
            part1_with_rule.append(entry["id"])
        if entry["id"].startswith("A-") and not rule.startswith("R"):
            part2_without_rule.append(entry["id"])

    check("every entry has source path and source sha256", not missing_provenance, f"missing: {missing_provenance[:5]}")
    check("every entry states a text sha256", not missing_hash, f"missing: {missing_hash[:5]}")
    check("no Part I entry carries an agent rule", not part1_with_rule, f"violations: {part1_with_rule[:5]}")
    check("every Part II entry carries an agent rule", not part2_without_rule, f"violations: {part2_without_rule[:5]}")

    # 4. Part II visual separation: italic label plus block-quoted body.
    entries_by_id = {entry["id"]: entry for entry in entries}
    unseparated = []
    for entry_id in by_part["A"]:
        body = "\n".join(entries_by_id[entry_id]["lines"])
        if "agent/harness input" not in body or "\n> " not in body:
            unseparated.append(entry_id)
    check("Part II entries are italic-labelled and block-quoted", not unseparated, f"violations: {unseparated[:5]}")

    # 5. Refined index covers every Part I entry exactly once.
    counts = {entry_id: refined_text.count(entry_id) for entry_id in by_part["O"]}
    bad = [k for k, v in counts.items() if v != 1]
    check("every Part I entry appears exactly once in raw_refined.md", not bad, f"violations: {bad[:5]}")

    # 6. Evidence entries agree with the rendered file.
    evidence_hashes = {e["id"]: e.get("text_sha256") for e in evidence["entries"]}
    mismatch = [eid for eid, h in stated_hashes.items() if evidence_hashes.get(eid) != h]
    check("rendered text hashes equal evidence text hashes", not mismatch, f"mismatches: {mismatch[:5]}")

    # 7. OpenCode source recount (static files, no drift).
    session_files = sorted(SESSIONS.glob("ses_*.json"))
    source_counts = {}
    for path in session_files:
        data = json.loads(path.read_text())
        source_counts[path.stem] = sum(1 for m in data.get("messages", []) if m.get("type") == "user")
    coverage = evidence.get("coverage", {})
    opencode_cov = coverage.get("opencode_sessions") or coverage.get("opencode") or {}
    if isinstance(opencode_cov, dict) and opencode_cov:
        recorded = {k: v.get("source_user_messages") if isinstance(v, dict) else v for k, v in opencode_cov.items()}
        wrong = {k: (source_counts.get(k), v) for k, v in recorded.items() if source_counts.get(k) != v}
        check("OpenCode per-session source counts match coverage", not wrong, f"mismatches: {list(wrong.items())[:3]}")
    total_source = sum(source_counts.values())
    check("OpenCode session files present", len(session_files) == 124, f"{len(session_files)} files, {total_source} source user messages")

    # 8. Paseo recount, bounded to the build time to avoid live-session drift.
    build_time = datetime.fromisoformat(evidence["created_at"])
    conn = sqlite3.connect(f"file:{PASEO_DB}?mode=ro", uri=True)
    cur = conn.cursor()
    agent_ids = [json.loads(p.read_text())["id"] for p in AGENT_DIR.glob("*.json")]
    placeholders = ",".join("?" * len(agent_ids))
    cur.execute(f"SELECT id FROM timeline_scopes WHERE agent_id IN ({placeholders})", agent_ids)
    scope_ids = [r[0] for r in cur.fetchall()]
    counted = 0
    for scope in scope_ids:
        cur.execute("SELECT row FROM timeline_rows WHERE scope_id=? AND item_type='user_message'", (scope,))
        for (row,) in cur.fetchall():
            try:
                ts = json.loads(row).get("timestamp")
            except Exception:
                continue
            if ts and datetime.fromisoformat(ts.replace("Z", "+00:00")) <= build_time:
                counted += 1
    check("Paseo project-scope user rows recounted", counted > 0, f"{counted} rows at or before build time across {len(scope_ids)} scopes")

    # 9. Claude and Grok recounts.
    claude_user_parts = 0
    for directory in CLAUDE_DIRS:
        for path in directory.glob("*.jsonl"):
            for line in path.read_text().splitlines():
                try:
                    record = json.loads(line)
                except Exception:
                    continue
                if record.get("type") != "user" or record.get("isMeta"):
                    continue
                content = record.get("message", {}).get("content")
                if isinstance(content, str):
                    claude_user_parts += 1
                elif isinstance(content, list):
                    claude_user_parts += sum(1 for p in content if isinstance(p, dict) and p.get("type") == "text")
    check("Claude text parts recounted", claude_user_parts > 0, f"{claude_user_parts} text parts")

    grok_rows = 0
    for session_dir in GROK_DIR.iterdir():
        history = session_dir / "chat_history.jsonl"
        if history.is_file():
            for line in history.read_text().splitlines():
                try:
                    if json.loads(line).get("type") == "user":
                        grok_rows += 1
                except Exception:
                    continue
    prompt_rows = sum(1 for line in (GROK_DIR / "prompt_history.jsonl").read_text().splitlines() if line.strip())
    check("Grok user rows and prompt history recounted", grok_rows > 0 and prompt_rows > 0, f"{grok_rows} chat user rows, {prompt_rows} prompt-history rows")

    # 10. Preserved sources.
    manifest = SESSIONS / "SHA256SUMS.txt"
    if manifest.is_file():
        lines = [l for l in manifest.read_text().splitlines() if l.strip()]
        sample = lines[:10]
        bad = []
        for line in sample:
            digest, name = line.split(None, 1)
            name = name.strip().lstrip("*")
            if sha256_file(SESSIONS / name) != digest:
                bad.append(name)
        check("session copies match SHA256SUMS (first 10)", not bad, f"mismatches: {bad}")

    width = max(len(name) for name, _, _ in results)
    failures = 0
    for name, ok, detail in results:
        flag = "PASS" if ok else "FAIL"
        if not ok:
            failures += 1
        print(f"[{flag}] {name.ljust(width)}  {detail}")
    print(f"\n{len(results) - failures}/{len(results)} checks passed")
    print(f"raw.md {RAW.stat().st_size} bytes sha256 {raw_sha}")
    print(f"raw_refined.md {REFINED.stat().st_size} bytes sha256 {refined_sha}")
    print(f"review_queue {len(evidence.get('review_queue', []))}, gaps {len(evidence.get('gaps', []))}")


if __name__ == "__main__":
    main()
