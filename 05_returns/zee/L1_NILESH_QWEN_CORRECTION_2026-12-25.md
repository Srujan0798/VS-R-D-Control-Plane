L1-A reply to Nilesh (23 Dec 2026, Theme A):

The deployed TA-V1.3 engine is deterministic PyMuPDF + RapidOCR 1.1.0 (local, offline, 0 external model calls).
The qwen2.5vl:7b reference backend was only the earlier W5 scanned-page candidate route, NOT part of TA-V1.3.

The engine pipeline: PyMuPDF extracts the text layer → RapidOCR provides OCR for scanned pages → ONNX Runtime runs the fused model on CPU. Every extraction is logged with run_id, field_key, state, value, quote, page, and provenance metrics (quote-in-rect containment). No LLM calls leave the local machine.

The reference-diff loop (tools/reference_diff.py, backend local_ollama_qwen2vl, model qwen2.5vl:7b) independently shows 82/238 reference-diff slots hallucinated by the reference — this is a provenance diagnostic observation, NOT an accuracy metric on the deployed engine. The deployed engine never calls an external model.

You are free to share this clarification with anyone. No authority is required to state engine composition facts.

— Srujan (owner)
