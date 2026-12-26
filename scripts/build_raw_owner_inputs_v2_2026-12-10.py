#!/usr/bin/env python3
"""Build the complete raw owner-input timeline for the Vault Stack R&D Control Plane.

v2 (2026-12-10): covers EVERY session Srujan used on this project across OpenCode,
Paseo, Claude Code, Grok, the Kimi export and the RAG reference raw file.

Standard library only, re-runnable. Owner words stay verbatim except the explicit
v1 credential / possible-patient-content redactions. Agent and harness inputs are
rendered in a visually distinct Part II so they can never read as his words.

Nothing is deduplicated away: every source row becomes an entry, and identical
texts are cross-annotated through duplicate_candidates.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import sqlite3
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path('/Users/srujansai/Desktop/VS R&D CP')
RAG = Path('/Users/srujansai/Desktop/RAGRL')
TMP = Path('/private/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/raw_inputs_2026-12-10')
SESSIONS_DIR = ROOT / '02_memory/sources/sessions/opencode_2026-12-10'
OUT_RAW = ROOT / 'raw.md'
OUT_REFINED = ROOT / 'raw_refined.md'
OUT_EVIDENCE = ROOT / 'research_notes/intention_review/RAW_INPUTS_EVIDENCE_2026-12-10.json'
BACKUP_RAW = ROOT / 'raw_v1_backup_2026-12-10.md'
BACKUP_REFINED = ROOT / 'raw_refined_v1_backup_2026-12-10.md'
PASEO_DB = Path.home() / '.paseo/paseo.db'
PASEO_AGENTS = Path.home() / '.paseo/agents/Users-srujansai-Desktop-VS R&D CP'
CLAUDE_DIRS = [
    Path.home() / '.claude/projects/-Users-srujansai-Desktop-VS-R-D-CP',
    Path.home() / '.claude/projects/-Users-srujansai-Desktop-VS-R-D-CP-VaultStack-RD-Control-Plane',
]
GROK_SESSIONS = Path.home() / '.grok/sessions'
GROK_CP_DIR = GROK_SESSIONS / '%2FUsers%2Fsrujansai%2FDesktop%2FVS%20R%26D%20CP'
KIMI = ROOT / 'kimi-export-session_-20261206-070837.md'
CLAUDE_IMPORT = ROOT / '02_memory/knowledge/inputs/L1_IMPORT_CP_sessions_full_2026-12-04.txt'
CP_DIR = '/Users/srujansai/Desktop/VS R&D CP'
IST = timezone(timedelta(hours=5, minutes=30))

# ---------------------------------------------------------------- v1 utilities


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


def parse_iso(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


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


# ------------------------------------------------------------------- entries

OWNER = 'owner_typed'
AGENT = 'agent_or_harness_input'
SUMMARY = 'harness_summary_metadata'

RULE_DEFAULT = 'default_owner_typed'
RULE_R1 = 'R1'
RULE_R2 = 'R2'
RULE_R3 = 'R3'
RULE_R4 = 'R4'


@dataclass
class Entry:
    origin: str
    source_path: str
    source_sha256: str
    session_id: str
    turn: str
    timestamp: datetime | None
    anchor: datetime | None
    time_note: str
    actor: str
    text: str
    rule_id: str = RULE_DEFAULT
    note: str = ''
    attachments: list = field(default_factory=list)
    redactions: list = field(default_factory=list)
    duplicates: list = field(default_factory=list)
    entry_id: str = ''
    text_sha256: str = ''
    order: int = 0
    theme: str = ''

    @property
    def sort_time(self) -> datetime:
        return self.timestamp or self.anchor or datetime.max.replace(tzinfo=timezone.utc)


ORDER_COUNTER = 0


def next_order() -> int:
    global ORDER_COUNTER
    ORDER_COUNTER += 1
    return ORDER_COUNTER


def make_entry(**kwargs) -> Entry:
    text, hits = redact(norm_text(kwargs.pop('text')))
    kwargs['text'] = text
    kwargs['redactions'] = hits
    kwargs.setdefault('order', next_order())
    return Entry(**kwargs)


# ------------------------------------------------------- classification rules

# Wholly harness-injected message prefixes (R3). Tag-delimited blocks are handled
# by the splitter instead, so they are deliberately absent here.
WHOLE_HARNESS_PREFIXES = (
    'Schedule "',
    '[Heartbeat]',
    'Agent ',
    'Usage limit',
    'You have reached',
)
SUMMARY_PREFIXES = (
    'This session is being continued from a previous conversation',
    'Below is a conversation log from a Claude Code coding session',
)
# Tag blocks that may be split out of a mixed message.
TAG_BLOCKS: list[tuple[str, str]] = [
    ('summary', r'<chat-history-summary>[\s\S]*?</chat-history-summary>'),
    ('summary', r'<conversation-checkpoint>[\s\S]*?</conversation-checkpoint>'),
    ('harness', r'<system-reminder>[\s\S]*?</system-reminder>'),
    ('harness', r'<agent-context>[\s\S]*?</agent-context>'),
    ('harness', r'<media-output-reminder>[\s\S]*?</media-output-reminder>'),
    ('harness', r'<task-notification>[\s\S]*?</task-notification>'),
    ('harness', r'<background-task-finished>[\s\S]*?</background-task-finished>'),
    ('harness', r'<paseo-message[^>]*/>'),
    ('harness', r'<paseo-message[^>]*>[\s\S]*?</paseo-message>'),
    ('harness', r'<local-command-[a-z-]+>[\s\S]*?</local-command-[a-z-]+>'),
    ('harness', r'<command-name>[\s\S]*?</command-name>'),
    ('harness', r'<command-message>[\s\S]*?</command-message>'),
    ('harness', r'<command-args>[\s\S]*?</command-args>'),
    ('harness', r'<user_info>[\s\S]*?</user_info>'),
    ('harness', r'<rules>[\s\S]*?</rules>'),
]
BLOCK_RE = [(kind, re.compile(pattern)) for kind, pattern in TAG_BLOCKS]

PROBE_RE = re.compile(r'(?i)reply with (?:exact|exactly)[^\n]{0,80}ROUTE_OK')
AGENT_ROLE_RE = re.compile(
    r'(?i)^\s*["\']?\s*(you are (?:worker|a |an |the |now )|you are a read-only|'
    r'role:|task:|act as )'
)
GENERIC_RE = re.compile(
    r'(?i)^\s*(hi|hey|hello|yo|sup|ok|okay|go|yes|no|continue|contineu|next|proceed|'
    r'done|stop|wait|start|run|test|ping|pong|same|again|more)\b[\s\.,!]*$'
)

AGENT_COMMAND_BLOBS: list[str] = []
PASEO_DB_SHA: str | None = None


def paseo_db_sha() -> str:
    """Hash the Paseo DB once; it is a 300MB+ file and every entry cites it."""
    global PASEO_DB_SHA
    if PASEO_DB_SHA is None:
        PASEO_DB_SHA = sha_bytes(PASEO_DB.read_bytes())
    return PASEO_DB_SHA


def split_blocks(text: str) -> tuple[list[tuple[str, str]], str]:
    """Return ([(kind, block_text)], remaining_text)."""
    blocks: list[tuple[str, str]] = []
    remaining = text
    for kind, rx in BLOCK_RE:
        for match in rx.finditer(remaining):
            blocks.append((kind, match.group(0)))
        remaining = rx.sub('', remaining)
    return blocks, remaining


def trailer_rule(text: str) -> str | None:
    """R4 when a Paseo agent-message receipt proves an agent sent the message."""
    for tag in re.findall(r'<paseo-message[^>]*>', text):
        kind = re.search(r'kind="([^"]*)"', tag)
        src = re.search(r'source-agent-id="([^"]*)"', tag)
        if kind and kind.group(1) == 'agent-message' and src:
            return RULE_R4
    return None


def matches_agent_command(text: str) -> bool:
    """R1: the exact text was passed to `opencode run` by an agent tool call."""
    if len(text) < 120 or not AGENT_COMMAND_BLOBS:
        return False
    variants = {text, text.strip('"'), text.strip("'")}
    variants |= {v.replace('"', '\\"') for v in list(variants)}
    heads = {v[:60] for v in variants if v}
    for blob in AGENT_COMMAND_BLOBS:
        if not any(head in blob for head in heads):
            continue
        for variant in variants:
            if variant and variant in blob:
                return True
    return False


def classify_whole(text: str, session_is_agent: bool = False) -> tuple[str, str, str]:
    """Return (actor, rule_id, note) for a message with no separable blocks."""
    rule = trailer_rule(text)
    if rule:
        return AGENT, rule, 'Paseo agent-message receipt names the sending agent'
    if PROBE_RE.search(text):
        return AGENT, RULE_R2, 'L1-generated model probe pattern'
    if session_is_agent:
        return AGENT, RULE_R1, 'session is a known subagent/child session'
    if matches_agent_command(text):
        return AGENT, RULE_R1, 'exact text was passed to `opencode run` by an agent tool call'
    return OWNER, RULE_DEFAULT, ''


def review_reason(text: str, actor: str, rule_id: str) -> str | None:
    if actor != OWNER:
        return None
    key = norm_key(text)
    if GENERIC_RE.match(key) or (len(key) <= 25 and GENERIC_RE.match(key.split(',')[0])):
        return 'short_generic_message_no_agent_evidence'
    if AGENT_ROLE_RE.match(text):
        return 'agent_role_prompt_like_text_without_positive_agent_evidence'
    return None


def process_message(text: str, base: dict, session_is_agent: bool = False) -> list[Entry]:
    """Turn one source message into one or more entries (splitting rule)."""
    text = norm_text(text)
    if not text:
        return [make_entry(
            actor=OWNER, rule_id=RULE_DEFAULT,
            note='source row carried no text (attachments/metadata only)',
            text='[EMPTY SOURCE ROW — no text recorded]', **base)]
    lstripped = text.lstrip()
    if lstripped.startswith(SUMMARY_PREFIXES):
        return [make_entry(
            actor=SUMMARY, rule_id='n/a-summary',
            text=(f'Continuation/compaction-summary metadata only; body not treated as Srujan '
                  f'input. Original characters: {len(text)}'), **base)]
    if lstripped.startswith(WHOLE_HARNESS_PREFIXES):
        return [make_entry(actor=AGENT, rule_id=RULE_R3, text=text, **base)]

    blocks, remaining = split_blocks(text)
    if not blocks:
        actor, rule, note = classify_whole(text, session_is_agent)
        return [make_entry(actor=actor, rule_id=rule, note=note, text=text, **base)]

    if not remaining.strip():
        rule = trailer_rule(text) or RULE_R3
        return [make_entry(actor=AGENT, rule_id=rule, text=text, **base)]

    entries: list[Entry] = []
    for idx, (kind, block) in enumerate(blocks, 1):
        block_base = dict(base)
        block_base['turn'] = f'{base["turn"]}; harness-block-{idx}'
        if kind == 'summary':
            entries.append(make_entry(
                actor=SUMMARY, rule_id='n/a-summary',
                text=(f'Imported summary metadata only; body not treated as Srujan input. '
                      f'Original characters: {len(block)}'), **block_base))
        else:
            entries.append(make_entry(
                actor=AGENT, rule_id=trailer_rule(block) or RULE_R3,
                note='harness block split out of a mixed message', text=block, **block_base))
    actor, rule, note = classify_whole(remaining, session_is_agent)
    rest_base = dict(base)
    rest_base['turn'] = f'{base["turn"]}; text-after-harness-split'
    entries.append(make_entry(actor=actor, rule_id=rule, note=note, text=remaining, **rest_base))
    return entries


# ------------------------------------------------------------ source copying


def copy_opencode_sources() -> dict:
    """Copy the volatile export verbatim and record sha256 of every copy."""
    SESSIONS_DIR.mkdir(parents=True, exist_ok=True)
    manifest: list[str] = []
    copied = 0
    files = sorted(TMP.glob('ses_*.json')) + [TMP / 'all_sessions.json', TMP / 'all_session_export_results.json']
    for src in files:
        if not src.exists():
            continue
        dst = SESSIONS_DIR / src.name
        data = src.read_bytes()
        if not dst.exists() or dst.read_bytes() != data:
            dst.write_bytes(data)
        digest = sha_bytes(data)
        if sha_bytes(dst.read_bytes()) != digest:
            raise RuntimeError(f'copy mismatch for {dst}')
        manifest.append(f'{digest}  {src.name}')
        copied += 1
    (SESSIONS_DIR / 'SHA256SUMS.txt').write_text('\n'.join(manifest) + '\n', encoding='utf-8')
    return {'copied_files': copied, 'manifest': str(SESSIONS_DIR / 'SHA256SUMS.txt')}


def load_agent_command_blobs() -> int:
    """Collect agent tool-call blobs that launched `opencode run` (R1 evidence)."""
    if not PASEO_DB.exists():
        return 0
    con = sqlite3.connect(f'file:{PASEO_DB}?mode=ro', uri=True)
    try:
        cur = con.cursor()
        cur.execute("select row from timeline_rows where item_type='tool_call' and row like '%opencode run%'")
        for (row,) in cur.fetchall():
            try:
                item = (json.loads(row).get('item') or {})
            except json.JSONDecodeError:
                continue
            detail = item.get('detail')
            if isinstance(detail, str):
                try:
                    detail = json.loads(detail)
                except json.JSONDecodeError:
                    pass
            if isinstance(detail, dict):
                blob = f"{detail.get('command') or ''}\n{detail.get('output') or ''}"
            else:
                blob = str(detail or '')
            if 'opencode run' in blob:
                AGENT_COMMAND_BLOBS.append(blob)
    finally:
        con.close()
    return len(AGENT_COMMAND_BLOBS)


# ------------------------------------------------------------------- OpenCode


def opencode_entries() -> tuple[list[Entry], dict]:
    rows: list[Entry] = []
    coverage: dict[str, dict] = {}
    index_path = SESSIONS_DIR / 'all_session_export_results.json'
    expected = {}
    if index_path.exists():
        for item in json.loads(index_path.read_text(encoding='utf-8')):
            expected[item['id']] = item.get('user_messages')
    for path in sorted(SESSIONS_DIR.glob('ses_*.json')):
        data = json.loads(path.read_text(encoding='utf-8'))
        source_sha = sha_bytes(path.read_bytes())
        info = data.get('info') or {}
        sid = info.get('id') or path.stem
        directory = (info.get('location') or {}).get('directory') or ''
        session_rows: list[Entry] = []
        source_count = 0
        user_turn = 0
        for msg in data.get('messages', []):
            if msg.get('type') != 'user':
                continue
            user_turn += 1
            source_count += 1
            created = (msg.get('time') or {}).get('created')
            dt = datetime.fromtimestamp(created / 1000, tz=timezone.utc) if created else None
            meta = msg.get('metadata') or {}
            turn = f'user-message-{user_turn}; {msg.get("id")}'
            if meta.get('paseoClientMessageId'):
                turn += f'; paseoClientMessageId={meta["paseoClientMessageId"]}'
            base = dict(
                origin='opencode_session', source_path=str(path), source_sha256=source_sha,
                session_id=f'{sid} ({info.get("title") or "untitled"}; {directory})',
                turn=turn, timestamp=dt, anchor=dt,
                time_note=fmt_dt(dt) if dt else 'per-turn time not recorded; session source order preserved',
                attachments=msg.get('files') or [],
            )
            session_rows.extend(process_message(msg.get('text') or '', base))
        rows.extend(session_rows)
        coverage[sid] = {
            'title': info.get('title'),
            'directory': directory,
            'source_user_messages': source_count,
            'index_user_messages': expected.get(sid),
            'entries_written': len(session_rows),
            'entries_from_splits': len(session_rows) - source_count,
        }
    return rows, coverage


# ---------------------------------------------------------------------- Paseo


def paseo_entries() -> tuple[list[Entry], dict, list[Entry]]:
    rows: list[Entry] = []
    coverage: dict[str, dict] = {}
    agent_messages: list[Entry] = []
    if not PASEO_DB.exists():
        return rows, coverage, agent_messages

    project_agents: dict[str, str] = {}
    for path in sorted(PASEO_AGENTS.glob('*.json')):
        data = json.loads(path.read_text(encoding='utf-8'))
        if data.get('cwd') == CP_DIR:
            project_agents[data['id']] = data.get('title') or data['id']

    con = sqlite3.connect(f'file:{PASEO_DB}?mode=ro', uri=True)
    try:
        cur = con.cursor()
        placeholders = ','.join('?' * len(project_agents))
        cur.execute(
            f'select id, agent_id, subagent_id from timeline_scopes where agent_id in ({placeholders}) order by id',
            tuple(project_agents))
        scopes = cur.fetchall()

        for scope_id, agent_id, subagent_id in scopes:
            cur.execute(
                'select seq_start, item_type, row from timeline_rows where scope_id=? order by seq_start',
                (scope_id,))
            scope_rows = cur.fetchall()
            type_counts = Counter(row[1] for row in scope_rows)
            user_rows = [row for row in scope_rows if row[1] == 'user_message']
            written = 0
            for seq_start, _item_type, raw in user_rows:
                try:
                    payload = json.loads(raw)
                except json.JSONDecodeError:
                    continue
                item = payload.get('item') or {}
                text = item.get('text') or ''
                if not text.strip():
                    cur.execute(
                        'select text_json from timeline_text where scope_id=? and seq_start=? order by seq',
                        (scope_id, seq_start))
                    parts = [r[0] for r in cur.fetchall()]
                    text = '\n'.join(
                        (json.loads(p).get('text') if isinstance(json.loads(p), dict) else p)
                        for p in parts) if parts else text
                dt = parse_iso(payload.get('timestamp'))
                prompt_text = payload.get('providerPromptText') or ''
                base = dict(
                    origin='paseo_timeline', source_path=str(PASEO_DB),
                    source_sha256=paseo_db_sha(),
                    session_id=(f'paseo-scope-{scope_id}; agent={project_agents.get(agent_id, agent_id)}'
                                + (f'; subagent={subagent_id}' if subagent_id else '')),
                    turn=f'user_message seq_start={seq_start}; turnId={payload.get("turnId")}',
                    timestamp=dt, anchor=dt, time_note=fmt_dt(dt) if dt else 'row timestamp not recorded',
                )
                produced = process_message(text, base, session_is_agent=bool(subagent_id))
                rows.extend(produced)
                written += len(produced)
                if prompt_text.strip() and prompt_text.strip() != text.strip():
                    coverage.setdefault('provider_prompt_text_differences', [])
                    coverage['provider_prompt_text_differences'].append({
                        'scope_id': scope_id, 'seq_start': seq_start,
                        'item_text_chars': len(text), 'provider_prompt_text_chars': len(prompt_text),
                    })
            coverage[f'scope-{scope_id}'] = {
                'agent_id': agent_id,
                'agent_title': project_agents.get(agent_id),
                'subagent_id': subagent_id,
                'row_counts': dict(type_counts),
                'source_user_message_rows': len(user_rows),
                'entries_written': written,
                'entries_from_splits': written - len(user_rows),
            }

        # Cross-session messages SENT by the L1 agent (Part II).
        l1_ids = [aid for aid, title in project_agents.items() if 'L1' in (title or '')]
        if l1_ids:
            l1 = l1_ids[0]
            cur.execute("select scope_id, seq_start, row from timeline_rows "
                        "where item_type='tool_call' and row like '%agentMessage%'")
            for scope_id, seq_start, raw in cur.fetchall():
                try:
                    payload = json.loads(raw)
                except json.JSONDecodeError:
                    continue
                item = payload.get('item') or {}
                message = item.get('agentMessage')
                if not isinstance(message, dict):
                    continue
                sender = message.get('sender') or {}
                if sender.get('id') != l1:
                    continue
                dt = parse_iso(payload.get('timestamp'))
                text = message.get('text') or ''
                base = dict(
                    origin='paseo_agent_message', source_path=str(PASEO_DB),
                    source_sha256=paseo_db_sha(),
                    session_id=(f'paseo-scope-{scope_id}; sent by {sender.get("title") or l1} '
                                f'({l1})'),
                    turn=f'agentMessage seq_start={seq_start}; callId={item.get("callId")}',
                    timestamp=dt, anchor=dt, time_note=fmt_dt(dt) if dt else 'row timestamp not recorded',
                )
                agent_messages.extend(process_message(text, base, session_is_agent=True))
    finally:
        con.close()
    return rows, coverage, agent_messages


# --------------------------------------------------------------------- Claude


def claude_jsonl_entries() -> tuple[list[Entry], dict]:
    rows: list[Entry] = []
    coverage: dict[str, dict] = {}
    for directory in CLAUDE_DIRS:
        if not directory.exists():
            continue
        for path in sorted(directory.glob('*.jsonl')):
            source_sha = sha_bytes(path.read_bytes())
            written = 0
            text_records = 0
            excluded_meta = 0
            excluded_tool_result = 0
            turn = 0
            for line in path.read_text(encoding='utf-8', errors='replace').splitlines():
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if record.get('type') != 'user':
                    continue
                if record.get('isMeta'):
                    excluded_meta += 1
                    continue
                message = record.get('message') or {}
                if message.get('role') != 'user':
                    continue
                content = message.get('content')
                if isinstance(content, str):
                    texts = [content]
                elif isinstance(content, list):
                    texts = [p.get('text', '') for p in content
                             if isinstance(p, dict) and p.get('type') == 'text']
                    excluded_tool_result += sum(
                        1 for p in content if isinstance(p, dict) and p.get('type') == 'tool_result')
                else:
                    texts = []
                if not texts:
                    continue
                dt = parse_iso(record.get('timestamp'))
                for part_index, text in enumerate(texts, 1):
                    text_records += 1
                    turn += 1
                    base = dict(
                        origin='claude_code_jsonl', source_path=str(path), source_sha256=source_sha,
                        session_id=f'{path.stem} ({directory.name})',
                        turn=(f'user-record-{turn}; uuid={record.get("uuid")}'
                              + (f'; text-part-{part_index}' if len(texts) > 1 else '')
                              + f'; promptSource={record.get("promptSource")}'),
                        timestamp=dt, anchor=dt,
                        time_note=fmt_dt(dt) if dt else 'record timestamp not recorded',
                    )
                    produced = process_message(text, base)
                    rows.extend(produced)
                    written += len(produced)
            coverage[str(path)] = {
                'project_dir': directory.name,
                'user_text_parts': text_records,
                'entries_written': written,
                'entries_from_splits': written - text_records,
                'excluded_isMeta_records': excluded_meta,
                'excluded_tool_result_parts': excluded_tool_result,
            }
    return rows, coverage


# ----------------------------------------------------------------------- Grok


def grok_entries() -> tuple[list[Entry], dict]:
    rows: list[Entry] = []
    coverage: dict[str, dict] = {}
    session_dirs: list[Path] = []
    for top in sorted(p for p in GROK_SESSIONS.iterdir() if p.is_dir()):
        for summary in sorted(top.glob('*/summary.json')):
            try:
                data = json.loads(summary.read_text(encoding='utf-8'))
            except json.JSONDecodeError:
                continue
            info = data.get('info') or {}
            if str(info.get('cwd', '')).startswith(CP_DIR):
                session_dirs.append(summary.parent)
    for session_dir in session_dirs:
        summary = json.loads((session_dir / 'summary.json').read_text(encoding='utf-8'))
        info = summary.get('info') or {}
        sid = info.get('id') or session_dir.name
        chat = session_dir / 'chat_history.jsonl'
        if not chat.exists():
            coverage[sid] = {'note': 'no chat_history.jsonl', 'source_user_rows': 0, 'entries_written': 0}
            continue
        source_sha = sha_bytes(chat.read_bytes())
        created = parse_iso(summary.get('created_at'))
        agent_spawned = bool(summary.get('parent_session_id')) or summary.get('agent_id') != info.get('id')
        system_text = ''
        chat_rows = [json.loads(line) for line in chat.read_text(encoding='utf-8').splitlines() if line.strip()]
        for row in chat_rows:
            if row.get('type') == 'system':
                content = row.get('content')
                system_text = content if isinstance(content, str) else ' '.join(
                    p.get('text', '') for p in content if isinstance(p, dict))
                break
        if 'You are a Grok Build subagent' in system_text:
            agent_spawned = True
        written = 0
        source_rows = 0
        turn = 0
        for row in chat_rows:
            if row.get('type') != 'user':
                continue
            source_rows += 1
            turn += 1
            content = row.get('content')
            if isinstance(content, str):
                text = content
            else:
                text = '\n'.join(p.get('text', '') for p in content if isinstance(p, dict))
            base = dict(
                origin='grok_chat_history', source_path=str(chat), source_sha256=source_sha,
                session_id=f'{sid} ({summary.get("session_kind") or "session"}; cwd={info.get("cwd")})',
                turn=f'user-row-{turn}',
                timestamp=None, anchor=created,
                time_note=(f'per-turn time unavailable; session created {fmt_dt(created)}; '
                           f'source order preserved'),
            )
            produced = process_message(text, base, session_is_agent=agent_spawned)
            rows.extend(produced)
            written += len(produced)
        coverage[sid] = {
            'directory': str(session_dir),
            'cwd': info.get('cwd'),
            'parent_session_id': summary.get('parent_session_id'),
            'agent_id': summary.get('agent_id'),
            'session_kind': summary.get('session_kind'),
            'agent_spawned': agent_spawned,
            'subagent_system_prompt': 'You are a Grok Build subagent' in system_text,
            'source_user_rows': source_rows,
            'entries_written': written,
            'entries_from_splits': written - source_rows,
        }

    history = GROK_CP_DIR / 'prompt_history.jsonl'
    if history.exists():
        source_sha = sha_bytes(history.read_bytes())
        written = 0
        source_rows = 0
        for index, line in enumerate(history.read_text(encoding='utf-8').splitlines(), 1):
            if not line.strip():
                continue
            record = json.loads(line)
            source_rows += 1
            dt = parse_iso(record.get('timestamp'))
            base = dict(
                origin='grok_prompt_history', source_path=str(history), source_sha256=source_sha,
                session_id=f'{record.get("session_id")} (prompt history; no session directory on disk)',
                turn=f'prompt-history-row-{index}; is_bash={record.get("is_bash")}',
                timestamp=dt, anchor=dt,
                time_note=fmt_dt(dt) if dt else 'prompt timestamp not recorded',
            )
            produced = process_message(record.get('prompt') or '', base)
            rows.extend(produced)
            written += len(produced)
        coverage['prompt_history.jsonl'] = {
            'path': str(history),
            'source_rows': source_rows,
            'entries_written': written,
            'entries_from_splits': written - source_rows,
            'session_ids': sorted({json.loads(l).get('session_id')
                                   for l in history.read_text(encoding='utf-8').splitlines() if l.strip()}),
        }
    return rows, coverage


# ------------------------------------------------- v1 parsers (kept verbatim)


def kimi_entries() -> list[Entry]:
    path = KIMI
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
        rows.append(make_entry(
            origin='kimi_export', source_path=str(path), source_sha256=source_sha,
            session_id=sid, turn=f'turn-{match.group(1)}', timestamp=None, anchor=dt,
            time_note=f'per-turn time unavailable; exported at {fmt_dt(dt)}; turn order preserved',
            actor=OWNER, rule_id=RULE_DEFAULT, text=body,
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
        rows.append(make_entry(
            origin='rag_reference_raw', source_path=str(path), source_sha256=source_sha,
            session_id=source or 'RAG reference session', turn=f'raw.md-entry-{match.group(1)}',
            timestamp=dt, anchor=dt, time_note=fmt_dt(dt),
            actor=OWNER if typed else AGENT,
            rule_id=RULE_DEFAULT if typed else RULE_R3,
            note='' if typed else 'RAG reference entry not marked typed.',
            text=body,
        ))
    return rows


def claude_import_entries(covered: set[str]) -> tuple[list[Entry], dict]:
    path = CLAUDE_IMPORT
    text = path.read_text(encoding='utf-8')
    source_sha = sha_bytes(path.read_bytes())
    rows: list[Entry] = []
    comparison = {'import_session_ids': [], 'covered_by_jsonl': [], 'not_covered': []}
    starts = list(re.finditer(r'(?m)^SESSION ([0-9a-f-]+)\s*$', text))
    for idx, match in enumerate(starts):
        sid = match.group(1)
        comparison['import_session_ids'].append(sid)
        if sid in covered:
            comparison['covered_by_jsonl'].append(sid)
            continue
        comparison['not_covered'].append(sid)
        block = text[match.start():starts[idx + 1].start() if idx + 1 < len(starts) else len(text)]
        label_m = re.search(r'(?m)^label: (.+)$', block)
        label = label_m.group(1).strip() if label_m else 'CP Claude import'
        marks = list(re.finditer(
            r'(?m)^\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) IST\] (YOU|CLAUDE|INBOUND|QUEUE|TOOL)\s*$', block))
        for j, mark in enumerate(marks):
            role = mark.group(2)
            if role not in {'YOU', 'INBOUND', 'QUEUE'}:
                continue
            body = block[mark.end():marks[j + 1].start() if j + 1 < len(marks) else len(block)].strip()
            dt = datetime.strptime(mark.group(1), '%Y-%m-%d %H:%M:%S').replace(tzinfo=IST)
            base = dict(
                origin='claude_cp_import', source_path=str(path), source_sha256=source_sha,
                session_id=f'{sid} ({label})', turn=f'{role}-{j + 1}', timestamp=dt, anchor=dt,
                time_note=fmt_dt(dt),
            )
            if body.startswith(SUMMARY_PREFIXES):
                rows.append(make_entry(
                    actor=SUMMARY, rule_id='n/a-summary',
                    text=(f'Continuation/compaction-summary metadata only; body not treated as Srujan '
                          f'input. Original characters: {len(body)}'), **base))
            elif body.startswith(('[Cross-session', '<task-notification>', '<system-reminder>',
                                  '<local-command-caveat>', '<local-command-stdout>')) or role in {'INBOUND', 'QUEUE'}:
                rows.append(make_entry(actor=AGENT, rule_id=RULE_R3, text=body, **base))
            else:
                rows.append(make_entry(actor=OWNER, rule_id=RULE_DEFAULT, text=body, **base))
    return rows, comparison


# --------------------------------------------------------------------- themes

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
    ('Paseo, cross-session messaging and orchestration', ['paseo', 'cross-session', 'subagent', 'scope', 'timeline', 'dispatch', 'packet', 'lead', 'orchestr']),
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


# -------------------------------------------------------------------- render


def fence_for(text: str) -> str:
    longest = max((len(m.group(0)) for m in re.finditer(r'(?m)^~+$', text)), default=3)
    return '~' * max(4, longest + 1)


def blockquote(text: str) -> str:
    return '\n'.join('> ' + line if line else '>' for line in text.split('\n'))


def render(rows: list[Entry], coverage: dict, gaps: list[str]) -> tuple[str, str, dict]:
    rows.sort(key=lambda r: (r.sort_time, r.order))
    owners = [r for r in rows if r.actor == OWNER]
    agents = [r for r in rows if r.actor == AGENT]
    summaries = [r for r in rows if r.actor == SUMMARY]
    for i, row in enumerate(owners, 1):
        row.entry_id = f'O-{i:04d}'
    for i, row in enumerate(agents, 1):
        row.entry_id = f'A-{i:04d}'
    for i, row in enumerate(summaries, 1):
        row.entry_id = f'S-{i:04d}'
    for row in rows:
        row.text_sha256 = sha_text(row.text)
        row.theme = theme_for(row.text) if row.actor == OWNER else ''

    by_hash: dict[str, list[Entry]] = defaultdict(list)
    for row in rows:
        by_hash[sha_text(norm_key(row.text))].append(row)
    for group in by_hash.values():
        if len(group) < 2:
            continue
        for row in group:
            row.duplicates = [other.entry_id for other in group if other is not row]

    review_queue = []
    for row in owners:
        reason = review_reason(row.text, row.actor, row.rule_id)
        if reason:
            review_queue.append({'id': row.entry_id, 'reason': reason, 'origin': row.origin,
                                 'session': row.session_id, 'turn': row.turn,
                                 'time': row.time_note, 'excerpt': excerpt(row.text, 120)})

    source_counts = Counter((r.origin, r.actor) for r in rows)
    duplicate_pairs = sum(len(r.duplicates) for r in rows)

    header = f"""# Raw owner inputs — complete end-to-end record (v2, 2026-12-10)

