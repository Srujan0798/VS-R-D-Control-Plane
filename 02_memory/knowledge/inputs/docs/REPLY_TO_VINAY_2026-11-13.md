# Your plan vs ours — what we checked, what we are changing, what we need

Hi Vinay, thanks for the plan. I checked it part by part against the original sources (model cards, licence files, papers) and against what we have measured on our own pages. Short version: **your core idea is right and better than what we were doing, and we have switched to it.** Some details in the document did not hold up, and we found a few problems it does not cover. All of it is below.

## 1. What we are adopting from your plan

- **Rebuild Bodhan's architecture from its open parents, not its weights.** Bodhan's model card confirms the stack: PP-DocLayoutV3 for layout, then Qwen3.5-0.8B as the reader, with the Sarvam-30B tokenizer. PP-DocLayoutV3 is Apache-2.0; Qwen3.5-0.8B is Apache-2.0 with a real licence file in its repo.
- **Qwen3.5-0.8B is now our lead candidate.** It was not in our test before.
- **Choose the base by how well it learns, not by its out-of-the-box score.** We were ranking models zero-shot on whole pages, which was the wrong test.
- **Layout first, then crops in reading order, then the reader.** This replaces whole-page reading.
- **Add Indic tokens where the tokenizer is weak.**
- **Training order:** fine-tune first, then a small RL step whose rewards can be checked (CER, correct script, no repetition).
- **Rule-based checks on the output:** valid Unicode, the right script, digits and dates.
- **Aim at Sarvam's published weak spots:** Santali 53.9, Kashmiri 54.8, Odia 80.0, old scans 55.3.

## 2. What did not hold up when checked

1. **PP-OCRv6 has no Indian scripts** (only Chinese, English, Japanese and Latin-script languages), so it cannot be the cross-check engine. PP-OCRv5 covers only Devanagari, Tamil, Telugu and Urdu.
2. **"Sarvam-1-VL-4B-Instruct" is one person's LoRA on Qwen3-VL-4B,** not a Sarvam release. Sarvam-1 itself is under a non-commercial research licence.
3. **Datasets:** BSTD's images are CC BY-SA, not CC BY, and it has 126,292 words, not 106,478. Mozhi and IIIT-IndicSTR12 have no clean source rights (book sources not stated; images crawled from Google Images). IIIT-ILST is research-only. We cannot train on any of these without permission.
4. **Bodhan never published its training data or recipe,** only the architecture. We copy the architecture and work out the training ourselves.
5. **Sarvam Vision 2.1** publishes fine-tuning and RL stages. Continued pretraining is stated only for version 1.0.
6. **The Sarvam tokenizer** is 1.4 to 2.9 tokens per word, not 1.4 to 2.1. It is still the strongest we measured (section 4).
7. **Qianfan-OCR fails on lineage.** Its vision encoder came out of Baidu's Qianfan-VL pipeline, which uses research-only Qwen2.5-3B and Llama 3.1. We have dropped it, and DeepSeek-OCR-2 too: its decoder's origin is not documented.
8. **dots.ocr:** in my last report I listed it as a challenger. Its licence forbids document scanning, so it is out.
9. **Heavy parts we are deferring:** Mamba hybrids, diffusion restoration of old scans, large-scale continued pretraining, and a separate reading-order network. They do not fit our one 24 GB GPU, and PP-DocLayoutV3 already predicts reading order.

## 3. What we found that the plan does not cover

1. **The text inside most Indian-language PDFs is broken.** It was made with old legacy fonts. On the hackathon PDFs:
   - only Hindi, Bengali, English and Sanskrit have clean reference text;
   - Odia, Punjabi, Tamil, Malayalam, Urdu, Kashmiri and Sindhi have almost none.
   So "use the PDF text directly" would hand customers garbage. We built a checker that catches it, and it becomes the gate in front of that step. It also means the hackathon data cannot measure most scripts at all.
2. **Licence traps inside our own current stack,** found and being removed:
   - the M1 layout model (DocLayout-YOLO) depends on AGPL-3.0 code (Ultralytics), which does not work for a closed SaaS;
   - our old training files contain Surya outputs;
   - M2 still loads Bodhan, dots.ocr and two models from the Bodhan folder;
   - 14 of our own M1 weight files have no record of what data they were trained on, so we will retrain them on cleared data rather than ship them.
   A new automatic check now scans the product for this on every change.
3. **Training on another model's outputs is a trap too.** Under Bodhan's licence, a model trained on Bodhan's outputs counts as a Bodhan derivative. We keep all such outputs out of training.
4. **The hackathon dataset has no licence file anywhere,** so we do not train on it. A public score needs an exam we own: about 310 pages in each of 23 languages, about 7,100 pages.
5. **Every candidate base is Chinese-origin** (Alibaba, Baidu). If any client minds, we should know now. There are non-Chinese open options (IBM and Microsoft models), but they are weaker on Indian scripts.

## 4. What we have measured so far (our own 334 pages, 21 languages)

**Out of the box, untrained, on pages with clean reference text** (character error rate, lower is better):
- **English:** PaddleOCR-VL 0.09, Qwen3-VL-4B 0.08, Qwen3.5-0.8B 0.12;
- **Hindi:** 0.33, 0.31 and 0.39;
- **Bengali:** 0.85, 0.66 and 0.83.

All three are weak on Indian scripts before training, as expected. That is why the decision rests on the learning test.

**Tokenizers** (characters per token, and the share of each script's letters with their own token):
- **Qwen3.5-0.8B** is the best of the bases (Hindi 2.4), but it has **no tokens at all for Ol Chiki (Santali) or Meetei Mayek (Manipuri)**, and is weak on Odia and Punjabi.
- **The Sarvam-30B tokenizer** covers every script fully (2.7 to 3.9 characters per token).
- **Our plan:** learn our own Indic tokens from data we are allowed to use, and keep Sarvam's only as the benchmark, so we do not depend on a competitor's file.

## 5. Next steps

1. **Layout crops against whole pages,** for PaddleOCR-VL and Qwen3.5-0.8B (running now).
2. **A short, equal-budget fine-tune** of Qwen3.5-0.8B, PaddleOCR-VL and Qwen3-VL-4B on Odia, Punjabi, Tamil and Bengali, with Hindi as a check that nothing gets worse. We keep the base that learns best, by a rule written down before the run.
3. **Indic tokens for that base,** including Santali and Manipuri.
4. **Full fine-tune** on data we can sell with: our synthetic pages, IndicCorp v2, Sangraha, and IIIT handwriting with credit.
5. **The owned exam,** for one honest public number at the end.

## 6. What I need from you

1. **The hackathon dataset:** do you have its terms? Can we use it for testing, for training, or for publishing a score?
2. **Your 2 lakh pages:** can we use them commercially for training and testing? Which languages, and do they have typed text or only images?
3. **Clients:** does any client refuse models from Chinese companies?
4. **The GPU box:** the disk is 97% full. Can you free about 100 GB? We will also need the full GPU (LM Studio off) for a few hours at a time while fine-tuning.
5. **Labelling:** can your interns help type the text of about 7,000 pages we are allowed to use? That is what makes a public number possible.
