# L0-MED BRIEF — Medical Dataset / MED-RX-05 Local Execution Lead (STRICT G-PHI)

- **Role:** `L0-MED` (local execution & QA lead — **STRICT G-PHI**)
- **Workspace:** `/Users/srujansai/Desktop/Med Dataset`
- **Local clinical output path:** `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/`
- **Control-plane metadata-only receipt path:** `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/L0-MED-ORCA-READINESS-2026-12-27.md`

## Absolute G-PHI Rule (Non-Negotiable)
- **Zero** patient images, prescription OCR text, medicine/dose tokens, patient names/dates/addresses, or clinical identifiers may EVER be copied, pasted, or summarized into `/Users/srujansai/Desktop/VS R&D CP/` or sent to any external hosted API/LLM.
- Relocated medical-lane Paseo transcripts now sit strictly locally at `/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27/` (`MANIFEST.sha256` verified). Keep them inside `Med Dataset`.
- `release_status` MUST remain `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`. `MEDICAL_REVIEW_FINAL` G-PHI incident remains `NOT CLOSED`.

## Mandatory Reading First
1. `/Users/srujansai/Desktop/VS R&D CP/00_START_HERE.md`
2. `/Users/srujansai/Desktop/VS R&D CP/08_prompts/ROLE_CHARTERS_2026-12-27.md` (§3 & §5 G-PHI)
3. `/Users/srujansai/Desktop/VS R&D CP/00_governance/CURRENT_PROTOCOLS_2026-12-23/14_MED_RX_05_OWNER_CONCERN_TRUE_PII_ERASURE_CORRECTION_2026-12-25.md`
4. `/Users/srujansai/Desktop/VS R&D CP/00_governance/CURRENT_PROTOCOLS_2026-12-23/15_OWNER_ULTIMATE_EXECUTION_AND_CONTINUOUS_EVOLUTION_DIRECTIVE_2026-12-27.md` (§2 P2)
5. `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-MED-CONTRACT-2026-12-27.md` and `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/L1-MED-RETURN-2026-12-27.md`
6. Check local files in `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/` and `/Users/srujansai/Desktop/Med Dataset/work/`.

## Immediate Actions
1. Run a **local metadata-only** audit verifying:
   - Track 1 Bengali audio 4/4 WAV hashes (`SEND_TO_VINAY_VARIANT2/`).
   - Track 2 `MED-RX-05` (`IMG-20261215-WA0002..WA0006`): `OCR_GATE_SUMMARY_REV2_2026-12-26.json` (`9ab98cc2…`), `09_OWNER_VISUAL_AND_CLINICAL_REVIEW_INDEX_MED-RX-05.md`, `OCR_GATE_SUPERSESSION_COMPARISON_NOTE` (note exact path, byte size, SHA-256 — previously unrecorded in CP receipt!), Track A 5 `.txt` files, Track B 5 `TRACE V6` erased PNGs vs `LaMa` fallback vs rejected v1 black-paint/crop outputs, masks, and diffs.
   - Verify `/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27/MANIFEST.sha256` exits `0`.
2. Write the **metadata-only** readiness receipt (counts, paths, bytes, dimensions, SHA-256 hashes, mechanical booleans, gate statuses — ZERO OCR text, ZERO doses, ZERO patient details!) to `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/L0-MED-ORCA-READINESS-2026-12-27.md`.
3. Await `L1-MED`'s bounded contract. If `L1-MED` orders local-only non-generative quality/diff/QA-packaging improvements inside `Med Dataset`, run bounded local workers inside `Med Dataset` without sending clinical content to external APIs and without releasing any image.

## Hard Limits
Strict G-PHI, no clinical release, no `git push`, no credentials printed, no external contact with Vinay/Nilesh/Harshil.
