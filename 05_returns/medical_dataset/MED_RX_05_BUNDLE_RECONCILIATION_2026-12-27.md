# MED-RX-05 Bundle Reconciliation Receipt (27 Dec 2026)

**Control-plane receipt — metadata only.** Zero OCR text, zero clinical terms, zero patient identifiers.

**Gate status:** `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW` — unchanged, not upgraded.

---

## File counts

| Class | Count |
| :--- | :--- |
| Original prescription images (JPEG) | 5 |
| TRACE V6 erased PNGs | 5 |
| LaMa re-emit PNGs | 5 |
| Quarantined v1 black-paint PNGs | 5 |
| Per-box mask evidence JSON | 5 |
| OCR/HTR TXT transcriptions | 5 |
| OCR gate summaries (JSON) | 2 (1 superseded, 1 Rev2 current) |
| OCR gate supersession/comparison note (MD) | 1 |
| Owner review index (MD) | 1 |

---

## Artifacts — exact paths, byte sizes, pixel dimensions, SHA-256

### Originals (immutable)
| RX | Path | Dims | Bytes | SHA-256 |
|:---|:---|:---|:---|:---|
| RX-01 | `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/IMG-20261215-WA0002.jpg` | 1132×1600 | — | `0888ff8266ba11c71fb6f7115bbe6c47e44bd4e5553f4493c8cc16abdf7ad259` |
| RX-02 | `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/IMG-20261215-WA0003.jpg` | 1147×1600 | — | `4638a42921b35730612848e11222fcd935d781f72a6da4e4dacaf40b2c3c00ab` |
| RX-03 | `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/IMG-20261215-WA0004.jpg` | 1146×1600 | — | `c4de5784387a8b4605118116a77e533782c396eea7ae332b39a9925f3fbc4c99` |
| RX-04 | `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/IMG-20261215-WA0005.jpg` | 1142×1600 | — | `ce1d82786214b6a5923f92d3191ddd216da667c5abd6b6759da4cea1769b93d1` |
| RX-05 | `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/IMG-20261215-WA0006.jpg` | 1145×1600 | — | `ac608224761279783b4dbcf59efa74dd7d1eccefaf6ce0efc3ddc715119c6e77` |

### TRACE V6 erased PNGs (primary candidate)
| RX | Path | Dims | Bytes | SHA-256 |
|:---|:---|:---|:---|:---|
| RX-01 | `/Users/srujansai/Desktop/Med Dataset/work/rx_real_from_reviews_2026-12-17/redacted_v2/RX-01.png` | 1132×1600 | 2,299,862 | `ad75b7ee5e62b3475f59457299ffb52f91cd105cf41886e902407b04020e0fef` |
| RX-02 | `/Users/srujansai/Desktop/Med Dataset/work/rx_real_from_reviews_2026-12-17/redacted_v2/RX-02.png` | 1147×1600 | 2,310,733 | `18b2f921a3a6da8d0a1c00e021f035ecf43c3e2cb20138d31751290880b4ddb9` |
| RX-03 | `/Users/srujansai/Desktop/Med Dataset/work/rx_real_from_reviews_2026-12-17/redacted_v2/RX-03.png` | 1146×1600 | 2,256,697 | `9285c5076727f78b0eb94010b1a632e87e0643674d25b7a31abe36b426225a01` |
| RX-04 | `/Users/srujansai/Desktop/Med Dataset/work/rx_real_from_reviews_2026-12-17/redacted_v2/RX-04.png` | 1142×1600 | 2,359,396 | `6e060ecc150d13059c90ce89a54138db3e29b877e00b155ee69f258b8407065a` |
| RX-05 | `/Users/srujansai/Desktop/Med Dataset/work/rx_real_from_reviews_2026-12-17/redacted_v2/RX-05.png` | 1145×1600 | 1,893,271 | `626564d1b51c7959ccdf6c781e670ec91e708e2980e71ee53addcb460f09552e` |

