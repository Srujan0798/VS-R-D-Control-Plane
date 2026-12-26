# MED-RX-05 — 5-Prescription Closure Plan & Owner Decision Packet (2026-12-23)

**Author:** `L1-MED` (Control Plane `/Users/srujansai/Desktop/VS R&D CP`)  
**Reported to:** `VS-L2-ORCHESTRATOR` (`2a3aa31c-bfa3-4bac-8c7e-f7277890d696`)  
**Date:** 2026-12-23 IST  
**Privacy Guarantee:** ZERO PHI in this document. No real prescription image or real prescription text was opened by `L1-MED`. All references are paths, SHA-256 hashes, aggregate counts, and call/WhatsApp source records.  
**Release Status:** `BLOCKED_PENDING_OWNER_DECISIONS_AND_VISUAL_CLINICAL_REVIEW` (**DO NOT SEND** externally).

---

## 1. Ground-Truth Corrections to Dispatch Brief (Verified on Disk)

| # | Dispatch assumption | Verified ground truth on disk (2026-12-23) |
|---|---|---|
| 1 | 5 prescriptions named `WA0001`–`WA0005` under `02_memory/sources/transcripts/provided/2026-12-15/` | Exact filenames are **`IMG-20261215-WA0002.jpg` through `IMG-20261215-WA0006.jpg`** (`RX-01`..`RX-05`). `02_memory/sources/transcripts/provided/2026-12-15/` does **not** exist. Authoritative originals live at `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/` (all 5 SHA-256 verified intact below). |
| 2 | Check `MEDICAL_REVIEW_FINAL/review_packets/01_OCR_REVIEW_NOW/` | `/Users/srujansai/Desktop/MEDICAL_REVIEW_FINAL/` is **QUARANTINED (`NON_AUTHORITATIVE / NOT_ACCEPTED — INCIDENT EVIDENCE PACKAGE`)** from the 17 Dec hosted-route exposure; `review_packets/01_OCR_REVIEW_NOW/` **does not exist** there (folder was rebuilt 17 Dec 11:12–11:58 IST into `originals/`, `modified/`, `extractions/`, `PROTOCOL_v5.1.md`, `MED_RX_05_COMPACT_PACKAGE.zip`). `01_OCR_REVIEW_NOW/` exists only in the pre-rebuild incident snapshot at `/Users/srujansai/Desktop/Med Dataset/_autonomy/incident_evidence_2026-12-17_MEDICAL_REVIEW_FINAL_snapshot/MEDICAL_REVIEW_FINAL/review_packets/01_OCR_REVIEW_NOW/`, where `REVIEW_MANIFEST.md` marks all outputs `NON_AUTHORITATIVE pending route audit resolution` and its `originals/`, `protocol/`, and `text/` subdirectories are empty. **Do not touch, merge, or send `MEDICAL_REVIEW_FINAL/`.** |
| 3 | "Rights: 10/10 missing" | `Rights 10/10 missing` is **MediaCell's** release gate (`CURRENT_LIVE_STATE.md` §5), not Medical's. Medical's hard **DO NOT SEND** gate is **G-PHI + unresolved detector/T2 redaction closure + owner visual/privacy/clinical review + independent human gold**. |
| 4 | Call records 11, 12, 16, 22, 25 | **R11 (7 Dec)** & **R12 (8 Dec)** are Bengali medical **audio** (Track 1, already mechanically closed at 0 residual hits across 4 WAVs in `MEDICAL_FINAL_CLOSED_2026-12-17/`). **R16 (10 Dec 16:59)** is **Media Second Brain** (not Medical). Medical's commercial call is **R23 (17 Dec 11:35)**. **R22 (16 Dec 13:28)** and **R25 (20 Dec 20:04)** are the active RX calls. |
| 5 | Clean-paper only (Dec 16) vs latest Vinay WhatsApp (fresh 23 Dec 14:33 export) | Today's fresh export (`~/Downloads/WhatsApp Chat with Vinay Gahlot.zip`, 23 Dec 14:33) adds critical post-Dec-16 instructions: **18 Dec 22:50** Vinay explicitly asked `"can we put a complete white on top and bottom"` (after rejecting an earlier sample where `"Gender is still there"`); **19 Dec 13:07** Vinay wrote **`"we have got the erp data as well…I will share that with you"`** and **`"meanwhile check with any medical person / or any online medicine platfrom"`**. |

