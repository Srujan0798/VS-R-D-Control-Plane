#!/usr/bin/env python3
"""Refresh the V4 live agent registry/dashboard from the real Paseo CLI."""
from __future__ import annotations
import collections
import datetime as dt
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path('/Users/srujansai/Desktop/VS R&D CP')
OUT_JSON = ROOT / '04_dispatch/AGENT_RUNTIME_REGISTRY.json'
OUT_MD = ROOT / '04_dispatch/AGENT_RUNTIME_DASHBOARD.md'
PROJECTS = ['zee_theme_a', 'zee_theme_b', 'medical_dataset', 'mediacell']


def infer_project(agent):
    labels = agent.get('labels') or {}
    project = str(labels.get('project', '')).lower()
    component = str(labels.get('component', '')).lower()
    lane = str(labels.get('lane', '')).lower()
    theme = str(labels.get('theme', '')).lower()
    if project == 'zee' and ('theme_a' in component or theme == 'a'):
        return 'zee_theme_a'
    if project == 'zee' and ('theme_b' in component or theme == 'b'):
        return 'zee_theme_b'
    if 'theme_a' in component or 'theme_a' in lane or theme == 'a':
        return 'zee_theme_a'
    if 'theme_b' in component or 'theme_b' in lane or theme == 'b':
        return 'zee_theme_b'
    if project in PROJECTS:
        return project
    text = ' '.join(str(agent.get(k, '')) for k in ('name', 'cwd')).lower()
    normalized = text.replace('_', ' ').replace('-', ' ')
    if 'zee a' in normalized or 'theme a' in normalized:
        return 'zee_theme_a'
    if 'zee b' in normalized or 'theme b' in normalized:
        return 'zee_theme_b'
    if 'mediacell' in text or 'mc7-' in text or 'mc-2026' in text or lane == 'mediacell':
        return 'mediacell'
    if 'med dataset' in text or 'medical' in text or lane.startswith('medical'):
        return 'medical_dataset'
    return 'control_plane'


def infer_level(agent):
    labels = agent.get('labels') or {}
    level = str(labels.get('level', '')).lower()
    if level in {'l2', 'l1', 'l0'}:
        return level
    if level in {'worker', 'reviewer', 'w1', 'w2', 'w3', 'w4'}:
        return 'worker'
    name = agent.get('name', '').lower()
    if 'vs-l2-orchestrator' in name:
        return 'l2'
    if 'l1' in name:
        return 'l1'
    if 'l0' in name or 'coordinator' in name:
        return 'l0'
    return 'worker'


