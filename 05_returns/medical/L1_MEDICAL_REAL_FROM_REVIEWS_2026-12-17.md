# L1 MEDICAL — REAL FROM REVIEWS 2026-12-17 — RETURN

**Packet:** `L1-MEDICAL-2026-12-17-RX-REAL-FROM-REVIEWS-003`  
**Date:** 2026-12-17 20:52 IST  
**Status:** `PARTIAL` — five certified redacted images exist. Local two-pass OCR finished at 21:16 IST. Manifest `ad4b2c2120b2cb5012f096087a03613d542d73f26af9d9a842270e87d8965a8c`, 6253 bytes, overall schema PASS, `ocr_accuracy_proven` false, release `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`. Kept medications: WA0002 11, WA0003 0, WA0004 1, WA0005 14, WA0006 8. Not a release.

---

## Redaction QA — five images, all mechanical PASS

| Image | source_sha256 | output_sha256 | mask_sha256 | change_fraction | changed_inside_mask | residual_dark_components | outside_diff_pixels | max_black_fraction | sweep_code | band_tesseract_words_conf_ge_40 | band_tesseract_lowconf_words | privacy_sufficiency_proven |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IMG-20261215-WA0002 | eea3a298d891b514789870ba9a7d6cb01bc35f617e1919b56633f8ee71230c38 | e412eb174d9d1c5ad2028c29c88c2499363086900f41b1e321c4eb692eb26db0 | 8f001248c76af4d06cba2e2f73ae8cf127e81a18faca3b0babb36598b996c1a0 | 0.1476 | 266530 | 0 | 0 | 0.0 | PASS | 0 | 4 | false |
| IMG-20261215-WA0003 | 8dbc5b7ceebca6d7e5a7bca28178959be6075c16ec9ccf42e3b63462eda176ad | 475bf5098817308ba0701e9240f5abcfa7c84a7138d7e7ce083d29d09b582295 | 71014428c1d76f3a2321b6777e52229b9820e3e5d2a17baa99286a90c860880a | 0.1649 | 302006 | 0 | 0 | 0.0 | PASS | 0 | 0 | false |
| IMG-20261215-WA0004 | 6589b8c4842e468aff3b9f80df83714e5e18f125be028dd14cc04c63e264a274 | 6e60d42b13845bec98c8a85dec5c28b2546779694adadec184f2bff8df2c2c6e | 13d43d84a3d0ab5fca0172a4e0e67c9017bc50ae1164736c820360647b6ee4e4 | 0.1680 | 307384 | 0 | 0 | 0.0 | PASS | 0 | 0 | false |
| IMG-20261215-WA0005 | 037da19ce88851fdcd13501683ea76dc638b22cc178a03b461e9216aa3a7829f | 3264257890fce82afe12cbd8299465c2a4159da95acd0066a1b4a47a1eaffaeb | c4340908e6dc71dfabe7471140cefeb05b51e483dff205c811c8b7d30e58c9c9 | 0.1734 | 316365 | 0 | 0 | 0.0 | PASS | 0 | 0 | false |
| IMG-20261215-WA0006 | 7e6b8e9ac0e7b876e25813165585e18d7ce5a4c1ed9bb824675fb2ff9982e0f3 | cdcab26073947417024a84950959ec3999351f72b5a88ec1d3d9acfd28581f8b | 6be0a88b12529f884c78116c0fa7060c5d77661d4ed78cbade8e7b3a6bce861b | 0.1699 | 296199 | 0 | 0 | 0.0 | PASS | 0 | 0 | false |

**Method:** V6 TRACE blank-paper template, top identity band plus footer phone, certified residual sweep  
**All five:** `mechanical_result=PASS`, `residual_dark_components=0`, `outside_diff_pixels=0`, `max_black_fraction=0.0`, `band_tesseract_words_conf_ge_40=0`  
**WA0002:** `band_tesseract_lowconf_words=4` (max confidence 15.02)  
**privacy_sufficiency_proven:** `false` (all five) — requires owner visual review

---

## OCR — local qwen2.5vl:7b, two reads per page

