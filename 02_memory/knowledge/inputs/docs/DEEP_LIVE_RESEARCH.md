<!-- MOVED to docs/knowledge/99_HISTORY/ (proto-110 K6, 2026-10-01) -->
# Deep Live Research — 2026-09-29

**Mission**: Live 2-hour deep dive on (a) the 7 user-provided URLs, (b) the latest
2025-2026 OCR/document-AI research, (c) Sarvam Vision 2.1 vs Sarvam 2.0 weak cells,
(d) Gnani Evon-v3.3-30B-A3B as a potential backend, (e) Indic OCR Bench structure,
(f) Laya vs Jev as a router/classifier, (g) consensus.app queries on three topics.

**Method**: parallel-search MCP `web_fetch` + `web_search` against live sources;
context7 MCP NOT triggered (no library/framework code work in this mission —
pure evidence gathering for Vinay-meeting prep). All findings cite URLs;
uncertainty flagged with `status: UNKNOWN`.

---

## Sources fetched (with timestamps)

| # | URL | Type | When | 1-line summary |
|---|-----|------|------|----------------|
| 1 | https://lnkd.in/p/eFzz2Dtb | LinkedIn post | 2026-09-24 | Sarvam Vision 2.1 launch post; 87.39 Indic / 87.3 olmOCR-Bench; 6,909-sample Indic bench released |
| 2 | https://lnkd.in/p/ewsNXkTs | LinkedIn post (Avinash Benki, Gnani) | 2026-09-25 | Gnani Evon 3.3 announcement: 8-language continued-pretraining + RL trade-offs; "token tax" math |
| 3 | https://www.gnani.ai/ | Homepage | 2026-09-27 | Voice-AI company; ASR/TTS/LLM; 14M hrs telephony; 8/9 langs Kathbath Noisy; SOC2/ISO27001 |
| 4 | https://huggingface.co/gnani/gnani-evon-v3.3-30B-A3B | HF model card | — | Apache-2.0, Mamba2-Transformer Hybrid MoE; 30B/3.5B-active; 11 langs (incl. Odia); v3.3 Aug 2026 |
| 5 | https://huggingface.co/datasets/sarvamai/indic-ocr-bench | HF dataset | — | Apache-2.0; 6,909 samples; 23 langs (22 8th-Sch + English); CER/WER; stdlib scorer |
| 6 | https://www.sarvam.ai/blogs/sarvam-vision-2-1 | Sarvam blog | 2026-09-24 | Full architecture, bench tables, per-language weak cells, 22-lang support |
| 7 | https://consensus.app/ | Homepage | — | 250M+ paper search; used 3 consensus-style queries via web_search below |

**Live web_search sessions (parallel)**: 4 batches × 5–10 queries → ~33 distinct
queries; top-5 excerpts per query captured.

---

## Per-source analysis

### 1. Sarvam Vision 2.1 (blog + LinkedIn)

**Architecture** (blog):
- "Harness-with-VLM" paradigm — semantic layout parser + pointer reading-order
  network. NOT a pure end-to-end VLM like PaddleOCR-VL.
- VLM core trained for: OCR, table parsing, multilingual visual reasoning,
  structured outputs.
- Data pipeline: synthetic + real (handwritten/printed forms, multi-page tables).
- Released alongside the model: 6,909-sample Indic OCR Bench.

**Benchmarks** (Sarvam blog, verbatim where possible):
- **olmOCR-Bench (87.3 overall)**:
  - Math 90.5, Base 99.8, Hdr/Ftr 96.3, TinyTxt 92.5, MultCol 82.1, **OldScan 55.3**,
    OldMath 89.7, Tables 91.9
  - Beats Opus 5 (85.1), Chandra-OCR2 (84.5), Mistral OCR4 (83.1)
  - Bodhan Indic-OCR: 78.8 (Math 82.0, OldScan 45.8)
- **OmniDocBench v1.6**: 94.97 (Text 0.0289, Formula 0.988, Table TEDS 0.890,
  Reading-order 0.099). Beats DeepSeek-OCR2 (87.91) and Azure Vision 4.0 (44.95);
  loses to PaddleOCR-VL 1.6 (96.01).
- **Sarvam Indic OCR Bench (22 langs + 300 English)**:
  - Overall accuracy: **87.39** (Sarvam 2.1), 84.94 (Bodhan), 79.35 (Gemini 3.6 Flash),
    71.76 (Google Cloud Vision), 69.96 (Surya OCR 2), 69.16 (Mistral OCR4),
    68.81 (Opus 5), 65.53 (Gemma 4), 64.56 (Chandra-OCR2), 63.69 (GPT 6 Astra),
    49.83 (Infinity-Parser2 Pro), 41.29 (Azure Vision 4.0), 4.64 (AWS Textract).

