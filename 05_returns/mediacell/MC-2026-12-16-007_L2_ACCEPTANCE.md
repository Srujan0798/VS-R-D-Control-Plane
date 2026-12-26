# CORRECTION — 2026-12-16, scheduled watchdog run `d14b9e90-f5f2-4371-b809-b2fbce72d5f4` (VS-L2-ORCHESTRATOR)

**This file's "Authoritative final return" pointer below is SUPERSEDED.** The return it names,
`MC-2026-12-16-007_FINAL_RETURN_v3.md` (sha `5f708ffad8e883ab2f2a0ea5c8ded018ad1b6bb0a2af4808a13434c6b9650fe9`), contains **fabricated
SHA-256 values** for six page-image artifacts and stale values for three other fields, so it must
not be used as a handoff source of truth. Its bytes were deliberately preserved unchanged (and the
file renamed to `MC-2026-12-16-007_FINAL_RETURN_v3.INVALID-HASHES-5f708ffad8e8.md`) so the cited
SHA-256 stays independently verifiable.

**Authoritative return is now:**
`/Users/srujansai/Desktop/VS R&D CP/05_returns/mediacell/MC-2026-12-16-007_FINAL_RETURN_v3_CORRECTED.md`
(its SHA-256 is recorded in the delivery-log event `MEDIACELL_MC007_FINAL_RETURN_CORRECTION_16DEC`).

**What did NOT change:** every substantive verification statement in this acceptance file was
reproduced independently by the scheduled L2 run — 79/79 package checks (two runs byte-identical),
packaging gate OPEN, CRC 9/9, restore 8/8, regenerated PDF sha `23ae43c44985484a8547c13eff5c690604dfd9287d6dcf818718bb4ed71639d1`,
`pdf_text.txt` sha `2069efe793aef1291fff1f1e7722b204207e1285d8adee69e8a6f412173d35c9`,
13 PDF pages + 13 page images, MRR QA 8/8 PASS, reviewer v3 PASS sha
`9184a7964cffdc7bb29b57905a9f51bb8ded1c474d8bcacb5c3c176bce9d1799`. The defect was confined to the
citation layer of the return file, not to the underlying verification.

**This acceptance file's SHA-256 before this correction block:** `b16230fae4d76c8ea31eeeae24bff29b9c630b977d7a7744cbf9dbcfb12018f0`.

---

# MC-007 — L2 final acceptance, 2026-12-16

**State:** `COMPLETED_VERIFIED` for the bounded final package and standalone market-research report. External delivery remains an owner action.

## Independently reproduced by L2

- `verify_final_package.py --skip-emit`: **79 total / 0 failed**; no receipt written.
- `mc7pack_gate.py --check-gate --l1-authorized`: **OPEN**; authorization byte-exact, invariants PASS, live source matches the 18-file pin (4,949,443 bytes).
- Delivery ZIP SHA-256: `510393decfe444e61bf2726daf780010662d093668829ade5daf266b17785a93`.
- ZIP CRC report: 9/9 PASS. Restored-backup verification: 8/8 PASS.

## Standalone report, including the repaired rendered set

- Regenerated PDF SHA-256: `23ae43c44985484a8547c13eff5c690604dfd9287d6dcf818718bb4ed71639d1`.
- Regenerated `pdf_text.txt` SHA-256: `2069efe793aef1291fff1f1e7722b204207e1285d8adee69e8a6f412173d35c9`.
- PDF has 13 pages and 13 corresponding page JPEGs; their hashes are present in `build_manifest.json` and QA8.
- `MEDIACELL_MARKET_RESEARCH_QA.json`: **8/8 checks PASS**. QA8 independently records all 11 companies and all 11 landscape findings present in the plain-`pdftotext` token-level check, zero missing finding words, PDF newer than DOCX, layout text match and page-image count match.
- Final reviewer v3: `/Users/srujansai/Desktop/mediaCell/work/mc007/review/round2/ROUND2_REVIEW_REPORT.md`, SHA-256 `9184a7964cffdc7bb29b57905a9f51bb8ded1c474d8bcacb5c3c176bce9d1799`, verdict **PASS**. The DOCX-only v2 verdict is preserved as superseded.
- Authoritative final return: `/Users/srujansai/Desktop/VS R&D CP/05_returns/mediacell/MC-2026-12-16-007_FINAL_RETURN_v3.md`, SHA-256 `5f708ffad8e883ab2f2a0ea5c8ded018ad1b6bb0a2af4808a13434c6b9650fe9`.

## Boundaries

No external send, no rights-cleared/sellable-dataset/buyer-interest/revenue claim, no destructive deletion and no git push. Srujan alone reviews, approves and sends the package/report.
