# L1-MED return — MED-RX closure

Dispatch: L1-MED-MEDICAL-RX-CLOSURE-2026-12-23
From: L0-MED (Medical Dataset Intelligence, wks_72b93b7cd9670028)
To: L1-MED
Date: 2026-12-23
Deadline: 2026-12-24T23:59:00+05:30
Status: **COMPLETE WITH OWNER GATES OPEN** — all mechanical acceptance artifacts are on disk with hashes; privacy and clinical sufficiency remain unproven by design.

No patient text and no clinical value appears in this return. All patient-level
detail stays in the workspace under `LOCAL_ONLY/`.

---

## 1. Result scoreboard

| Gate | Result |
|---|---|
| Reconstructed pages | 5/5, outside-mask changed pixels 0, residual dark 0, identity values (strong) 0 |
| OCR records | 5/5 schema-valid, identity key hits (strong) 0 |
| Medicine verification | 15 checked, 0 OK, 0 UNRESOLVED, 15 ABSTAIN |
| Independent reviewer | PENDING_VINAY_DESIGNATION |
| Privacy sufficiency | NOT PROVEN |
| Clinical accuracy | NOT PROVEN |
| Release | OWNER-BLOCKED |
| WAV blanks | 4/4 playable |

---

## 2. Acceptance artifacts and hashes

### 2.1 Five reconstructed full-page PNGs
`work/rx_real_from_reviews_2026-12-17/redacted_v2/`

| Page | Bytes | SHA-256 |
|---|---|---|
| IMG-20261215-WA0002.png | 2,743,011 | `6d31ccafbda85f01f2f1675c7a1b78cd4c60f199248f5866772be04a5b296be8` |
| IMG-20261215-WA0003.png | 2,778,461 | `9b98ae87d2343cd0fb5b854358576eb006e7eb406aa7d61c2bb5c43265a34bb9` |
| IMG-20261215-WA0004.png | 2,695,640 | `fe6b0bf51e34859939d95eb5f8f51c0469af02c347ab2d264680ffb216e9b3ea` |
| IMG-20261215-WA0005.png | 2,814,935 | `9732e7f5b09f4d5310cb4851e2a5596ab372279e3d5bce138ae14808e88abd2e` |
| IMG-20261215-WA0006.png | 2,390,466 | `74aee346b361ac3664ec9431f963b2d1b7d69b9cc0cd101e5bd00dfc4ba8a234` |

Per page: dimensions preserved, PNG RGB, no metadata text chunks. Mask fraction
3.3–4.7 %. An independent QA pass measured **rim dark 0, interior dark 0,
outside-mask changed pixels 0** on all five.

### 2.2 Five OCR records (rx-2-v6)
`work/rx_real_from_reviews_2026-12-17/ocr_v2/`

| Record | Page | Bytes | SHA-256 |
|---|---|---|---|
| RX-01.json | WA0002 | 20,339 | `83860a1b835790edf3b3033e2cb697b239fb68e1686de6ddd0695c2cc5ab5eaa` |
| RX-02.json | WA0003 | 24,594 | `f01737fe8ac367afb838ab774f83ef91d7a73a7944f997191de16079e8391bcc` |
| RX-03.json | WA0004 | 20,175 | `e21b8afb0118df1e6479a83b2eed763bb5676a68a4a3814ac6699f6147089b1b` |
| RX-04.json | WA0005 | 23,848 | `89e4a29ed2d8a7cef8b85d820638d1dd37ea170862bd9b360aec16f76c5c31d9` |
| RX-05.json | WA0006 | 15,431 | `c427467fef666de6f7b65fae93a96efc65cad688884f12455ac169f6d672ea40` |

`enriched_schema_valid=true` on 5/5 against the local rx-2 schema.
`identity_key_hits` (strong) = 0 on every page (weak signals: 22 total, all
1–2 character sex, ticket-count or department tokens; reported separately).

### 2.3 W1 ink ledger and counts
- `work/rx_real_from_reviews_2026-12-17/LOCAL_ONLY/W1_INK_LEDGER.json` — per page: 12 identity field boxes marked (name/geometry/ink type only, never a value), complaint-zone lines, tick states, 136 blue-ink line crops with transcripts and HIGH/MED/LOW grades.
- `work/rx_real_from_reviews_2026-12-17/CP_SAFE/W1_COUNTS.json` — sha256 `041b83d310f957da063b39ebd74ea3f7bf638e08749c52e9e48dd6fcab01db01`; counts/enums/hashes only, `clinical_strings_emitted: false`.
- Grades: HIGH 1, MED 35, LOW 91, 9 lines failed local inference (HTTP 500 after retries; recorded as failed, not graded).

### 2.4 W4 QA summary and release document
- `work/rx_closure_2026-12-23/CP_SAFE/W4_QA_SUMMARY.json` and `.md`
- `work/rx_real_from_reviews_2026-12-17/CP_SAFE/W4_RELEASE_SUMMARY.json`
- `work/rx_real_from_reviews_2026-12-17/RELEASE_DOCUMENT.md`

W4 totals: pages 5 · outside diff 0 · rim dark 0 · interior dark 0 · metadata PII 0 · schema valid 5/5 · identity hits 0 · pairing 5 pairs / 0 orphans · clinical SSIM min 0.9992 (bbox-neutralised 1.0) · PSNR min inf · solid 8×8 blocks 8 (flat pure-white paper patches, texture variance 203–280).

