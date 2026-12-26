# Portfolio reports and package map

Write one dated report after each call and on explicit portfolio status checks. Suggested name: `YYYY-MM-DD_portfolio_report.md`.

## Current owner report

- `2026-12-08_execution_status.md` — current decision-oriented owner report: exact completion state, fresh GPU/SSH diagnosis, canonical package map and next actions. `2026-12-07_owner_portfolio_assessment.md` and older dated reports are history, not competing current variants.

## External email package (Vinay)

- Canonical payload folder: `../VINAY_EMAIL_PACKAGE/`
- Canonical ZIP for Srujan's review: `../VINAY_EMAIL_PACKAGE_2026-12-07.zip`
- ZIP SHA-256: `f6228e1b54b91762f0dc32af6ec9e5ab02b5ed26d2f0924487ebb448512fdb2c`
- `../SEND_TO_VINAY/` is the owner-review staging area and include/hold checklist. Byte-identical payload copies there are intentional, not conflicting variants. The older `../_staging_2026-12-07/VINAY_EMAIL_PACKAGE_2026-12-07.pre_md024.zip` is superseded history and is not for sending.

## Internal archive (not for Vinay)

- `../_staging_2026-12-07/internal_archive_pre_md024.zip` — broader internal archive, historical. Never attach it or internal registers/logs/readiness notes to the external email.

## Completion boundary

RAG-RL production coverage is 22/260; 42/260 is unadopted sidecar evidence. Medical has zero measured residual on four current samples only, with an independent detector gate failure and human review/full-dataset consent open. Vault Vision has local demos only; no real training or evaluated checkpoint. Nothing is sent by an agent.
