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
# K6 Digest — Vinay Sources (29 Nov 2026 call + 4 Nov slides + 13 Nov ARI paper)

## 29 Nov 2026 Call (call_2026-11-29_1534.txt)

**Three workstreams named and confirmed** (K6-005): RAG-RL (financial due diligence), Medical Dataset (de-identified Bengali medical audio for offline CPU model), Vault Vision (Indic OCR, also South/Vajrastra/AksharDrishti).

**Vault Vision licensing pivot** (K6-007, K6-009, K6-010): Stopped on Bodhan due to license issues; exploring PaddleOCR, GLM, Qwen. Srujan raised process-license concern; Vinay suggested tweaking process (A->B) to avoid license since internal process is unverifiable.

**Intern's Lab 3 result** (K6-001, K6-002): Madras intern combined fine-tuned encoder for page retrieval + IBM STAIR method -> 97-98% accuracy on checklist QA. Vinay will share full write-up for reproducibility test.

**Medical Dataset kickoff** (K6-003, K6-004, K6-034): Vinay will share samples; first task is PII removal (patient names, customer data) from Bengali medical audio. Originates from earlier SairGap discussion about CPU fine-tuning for medical.

**RAG-RL commercial signal** (K6-012, K6-013, K6-014, K6-032): Product demoed in Singapore; big banks/institutions interested. Target: beat market on financial accuracy in 1-2 months. Vinay handles commercialization; Srujan owns technical R&D (K6-015).

**Coordination structure** (K6-006): Vinay will create WhatsApp group with three separate chats (RAG-RL, Medical Dataset, Vault Vision) to avoid cross-talk.

**Work arrangement** (K6-016, K6-017): Remote/WFH confirmed; Vinay advocates 5-7 focused hours at home > longer hours in hostel.

**Relationship note** (K6-018, K6-019): Vinay trusts Srujan technically but notes his own beginner-stage intuition limits; commits to transparent commercial sharing.

## 4 Nov 2026 Slides (vinay_2026-11-04_slides.txt) -- AksharDrishti / Bhashini Hackathon Proposal

**Team** (K6-020): Vinay Gahlot (CEO, IIM Ahmedabad, MIT AI/ML TA, MERCOR), Akshay Gahlot (CTO, IIT Delhi CSE, AI systems in trading firms), David Babu (AI Advisor, Kaggle 1B param reasoning model winner).

**AksharDrishti scope** (K6-021): OCR for all 22 scheduled Indic languages, closing gap between frontier OCR/VLM and production citizen-facing digitization.

**Dataset strategy** (K6-022, K6-023): Six external sources (BSTD, IIIT-H handwritten, AI4Bharat Sangraha, Bhashadaan, Govt scans, Synthetic) + proprietary self-collected govt portals (e-Gazette, e-Courts, land records, RTI) and school board exams (answer scripts, mark-sheets) with human double-annotation.

**Model M1 architecture** (K6-024): Stage 0 no-cleaning preprocessing (synthetic damage in training); Stage 1 DocLayout-YOLO + IndicDLP LoRA; Stage 2 Bodhan IndicOCR 0.8B + 13 LoRA adapters (42MB each) + 1 merged for 8 languages, akshara-boundary loss SFT; Stage 2b GRPO RL on CER; Stage 3 post-processing SFT (IndicBERT/Airavata/small LLM -> JSON); Stage 3b SimPO/DPO; Language router Laya v0.1 (script detection -> adapter selection).

**Benchmark results** (K6-025, K6-036, K6-037, K6-039): 86.20 valid word accuracy on Sarvam Indic OCR Bench (22 langs), +0.92 over Bodhan base 85.28, gap 1.20 to Sarvam's 87.39. 20/22 languages improved. Inference 1.18s/crop (L40S) vs 9.5-13.6s M0. Model 1.77GB + 42MB/lang. Live demo on real pages (land records, legal, books).