---

## 2. Source-Backed Requirements (Calls + WhatsApp)

| Source | Scope | Exact Requirement / Constraint | Status |
|---|---|---|---|
| **R11 (7 Dec)** & **R12 (8 Dec)** | Track 1 — Bengali Audio | Playable PII-removed Bengali audio samples via timestamped transcript→audio mapping; no report substitute. | Mechanically closed (`0` residual hits across 4 WAVs in `MEDICAL_FINAL_CLOSED_2026-12-17/`); owner listen/send only. |
| **R16 (10 Dec 16:59)** | Media Second Brain | Confidential TV-serial creative brain proposal. | `NO_CHANGE` for Medical. |
| **15 Dec WhatsApp (21:51–22:28)** | Track 2 — MED-RX-05 | Remove top patient info (name/gender/address) + digitize handwritten text (`IMG-20261215-WA0002..0006.jpg`). Full page preserved (no crop). MedGemma gated (HF 403) → Mac-local `qwen2.5vl:7b` (`127.0.0.1:11434`, verified live today). | Local candidate evidence exists; release blocked. |
| **R22 (16 Dec 13:28)** | Track 2 — MED-RX-05 | Doctors' handwriting unreadable (`"very pathetic for us"`): verify **2–3 medicine items** with Srujan's brother (ex-doctor) + Vinay checks contacts for medicine list; revenue via data-selling partner. | **OPEN** — brother verification + Vinay medicine list pending. |
| **R23 (17 Dec 11:35)** | Track 2 — Commercial | Selling de-identified medical data via trusted data-broker contacts funds Vault Stack research division & proprietary models. | Context / commercial bar: zero PII leaks, honest clinical validation. |
| **18 Dec WhatsApp (22:04–22:51)** | Track 2 — MED-RX-05 | Vinay: `"Please share it without date and the text in digital form"`, `"Gender is still there"`, **`"can we put a complete white on top and bottom"`**. Srujan acknowledged white-band is okay for now while working on cleaner removal in parallel. | **Owner decision D1** needed: Option A (clean-paper) vs Option B (white-band) vs Dual-track. |
| **19 Dec WhatsApp (11:23–13:07)** | Track 2 — MED-RX-05 | Vinay asked `"Ocr extraction, what's the accuracy now"`. Srujan honestly stated human gold from an independent clinician is required. Vinay replied: **`"we have got the erp data as well…I will share that with you"`** + **`"meanwhile check with any medical person / or any online medicine platfrom"`**. | **OPEN** — collect ERP data from Vinay + complete brother verification. |
| **R25 (20 Dec 20:04)** | Track 2 — MED-RX-05 | Vinay: `"this prescription thing now you can like this is not the highest priority"` (can take time; Video & OCR first). Srujan noted blur/white-band looks unprofessional and compared 7–8 variants. *(Note: Srujan sent live Theme A & B URLs to Vinay at 23 Dec 14:16–14:21 IST, unblocking RX wrap-up.)* | Benchmark complete (22 Dec); owner decision D1 pending. |

---

## 3. Verified On-Disk Technical State (Zero PHI Opened)

### 3.1 Authoritative Originals (Intact, Verified 2026-12-23)
Path: `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/`
- `IMG-20261215-WA0002.jpg` (`RX-01`) — `0888ff8266ba11c71fb6f7115bbe6c47e44bd4e5553f4493c8cc16abdf7ad259`
- `IMG-20261215-WA0003.jpg` (`RX-02`) — `4638a42921b35730612848e11222fcd935d781f72a6da4e4dacaf40b2c3c00ab`
- `IMG-20261215-WA0004.jpg` (`RX-03`) — `c4de5784387a8b4605118116a77e533782c396eea7ae332b39a9925f3fbc4c99`
- `IMG-20261215-WA0005.jpg` (`RX-04`) — `ce1d82786214b6a5923f92d3191ddd216da667c5abd6b6759da4cea1769b93d1`
- `IMG-20261215-WA0006.jpg` (`RX-05`) — `ac608224761279783b4dbcf59efa74dd7d1eccefaf6ce0efc3ddc715119c6e77`