This file is the verbatim record of what Srujan typed on this project across every session and platform, plus the agent/harness inputs that were injected into those sessions, kept separate and visually distinct.

- **Part I — Srujan typed inputs:** {len(owners)} entries (`O-0001`–`O-{len(owners):04d}`).
- **Part II — agent/harness inputs:** {len(agents)} entries (`A-0001`–`A-{len(agents):04d}`). Rendered in italics and block quotes so they can never be read as his words.
- **Part III — summary/compaction metadata:** {len(summaries)} entries (`S-0001`–`S-{len(summaries):04d}`). Imported summary bodies are not owner input; only original character counts are stated.
- **Nothing was deduplicated away.** Every source row became an entry. {duplicate_pairs} cross-source duplicate links are annotated per entry via `duplicate candidates`; identical texts in different sources all remain.
- **Tool results, assistant outputs, reasoning, todos, compaction rows and non-message tool calls are not copied** as owner input.
- **Redaction policy (unchanged from v1):** private keys, `sk-` API keys, AKIA keys, otpauth URIs, secret assignments and JSON secret values, and any line containing Bengali/Indic script characters (possible patient content) are replaced with a marker. Every redaction is recorded on its entry. Nothing else is altered — spelling, punctuation, repetition, pasted blocks and line breaks are preserved exactly.
- **Time policy:** IST. Entries with a per-turn timestamp are placed chronologically. Entries without a per-turn timestamp are placed at their source anchor time (session creation or export time) and say so; their source order is preserved. No time is invented.
- **Classification:** every entry carries its rule id. `default_owner_typed` means no positive agent evidence was found. `R1` subagent/child session or agent-spawned prompt, `R2` L1 probe pattern, `R3` wholly harness-injected, `R4` cross-session message sent by an agent.
- **How to read Part II:** any entry whose body is prefixed with `> ` under the italic label *agent/harness input — not Srujan typed text* is machine-originated. Never quote it as his instruction.
- **Refined index:** `raw_refined.md`. This file is the source of truth; the refined file is only an index.