**Weak languages** (K6-026, K6-040): Kashmiri (-6.76, Perso-Arabic confusions), Sanskrit (-4.96, extra text), Gujarati (-4.32, letter/spacing), Dogri (-2.86, no training text), Tamil (-3.25, spacing). Santali 27.7% loops dropped; Urdu regressed -0.58.

**Next steps & Ask** (K6-027, K6-028): 8 ordered steps (held-out test, beam search, weak-lang data/adapters, joint adapter M1-beta, GRPO RL, JSON post-processing, confidence gate, layout fine-tune). Ask: few GPU-days compute, labelled real docs (weakest first), Bhashini eval metric/format, Bodhan serving license or switch to Apache-2.0 PaddleOCR-VL-1.6.

**Bodhan license** (K6-029): Open license (use, fine-tune, self-host with credit), 0.8B params, strongest open reader (2.11 behind Sarvam pre-work).

## 13 Nov 2026 ARI Paper (vinay_2026-11-13_dianetc_ari.txt)

**ARI resource shared** (K6-030, K6-031): Amortized Reasoning Index (Diane Tchuindjo, Devavrat Shah, Omar Khattab, Nov 6 2026) -- retriever that updates weights at inference time using gradients from reasoning model judgments, enabling test-time training to scale reasoning-model judgment to large corpora. Shared by Vinay for RAG-RL retrieval improvement.

## Unresolved

- Medical dataset company/engagement model unclear ("marco", "preparing datasets for frontier companies") -- K6-033
- Bodhan serving license path: need Bodhan AI approval or pivot to Apache-2.0 reader -- K6-028
- Weak-language data collection for Kashmiri/Dogri real printed text -- K6-027
- WhatsApp group with three project chats not yet created -- K6-006
- Intern's Lab 3 write-up not yet shared -- K6-002
- Medical data samples not yet shared -- K6-003
- RAG-RL product details not yet shared -- K6-012

## Vinay's Way of Working

1. **Names projects explicitly to create boundaries** -- named three workstreams in-call to stop confusion (K6-005, K6-006).
2. **Separates commercial from technical** -- "I'll take care of commercial part" while Srujan owns R&D across three streams (K6-015).
3. **Shares research papers as directional signals** -- sent ARI paper (13 Nov) and Bhashini proposal (4 Nov) to shape technical approach (K6-031, K6-020).
4. **Sets aggressive but dated targets** -- "1-2 months to build sellable RAG-RL engine" (K6-014).
5. **Advocates remote focus over hours** -- "5-7 hours at home > hostel hours" (K6-017).
6. **Transparency commitment despite knowledge gap** -- "I have trust on you but I will also share all those things" (K6-019).
7. **Pragmatic on licensing** -- suggests process tweaks to avoid license traps since "no one can check the process" (K6-010).
8. **Tracks competition closely** -- noted Sarvam's rapid releases same morning (K6-011).

# K6 Digest — Vinay Sources (29 Nov call + 4 Nov slides + 13 Nov ARI paper)

## 29 Nov 2026 Call

**Three workstreams named** (K6-005): RAG-RL (financial due diligence), Medical Dataset (de-identified Bengali medical audio for offline CPU model), Vault Vision (Indic OCR / South / Vajrastra / AksharDrishti).

**Vault Vision licensing pivot** (K6-007, K6-009, K6-010): Stopped on Bodhan due to license; exploring PaddleOCR, GLM, Qwen. Srujan raised process-license concern; Vinay suggested tweaking process (A->B) since internal process unverifiable.

**Intern Lab 3 result** (K6-001, K6-002): Madras intern combined fine-tuned encoder + IBM STAIR -> 97-98% accuracy on checklist QA. Vinay will share write-up for reproducibility test.

**Medical Dataset kickoff** (K6-003, K6-004, K6-034): Vinay will share samples; first task PII removal (patient names) from Bengali medical audio. From earlier SairGap discussion on CPU fine-tuning.

**RAG-RL commercial signal** (K6-012, K6-013, K6-014, K6-032): Product demoed in Singapore; big banks interested. Target: beat market on financial accuracy in 1-2 months. Vinay handles commercialization; Srujan owns technical R&D (K6-015).