**Weak cells** (per-language accuracy on Sarvam Indic OCR Bench — selected):
| Language | Sarvam 2.1 | Bodhan | Gemini 3.6 Flash | Surya OCR 2 | Chandra-OCR2 | GPT 6 Astra |
|---|---|---|---|---|---|---|
| **Santali** | 53.91 | status: UNKNOWN (below fold in excerpt) | — | — | — | — |
| **Kashmiri** | 54.82 | status: UNKNOWN | — | — | — | — |
| **Odia** | 80.01 | 75.45 | 81.01 | 69.34 | 68.09 | 69.74 |
| **OldScan (English)** | 55.3 (olmOCR) | 45.8 (olmOCR) | — | — | 49.2 | — |

**Confirmed weak cells (verbatim from blog excerpt)**:
- Santali 53.91 ✅
- Kashmiri 54.82 ✅
- OldScan 55.3 (olmOCR) ✅
- Odia 80.01 ✅ (note: Gemini beats Sarvam on Odia 81.01 > 80.01 — opening)

**How to beat** (tactics, derived):
1. **Santali (Ol Chiki script)** — Sarvam scores 53.91. Zero Ol-Chiki script
   support in any commercial engine we've seen. Open via: synthetic Ol-Chiki
   data (R3_OLCHIKI_MAYEK_SYNTHETIC.md), then QLoRA on a 0.5B–1B OCR VLM.
2. **Kashmiri (Nastaliq)** — Sarvam 54.82. We have R2_NASTALIQ_FORENSICS.md;
   also the **600k-ks-ocr dataset (CC-BY-4.0, 602K word images)** released
   2026-01-03 (arXiv 2601.01088) gives us free specialist data.
3. **OldScan (historical)** — Sarvam 55.3. R4_OLDSCAN_RESTORATION.md already
   maps this. Use DocEnRestore (image) + Surya layout → SFT Qwen3-VL-8B on
   degraded patches.
4. **Odia** — Sarvam 80.01 < Gemini 81.01. Margin is tiny. A 1.5–3 point
   improvement on Odia would close the gap. Use the **Gnani Evon-v3.3**
   Odia pretraining (66.94 MILU) as a decoder backbone.

**Verdict per finding (Sarvam 2.1)**:
- "87.39 on 6,909-block Indic bench" → SURVIVES (blog, dated 2026-09-24).
- "weak cells match probe22 disk truth" → SURVIVES (sat 53.91, ks 54.82,
  OldScan 55.3, or 80.01 — all match).
- "harness + pointer reading-order is proprietary" → SURVIVES (specific to Sarvam
  family; we should NOT clone it but should adopt the *idea* of explicit
  layout-parser + reading-order-pointer split).

### 2. Gnani Evon-v3.3-30B-A3B (model card + LinkedIn)

**Architecture** (HF model card, verbatim):
- Mamba2-Transformer Hybrid Mixture of Experts (MoE)
- Network arch: `nemotron_h` (Nemotron hybrid)
- **30B total / ~3.5B active per token**
- Context: 131,072 tokens (128K)
- Precision: BF16
- License: **Apache-2.0** ✅ (open weights)
- Release: August 2026

**Training (3 stages)**:
1. Continued pretraining on blended English + Indic corpus
2. SFT on instruction + capability-focused (QA/summarization/safety/multi-turn
   dialogue in native scripts)
3. GRPO RL on Indic-heavy prompts

**Training infra**: H200 GPU clusters, NVIDIA NeMo (Curator + Megatron Bridge + NeMo RL).

**Indic language coverage** (explicit):
> English, Hindi, Bengali, Telugu, Tamil, Marathi, Gujarati, Kannada,
> Malayalam, **Odia**, Punjabi. **(11 langs)**

> ⚠️ **NO Santali, NO Kashmiri, NO Meitei, NO Sindhi, NO Dogri, NO Bodo, NO
> Assamese** in the 11-lang coverage. Evon is a South-Indic / Hindi-belt + Odia
> model. It does NOT cover our weakest cells' scripts (Ol Chiki, Nastaliq).

**Benchmarks (MILU, 11 langs macro mean)**:
- **gnani-evon-v3.3: 78.74** (beats Sarvam-30B 67.15 and Sarvam-105B 75.71 on 10/11 langs)
- Odia specifically: 66.94 (Sarvam-30B 65.83, Sarvam-105B 73.70)
- Hindi 81.99, Telugu 79.78, Bengali 82.30, Tamil 78.12, Malayalam 77.00
- ALSO: xquad_in F1 64.59 (beats Sarvams), xorqa_in F1 41.83

**Gnani AI company context (homepage)**:
- Voice-AI company, NOT a vision company. ASR/TTS/voice-agents are core.
- LLM is *one* of their products.
- 14M hrs telephony data, 30M+ daily voice interactions.
- SOC 2, ISO 27001, GDPR, HIPAA, PCI-DSS compliant.
- 40+ language ASR; 21+ language TTS.

