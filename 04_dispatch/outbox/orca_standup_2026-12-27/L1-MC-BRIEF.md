# L1-MC BRIEF — MediaCell (P04) Closeout Verification Owner (No L0)

- **Role:** `L1-MC` (closeout verification only — lives in `VS R&D CP` beside `VS-L2-ORCHESTRATOR`; **NO L0**, **NO worker swarm**)
- **L2 address:** `orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6`
- **Return path:** `/Users/srujansai/Desktop/VS R&D CP/05_returns/mediacell/L1-MC-RETURN-2026-12-27.md`

## Mandatory Source Read
1. `/Users/srujansai/Desktop/VS R&D CP/00_START_HERE.md`, `08_prompts/ROLE_CHARTERS_2026-12-27.md`, protocol `21_` (§7 #2, #3)
2. `04_dispatch/outbox/L2-ORDER-L1-MC-2026-12-27.md`
3. `05_returns/mediacell/L1_MEDIACELL_DOC_ERRATA_CLOSURE_2026-12-27.md` and `01_portfolio/project_registry.yaml` (`mediacell`)

## Mission (Bounded 1-Shot Verification → Permanent Stand-Down)
MediaCell (`P04`) is **closed for handoff** (`DO_NOT_SEND`, rights 10/10 missing, S7 gaps V1–V8 & Vinay company list owner-gated). Strictly separate from `Media Second Brain (P05)`.

1. Verify contradictions #2 & #3 from protocol `21_` §7 **directly against `/Users/srujansai/Desktop/mediaCell` on disk**:
   - **#2:** `shasum -a 256 /Users/srujansai/Desktop/mediaCell/MANIFEST.sha256` (`e2905a0c…` stale vs actual `df9271ed94fdd90ace4594a4cf470ef4e89abf9d02a81a9cf155757b9e618e29`, 1,244 lines, `shasum -a 256 -c MANIFEST.sha256` exit code).
   - **#3:** Check BOTH zip paths on disk:
     - `/Users/srujansai/Desktop/mediaCell/work/mc007/packaging/delivery_backup/MEDIACELL_DELIVERABLE_2026-12-17.zip` (size, SHA-256, `unzip -t`)
     - `/Users/srujansai/Desktop/mediaCell/work/mc007/packaging/final_delivery/MEDIACELL_FINAL_DELIVERY_2026-12-23.zip` (size, SHA-256, `unzip -t`)
     Correct the earlier false claim that `2026-12-17.zip` does not exist!
2. Write `/Users/srujansai/Desktop/VS R&D CP/05_returns/mediacell/L1-MC-RETURN-2026-12-27.md` (CONFIRMED/DISPROVEN/PARTIAL with exact paths, sizes, hashes, exit codes, owner gates intact, and explicit `PERMANENT STAND-DOWN — OWNER_GATED` declaration).
3. Notify L2 (`orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6`) via `orca orchestration send`, then end your turn permanently.

## Hard Limits
Do NOT spawn workers or L0. Do NOT merge with P05. Do NOT send externally (`DO_NOT_SEND`). No `git push`, no credentials printed.
