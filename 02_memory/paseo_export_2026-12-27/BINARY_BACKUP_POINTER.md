# Binary backup pointer — Paseo raw state (outside the control plane)

Updated `2026-12-27` by `VS-L2-ORCHESTRATOR` (Orca `bda7c648-8a28-497e-be3f-09980d6cc3f6`).

The control-plane exports under `02_memory/` are **text only**:
- `02_memory/paseo_export_2026-12-27/` — 1,661 agent definitions, 2,009 scope index, 122 rendered transcripts (medical transcripts relocated to `/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27/` under G-PHI), schedules, projects, creations, redacted config.
- `02_memory/hermes_export_2026-12-27/` — Hermes `MEMORY.md`, `USER.md`, `SOUL.md`, `AGENTS.md`, `rules/` (122 files), structured secret-redacted `config.redacted.yaml`, `gateway_state.redacted.json`, and `cron_summary.json` (zero secret hits).
- `02_memory/orca_export_2026-12-27/` — prior Orca/Antigravity L2 session + 13 child conversations (heuristic protobuf text extraction; readable archive, not lossless).

The raw binary state was preserved separately outside `VS R&D CP` so unknown binaries and clinical attachments never enter canon or git.

## Location

```text
/Users/srujansai/Desktop/_paseo_binary_backup_2026-12-27/
├── db/paseo.db, paseo.db-wal, paseo.db-shm     full Paseo DB synced as of 2026-12-27 14:00 IST
├── attachments/paseo-attachments/              351 files
├── attachments/uploads/                        94 upload directories
├── attachments/desktop-attachments/
├── agent_requests/agent-requests/              1,249 request records
├── models/local-speech/                        985 MB local speech models
├── logs/                                       daemon logs (2026122*-daemon.log, daemon.log, daemon.log.txt)
├── metadata/{agents,creations,projects,schedules,terminal-worker}/
└── MANIFEST.sha256                             4,028 files
```

## Rules

- Do not copy any part of this tree into `VS R&D CP` without a per-file review.
- Do not open medical/clinical images. G-PHI applies to this tree exactly as it applies to the control plane.
- If Paseo is deleted, this tree is the only remaining raw record. Verify `MANIFEST.sha256` before relying on it.
- Deliberately excluded from backup: `~/.paseo/config.json*` (raw secrets; redacted copy is in `02_memory/paseo_export_2026-12-27/config/paseo_config.redacted.json`), `daemon-keypair.json`, `push-tokens.json`, and `nvidia-nim-acc2/`.
- **Do not delete `~/.paseo` or `Paseo.app` from an agent turn** — owner deletes Paseo once satisfied.

## Known limitation

`02_memory/orca_export_2026-12-27/` was produced by heuristic UTF-8 extraction from protobuf blobs in the Orca conversation databases (readable archive, not lossless).
