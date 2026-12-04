# DECISIONS (merge K9, written 4 Dec 2026)

Source: raw/K1 to raw/K8 and raw/K10 only, after raw/QUOTE_CHECK.txt (19 objects dropped, all for quote, none for PHONE). Line form: id | date | who | source locator | decision. Struck-through lines are superseded; the replacing decision follows. "Note (K9)" is a merge observation, not a source statement.

## PF (portfolio: relationship, payment, offer letter, ways of working)

- K6-068 | 2026-11-29 | Vinay | call_2026-11-29_1534 13:20 | Remote work only: Srujan works from home, no office attendance required. Active. Replaces K6-030 (dropped at merge, quote not found).
- K6-012 | 2026-11-29 | Vinay | call_2026-11-29_1534 04:53 | Focus on three things: the RAG-RL intern work, medical-data de-identification, and Vault Vision OCR. Active.
- K5-148 | 2026-11-28 | Vinay | call_2026-11-28_2305 09:47 | Working remotely does not mean he is being lenient. Active as a standing expectation. Spoken in the 28 Nov call; that disagreement was resolved in a separate WhatsApp call between 28 and 29 Nov (portfolio memory; no extraction object exists for that call).
- ~~K5-144 | 2026-11-28 | Vinay | call_2026-11-28_2305 08:37 | If Srujan joins a job, he will not allow him to work on the medical dataset.~~ Superseded: on 29 Nov Vinay made medical-data de-identification one of the three focus areas (K6-012), promised samples (K6-007) and a dedicated chat (K6-022).
- K4-170 | 2026-11-13 | Vinay | call_2026-11-13_1615 29:49 | Stop fine-tuning for one or two days and focus on the MIT paper and the Singapore demos. Elapsed (time-boxed).

## VV (Vault Vision / Indic OCR / AksharDrishti / South)

### 29 Nov 2026
- K6-015 | 2026-11-29 | Srujan | call_2026-11-29_1534 05:23 | Stopped using the Bodhan model because of a licence problem. Active.

### 13 Nov 2026
- K4-210 | 2026-11-13 | Srujan | call_2026-11-13_1615 39:38 | Stop updates of the current OCR process and focus on the paper. Active as a pause.
- K4-177 | 2026-11-13 | Vinay | call_2026-11-13_1615 31:39 | OCR work resumes after two or three days because he is in Singapore. Elapsed.

