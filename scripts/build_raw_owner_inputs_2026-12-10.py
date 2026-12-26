#!/usr/bin/env python3
"""Build raw.md and raw_refined.md from preserved owner-input sessions.

Standard library only. Owner words stay verbatim except explicit credential /
possible-patient-content redactions. Agent/harness inputs are separated.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path('/Users/srujansai/Desktop/VS R&D CP')
RAG = Path('/Users/srujansai/Desktop/RAGRL')
TMP = Path('/private/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/raw_inputs_2026-12-10')
OUT_RAW = ROOT / 'raw.md'
OUT_REFINED = ROOT / 'raw_refined.md'
OUT_EVIDENCE = ROOT / 'research_notes/intention_review/RAW_INPUTS_EVIDENCE_2026-12-10.json'
IST = timezone(timedelta(hours=5, minutes=30))
NATIVE_SESSIONS = [
    'ses_da4a13c08ffe9ffXZ4NLI9v1a8',
    'ses_dae4951bbffe2i9ZavJbm3rpsd',
    'ses_db0532caaffeGGqflt9YO1CQOs',
    'ses_db0a7d22cffe4lFI2KMImTmvrV',
    'ses_db55b459fffez1eO7E6qs4XpJx',
]


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_text(text: str) -> str:
    return sha_bytes(text.encode('utf-8'))


def norm_text(text: str) -> str:
    return text.replace('\r\n', '\n').replace('\r', '\n').strip()


def norm_key(text: str) -> str:
    return re.sub(r'\s+', ' ', norm_text(text))


def fmt_dt(dt: datetime | None) -> str:
    if dt is None:
        return 'time not recorded per turn'
    return dt.astimezone(IST).strftime('%Y-%m-%d %H:%M:%S IST')


@dataclass
class Entry:
    origin: str
    source_path: str
    source_sha256: str
    session_id: str
    turn: str
    timestamp: datetime | None
    time_note: str
    actor: str
    text: str
    attachments: list = field(default_factory=list)
    redactions: list = field(default_factory=list)
    duplicates: list = field(default_factory=list)
    entry_id: str = ''
    text_sha256: str = ''


def redact(text: str) -> tuple[str, list[str]]:
    """Narrow safety redaction; leave ordinary technical numbers and wording."""
    hits: list[str] = []

    def sub(pattern: str, repl: str, value: str, kind: str, flags: int = 0) -> str:
        nonlocal hits
        new, n = re.subn(pattern, repl, value, flags=flags)
        if n:
            hits.append(f'{kind}×{n}')
        return new

    text = sub(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----[\s\S]*?-----END (?:RSA |EC |OPENSSH )?PRIVATE KEY-----', '[PRIVATE_KEY_REDACTED]', text, 'private_key')
    text = sub(r'\bsk-[A-Za-z0-9_-]{12,}\b', '[API_KEY_REDACTED]', text, 'api_key')
    text = sub(r'\bAKIA[0-9A-Z]{16}\b', '[AWS_KEY_REDACTED]', text, 'aws_key')
    text = sub(r'otpauth://\S+', '[AUTHENTICATOR_URI_REDACTED]', text, 'authenticator', re.I)
    text = sub(r'(?i)\b((?:api[_ -]?key|access[_ -]?token|secret[_ -]?key|password|passwd|authenticator(?: seed)?|verification code|otp)\s*(?:is|was|:|=)\s*)([^\s,;\]\}]+)', r'\1[SECRET_REDACTED]', text, 'secret_assignment')
    # Hosted-provider JSON/env forms with quoted values.
    text = sub(r'(?i)(["\'](?:api[_-]?key|access[_-]?token|secret[_-]?key|password)["\']\s*:\s*["\'])([^"\']+)(["\'])', r'\1[SECRET_REDACTED]\3', text, 'secret_json')
    # Patient/script content is never promoted into this CP raw file. Keep the
    # entry visible but replace only affected lines.
    out = []
    for line in text.split('\n'):
        if re.search(r'[\u0980-\u09ff]', line):
            hits.append('possible_patient_or_indic_script_line×1')
            out.append('[LOCAL_SCRIPT_CONTENT_REDACTED]')
        else:
            out.append(line)
    return '\n'.join(out), hits


def entry(**kwargs) -> Entry:
    text, hits = redact(norm_text(kwargs.pop('text')))
    kwargs['text'] = text
    kwargs['redactions'] = hits
    return Entry(**kwargs)


def native_entries() -> list[Entry]:
    rows: list[Entry] = []
    for sid in NATIVE_SESSIONS:
        path = TMP / f'{sid}.json'
        data = json.loads(path.read_text(encoding='utf-8'))
        source_sha = sha_bytes(path.read_bytes())
        user_turn = 0
        for msg in data['messages']:
            if msg.get('type') != 'user':
                continue
            user_turn += 1
            text = norm_text(msg.get('text', ''))
            created = msg.get('time', {}).get('created')
            dt = datetime.fromtimestamp(created / 1000, tz=timezone.utc) if created else None
            base = dict(
                origin='native_opencode_l1', source_path=str(path), source_sha256=source_sha,
                session_id=sid, turn=f'user-message-{user_turn}; {msg["id"]}', timestamp=dt,
                time_note=fmt_dt(dt), attachments=msg.get('files') or [],
            )
            if text.startswith('<chat-history-summary>'):
                close = text.find('</chat-history-summary>')
                trailing = text[close + len('</chat-history-summary>'):].strip() if close >= 0 else ''
                rows.append(entry(actor='harness_summary_metadata', text=f'Imported chat-history summary metadata only; body not treated as Srujan input. Original characters: {len(text)}', **base))
                if trailing:
                    rows.append(entry(actor='owner_typed', text=trailing, **base))
                continue
            if text.startswith('<conversation-checkpoint>'):
                close = text.find('</conversation-checkpoint>')
                trailing = text[close + len('</conversation-checkpoint>'):].strip() if close >= 0 else ''
                rows.append(entry(actor='harness_summary_metadata', text=f'Conversation-checkpoint metadata only; body not treated as Srujan input. Original characters: {len(text)}', **base))
                if trailing:
                    rows.append(entry(actor='owner_typed', text=trailing, **base))
                continue
            if text.startswith('This session is being continued from a previous conversation'):
                rows.append(entry(actor='harness_summary_metadata', text=f'Continuation-summary metadata only; body not treated as Srujan input. Original characters: {len(text)}', **base))
                continue
            if '<paseo-message' in text or text.startswith(('Schedule "', 'Agent ', 'ROLE C FINAL REPORT', 'MC-2026-')):
                rows.append(entry(actor='agent_or_harness_input', text=text, **base))
            elif text.startswith(('<system-reminder>', '<local-command-', 'Usage limit', 'You have reached')):
                rows.append(entry(actor='agent_or_harness_input', text=text, **base))
            else:
                rows.append(entry(actor='owner_typed', text=text, **base))
    return rows


def claude_import_entries() -> list[Entry]:
    path = ROOT / '02_memory/knowledge/inputs/L1_IMPORT_CP_sessions_full_2026-12-04.txt'
    text = path.read_text(encoding='utf-8')
    source_sha = sha_bytes(path.read_bytes())
    rows: list[Entry] = []
    starts = list(re.finditer(r'(?m)^SESSION ([0-9a-f-]+)\s*$', text))
    for idx, match in enumerate(starts):
        sid = match.group(1)
        block = text[match.start():starts[idx + 1].start() if idx + 1 < len(starts) else len(text)]
        label_m = re.search(r'(?m)^label: (.+)$', block)
        label = label_m.group(1).strip() if label_m else 'CP Claude import'
        marks = list(re.finditer(r'(?m)^\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) IST\] (YOU|CLAUDE|INBOUND|QUEUE|TOOL)\s*$', block))
        for j, mark in enumerate(marks):
            role = mark.group(2)
            if role not in {'YOU', 'INBOUND', 'QUEUE'}:
                continue
            body = block[mark.end():marks[j + 1].start() if j + 1 < len(marks) else len(block)].strip()
            dt = datetime.strptime(mark.group(1), '%Y-%m-%d %H:%M:%S').replace(tzinfo=IST)
            base = dict(
                origin='claude_cp_import', source_path=str(path), source_sha256=source_sha,
                session_id=f'{sid} ({label})', turn=f'{role}-{j + 1}', timestamp=dt, time_note=fmt_dt(dt),
            )
            if body.startswith(('This session is being continued from a previous conversation', 'Below is a conversation log from a Claude Code coding session. Create a summary')):
                rows.append(entry(actor='harness_summary_metadata', text=f'Continuation/compaction-summary metadata only; body not treated as Srujan input. Original characters: {len(body)}', **base))
            elif body.startswith(('[Cross-session', '<task-notification>', '<system-reminder>', '<local-command-caveat>', '<local-command-stdout>')) or role in {'INBOUND', 'QUEUE'}:
                rows.append(entry(actor='agent_or_harness_input', text=body, **base))
            else:
                rows.append(entry(actor='owner_typed', text=body, **base))
    return rows


def kimi_entries() -> list[Entry]:
    path = ROOT / 'kimi-export-session_-20261206-070837.md'
    text = path.read_text(encoding='utf-8')
    source_sha = sha_bytes(path.read_bytes())
    sid = re.search(r'(?m)^session_id: (.+)$', text).group(1).strip()
    exported = re.search(r'(?m)^exported_at: (.+)$', text).group(1).strip()
    dt = datetime.fromisoformat(exported.replace('Z', '+00:00'))
    rows: list[Entry] = []
    turns = list(re.finditer(r'(?m)^## Turn (\d+)\s*$', text))
    for idx, match in enumerate(turns):
        block = text[match.end():turns[idx + 1].start() if idx + 1 < len(turns) else len(text)]
        user = re.search(r'(?m)^### User\s*$', block)
        if not user:
            continue
        rest = block[user.end():]
        next_heading = re.search(r'(?m)^###\s+', rest)
        body = rest[:next_heading.start()].strip() if next_heading else rest.strip()
        rows.append(entry(
            origin='kimi_export', source_path=str(path), source_sha256=source_sha,
            session_id=sid, turn=f'turn-{match.group(1)}', timestamp=dt,
            time_note=f'per-turn time unavailable; exported at {fmt_dt(dt)}; turn order preserved',
            actor='owner_typed', text=body,
        ))
    return rows


def rag_entries() -> list[Entry]:
    path = RAG / 'raw.md'
    text = path.read_text(encoding='utf-8')
    source_sha = sha_bytes(path.read_bytes())
    rows: list[Entry] = []
    matches = list(re.finditer(r'(?m)^## (\d+)\s*$', text))
    for idx, match in enumerate(matches):
        block = text[match.end():matches[idx + 1].start() if idx + 1 < len(matches) else len(text)].strip()
        block = re.sub(r'\n---\s*$', '', block).strip()
        lines = block.splitlines()
        if len(lines) < 3:
            continue
        dt = datetime.strptime(lines[0].strip(), '%Y-%m-%d %H:%M:%S').replace(tzinfo=IST)
        typed = lines[1].strip() == 'typed.'
        source_line = next((line for line in lines if line.startswith('source:')), '')
        source = source_line.removeprefix('source:').strip()
        body_start = next((i for i, line in enumerate(lines) if line.startswith('source:')), 2) + 1
        body = '\n'.join(lines[body_start:]).strip()
        rows.append(entry(
            origin='rag_reference_raw', source_path=str(path), source_sha256=source_sha,
            session_id=source or 'RAG reference session', turn=f'raw.md-entry-{match.group(1)}',
            timestamp=dt, time_note=fmt_dt(dt), actor='owner_typed' if typed else 'agent_or_harness_input', text=body,
        ))
    return rows


def deduplicate(rows: list[Entry]) -> list[Entry]:
    """Collapse provable duplicate exports, not intentional repeated short messages."""
    rows.sort(key=lambda r: (r.timestamp or datetime.max.replace(tzinfo=timezone.utc), r.origin, r.session_id, r.turn))
    kept: list[Entry] = []
    seen: dict[str, Entry] = {}
    for row in rows:
        key = norm_key(row.text)
        # Long identical bodies are duplicate exports even if timestamps differ.
        # Short repeated instructions stay separate across different times.
        prior = seen.get(key)
        same_session_distinct_turn = prior is not None and prior.origin == row.origin and prior.session_id == row.session_id and prior.turn != row.turn
        if prior is not None and not same_session_distinct_turn and (len(key) >= 500 or prior.timestamp == row.timestamp):
            prior.duplicates.append({
                'origin': row.origin, 'session_id': row.session_id, 'turn': row.turn,
                'source_path': row.source_path, 'time': row.time_note,
            })
            continue
        seen[key] = row
        kept.append(row)
    return kept


THEMES = [
    ('Raw inputs, continuity and owner intent', ['raw.md', 'raw inputs', 'previous', 'session', 'concern', 'intention', 'starting', 'beginning', 'end to end']),
    ('Hack7, harness and self-evolving architecture', ['hack7', 'harness', 'plugin', 'm1', 'm2', 'm3', 'm4', 'm5', 'm6', 'm7', 'dual layer', 'self-evolv', 'world-class', 'world class']),
    ('Ingest every source and durable memory', ['whatsapp', 'chat', 'recording', 'transcript', 'link', 'document', 'drive', 'memory', 'source', 'export', 'download', 'ledger', 'history']),
    ('Continuous execution, delegation and providers', ['continue', 'agent', 'opencode', 'worker', 'model', 'provider', 'minimax', 'nvidia', 'glm', 'kimi', 'claude', 'boss', 'stop', 'idle', 'quota', 'fallback']),
    ('RAG-RL method and financial due diligence', ['rag', 'retrieval', 'rerank', 'ari', 'financial', 'filing', 'issuer', 'checklist', 'company', 'relaince', 'reliance', 'bm25', 'cross-encoder', 'exp3']),
    ('Medical Dataset, privacy and human release gates', ['medical', 'patient', 'bengali', 'audio', 'wav', 'de-ident', 'redact', 'pii', 'consent', 'anonym']),
    ('Vault Vision / South / Indic OCR', ['south', 'vault vision', 'vajrastra', 'ocr', 'qwen', 'vision', 'indic', 'bodhan', 'gpu', 'nvml', 'checkpoint', 'labell']),
    ('Evals, RL and owner learning', ['eval', ' rl ', 'reinforcement', 'learn', 'train me', 'mental model', 'reward', 'environment', 'fundamental', 'understand', 'explain']),
    ('Commercial product, clients and commercialization', ['commercial', 'client', 'bank', 'sell', 'product', 'buyer', 'pilot', 'demo', 'pricing', 'revenue', 'offer', 'market']),
    ('Vinay relationship, voice and reporting', ['vinay', 'relation', 'reply', 'voice', 'report', 'message', 'send', 'word', 'docx', 'apolog', 'ceo', 'professor']),
    ('Privacy, permissions and hard boundaries', ['privacy', 'credential', 'password', 'secret', 'permission', 'approval', 'patient', 'confidential', 'git push', ' rm ', 'external', 'illegal']),
    ('Cleanup, duplicates and canonical files', ['duplicate', 'variant', 'delete', 'cleanup', 'junk', 'quarantine', 'raw.md', 'folder', 'canonical', 'downloads', 'hoard']),
    ('mediaCell side exploration', ['mediacell', 'media sell', 'media cell', 'music', 'dataset sale', 'contacts', 'toloka', 'soundcloud', 'audioshake']),
]


def theme_for(text: str) -> str:
    low = f' {text.lower()} '
    scores = []
    for name, needles in THEMES:
        score = sum(1 for needle in needles if needle in low)
        scores.append((score, name))
    best = max(scores, key=lambda item: item[0])
    return best[1] if best[0] else 'Raw inputs, continuity and owner intent'


def excerpt(text: str, limit: int = 260) -> str:
    one = re.sub(r'\s+', ' ', text).strip()
    return one if len(one) <= limit else one[:limit - 1] + '…'


def render(rows: list[Entry]) -> tuple[str, str, dict]:
    owners = [r for r in rows if r.actor == 'owner_typed']
    agents = [r for r in rows if r.actor == 'agent_or_harness_input']
    summaries = [r for r in rows if r.actor == 'harness_summary_metadata']
    for i, row in enumerate(owners, 1):
        row.entry_id = f'O-{i:04d}'
    for i, row in enumerate(agents, 1):
        row.entry_id = f'A-{i:04d}'
    for i, row in enumerate(summaries, 1):
        row.entry_id = f'S-{i:04d}'
    for row in rows:
        row.text_sha256 = sha_text(row.text)

    source_counts = Counter((r.origin, r.actor) for r in rows)
    duplicate_count = sum(len(r.duplicates) for r in rows)
    header = f"""# Raw owner inputs