**Coordination** (K6-006): Vinay will create WhatsApp group with three separate chats.

**Work arrangement** (K6-016, K6-017): Remote/WFH confirmed; Vinay advocates 5-7 focused hours at home > hostel hours.

**Relationship** (K6-018, K6-019): Vinay trusts Srujan technically but notes own beginner intuition; commits to transparent commercial sharing.

## 4 Nov Slides — AksharDrishti Bhashini Proposal

**Team** (K6-020): Vinay (CEO, IIM Ahmedabad), Akshay (CTO, IIT Delhi CSE, trading AI), David (AI Advisor, Kaggle 1B param winner).

**Scope** (K6-021): OCR for 22 scheduled Indic languages, closing gap to production citizen-facing digitization.

**Dataset** (K6-022, K6-023): 6 external sources + proprietary govt portals (e-Gazette, e-Courts, land records, RTI) and school exams (answer scripts, mark-sheets) with human double-annotation.

**Model M1** (K6-024): Stage 0 no-cleaning (synthetic damage in training); Stage 1 DocLayout-YOLO + IndicDLP LoRA; Stage 2 Bodhan 0.8B + 13 LoRA adapters (42MB each) + 1 merged for 8 langs, akshara-boundary SFT; Stage 2b GRPO RL on CER; Stage 3 post-processing SFT (IndicBERT/Airavata/LLM -> JSON); Stage 3b SimPO/DPO; Language router Laya v0.1.

**Results** (K6-025, K6-039): 86.20 valid accuracy on Sarvam Bench (22 langs), +0.92 over Bodhan 85.28, gap 1.20 to Sarvam 87.39. 20/22 langs improved. 1.18s/crop (L40S). Model 1.77GB + 42MB/lang.

**Weak languages** (K6-026, K6-040): Kashmiri -6.76, Sanskrit -4.96, Gujarati -4.32, Dogri -2.86, Tamil -3.25. Santali 27.7% loops dropped; Urdu regressed -0.58.

**Next steps & Ask** (K6-027, K6-028): 8 steps (held-out test, beam search, weak-lang data/adapters, joint adapter M1-beta, GRPO RL, JSON post-processing, confidence gate, layout fine-tune). Ask: few GPU-days, labelled real docs (weakest first), Bhashini eval metric/format, Bodhan serving license or Apache-2.0 PaddleOCR-VL-1.6.

**Bodhan license** (K6-029): Open (use, fine-tune, self-host with credit), 0.8B params, strongest open reader.

## 13 Nov ARI Paper

**ARI shared for RAG-RL** (K6-030, K6-031): Amortized Reasoning Index (Tchuindjo/Shah/Khattab, Nov 6) — retriever updating weights at inference via gradients from reasoning model judgments, enabling test-time training to scale reasoning to large corpora.

## Unresolved

- Medical dataset engagement model unclear ("marco", "preparing datasets for frontier companies") — K6-033
- Bodhan serving license: need approval or pivot to Apache-2.0 — K6-028
- Weak-language real printed data collection (Kashmiri/Dogri) — K6-027
- WhatsApp group with three chats not created — K6-006
- Intern Lab 3 write-up not shared — K6-002
- Medical data samples not shared — K6-003
- RAG-RL product details not shared — K6-012

## Vinay's Way of Working

1. **Names projects explicitly** to create boundaries (K6-005, K6-006).
2. **Separates commercial from technical** — "I'll take care of commercial" (K6-015).
3. **Shares research papers as directional signals** — ARI paper, Bhashini proposal (K6-031, K6-020).
4. **Sets aggressive dated targets** — "1-2 months to sellable RAG-RL" (K6-014).
5. **Advocates remote focus over hours** — "5-7 hours at home > hostel" (K6-017).
6. **Transparency despite knowledge gap** — "I have trust but will share all" (K6-019).
7. **Pragmatic on licensing** — process tweaks since "no one can check" (K6-010).
8. **Tracks competition closely** — noted Sarvam's rapid releases (K6-011).