### 12 Nov 2026 (VINAY_DIRECTION_2026-11-12; writer Srujan unless marked Vinay)
- K7-099 | 2026-11-12 | Srujan | VINAY_DIRECTION para 5.3 | Do not score the new base on the same 6,909-row bench as the product claim; section 8 of the paper overrides that step.
- K7-097 | 2026-11-12 | Srujan | VINAY_DIRECTION para 5.3 | Retire any offer, demo or customer file that would ship the Bodhan weights or call the Bodhan API.
- K7-095 | 2026-11-12 | Srujan | VINAY_DIRECTION para 5.3 | Retire the LoRA, the merged LoRA and the quantised ports of the Bodhan model.
- K7-094 | 2026-11-12 | Srujan | VINAY_DIRECTION para 5.3 | Retire the Bodhan reader weights (about 1.8 GB, including the Sarvam-30B tokenizer) for anything that is sold.
- K7-087 | 2026-11-12 | Srujan | VINAY_DIRECTION para 5.1 | When a swap is authorised the interface stays; weights behind two of the three reader slots change; the owned handwriting-reader slot stays.
- K7-085 | 2026-11-12 | Srujan | VINAY_DIRECTION para 5.1 | The frozen pipeline keeps its stage names (geometry, script agent, hypotheses, consensus, coordinate matrix, font alignment, akshara, crops, glyph bank, reread, metrics).
- K7-080 | 2026-11-12 | Srujan | VINAY_DIRECTION para 4 | Sell layer A as a service as soon as a permitted reader runs; build layer B on the first base whose licence file and smoke both pass; reach layer C only after the fine-tune is the company's own.
- K7-073 | 2026-11-12 | Srujan | VINAY_DIRECTION para 4 | Go narrow first and broad after, in three layers with different licence needs; mixing them repeats the Bodhan mistake.
- K7-070 | 2026-11-12 | Srujan | VINAY_DIRECTION para 3.3 | Split the OCR work into three seats instead of one heroic job.
- K7-061 | 2026-11-12 | Vinay | VINAY_DIRECTION para 3.2 | Do not call Bodhan's own API; it is a competitor's hosted product.
- K7-057 | 2026-11-12 | Srujan | VINAY_DIRECTION para 3.2 | A derivative that is made available must stay under the exact Bodhan licence and cannot be rebadged as proprietary.
- K7-035 | 2026-11-12 | Srujan | VINAY_DIRECTION para 2.4 | Since 11 Nov a base that cannot be sold fails the commercial filter before accuracy is discussed.
- K7-034 | 2026-11-12 | Srujan | VINAY_DIRECTION para 2.4 | The 11 Nov call returns the project to the open base in Vinay's own architecture and drops the Bodhan detour without discarding the stages.
- K7-031 | 2026-11-12 | Srujan | VINAY_DIRECTION para 2.3 | Stage 2b reinforcement applies only where the training metric and the judging metric diverge; it is not the first training run.
- K7-030 | 2026-11-12 | Srujan | VINAY_DIRECTION para 2.3 | Drop training TrOCR from scratch; keep the akshara loss if a fine-tune is ever launched.
- K7-018 | 2026-11-12 | Srujan | VINAY_DIRECTION para 2.1 | Vinay decides headcount, the first buyer and whether a price is acceptable.
- K7-017 | 2026-11-12 | Srujan | VINAY_DIRECTION para 2.1 | Standing rule since 10 Sep: no teammate lanes to revive; Vinay is a peer in the technical work, not a second boss of the repository.
- K7-014 | 2026-11-12 | Srujan | VINAY_DIRECTION para 2 | First proof after a base is named: a smoke on pages already on disk, READ or GAP per script, under a rule written in advance.
- K7-012 | 2026-11-12 | Srujan | VINAY_DIRECTION para 1 | What stays when the reader changes: page geometry, script routing, akshara handling, human review and the measuring harness.
- K7-010 | 2026-11-12 | Srujan | VINAY_DIRECTION para 2 | Hiring against a price waits until three paid samples show the checking costs less than the buyer pays.
- K7-002 | 2026-11-12 | Vinay | VINAY_DIRECTION para 1 | Build on open source; Vinay agreed the Bodhan licence will keep hurting commercialisation.
- K7-001 | 2026-11-12 | Srujan | VINAY_DIRECTION para 1 | Discard both staying on the Bodhan weights and buying a licence to keep using them.

### 11 Nov 2026
- K7-048 | 2026-11-11 | Vinay | VINAY_DIRECTION para 3.1 | The competitor's model cannot be used again; Vinay agreed, describing it as a licensed model.
- K7-040 | 2026-11-11 | Srujan | VINAY_DIRECTION para 3.1 | Srujan refused the licence: use open source and build their own on top of it.
- K4-028 | 2026-11-11 | Vinay | call_2026-11-11_2306 01:17 | Discard the licensed model option that had been discussed.
- K4-027 | 2026-11-11 | Vinay | call_2026-11-11_2306 00:46 | Do not take a licence; use open-source models and build on top of them. Replaces K4-025 (Srujan, same call 00:54: take a licence of the OCR model instead of building from scratch; status superseded). Same event: K7-039 (Vinay offered a licence), K7-001, K7-002, K7-034.