def main():
    proc = subprocess.run(['paseo', 'agent', 'ls', '--json'], check=True, capture_output=True, text=True)
    agents_raw = json.loads(proc.stdout)
    now = dt.datetime.now().astimezone()
    agents = []
    for a in agents_raw:
        labels = a.get('labels') or {}
        project = infer_project(a)
        level = infer_level(a)
        task = labels.get('lane') or labels.get('role') or labels.get('packet') or labels.get('stage') or a.get('name')
        supervisor = labels.get('operational_parent') or labels.get('paseo.parent-agent-id')
        recovery = labels.get('replaces') or labels.get('route_failover')
        agents.append({
            'agent_id': a['id'],
            'name': a.get('name'),
            'project': project,
            'level': level,
            'provider_model': a.get('provider'),
            'thinking': a.get('thinking'),
            'current_task': task,
            'status': a.get('status'),
            'supervisor_agent_id': supervisor,
            'last_activity': a.get('updatedAt'),
            'last_checkpoint': labels.get('checkpoint') or labels.get('last_checkpoint'),
            'workspace_id': a.get('workspaceId'),
            'workspace_cwd': a.get('cwd'),
            'reported_output_evidence': labels.get('final_return') or labels.get('return') or labels.get('output'),
            'packet': labels.get('packet'),
            'recovery_or_replacement_history': recovery,
            'waiting_on': a.get('waitingOn'),
            'requires_attention': a.get('requiresAttention'),
            'attention_reason': a.get('attentionReason'),
            'labels': labels,
        })
    running = [a for a in agents if a['status'] == 'running']
    summary = {'running_total': len(running), 'by_status': dict(collections.Counter(a['status'] for a in agents)), 'cells': {}}
    for project in PROJECTS:
        pa = [a for a in running if a['project'] == project]
        l1 = [a for a in pa if a['level'] == 'l1']
        l0 = [a for a in pa if a['level'] == 'l0']
        workers = [a for a in pa if a['level'] == 'worker']
        summary['cells'][project] = {
            'active_l1': len(l1), 'active_l0': len(l0), 'active_workers': len(workers),
            'minimum_1_plus_1_plus_3_met': bool(l1 and l0 and len(workers) >= 3),
            'preferred_1_plus_1_plus_4_met': bool(l1 and l0 and len(workers) >= 4),
            'active_agent_ids': [a['agent_id'] for a in pa],
        }
    failed = [a for a in agents if a['status'] == 'error']
    summary['error_total'] = len(failed)
    summary['running_l2'] = sum(a['level'] == 'l2' and a['project'] == 'control_plane' for a in running)
    summary['running_l1'] = sum(a['level'] == 'l1' for a in running)
    summary['running_l0'] = sum(a['level'] == 'l0' for a in running)
    summary['running_workers'] = sum(a['level'] == 'worker' for a in running)
    registry = {
        'schema': 'vs_rdcp_agent_runtime_registry_v1',
        'generated_at': now.isoformat(),
        'source': 'paseo agent ls --json (actual runtime; no fabricated heartbeats)',
        'summary': summary,
        'agents': sorted(agents, key=lambda a: (a['project'], a['level'], a['name'] or '')),
    }
    raw_json = json.dumps(registry, indent=2, ensure_ascii=False) + '\n'
    OUT_JSON.write_text(raw_json)
    lines = [
        '# LIVE AGENT RUNTIME DASHBOARD (V6 visible-execution board)', '',
        f'Generated: `{now.isoformat()}`',
        'Source: `paseo agent ls --json` — actual runtime, not a static assignment claim.', '',
        f"**Running: {summary['running_total']}** | L2 {summary['running_l2']} | L1 {summary['running_l1']} | L0 {summary['running_l0']} | workers {summary['running_workers']} | error/history {summary['error_total']}", '',
        '## Active cell checks', '',
        '| Project | Active L1 | Active L0 | Active workers | Minimum (1+1+3) | Preferred (1+1+4) |',
        '|---|---:|---:|---:|---|---|',
    ]
    for project, cell in summary['cells'].items():
        lines.append(f"| {project} | {cell['active_l1']} | {cell['active_l0']} | {cell['active_workers']} | {'PASS' if cell['minimum_1_plus_1_plus_3_met'] else 'GAP'} | {'PASS' if cell['preferred_1_plus_1_plus_4_met'] else 'GAP'} |")
    lines += ['', '## Running agents', '',
              '| Agent | Project | Level | Model | Current task | Supervisor | Last activity |',
              '|---|---|---|---|---|---|---|']
    for a in sorted(running, key=lambda a: (a['project'], a['level'], a['name'] or '')):
        lines.append(f"| `{a['agent_id'][:8]}` {a['name']} | {a['project']} | {a['level']} | `{a['provider_model']}` | {a['current_task']} | `{str(a['supervisor_agent_id'])[:8]}` | {a['last_activity']} |")
    lines += ['', '## Evidence boundary', '',
              'Running status comes from Paseo. `last_checkpoint` is null unless the agent explicitly supplies one. `workspace_cwd` is an execution location, not proof of an output artifact. Project deliverables require separate file/test verification.', '']
    OUT_MD.write_text('\n'.join(lines))
    print(json.dumps({'registry': str(OUT_JSON), 'dashboard': str(OUT_MD), 'sha256': hashlib.sha256(raw_json.encode()).hexdigest(), 'summary': summary}, indent=2))

if __name__ == '__main__':
    main()