### 3.2 Why We CANNOT Just Package & Ship Any Existing Image Set As-Is (Critical Technical Blocker)
1. **16 Dec Canonical Clean Lineage** (`work/rx_clean_redaction_2026-12-16/` & `MEDICAL_FINAL_CLOSED_2026-12-17/MED_RX_05_CANONICAL_W5W6_COMPACT.zip`, sha256 `39656d0692a2fbe56718c4d5a73ccc4d43493a8a475a28139f4b55d8b44aa770`): Mechanical QA `5/5 PASS`, OCR QA `5/5 PASS`, Hack7 `7/7 PASS` — **BUT** `approved_boxes=0`, `privacy_sufficiency_proven=false`, `ocr_accuracy_proven=false`, and date/gender defects were later found on real inspection.
2. **18–19 Dec `OWNER_REVIEW_PACKAGE/`**: Explicitly stamped **`REJECTED_NOT_FOR_SEND`** (owner rejected images for visible gender/glaring artificial effect; text files still contained `NAME`, `GENDER`, `AGE`, `ADDRESS`, `ALIAS NO`, `ENTRY NO`).
3. **20 Dec 11-Variant Real Comparison (`05_returns/medical/L2_RX_W3_COMPARISON_ACCEPTANCE_2026-12-20.json`)**:
   - Verdict: **`NO_VARIANT_QUALIFIES` (0/11 variants pass G1 PII)**.
   - Proven root cause: prior VLM box detectors emitted a schematic lattice (`x in [10,100]`, 20-unit y-steps, IoU 0.002–0.28) so **identity ink lay OUTSIDE the boxes** (10–56 strong identity hits leaked across all 11 variants, including `BLENDED_WHITE` leaking alias/entry on 3 pages).
4. **21 Dec Detector Replacement (`work/l2_1423/medical_rx/LOCAL_ONLY/W3_COMPARE/detector_replacement_2026-12-20/t2_gate.json`) — 80% THERE, UNFINISHED:**
   - New word-box detector (`T2_HARDMASK_WORD_BOX`) achieved **`identity_hits_strong=0` (`pii_zero_strong=true`) on 4/4 measured pages (`RX-01..04`)**!
   - **Remaining technical gaps preventing closure:**
     1. **`RX-05` is missing** from `t2_gate.json` (only 4 of 5 pages recorded).
     2. **`RX-01` failed readability** (`REPETITION_LOOP`, 1,375 `[unclear]` markers) — needs per-page OCR decoding guard (`repeat_penalty` / fallback).
     3. **`contact_phone: 2` fired on all 4 pages** — must be verified locally (printed hospital/clinic letterhead phone vs patient phone).
     4. **`diag_image_is_deliverable=false`** — only hard-mask diagnostic images exist; **zero final masked deliverable PNGs or post-mask OCR TXTs/JSONs** have been rendered from these replacement boxes yet.