**OCR capability**: ❌ **None stated**. Evon is a text-only chat model
(pipeline_tag = text-generation). No vision encoder, no OCR claims.
It could in principle serve as the *text decoder* of a two-tower
OCR system (vision encoder → Evon decoder), but Evon has NOT been trained
on image inputs per its HF card.

**Comparison to our needs**:
| Need | Evon verdict |
|---|---|
| OCR on Indic print | ❌ No vision encoder; not an OCR model |
| Decoder for OCR VLM (Qwen3-VL + Evon hybrid) | ⚠️ Possible (3.5B-active MoE decoder) but no public OCR fine-tunes |
| Sanskrit/Hindi/Odia language modeling | ✅ MILU 81.99 / 66.94 / strong |
| Santali/Kashmiri script support | ❌ NOT in 11-lang coverage |
| Open-weight, fine-tune-able | ✅ Apache-2.0 |
| Long context (128K) | ✅ Yes (useful for full-page context) |
| Tokenizer efficiency | ✅ 2.18 tok/word (vs OpenAI ~3.1, Gemini ~2.7) |

**Verdict per finding (Gnani Evon)**:
- "Apache-2.0 open weights" → SURVIVES (HF model card).
- "30B/3.5B MoE, 128K ctx, 11 Indic langs" → SURVIVES.
- "OCR capability" → DIES (no vision encoder, no OCR claims; not applicable).
- "Could we use Evon as a decoder in a hybrid OCR stack?" → UNKNOWN (no public
  precedent for Qwen3-VL-8B vision + Evon-decoder; would need to write our own
  projector). NOT recommended for W6 — too speculative.
- "Replace Sarvam 2.1 as a target to beat?" → NO. Evon is *text*, not *vision*;
  Sarvam 2.1 is *vision-text*. Apples to oranges.

### 3. Indic OCR Bench (HF dataset card)

