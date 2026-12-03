# K6 digest — sources: call 2026-11-29 15:34 (Whisper + provided transcript), vinay_2026-11-04_slides.txt, vinay_2026-11-13_dianetc_ari.txt

## 2026-11-29 call (Vinay–Srujan)
- Three focus areas set: RAG-RL intern results, medical-data PII removal, Vault Vision OCR (K6-012).
- Another intern combined an encoder + IBM "stair method" and hit ~97–98% on checklist questions; Vinay will send her written work for reproducibility testing (K6-002 to K6-006).
- Medical data is separate from the new concept; Vinay will send 1–2 samples; task is to blank out patient PII; fine-tuning not started, de-identification first (K6-007 to K6-011, K6-020, K6-033).
- Bodhan model stopped due to license problem; consider Paddle/GLM/Qwen, possibly replicating Bodhan's Qwen-VLM recipe; license scope of replicating a process is an open concern (K6-015 to K6-018).
- Project named "RAG RL"; Vinay will create a 2-person group with three separate chats (K6-019, K6-022).
- RAG-RL product already exists, demoed in Singapore, big banks interested; goal: beat all players on financial accuracy, sell to 1–2 clients in 1–2 months; Vinay will share details (K6-025 to K6-029).
- Portfolio: target to build something good in 1–2 months then formalize; Vinay owns the commercial side; remote-only work from home, quality over hours; staying decision by tomorrow (K6-023, K6-024, K6-030/K6-068, K6-031, K6-032).

## 2026-11-04 slides (AksharDrishti / BHASHINI hackathon deck, shared by Vinay)
- Team: Vinay Gahlot CEO, Akshay Gahlot CTO, David Babu AI advisor (K6-034 to K6-036). Goal: OCR for all 22 scheduled Indic languages (K6-037); low-confidence spans always go to human review (K6-038).
- Data: all current training data is synthetic (15,000 rendered lines/language); proprietary govt/exam corpus collected but not yet in training; Sarvam Indic OCR Bench used for scoring only (K6-039 to K6-043).
- M1 architecture: one reader (Bodhan IndicOCR 0.8B) + 42 MB LoRA per language; no read-time cleaning, robustness learned via synthetic damage (K6-044 to K6-046).
- Results: 86.20 valid word accuracy vs Sarvam 87.39 (gap 1.20), 20/22 languages improved; free engines weak on Indic scripts; Kashmiri adapter lost 6.31 pts; differences under ~6.5 pts not significant (K6-047 to K6-054).
- Discipline and asks: no public number until a held-out test set confirms; needs a few GPU-days, labelled real documents, Bhashini's metric/format, and a serving licence (Bodhan approval) or a licence-clean reader like PaddleOCR-VL-1.6 (K6-056 to K6-059).

## 2026-11-13 ARI article (dianetc.com, shared by Vinay)
- Vinay shared the Amortized Reasoning Index post (Tchuindjo, Shah, Khattab, Nov 6 2026) (K6-060).
- ARI: retriever that updates its own weights at inference time from a reasoning model's (Kimi-K3) judgments, starting from an Ettin-0.4B cross-encoder (K6-061, K6-063, K6-064).
- Recall@100 grows 3.2x–7x across three tasks, beating Qwen3-Embedding-8B; ~2 s/query scoring top-10k candidates on one H200; pitched as persistent agent memory, label-free learning (K6-062, K6-065 to K6-067).

## Unresolved
- License scope for replicating another lab's process/model recipe in Vault Vision (K6-018).
- Whether the intern's 97–98% RAG-RL result is reproducible (K6-006).
- What exactly the medical data request covers and its source ("Seer Cap" context) (K6-009, K6-033).
- Vinay's staying/office decision due 2026-11-30 (K6-032); the 1–2 month commercialization target (K6-024).
- Serving licence for Bodhan vs switching readers (K6-059, K6-015).

## Vinay's way of working
- Assigns parallel experiments (interns) and cross-checks reproducibility before trusting results (K6-001, K6-006).
- Thinks in 1–2 month targets and commercialization; he takes the commercial part once something works (K6-024, K6-023).
- Shares papers/articles as input (ARI post) and expects Srujan to focus on measured accuracy (K6-060, K6-027).
- Cares about quality over hours; approves remote work (K6-031, K6-068).
- Keeps channels organized: wants separate chats per project (K6-022).
