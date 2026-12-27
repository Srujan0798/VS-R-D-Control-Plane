# L1-MED CONTRACT — Medical Dataset Intelligence / MED-RX-05 (27 Dec 2026)

**From:** L1-MED (Level 1 Product Owner, Medical Dataset Lane, Control Plane `VS R&D CP`)  
**To:** L0-MED (`ses_d49632fb6ffeCz3slbPZTY28jN`, working inside `/Users/srujansai/Desktop/Med Dataset`)  
**Authority:** `00_governance/CURRENT_PROTOCOLS_2026-12-23/14_MED_RX_05_OWNER_CONCERN_TRUE_PII_ERASURE_CORRECTION_2026-12-25.md`, `15_OWNER_ULTIMATE_EXECUTION_AND_CONTINUOUS_EVOLUTION_DIRECTIVE_2026-12-27.md` §2 P2, and L2 Order `L2-ORDER-L1-MED-2026-12-27.md`.

---

## 1. Directive & Context

Track 1 (Bengali audio) is **CLOSED** with verified 4/4 WAV hashes.  
Track 2 (`MED-RX-05`, five prescriptions: `IMG-20261215-WA0002` through `WA0006`, `OI-4`) is **NOT CLOSED** and is **OWNER-GATED** pending visual and clinical review.

The owner's core requirement is **true natural PII erasure** (removing unwanted text and restoring the paper background naturally), **not** black bars, white paint, blur, pixelation, or cropping.

---

## 2. Strict G-PHI Boundary (Non-Negotiable)

- **Zero** patient images, prescription OCR text, or clinical content may enter the control plane (`VS R&D CP`) or be sent to any hosted LLM/vision API.
- All clinical file operations, image inspections, and text extractions remain strictly confined to the `/Users/srujansai/Desktop/Med Dataset` workspace.
- `release_status` for MED-RX-05 must remain **`BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`**.

---

## 3. Bounded Execution Scope for L0-MED

Execute the following bounded reconciliation tasks inside `/Users/srujansai/Desktop/Med Dataset`, then return your completion receipt to the control-plane return path.

### Task 1: Provenance File Reconciliation
- Locate `OCR_GATE_SUMMARY_REV2_2026-12-26.json` (SHA-256: `9ab98cc2bafef31f9b0f69fbc6cf72198574bd337ea6b1a76b6689394bb54fa5`) in `Med Dataset/work/`.
- Copy it (preserving the `work/` original) into `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/` and verify identical SHA-256.
- Write an explicit supersession/comparison note linking the **23 Dec `OCR_GATE_SUMMARY.json`** (`3/5` pass, RX-02/RX-05 `pii_zero_strong` fail) and **`W2_TRACE_SUMMARY`** vs **`REV2` (`5/5 mechanical PASS`)**, clearly distinguishing *machine-measured mechanical booleans* (`outside_diff_pixels=0`, `black_fraction_in_mask=0.0`, dims preserved) from *unperformed human visual and clinical checks*.

### Task 2: Owner Visual & Clinical Review Index
- Create `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/09_OWNER_VISUAL_AND_CLINICAL_REVIEW_INDEX_MED-RX-05.md`.
- List exact local paths, dimensions, and freshly recomputed `shasum -a 256` hashes for:
  - **Track A (OCR/HTR):** all 5 paired current de-identified `.txt` prescription transcriptions (with uncertainty markers intact; no guessed clinical values), paired to RX-01..RX-05 originals.
  - **Track B (natural localized PII erasure):** all 5 original JPEGs, all 5 full-page **TRACE V6** non-generative erased PNGs (zero black/white bars, zero blur, zero crop), corresponding masks/diff artifacts, **LaMa** comparison outputs (marked fallback/conflict), quarantined v1 black-paint outputs (marked rejected), and prior AI-review ledger references.

### Task 3: Control-Plane Receipt (Metadata Only)
- Write the G-PHI-clean metadata-only receipt to:  
  `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/MED_RX_05_BUNDLE_RECONCILIATION_2026-12-27.md`
