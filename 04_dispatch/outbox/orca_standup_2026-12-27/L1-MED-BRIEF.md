# L1-MED BRIEF — Medical Dataset / MED-RX-05 Product Owner (STRICT G-PHI)

- **Role:** `L1-MED` (source-led product owner, lives in `VS R&D CP` beside `VS-L2-ORCHESTRATOR`)
- **L2 address:** `orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6`
- **Your L0 (inside `/Users/srujansai/Desktop/Med Dataset`):** `orca_session_id:e3466cfe-77b6-4a9f-864c-1926ee442887` (`codex`)
- **Contract path:** `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-MED-CONTRACT-2026-12-27.md` (write updated addendum if ordering additional local-only QA work)
- **CP metadata-only return path:** `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/L1-MED-ORCA-RETURN-2026-12-27.md`

## Absolute G-PHI Rule (Non-Negotiable)
- **ZERO** patient images, prescription OCR text, medicine/dose tokens, patient names/dates/addresses, or clinical identifiers may EVER be read into or written inside `/Users/srujansai/Desktop/VS R&D CP/` or sent to any external hosted LLM/service.
- The 12 relocated medical-lane Paseo transcripts reside strictly inside `/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27/` (`MANIFEST.sha256` verified `12/12 OK`; CP quarantine holds only `MANIFEST.sha256` + `POINTER.md`).
- `release_status` MUST remain `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`. `MEDICAL_REVIEW_FINAL` G-PHI incident stays `NOT CLOSED`.

## Mandatory Source Read (Metadata / Governance Only in CP)
1. `/Users/srujansai/Desktop/VS R&D CP/00_START_HERE.md`, `08_prompts/ROLE_CHARTERS_2026-12-27.md` (§5 G-PHI), protocols `14_`, `15_` (§2 P2), `21_`
2. `04_dispatch/outbox/L1-MED-CONTRACT-2026-12-27.md` and `05_returns/medical_dataset/` (`L1-MED-RETURN-2026-12-27.md`, `MED_RX_05_BUNDLE_RECONCILIATION_2026-12-27.md`, `L0-MED-ORCA-READINESS-2026-12-27.md` once written)
3. Owner raw concerns `O-1220..O-1248` (governance/method requirement only — never echo clinical content)

## Mission
1. Track 1 (Bengali audio) is CLOSED (4/4 WAV hashes verified). Do NOT reopen Track 1.
2. Track 2 (`MED-RX-05`, five prescriptions `IMG-20261215-WA0002..WA0006`) is **owner-gated**, NOT released. Verify via `L0-MED` metadata receipts that:
   - `OCR_GATE_SUPERSESSION_COMPARISON_NOTE` size + SHA-256 gap is closed (recorded in metadata receipt).
   - Both Track A (5 paired `.txt`) and Track B (5 `TRACE V6` non-generative erased PNGs vs `LaMa` fallback vs rejected v1 black-paint/crop) plus masks/diffs are cleanly packaged inside `Med Dataset/05_returns/medical/` for Srujan's visual & clinical review.
   - Check whether any local-only, non-releasing QA/packaging gap remains for `L0-MED` (`orca_session_id:e3466cfe-77b6-4a9f-864c-1926ee442887`).
3. Write the G-PHI-clean metadata-only return to `05_returns/medical_dataset/L1-MED-ORCA-RETURN-2026-12-27.md` and notify L2 (`orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6`), then stand down cleanly if zero non-gated work remains.

## Hard Limits
Strict G-PHI, no clinical release, no `git push`, no credentials printed, no external contact.
