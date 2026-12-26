# Dispatch Packet — L1-ZEE-THEME-A-2026-12-17-CROP-CITATION-CORRECTION-001

- **Packet ID:** `L1-ZEE-THEME-A-2026-12-17-CROP-CITATION-CORRECTION-001`
- **From:** `VS-L2-ORCHESTRATOR` scheduled watchdog run `04989ca6-e996-41bc-a914-bdd1b2df4488`
- **To:** existing `L1-ZEE-THEME-A-BOSS` (`b0eedd8d-c199-4880-b653-508e785852be`) — adjacent hierarchy only (`L2 → L1`); do not create a replacement L1 or task an L0/worker directly for this correction
- **Task ID:** `ZEE-A-CROP-CITATION-CORRECTION-001`
- **Priority:** `HIGH` — bounded evidence-citation defect in the owner-facing afternoon return
- **Confidence:** `high` — defect independently reproduced from the frozen file set
- **Execution type:** narrow evidence correction and re-verification; **not** a frozen-method rerun and not a new evaluation

## 1. Source evidence

- Return under correction: `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1_THEME_A_AFTERNOON_DEMO_RETURN_2026-12-17.md`
- Current return SHA-256: `57ad8dcab3b7a347e85cf08ec286c0485ac980b1ab726ea95092947379efd963`
- Defective line 41 currently says: `Alpha_Pictures_-_Final__term_of_agreement__old.png` (and `_new.png`) has SHA-256 `a7c848649ced43da134ccff8635acd7e113007027cd242d5623122d5af606441` (W1 packet crop).
- Independent hash sweep under `/Users/srujansai/Desktop/ZEE` resolves that SHA-256 to exactly one PNG:
  `/Users/srujansai/Desktop/ZEE/contract_ocr/recovery_002/w1_12slot_crops/Alpha_Pictures_-_Final__specific_restrictions__old.png`
- No file named `Alpha_Pictures_-_Final__term_of_agreement__old.png` or `...__new.png` exists anywhere under `/Users/srujansai/Desktop/ZEE`.
- The same return's hard-case section already cites the hash correctly as `Alpha_Pictures_-_Final__specific_restrictions__old.png` (`a7c84864...`), so the return is internally inconsistent.
- PS-01 `term_of_agreement` page/bbox/value itself is independently reproducible and is not the disputed item: Alpha Pictures PDF, page 2, bbox `[233.25, 300.73, 541.35, 312.56]`, value `24 months starting no later than 1st August 2025 to 31st July 2027`.

## 2. Required correction

1. Correct the visual-crop statement so it no longer associates SHA-256 `a7c84864…` with a `term_of_agreement` crop.
2. State accurately which crop that hash belongs to and what evidence exists for the PS-01 `term_of_agreement` page/bbox. If no exact crop artifact exists, say so plainly; do not imply that the hash-pinned crop proves the PS-01 value.
3. Preserve the accepted semantic scope exactly: **42/42 on the OLD-lineage Scanned graded subset only**. The 12 NEW-v2 changed slots remain outside that gate.
4. Re-run the existing citation/hash fact-check against the corrected file and record the old and new return hashes plus the exact changed lines.
5. Write the correction result into the existing return (or a narrowly named correction addendum beside it if the L1's return policy requires preservation of the prior return bytes). Do not overwrite source evidence, frozen artifacts, or unrelated sections.

## 3. Acceptance criteria

- No surviving line claims `a7c84864…` is the `term_of_agreement` crop.
- Every cited crop filename and SHA-256 resolves on disk.
- The PS-01 page/bbox/value citation is either backed by an exact on-disk crop with its own verified hash or is explicitly labelled as PDF page/bbox/text evidence without a crop.
- OLD-v2 (`7aa0e695…`), Direct v4 (`b831ab56…`), NEW-v2 (`49a97a90…`), the 12-slot reconciliation, and the 42-slot Scanned gate remain byte-unchanged.
- No frozen extraction/evaluation method is invoked again; no new 168-slot or NEW-v2 acceptance claim is introduced.
- The L1 return reports the corrected file path, old/new SHA-256, changed lines, and verification command output.

## 4. Excluded scope

- No rerun of OLD/NEW/Direct extraction, the frozen accuracy method, OCR, retrieval, hosting, or Theme B.
- No change to the 42/42 Scanned acceptance boundary or to the 12 changed-slot adjudication labels.
- No external contact, package send, git push, deletion, or owner-gate decision.
- No new L1/L0/worker creation for this correction.

## 5. Existing gates preserved

Theme B remains sealed `15/15 PASS — NO-GO — preserve baseline`; Second Brain remains on HOLD. This packet does not authorize either lane.