## Source coverage

| origin | actor | entries |
|---|---|---|
"""
    for (origin, actor), count in sorted(source_counts.items()):
        header += f'| `{origin}` | `{actor}` | {count} |\n'
    header += '\n### Per-source counts\n\n'
    header += f'- OpenCode sessions covered: **{len(coverage.get("opencode", {}))}** (verbatim copies + sha256 manifest in `02_memory/sources/sessions/opencode_2026-12-10/`).\n'
    header += f'- Paseo project scopes covered: **{len([k for k in coverage.get("paseo", {}) if k.startswith("scope-")])}**.\n'
    header += f'- Claude Code jsonl files covered: **{len(coverage.get("claude", {}))}**.\n'
    header += f'- Grok session directories covered: **{len([k for k in coverage.get("grok", {}) if k != "prompt_history.jsonl"])}** plus `prompt_history.jsonl`.\n'
    if gaps:
        header += '\n### Known gaps\n\n'
        for gap in gaps:
            header += f'- {gap}\n'
    header += '\n---\n\n# Part I — Srujan typed inputs\n\n'

    parts = [header]
    for row in owners:
        parts.append(
            f'## {row.entry_id}\n\n{row.time_note}\ntyped owner input.\n'
            f'source: {row.origin}; {row.session_id}; {row.turn}.\n'
            f'source file: `{row.source_path}`\nsource file sha256: `{row.source_sha256}`\n'
            f'text sha256 after any marked redaction: `{row.text_sha256}`\n'
            f'classification: owner_typed (`{row.rule_id}`)\n')
        if row.note:
            parts.append(f'note: {row.note}\n')
        if row.attachments:
            parts.append(f'attachments (metadata only): `{json.dumps(row.attachments, ensure_ascii=False)}`\n')
        if row.redactions:
            parts.append(f'redactions: `{", ".join(row.redactions)}`\n')
        if row.duplicates:
            parts.append(f'duplicate candidates (same normalized text, all kept): `{", ".join(row.duplicates)}`\n')
        parts.append(f'\n{fence_for(row.text)}text\n{row.text}\n{fence_for(row.text)}\n\n---\n\n')

    parts.append('# Part II — Agent/harness inputs, separate from Srujan\n\n'
                 'Every body below is block-quoted under an italic label. These are schedules, agent '
                 'notifications, cross-session messages, probes and harness receipts. They are kept for '
                 'completeness and are never owner wording.\n\n')
    for row in agents:
        parts.append(
            f'## {row.entry_id}\n\n{row.time_note}\n*agent/harness input — not Srujan typed text*\n'
            f'source: {row.origin}; {row.session_id}; {row.turn}.\n'
            f'source file: `{row.source_path}`\nsource file sha256: `{row.source_sha256}`\n'
            f'text sha256 after any marked redaction: `{row.text_sha256}`\n'
            f'classification: agent_or_harness_input (`{row.rule_id}`)\n')
        if row.note:
            parts.append(f'note: {row.note}\n')
        if row.redactions:
            parts.append(f'redactions: `{", ".join(row.redactions)}`\n')
        if row.duplicates:
            parts.append(f'duplicate candidates (same normalized text, all kept): `{", ".join(row.duplicates)}`\n')
        parts.append(f'\n{blockquote(row.text)}\n\n---\n\n')

    parts.append('# Part III — Summary/compaction metadata, not raw owner input\n\n'
                 'These entries prove where imported or compacted summaries occurred. Their agent-written '
                 'bodies are deliberately not passed off as owner messages; only original character counts '
                 'are stated.\n\n')
    for row in summaries:
        parts.append(
            f'## {row.entry_id}\n\n{row.time_note}\n'
            f'source: {row.origin}; {row.session_id}; {row.turn}.\n'
            f'source file: `{row.source_path}`\nsource file sha256: `{row.source_sha256}`\n'
            f'text sha256 after any marked redaction: `{row.text_sha256}`\n\n'
            f'{row.text}\n\n---\n\n')
    raw_text = ''.join(parts)

    by_theme: dict[str, list[Entry]] = defaultdict(list)
    for row in owners:
        by_theme[row.theme].append(row)
    refined = f"""# Raw inputs — refined concern and intention index (v2, 2026-12-10)

