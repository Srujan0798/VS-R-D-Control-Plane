# Paseo → control-plane export

- exported_at_utc: `2026-12-27T09:06:55.965021+00:00`
- source_db: `/Users/srujansai/.paseo/paseo.db` (opened read-only)
- source_db_sha256: `c890e144da6c195b55671c3dd098d992c916f8c618e8d504a832e35256dd9f31`
- source_db_bytes: `1340235776`
- agents_total: `1661`  agents_live(non-archived): `39`
- scopes_total: `2009`  scopes_rendered_full: `122`
- canonical_set: all non-archived agents + registry-named archived agents

## Layout

- `fleet/agents_all.json` — every Paseo agent definition (metadata only)
- `fleet/agents_live.json` — non-archived agents at export time
- `fleet/agents_index.csv` — flat index of all agents
- `fleet/scope_index.json` — every conversation scope in the Paseo DB, with first prompt and
  last assistant message (truncated to 2000 chars)
- `fleet/transcripts_exported.json` — the scopes rendered in full, with file paths
- `transcripts/` — full narrative transcripts for non-medical canonical agents
- `config/paseo_config.redacted.json` — Paseo config with secrets redacted
- `schedules/`, `projects/`, `creations/` — schedules, workspace/project definitions, and
  agent-creation snapshots (which carry the original creation prompts)

## Deliberate exclusions

- **Credentials**: redacted by key name and by value shape. Nothing key-like was copied.
- **Binary attachments** (`~/.paseo/paseo-attachments`, `uploads`, `desktop-attachments`):
  not copied. They are indexed separately; medical/clinical images must never enter the
  control plane (G-PHI).
- **G-PHI**: transcripts of medical-lane agents are written to
  `/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27/` (outside this control plane, inside `Med Dataset`) instead of this export, and only their index entry
  and hash live here.
- **Tool payloads**: file-read and command output bodies are summarised, not copied.