### 2.5 Independent reviewer designation
`work/rx_real_from_reviews_2026-12-17/INDEPENDENT_REVIEWER_DESIGNATION.md`
Status **PENDING_VINAY_DESIGNATION**: no clinician/pharmacist named yet. It defines the permitted masked representation (certified redacted pages and header-free line crops only), the review protocol (gold line transcription, 2–3 medicine items per Rx, field verification, per-page attestation) and the local-only delivery method.

### 2.6 WAV playability
`work/rx_closure_2026-12-23/CP_SAFE/WAV_PLAYABILITY.json` and `.md` (4/4 playable)

| File | Duration | RMS dBFS | Peak dBFS | SNR dB | Clipping | Decode errors |
|---|---|---|---|---|---|---|
| dp_S1.blank.wav | 123.2 s | −35.1 | −5.9 | 84.9 | 0 | 0 |
| dp_S2.blank.wav | 243.7 s | −45.2 | −15.9 | 74.8 | 0 | 0 |
| tc_S1.blank.wav | 408.7 s | −32.2 | −4.1 | 87.8 | 0 | 0 |
| tc_S2.blank.wav | 176.9 s | −30.5 | −4.9 | 89.5 | 0 | 0 |

SNR caveat: large digitally silent spans put the noise floor at the −120 dBFS meter floor, so SNR is effectively RMS + 120 dB and is not a speech-quality number.

### 2.7 Complete manifest
`work/rx_real_from_reviews_2026-12-17/CP_SAFE/COMPLETE_MANIFEST.json`
50 files / 27,214,852 bytes · SHA-256 `622f82798de5a240d484df68654b8a8e30983ddb68ce7bb21e9917782e53bd94`
(sidecar `COMPLETE_MANIFEST.sha256`). It covers all acceptance artifacts,
masks, diff maps, templates, scripts and baseline snapshots.

---

## 3. Method (one line each)

- **TRACE (redaction):** print-mask ECC registration → per-page median template of the other four pages → value boxes from prior field geometry + local word-OCR matching of the owner's benchmark identity values → mask non-template ink and blue ink inside known value spans, never fixed labels → non-generative fill (template × local illumination + matched noise, 2 px feather hardened to full replacement on ink) → residual sweep with two local readers, ≤2 retries, fail closed. Composite over the original ⇒ zero outside-mask change.
- **Two-reader OCR:** qwen2.5vl:7b (local) + Tesseract 5.5.5 eng; agreement ≥ 0.65 keeps a line, otherwise ABSTAIN; numbers only from the agreed transcript; 41-entry local lexicon, licence UNVERIFIED_OWNER_GATE.
- **Providers:** all prescription pixels and text were processed by Mac-local Ollama at 127.0.0.1:11434; no hosted model saw prescription content.

---

## 4. Dependencies and blockers

1. **Second OCR-specialised VLM MISSING.** Only `qwen2.5vl:7b` exists in local Ollama; olmOCR / GLM-OCR / PaddleOCR-VL are not installed. No download was attempted. Tesseract was used as the fallback second reader (different family, not a handwriting reader). Consequence: 132/136 lines ABSTAIN and all 15 medicine checks ABSTAIN rather than guess.
- **Independent reviewer not designated** (Vinay). Blocks privacy and clinical sufficiency.
- **Owner visual/clinical review pending.** Blocks release.
- **No human gold transcription.** Blocks measured accuracy.
- **Indian Medicine Dataset absent / licence unverified.** Minimal closed-form lexicon used.

---

## 5. Honest gaps

- No 100 % claim: mechanical erasure is certified only for locatable and re-readable identity values; complete age/sex erasure is not provable without gold.
- Blue handwriting outside known identity value spans is preserved; an unreadable handwritten identity value there would survive.
- Raw clinical-region SSIM is 0.9992–0.99995, not exactly 1.0, only because SSIM windows overlap changed mask pixels; PSNR is inf and bbox-neutralised SSIM is 1.0.
- Date and visit-date are masked; the owner decision on date policy is still open (reversible by rerun; originals intact).

---

## 6. Process notes (no patient content)

1. **External archival mid-run.** At 20:33 IST an external job moved several working trees (including this output package, `rx_theme`, `rx_v6_geom`, the 16 Dec canonical tree and the WAV inputs) into `_archive_2026-12-23/`. I restored them by copy, left the archive intact, and re-verified every protected tree byte-identical against the pre-run baseline. The pre baseline and the mid-run snapshot are both kept in `LOCAL_ONLY/`.
2. **Foreign artifacts.** `redacted_v2/RX-01..05.png` were written by a different concurrent session and are not part of this lineage; they are untouched and documented in `redacted_v2/FOREIGN_ARTIFACTS_NOT_THIS_RUN.md`.
3. **Context-exposure note.** During the workspace survey one pre-existing comparison JSON containing identity strings was opened by the agent; no string from it was reproduced in any artifact or in this return, but the owner should treat it as a context-exposure note.
4. **No modification of protected trees.** `work/rx_clean_redaction_2026-12-16/` (50 files) and `MEDICAL_REVIEW_FINAL/` (20 files) are byte-identical to pre-run hashes; the originals inbox and WAV inputs are also unchanged.

---

## 7. Where to read the result

Release document: `work/rx_real_from_reviews_2026-12-17/RELEASE_DOCUMENT.md`
Reviewer designation: `work/rx_real_from_reviews_2026-12-17/INDEPENDENT_REVIEWER_DESIGNATION.md`
Complete hash manifest: `work/rx_real_from_reviews_2026-12-17/CP_SAFE/COMPLETE_MANIFEST.json`

Owner action items: name the independent reviewer (Vinay), decide date masking
(Vinay), approve the local-only route (Srujan), and complete the visual review.