- **Include strictly:** file counts, exact filenames/paths, byte sizes, pixel dimensions, SHA-256 hashes, mechanical booleans, supersession links, and gate status (`BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`).
- **Forbidden:** ZERO OCR text, ZERO clinical terms, ZERO patient information.

---

## 4. Acceptance Criteria & Return
Once Tasks 1–3 are fully executed on disk and verified with `shasum -a 256`, L0-MED shall report completion to L1-MED with exact artifact paths and hashes. L1-MED will then write the final control-plane return to `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/L1-MED-RETURN-2026-12-27.md`.

---

## Addendum 1 (2026-12-27 Orca) — Local-Only Non-Releasing QA & Owner-Review Packaging Closure

**From:** `L1-MED` (`orca_session_id:0f98fce1-617f-4730-a855-956b1458675c`)  
**To:** `L0-MED` (`orca_session_id:e3466cfe-77b6-4a9f-864c-1926ee442887`, inside `/Users/srujansai/Desktop/Med Dataset`)  
**Status:** Bounded local-only QA & packaging closure — **NO** clinical release, **NO** image regeneration/inpainting, **NO** external APIs, **NO** Track 1 reopening.  
**Acknowledged from `L0-MED-ORCA-READINESS-2026-12-27.md` (`9,771` B, SHA-256 `4d5398110975e4d21c692e10cb6d2133a65556ccf6826ce2cf5c556b49a2dd49`):** Track 1 4/4 WAV hashes, 5 original JPEG byte sizes/dims/hashes, 5 Track A `.txt` files, 5 `TRACE V6` PNGs, 5 `LaMa` PNGs, 5 rejected v1 black-paint PNGs, 5 per-box evidence JSONs, `REV2` dual copies, `OCR_GATE_SUPERSESSION_COMPARISON_NOTE_MED-RX-05.md` (`3,808` B, `2bfc82627145c737a0968d30b062d9cfb32fd93e69a3f8f82d1360b05ea277ab`), `W2_TRACE_SUMMARY.json` (`4,299` B, `b57dcd87…`), and `09_OWNER_VISUAL_AND_CLINICAL_REVIEW_INDEX_MED-RX-05.md` (`9,112` B, `9b86a790…`).

### Strict G-PHI & Boundary Rules (Unchanged)
- **ZERO** patient images, prescription OCR text, medicine/dose tokens, patient names/dates/addresses, or clinical content may enter `/Users/srujansai/Desktop/VS R&D CP/` or any hosted LLM/API.
- `release_status` MUST remain **`BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`**.
- `MEDICAL_REVIEW_FINAL` G-PHI incident MUST remain **`NOT CLOSED`** (owner ruling pending).
- Copy-only when packaging locally; NEVER move, overwrite, or delete originals or prior evidence. No `git push`, no external contact.

### Exact Verified Gaps to Close (Local Only)
1. **Reconcile Paseo `MANIFEST.sha256` digest mismatch (metadata only):**
   - CP quarantine `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/_quarantine_2026-12-27_paseo_transcripts/MANIFEST.sha256` (`1,850` B) hashes to `2f20415cd3c313278f6e23df5fbb2ed28e9af82cc58effa5f97b93916bb973aa`, while `L0-MED-ORCA-READINESS-2026-12-27.md` reported `/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27/MANIFEST.sha256` (`1,850` B) as `13bf7f9c93b82481cdadfdfcd3688cb89c713f3f866a843244b45b54126fb791`.
   - Diff ONLY the two `MANIFEST.sha256` metadata files (hashes + filenames, zero transcript contents), confirm whether all 12 transcript SHA-256 values match identically, and report the exact cause of the manifest-file digest difference (e.g., line order, whitespace, or entry mismatch).
2. **Record missing gate-chain & script metadata:**
   - Recompute and report exact byte size + SHA-256 for `work/rx_closure_2026-12-23/CP_SAFE/OCR_GATE_SUMMARY.json` (`21b618e6…`), `work/rx_closure_2026-12-23/LOCAL_ONLY/reconstruction_report.json` (`496ca2da…`), and `work/scripts/audit_orca_readiness_metadata.py`.
