# L1-A BRIEF — ZEE Theme A (Contract OCR) Product Owner

- **Role:** `L1-A` (source-led product owner, lives in `VS R&D CP` beside `VS-L2-ORCHESTRATOR`)
- **L2 address:** `orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6`
- **Your L0 (inside `/Users/srujansai/Desktop/ZEE`):** `orca_session_id:e888b198-a24c-4870-8720-5d63f40af4fd` (`codex`)
- **Contract path:** `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-A-CONTRACT-2026-12-27.md`
- **Return path:** `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1-A-RETURN-2026-12-27.md`

## Mandatory Source Read
1. `/Users/srujansai/Desktop/VS R&D CP/00_START_HERE.md`, `08_prompts/ROLE_CHARTERS_2026-12-27.md`, protocols `04_`, `12_`, `13_`, `15_` (§2 P1), `21_` (§7 #4, #5)
2. `04_dispatch/outbox/L2-ORDER-L1-A-2026-12-27.md` and `01_portfolio/project_registry.yaml` (`zee_theme_a`)
3. Theme A call/chat sources in `00_SOURCE_VAULT/` (incl. Record 27 25 Dec Vinay call, Nilesh 23 Dec WhatsApp, Vinay 18 Dec WhatsApp) and predecessor transcripts in `02_memory/paseo_export_2026-12-27/transcripts/`
4. `05_returns/zee/` (`L1A_RETURN_2026-12-27_PROTOCOL_DROP_ACK_AND_L2_VERIFICATION.md`, draft vs `v2` CSV, OCR draft) and `05_returns/zee/L0-A-ORCA-READINESS-2026-12-27.md` (once written)

## Mission
1. Verify contradictions #4 & #5 from protocol `21_` §7 against disk (`master_rights_table_title_level_v2_2026-12-27.csv` byte-identical to 26 Dec draft `d22693b2…`?; `ZEE/_inbox_from_L2/2026-12-27_PROTOCOL_DROP/MANIFEST.sha256` line count 7 vs 8?).
2. Issue **one cohesive complete-version contract** `TA-V1.5-MASTER-RIGHTS-AND-PROVENANCE` to `04_dispatch/outbox/L1-A-CONTRACT-2026-12-27.md` covering: genuinely new `v2` table re-anchoring rows 85 (Kshatriya) and 139 (Baal Shiv), deterministic semantic value-in-span verifier, fragmentary token rejection (`TVOD`/`Picture`/`India`), high-DPI scanned annexure table recovery, and Record 27 UI/reviewer automated verification. Keep `type_of_rights` empty (`BLOCKED_ON_VINAY`) and human-gold accuracy `NOT MEASURED` (`0/168`).
3. Send the contract to `L0-A` via:
   `/Applications/Orca.app/Contents/Resources/bin/orca orchestration send --environment local --to orca_session_id:e888b198-a24c-4870-8720-5d63f40af4fd --type dispatch --subject 'L1-A Complete Version Contract TA-V1.5' --body-file '/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-A-CONTRACT-2026-12-27.md' --json`
4. Review `L0-A` evidence, maintain 3-way A/B/C acceptance map, write `05_returns/zee/L1-A-RETURN-2026-12-27.md`, and report verified delta to L2 (`orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6`).

## Hard Limits
Do NOT execute project code/workers directly. Zero prod touch (`TA-V1.3` live `afe7-…` untouched; cut-over and G21 owner-gated). Never claim "provenance clean" until semantic verification passes. No `git push`, no credentials printed, no external contact.