### 4 Nov 2026
- K8-116 (= K8-086, K6-056) | 2026-11-04 | Srujan | FULL deck para 248; FINAL deck para 431; vinay slides line 337 | Next steps are ordered by evidence and cost; each keep-or-drop rule is written before the step runs; no public number is claimed until a held-out test set confirms it.
- K8-103 (= K8-059) | 2026-11-04 | Srujan | FULL deck para 103; FINAL deck para 181 | RL moved onto the one small reader (GRPO on character error after SFT) because it costs a fraction of RL on three large readers; SFT came first with +0.92.
- K8-099 | 2026-11-04 | Srujan | FULL deck para 87 | Preprocessing dropped in M1: no cleaning at read time; robustness is learned in training. Not yet compared head-to-head with OpenCV cleaning.
- K8-097 | 2026-11-04 | Srujan | FINAL deck para 508 | Plan ladder: the rung measurable today reaches 87.21; with the next point from the other 17 languages it crosses Sarvam's 87.39; the step to 90 is next round.
- K8-082 | 2026-11-04 | Srujan | FINAL deck para 394 | Confidence gate: every line is read twice and compared; where the readings agree the team is right 93% of the time, where they disagree a person looks. Related: K6-038, K8-083 (64% finished automatically, 36% flagged), K8-119.
- K8-079 | 2026-11-04 | Srujan | FINAL deck para 369 | Crossing Sarvam needs the five weak languages plus the next point from the other seventeen.
- K8-065 | 2026-11-04 | Srujan | FINAL deck para 282 | The stated edge is running the model ourselves on-premise, not price.
- ~~K8-055 (= K6-044) | 2026-11-04 | Srujan | FINAL deck para 174; vinay slides line 170 | M1 architecture: one reader, Bodhan IndicOCR (0.8B), plus a LoRA adapter per language, replacing the three parallel readers.~~ Superseded by the 11 Nov decision to leave Bodhan (K4-027, K7-001, K7-034); on 12 Nov the Bodhan weights and adapters were retired for anything sold (K7-094, K7-095). The deck facts K6-052 and K8-042 ("Bodhan base is open licence") are likewise overtaken by K3-007 and K7-051 to K7-057.
- K8-054 | 2026-11-04 | Srujan | FINAL deck para 136 | The first thing to build next is a held-out, double-annotated test set.
- K8-048 | 2026-11-04 | Srujan | FINAL deck para 144 | Never pool the three label tiers; every number quoted is per tier. Same rule in K2-095 and K6-043.
- K8-047 | 2026-11-04 | Srujan | FINAL deck para 125 | A label that cannot be trusted is worse than no label; uncheckable labels are thrown away.
- K6-038 | 2026-11-04 | AksharDrishti deck | vinay slides line 24 | Low-confidence spans always route to human review.
- K4-019 | 2026-11-04 | Vinay | call_2026-11-04_2208 02:24 | Keep the real sample output slides in the main deck, not the appendix. Replaces K4-018 (Srujan, same call 01:30: put one page of sample output in an appendix; status superseded).
- K3-002 | 2026-11-04 | Vinay | wa_K3 line 722 | 10 PM deadline on 4 Nov for the PPT submission. Done.

### 28 Oct 2026 (naming)
- K2-062 | 2026-10-28 | Srujan | wa_K2 lines 0519 | m2 is VisionAlpha, the new experimental model; m1 is the original base evolved into VaultVision.
- K2-061 | 2026-10-28 | Vinay | wa_K2 line 0512 | Two OCR models named vaultvision 1 and vaultvision 2.
- K2-059 | 2026-10-28 | Vinay | wa_K2 line 0509 | The OCR product is named vaultvision 1.0. Srujan kept the name Vajrastra for the model (K2-055); all Vault Stack products use the vault nomenclature (K2-058). Note (K9): the variant-name decision K2-076 and the name suggestions K2-056 and K2-057 were dropped at merge.

### 27 Oct 2026
- K2-041 | 2026-10-27 | Vinay | wa_K2 line 0473 | OCR results to be presented to the jury the next day. Done.

