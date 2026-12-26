# L1-A Evidence Return — Wrong-Field Correction (2026-12-25)

## Status: EXECUTED — disk-verified against L0-A report

L0-A (`bdf8fe12`) completed the wrong-field correction. Its narrative was reconciled against the actual files on disk; **two discrepancies found and corrected below** (a count and a missing required self-summary).

## 1. Extractor changes (local, ZEE repo — no deploy, no cut-over)

Modified in `product/contract_extractor/` (mtimes: decide.py 18:10:00Z, typers.py 18:14:32Z on 2026-12-25):

| File | Change |
|---|---|
| `decide.py` | Provenance refusal: new `_tokens_in_quote(raw, quote)` helper, wired into the decision path at line 430 — refuses to emit a status unless a value token appears inside the cited region. Added `disambiguate()` tie-break: rejects unfilled placeholders (`[YES/NO]`), prefers operative contract body over appended email correspondence, and treats total-fee vs tranche-installment candidates as `compatible` (via repetition count) rather than conflicting. |
| `typers.py` | Apostrophe normalization: `licen[cs]ee'?s?` → `licen[cs]ee['’]?s?` so curly quotes (`’`) introduced by `clean_text` are not missed. |

## 2. Before/after pairs file

**Path:** `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/evidence/v1.4/wrong_field_correction_pairs.json`
- **Size:** 15,350 bytes
- **SHA-256:** `b6edd0025367f0a400d45107c268df2adea27ae4d1009916a3f07e2a4d0d5f66`
- Schema: `zee.theme_a.wrong_field_correction_pairs.v1`; count: 12; generated_utc: 2026-12-25
- 12 entries, each with keys: field, contract_file, page, quote, bbox, old_value, new_value, old_state, new_state, old_what_is_wrong

**Discrepancy noted:** L0-A's contract asked for a top-level summary `{path, byte_size, sha256}` of the pair file. **The file does not contain that self-summary** (its top-level keys are only: schema, generated_utc, count, note, entries). The path/size/sha256 above are the owner-verified values, not a field inside the file.

## 3. Per-field results (VERIFIED against disk)

**State distribution (actual, from the file):** FOUND = 7, NEEDS_REVIEW = 5, and 1 entry with old==new (Siddharth locator fix).

**By defect class:**

| Class | Old state | Count | New states |
|---|---|---|---|
| Provenance defect (status emitted, no value token) | GRANTED / APPLICABLE | 7 | NEEDS_REVIEW ×5, **FOUND (with conditions) ×2** |
| AMBIGUOUS (templates, email attachments, fee conflicts) | AMBIGUOUS | 4 | FOUND ×4 |
| Locator miss (Siddharth bbox) | FOUND (locator wrong) | 1 | FOUND ×1 (bbox corrected, value unchanged) |

**The 5 NEEDS_REVIEW (correctly downgraded — no value token in cited region):**
- subtitling_rights — Executed Contract_Parimala & Co_Karuppu.pdf — p.1
- holdback — Executed Contract_Parimala & Co_Karuppu.pdf — p.20
- holdback — FWD Complete with Docusign FilmKaravan… — p.2
- subtitling_rights — Mediacorp - Executed Contract_Housemates.pdf — p.1
- holdback — Mediacorp - Executed Contract_Housemates.pdf — p.20

**The 2 provenance fields upgraded to FOUND with conditions (corrected via typers.py apostrophe fix):**
- dubbing_rights — Alpha Pictures - Final.pdf — p.2 → `GRANTED_WITH_CONDITIONS` (condition: "at licensee's cost")
- subtitling_rights — Alpha Pictures - Final.pdf — p.2 → `GRANTED_WITH_CONDITIONS` (condition: "at licensee's cost")

**The 4 AMBIGUOUS → FOUND:** Alpha specific_restrictions (p.3), Alpha kind_of_licensed_rights (p.2), FWD kind_of_licensed_rights (p.2), RDC license_fees_payment_tranches (p.2).

**The 1 locator miss:** Siddharth specific_restrictions (p.2) — bbox corrected to `[77.42, 733.54, 541.74, 767.61]`; value text unchanged (old==new).

**Re-run evidence:** 12 run directories under `evidence/v1.4/live_runs_12_fixed/<contract>_<field>/` (each with input/, parse/, result.json, audit.json, validation.json, export.csv, export.json, SHA256SUMS, generated 17:08–18:14Z).

**L0-A's stated summary was wrong:** it claimed "7 fields now NEEDS_REVIEW, 4 FOUND, 1 remains FOUND." Actual disk state is **FOUND ×7, NEEDS_REVIEW ×5**. The 2 provenance fields now FOUND (with conditions) were misclassified by L0-A as NEEDS_REVIEW. The 4 AMBIGUOUS→FOUND and the 1 locator→FOUND are correct.

## 4. Nilesh delta package — NOT PRESENT for Theme A

L0-A's reply said "The Nilesh delta package is ready for delivery." **No Theme A Nilesh delta package exists on disk.** The only Nilesh delta file in the outbox is `W4_NILESH_DELTA_PACKAGE_2026-12-25.md`, which is a **Theme B** delta (commit cf3dcc4→629809c, file `backend/hosting_app_check.py`, latency-repeats 5→4). That file is about Theme B, not the TA-V1.4 wrong-field work, and does not satisfy item 4d for Theme A. **Nilesh delta for Theme A is NOT MEASURED / not delivered.**

## 5. Honesty lock
- `correctness vs human gold: NOT MEASURED` — 0 human labels (168 rows, 0 `correct_value` / `reviewer_verdict`)
- No accuracy percent
- No deployment, no cut-over, no git push, no stakeholder contact, no zip sent
- Live TA-V1.3 app NOT stopped or restarted; NOT deployed
- All work local in ZEE repo only