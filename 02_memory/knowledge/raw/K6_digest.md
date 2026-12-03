# K6 Digest — Vinay Call 29 Nov 2026 + Slides (4 Nov) + ARI Paper (13 Nov)

## 29 Nov Call (call_2026-11-29_1534.txt)
1. **Intern OCR breakthrough** (K6-001): Madras intern combined fine-tuned encoder + IBM STAIR method → 97-98% checklist accuracy. Vinay will share full write-up for reproducibility test (K6-002).
2. **Medical Dataset kickoff** (K6-003, K6-004): Vinay will share 1-2 de-identified medical audio samples; task is PII removal (patient names) for CPU-model fine-tuning (recalls SeerCap/SairGap discussion).
3. **Three project names locked** (K6-005): RAG-RL (financial due diligence), Medical (dataset prep), Vault Vision (Indic OCR).
4. **WhatsApp group with 3 chats** (K6-006): Vinay to create group for Srujan+Vinay with separate channels per project.
5. **Bodhan license stop** (K6-007): Work halted on Bodhan due to license; evaluating Paddle, GLM, Qwen. Srujan concerned process replication may inherit license (K6-008); Vinay says tweaked process (A→B) should be safe, can use better Qwen (K6-009).
6. **Sarvam competition noted** (K6-010): Vinay sees Sarvam's rapid releases as quality driver.
7. **RAG-RL commercial traction** (K6-011, K6-012): Product demoed in Singapore; big banks interested. Target: robust engine beating market on financial accuracy in 1-2 months → sell to 1-2 clients.
8. **Commercial split** (K6-013): Vinay owns commercialization; Srujan owns technical build; formalize in 1-2 months.
9. **Remote-only work** (K6-014): Vinay insists on home-based work; 5-7 hrs at home > hostel hours for quality.

## 4 Nov Slides (vinay_2026-11-04_slides.txt) — AksharDrishti / Vault Vision
10. **Team** (K6-021): Vinay (CEO, IIM-A, MIT AI/ML TA), Akshay (CTO, IIT-D CSE, trading AI), David (AI Advisor, Kaggle 1B param winner).
11. **Dataset** (K6-016): 6 external sources (BSTD, IIIT-H handwritten, AI4Bharat corpus, Bhashadaan, Govt scans, Synthetic) + proprietary gov portals & school exams.
12. **M1 Architecture** (K6-017): No read-time preprocessing; DocLayout-YOLO+IndicDLP LoRA layout; single Bodhan 0.8B + 13 LoRAs (42MB each) + 1 merged; SFT with akshara loss; GRPO RL on CER (code ready); JSON post-processing (needs ground truth); Laya language router (built, -0.09 acc).
13. **Benchmarks** (K6-018): 86.20 valid word accuracy (22 langs) vs Sarvam 87.39; 20/22 improved. Weakest: Kashmiri -6.76, Sanskrit -4.96, Gujarati -4.32, Dogri -2.86, Tamil -3.25. Santali +17.72 but 27.7% loops.
14. **Next steps prioritized** (K6-019, K6-020): Held-out test set (designed) → Beam search (5-8 GPU hrs) → Weak-lang real data + adapters (Kashmiri, Dogri) → Joint adapter M1-β → GRPO RL → JSON post-proc → Confidence gate → Layout fine-tune.
15. **Asks** (K6-019): Compute (few GPU-days), labelled real docs for weak langs, Bhashini eval format, Bodhan license or switch to PaddleOCR-VL-1.6 (Apache-2.0).
16. **Bodhan specs** (K6-028): Open license (credit), 0.8B params, 1.18s/block on L40S, 42MB adapter/lang.
17. **Sarvam bench** (K6-030): 6,909 blocks, 22 langs + En, official scorer, zero training overlap.

## 13 Nov ARI Paper (vinay_2026-11-13_dianetc_ari.txt)
18. **ARI resource for RAG-RL** (K6-022, K6-023): Amortized Reasoning Index — test-time training retriever using reasoning model gradients to scale retrieval beyond context window. Small retriever → reasoning model re-rank → gradient update on retriever → finds previously unranked relevant docs.

## Unresolved
- Bodhan license resolution: switch to PaddleOCR-VL-1.6 or get Bodhan AI approval (K6-007, K6-008, K6-019)
- Vault Vision final architecture post-Bodhan (K6-025)
- Medical data samples delivery & PII removal spec (K6-003)
- WhatsApp 3-chat group creation (K6-006)
- RAG-RL detail share from Vinay (K6-012)
- Commercialization path for OCR (K6-027)
- Held-out test set execution for Vault Vision (K6-020 step 1)
- Weak-language real data collection for Kashmiri/Dogri (K6-020 step 3)

## Vinay's Way of Working
- **Decision style**: Sets project names and structure top-down (K6-005), but defers technical architecture to Srujan (K6-025).
- **Commercial/technical split**: Explicitly owns commercialization; expects Srujan to own build (K6-013).
- **Communication**: Prefers dedicated channels per project to avoid confusion (K6-006).
- **Remote-first**: Strong preference for home-based work, cites quality over hours (K6-014).
- **Resource sharing**: Shares research papers (ARI), slide decks, intern work for Srujan to validate (K6-002, K6-022).
- **Risk tolerance**: Willing to replicate processes with tweaks to avoid license issues (K6-009); sees competition as positive (K6-010).
- **Timeline-driven**: Sets 1-2 month targets for commercial milestones (K6-012, K6-013).
- **Quality gate**: "Beat any other player in the market on financial accuracy" (K6-011).