### 6 Oct 2026
- K1-108 | 2026-10-06 | Srujan | wa_K1 line 0283 | Run three variants: Vinay's method, Srujan's own, and a hybrid. Vinay: "You can take the lead" (K1-107).
- K1-105 | 2026-10-06 | Vinay | wa_K1 line 0279 | Run the little experiment first, then decide whether to put effort into the deterministic character-mapping approach.
- K1-102 | 2026-10-06 | Vinay | wa_K1 line 0273 | The first experiment starts with two languages, Hindi and English.

### 1 Oct 2026 (pipeline plan)
- K1-080 | 2026-10-01 | Vinay | wa_K1 line 0185 | The team can decide how much of the total documents to use.
- K1-072 | 2026-10-01 | Vinay | wa_K1 line 0167 | Pipeline step two: crop each bounding box and pass it into AI4Bharat's IndicLID. Srujan's counter-order in K1-076: layout, script detection, OCR, then IndicLID, because IndicLID works on text.
- K1-071 | 2026-10-01 | Vinay | wa_K1 line 0166 | Pipeline step one: localise with DocLayout-YOLO. Licence concern raised by Srujan in K1-077 (looks like AGPL-3.0); K1-068 proposes measuring the layout model already in hand first.
- K1-070 | 2026-10-01 | Vinay | wa_K1 line 0165 | Go step by step, doing each step properly, toward identifying the right character, word and sentence.
- K1-061 | 2026-10-01 | Vinay | wa_K1 line 0145 | First build step is adding a really good layout and language detection model. Srujan's open questions on it: K1-065, K1-066, K1-067.

### 30 Sep 2026 (Plan v2)
- K8-021 | 2026-09-30 | Srujan | Plan v2 pdf para 397 | Nothing is trained until Day 2 produced a number on Sarvam's benchmark; every day ends on a gate that can stop the plan.
- K8-013 | 2026-09-30 | Srujan | Plan v2 pdf para 264 | Significance is tested with paired bootstrap on character error, not the team's own pass/fail cut-off.
- K8-012 | 2026-09-30 | Srujan | Plan v2 pdf para 263 | Every comparison is reported separately for human-checked text and PDF-text-layer text.
- K8-011 | 2026-09-30 | Srujan | Plan v2 pdf para 260 | The headline number comes from Sarvam's public benchmark and scorer, not built by the team.
- K8-009 | 2026-09-30 | Srujan | Plan v2 pdf para 185 | Plan v2 keeps the PPT recipe but builds it in the order that produces proof: fix what is broken, get one comparable number, then train one model where the gap is largest.
- K8-032 | 2026-09-30 | Srujan | Plan v2 pdf para 254 | Punjabi is dropped from fine-tuning because surya and tesseract tie on it.
- K8-031 | 2026-09-30 | Srujan | Plan v2 pdf para 253 | Konkani stays a fine-tuning candidate because surya beats every other local engine on it.
- K1-056 | 2026-09-30 | Vinay | wa_K1 line 0130 | Cross-question call set for the next morning, first half. Done.

