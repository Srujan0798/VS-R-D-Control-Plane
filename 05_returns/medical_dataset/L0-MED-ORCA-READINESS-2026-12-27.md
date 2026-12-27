# L0-MED ORCA Readiness Receipt — 2026-12-27

Generated: 2026-12-27 09:13 UTC
Scope: local metadata-only verification. No image pixels were displayed; no TXT contents were read into output.

Audit status: **PASS**
release_status: **BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW**
Owner visual and clinical review remains NOT PERFORMED; machine checks do not close the gate.

## Reproducible checks

- `python3 work/scripts/audit_orca_readiness_metadata.py` — PASS
- `cd _paseo_export_medical_transcripts_2026-12-27 && shasum -a 256 -c MANIFEST.sha256` — exit 0
- Track 1: 4/4 WAV SHA-256 values match the established values — true.
- REV2: work and local-return copies have identical expected SHA-256 — true.
- REV2 mechanical check flags: 5/5 pages have all six checks true — true.

## Supersession and gate boundary

`OCR_GATE_SUMMARY_REV2_2026-12-26.json` supersedes the 23 Dec `OCR_GATE_SUMMARY.json` and is compared with `W2_TRACE_SUMMARY.json` in the local supersession note listed below. REV2 records machine-measured check flags only. Human visual and clinical review remains unperformed. Track A OCR/HTR is provisional; Track B method choice remains owner-gated.

## File metadata

Paths are absolute. SHA-256 and byte sizes were recomputed locally. Pixel dimensions were read from image headers.

