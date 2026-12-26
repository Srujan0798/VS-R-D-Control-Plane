# MEDICAL TASK — MedGemma OCR on 5 Doctor Prescriptions (Vinay 15 Dec 22:23-22:28)

Source: `02_memory/events/2026-12-15_whatsapp_vinay_delta_001.json` (items V15-R01, V15-R02)
Vinay WhatsApp 15 Dec 22:23-22:28: 5 doctor prescription images (IMG-20261215-WA0002..WA0006), patient info (name/gender/address) at top to be removed, then run through MedGemma to digitize handwritten text. Output to folder.

## Task Specification
- **Input**: 5 images (IMG-20261215-WA0002.jpg through WA0006.jpg) in `02_memory/sources/whatsapp/2026-12-15/`
- **Preprocessing**: Remove patient info block (name, gender, address) from top of each image
- **Model**: MedGemma (Google's medical multimodal model) — install on VaultStack server (RTX 5090, 24GB VRAM) or laptop
- **Output**: Digitized text per prescription, saved to folder (e.g., `Med Dataset/medgemma_outputs/2026-12-15/`)
- **Privacy**: Patient-identifying info removed before model inference; G-PHI rules apply

## Implementation Notes
- MedGemma is Google's medical multimodal model (based on Gemma, fine-tuned for medical imaging/text)
- Available via Hugging Face; check license for commercial use
- VaultStack RTX 5090 has 24GB VRAM — sufficient for MedGemma 27B (quantized) or 4B
- If VRAM tight, use 4B version or CPU offload
- Preprocessing: crop top patient-info block programmatically (fixed position or OCR-detected)

## Assignment
- L2 routes to Medical L1 (`329aacc8`)
- Medical L1 assigns to its L0 → worker
- Worker installs MedGemma, runs inference on 5 images, outputs to folder
- Result reported to L1 → L2 → Owner

## G-PHI Compliance
- Patient info removed BEFORE model inference
- No patient audio/transcript leaves local boundary
- No external model API calls with patient data