- Pid 37202 exited with `OCR_FATAL=ENRICHED_SCHEMA_INVALID_IMG-20261215-WA0002` because the shared schema still requires the old Telea method sentence. That sentence was not stamped onto this run.
- Pid 56938 was stopped at 21:03 IST. WA0003 and WA0004 each returned `NOT_COMPLETE` twice, about 99 seconds a call, at the 4096-token cap. WA0005 completed on that pid: 14 medications, 14 uncertain, schema PASS, 76.590 seconds.
- Pid 87127 was stopped at 21:13 IST. WA0003 attempt 2 and attempt 3 at 8192 tokens both returned `NOT_COMPLETE:length`. Attempt 4 was in flight and was stopped.
- Pid 27778 exited after `OCR_COMPLETE|valid=5/5`. Do not start another copy. The log already contains `OCR_COMPLETE`.
- WA0002: 11 medications, 11 uncertain, `passes_agree` true, 1156 tokens each read, 48.120 seconds.
- WA0003: 0 medications kept, 2 uncertain, `passes_agree` true, 295 tokens each read, 13.609 seconds, repeat penalty 1.2. The zero is the fail-closed result of the two reads. It is not a claim that the page has no prescription.
- WA0004: 1 medication kept, 10 uncertain, `passes_agree` true, 553 tokens each read, 78.329 seconds, repeat penalty 1.2.
- WA0005: 14 medications, 14 uncertain. The completion log said schema PASS in 76.590 seconds. The final manifest row was restored from the keep file, so `passes_agree` is unset and the enriched-schema flags are absent on that row.
- WA0006: 8 medications, 8 uncertain, `passes_agree` true, 931 tokens each read, 49.611 seconds, 4096-token budget, no penalty.
- `ocr_accuracy_proven` stays false. These counts are metadata. They are not an accuracy score.

---

## Inventory — files on disk

```
work/rx_real_from_reviews_2026-12-17/
├── redacted/
│   ├── IMG-20261215-WA0002.png (e412eb174d9d1c5ad2028c29c88c2499363086900f41b1e321c4eb692eb26db0)
│   ├── IMG-20261215-WA0003.png (475bf5098817308ba0701e9240f5abcfa7c84a7138d7e7ce083d29d09b582295)
│   ├── IMG-20261215-WA0004.png (6e60d42b13845bec98c8a85dec5c28b2546779694adadec184f2bff8df2c2c6e)
│   ├── IMG-20261215-WA0005.png (3264257890fce82afe12cbd8299465c2a4159da95acd0066a1b4a47a1eaffaeb)
│   └── IMG-20261215-WA0006.png (cdcab26073947417024a84950959ec3999351f72b5a88ec1d3d9acfd28581f8b)
├── masks/
│   ├── IMG-20261215-WA0002_mask.png (8f001248c76af4d06cba2e2f73ae8cf127e81a18faca3b0babb36598b996c1a0)
│   ├── IMG-20261215-WA0003_mask.png (71014428c1d76f3a2321b6777e52229b9820e3e5d2a17baa99286a90c860880a)
│   ├── IMG-20261215-WA0004_mask.png (13d43d84a3d0ab5fca0172a4e0e67c9017bc50ae1164736c820360647b6ee4e4)
│   ├── IMG-20261215-WA0005_mask.png (c4340908e6dc71dfabe7471140cefeb05b51e483dff205c811c8b7d30e58c9c9)
│   └── IMG-20261215-WA0006_mask.png (6be0a88b12529f884c78116c0fa7060c5d77661d4ed78cbade8e7b3a6bce861b)
├── qa/
│   ├── IMG-20261215-WA0002_redact.json
│   ├── IMG-20261215-WA0003_redact.json
│   ├── IMG-20261215-WA0004_redact.json
│   ├── IMG-20261215-WA0005_redact.json
│   └── IMG-20261215-WA0006_redact.json
├── text/
│   ├── IMG-20261215-WA0002.txt (2463 bytes)
│   ├── IMG-20261215-WA0003.txt (646 bytes)
│   ├── IMG-20261215-WA0004.txt (1160 bytes)
│   ├── IMG-20261215-WA0005.txt (3302 bytes)
│   └── IMG-20261215-WA0006.txt (2091 bytes)
└── ocr/
    └── manifest.json (6253 bytes, sha256 ad4b2c2120b2cb5012f096087a03613d542d73f26af9d9a842270e87d8965a8c)
```

---

## Protocol compliance

- Source images (16 Dec canonical) **unchanged** — byte-identical hashes preserved.
- No crop, no black box, no solid fill, no paste artifact outside target region.
- `MEDICAL_REVIEW_FINAL` **not touched**.
- No pip install, no weight download, no MedGemma label.
- No Nilesh zip change, no message to Vinay/Nilesh, no question to Srujan.
- Pid 37202, pid 56938, pid 87127, and pid 27778 are dead. `OCR_COMPLETE` is in the log. Do not start another OCR process.

---

## Verdict

**PARTIAL** — redaction QA complete (5/5 PASS). Schema-valid two-pass reads exist for all five pages. `ocr_accuracy_proven` is false. Privacy is false. Release is `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`. Not `VERIFIED_COMPLETE`.
