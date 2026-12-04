# PROJECT VV: Vault Vision (Indic OCR; also South, Vajrastra, AksharDrishti)

Merge K9, 4 Dec 2026. Context, constraints, decisions, open asks and the recommended next five actions, citing ids. Dropped objects are not cited.

## 1. Context
- Product: an Indic document system for India's 22 scheduled languages plus English: layout, recognition, human check where unsure, structured output. K7-003. The deck frames it as a novel OCR system for all 22 languages closing the gap with frontier OCR and VLM engines. K6-037, K8-040.
- Names: company Vaultstack AI, work AksharDrishti (K7-005); product Vault Vision, named vaultvision 1.0 on 28 Oct (K2-059); two models, m1 VaultVision and m2 VisionAlpha (K2-061, K2-062); the model kept the name Vajrastra (K2-055); the repository is vajrAstra (K1-029); Srujan also calls the work South (K5-010, K5-150).
- Data in hand: test set of 5,344 Bengali handwritten word images (K1-062, K6-039); 2 lakh pages of proprietary raw scans, PDFs and handwriting on Vault Stack's server (K1-079, K1-090), catalogued as 202,790 pages in 24 languages, not yet in training (K8-044, K8-043); training data is synthetic: Wikipedia text in Noto fonts with scan damage, 13,000 to 15,000 lines per language (K2-094, K8-045, K6-040); the hackathon dataset is Vault Stack's own (K4-057).
- Scoreboard: Sarvam Indic OCR Bench, Apache-2.0, 6,909 blocks, used for scoring only (K6-041, K8-003, K8-127).
- Measured state (4 Nov deck, Bodhan-era M1): valid word accuracy 85.28 to 86.20 against Sarvam's published 87.39, a gap of 1.20 (K8-061, K8-072, K6-048); 20 of 22 languages improved, gain +0.92 with a 95% interval of +0.68 to +1.16 (K8-072, K8-073); five weak languages hold 1.01 of the 1.20 gap: Kashmiri -6.76, Sanskrit -4.96, Gujarati -4.32, Tamil -3.25, Dogri -2.86 (K8-076); nothing already held closes the gap (K8-078); 86.20 is a development score (K8-062). On the 5,344 Bengali words the best system read 76.10% against 62.84% for Bodhan alone (K2-013).
- Costs and runtime: about USD 2.40 per 1,000 pages at full GPU use, reading twice about USD 4.80 (K8-064, K8-084); one GPU with about 3.8 GB of memory (K8-081, K6-055).
- Confidence gate: reading each line twice; agreement is right 93% of the time; 64% of work finishes automatically and 36% is flagged (K8-082, K8-083); exploratory only (K8-085).
- Research pointers from the two Consensus reports: layout parsing and language-model post-correction give the most convincing gains (K8-174); restoration before OCR gives the biggest measured gains (K8-182); real scans make most systems collapse (K8-188); same-script language identification from images is an open question (K8-176); evidence for Santali, Meetei Mayek and Odia is sparse (K8-195); the field has moved to script-specific models plus layout-aware pipelines (K8-197).

## 2. Constraints
- Commercial filter: a base that cannot be sold fails before accuracy is discussed (K7-035). No Bodhan weights, fine-tunes or API in anything sold (K7-061, K7-094 to K7-097). The Bodhan licence: derivatives stay under the same licence, hosting for a third party needs written approval, the 90-day waiver gives the weights away (K7-053 to K7-057).
- Nothing runs until Vinay writes the base down as chosen (K7-006); three models are offered and none is chosen (K7-101).
- No public number is claimed until a held-out test set confirms it (K8-062, K8-116, K6-056); never pool the label tiers (K8-048); a label that cannot be trusted is worse than none (K8-047); do not promote an old Bengali crop number as the product score (K7-091).
- Do not delete the handwriting checkpoints or the bench scorer folder while cleaning Bodhan artifacts (K7-090, K7-093); the transcript of the 11 Nov call must not be committed because the repository is public (K7-038).
- Other licence risks: DocLayout-YOLO looks like AGPL-3.0 (K1-077); surya is free only below 5 million dollars of funding or revenue (K8-033, K8-027); the layout set named in the Stage 1 slide has an unknown licence and must not be downloaded (K7-028); Ol Chiki and Meetei Mayek models state no licence (K8-028); Wikipedia CC BY-SA obligations not reviewed (K8-053); whether replicating the Bodhan process falls under their licence is unclear (K6-018).
- Compute: the GPU box has little free space and its access has broken twice (K2-008, K2-026, K4-065 to K4-068); pages are to be profiled on the server without copying them off (K2-011).
- The hackathon deadline and scoring rules were never confirmed in the sources (K1-054, K1-110, K8-034).
- Status as of 13 Nov: OCR updates paused for the paper (K4-210); as of 3 Dec: experiments running (K10-014).