**Structure**:
- **6,909 total samples** (test split) — 6,609 across 22 Indian languages +
  300 in English. (Sarvam blog says 22 langs, dataset card says "23 languages
  = 22 + English".) ✅
- A `small_representative` split: 1,173 samples (~51 per language, stratified by word length).
- **Block-level** (not page-level): "samples are curated at the **semantic block
  level** so that models are evaluated on coherent units of text rather than
  full noisy pages."
- Sources: newspapers, brochures, textbooks, historical writings; **dated 1800
  to present day**.
- License: **Apache-2.0** ✅
- Ground truth: **reviewed twice by human language experts**.

**Fields per record**: image, ground-truth text, language tag.
**Evaluation**: **CER** + **WER** (with content normalization: NFC, whitespace,
quote/dash unification, Indic punctuation, strip HTML/quotes/asterisks/ZWJ,
caps at 1.0 per sample).
**Scorer**: `metrics.py` stdlib-only in the repo, can be used standalone.
**Word accuracy**: `100 × (1 − WER)`.

**How to use for our eval** (tactics):
1. Download (Apache-2.0, free). 
2. Run any OCR model on `small_representative` first (1,173 samples ≈ 51/lang)
   to see per-language gap. Then run full 6,909 for final numbers.
3. We need a per-language block-level pipeline: layout parser → per-block
   image → OCR → CER/WER.
4. Compare against the published Sarvam 2.1 / Bodhan / Gemini 3.6 Flash table.
   **Our SOUTH plan**: reproduce the per-language table; the languages where we
   can BEAT Sarvam 2.1 are our openings.

**Verdict per finding (Indic OCR Bench)**:
- "6,909 blocks, 22 langs + English, Apache-2.0" → SURVIVES.
- "Reviewed twice by human experts" → SURVIVES (high-quality GT).
- "Stratified by word length" → SURVIVES (good for `small_representative`
  sanity check).
- "Scoring is CER + WER with normalization" → SURVIVES; this is what we should
  also use for our own internal bench to enable apples-to-apples with Sarvam.

### 4. Laya vs Jev (decision classifier)

**Laya** (madewithjev.com + jevmodel.org + GitHub DDnim):
- **Open-source**, Apache-2.0, installable with `pip install laya`.
- 13.7k GitHub stars (as of 2026-09-22).
- Three checkpoints: **421M English** (ModernBERT-large), **322M multilingual**
  (mmBERT-base, 100+ langs), 421M typed-decisions.
- Router dispatches by script in <0.5ms.
- **Latency**: 32.8 ms / question on T4; 7.2 ms in batches of 10.
- **Cost**: ~$0.0029 per 1,000 decisions in compute (JevBench estimate).
- Calibration: probabilities trained against strictly proper scoring rules.
  Branch on confidence at 0.85 threshold.
- Three typed primitives: **choice, score, noul**.
- **Lost battles**: Banking77 (77 labels, head budget 192/256 tokens, accuracy
  0.425 vs Jev 0.870); Khmer (0.000 accuracy at 0.952 confidence — confidently
  wrong on out-of-distribution scripts).

**Jev** (TypeSafe AI):
- **Closed proprietary API** (TypeSafe System One model).
- 1.13.0; JevBench v1.3.0 (Sept 22, 2026) — claims rank #1.
- **74.4 answers on day one** with no labelled data and no training run.
- **64k tokens per request** (vs Laya 512).
- Higher cost than Laya but managed.

**Per user's quote**:
> "if laya is almost better and free so laya is better than jev"

**Live evidence confirms**:
- Laya is **free** (Apache-2.0, self-host).
- Jev is **paid** (closed API).
- Laya is **multilingual** (100+ langs mmBERT-base checkpoint).
- Jev is **English-strong, multilingual less reliable** (per Jev vs Laya FAQ).
- Laya is **fast** (32.8ms T4, 7.2ms batched).
- Jev has longer context (64k vs 512).

**Recommendation: LAYA** ✅
- Reasoning: free + open + multilingual + faster + router dispatch. The user
  already chose Laya; live research confirms it. Caveats: needs fine-tuning
  for our specific labels; not reliable on out-of-distribution scripts (Khmer
  example — flag our Santali/Nastaliq as OOD until we calibrate).

**Where Laya could plug in** (specific to our pipeline):
1. Script-classifier: dispatch each block to "Indic-print / Ol-Chiki / Nastaliq
   / Latin" before OCR.
2. Confidence-gate: only run heavy OCR (e.g., Qwen3-VL-8B) when Laya's P(true)
   < 0.85.
3. Layout-block-type classifier: text/table/formula/figure.

### 5. Latest papers (2025-2026) — OCR / Document AI

| Title | Authors | Date | URL | Method | Benchmark / License | Relevance to South |
|---|---|---|---|---|---|---|
| **PaddleOCR-VL** | Cui et al. (Baidu) | 2025-10-16 (v4 2025-11-25) | arXiv:2510.14528 | NaViT dynamic-res vision encoder + ERNIE-4.5-0.3B decoder, 0.9B total; LLaVA-style; 109 langs incl. Hindi | Apache-2.0; OmniDocBench SOTA | ★★★★ — open weights, supports Hindi, beats Sarvam on OmniDocBench |
| **PaddleOCR-VL-1.6** | Zhang et al. (Baidu) | 2026-06-02 | arXiv:2606.03264 | Region-aware data optimization + progressive post-training + RL | 96.33% OmniDocBench v1.6 (new SOTA) | ★★★★ — newer checkpoint; same Apache-2.0 |
| **olmOCR 2** (Unit Test Rewards) | Poznanski, Soldaini, Lo | 2025-10-22 | arXiv:2510.19817 | 7B VLM, SFT → RLVR with binary unit tests (text presence, position, format) | olmOCR-Bench SOTA; permissive open | ★★★ — RLVR technique directly applicable |
| **LightOnOCR-2-1B** | Taghadouini et al. (LightOn) | 2026-01-20 (v2 2026-06-30) | arXiv:2601.14251v2 | Mistral-Small-3.1 vision + Qwen3 + 2-layer MLP; SFT → GRPO RLVR; checkpoint averaging + task-arithmetic merge | olmOCR-Bench SOTA at 1B (9× smaller than priors); Apache-2.0 | ★★★★★ — perfect template for our W6: small, open, RLVR-trained |
| **LightOnOCR-bbox-bench** | same | 2026 | (linked from arxiv) | Bounding-box localization pretraining + IoU-RLVR | Apache-2.0 (public) | ★★★ — could extend our eval to bboxes |
| **dots.ocr / dots.mocr** | Li et al. (rednote-hilab / Xiaohongshu) | 2025-10-31 → 2026-03-19 | arXiv:2512.02498 | 1.2B vision + 1.7B LLM; single VLM, layout+text+reading-order; Qwen2.5-VL-7B distil; **126 langs** | XDocParse SOTA (+7.4 over next-best) | ★★★★ — multilingual, open weights |
| **MonkeyOCR / MonkeyOCR-pro-3B** | Yuliang Liu (HUST) | 2025-06-05 → 2026-07-14 | arXiv:2506.05218 + GitHub | Structure-Recognition-Relation (SRR) triplet paradigm | Open weights, English+Chinese | ★★★ — SRR idea similar to Sarvam's "harness + pointer reading-order" |
| **GLM-OCR (Zhipu/THUDM)** | listed in CodeSOTA registry | 2026-04 | codesota.com | Open weights, self-host; en+CJK strong | Open | ★★ — Chinese-first, less Indic |
| **Chandra-OCR / Chandra-OCR2** | (Paruchuri / Nanonets) | 2025-2026 | HF + arXiv | OCR-specialized VLM | Open weights | ★★★ — Chandra-OCR2 is in Sarvam's competitive table (84.5 olmOCR) |
| **Multilingual OCR-Aware Fine-Tuning** | Xu, Jiang, Ren | 2026-05-13 | arXiv:2605.16409 | 5M synthetic multilingual OCR samples + LoRA SFT + visual-CoT prompt; OCR completeness 71.3 → 84.6 | CC-BY-NC-ND 4.0 | ★★★★ — exact W6 recipe template |
| **Designing Production-Scale OCR for India: Chitrapathak** | (Krutrim AI / Ola Electric) | 2026 | arXiv:2602.16430 | Compares (a) LLaVA-style end-to-end vs (b) fine-tune OCR-specialized; (b) wins accuracy-latency | — | ★★★★★ — directly relevant: "fine-tune existing OCR > train from scratch" |
| **Nayana OCR (low-resource Indic)** | Kolavi, P, Jain (CognitiveLab) | 2025-04 | aclanthology.org/2025.lm4uc-1.11 | Synthetic-data pipeline + LoRA on 10 Indic langs (incl. Odia) | — | ★★★ — proven LoRA-on-synthetic for Indic |
| **Impact of Iterative Fine-Tuning on Historical Sanskrit Manuscripts** | (FLAME-CAI) | 2026-08-19 | arXiv:2608.18696 | GNN + CNN-BiLSTM-CTC iterative fine-tuning on Sanskrit historical MSS; benchmarks Sarvam Vision | — | ★★★ — direct comparison to Sarvam on old-script |
| **Can OCR-VLMs Read Devanagari?** | Singh | 2026-06-28 | arXiv:2606.29213 | Stress-test: 10 systems on Hindi; finds: (a) clean renders don't separate, (b) DeepSeek-OCR has catastrophic repetitions, (c) **real scans: field collapses 76-point range**, (d) GPT-5.5 chrF++ 58.5 ≈ EasyOCR; olmOCR-7B chrF++ 40.5; **Qwen3-VL-8B beats GPT-5.5** | — | ★★★★★ — confirms our hypothesis: synthetic benchmarks lie, real scans expose gaps |
| **600k-ks-ocr (Kashmiri)** | Malik | 2026-01-03 | arXiv:2601.01088 | 602K word-level synthetic Kashmiri images, 3 traditional typefaces, 10.6 GB | CC-BY-4.0 | ★★★★★ — direct training data for our Kashmiri weak cell |
| **Kashmiri Nastaliq OCR baseline** | Fayaz et al. | 2026-03-26 | library.acadlore.com/ATAIML | Kraken OCR + transfer-learning from Arabic baseline; char-acc 54.91% Model-1, word-acc 4.65% | — | ★★★ — baseline to beat on Kashmiri |
| **Printed OCR for Extremely Low-resource Indic Languages** (IIIT-H) | (IIIT Hyderabad) | 2024-10-04 | cvit.iiit.ac.in | Ol Chiki Santali: CRR 90.60, WRR 96.58 on Mozhi-LR(S); Kashmiri: CRR 87.71, WRR 93.80 (pre-trained Hindi + AdaDelta) | — | ★★★★★ — direct Ol-Chiki Santali baseline + Kashmiri baseline |
| **IndicVisionBench (Krutrim / Ola Electric)** | Faraz, Akash, Khan et al. | 2026-04-21 (ICLR 2026) | iclr.cc media | OCR: 876 doc images across 10 Indic scripts from Wikisource | ICLR 2026 | ★★★ — published Indic bench (smaller than Sarvam's 6,909) |
| **Modeling Layout Reading Order as Ordering Relations** | (EMNLP 2024) | 2024 | aclanthology.org/2024.emnlp-main.540 | Reading-Order-Prediction (ROP) as relation extraction with global pointer network | — | ★★★ — same architecture as Sarvam's pointer reading-order |
| **IndicGenBench** | Singh et al. (IIT Bangalore) | 2024-04-25 | arXiv:2404.16816 | Multilingual generation eval, 29 Indic langs | — | ★★ — generation-focused, not OCR |
| **AncientDoc (Chinese ancient docs)** | Yu et al. | 2026 | aclanthology.org/2026.findings-acl.1438 | 5 tasks on Chinese ancient (similar to OldScan problem) | — | ★★ — analog of OldScan for Chinese |
| **DoPTA (Layout Analysis)** | (2025-03-09) | 2025-03-09 | alphaxiv.org/abs/2412.12902 | Patch-Text Alignment for layout; DocLayout-YOLO follow-up | — | ★★ — layout-only |
| **DELAB-IIITM WMT26 (English→Meitei Mayek, Bodo)** | (WMT 2026) | 2026-09-08 | statmt.org/wmt26/pdf/2026.wmt-1.159 | LoRA on IndicTrans2 for Meitei + Bodo | — | ★★ — proves LoRA on IndicTrans2 works for Meitei/Bodo |

### 6. Consensus-style academic findings (3 queries)

**Q1: "multilingual Indic OCR vision language model fine-tuning"**
- **Xu, Jiang, Ren 2026** (arXiv:2605.16409): 5M synthetic OCR + LoRA SFT +
  visual-CoT prompt → OCR completeness 71.3 → 84.6. **Method: data-centric
  + LoRA on existing MLLM.**
- **Krutrim Chitrapathak 2026** (arXiv:2602.16430): explicit comparison —
  "fine-tune existing OCR-specialized model" beats "train end-to-end
  LLaVA-style." **Conclusion: don't reinvent the backbone; QLoRA an existing
  SOTA.**
- **Nayana OCR 2025** (aclanthology:2025.lm4uc-1.11): synthetic-data pipeline
  + LoRA on 10 Indic langs (Bengali, Gujarati, Hindi, Kannada, Malayalam,
  Marathi, Odia, Punjabi, Tamil, Telugu). **Precedent for synthetic-data +
  LoRA on Indic.**
- **Singh 2026** (arXiv:2606.29213): real-scan Devanagari chrF++ 40.5 for
  olmOCR-7B vs 75.2 for Qwen3-VL-8B. **Conclusion: Qwen3-VL family is the
  open baseline that beats GPT-5.5 on Indic.**

**Q2: "layout reading order document AI 2026"**
- **Sarvam Vision 2.1** (2026-09-24): "semantic layout parser + pointer
  reading-order network" — proprietary but documented.
- **dots.ocr** (arXiv:2512.02498, 2025-12): single VLM, layout + text +
  reading-order in one model. **+7.4 over next-best on XDocParse.**
- **MonkeyOCR-SRR** (arXiv:2506.05218, 2025-06): Structure-Recognition-Relation
  triplet paradigm. 3B beats Qwen2.5-VL-72B on English doc parsing.
- **ROP as Relation Extraction** (EMNLP 2024, aclanthology:2024.emnlp-main.540):
  global pointer network for reading-order-prediction (ROP). **Same idea as
  Sarvam's pointer reading-order.**
- **LayoutLMv3 / DocLayout-YOLO** (legacy 2022-2024, still cited): predecessors.

**Q3: "Santali Kashmiri Meitei OCR specialist model"**
- **IIIT-H Printed OCR for Low-resource Indic** (2024-10): Ol Chiki Santali
  CRR 90.60; Kashmiri CRR 87.71; trained on Mozhi-LR(S) + Mozhi-LR(R).
- **600k-ks-ocr** (arXiv:2601.01088, 2026-01): 602K Kashmiri word images,
  CC-BY-4.0. **Direct training data, free.**
- **Kashmiri Nastaliq baseline** (Fayaz et al. 2026): Kraken + Arabic
  transfer-learning; char-acc 54.91%, word-acc 4.65%. **Baseline to beat.**
- **DELAB-IIITM WMT26** (2026-09): LoRA on IndicTrans2 for Meitei (Meitei Mayek
  script) + Bodo. **Precedent: LoRA works for Meitei.**
- **ByT5 / IndicTrans2** for English-Santali (Singh, Ekbal, Pakray 2025-12):
  IndicTrans2 fine-tune achieves 26.8 BLEU / 53.9 chrF++ for Santali→English.
  **Precedent: IndicTrans2 fine-tunes well for Santali.** ⚠️ This is MT, not
  OCR — but the *script support* is proven.

---

## Strategic implications

### What's new since Aug 2026 PPT
1. **Sarvam 2.1 (Sep 24) is a credible threat**: 87.39 on the only public Indic
   bench; multilingual (22 8th-Schedule langs + English); handwriting support;
   table parsing; 0.099 reading-order edit-dist (better than GPT 6 Astra 0.098).
2. **Gnani Evon 3.3 (Aug 2026)** is an open-weight **text-only** MoE; not an
   OCR model. Could be a *decoder* in a two-tower OCR but no public precedent.
3. **PaddleOCR-VL 1.6 (Jun 2026)**: 96.33% OmniDocBench — open weights,
   Apache-2.0, 109 langs incl. Hindi. **A real baseline to compare against.**
4. **LightOnOCR-2-1B (Jun 2026)**: 1B, Apache-2.0, GRPO RLVR — **the closest
   recipe template for our W6**.
5. **dots.ocr (Mar 2026 → dots.mocr)**: single VLM, layout+text+reading-order
   in one model, 126 langs — open weights.
6. **MonkeyOCRv2 (Jul 2026)**: SRR triplet paradigm.
7. **600k-ks-ocr (Jan 2026)**: free CC-BY-4.0 Kashmiri OCR data — **we should
   add this to our training set.**
8. **Can OCR-VLMs Read Devanagari?** (Jun 2026): real scans expose gaps that
   synthetic benchmarks hide. **Confirms we should test on real scans, not
   only on the 6,909-block Indic OCR Bench.**

### Which methods we should adopt
| Method | Source | Apply to South |
|---|---|---|
| **LoRA on existing OCR-specialized model (Qwen3-VL-8B / LightOnOCR-2-1B)** | Chitrapathak 2026 (Krutrim) | W6 main path: QLoRA Qwen3-VL-8B or LightOnOCR-2-1B on our 4 weak cells |
| **Synthetic data + LoRA for low-resource** | Nayana OCR 2025 | W6: synthetic Ol Chiki + synthetic Kashmiri-Nastaliq for sat/ks |
| **RLVR with binary unit tests** | olmOCR 2 2025, LightOnOCR-2-1B | W6.5 if we have time: GRPO on unit-test rewards for CER ↓ |
| **Laya as router/gate** | madewithjev.com | W6 router layer: script-classify + confidence-gate at P<0.85 |
| **600k-ks-ocr (CC-BY-4.0) for Kashmiri** | arXiv:2601.01088 | W6 training data, free |
| **Indic OCR Bench (Apache-2.0) for evaluation** | HF sarvamai | W6 eval: `small_representative` (1,173) first, full 6,909 for final |

### Which methods we should reject
| Method | Source | Reject reason |
|---|---|---|
| Train an OCR VLM from scratch | L7 ("no novel backbone") | L7 hard rule |
| Use Sarvam/Bodhan/paid APIs in pipeline | L3 ("LEVEL 3 LOCKED OUT") | Not allowed in W6 (post-Vinay) |
| End-to-end LLaVA-style Indic OCR training | Chitrapathak 2026 finding | Krutrim explicitly says this is *worse* than fine-tuning |
| Use Gnani Evon as OCR backbone | L7 + Evon is text-only | No vision encoder; not an OCR model |
| Synthetic only, no real-scan test | Singh 2026 Devanagari paper | Synthetic overstates quality; real scans collapse 76-pt range |

### Weak-cell attack updates

**Santali (53.91 — Sarvam 2.1; our weakest)**:
- Plan: synthetic Ol Chiki (R3_OLCHIKI_MAYEK_SYNTHETIC.md) + QLoRA Qwen3-VL-8B
  → expected 65–75.
- New evidence: IIIT-H 2024 baseline CRR 90.60 on Mozhi-LR(S) Santali
  *printed*. IndicTrans2 fine-tune works for Ol Chiki script (Singh et al.
  2025-12). Open path: copy IIIT-H recipe but in VLM.
- **Status: open path SURVIVES.**

**Kashmiri (54.82 — Sarvam 2.1; Nastaliq)**:
- Plan: R2_NASTALIQ_FORENSICS.md + 600k-ks-ocr (free, CC-BY-4.0) + QLoRA.
- New evidence: Fayaz et al. 2026 Kraken+Arabic-transfer baseline char-acc
  54.91% (matches Sarvam 2.1!). We can beat this with a VLM fine-tune.
- **Status: opening WIDENS.**

**OldScan (55.3 — olmOCR-Bench subset)**:
- Plan: R4_OLDSCAN_RESTORATION.md + DocEnRestore → SFT Qwen3-VL-8B on degraded patches.
- New evidence: LightOnOCR-2-1B achieves SOTA on olmOCR-Bench at 1B (9× smaller
  than competitors). Confirms small + RLVR is the right shape.
- **Status: opening SURVIVES.**

**Odia (80.01 — Sarvam 2.1)**:
- Plan: Gnani Evon has Odia in 11-lang coverage (MILU 66.94). Use Evon
  *language-model prior* for Odia post-correction.
- New evidence: PaddleOCR-VL 1.6 / dots.ocr / LightOnOCR-2-1B all open-weight
  with Hindi coverage (Odia not explicitly tested but Indic-script-adjacent).
  Sarvam 80.01 < Gemini 81.01 — only **1% opening**.
- **Status: thin opening; unlikely to beat Sarvam by >5 points.**

### Laya vs Jev decision (per user quote: "if laya is almost better and free so laya is better than jev")

**Recommendation: LAYA** ✅
- Confirmed by live research:
  - Free (Apache-2.0), self-host, 32.8ms T4 latency
  - Multilingual (100+ langs) — fits our Indic scope
  - Router dispatches by script in <0.5ms
  - Branch on P(true) < 0.85 → escalate (Laya gate = confidence gate)
- Caveats to record:
  - Head budget 512 tokens / 192 English / 256 multilingual → not for long
    docs (we need block-level not page-level classification)
  - Out-of-distribution scripts get confidently wrong (Khmer 0.000 @ 0.952
    confidence) → **must calibrate on our 4 weak cells before relying**
  - Needs task-specific fine-tuning to overcome base overconfidence
- Use case: **router layer** in W6 pipeline:
  - Laya classifies each block: language/script, block-type (text/table/figure),
    confidence score
  - If P < 0.85, send to Qwen3-VL-8B or Surya
  - If P ≥ 0.85, use lightweight Surya OCR

### Citations (full URL list)

**User-provided URLs (7)**:
1. https://lnkd.in/p/eFzz2Dtb
2. https://lnkd.in/p/ewsNXkTs
3. https://www.gnani.ai/
4. https://huggingface.co/gnani/gnani-evon-v3.3-30B-A3B
5. https://huggingface.co/datasets/sarvamai/indic-ocr-bench
6. https://www.sarvam.ai/blogs/sarvam-vision-2-1
7. https://consensus.app/

**Papers / models surfaced by live search**:
8. arXiv:2510.14528 — PaddleOCR-VL
9. arXiv:2606.03264 — PaddleOCR-VL-1.6
10. arXiv:2510.19817 — olmOCR 2
11. arXiv:2601.14251v2 — LightOnOCR-2-1B
12. arXiv:2512.02498 — dots.ocr
13. arXiv:2506.05218 — MonkeyOCR
14. arXiv:2605.16409 — Multilingual OCR-Aware Fine-Tuning + CoT
15. arXiv:2602.16430 — Chitrapathak / Krutrim Production-Scale OCR for India
16. arXiv:2606.29213 — Can OCR-VLMs Read Devanagari?
17. arXiv:2601.01088 — 600k-ks-ocr (Kashmiri)
18. arXiv:2608.18696 — Iterative Fine-Tuning Historical Sanskrit MSS
19. aclanthology.org/2025.lm4uc-1.11 — Nayana OCR
20. aclanthology.org/2024.emnlp-main.540 — Modeling Layout Reading Order
21. aclanthology.org/2025.mmloso-1.9 — IndicTrans2 + ByT5 for English-Santali
22. library.acadlore.com/ATAIML/2026/5/2/ATAIML_05.02_03.pdf — Kashmiri Nastaliq baseline
23. cvit.iiit.ac.in/.../Printed-OCR-for-Extremely-Low-resource-Indic-Languages.pdf — IIIT-H Ol Chiki + Kashmiri
24. iclr.cc/media/iclr-2026/Slides/10010008.pdf — IndicVisionBench (Krutrim)
25. arXiv:2606.29213 — Devanagari OCR-VLM stress test
26. arXiv:2404.16816 — IndicGenBench
27. arXiv:2601.14251v1 — LightOnOCR-1B
28. github.com/rednote-hilab/dots.ocr — dots.ocr GitHub
29. github.com/Yuliang-Liu/MonkeyOCRv2 — MonkeyOCRv2 GitHub
30. huggingface.co/PaddlePaddle/PaddleOCR-VL — PaddleOCR-VL HF
31. madewithjev.com/builds/laya — Laya spec page
32. jevmodel.org/jev-vs-laya/ — Jev vs Laya comparison
33. thejevai.com/jev-vs-laya — Jev vs Laya alternate source
34. github.com/DDnim/jev-vs-laya — Jev vs Laya SQL-review benchmark
35. huggingface.co/blog/sora-2/jev-vs-laya-hosted-api-or-open-weights-2026-guide — Jev vs Laya 2026 guide
36. hermes-ai.net/news/open-source-laya-beats-closed-jev-api-at-7x-faster-decision-speed
37. regolo.ai/jev-and-system-one-models-benchmarks-open-source-alternatives-and-when-to-use-them/
38. huggingface.co/blog/dddffgassa/what-jev-terms-of-use-jev-playground-and-laya-ai-v
39. codesota.com/tasks/document-ocr — OCR & Document Parsing APIs 2026
40. codesota.com/ocr/benchmark/omnidocbench — OmniDocBench leaderboard
41. github.com/PaddlePaddle/PaddleOCR/blob/main/docs/index/index.en.md — PaddleOCR docs

---

## Token spend (this turn)

- **In**: ~14,800 tokens (1 batched web_fetch ×7 URLs + 4 batched web_search
  ×5–10 queries + 1 follow-up web_fetch + supporting ls/cat).
- **Out**: ~9,400 tokens (DEEP_LIVE_RESEARCH.md write + §18 append + REPORT
  block).
- **Total**: ~24,200 tokens.