"""Build the v2.0 VS-RDCP operating archive from an explicit safe allowlist.

Standard library only. No downloads, moves, deletes, patient data, credentials,
raw recordings, WhatsApp exports, datasets, private directories or whole repos.
"""
from __future__ import annotations

import hashlib
import json
import re
import zipfile
from datetime import datetime
from pathlib import Path

ROOT = Path('/Users/srujansai/Desktop/VS R&D CP')
RAGRL = Path('/Users/srujansai/Desktop/RAGRL')
OUT = ROOT / 'VS-RDCP-OPERATING-2026-12-10.zip'
REQUIRED_RR031 = ROOT / '05_returns/rag_rl/RR-2026-12-09-031_return.md'
TEXT_SUFFIXES = {'.md', '.txt', '.json', '.jsonl', '.yaml', '.yml', '.csv', '.tsv'}
FORBIDDEN_PARTS = {
    '.git', '.ecc', '.claude', '.agents', '.playwright-mcp', 'node_modules',
    '.ssh', 'private', 'datasets', 'recordings', 'whatsapp', 'SEND_TO_VINAY',
    'VINAY_EMAIL_PACKAGE', '_originals_received_2026-12-03', '_staging_2026-12-07',
}
SECRET_PATTERNS = [
    re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
    re.compile(r'\bsk-[A-Za-z0-9_-]{20,}\b'),
    re.compile(r'\b(?:api[_-]?key|access[_-]?token|secret[_-]?key)\s*[:=]\s*["\']?[A-Za-z0-9_/-]{24,}', re.I),
]
BENGALI = re.compile(r'[\u0980-\u09ff]')
# This packet contains OCR confusion pairs, not medical content. Keep the
# privacy guard active everywhere else, including every non-medical path.
INDIC_OCR_ANALYSIS_ALLOWLIST = {'04_dispatch/outbox/VV-2026-12-06-008.json'}


def files_under(relative: str, suffixes: set[str]) -> list[Path]:
    base = ROOT / relative
    if base.is_file():
        return [base] if base.suffix in suffixes else []
    return sorted(p for p in base.rglob('*') if p.is_file() and p.suffix in suffixes)


