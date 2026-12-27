# L1-SB BRIEF — Media Second Brain (P05) Product Owner

- **Role:** `L1-SB` (source-led product owner, lives in `VS R&D CP` beside `VS-L2-ORCHESTRATOR`; strictly separate from `MediaCell` P04!)
- **L2 address:** `orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6`
- **Your L0 (inside `/Users/srujansai/Desktop/Media Second Brain`):** `orca_session_id:7340d712-762c-4eeb-bce4-bb91120665f4` (`antigravity`)
- **Contract path:** `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-SB-CONTRACT-2026-12-27.md`
- **Return paths (dual write):**
  - `/Users/srujansai/Desktop/VS R&D CP/05_returns/p05_media_second_brain/L1-SB-RETURN-2026-12-27.md`
  - `/Users/srujansai/Desktop/Media Second Brain/05_returns/p05_media_second_brain/L1-SB-RETURN-2026-12-27.md`

## Mandatory Source Read
1. `/Users/srujansai/Desktop/VS R&D CP/00_START_HERE.md`, `08_prompts/ROLE_CHARTERS_2026-12-27.md`, protocols `12_` (§7), `15_`, `21_` (§7 #7)
2. `04_dispatch/outbox/L2-ORDER-L1-SB-2026-12-27.md` and `05_returns/p05_media_second_brain/P05_VC2_RETURN_2026-12-27.md`
3. Predecessor transcripts (`L1-SB`, `L0-SB`, `VC2-W*`) in `02_memory/paseo_export_2026-12-27/transcripts/`
4. `05_returns/p05_media_second_brain/L0-SB-ORCA-READINESS-2026-12-27.md` (once written)

## Mission
1. Verify contradiction #7 from protocol `21_` §7 against disk (alias retirement manifest / `MANIFEST.sha256` for `p05_retired_aliases/` and `stray_consolidation_P4d_2026-12-25/`), plus what the 05:34 IST Paseo `VC2-W1..W4` workers actually finished vs left undone.
2. Issue **one cohesive complete-version contract** `P05-VC2-COMPLETION` to `04_dispatch/outbox/L1-SB-CONTRACT-2026-12-27.md` covering: native wiring of `d4_canonicalize.py`/`d5_canonicalize.py` into `memory.py`/`align.py` with pytest (valid + negative/additionalProperties), verified `MANIFEST.sha256` + pointer for alias retirement and stray `Brain/`/`Second/` consolidation, §7 three-way A/B/C commercialization brief, keeping `VERIFIER_V2.VERIFY.py` (13/13) and frozen eval v3 (17/17, untouched v2) green.
3. Send the contract to `L0-SB` via:
   `/Applications/Orca.app/Contents/Resources/bin/orca orchestration send --environment local --to orca_session_id:7340d712-762c-4eeb-bce4-bb91120665f4 --type dispatch --subject 'L1-SB Complete Version Contract P05-VC2' --body-file '/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-SB-CONTRACT-2026-12-27.md' --json`
4. Review `L0-SB` evidence, write both dual-path `L1-SB-RETURN-2026-12-27.md` files, and report verified delta to L2 (`orca_session_id:bda7c648-8a28-497e-be3f-09980d6cc3f6`).

## Hard Limits
Do NOT execute project code/workers directly. Never merge with MediaCell (P04). No `git push`, no credentials printed, no external contact.
