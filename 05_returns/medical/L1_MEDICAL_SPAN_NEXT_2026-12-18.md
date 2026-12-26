# L1 MEDICAL SPAN — NEXT 2026-12-18 — RETURN

**Packet:** `L1-MEDICAL-SPAN-W1-2026-12-18`
**Date:** 2026-12-18
**Status:** `PARTIAL`
**Release:** `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`
**privacy_sufficiency_proven:** `false` — **ocr_accuracy_proven:** `false`
**Dispatch note:** Claude L0 sessions were dead (ECONNREFUSED). L1 span W1 executed this packet alone. No agents created, no messages sent, no OCR started, no protected file edited.

---

## File inventory — counts and hashes only

Tree: `work/rx_real_from_reviews_2026-12-17/`

| Item | Count | Detail |
|---|---|---|
| `redacted/` | 5 | output_sha256 per file verified against the 2026-12-17 L1 table (below) |
| `masks/` | 5 | mask_sha256 per file verified against the 2026-12-17 L1 table (below) |
| `qa/` | 5 | 30 scalar keys each, `schema_version=1` |
| `ocr/manifest.json` | 1 | 6253 bytes, sha256 `ad4b2c2120b2cb5012f096087a03613d542d73f26af9d9a842270e87d8965a8c` |
| `text/` | 5 | present on disk per 2026-12-17 inventory; not opened this run (2463/646/1160/3302/2091 bytes) |

### qa/ file hashes (sha256)

```
dbbc0162f421c914c6d501bc291bbd66152b68e10d905699c717c45b70efd47b  IMG-20261215-WA0002_redact.json
18b7e6c49a9dd152d417930ae3a81beaa8b50a4a9fc2326dedd5b7666bd4badf  IMG-20261215-WA0003_redact.json
0b534a6a86c60abb86e78f04694f9f400fba5efdbc11aaee7f41a0316714dea8  IMG-20261215-WA0004_redact.json
59dc3b78353eda3869cac5181613041d5932521575ed073e1648d855dc5845e1  IMG-20261215-WA0005_redact.json
b913871d0661532af4990ac26c7b87328e63596d8594791cc45826e58f32f1f2  IMG-20261215-WA0006_redact.json
```

### Verified internal hashes (re-checked 2026-12-18 against the 2026-12-17 L1 return — identical)

```
WA0002  source eea3a298d891b514789870ba9a7d6cb01bc35f617e1919b56633f8ee71230c38  output e412eb174d9d1c5ad2028c29c88c2499363086900f41b1e321c4eb692eb26db0  mask 8f001248c76af4d06cba2e2f73ae8cf127e81a18faca3b0babb36598b996c1a0
WA0003  source 8dbc5b7ceebca6d7e5a7bca28178959be6075c16ec9ccf42e3b63462eda176ad  output 475bf5098817308ba0701e9240f5abcfa7c84a7138d7e7ce083d29d09b582295  mask 71014428c1d76f3a2321b6777e52229b9820e3e5d2a17baa99286a90c860880a
WA0004  source 6589b8c4842e468aff3b9f80df83714e5e18f125be028dd14cc04c63e264a274  output 6e60d42b13845bec98c8a85dec5c28b2546779694adadec184f2bff8df2c2c6e  mask 13d43d84a3d0ab5fca0172a4e0e67c9017bc50ae1164736c820360647b6ee4e4
WA0005  source 037da19ce88851fdcd13501683ea76dc638b22cc178a03b461e9216aa3a7829f  output 3264257890fce82afe12cbd8299465c2a4159da95acd0066a1b4a47a1eaffaeb  mask c4340908e6dc71dfabe7471140cefeb05b51e483dff205c811c8b7d30e58c9c9
WA0006  source 7e6b8e9ac0e7b876e25813165585e18d7ce5a4c1ed9bb824675fb2ff9982e0f3  output cdcab26073947417024a84950959ec3999351f72b5a88ec1d3d9acfd28581f8b  mask 6be0a88b12529f884c78116c0fa7060c5d77661d4ed78cbade8e7b3a6bce861b
```

### Mechanical QA counts (numbers only)

All five pages: `residual_dark_components=0`, `outside_diff_pixels=0`, `max_black_fraction_in_any_box=0.0`, `band_tesseract_words_conf_ge_40=0`. WA0002: `band_tesseract_lowconf_words=4`, max confidence 15.02. Kept-medication counts (metadata, unchanged from 2026-12-17): WA0002 11, WA0003 0 (fail-closed), WA0004 1, WA0005 14, WA0006 8. No text fields were read or copied this run.

---

## The exact missing review

**The owner visual and clinical review gate has not happened.** Specifically missing, both owner-only:

1. **Owner visual review (privacy):** the owner has not looked at the five redacted images against their originals and has not issued a per-image PASS/FAIL on identity-band and footer-phone unreadability. Mechanical PASS on all five is not this review. WA0002's 4 low-confidence band words remain unresolved by any human eye.
2. **Owner clinical review (accuracy):** the owner has not reviewed the OCR-derived medication rows (34 kept rows and 45 uncertain rows across five pages, per the counts above) and has not issued per-page clinical PASS/FAIL.

Until both verdicts exist in `05_returns/medical/`, `privacy_sufficiency_proven` stays `false`, `ocr_accuracy_proven` stays `false`, and release stays `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`.

---

## Next action

- L0 (when reachable) executes `04_dispatch/outbox/L0-MEDICAL-SPAN-NEXT-2026-12-18.md`: deliver the review pack to the owner, collect both sign-offs. No OCR relaunch (`OCR_COMPLETE` already in the log; pid 27778 exited `valid=5/5`). No edits to `redact_real.py`, `rx_ocr_local_new.py`, or the shared schema (the Telea-sentence schema mismatch stays owner-gated). No API transfer of patient data; G-PHI closed.
- L1 span W1: this packet is the end of this window's work. Stop here.

**Not `VERIFIED_COMPLETE`. A protocol file is not completion.**