def collect() -> list[tuple[Path, str]]:
    selected: list[tuple[Path, str]] = []
    for name in ['AGENTS.md', 'README.md', '00_START_HERE.md', 'VS-RDCP-FINAL-HANDOFF.md']:
        selected.append((ROOT / name, name))
    for directory, suffixes in [
        ('00_governance', {'.md'}),
        ('01_portfolio', {'.md', '.yaml', '.yml'}),
        ('02_memory/events', {'.json'}),
        ('03_call_ingestion', {'.md'}),
        ('04_dispatch', {'.md', '.json', '.jsonl'}),
        ('09_hack7_adaptation', {'.md'}),
        ('research_notes/evals', {'.md', '.json'}),
        ('research_notes/intention_review', {'.md'}),
        ('02_memory/sources/transcripts/provided/2026-12-09', {'.md', '.txt', '.json'}),
    ]:
        for path in files_under(directory, suffixes):
            selected.append((path, path.relative_to(ROOT).as_posix()))
    for name in ['02_memory/memory_change_log.md']:
        selected.append((ROOT / name, name))
    for name in [
        '02_memory/knowledge/TIMELINE.md',
        '02_memory/knowledge/VINAY_WORKING_STYLE.md',
        '02_memory/knowledge/CALL_ACCESS_AND_DELIVERY_WORKFLOW_2026-12-08.md',
        '02_memory/knowledge/calls/CALL_REGISTER.md',
        '02_memory/knowledge/calls/CALLS_SYNTHESIS.md',
    ]:
        selected.append((ROOT / name, name))
    for name in [
        '05_returns/rag_rl/RR-2026-12-08-027_return.md',
        '05_returns/rag_rl/RR-2026-12-08-028_return.md',
        '05_returns/rag_rl/RR-2026-12-09-029_return.md',
        '05_returns/rag_rl/RR-2026-12-09-030_return.md',
        '05_returns/rag_rl/RR-2026-12-09-030_C_review.md',
        '05_returns/rag_rl/RR-2026-12-09-031_return.md',
        '05_returns/rag_rl/RR-2026-12-09-031_A_sources.md',
        '05_returns/rag_rl/RR-2026-12-09-031_A_sources.json',
        '05_returns/rag_rl/RR-2026-12-09-031_B_method_eval.md',
        '05_returns/rag_rl/RR-2026-12-09-031_B_method_eval.json',
        '05_returns/rag_rl/RR-2026-12-09-031_D_bank_product.md',
        '05_returns/medical_dataset/MD-2026-12-09-031_return.md',
        '05_returns/medical_dataset/MD-2026-12-09-032_return.md',
        '05_returns/medical_dataset/MD-2026-12-09-033_return.md',
        '05_returns/vault_vision/VV-2026-12-09-036_return.md',
        '05_returns/vault_vision/VV-2026-12-09-037_return.md',
        '06_reports/2026-12-08_activity_timeline.md',
        '06_reports/2026-12-08_pdf_provenance_verification.md',
        '06_reports/2026-12-09_call_005_portfolio_report.md',
        '06_reports/2026-12-09_meeting_006_portfolio_report.md',
        '06_reports/AUTOMATION_PROTOCOL_FOR_VINAY_2026-12-09.md',
        '06_reports/AUTOMATION_PROTOCOL_FOR_VINAY_2026-12-09.docx',
        '06_reports/EVALS_AND_RL_WORKFLOW_PLAN_2026-12-10.docx',
        '06_reports/SRUJAN_RELATIONSHIP_AND_LEARNING_GUIDE_2026-12-10.md',
        '02_memory/sources/DOWNLOADS_CONSOLIDATION_2026-12-10.tsv',
        '02_memory/sources/WORD_VARIANT_QUARANTINE_2026-12-10.json',
        'scripts/create_eval_rl_plan_2026-12-10.py',
        'scripts/create_eval_rl_plan_2026-12-10.js',
        'scripts/build_operating_archive_2026-12-10.py',
    ]:
        selected.append((ROOT / name, name))
    for name in ['RAG_RL_METHODOLOGY.md', 'RAG_RL_METHODOLOGY.docx']:
        selected.append((RAGRL / name, f'07_project_deliverables/rag_rl/{name}'))
    # Preserve the rejected round-1 C review and, once accepted, the repair review.
    c_review = ROOT / '05_returns/rag_rl/RR-2026-12-09-031_C_review.md'
    selected.append((c_review, c_review.relative_to(ROOT).as_posix()))
    repair_review = ROOT / '05_returns/rag_rl/RR-2026-12-09-031_C_review_repair.md'
    selected.append((repair_review, repair_review.relative_to(ROOT).as_posix()))
    repair_json = ROOT / '05_returns/rag_rl/RR-2026-12-09-031_C_review_repair.json'
    selected.append((repair_json, repair_json.relative_to(ROOT).as_posix()))
    for name in [
        '05_returns/rag_rl/RR-2026-12-09-031_C_checks_rr031.py',
        '05_returns/rag_rl/RR-2026-12-09-031_C_review.json',
        '05_returns/rag_rl/RR-2026-12-09-031_C_checks_rr031_repair.py',
        '05_returns/rag_rl/RR-2026-12-09-031_C_checks_rr031_seal.py',
        '05_returns/rag_rl/RR-2026-12-09-031_C_review_seal.md',
        '05_returns/rag_rl/RR-2026-12-09-031_C_review_seal.json',
    ]:
        selected.append((ROOT / name, name))
    unique: dict[str, Path] = {}
    for path, arcname in selected:
        if not path.is_file():
            raise FileNotFoundError(f'Required archive input missing: {path}')
        if arcname in unique and unique[arcname] != path:
            raise ValueError(f'Duplicate archive path with different sources: {arcname}')
        if any(part in FORBIDDEN_PARTS for part in Path(arcname).parts):
            raise ValueError(f'Forbidden archive path: {arcname}')
        unique[arcname] = path
    return [(unique[name], name) for name in sorted(unique)]


def inspect_text(path: Path, arcname: str) -> None:
    if path.suffix not in TEXT_SUFFIXES:
        return
    text = path.read_text(encoding='utf-8', errors='strict')
    if BENGALI.search(text) and arcname not in INDIC_OCR_ANALYSIS_ALLOWLIST:
        raise ValueError(f'Possible patient/script content blocked from archive: {arcname}')
    for pattern in SECRET_PATTERNS:
        if pattern.search(text):
            raise ValueError(f'Possible credential content blocked from archive: {arcname}')


