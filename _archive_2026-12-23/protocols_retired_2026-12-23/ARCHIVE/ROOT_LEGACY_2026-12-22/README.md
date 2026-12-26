# Root legacy artefacts — archived 2026-12-22 by VS-L2-ORCHESTRATOR

Moved out of the control-plane root on owner instruction ("check and remove or archive those
useless ones"). Nothing was deleted; every file here can be moved back.

## What is here and why it was archived
- `deep_cleanup_plan.md`, `full_disk_cleanup_plan.md`, `safe_cleanup_plan.md`
  Disk-cleanup plan drafts from 16 Dec. Reference-checked across the whole control plane:
  zero live references.
- `comprehensive_fix_detector.py`, `exact_fix_detector.py`, `final_fix_detector.py`,
  `fix_detector_precision.py`, `improved_comprehensive_fix_detector.py`,
  `improved_fix_detector.py`, `test_leaks.py`
  One-off detector iterations from 13 Dec. Reference-checked: no live caller. Only mentions
  are historical text inside archived OpenCode session JSON under
  `02_memory/sources/sessions/opencode_2026-12-10/`.
- `comprehensive_fix_detector.cpython-314.pyc`
  The stale bytecode of an archived script.

## Deliberately NOT archived
- `kimi-export-session_-20261206-070837.md` — cited as a source by
  `research_notes/intention_review/*`; moving it would break provenance.
- `_staging_2026-12-07/`, `SEND_TO_VINAY/`, `VINAY_EMAIL_PACKAGE/`,
  `_originals_received_2026-12-03/` — real artefacts and evidence.
- `raw_v1_backup_2026-12-10.md`, `raw_refined_v1_backup_2026-12-10.md` — frozen backups,
  owner instruction: never edit, never disturb.