| Group | Exact path | Bytes | Pixel dimensions | SHA-256 |
|---|---|---:|---:|---|
| Track 1 WAV | `/Users/srujansai/Desktop/Med Dataset/SEND_TO_VINAY_VARIANT2/dp_S1.blank.wav` | 3943908 | N/A | `45e0f05a0334697a21a586360072ee529ed185118dfb4dbe83323d4a05306fde` |
| Track 1 WAV | `/Users/srujansai/Desktop/Med Dataset/SEND_TO_VINAY_VARIANT2/dp_S2.blank.wav` | 7799998 | N/A | `2e6994b921ce950b1bac0ca20f5cdc16273029983073b2d84f8049bb7b872f1f` |
| Track 1 WAV | `/Users/srujansai/Desktop/Med Dataset/SEND_TO_VINAY_VARIANT2/tc_S1.blank.wav` | 13077548 | N/A | `4b028fa1ebf719bf3d04c81402855788762afb590a6e3b53fa684b321d0dad14` |
| Track 1 WAV | `/Users/srujansai/Desktop/Med Dataset/SEND_TO_VINAY_VARIANT2/tc_S2.blank.wav` | 5660972 | N/A | `f7f6c74d045d527b748d870ad9c8e1d8800d71836eb0da2849fc0d6e9d133e92` |
| Original image | `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/IMG-20261215-WA0002.jpg` | 529706 | 1132x1600 | `0888ff8266ba11c71fb6f7115bbe6c47e44bd4e5553f4493c8cc16abdf7ad259` |
| Original image | `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/IMG-20261215-WA0003.jpg` | 522029 | 1147x1600 | `4638a42921b35730612848e11222fcd935d781f72a6da4e4dacaf40b2c3c00ab` |
| Original image | `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/IMG-20261215-WA0004.jpg` | 507636 | 1146x1600 | `c4de5784387a8b4605118116a77e533782c396eea7ae332b39a9925f3fbc4c99` |
| Original image | `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/IMG-20261215-WA0005.jpg` | 532989 | 1142x1600 | `ce1d82786214b6a5923f92d3191ddd216da667c5abd6b6759da4cea1769b93d1` |
| Original image | `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/IMG-20261215-WA0006.jpg` | 423049 | 1145x1600 | `ac608224761279783b4dbcf59efa74dd7d1eccefaf6ce0efc3ddc715119c6e77` |
| Track A TXT | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/LOCAL_ONLY/ocr_v2_local/RX-01.txt` | 1323 | N/A | `a185e31df94fd50b4f792e46a685ed5d12aa13c7b038d31aa9e2a1c8fd3242a2` |
| Track A TXT | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/LOCAL_ONLY/ocr_v2_local/RX-02.txt` | 1202 | N/A | `32cac1ba82d1159b91deb3774c9560ede9de3dbe14f59d2b15488aa157b1507f` |
| Track A TXT | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/LOCAL_ONLY/ocr_v2_local/RX-03.txt` | 1231 | N/A | `a0288f369a15491540d7a438fc18fc30bd76f6357c771cae08dd250d5440001c` |
| Track A TXT | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/LOCAL_ONLY/ocr_v2_local/RX-04.txt` | 1362 | N/A | `cc7afd1a1922a88ba89cd754428e71815d0e2329dd9c1f37ec0719c959c51722` |
| Track A TXT | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/LOCAL_ONLY/ocr_v2_local/RX-05.txt` | 1226 | N/A | `4db000331cecce60316dde632b1fb0eeab07085378bb3409a6243b14affab928` |
| TRACE V6 PNG | `/Users/srujansai/Desktop/Med Dataset/work/rx_real_from_reviews_2026-12-17/redacted_v2/RX-01.png` | 2299862 | 1132x1600 | `ad75b7ee5e62b3475f59457299ffb52f91cd105cf41886e902407b04020e0fef` |
| TRACE V6 PNG | `/Users/srujansai/Desktop/Med Dataset/work/rx_real_from_reviews_2026-12-17/redacted_v2/RX-02.png` | 2310733 | 1147x1600 | `18b2f921a3a6da8d0a1c00e021f035ecf43c3e2cb20138d31751290880b4ddb9` |
| TRACE V6 PNG | `/Users/srujansai/Desktop/Med Dataset/work/rx_real_from_reviews_2026-12-17/redacted_v2/RX-03.png` | 2256697 | 1146x1600 | `9285c5076727f78b0eb94010b1a632e87e0643674d25b7a31abe36b426225a01` |
| TRACE V6 PNG | `/Users/srujansai/Desktop/Med Dataset/work/rx_real_from_reviews_2026-12-17/redacted_v2/RX-04.png` | 2359396 | 1142x1600 | `6e060ecc150d13059c90ce89a54138db3e29b877e00b155ee69f258b8407065a` |
| TRACE V6 PNG | `/Users/srujansai/Desktop/Med Dataset/work/rx_real_from_reviews_2026-12-17/redacted_v2/RX-05.png` | 1893271 | 1145x1600 | `626564d1b51c7959ccdf6c781e670ec91e708e2980e71ee53addcb460f09552e` |
| LaMa comparison PNG | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05_reemitted_2026-12-25/RX-01_reemitted.png` | 2345536 | 1132x1600 | `a8e440434a3281aaa4a7a0416f51a3cdc8903b36150b7961da08a9a886b81f95` |
| LaMa comparison PNG | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05_reemitted_2026-12-25/RX-02_reemitted.png` | 2354263 | 1147x1600 | `7e95443dac761c4931e5d1b6b9ccd1d41b3ef6dbbb5bc6d81c4caf9f75268523` |
| LaMa comparison PNG | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05_reemitted_2026-12-25/RX-03_reemitted.png` | 2311026 | 1146x1600 | `c6b02311eb5936f678ca9d9246055eb63cd3e470b684fcc8d493bf89b86a8ad9` |
| LaMa comparison PNG | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05_reemitted_2026-12-25/RX-04_reemitted.png` | 2406844 | 1142x1600 | `9585b34d467ec2d51a2abe2dc1a64c7699c6126c03c187eb92b1ba827685212d` |
| LaMa comparison PNG | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05_reemitted_2026-12-25/RX-05_reemitted.png` | 1940230 | 1145x1600 | `6f0fd8a7635217ac5f988c0c671466072ba04b27985ccec1737ef329ef60bfa2` |
| Rejected v1 PNG | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05/RX-01.png` | 2103930 | 1132x1600 | `16d224b99f2fac0062e614bfe5b637d9a5878b82abfa32d90748fe9b322702eb` |
| Rejected v1 PNG | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05/RX-02.png` | 2075410 | 1147x1600 | `444e186018f557a6a4c5064a33a129d37c4454826db302422da680ad8809c94e` |
| Rejected v1 PNG | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05/RX-03.png` | 2017848 | 1146x1600 | `7b14ef00d11d34281aa4fcd707987c395bfccd89d681d4691d7d3b50342d2735` |
| Rejected v1 PNG | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05/RX-04.png` | 2097840 | 1142x1600 | `c8c8e2b95d98f091287f3b4605ab724551752a699e56dadd132a1f424768d5d3` |
| Rejected v1 PNG | `/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05/RX-05.png` | 1676335 | 1145x1600 | `9294143010e30a0b7e0e2cd316dc5b3356de2ad9aa786205be5a2221a6209548` |
| Mask/diff evidence | `/Users/srujansai/Desktop/Med Dataset/work/R3_PER_BOX_MASK_EVIDENCE/RX-01_per_box_evidence.json` | 6276 | N/A | `1a38cc6f2056b0ecd4fdd02fd26c13c1e797c9cb80f5981e2d744a69b747e74a` |
| Mask/diff evidence | `/Users/srujansai/Desktop/Med Dataset/work/R3_PER_BOX_MASK_EVIDENCE/RX-02_per_box_evidence.json` | 6306 | N/A | `feb8978d1ad0b22be75cac876bf673b6bfc9f7de8d35a07043d1790163851054` |
| Mask/diff evidence | `/Users/srujansai/Desktop/Med Dataset/work/R3_PER_BOX_MASK_EVIDENCE/RX-03_per_box_evidence.json` | 6672 | N/A | `5a98a93157aed8b34a60c3c96ed1003c1e4d2d0fe4b720cceb3db887e9c1224d` |
| Mask/diff evidence | `/Users/srujansai/Desktop/Med Dataset/work/R3_PER_BOX_MASK_EVIDENCE/RX-04_per_box_evidence.json` | 6285 | N/A | `bf16641981916386a66360dc7d38fe7300eecb9e75b907dfa1d9d0d909322560` |
| Mask/diff evidence | `/Users/srujansai/Desktop/Med Dataset/work/R3_PER_BOX_MASK_EVIDENCE/RX-05_per_box_evidence.json` | 6300 | N/A | `a7a951e44d0112fcd20e4fd5e1d17257963b44e7929485165b94ebf5db7a6f06` |
| REV2 work | `/Users/srujansai/Desktop/Med Dataset/work/OCR_GATE_SUMMARY_REV2_2026-12-26.json` | 2410 | N/A | `9ab98cc2bafef31f9b0f69fbc6cf72198574bd337ea6b1a76b6689394bb54fa5` |
| REV2 local return copy | `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/OCR_GATE_SUMMARY_REV2_2026-12-26.json` | 2410 | N/A | `9ab98cc2bafef31f9b0f69fbc6cf72198574bd337ea6b1a76b6689394bb54fa5` |
| Supersession note | `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/OCR_GATE_SUPERSESSION_COMPARISON_NOTE_MED-RX-05.md` | 3808 | N/A | `2bfc82627145c737a0968d30b062d9cfb32fd93e69a3f8f82d1360b05ea277ab` |
| W2 trace metadata | `/Users/srujansai/Desktop/Med Dataset/work/rx_closure_2026-12-23/CP_SAFE/W2_TRACE_SUMMARY.json` | 4299 | N/A | `b57dcd8772d347275c1eba003c9be8d2d7cfc31a015821dc43773039c71a494e` |
| Paseo manifest | `/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27/MANIFEST.sha256` | 1850 | N/A | `13bf7f9c93b82481cdadfdfcd3688cb89c713f3f866a843244b45b54126fb791` |

Owner-review index metadata: `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/09_OWNER_VISUAL_AND_CLINICAL_REVIEW_INDEX_MED-RX-05.md` · 9112 bytes · `9b86a790fd7a829e76e7dfe529cf5bdb676b875553676997a6cc155a32444487`.

Counts: 4 WAV; 5 originals; 5 TXT files; 5 TRACE V6 PNGs; 5 LaMa comparison PNGs; 5 rejected v1 PNGs; 5 per-page mask/diff evidence JSON files; 1 W2 trace summary; 1 REV2 source; 1 identical REV2 local copy; 1 supersession note; 1 Paseo manifest.

No clinical release is authorized by this receipt.
