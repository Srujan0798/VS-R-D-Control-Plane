#!/usr/bin/env python3
"""Read-only structural check for a Vault Stack Control Plane workspace."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "CLAUDE.md",
    "01_portfolio/project_registry.yaml",
    "01_portfolio/workspace_paths.yaml",
    "03_call_ingestion/normalized_call_event.schema.json",
    "04_dispatch/dispatch_packet.schema.json",
    ".claude/skills/ingest-call/SKILL.md",
]

missing = [p for p in REQUIRED if not (ROOT / p).exists()]
json_files = [
    ROOT / "03_call_ingestion/normalized_call_event.schema.json",
    ROOT / "04_dispatch/dispatch_packet.schema.json",
]
errors = []
for p in json_files:
    try:
        json.loads(p.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"Invalid JSON in {p.relative_to(ROOT)}: {exc}")

if missing or errors:
    print("CONTROL-PLANE CHECK: FAILED")
    for item in missing:
        print(f"MISSING: {item}")
    for item in errors:
        print(f"ERROR: {item}")
    sys.exit(1)

print("CONTROL-PLANE CHECK: OK")
print(f"Workspace: {ROOT}")
print("Note: this validates scaffold files only; it does not validate project paths, Claude sessions, OpenCode providers, or Hack7 adaptations.")
