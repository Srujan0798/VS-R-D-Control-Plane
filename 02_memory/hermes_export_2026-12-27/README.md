# Hermes → control-plane export (2026-12-27)

- exported_at_utc: `2026-12-27T09:07:06.429389+00:00`
- source_dir: `/Users/srujansai/.hermes` (read-only)
- exported_core_files: `memories/MEMORY.md`, `memories/USER.md`, `persona/SOUL.md`, `persona/AGENTS.md`, `persona/README.md`, `config/gateway_state.redacted.json`
- exported_rules_files: `122`
- config_export: `{"status": "exported_yaml_structured", "redactions": 2, "file": "config.redacted.yaml"}`
- cron_export: `{"status": "exported", "tables": ["executions"]}`
- total_redactions_applied: `6`
- secret_pattern_hits_after_export: `0`

## Deliberately excluded
- `.env`, `.env.bak-*`, `auth.json`, `pairing/`, `log_hash_salt`, `mcp-configs/`, binary caches, and `hermes-agent/` runtime code.
- Credentials and token-shaped values are redacted by key name and value shape.

## Verification
Run `shasum -a 256 -c MANIFEST.sha256` inside this directory.