### LaMa re-emit PNGs (fallback, generative — conflicts with V6 A5/R14)
| RX | Path | Dims | Bytes | SHA-256 |
|:---|:---|:---|:---|:---|
| RX-01 | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05_reemitted_2026-12-25/RX-01_reemitted.png` | 1132×1600 | 2,345,536 | `a8e440434a3281aaa4a7a0416f51a3cdc8903b36150b7961da08a9a886b81f95` |
| RX-02 | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05_reemitted_2026-12-25/RX-02_reemitted.png` | 1147×1600 | 2,354,263 | `7e95443dac761c4931e5d1b6b9ccd1d41b3ef6dbbb5bc6d81c4caf9f75268523` |
| RX-03 | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05_reemitted_2026-12-25/RX-03_reemitted.png` | 1146×1600 | 2,311,026 | `c6b02311eb5936f678ca9d9246055eb63cd3e470b684fcc8d493bf89b86a8ad9` |
| RX-04 | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05_reemitted_2026-12-25/RX-04_reemitted.png` | 1142×1600 | 2,406,844 | `9585b34d467ec2d51a2abe2dc1a64c7699c6126c03c187eb92b1ba827685212d` |
| RX-05 | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05_reemitted_2026-12-25/RX-05_reemitted.png` | 1145×1600 | 1,940,230 | `6f0fd8a7635217ac5f988c0c671466072ba04b27985ccec1737ef329ef60bfa2` |

### Quarantined v1 black-paint PNGs (rejected, retained, not deleted)
| RX | Path | Dims | Bytes | SHA-256 |
|:---|:---|:---|:---|:---|
| RX-01 | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05/RX-01.png` | 1132×1600 | 2,103,930 | `16d224b99f2fac0062e614bfe5b637d9a5878b82abfa32d90748fe9b322702eb` |
| RX-02 | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05/RX-02.png` | 1147×1600 | 2,075,410 | `444e186018f557a6a4c5064a33a129d37c4454826db302422da680ad8809c94e` |
| RX-03 | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05/RX-03.png` | 1146×1600 | 2,017,848 | `7b14ef00d11d34281aa4fcd707987c395bfccd89d681d4691d7d3b50342d2735` |
| RX-04 | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05/RX-04.png` | 1142×1600 | 2,097,840 | `c8c8e2b95d98f091287f3b4605ab724551752a699e56dadd132a1f424768d5d3` |
| RX-05 | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05/RX-05.png` | 1145×1600 | 1,676,335 | `9294143010e30a0b7e0e2cd316dc5b3356de2ad9aa786205be5a2221a6209548` |

