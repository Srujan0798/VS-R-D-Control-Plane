# L0 MEDICAL — SPAN NEXT 2026-12-18

**Packet:** `L0-MEDICAL-SPAN-NEXT-2026-12-18`
**Date:** 2026-12-18
**Prepared by:** L1 span workstream W1 (Claude L0 sessions were unreachable — ECONNREFUSED; L1 wrote this packet so the gate is not lost. No other agent was woken.)
**Uplink reference:** `05_returns/medical/L1_MEDICAL_REAL_FROM_REVIEWS_2026-12-17.md` (sha256 `d93c8a7199dad8f26a1f1a18d4184d22e0d9c399997d2c1f053baea4e9528dd2`)

---

## State

- **Status:** `PARTIAL`
- **Release:** `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`
- **privacy_sufficiency_proven:** `false`
- **ocr_accuracy_proven:** `false`

Nothing in this packet changes those four values. They can only change through the task below.

---

## THE TASK — owner visual and clinical review gate

There is exactly one task, and it is a **human owner gate**. It cannot be delegated to any agent, model, or script.

### Part A — owner visual review (privacy sufficiency)

The owner visually inspects, with their own eyes, each of the five certified redacted images against its original:

- `work/rx_real_from_reviews_2026-12-17/redacted/` — 5 files (hashes in the uplink reference and in `L1_MEDICAL_SPAN_NEXT_2026-12-18.md`)
- `work/rx_real_from_reviews_2026-12-17/masks/` — 5 files, for orientation of what was masked

The owner confirms per image: identity band fully unreadable, footer phone fully unreadable, no residual recognizable text or partial glyph remains anywhere. Mechanical QA (`residual_dark_components=0`, `outside_diff_pixels=0`, `max_black_fraction=0.0` on all five) is **not** a substitute for this look. WA0002 additionally has 4 low-confidence Tesseract words in the band (max confidence 15.02) that only a human verdict can clear or fail.

Expected outcome: per-image owner verdict, `PASS` or `FAIL`, written by the owner.

### Part B — owner clinical review (accuracy)

The owner reviews the OCR-derived medication rows for clinical correctness. Per-page metadata counts from the 2026-12-17 run (counts only, no clinical content):

| Image | kept medications | uncertain |
|---|---|---|
| WA0002 | 11 | 11 |
| WA0003 | 0 (fail-closed; NOT a claim the page is empty) | 2 |
| WA0004 | 1 | 10 |
| WA0005 | 14 (row restored from keep file; `passes_agree` unset on that row) | 14 |
| WA0006 | 8 | 8 |

The owner marks each kept row accept/reject and rules on every uncertain row. These counts are metadata from two-pass local reads; they are not an accuracy score, which is why `ocr_accuracy_proven` is `false`.

Expected outcome: owner clinical verdict per page, written by the owner.

---

## What L0 does when it is reachable again

1. Deliver the review pack location to the owner: `work/rx_real_from_reviews_2026-12-17/` (subfolders `redacted/`, `masks/`, `qa/`, `text/`, `ocr/`).
2. Collect the owner's Part A and Part B verdicts and file them under `05_returns/medical/`.
3. Only after **both** sign-offs exist may the flags flip: `privacy_sufficiency_proven` true requires Part A PASS on all five; `ocr_accuracy_proven` true requires Part B PASS. Only then does release leave `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`.

## What L0 does NOT do

- **Do not relaunch OCR.** Pid 27778 exited with `OCR_COMPLETE|valid=5/5`. The log already contains `OCR_COMPLETE`. Another copy is a protocol violation.
- **Do not edit** `redact_real.py`, `rx_ocr_local_new.py`, or the shared schema. The known Telea-method sentence mismatch that killed pid 37202 (`OCR_FATAL=ENRICHED_SCHEMA_INVALID_IMG-20261215-WA0002`) stays unfixed in this packet — schema changes are owner-gated, not L0-gated.
- **Do not** open, copy, or transmit prescription images or OCR text to any API or web service (gate G-PHI stays closed; patient data stays on this Mac).
- **Do not** touch raw sources, `MEDICAL_REVIEW_FINAL`, the Nilesh zip, or message Vinay/Nilesh/Srujan on this packet.
- No pip install, no download, no training, no GPU/MPS job.

## Verification anchors

- Manifest: `work/rx_real_from_reviews_2026-12-17/ocr/manifest.json`, 6253 bytes, sha256 `ad4b2c2120b2cb5012f096087a03613d542d73f26af9d9a842270e87d8965a8c` (re-verified 2026-12-18).
- Redaction QA: 5 files in `qa/`, 30 scalar keys each, `schema_version=1`, all internal hashes match the uplink table exactly.
- Full per-image hash table: `05_returns/medical/L1_MEDICAL_REAL_FROM_REVIEWS_2026-12-17.md`.

If any hash above does not reproduce, stop and report `BLOCKED` — do not proceed to the owner gate on drifted artifacts.

---

**Status stays `PARTIAL`. Release stays `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`. This packet is a gate definition, not a completion.**
