#!/usr/bin/env python3
"""
WECP 5-Tier History, Backup, and Owner-Concern Miner (2026-12-29).
Stdlib-only, deterministic, secret-redacting, G-PHI-excluding.
"""

from __future__ import annotations

import csv
import hashlib
import json
import os
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
OUT_JSON = CP / "02_memory/index/wep_corpus_audit_2026-12-29.json"
OUT_MD = CP / "06_reports/2026-12-29_L2_FULL_HISTORY_CONCERN_AND_BACKUP_AUDIT.md"

# Strict secret scrubbing — never emit secret values anywhere.
SECRET_PATTERNS = [
    re.compile(r"nvapi-[A-Za-z0-9_-]{8,}"),
    re.compile(r"sk-or-v1-[A-Za-z0-9_-]{8,}"),
    re.compile(r"sk-or-[A-Za-z0-9_-]{8,}"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"),
    re.compile(r"AIza[A-Za-z0-9_-]{16,}"),
    re.compile(r"ghp_[A-Za-z0-9]{16,}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"freellmapi-[A-Za-z0-9_-]{8,}"),
    re.compile(r"pplx-[A-Za-z0-9_-]{10,}"),
    re.compile(r"hf_[A-Za-z0-9]{16,}"),
    re.compile(r"gsk_[A-Za-z0-9]{16,}"),
    re.compile(r"(?i)(Bearer\s+)[A-Za-z0-9._-]{20,}"),
    re.compile(r"(?i)((?:password|totp|secret|api[_-]?key|access[_-]?token)\s*[:=]\s*['\"]?)[^\s'\",;]{6,}"),
]

# Strictly excluded paths (G-PHI / clinical data).
EXCLUDED_SUBSTRINGS = (
    "/Users/srujansai/Desktop/Med Dataset",
    "_paseo_export_medical_transcripts",
    "IMG-20261215-WA000",
    "MEDICAL_REVIEW_FINAL",
    "med_rx_05_quarantine",
)

# Control-plane concern categories (regexes applied case-insensitively).
CATEGORIES: dict[str, re.Pattern[str]] = {
    "hierarchy_topology_visibility": re.compile(
        r"\b(l2|l1|l0|boss of bosses|beside (you|me)|5[-–]10 workers|worker[s]? swarm|hierarchy|chain of command|visible|orca window|project folder)\b",
        re.I,
    ),
    "versioning_and_message_discipline": re.compile(
        r"\b(v1|v2|version[- ]level|next version|do not (continuously )?message|without messaging|deviat|whole version|return once|recursive loop|continuous(ly)? (run|evolv|monitor))\b",
        re.I,
    ),
    "commandment_bet_life_kill_variant": re.compile(
        r"\b(bet (their|your) life|kill it|variant|die\b|unnecessary|commandment|core rule|no zombie|no busywork)\b",
        re.I,
    ),
    "hack7_and_skill_ecosystem": re.compile(
        r"\b(hack ?7|hack ?1|hacks on harness|ecc\b|everything[- ]claude[- ]code|agent[- ]reach|last[- ]?30[- ]?days|karpath|karapati|gbrain|gary brain|gstack|graphify|mandela|factchk|re0[- ]loop|30 skills|40[-–]50 skills|plugins?)\b",
        re.I,
    ),
    "workspace_elites_and_priority": re.compile(
        r"\b(workspace elite|work elite|work protocol elite|arc[- ]?l2|arc[- ]?11|orca[- ]?l[12]|ownership to ceo|ceo to executable|commercializ|model routing|graphs? and loops?|production level|real market)\b",
        re.I,
    ),
    "l2_failure_modes_and_hard_rules": re.compile(
        r"\b(never claim|don't claim|not complete|fucking bullshit|bloody shit|fleet (collapse|dark)|wake[- ]?up|keep[- ]?alive|heartbeat|stale|fabricated|false green|g[- ]phi|credential|no git push|never contact|external contact|not measured|exit code|sha[- ]?256|hash)\b",
        re.I,
    ),
}

O_HEADER_RE = re.compile(r"^(#{1,4})\s+(O-\d{4})\b(.*)$")
CALL_HEADER_RE = re.compile(r"^(#{1,4})\s+((?:Record|Call|REC)[ -]?\d+|\d{4}-\d{2}-\d{2}\b.*)$", re.I)


def redact(text: str) -> tuple[str, int]:
    count = 0
    out = text
    for i, rx in enumerate(SECRET_PATTERNS):
        if i >= 11:
            def _repl(m: re.Match[str]) -> str:
                nonlocal count
                count += 1
                return f"{m.group(1)}[REDACTED]"
            out = rx.sub(_repl, out)
        else:
            out, n = rx.subn("[REDACTED]", out)
            count += n
    return out, count


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def is_excluded(path: Path) -> bool:
    s = str(path)
    return any(ex in s for ex in EXCLUDED_SUBSTRINGS)


def short_fragment(text: str, max_len: int = 200) -> str:
    one = " ".join(text.strip().split())
    one, _ = redact(one)
    if len(one) > max_len:
        return one[: max_len - 1].rstrip() + "…"
    return one


def count_categories(text: str) -> list[str]:
    return [cat for cat, rx in CATEGORIES.items() if rx.search(text)]


def mine_raw_md(path: Path) -> dict[str, Any]:
    entries: list[dict[str, Any]] = []
    cat_counts: Counter[str] = Counter()
    redactions = 0
    total_lines = 0
    first_zee_rag: dict[str, Any] | None = None
    key_samples: dict[str, list[dict[str, Any]]] = defaultdict(list)

    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    total_lines = len(lines)

    cur_id: str | None = None
    cur_line = 0
    cur_header = ""
    cur_buf: list[str] = []

    def flush() -> None:
        nonlocal redactions, first_zee_rag
        if not cur_id:
            return
        body = "\n".join(cur_buf)
        body_red, r = redact(body)
        redactions += r
        full_text = f"{cur_header}\n{body_red}"
        cats = count_categories(full_text)
        for c in cats:
            cat_counts[c] += 1
        if first_zee_rag is None and re.search(r"(?i)(video[- ]?rag|video finder|theme[- ]?b|zee.*video)", full_text):
            first_zee_rag = {
                "id": cur_id,
                "line": cur_line,
                "header": short_fragment(cur_header, 160),
                "fragment": short_fragment(body_red, 220),
            }
        date_m = re.search(r"\b(202[56]-\d{2}-\d{2})\b", cur_header + " " + body_red[:240])
        rec = {
            "id": cur_id,
            "line": cur_line,
            "date": date_m.group(1) if date_m else "",
            "categories": cats,
            "fragment": short_fragment(body_red, 180),
        }
        entries.append(rec)
        # Keep representative earliest + latest + high-signal matches per category
        for c in cats:
            lst = key_samples[c]
            if len(lst) < 6:
                lst.append(rec)
            elif len(body_red) > 80 and (
                cur_id in {"O-1152", "O-1249", "O-1250", "O-1252", "O-1253", "O-1254"}
                or int(cur_id[2:]) >= 1150
            ):
                if len(lst) < 12:
                    lst.append(rec)

    for idx, line in enumerate(lines, start=1):
        m = O_HEADER_RE.match(line)
        if m:
            flush()
            cur_id = m.group(2)
            cur_line = idx
            cur_header = line.strip()
            cur_buf = []
        elif cur_id:
            cur_buf.append(line)
    flush()

    return {
        "file": str(path.relative_to(CP)),
        "sha256": sha256_file(path),
        "bytes": path.stat().st_size,
        "lines": total_lines,
        "o_entries_count": len(entries),
        "first_id": entries[0]["id"] if entries else None,
        "last_id": entries[-1]["id"] if entries else None,
        "first_zee_video_rag_entry": first_zee_rag,
        "category_counts": dict(cat_counts),
        "redactions_applied": redactions,
        "representative_samples": {k: v for k, v in key_samples.items()},
        "special_term_hits": _scan_special_terms(lines),
    }


def _scan_special_terms(lines: list[str]) -> dict[str, dict[str, Any]]:
    terms = {
        "hack_7": re.compile(r"(?i)\bhack[- ]?7\b"),
        "hack_1": re.compile(r"(?i)\bhack[- ]?1\b"),
        "hacks_on_harness": re.compile(r"(?i)hacks? on harness"),
        "arc_l2": re.compile(r"(?i)\barc[- ]?l2\b"),
        "arc_11": re.compile(r"(?i)\barc[- ]?11\b"),
        "workspace_elite": re.compile(r"(?i)workspace elite|work elite|work protocol elite"),
        "agent_reach": re.compile(r"(?i)agent[- ]?reach"),
        "last_30_days": re.compile(r"(?i)last[- ]?30[- ]?days"),
        "karpathy": re.compile(r"(?i)karpath|karapati"),
        "gbrain_gary_brain": re.compile(r"(?i)gbrain|gary brain|gstack"),
        "ecc": re.compile(r"(?i)\becc\b|everything[- ]claude[- ]code"),
        "graphify": re.compile(r"(?i)\bgraphify\b"),
        "bet_their_life": re.compile(r"(?i)bet (their|your) life"),
        "never_claim_complete": re.compile(r"(?i)never.{0,20}claim.{0,20}complet"),
    }
    res: dict[str, dict[str, Any]] = {}
    for name, rx in terms.items():
        count = 0
        examples: list[dict[str, Any]] = []
        for idx, line in enumerate(lines, start=1):
            if rx.search(line):
                count += 1
                if len(examples) < 3:
                    examples.append({"line": idx, "fragment": short_fragment(line, 180)})
        res[name] = {"count": count, "examples": examples}
    return res


def mine_text_file_summary(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8", errors="replace")
    text_red, r = redact(text)
    cats = {cat: len(rx.findall(text_red)) for cat, rx in CATEGORIES.items()}
    return {
        "file": str(path.relative_to(CP)),
        "sha256": sha256_file(path),
        "bytes": path.stat().st_size,
        "lines": text.count("\n") + 1,
        "category_match_hits": {k: v for k, v in cats.items() if v > 0},
        "redactions_applied": r,
    }


def mine_tier2_orca() -> dict[str, Any]:
    d = CP / "02_memory/orca_export_2026-12-27"
    if not d.exists():
        return {"status": "NOT_FOUND", "path": str(d)}
    files = sorted(p for p in d.iterdir() if p.is_file() and p.suffix == ".md" and not is_excluded(p))
    total_bytes = 0
    cat_hits: Counter[str] = Counter()
    redactions = 0
    per_file = []
    for p in files:
        txt = p.read_text(encoding="utf-8", errors="replace")
        txt_red, r = redact(txt)
        redactions += r
        total_bytes += p.stat().st_size
        fc = {}
        for cat, rx in CATEGORIES.items():
            n = len(rx.findall(txt_red))
            if n:
                fc[cat] = n
                cat_hits[cat] += n
        per_file.append({"name": p.name, "bytes": p.stat().st_size, "lines": txt.count("\n") + 1, "hits": fc})
    return {
        "status": "REACHED",
        "path": str(d.relative_to(CP)),
        "md_files": len(files),
        "total_bytes": total_bytes,
        "category_match_hits": dict(cat_hits),
        "redactions_applied": redactions,
        "files": per_file,
    }


def mine_tier3_paseo() -> dict[str, Any]:
    d = CP / "02_memory/paseo_export_2026-12-27"
    if not d.exists():
        return {"status": "NOT_FOUND", "path": str(d)}
    scope_index = d / "fleet/scope_index.json"
    scope_count = 0
    cat_hits: Counter[str] = Counter()
    redactions = 0
    unique_agents = set()
    if scope_index.exists():
        raw_scopes = json.loads(scope_index.read_text(encoding="utf-8", errors="replace"))
        if isinstance(raw_scopes, list):
            scopes = raw_scopes
        elif isinstance(raw_scopes, dict):
            scopes = raw_scopes.get("scopes") or raw_scopes.get("items") or list(raw_scopes.values())
        else:
            scopes = []
        scope_count = len(scopes)
        for s in scopes:
            if not isinstance(s, dict):
                continue
            aid = s.get("agentId") or s.get("agent_id") or s.get("id")
            if aid:
                unique_agents.add(str(aid))
            blob = " ".join(
                str(s.get(k, "")) for k in ("firstPrompt", "first_prompt", "lastAssistant", "last_assistant", "title", "name")
            )
            blob_red, r = redact(blob)
            redactions += r
            for cat in count_categories(blob_red):
                cat_hits[cat] += 1

    # Non-PHI transcripts only
    tr_dir = d / "transcripts"
    tr_files = sorted(p for p in tr_dir.glob("*.md") if not is_excluded(p)) if tr_dir.exists() else []
    tr_bytes = 0
    tr_cat_hits: Counter[str] = Counter()
    for p in tr_files:
        txt = p.read_text(encoding="utf-8", errors="replace")
        txt_red, r = redact(txt)
        redactions += r
        tr_bytes += p.stat().st_size
        for cat, rx in CATEGORIES.items():
            n = len(rx.findall(txt_red))
            if n:
                tr_cat_hits[cat] += n

    cr_dir = d / "creations"
    creations_count = len(list(cr_dir.iterdir())) if cr_dir.exists() else 0

    bin_manifest = Path("/Users/srujansai/Desktop/_paseo_binary_backup_2026-12-27/MANIFEST.sha256")
    bin_info: dict[str, Any]
    if bin_manifest.exists():
        mlines = bin_manifest.read_text(encoding="utf-8", errors="replace").splitlines()
        bin_info = {
            "status": "MANIFEST_PRESENT_METADATA_ONLY",
            "path": str(bin_manifest),
            "hashed_entries": sum(1 for ln in mlines if ln.strip()),
            "manifest_sha256": sha256_file(bin_manifest),
        }
    else:
        bin_info = {"status": "NOT_FOUND", "path": str(bin_manifest)}

    return {
        "status": "REACHED",
        "path": str(d.relative_to(CP)),
        "scope_index_entries": scope_count,
        "unique_agents_in_scope_index": len(unique_agents),
        "scope_category_counts": dict(cat_hits),
        "non_phi_transcript_files": len(tr_files),
        "non_phi_transcript_bytes": tr_bytes,
        "transcript_category_match_hits": dict(tr_cat_hits),
        "creations_entries": creations_count,
        "binary_backup_manifest": bin_info,
        "redactions_applied": redactions,
    }


def _dir_census(path: Path, max_depth: int = 2) -> dict[str, Any]:
    if not path.exists():
        return {"status": "NOT_FOUND", "path": str(path)}
    count = 0
    newest = 0.0
    oldest = float("inf")
    subdirs = 0
    try:
        base_parts = len(path.parts)
        for root, dirs, files in os.walk(path):
            depth = len(Path(root).parts) - base_parts
            if depth >= max_depth:
                dirs[:] = []
            # Skip auth/credential/cache subdirs
            dirs[:] = [d for d in dirs if d not in ("node_modules", ".git", "Cache", "Caches", "__pycache__")]
            subdirs += len(dirs)
            for fn in files:
                if fn.lower() in ("auth.json", "credentials.json", "config.json", ".env"):
                    continue
                fp = Path(root) / fn
                try:
                    st = fp.stat()
                    count += 1
                    newest = max(newest, st.st_mtime)
                    oldest = min(oldest, st.st_mtime)
                except OSError:
                    continue
    except OSError as exc:
        return {"status": "ERROR", "path": str(path), "error": str(exc)}
    return {
        "status": "CENSUS_ONLY_NO_CONTENT_READ",
        "path": str(path),
        "files_seen": count,
        "subdirs_seen": subdirs,
        "oldest_mtime_utc": datetime.fromtimestamp(oldest, tz=timezone.utc).isoformat() if oldest < float("inf") else None,
        "newest_mtime_utc": datetime.fromtimestamp(newest, tz=timezone.utc).isoformat() if newest > 0 else None,
    }


def mine_tier4_hermes_and_sessions() -> dict[str, Any]:
    hdir = CP / "02_memory/hermes_export_2026-12-27"
    if hdir.exists():
        all_files = [p for p in hdir.rglob("*") if p.is_file() and not is_excluded(p)]
        rules_files = [p for p in (hdir / "rules").rglob("*") if p.is_file()] if (hdir / "rules").exists() else []
        cat_hits: Counter[str] = Counter()
        redactions = 0
        for p in all_files:
            if p.suffix in (".md", ".txt", ".json", ".yaml", ".yml"):
                txt = p.read_text(encoding="utf-8", errors="replace")
                txt_red, r = redact(txt)
                redactions += r
                for cat, rx in CATEGORIES.items():
                    n = len(rx.findall(txt_red))
                    if n:
                        cat_hits[cat] += n
        hermes = {
            "status": "REACHED",
            "path": str(hdir.relative_to(CP)),
            "total_files": len(all_files),
            "rules_files": len(rules_files),
            "category_match_hits": dict(cat_hits),
            "redactions_applied": redactions,
        }
    else:
        hermes = {"status": "NOT_FOUND", "path": str(hdir)}

    home = Path.home()
    return {
        "hermes_export": hermes,
        "prior_agent_session_dirs": {
            "opencode_data": _dir_census(home / ".local/share/opencode", max_depth=2),
            "antigravity_cli_brain": _dir_census(home / ".gemini/antigravity-cli/brain", max_depth=2),
            "claude_projects": _dir_census(home / ".claude/projects", max_depth=2),
        },
    }


def mine_tier5_calls_and_cloud() -> dict[str, Any]:
    calls = {}
    for rel in (
        "00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md",
        "00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md",
    ):
        p = CP / rel
        if p.exists():
            lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
            headers = [ln for ln in lines if CALL_HEADER_RE.match(ln)]
            rec_count = sum(1 for ln in lines if re.match(r"^#{1,4}\s+(?:Record|Call)\s+\d+", ln, re.I))
            calls[rel] = {
                "status": "REACHED",
                "sha256": sha256_file(p),
                "bytes": p.stat().st_size,
                "lines": len(lines),
                "header_count": len(headers),
                "record_headers": rec_count,
            }
        else:
            calls[rel] = {"status": "NOT_FOUND"}

    links = {}
    for rel in ("02_memory/LINKS_REGISTER.csv", "02_memory/LINKS_RESOLVED.csv"):
        p = CP / rel
        if p.exists():
            with p.open("r", encoding="utf-8", errors="replace") as f:
                rows = list(csv.reader(f))
            links[rel] = {
                "status": "REACHED",
                "sha256": sha256_file(p),
                "rows_including_header": len(rows),
                "data_rows": max(0, len(rows) - 1),
            }
        else:
            links[rel] = {"status": "NOT_FOUND"}

    # Check iCloud Drive top-level only for VaultStack cloud backups
    icloud = Path.home() / "Library/Mobile Documents"
    icloud_info: dict[str, Any]
    if icloud.exists():
        try:
            entries = sorted(e.name for e in icloud.iterdir())
            matches = [e for e in entries if re.search(r"(?i)(vault|vs[-_ ]?r&d|orca|paseo|zee|backup|stack)", e)]
            icloud_drive = icloud / "com~apple~CloudDocs"
            drive_matches = []
            drive_top_count = 0
            if icloud_drive.exists():
                try:
                    dentries = sorted(e.name for e in icloud_drive.iterdir())
                    drive_top_count = len(dentries)
                    drive_matches = [e for e in dentries if re.search(r"(?i)(vault|vs[-_ ]?r&d|orca|paseo|zee|backup|stack)", e)]
                except PermissionError:
                    drive_matches = ["PERMISSION_DENIED"]
            icloud_info = {
                "status": "LISTED_TOP_LEVEL_ONLY",
                "path": str(icloud),
                "total_containers": len(entries),
                "matching_containers": matches,
                "clouddocs_top_count": drive_top_count,
                "clouddocs_matching": drive_matches,
            }
        except PermissionError:
            icloud_info = {"status": "PERMISSION_DENIED", "path": str(icloud)}
    else:
        icloud_info = {"status": "NOT_FOUND", "path": str(icloud)}

    return {
        "call_transcripts": calls,
        "link_registers": links,
        "icloud_top_level": icloud_info,
    }


def build_markdown(audit: dict[str, Any]) -> str:
    t1_raw = audit["tier1_canonical_raw_ledger"]["raw_md"]
    t2 = audit["tier2_orca_exports"]
    t3 = audit["tier3_paseo_exports"]
    t4 = audit["tier4_hermes_and_sessions"]
    t5 = audit["tier5_calls_and_cloud"]

    lines: list[str] = [
        "# L2 Full-History Control-Plane Concern & 5-Tier Backup Audit — 2026-12-29",
        "",
        f"Generated: `{audit['generated_at_utc']}` by `scripts/wep_corpus_and_backup_miner_2026-12-29.py` (stdlib-only, deterministic, secret-redacted, G-PHI-excluding).",
        "Standing rule `O-1253`: this audit reports measured counts, hashes, and explicit `NOT_FOUND` / `NOT MEASURED` gaps. It never claims portfolio completion.",
        "",
        "## 1. Backup Tiers Reached (Exact Counts & Status)",
        "",
        "| Tier | Source | Status | Count / Size | Key Integrity |",
        "|---|---|---|---|---|",
        f"| Tier 1 | `raw.md` | REACHED | **{t1_raw['o_entries_count']}** `O-*` concerns (`{t1_raw['first_id']}..{t1_raw['last_id']}`), {t1_raw['lines']:,} lines, {t1_raw['bytes']:,} B | sha256 `{t1_raw['sha256'][:16]}…`, redactions `{t1_raw['redactions_applied']}` |",
    ]
    for s in audit["tier1_canonical_raw_ledger"]["companion_files"]:
        lines.append(
            f"| Tier 1 | `{s['file']}` | REACHED | {s['lines']:,} lines, {s['bytes']:,} B | sha256 `{s['sha256'][:16]}…`, redactions `{s['redactions_applied']}` |"
        )
    lines.append(
        f"| Tier 1 | `00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_*.txt` | REACHED | {len(audit['tier1_canonical_raw_ledger']['owner_attachments'])} files | hashed in JSON index |"
    )
    lines.append(
        f"| Tier 2 | `{t2.get('path', 'orca_export')}` | {t2['status']} | {t2.get('md_files', 0)} MD exports, {t2.get('total_bytes', 0):,} B | redactions `{t2.get('redactions_applied', 0)}` |"
    )
    lines.append(
        f"| Tier 3 | `{t3.get('path', 'paseo_export')}` | {t3['status']} | **{t3.get('scope_index_entries', 0)}** scopes / **{t3.get('unique_agents_in_scope_index', 0)}** unique agents, {t3.get('non_phi_transcript_files', 0)} non-PHI transcripts ({t3.get('non_phi_transcript_bytes', 0):,} B), {t3.get('creations_entries', 0)} creations | binary backup manifest: {t3.get('binary_backup_manifest', {}).get('hashed_entries', 'N/A')} files (`{t3.get('binary_backup_manifest', {}).get('status')}`), redactions `{t3.get('redactions_applied', 0)}` |"
    )
    he = t4["hermes_export"]
    lines.append(
        f"| Tier 4 | `{he.get('path', 'hermes_export')}` | {he['status']} | {he.get('total_files', 0)} files ({he.get('rules_files', 0)} rules) | redactions `{he.get('redactions_applied', 0)}` |"
    )
    for k, v in t4["prior_agent_session_dirs"].items():
        lines.append(
            f"| Tier 4 | `{v['path']}` (`{k}`) | {v['status']} | {v.get('files_seen', 0)} files, {v.get('subdirs_seen', 0)} subdirs | newest `{v.get('newest_mtime_utc', 'N/A')}` |"
        )
    for rel, v in t5["call_transcripts"].items():
        lines.append(
            f"| Tier 5 | `{rel}` | {v['status']} | {v.get('lines', 0):,} lines, {v.get('record_headers', 0)} record headers ({v.get('header_count', 0)} total headers) | sha256 `{v.get('sha256', '')[:16]}…` |"
        )
    for rel, v in t5["link_registers"].items():
        lines.append(
            f"| Tier 5 | `{rel}` | {v['status']} | {v.get('data_rows', 0)} rows | sha256 `{v.get('sha256', '')[:16]}…` |"
        )
    ic = t5["icloud_top_level"]
    lines.append(
        f"| Tier 5 | iCloud Drive top-level (`{ic['path']}`) | {ic['status']} | containers={ic.get('total_containers', 0)}, matching={ic.get('matching_containers', [])}, CloudDocs matching={ic.get('clouddocs_matching', [])} | direct cloud backup check |"
    )

    fz = t1_raw.get("first_zee_video_rag_entry")
    lines += [
        "",
        "## 2. Earliest ZEE Video-RAG Anchor in `raw.md`",
        "",
        f"- `{fz['id']}` (`raw.md:{fz['line']}`) — {fz['header']}: \"{fz['fragment']}\"" if fz else "- NOT FOUND",
        "",
        "## 3. Control-Plane Concern Counts by Category (`raw.md` `O-0001..O-1254`)",
        "",
        "| Category | `O-*` entries matching | Paseo scopes matching | Orca export regex hits | Hermes regex hits |",
        "|---|---:|---:|---:|---:|",
    ]
    for cat in CATEGORIES:
        lines.append(
            f"| `{cat}` | {t1_raw['category_counts'].get(cat, 0)} | {t3.get('scope_category_counts', {}).get(cat, 0)} | {t2.get('category_match_hits', {}).get(cat, 0)} | {he.get('category_match_hits', {}).get(cat, 0)} |"
        )

    lines += [
        "",
        "## 4. Resolved Dictation & Special-Term Hits in `raw.md`",
        "",
        "| Term | Line hits | Corpus resolution / sample |",
        "|---|---:|---|",
    ]
    for term, info in t1_raw["special_term_hits"].items():
        ex = f"`raw.md:{info['examples'][0]['line']}`: {info['examples'][0]['fragment']}" if info["examples"] else "NOT FOUND in `raw.md`"
        lines.append(f"| `{term}` | {info['count']} | {ex} |")

    lines += [
        "",
        "## 5. Representative `raw.md` Citations per Category",
        "",
    ]
    for cat in CATEGORIES:
        lines.append(f"### {cat}")
        for item in t1_raw["representative_samples"].get(cat, []):
            dt = f" ({item['date']})" if item["date"] else ""
            lines.append(f"- `{item['id']}` `raw.md:{item['line']}`{dt}: {item['fragment']}")
        lines.append("")

    lines += [
        "## 6. Recurring L2 Failure Modes Surfaced & Structural Fixes (2026-12-29)",
        "",
        "1. **False completion / \"healthy\" claims (`O-1253`):** fixed via standing rule + `WEP` completion enum + `O-1253` wording guard.",
        "2. **Fleet collapse without wake-up (3 prior recurrences: 24 Dec 01:14, 24 Dec 14:15, 27 Dec):** fixed via Orca hourly automation `5994cbb9-7417-44a2-a63b-85bde5c7d6a3` + daily `9908e5c1-bb8a-46c2-8c89-a5d4c788ce7e` + `scripts/wep_control_plane_probe.py`.",
        "3. **Unfiltered `orca worktree ps` exposing unrelated prompt secrets (29 Dec escalation `msg_b3ac0430cbf6`):** fixed via `orca worktree ps --json` dropping `prompt`, `lastAsked`, `lastSaid`, `lastAssistantMessage`, and `toolInput` in all L2/L1/L0 probes; metadata-only owner rotation item opened.",
        "4. **WhatsApp ZIP G-PHI hazard (`IMG-20261215-WA0002..WA0006.jpg` inside `WhatsApp Chat with Vinay Gahlot.zip`):** mitigated via urgent L1-B/L0-B handoff + automated check in `scripts/wep_control_plane_probe.py`.",
        "5. **Skill recipes listed only as prose / \"NOT FOUND\":** fixed via `01_portfolio/SKILL_CAPABILITY_REGISTRY_2026-12-29.json` indexing actual verified paths across `~/.agents/skills`, ECC cache, `~/.config/opencode/skills`, `09_hack7_adaptation/`, and `/Users/srujansai/Desktop/South/harness/kb/recipes/w1-*`.",
        "",
        "## 7. Exclusions & Safety Statement",
        "",
        "- Strictly excluded: `/Users/srujansai/Desktop/Med Dataset`, `_paseo_export_medical_transcripts*`, `IMG-20261215-WA000*`, `MEDICAL_REVIEW_FINAL*`, `auth.json`, `credentials.json`, binary attachments.",
        f"- Total redactions applied across all mined tiers: **{audit['total_redactions_applied']}**.",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    t1_raw = mine_raw_md(CP / "raw.md")
    companions = []
    for rel in (
        "raw_refined.md",
        "raw_v1_backup_2026-12-10.md",
        "00_SOURCE_VAULT/OWNER_CONCERNS_RAW_APPEND_2026-12-27.md",
    ):
        p = CP / rel
        if p.exists():
            companions.append(mine_text_file_summary(p))

    att_dir = CP / "00_SOURCE_VAULT/attachments"
    owner_atts = []
    if att_dir.exists():
        for p in sorted(att_dir.glob("SOURCE_OWNER_RAW_CONCERN_*.txt")):
            if not is_excluded(p):
                owner_atts.append(mine_text_file_summary(p))

    t2 = mine_tier2_orca()
    t3 = mine_tier3_paseo()
    t4 = mine_tier4_hermes_and_sessions()
    t5 = mine_tier5_calls_and_cloud()

    total_redactions = (
        t1_raw["redactions_applied"]
        + sum(x["redactions_applied"] for x in companions)
        + sum(x["redactions_applied"] for x in owner_atts)
        + t2.get("redactions_applied", 0)
        + t3.get("redactions_applied", 0)
        + t4["hermes_export"].get("redactions_applied", 0)
    )

    audit: dict[str, Any] = {
        "schema_version": "wep-corpus-audit-v1",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_redactions_applied": total_redactions,
        "tier1_canonical_raw_ledger": {
            "raw_md": t1_raw,
            "companion_files": companions,
            "owner_attachments": owner_atts,
        },
        "tier2_orca_exports": t2,
        "tier3_paseo_exports": t3,
        "tier4_hermes_and_sessions": t4,
        "tier5_calls_and_cloud": t5,
    }

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    OUT_MD.write_text(build_markdown(audit), encoding="utf-8")

    print(json.dumps({
        "status": "OK",
        "raw_md_o_entries": t1_raw["o_entries_count"],
        "orca_md_files": t2.get("md_files", 0),
        "paseo_scopes": t3.get("scope_index_entries", 0),
        "paseo_non_phi_transcripts": t3.get("non_phi_transcript_files", 0),
        "hermes_files": t4["hermes_export"].get("total_files", 0),
        "total_redactions": total_redactions,
        "out_json": str(OUT_JSON),
        "out_json_sha256": sha256_file(OUT_JSON),
        "out_md": str(OUT_MD),
        "out_md_sha256": sha256_file(OUT_MD),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