### OCR/HTR TXT transcriptions
| RX | Path | Bytes | SHA-256 |
|:---|:---|:---|:---|
| RX-01 | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/LOCAL_ONLY/ocr_v2_local/RX-01.txt` | 1,323 | `a185e31df94fd50b4f792e46a685ed5d12aa13c7b038d31aa9e2a1c8fd3242a2` |
| RX-02 | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/LOCAL_ONLY/ocr_v2_local/RX-02.txt` | 1,202 | `32cac1ba82d1159b91deb3774c9560ede9de3dbe14f59d2b15488aa157b1507f` |
| RX-03 | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/LOCAL_ONLY/ocr_v2_local/RX-03.txt` | 1,231 | `a0288f369a15491540d7a438fc18fc30bd76f6357c771cae08dd250d5440001c` |
| RX-04 | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/LOCAL_ONLY/ocr_v2_local/RX-04.txt` | 1,362 | `cc7afd1a1922a88ba89cd754428e71815d0e2329dd9c1f37ec0719c959c51722` |
| RX-05 | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/LOCAL_ONLY/ocr_v2_local/RX-05.txt` | 1,226 | `4db000331cecce60316dde632b1fb0eeab07085378bb3409a6243b14affab928` |

### Per-box mask evidence JSON
| RX | Path | Bytes | SHA-256 |
|:---|:---|:---|:---|
| RX-01 | `/Users/srujansai/Desktop/Med Dataset/work/R3_PER_BOX_MASK_EVIDENCE/RX-01_per_box_evidence.json` | 6,276 | `1a38cc6f2056b0ecd4fdd02fd26c13c1e797c9cb80f5981e2d744a69b747e74a` |
| RX-02 | `/Users/srujansai/Desktop/Med Dataset/work/R3_PER_BOX_MASK_EVIDENCE/RX-02_per_box_evidence.json` | 6,306 | `feb8978d1ad0b22be75cac876bf673b6bfc9f7de8d35a07043d1790163851054` |
| RX-03 | `/Users/srujansai/Desktop/Med Dataset/work/R3_PER_BOX_MASK_EVIDENCE/RX-03_per_box_evidence.json` | 6,672 | `5a98a93157aed8b34a60c3c96ed1003c1e4d2d0fe4b720cceb3db887e9c1224d` |
| RX-04 | `/Users/srujansai/Desktop/Med Dataset/work/R3_PER_BOX_MASK_EVIDENCE/RX-04_per_box_evidence.json` | 6,285 | `bf16641981916386a66360dc7d38fe7300eecb9e75b907dfa1d9d0d909322560` |
| RX-05 | `/Users/srujansai/Desktop/Med Dataset/work/R3_PER_BOX_MASK_EVIDENCE/RX-05_per_box_evidence.json` | 6,300 | `a7a951e44d0112fcd20e4fd5e1d17257963b44e7929485165b94ebf5db7a6f06` |

### Lane documents
| File | Path | Bytes | SHA-256 |
|:---|:---|:---|:---|
| OCR_GATE_SUMMARY_REV2_2026-12-26.json | `/Users/srujansai/Desktop/Med Dataset/work/OCR_GATE_SUMMARY_REV2_2026-12-26.json` | 2,410 | `9ab98cc2bafef31f9b0f69fbc6cf72198574bd337ea6b1a76b6689394bb54fa5` |
| OCR_GATE_SUMMARY_REV2_2026-12-26.json (lane copy) | `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/OCR_GATE_SUMMARY_REV2_2026-12-26.json` | 2,410 | `9ab98cc2bafef31f9b0f69fbc6cf72198574bd337ea6b1a76b6689394bb54fa5` |
| 09_OWNER_VISUAL_AND_CLINICAL_REVIEW_INDEX_MED-RX-05.md | `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/09_OWNER_VISUAL_AND_CLINICAL_REVIEW_INDEX_MED-RX-05.md` | 2,552 | `571ee51b344f35162a61bbd2ba0297e9e727f444429b063f1c189e6107dfdb39` |
| OCR_GATE_SUPERSESSION_COMPARISON_NOTE_MED-RX-05.md | `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/OCR_GATE_SUPERSESSION_COMPARISON_NOTE_MED-RX-05.md` | — | — |

---

## Supersession links

| Artifact | Path | SHA-256 | Relationship |
|:---|:---|:---|:---|
| 23 Dec OCR gate summary | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/CP_SAFE/OCR_GATE_SUMMARY.json` | `21b618e692ad5df2b5b786f13da6522cbb009828e3d7e64384aa4d094ab7eb2a` | SUPERSEDED by Rev2 |
| W2 TRACE summary | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/CP_SAFE/W2_TRACE_SUMMARY.json` | `b57dcd8772d347275c1eba003c9be8d2d7cfc31a015821dc43773039c71a494e` | HISTORICAL baseline |
| Reconstruction report | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/LOCAL_ONLY/reconstruction_report.json` | `496ca2daf1b43c9ed0e5506dd93ace3ea0b668a285a1f55f95360be487a7c52a` | Mechanical basis |
| Rev2 gate summary | `/Users/srujansai/Desktop/Med Dataset/work/OCR_GATE_SUMMARY_REV2_2026-12-26.json` | `9ab98cc2bafef31f9b0f69fbc6cf72198574bd337ea6b1a76b6689394bb54fa5` | CURRENT |
| Rev2 gate summary (lane copy) | `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/OCR_GATE_SUMMARY_REV2_2026-12-26.json` | `9ab98cc2bafef31f9b0f69fbc6cf72198574bd337ea6b1a76b6689394bb54fa5` | CURRENT (byte-identical copy) |

---

## Mechanical booleans (machine-measured, 5/5 — NOT a release PASS)
| Boolean | RX-01 | RX-02 | RX-03 | RX-04 | RX-05 |
|:---|:---|:---|:---|:---|:---|
| outside_diff_pixels = 0 | true | true | true | true | true |
| black_fraction_in_mask = 0.0 | true | true | true | true | true |
| residual_dark_unexplained = 0 | true | true | true | true | true |
| dims_preserved | true | true | true | true | true |
| no_crop | true | true | true | true | true |
| mechanical_pass | true | true | true | true | true |

---

## Owner-gated checks NOT performed
- Owner visual review at native resolution: never performed; per-image PASS/FAIL/REVIEW unrecorded.
- Clinical review / pharmacist adjudication: never performed; no independent clinical gold on disk.
- Independent human OCR gold: none on disk (agent-vision coverage gaps recorded).