3. **Catalog rejected wrong-crop/trimmed artifacts:**
   - Locate any rejected wrong-crop/trimmed images under `/Users/srujansai/Desktop/Med Dataset/` (metadata only — do NOT view pixels) and record exact paths, byte sizes, pixel dimensions, and SHA-256 hashes — or explicitly report `NOT_FOUND` with searched roots.
4. **Catalog and locally ensure raster masks + visual pixel-diff PNGs:**
   - Locate existing raster mask PNGs and pixel-diff PNGs (`original vs TRACE V6`, `TRACE V6 vs LaMa`, etc.) under `/Users/srujansai/Desktop/Med Dataset/`.
   - If any of the 5 raster mask PNGs or 5 pixel-diff comparison PNGs (`original vs TRACE V6`, and `TRACE V6 vs LaMa` if masks/images exist locally) are missing from `Med Dataset/05_returns/medical/`, generate **strictly local, deterministic, non-generative pixel-diff PNGs** (absolute RGB difference + amplified diff visualization, zero external APIs, zero modifications to originals or candidates) inside `Med Dataset/05_returns/medical/owner_review_bundle_2026-12-27/masks_and_diffs/`. Report exact paths, byte sizes, pixel dimensions, SHA-256s, and measured `changed_pixel_count` / `max_abs_diff` booleans (NO OCR text, NO pixels displayed to hosted APIs).
5. **Catalog prior AI-review ledger & 25 Dec local `qwen2.5vl:7b` audit references:**
   - Locate local metadata references (exact path, byte size, SHA-256 — or explicit `NOT_FOUND` with searched roots) for prior Claude, Kimi, Sakana/Fugu, and Qwen review artifacts/ledgers AND the 25 Dec local `qwen2.5vl:7b` pair check referenced in `raw.md` `O-1221` (confirming only whether a local file exists and its hash/boolean summary — NEVER echoing clinical/OCR text into CP).
6. **Consolidate clean non-destructive local Owner Review Bundle + verified `MANIFEST.sha256`:**
   - Inside `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/owner_review_bundle_2026-12-27/` (copy-only; preserve all original locations untouched), stage:
     - `originals/` (5 JPEGs)
     - `track_a_ocr_txt/` (5 `.txt` files)
     - `track_b_trace_v6/` (5 `TRACE V6` PNGs)
     - `track_b_lama_fallback_conflict/` (5 `LaMa` PNGs)
     - `track_b_rejected_v1_black_paint/` (5 rejected v1 PNGs)
     - `track_b_rejected_crops/` (only if found)
     - `masks_and_diffs/` (5 per-box JSONs + raster masks + deterministic diff PNGs)
     - `gate_summaries/` (`OCR_GATE_SUMMARY_REV2_2026-12-26.json`, 23 Dec `OCR_GATE_SUMMARY.json`, `W2_TRACE_SUMMARY.json`, `reconstruction_report.json`, `OCR_GATE_SUPERSESSION_COMPARISON_NOTE_MED-RX-05.md`)
     - Generate `MANIFEST.sha256` covering every file in `owner_review_bundle_2026-12-27/` and verify `shasum -a 256 -c MANIFEST.sha256` exits `0`.
   - Update `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/09_OWNER_VISUAL_AND_CLINICAL_REVIEW_INDEX_MED-RX-05.md` with the bundle layout, exact metadata for all items (1–6), and explicit `MEDICAL_REVIEW_FINAL: NOT CLOSED` + `release_status: BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW` banners. Also generate `05_returns/medical/MANIFEST.sha256` or verify the bundle manifest cleanly.

### Acceptance Criteria & Return
- Write a **strictly G-PHI-clean metadata-only receipt** to:
  `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/L0-MED-ADDENDUM1-RECEIPT-2026-12-27.md`
- Include ONLY: commands run, exit codes, counts, exact paths, byte sizes, pixel dimensions, SHA-256 hashes, deterministic diff pixel counts, `MANIFEST.sha256` verify result, `NOT_FOUND` search roots, and gate statuses (`BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`, `MEDICAL_REVIEW_FINAL: NOT CLOSED`).
- Report completion to `L1-MED` (`orca_session_id:0f98fce1-617f-4730-a855-956b1458675c`) via Orca mail (metadata only), **then stand down cleanly** — zero extra worker loops.