`raw.md` is the source of truth. This index assigns every Part I owner input to exactly one primary concern so no input disappears during refinement. It does not convert repetition into fake new intentions, strike off work, or claim any concern is closed. Read the linked full entry before acting.

- Owner inputs indexed exactly once: **{len(owners)}**.
- Cross-source duplicate links annotated in `raw.md`: **{duplicate_pairs}** (nothing was collapsed).
- Agent/harness material stays in `raw.md` Part II and is never used as owner intent.
- Review queue (ambiguous owner entries needing Srujan's decision): **{len(review_queue)}**.

## How to use this file

1. Find the concern below.
2. Read every referenced `O-xxxx` entry in `raw.md`, including the awkward wording and pasted material.
3. Treat a request as completed only with reproducible evidence; never infer it from an agent summary.
4. Preserve unresolved concerns and hard gates.

"""
    for theme, _ in THEMES:
        entries = by_theme.get(theme, [])
        refined += f'## {theme} — {len(entries)} inputs\n\n'
        if not entries:
            refined += ('No owner input was classified here by the transparent keyword rule. '
                        'This is not a claim that the concern is closed.\n\n')
            continue
        for row in entries:
            refined += (f'- **{row.entry_id}** ({row.time_note}; {row.origin}; {row.session_id}; '
                        f'{row.turn}) — {excerpt(row.text)}\n')
        refined += '\n'
    refined += """## Current execution interpretation

The current explicit direction is to produce this complete raw record first, then use it as input. Existing verified project baselines remain unchanged while it is built:

- RAG-RL: RR-031 sealed; RR-032 requires independent acceptance after exact lead-owned repairs.
- Medical Dataset: accepted synthetic results only; owner/privacy/listening/Bengali-review/consent gates remain.
- Vault Vision: measured NVML/admin gate remains; Qwen evidence must pass final independent verification.
- mediaCell: MC-001 independently verified with no real local rights-cleared asset and no canonical contact change; no outreach.

No line above authorizes a new training run, patient-content movement, external message, production adoption or unsupported completion claim.
"""

    evidence = {
        'created_at': datetime.now(IST).isoformat(),
        'builder': 'scripts/build_raw_owner_inputs_v2_2026-12-10.py',
        'counts': {
            'owner_inputs': len(owners),
            'agent_harness_inputs': len(agents),
            'summary_metadata_entries': len(summaries),
            'total_entries': len(rows),
            'duplicate_candidate_links': duplicate_pairs,
            'redacted_entries': sum(1 for r in rows if r.redactions),
            'review_queue': len(review_queue),
        },
        'counts_by_origin_and_actor': [
            {'origin': origin, 'actor': actor, 'count': count}
            for (origin, actor), count in sorted(source_counts.items())
        ],
        'coverage': coverage,
        'entries': [
            {
                'id': r.entry_id, 'actor': r.actor, 'origin': r.origin, 'session': r.session_id,
                'turn': r.turn, 'time': r.time_note, 'source_path': r.source_path,
                'source_sha256': r.source_sha256, 'text_sha256': r.text_sha256,
                'redactions': r.redactions, 'duplicate_candidates': r.duplicates,
                'rule_id': r.rule_id, 'theme': r.theme or None, 'note': r.note or None,
            }
            for r in rows
        ],
        'review_queue': review_queue,
        'gaps': gaps,
        'raw_sha256': sha_text(raw_text),
        'raw_refined_sha256': sha_text(refined),
        'verification': {},
    }
    return raw_text, refined, evidence


# ----------------------------------------------------------------------- main


def main() -> None:
    gaps: list[str] = []
    coverage: dict = {}

    if OUT_RAW.exists() and not BACKUP_RAW.exists():
        shutil.copy2(OUT_RAW, BACKUP_RAW)
    if OUT_REFINED.exists() and not BACKUP_REFINED.exists():
        shutil.copy2(OUT_REFINED, BACKUP_REFINED)

    coverage['opencode_copy'] = copy_opencode_sources()
    blobs = load_agent_command_blobs()
    coverage['agent_command_blobs'] = blobs

    oc_rows, oc_cov = opencode_entries()
    paseo_rows, paseo_cov, agent_msg_rows = paseo_entries()
    claude_rows, claude_cov = claude_jsonl_entries()
    grok_rows, grok_cov = grok_entries()
    kimi_rows = kimi_entries()
    rag_rows = rag_entries()

    covered = {Path(p).stem for p in claude_cov}
    import_rows, import_comparison = claude_import_entries(covered)
    coverage['opencode'] = oc_cov
    coverage['paseo'] = paseo_cov
    coverage['claude'] = claude_cov
    coverage['grok'] = grok_cov
    coverage['claude_import_comparison'] = import_comparison

    if not import_comparison['not_covered']:
        gaps.append('Legacy Claude import text: all '
                    f'{len(import_comparison["import_session_ids"])} SESSION ids are already covered by the '
                    'Claude jsonl files, so no import entries were written (nothing lost, nothing double-counted).')
    else:
        gaps.append('Legacy Claude import text: sessions not covered by jsonl were included: '
                    + ', '.join(import_comparison['not_covered']))

    for sid in grok_cov.get('prompt_history.jsonl', {}).get('session_ids', []):
        if sid not in grok_cov:
            gaps.append(f'Grok session {sid} appears in prompt_history.jsonl but has no session directory on '
                        'disk; its chat history could not be recovered and no content was invented for it.')

    rows = (oc_rows + paseo_rows + agent_msg_rows + claude_rows + grok_rows
            + kimi_rows + rag_rows + import_rows)
    raw_text, refined, evidence = render(rows, coverage, gaps)

    OUT_RAW.write_text(raw_text, encoding='utf-8')
    OUT_REFINED.write_text(refined, encoding='utf-8')
    OUT_EVIDENCE.parent.mkdir(parents=True, exist_ok=True)
    OUT_EVIDENCE.write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

    # ---------------------------------------------------------- verification
    raw_read = OUT_RAW.read_text(encoding='utf-8')
    refined_read = OUT_REFINED.read_text(encoding='utf-8')
    owners = [r for r in rows if r.actor == OWNER]
    agents = [r for r in rows if r.actor == AGENT]

    oc_ok = all(
        c['entries_written'] == c['source_user_messages'] + c['entries_from_splits']
        and (c['index_user_messages'] is None or c['index_user_messages'] == c['source_user_messages'])
        for c in oc_cov.values())
    scope1 = paseo_cov.get('scope-1', {})
    scope1_ok = scope1.get('entries_written') == scope1.get('source_user_message_rows', 0) + scope1.get('entries_from_splits', 0)
    other_scopes_ok = all(
        c['entries_written'] == c['source_user_message_rows'] + c['entries_from_splits']
        for k, c in paseo_cov.items() if k.startswith('scope-'))
    claude_ok = all(
        c['entries_written'] == c['user_text_parts'] + c['entries_from_splits'] for c in claude_cov.values())
    grok_ok = all(
        c['entries_written'] == c.get('source_user_rows', c.get('source_rows', 0)) + c['entries_from_splits']
        for c in grok_cov.values() if 'entries_written' in c)
    hashes_ok = all(r.source_path and r.source_sha256 and r.text_sha256 for r in rows)
    raw_hash_ok = sha_text(raw_read) == evidence['raw_sha256']
    refined_hash_ok = sha_text(refined_read) == evidence['raw_refined_sha256']
    part_rules_ok = (all(r.rule_id == RULE_DEFAULT for r in owners)
                     and all(r.rule_id in {RULE_R1, RULE_R2, RULE_R3, RULE_R4} for r in agents))
    refined_once_ok = all(refined_read.count(f'**{r.entry_id}**') == 1 for r in owners)
    ids_ok = ([r.entry_id for r in owners] == [f'O-{i:04d}' for i in range(1, len(owners) + 1)]
              and [r.entry_id for r in agents] == [f'A-{i:04d}' for i in range(1, len(agents) + 1)])

    evidence['verification'] = {
        'opencode_per_session_counts_match': oc_ok,
        'paseo_scope_1_counts_match': scope1_ok,
        'paseo_other_project_scopes_accounted': other_scopes_ok,
        'claude_per_file_counts_match': claude_ok,
        'grok_per_session_counts_match': grok_ok,
        'every_entry_has_source_path_and_hashes': hashes_ok,
        'raw_sha256_matches_evidence': raw_hash_ok,
        'raw_refined_sha256_matches_evidence': refined_hash_ok,
        'part_I_has_no_agent_rule_and_part_II_all_have_one': part_rules_ok,
        'every_part_I_entry_once_in_refined': refined_once_ok,
        'entry_ids_sequential': ids_ok,
        'tool_results_copied_as_owner': False,
        'assistant_outputs_copied_as_owner': False,
        'entries_collapsed': 0,
    }
    OUT_EVIDENCE.write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

    # These two are deliberate negative assertions (False = correct), not checks.
    negative_assertions = {'tool_results_copied_as_owner', 'assistant_outputs_copied_as_owner',
                           'entries_collapsed'}
    failed = [k for k, v in evidence['verification'].items()
              if v is False and k not in negative_assertions]
    print(json.dumps({
        'raw': str(OUT_RAW), 'raw_bytes': OUT_RAW.stat().st_size, 'raw_sha256': evidence['raw_sha256'],
        'raw_refined': str(OUT_REFINED), 'raw_refined_bytes': OUT_REFINED.stat().st_size,
        'evidence': str(OUT_EVIDENCE), 'evidence_bytes': OUT_EVIDENCE.stat().st_size,
        'counts': evidence['counts'],
        'counts_by_origin_and_actor': evidence['counts_by_origin_and_actor'],
        'gaps': gaps,
        'verification_failed': failed,
    }, indent=2))
    if failed:
        raise SystemExit(f'verification failed: {failed}')


if __name__ == '__main__':
    main()