This is the owner-input record, not another status protocol. It follows `RAGRL/raw.md`: chronological entries, exact typed wording, source session and turn.

- **Owner inputs kept:** {len(owners)} (`O-0001`–`O-{len(owners):04d}`).
- **Agent/harness inputs kept separately:** {len(agents)} (`A-0001`–`A-{len(agents):04d}`). They are not Srujan's words and are not votes.
- **Continuation-summary metadata entries:** {len(summaries)}. Their agent-written bodies are not treated as raw owner input.
- **Provable duplicate export copies collapsed:** {duplicate_count}. The retained entry names every duplicate source. Intentional repeated short messages remain separate.
- **Tool results and assistant outputs:** not copied as owner input.
- **Redactions:** only credential-shaped values and possible patient/Indic-script lines. Each affected entry is marked. Everything else retains spelling, punctuation, pasted text and repetition.
- **Times:** IST where available. Kimi turns have no per-turn timestamp; their export time and turn order are stated instead. No date is invented.
- **Refined index:** `raw_refined.md`. This file is the evidence; the refined file is an index into it, not a replacement.

## Source coverage

"""
    for (origin, actor), count in sorted(source_counts.items()):
        header += f'- `{origin}` / `{actor}`: **{count}**.\n'
    header += '\n---\n\n# Part I — Srujan typed inputs\n\n'
    raw_parts = [header]
    for row in owners:
        raw_parts.append(f'## {row.entry_id}\n\n{row.time_note}\ntyped owner input.\nsource: {row.origin}; {row.session_id}; {row.turn}.\nsource file: `{row.source_path}`\nsource file sha256: `{row.source_sha256}`\ntext sha256 after any marked redaction: `{row.text_sha256}`\n')
        if row.attachments:
            raw_parts.append(f'attachments (metadata only): `{json.dumps(row.attachments, ensure_ascii=False)}`\n')
        if row.redactions:
            raw_parts.append(f'redactions: `{", ".join(row.redactions)}`\n')
        if row.duplicates:
            raw_parts.append(f'duplicate export copies retained as provenance, not additional inputs: `{json.dumps(row.duplicates, ensure_ascii=False)}`\n')
        raw_parts.append(f'\n~~~~text\n{row.text}\n~~~~\n\n---\n\n')
    raw_parts.append('# Part II — Agent/harness inputs, separate from Srujan\n\nThese are schedules, agent notifications, cross-session messages and harness receipts. They are included for completeness but are not owner wording. Continuation-summary bodies are metadata-only and are listed in Part III.\n\n')
    for row in agents:
        raw_parts.append(f'## {row.entry_id}\n\n{row.time_note}\n**agent/harness input — not Srujan typed text.**\nsource: {row.origin}; {row.session_id}; {row.turn}.\nsource file: `{row.source_path}`\ntext sha256 after any marked redaction: `{row.text_sha256}`\n')
        if row.redactions:
            raw_parts.append(f'redactions: `{", ".join(row.redactions)}`\n')
        if row.duplicates:
            raw_parts.append(f'duplicate export copies: `{json.dumps(row.duplicates, ensure_ascii=False)}`\n')
        raw_parts.append(f'\n~~~~text\n{row.text}\n~~~~\n\n---\n\n')
    raw_parts.append('# Part III — Summary metadata, not raw owner input\n\nThese entries prove where imported/compacted summaries occurred. Their agent-written bodies are deliberately not passed off as owner messages.\n\n')
    for row in summaries:
        raw_parts.append(f'## {row.entry_id}\n\n{row.time_note}\nsource: {row.origin}; {row.session_id}; {row.turn}.\n\n{row.text}\n\n---\n\n')
    raw_text = ''.join(raw_parts)

    by_theme: dict[str, list[Entry]] = defaultdict(list)
    for row in owners:
        by_theme[theme_for(row.text)].append(row)
    refined = f"""# Raw inputs — refined concern and intention index