def main() -> None:
    if not REQUIRED_RR031.is_file():
        raise SystemExit(f'RR-031 is not sealed; archive not created: {REQUIRED_RR031}')
    repair_review = ROOT / '05_returns/rag_rl/RR-2026-12-09-031_C_review_repair.md'
    if not repair_review.is_file():
        raise SystemExit(f'RR-031 independent repair review missing; archive not created: {repair_review}')
    final_lines = [line.strip() for line in repair_review.read_text(encoding='utf-8').splitlines() if line.strip()]
    if not final_lines or final_lines[-1] != 'VERDICT: VERIFIED':
        raise SystemExit('RR-031 independent repair review has not accepted the packet; archive not created')
    seal_review = ROOT / '05_returns/rag_rl/RR-2026-12-09-031_C_review_seal.md'
    if not seal_review.is_file():
        raise SystemExit(f'RR-031 independent seal-time review missing; archive not created: {seal_review}')
    seal_lines = [line.strip() for line in seal_review.read_text(encoding='utf-8').splitlines() if line.strip()]
    if not seal_lines or seal_lines[-1] != 'VERDICT: VERIFIED':
        raise SystemExit('RR-031 independent seal-time review has not accepted the packet; archive not created')
    selected = collect()
    selected_by_name = {arcname: path for path, arcname in selected}
    rows = []
    for path, arcname in selected:
        inspect_text(path, arcname)
        data = path.read_bytes()
        rows.append({
            'path': arcname,
            'bytes': len(data),
            'sha256': hashlib.sha256(data).hexdigest(),
            'source': str(path),
        })
    created = datetime.now().astimezone().isoformat()
    manifest = {
        'schema': 'vs.rdcp.operating-archive.v2',
        'created_at': created,
        'latest_source_event': '2026-12-10_chat_exports_refresh_001',
        'latest_project_packet': 'RR-2026-12-10-032',
        'file_count': len(rows),
        'files': rows,
        'exclusions': [
            'credentials and private keys', 'patient content and real medical audio',
            'WhatsApp exports', 'raw recordings', 'datasets and private directories',
            'whole repositories and VCS metadata', 'external-send packages',
        ],
    }
    readme = (
        '# VS-RDCP operating archive v2.0\n\n'
        f'Created: {created}\n\n'
        'This archive contains the current governance, source-backed memory, dispatch records, '
        'independent reviews, owner reports, evaluation protocol and selected verified deliverables. '
        'It is not an external-send package and does not authorize any message, pilot, training or release.\n\n'
        'Excluded by design: credentials, patient content, real medical audio, WhatsApp exports, '
        'raw recordings, datasets, private directories, whole repositories and external-send packages.\n\n'
        f'Files: {len(rows)}. Verify with `shasum -a 256 -c MANIFEST.sha256` from the unpacked root.\n'
    )
    with zipfile.ZipFile(OUT, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path, arcname in selected:
            zf.write(path, arcname)
        zf.writestr('ARCHIVE_MANIFEST.json', json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
        zf.writestr('MANIFEST.sha256', ''.join(f"{r['sha256']}  {r['path']}\n" for r in rows))
        zf.writestr('ARCHIVE_README.md', readme)
    with zipfile.ZipFile(OUT) as zf:
        bad = zf.testzip()
        if bad:
            raise ValueError(f'ZIP CRC failure: {bad}')
        names = set(zf.namelist())
        assert {'ARCHIVE_MANIFEST.json', 'MANIFEST.sha256', 'ARCHIVE_README.md'} <= names
        embedded = json.loads(zf.read('ARCHIVE_MANIFEST.json'))
        assert embedded['file_count'] == len(rows)
        for row in rows:
            assert zf.read(row['path']) == selected_by_name[row['path']].read_bytes()
    print(json.dumps({
        'archive': str(OUT),
        'files': len(rows),
        'bytes': OUT.stat().st_size,
        'sha256': hashlib.sha256(OUT.read_bytes()).hexdigest(),
        'zip_crc': 'OK',
        'content_assertions': 'OK',
    }, indent=2))


if __name__ == '__main__':
    main()