5. **22 Dec Synthetic Redaction Benchmark (`05_returns/medical/MEDRX_L1_BENCHMARK_ACCEPTANCE_2026-12-22.json`, ACCEPTED):**
   - Benchmarked 7 runnable local approaches on 9 synthetic fixtures (LaMa & local diffusion `NOT_AVAILABLE`, disclosed).
   - **Recommended Option A (`color_threshold_inpaint`)**: 99.90% target removal, 6.3 px collateral, patch SSIM 0.9934, 13.1 ms/page — conditional on owner-gated 1-page chromatic-separability check on real prescriptions.
   - **Option B (`solid_fill_box` / Vinay's 18 Dec white-band)**: 95.74% removal, color-agnostic, visible flat block (7,123 px collateral), but explicitly permitted by Vinay on 18 Dec WhatsApp (`"can we put a complete white on top and bottom"`).
   - **Local runtime ready:** Mac-local Ollama verified live at `http://127.0.0.1:11434` with `qwen2.5vl:7b` (`digest 5ced39df…`).

---

## 4. Fastest Closure Plan (4 Steps — Zero Waste, Zero PHI Risk)

### Step 0 — Owner Decisions Required Now (Hard Gates — Agents Cannot Decide)
To close fast, Srujan only needs to answer **D1–D3** (D4 can be ruled in parallel before external send):

- **D1 — Redaction Method (Pick One):**
  - **D1-Fast (Recommended for immediate closure):** **Dual-Output — Ship Option B (Clean White-Band Top/Bottom on T2-verified replacement boxes) NOW** to satisfy Vinay's explicit 18 Dec WhatsApp request (`"can we put a complete white on top and bottom"`) with guaranteed zero-ink-residue safety, **AND** run the 1-page gated `color_threshold_inpaint` chromatic-separability check in parallel for V2 clean-paper polish.
  - **D1-OptionA:** **Clean-Paper Ink Removal (`color_threshold_inpaint`) ONLY** — authorize gated 1-page chromatic-separability check first, then apply to 5/5 if ink is chromatically separable (fallback to Option B if black-on-black).
  - **D1-OptionB:** **White-Band ONLY** on T2-verified replacement boxes (fastest, color-agnostic, matches Vinay's 18 Dec ask).
- **D2 — Authorize Local L0 Finalization Run (Zero Hosted PHI):**
  - Authorize `L1-MED` to dispatch one bounded local-only `L0-MED` contract in `/Users/srujansai/Desktop/Med Dataset` (`wks_5155d43541502d4b`) using **local Python (`/usr/local/bin/python3`) + local Ollama `qwen2.5vl:7b` (`127.0.0.1:11434`) ONLY** (no hosted model ever reads any real image/text) to close the 4 technical gaps above and build the single local Owner Review Pack.
- **D3 — Independent Reviewer & Permitted Masked Representation:**
  - Confirm **independent reviewer identity** (e.g., Srujan's brother, ex-doctor, or another named clinician/pharmacist) AND explicitly permit sharing **masked-only PNGs + extracted medicine lines** (never unmasked originals) with that reviewer for the 2–3 medicine verification & human gold transcription.
- **D4 — Standing Governance Rulings (Required Before Any External Send to Vinay/Brokers):**
  - (a) `opencv-python 5.1.0.95` disposition (keep / restore / remove),
  - (b) Confirm exposed HF token rotated outside chat,
  - (c) Confirm Desktop `/Users/srujansai/Desktop/MEDICAL_REVIEW_FINAL/` stays retained/archived as non-authoritative incident evidence.

### Step 1 — Local L0 Execution (~15–25 min once D1+D2 approved)
`L1-MED` dispatches ONE complete version contract (`L1-MED-RX05-CLOSURE-V1`) to `L0-MED` in `/Users/srujansai/Desktop/Med Dataset`:
1. Complete `T2_HARDMASK_WORD_BOX` on **`RX-05`** so **5/5 pages** have verified `identity_hits_strong == 0`.
2. Fix **`RX-01` repetition loop** in local Ollama `qwen2.5vl:7b` call (bounded `repeat_penalty` / retry fallback) so **5/5 pages pass G2 readability** (`chars >= 500`, clean stop, zero repetition loops).
3. Run local-only script check on **`contact_phone: 2`**: verify whether the 2 hits are printed hospital/clinic letterhead numbers vs patient phone numbers; if patient phone, expand T2 box and re-gate to `0`.
4. Render **5 final masked deliverable PNGs** using Srujan's chosen D1 method (`Option B` white-band and/or `Option A` `color_threshold_inpaint`), then run **fresh local `qwen2.5vl:7b` OCR strictly on the masked PNGs** (never on originals) to emit 5 clean TXT + 5 structured JSON files (zero identity keys).
5. Assemble ONE clean, local-only review folder `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/OWNER_REVIEW_PACK/` containing:
   - `masked_pngs/RX-01..RX-05.png` (lossless) + `masked_jpg95/RX-01..RX-05.jpg` (compact)
   - `ocr_from_masked/RX-01..RX-05.{txt,json}`
   - `OWNER_VISUAL_CHECKLIST.md` (5-row sign-off table: Boxes OK / Zero PII Visible / Clinical Text Intact / Pass-Fail)
   - `BROTHER_VERIFY_PACKET/` (masked-only images + blank medicine verification template for 2–3 items / human gold, strictly per D3)
   - Zero-PHI `CLOSURE_QA_MANIFEST.json` (hashes, T2 5/5 results, G1/G2 pass counts) copied to `05_returns/medical/` for `L1-MED` verification.
   - **Hard rule:** `L0-MED` runs scripts only and NEVER loads real prescription text or images into any hosted model context.

### Step 2 — Owner Visual & Clinical Review (~10 min, Srujan on Local Mac)
1. Srujan opens `OWNER_REVIEW_PACK/masked_pngs/RX-01..RX-05.png` locally (side-by-side with originals if desired).
2. Confirms all 9 identity fields (`NAME`, `GENDER`, `AGE`, `ADDRESS`, `ALIAS_NO`, `ENTRY_NO`, `VISIT_DATE`, `PHONE`, `DOB`) are completely gone on all 5 pages and no clinical Rx line/doctor signature is clipped.
3. Records sign-off (`approved_boxes=5/5`, visual/aesthetic/privacy/clinical PASS/FAIL per page) in `OWNER_VISUAL_CHECKLIST.md`.

### Step 3 — Independent Medical Verification (Brother + Vinay's ERP Data)
1. **Brother verification (R22 + 19 Dec WhatsApp):** Srujan sends **only the D3-approved masked images/medicine lines** from `BROTHER_VERIFY_PACKET/` to his brother to verify 2–3 medicine items (and ideally transcribe all 5 Rx medicine lists as independent human gold).
2. **Vinay ERP medicine list (19 Dec 13:07 WhatsApp):** Srujan sends the 2-line WhatsApp follow-up below to request the ERP data Vinay offered (`"we have got the erp data as well…I will share that with you"`).

### Step 4 — Final Gold Scoring, Handoff Packaging & L1→L2 Closure
1. Once Srujan drops brother's transcription + (optionally) Vinay's ERP medicine list locally, `L0-MED` runs local `rx_compare.py` to compute **honest, human-gold-backed medicine accuracy** (no fabricated numbers, no model-derived pseudo-gold).
2. `L0-MED` builds final **`MED_RX_05_FINAL_MASKED_HANDOFF_2026-12-23.zip`** (`< 9.5 MB`, **masked copies ONLY**, zero originals, zero `MEDICAL_REVIEW_FINAL` files, full SHA-256 manifest, `testzip=None`).
3. `L1-MED` independently verifies hashes/manifests (zero PHI opened) and reports `CLOSED_READY_FOR_OWNER_SEND` to `VS-L2-ORCHESTRATOR`.
4. **Srujan** makes the final send decision to Vinay. Agents never send externally.

---

## 5. Owner-Send Drafts (NOT SENT — Srujan Reviews & Sends Personally)

### Draft A — Message to Srujan's Brother (After Step 2 Visual Pass & D3 Confirmation)
> Hey, could you help me quickly verify 2–3 handwritten medicine names/dosages from 5 de-identified prescriptions? All patient details are masked out — I just want a real medical eye to check what the doctor wrote so we don't rely only on AI OCR. I'll send the masked images once you're free.

### Draft B — Message to Vinay on WhatsApp (Short, Plain Srujan Register)
> Hi Vinay, now that Video Finder and Contract OCR are live for your test, I'm wrapping up the 5 prescriptions next. You mentioned on 19 Dec that we also have the ERP data — could you share that when you get a chance? I'm also getting the handwritten medicine names cross-checked by a medical person on our masked copies so we can give you real verified accuracy.
