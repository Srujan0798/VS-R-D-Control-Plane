# Medical prescription package — L2 acceptance, 2026-12-16

**State:** `COMPLETED_VERIFIED` for local digitization, deterministic QA and owner-review staging. External delivery and clinical/visual acceptance are separate owner actions.

## Independently reproduced by L2 without opening patient text or images

- Staged folder: `/Users/srujansai/Desktop/Med Dataset/work/vinay_prescriptions_2026-12-15/`
- Exactly **14 files**: 5 cropped images, 5 transcripts, `manifest.json`, original `SHA256_MANIFEST.txt`, `crop_verification.json`, and `OWNER_REVIEW_NOTE.md`.
- `manifest.json` SHA-256: **`08373a3a3d92215f5038f165636e0f9b7dc4b91d9e414483982dc942317b7c47`**.
- Five manifest `input_sha256` values match the staged crops byte-for-byte.
- Five manifest `output_sha256` values match the staged transcripts byte-for-byte.
- Secret-pattern scan over non-image staged files: **0 token-shaped values** (count only; no file content emitted).
- W5 QA and W6 packaging evidence both report PASS with the WA0003 owner-review flag carried forward.

## Honest model and execution attribution

Requested model was `google/medgemma-4b-it`; actual model used was **`qwen2.5vl:7b`**, not MedGemma.

- WA0002: preserved VaultStack local Ollama 0.16.1 output.
- WA0003–WA0006: Mac-local Ollama 0.40.21 output.
- Gated MedGemma 403 history is preserved; no access bypass or 403 retry loop occurred.

## Owner gate

WA0003 remains explicitly flagged for visual and clinical review because of its unusually short transcript. Automated byte/schema/count checks are not clinical verification and do not prove redaction sufficiency. Srujan owns visual/clinical review and any delivery to Vinay. Agents sent nothing externally.

Evidence:
- `Med Dataset/work/reviews/verification_2026-12-16/W5_PRESCRIPTION_QA.md`
- `Med Dataset/work/reviews/verification_2026-12-16/W6_PACKAGE_EVIDENCE.md`
- `Med Dataset/_autonomy/MD-2026-12-16-024_COMPLETION.md`