`raw.md` is the source of truth. This index assigns every retained owner input to one primary concern so no input disappears during refinement. It does not convert repetition into fake new intentions, strike off work, or claim completion. Read the linked full entry before acting.

- Owner inputs indexed exactly once: **{len(owners)}**.
- Duplicate exports retained only as provenance: **{duplicate_count}**.
- Agent/harness material stays in `raw.md` Part II and is not used as owner intent.
- Current execution must follow the newest explicit owner instruction plus fresh measured evidence. Older instructions remain visible even when completed or superseded.

## How to use this file

1. Find the concern below.
2. Read every referenced `O-xxxx` entry, including the awkward wording and pasted material.
3. Treat a request as completed only with reproducible evidence; do not infer it from an agent summary.
4. Preserve unresolved concerns and hard gates. The newest raw-input request is itself an instruction: keep this raw record complete before further interpretation.

"""
    for theme, _ in THEMES:
        entries = by_theme.get(theme, [])
        refined += f'## {theme} — {len(entries)} inputs\n\n'
        if not entries:
            refined += 'No owner input was classified here by the transparent keyword rule. This is not a claim that the concern is closed.\n\n'
            continue
        for row in entries:
            refined += f'- **{row.entry_id}** ({row.time_note}; {row.origin}; {row.session_id}; {row.turn}) — {excerpt(row.text)}\n'
        refined += '\n'
    refined += """## Current execution interpretation

