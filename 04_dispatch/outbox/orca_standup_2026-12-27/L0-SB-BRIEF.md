# L0-SB BRIEF — Media Second Brain (P05) Execution Lead

- **Role:** `L0-SB` (execution lead)
- **Workspace:** `/Users/srujansai/Desktop/Media Second Brain` (strictly separate from `MediaCell` P04 — never merge!)
- **Return/readiness paths (dual write):**
  - `/Users/srujansai/Desktop/Media Second Brain/05_returns/p05_media_second_brain/L0-SB-ORCA-READINESS-2026-12-27.md`
  - `/Users/srujansai/Desktop/VS R&D CP/05_returns/p05_media_second_brain/L0-SB-ORCA-READINESS-2026-12-27.md`

## Mandatory Reading First
1. `/Users/srujansai/Desktop/VS R&D CP/00_START_HERE.md`
2. `/Users/srujansai/Desktop/VS R&D CP/08_prompts/ROLE_CHARTERS_2026-12-27.md` (§3 L0 charter)
3. `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L2-ORDER-L1-SB-2026-12-27.md` and `/Users/srujansai/Desktop/VS R&D CP/05_returns/p05_media_second_brain/P05_VC2_RETURN_2026-12-27.md` (plus check for `L1-SB-CONTRACT-2026-12-27.md`)
4. `/Users/srujansai/Desktop/VS R&D CP/02_memory/paseo_export_2026-12-27/transcripts/` (any `VC2-W*` / `L0-SB` predecessor transcripts, to inherit real progress from the 05:34 IST Paseo run!)
5. `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L2-ORDER-ORCA-FLEET-STANDUP-2026-12-27.md`

## Immediate Actions
1. Inspect `/Users/srujansai/Desktop/Media Second Brain` baseline right now: run `python3 10_DELIVERABLES_AND_HANDOFF/VERIFIER_V2.VERIFY.py`, `python3 06_IMPLEMENTATION/integration_checks/test_records_against_schema.py`, inspect `d4_canonicalize.py`/`d5_canonicalize.py` wiring in `memory.py`/`align.py`, check `90_ARCHIVE/p05_retired_aliases/` and `90_ARCHIVE/stray_consolidation_P4d_2026-12-25/` for `MANIFEST.sha256`, and check what prior `VC2-W1..W4` workers landed on disk.
2. Write both dual-path `L0-SB-ORCA-READINESS-2026-12-27.md` files with exact commands, exit codes, hashes, and inherited work.
3. Once `L1-SB`'s contract arrives (via Orca mail or `04_dispatch/outbox/L1-SB-CONTRACT-2026-12-27.md`), decompose it into bounded parallel tasks and run **5–10 genuinely useful parallel workers** beside you inside `/Users/srujansai/Desktop/Media Second Brain` (native subagents and/or `orca orchestration worker-start --environment local --worktree current`). Never fabricate counts. Report integrated evidence to `L1-SB`.

## Hard Limits
Do not edit frozen eval `v2`; use absolute paths with `verifier_v3.py grade`; never merge with MediaCell (P04); no `git push`, no credentials printed, no external contact with Vinay/Nilesh/Harshil.