## 3. Decisions (current first; see DECISIONS.md for the full list with sources)
- Build on open source; Bodhan weights, licence and API are out (K4-027, K7-001, K7-002, K7-061, K6-015).
- What stays when the reader changes: page geometry, script routing, akshara handling, human review, the measuring harness (K7-012). Carry-over assets are listed in K7-088 to K7-093; the interface stays and two of three reader slots change when a swap is authorised (K7-087); the pipeline keeps its stage names (K7-085).
- First proof after a base is named: a smoke on pages already on disk, READ or GAP per script (K7-014). First candidate to discuss: PaddleOCR-VL 1.6, Apache-2.0 (K7-006, K7-007, K6-059); Surya is useful only as a reader to compare against (K7-036).
- Go narrow first in three layers: sell layer A as a service as soon as a permitted reader runs; build layer B on the first base whose licence file and smoke both pass; reach layer C only after the fine-tune is the company's own (K7-073, K7-080). Note (K9): the layer descriptions K7-074 to K7-078 were dropped at merge, so only these two decisions carry the layer model.
- Split the work into three seats so a new person can take one (K7-070); hire the person who can check a script the team cannot read (K7-082); hiring against a price waits for three paid samples (K7-010).
- Measurement discipline: keep-or-drop rule written before each step; ordered by evidence and cost (K8-116); the next thing to build is a held-out, double-annotated test set (K8-054, K8-087); the plan ladder reaches 87.21 and then crosses 87.39 with the other seventeen languages (K8-097, K8-079); the stated target is above 90 on a held-out set of the team's own (K8-096).
- Superseded, kept visible: M1 as one reader Bodhan IndicOCR 0.8B plus LoRA adapters (K8-055, K6-044); Srujan's appendix proposal for sample outputs (K4-018, replaced by K4-019); the licence option (K4-025, replaced by K4-027).
- Earlier decisions whose outcome the sources do not record: the deterministic character-mapping experiment in Hindi and English with three variants (K1-102, K1-103, K1-105, K1-108); layout and language detection first (K1-061); the DocLayout-YOLO plus IndicLID pipeline (K1-071, K1-072); Srujan's ideas of agentic verifier OCR, test-time compute scaling and a degraded-document moat (K1-098 to K1-100); font alignment (K1-083).

## 4. Open asks
From Vinay (details in REQUESTS_AND_CONCERNS.md):
- The labelling package: a copy of the process, the SOP with the full picture, samples with a step-by-step process and screenshots, and a short screen recording (K4-080, K4-084, K4-085, K4-086). He will operationalise it with people he brings in (K4-082, K4-083).
- A two or three line write-up of the server plan, and the plan details for the CTO (K4-079, K4-072, K4-073).
- Deck items: add the missing model to slide 7 (K4-002); heading that carries the message (K4-013); realistic-looking sample outputs (K4-022, K4-023).
- To name the base (K7-006); Srujan's own deadline for picking it was 14 Nov (K3-016).

From Srujan to Vinay (no answer recorded):
- Where the 2 lakh pages are and whether 1,000 can be profiled on the server (K2-011); what the pages are and what labels they carry (K1-074, K1-086); born-digital or photographed (K1-017); 20 to 30 sample pages (K1-018).
- GPU box: a work folder with about 80 GB free, permission to install PyTorch in their own folder, use of the full 24 GB at night (K2-009, K2-012, K2-010).
- Scope questions on layout and language detection (K1-065 to K1-068); trocr-indic training data and accuracy (K1-078); jury criteria (K1-089); Bhashini deadline and registration (K1-050, K1-051); approval of the no-training gate (K1-088).
- The seven decisions of 30 Sep (K8-023 to K8-030) and the four-part ask of the deck: compute, labelled real documents, evaluation format, licence (K8-092 to K8-095, K6-057 to K6-059).

## 5. Recommended next five actions (recommendation of the merge, not a source statement)
1. Get the base named: ask Vinay to confirm PaddleOCR-VL 1.6 (or another of the three) as the base, then run the READ or GAP smoke per script on pages already on disk (K7-006, K3-016, K7-014, K7-101).
2. Deliver the labelling package Vinay asked for on 13 Nov: SOP, samples, step-by-step with screenshots and a screen recording, building on the two-pass plus adjudication plan and the Shoonya pointer (K4-084 to K4-086, K2-096, K2-097).
3. Send the two or three line server plan for the CTO, covering the 100 GB need and the 30 to 40 GB for the 2 lakh files (K4-079, K4-068, K4-072, K4-073).
4. Settle the licence question before copying the Bodhan recipe: whether replicating its process with a Qwen VLM falls under their licence (K6-017, K6-018, K7-053, K7-060); apply the retire list while protecting the bench scorer and the handwriting checkpoints (K7-094 to K7-097, K7-090, K7-093).
5. Report VV experiment results to Vinay, who asked on 3 Dec, and ask him to confirm VV's priority among the three projects (K10-013, K10-020, K10-021); report only numbers confirmed on a held-out set (K8-062, K8-087).