### 29 Sep 2026 (Srujan's live research note; Vinay's process asks)
- K8-145 | 2026-09-29 | Srujan | DEEP_LIVE_RESEARCH line 363 | Rejected: synthetic-only evaluation, because synthetic data overstates quality and real scans collapse a 76-point range.
- K8-144 | 2026-09-29 | Srujan | DEEP_LIVE_RESEARCH line 362 | Rejected: Gnani Evon as OCR backbone, because it is text-only with no vision encoder.
- K8-143 | 2026-09-29 | Srujan | DEEP_LIVE_RESEARCH line 361 | Rejected: end-to-end LLaVA-style Indic OCR training, judged worse than fine-tuning an existing OCR model.
- K8-142 | 2026-09-29 | Srujan | DEEP_LIVE_RESEARCH line 360 | Rejected: Sarvam, Bodhan or paid APIs inside the pipeline (rule L3 locked out). Note (K9): the 4 Nov deck then shows M1 built on Bodhan (K8-055, K8-070); the sources do not record when this rejection was lifted, and from 11 Nov it is back in force (K4-027, K7-061).
- K8-141 | 2026-09-29 | Srujan | DEEP_LIVE_RESEARCH line 359 | Rejected: training an OCR VLM from scratch (rule L7, no novel backbone).
- K8-139 | 2026-09-29 | Srujan | DEEP_LIVE_RESEARCH line 350 | For low-resource scripts use synthetic data plus LoRA: synthetic Ol Chiki and synthetic Kashmiri-Nastaliq.
- K8-138 | 2026-09-29 | Srujan | DEEP_LIVE_RESEARCH line 349 | Main path: LoRA on an existing OCR-specialised model (QLoRA Qwen3-VL-8B or LightOnOCR-2-1B) on the four weak cells.
- K8-133 | 2026-09-29 | Srujan | DEEP_LIVE_RESEARCH line 240 | Laya chosen over Jev for the router: free, self-hosted, multilingual, faster, dispatches by script.
- K8-132 | 2026-09-29 | Srujan | DEEP_LIVE_RESEARCH line 192 | Reproduce Sarvam's per-language table; the languages where Sarvam 2.1 can be beaten are the openings.
- K8-131 | 2026-09-29 | Srujan | DEEP_LIVE_RESEARCH line 354 | Run the small_representative split (1,173 samples) first, the full 6,909 for final numbers.
- K7-024 | 2026-09-29 | Vinay | VINAY_DIRECTION para 2.2 line L14 | The deliverable is a draft research plan that he discusses, and then it is final.

### 9 Sep 2026
- K1-011 (= K7-015) | 2026-09-09 | Vinay | wa_K1 line 0023; VINAY_DIRECTION para 2.1 | The first focus is how to label the dataset Vault Stack already holds.

## RR (RAG-RL: financial due-diligence retrieval and rule checking)

- K5-114 (= K5-095) | 2026-11-17 | Vinay | call_2026-11-17_0743 16:01; provided transcript | Share the findings with the professor and try to open an MIT collaboration. Paired commitment K5-097: experiment on the method first, then share.
- K5-048 | 2026-11-14 | Vinay | call_2026-11-14_1847 13:44 | If the core engine and the technology part work, they can be used and the software part can be made quickly for any company.
- K5-047 | 2026-11-14 | Vinay | call_2026-11-14_1847 13:25 | If improvements show in the three-way comparison (paper method, simple RAG, deterministic check: K5-046), build a lot on top of that method.
- K4-165 | 2026-11-13 | Vinay | call_2026-11-13_1615 28:44 | Integrate the new RAG method (the MIT/ARI paper) into the due-diligence RAG modules.
- K4-140 | 2026-11-13 | Srujan | call_2026-11-13_1615 22:38 | Smart investing is an area worth thinking of, but not now, maybe in three months.
- Note (K9): K6-019 (29 Nov, naming the first project "RAG RL") was dropped at merge because its quote was not found. The name RAG-RL is still carried by K6-012, K6-022, K6-025 and K6-027.

## MD (Medical Dataset)

- No decision object for MD survives the merge as active. ~~K5-144~~ (28 Nov) is listed under PF as superseded. The current scope is set by 29 Nov statements: PII removal before any fine-tuning (K6-011, K6-020), as one of the three focus areas (K6-012).

## Addendum (two decisions found by the final count check and placed here, because this file is append-only)

- K3-008 | 2026-11-05 | Vinay | wa_K3 lines 0782-0785 (VV) | Ditch Bodhan and use a fully open-source model instead, because they cannot commercialise on top of Bodhan's licence. Active. First recorded step of the move completed on 11 to 12 Nov (K4-027, K7-001) and confirmed on 29 Nov (K6-015).
- K2-017 | 2026-10-14 | Vinay | wa_K2 line 0394 (PF) | Stop the gpt-oss-20b process that was holding 12 GB of GPU memory on the box. Done. Context: K2-008, K2-016.