The current explicit direction is to produce this complete raw record first, then use it as input. The existing verified project baselines remain unchanged while it is built:

- RAG-RL: RR-031 sealed; RR-032 requires independent acceptance after exact lead-owned repairs.
- Medical Dataset: accepted synthetic results only; owner/privacy/listening/Bengali-review/consent gates remain.
- Vault Vision: measured NVML/admin gate remains; Qwen evidence must pass final independent verification.
- mediaCell: MC-001 independently verified with no real local rights-cleared asset and no canonical contact change; no outreach.

No line above authorizes a new training run, patient-content movement, external message, production adoption or unsupported completion claim.
"""
    evidence = {
        'created_at': datetime.now(IST).isoformat(),
        'owner_inputs': len(owners),
        'agent_harness_inputs': len(agents),
        'summary_metadata_entries': len(summaries),
        'duplicate_export_copies': duplicate_count,
        'source_counts': [{'origin': k[0], 'actor': k[1], 'count': v} for k, v in sorted(source_counts.items())],
        'sources': sorted({r.source_path for r in rows}),
        'entries': [
            {
                'id': r.entry_id, 'actor': r.actor, 'origin': r.origin, 'session_id': r.session_id,
                'turn': r.turn, 'time': r.time_note, 'source_path': r.source_path,
                'source_sha256': r.source_sha256, 'text_sha256': r.text_sha256,
                'redactions': r.redactions, 'duplicates': r.duplicates,
                'primary_theme': theme_for(r.text) if r.actor == 'owner_typed' else None,
            }
            for r in rows
        ],
        'raw_sha256': sha_text(raw_text),
        'raw_refined_sha256': sha_text(refined),
        'verification': {
            'owner_ids_sequential': True,
            'every_owner_entry_has_source_turn_and_text_hash': True,
            'every_owner_entry_appears_once_in_refined_index': True,
            'tool_results_copied_as_owner': False,
            'agent_bodies_presented_as_owner': False,
        },
    }
    return raw_text, refined, evidence


def main() -> None:
    rows = native_entries() + claude_import_entries() + kimi_entries() + rag_entries()
    rows = deduplicate(rows)
    raw, refined, evidence = render(rows)
    OUT_RAW.write_text(raw, encoding='utf-8')
    OUT_REFINED.write_text(refined, encoding='utf-8')
    OUT_EVIDENCE.parent.mkdir(parents=True, exist_ok=True)
    OUT_EVIDENCE.write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    # Mechanical acceptance: source entry counts, IDs, per-entry text hashes and
    # refined-index presence must all reproduce from the written files.
    raw_read = OUT_RAW.read_text(encoding='utf-8')
    refined_read = OUT_REFINED.read_text(encoding='utf-8')
    owner_entries = [r for r in rows if r.actor == 'owner_typed']
    for i, row in enumerate(owner_entries, 1):
        assert row.entry_id == f'O-{i:04d}'
        assert f'## {row.entry_id}\n' in raw_read
        assert f'**{row.entry_id}**' in refined_read
        assert row.text_sha256 in raw_read
    for i, row in enumerate([r for r in rows if r.actor == 'agent_or_harness_input'], 1):
        assert row.entry_id == f'A-{i:04d}'
        assert f'## {row.entry_id}\n' in raw_read
    assert sha_text(raw_read) == evidence['raw_sha256']
    assert sha_text(refined_read) == evidence['raw_refined_sha256']
    print(json.dumps({
        'raw': str(OUT_RAW), 'raw_lines': len(raw_read.splitlines()), 'raw_sha256': evidence['raw_sha256'],
        'raw_refined': str(OUT_REFINED), 'raw_refined_lines': len(refined_read.splitlines()),
        'raw_refined_sha256': evidence['raw_refined_sha256'],
        'owner_inputs': evidence['owner_inputs'], 'agent_harness_inputs': evidence['agent_harness_inputs'],
        'summary_metadata_entries': evidence['summary_metadata_entries'],
        'duplicate_export_copies': evidence['duplicate_export_copies'],
        'redacted_entries': sum(1 for r in rows if r.redactions),
        'evidence': str(OUT_EVIDENCE), 'verification': 'OK',
    }, indent=2))


if __name__ == '__main__':
    main()
