# Portfolio status — 5 Dec 2026, 15:27 IST

Scope: reconcile the last unsent Vinay package with the latest verified project state. No external message was sent.

## What changed since the last package

- **RAG-RL:** RR-L13 ran the identity fix across 12 companies plus Reliance. Current result: **2/13 pass the binding check, 11 fail coverage, 0 wrong values**. Reliance is now batch 13. Next work requires a new RR-L14 pre-registration for row-name/column detection.
- **Medical Dataset:** own-set suites pass, but the independent gate remains **FAIL: 22/120 lines** contain a missed or wrongly split personal-information item. W3.3 is blocked because the current Piya TTS path garbles Bengali; no real patient recording was processed.
- **Vault Vision:** five bake-off candidates are downloaded and checksum-verified; the no-GPU 1,000-page profile and 300-page hand-check preparation are complete. L23 is signed at **>=85%**, GPU cap **6 hours**, but the corpus has no writer IDs, so document-disjointness is only a proxy. No training has run.

## Vinay package

The WhatsApp draft and Medical Word attachment were corrected to remove stale claims. The package remains **NOT SENT** and requires Srujan's review/send:

1. `05_returns/rag_rl/WHATSAPP_FOR_VINAY_2026-12-04.txt`
2. `05_returns/medical_dataset/Medical Dataset update for Vinay - 2026-12-04.docx`
3. `RAGRL/reports/RAGRL - Example results for Vinay - 2026-12-03.docx`
4. `RAGRL/reports/Reliance due-diligence checklist - filled by our system.xlsx`
5. `RAGRL/reports/Twelve companies checklist - filled by our system - 2026-12-04.xlsx`

The old detailed/short RAGRL Word pair was already sent on 3 Dec at approximately 19:45 per Srujan's statement; do not resend it unless requested.

## Requests to Vinay

- Preferred handover method for the 3,194 company filings.
- Consent/agreement owner for the doctor-patient recordings.
- Whether document-disjointness is acceptable as the temporary proxy for the Vision independent-writer gate.

## Pending project actions

- RAG-RL: write RR-L14 preregistration, run, score, and replace the package numbers only after verification.
- Medical: repair Bengali-script/category handling, rerun the independent gate, and keep real recordings untouched pending consent.
- Vault Vision: preserve the signed gate and pilot evidence; do not start GPU training without the required owner window and resolved writer-independence interpretation.
