# MED-RX method v6 — above the current plan

Replaces W2 as written ("full page in, structured JSON out" from `qwen2.5vl:7b`).
Keeps W1's idea (separate print from ink) and makes it do the work the VLM was doing badly.
Does not replace a pharmacist. Says so with the numbers below.

## Why a bigger model on the full page loses

Three results from 2026, plus this package.

| Evidence | What it measured | Number | What it means here |
|---|---|---|---|
| Rosheta, arXiv 2612.11437, 7 Dec 2026. 2,000 handwritten scripts, pharmacist gold, 20 VLMs | Drug identification F1, and complete order (name + every field) | Pharmacists 94.3% F1, 87.4% complete order. Best model 35.3% F1 (Gemini-3.1-Pro) and 1.6% complete orders (Claude-Sonnet-5). No model got both | Zero-shot VLMs do not read hard handwriting. A larger full-page model is not the fix |
| Same paper, 30 scripts | Same prompt on the image vs on the gold text | Qwen3-VL 2B–8B: 13.5–17.8% F1 on the image, 96–98% when the ink is already text | The failure is reading ink, not filling JSON. Structuring a wrong string just launders it |
| RxScribe Bench, arXiv 2609.13280, Sep 2026. Indian OPD, 200 images, 4 frontier models, 3 cold runs | Medicine-only correctness, separate from clinical-note correctness | Best medicine-only 57.8% (GPT-5.6). No model wins every axis | Even frontier models on Indian outpatient slips are wrong on almost half the drug fields |
| Frozen-replay, arXiv 2611.18699, Nov 2026 | Same photos, pipeline swap only | Handwriting recall 0/45 → 20/45 after rotated line crops + a 2B VLM + per-line numeric grounding. Crops did the reading gain. Unsafe outputs 45 → 1 after a deterministic backstop | Crop the line. Ground the number. Refuse the rest |
| This zip, 5 Kirnahar slips | Pixel diff of "modified" vs original, and JSON vs ink | Body unchanged. Diagnoses are the unticked printed list. `100` and `TDS` appear where the ink has 10, 5, OD, or nothing | W2 already ran. This is what it produced |

OCR Arena, December 2026 (Gemini 3 Flash Elo 1786, Claude Opus 4.5 1778, open-weight dots.ocr 1535, Qwen3-VL-8B 1525) ranks general document transcription. It is not a prescription result. Do not cite it as a reason to trust a full-page read.

Ceiling, stated so nobody writes "100%" into a gate:

- Printed header (typed): classical OCR, target above 99% on this fixed form.
- Checkbox / lab tick: pixel rule on a registered template, target above 95% on this form.
- Drug **name** on a line two local readers agree on, and that hits the lexicon: that accepted subset can be pushed toward pharmacist precision.
- Complete order on the cursive lines: pharmacists themselves sit at 87.4% on Rosheta. Claiming 100% is a false gate.
- The number to drive to zero is **silent wrong drug**, not recall.

Abstain is a correct output. A line the system refuses is not a miss of the same kind as "Dichlor 10 TDS".

## What v6 changes

| Current (v5 / W1–W4) | v6 |
|---|---|
| Full page → one VLM → one JSON | Page never enters a VLM |
| "Template strip" claimed, pixels show three header strokes | Blue-ink mask first. Print is a second image. They are never recombined before a reader |
| `diagnosis[]` can be filled from the printed words | Illegal unless `tick_bbox` has ink above threshold |
| Dose, frequency, duration are free text the model may invent | Regex over that line's transcript, else null |
| One reader, `qwen2.5vl:7b` | Two readers, different families, on the line crop only. Disagree → ABSTAIN |
| Drug string emitted even if it is not a drug | Lexicon score or UNRESOLVED. No pretty name below the cutoff |
| Verifier checks files and hashes | Verifier is allowed to delete a drug line. A hash match is not a clinical pass |
| `image_sha256` of a PNG that is not in the zip | Hash the file the stage actually opened |
| Hosted model saw the whole slip | Hosted model is still owner-gated, and if used sees a line crop with the header already gone |

## Pipeline

Run in this order. A later stage may not repair an earlier one by guessing.

### 0. Bytes

Input is the original JPEG only. JPG-95 previews and inpainted PNGs are not inputs. Record SHA-256 of the file opened.

### 1. Split color

These five slips are blue ballpoint on black print. That is the signal.

- `blue_ink`: pixels with B dominant over R and G, after a small gray-world white balance.
- `black_print`: dark pixels that fail the blue test.
- Save both masks. If blue-ink pixel count is under a floor, stop and mark the page `NO_BLUE_INK` (pencil or black pen). Do not fall through to a full-page VLM.

### 2. Register the print

ORB or ECC against one blank Kirnahar master. The master is drawn once from a page with the handwriting covered, or from the print mask of a clean slip.

Output: a homography. Every later ROI (name, age, each diagnosis row, each lab row, the Rx column) is a rectangle on the master, projected into this page.

If registration confidence is low, stop. Do not guess ROIs.

### 3. Ticks, with no language model

For each diagnosis row and each lab row:

- Count blue pixels in the tick gutter (left of the label), not on the label text.
- A tick is a compact stroke. A strikethrough crosses the label itself. Store which.
- Emit `{field_id, state: tick|strike|empty, bbox, blue_pixel_count}`.
- `diagnosis[]` and `investigations[]` contain only rows in state `tick`.

This stage alone removes the worst error in the current JSON.

### 4. Header is typed

Crop the registered header. Run a classical OCR (Tesseract or Paddle) on the print image, not on a VLM. Fields: name, age, sex, address, alias, entry, date, department, tickets.

Identity policy stays the owner's. This stage does not need a generative model, so it does not need a hosted model.

### 5. Lines from the blue mask

Connected components on `blue_ink`, grouped into lines by vertical overlap, sorted top to bottom.

Drop the flourish: small, top of the Rx column, high circularity, no long baseline. It is on every page and is not a drug.

Each line becomes one PNG: ink only, white background, padded, upright. That PNG is the only image a VLM is allowed to see.

### 6. Two readers, transcript only

Reader A: `qwen3-vl:8b` (or the newest Qwen3-VL that fits in 24 GB at 4-bit). It replaces `qwen2.5vl:7b`. It is still not large enough to read a full page; it is large enough to read one line, which is the job.

Reader B: a different family that also fits. Prefer `glm-ocr` or `dots.ocr` if the local runtime loads it. Else Gemma 3 12B at 4-bit (~7–10 GB). Not a second Qwen. A second Qwen repeats the same error.

Prompt, both readers, temperature 0:

> Transcribe every glyph you can see. Do not expand abbreviations. Do not convert to a generic drug. Do not add a dose, a frequency, or a duration that is not written. If a word is unclear, copy the letters you are sure of and mark the rest `?`.

Normalize case and whitespace. If the edit distance between A and B is above the cutoff, status = `ABSTAIN`. Do not pick the prettier one.

On a 24 GB M4 Pro, 8B and 12B at 4-bit both fit if they are not loaded together at full context. Run them one after the other on the same crop list. Do not load a 32B/72B to reread the whole page. The frozen-replay result says the crop is the gain, not the parameter count.

### 7. Lexicon lock

Local list: INN salts plus Indian brand names you already trust (CDSCO / NLEM plus the brands this clinic actually writes: Pan-D, Pan AP, Atorva, Aspirin, Pred, Torsemide, Diclo, Gaba, Piles Guard, ORS, Sita+Met strengths 50/500).

Rapidfuzz against the agreed transcript.

- Score at or above cutoff: emit `drug_norm` and the score.
- Below cutoff: `drug_status = UNRESOLVED`. The raw transcript is kept. A brand name is not invented. "Allevin", "Ratiocin", "Dichlor", "Sip + Met" would die here.

### 8. Numbers only from the transcript

Allowed tokens, taken from the agreed string and nowhere else:

- strength: `\d+(\.\d+)?\s?(mg|ml|mcg|g|IU)` or a circled integer sitting on that line
- dose count: `1/2`, `1 tab`, `1 cap`, `1 amp`, `1 tsp`
- frequency: `OD`, `BD`, `TDS`, `TID`, `QID`, `HS`, `SOS`, `STAT`
- timing: `AF`, `BF`, `PC`, `BBF`, `BB`, `AD`, `ADN`
- duration: `x\s?\d+\s?(d|day|w|week)`, or a circled `2w` / `5d` on that line

If the token is not in the string, the field is null. The header note "4 week" is page-level, not a per-drug duration. A circled 20 on one line is not copied to the next line.

This is the backstop that cut unsafe outputs from 45 to 1 in the frozen-replay study. Use it.

### 9. Record

Schema `rx-2`. One object per line:

```
line_id, crop_sha256, bbox,
transcript_a, transcript_b, agree,
drug_raw, drug_norm, lexicon_score, drug_status,   # OK | UNRESOLVED | ABSTAIN
strength, dose, frequency, timing, duration,        # null if not in transcript
tick_evidence[]                                     # only from stage 3
```

Page object also has `source_sha256`, `registration_score`, `blue_pixel_count`, `reader_a`, `reader_b`.

No field without a pointer to a crop or a tick bbox.

### 10. Human queue

Only `ABSTAIN` and `UNRESOLVED` lines go to the designated reviewer. Agreed, lexicon-locked, number-grounded lines do not get a second model pass that can overwrite them.

Five pages are not a training set. Do not LoRA on them. After about 200 pharmacist-gold lines from this same hand, a Qwen3-VL LoRA on line crops is the only step that can move this clinic toward the pharmacist band. Until that gold exists, the system abstains.

## What to stop doing

- Full-page prompt that includes the printed diagnosis list. The model will tick them in text.
- Inpainting or LaMa before reading. It is not what separated these pages, and it destroys the blue-ink signal if it touches the body.
- One shared duration for every line.
- Calling the output MedGemma. The run that produced this JSON was `qwen2.5vl:7b`.
- Scoring WER against this JSON. It is not gold. Pseudo-gold stays quarantined.
- Sending the original, the header, or the full page to a hosted model. The incident is still open. A future hosted pass, if the owner allows it, is a line crop with no name, no entry number, no phone.

## Acceptance gates (the only GO)

A page is machine-accepted only when all of these hold:

1. Source hash recorded and matches the file opened.
2. Registration score above the floor.
3. Every item in `diagnosis[]` and `investigations[]` has a tick bbox.
4. Every drug line is either `OK` (readers agree, lexicon hit, every filled number found in the transcript) or explicitly `ABSTAIN` / `UNRESOLVED`.
5. Zero lines where a number exists in JSON and not in the transcript.
6. Signature flag matches the signature ROI, not a default of false.

A GO for release still needs the human gold the current protocol already requires. v6 does not waive that. v6 stops the machine from filing a wrong drug while that gold is missing.

## Order of work

1. Build stages 1–3 and 5 with no model. Re-run the five originals. The tick map alone should drop every unticked diagnosis. That is the regression test.
2. Swap the reader to line crops + two models + lexicon + number backstop. Diff against this review, not against the old JSON.
3. Queue only the abstains.
4. Do not fine-tune until the queue has pharmacist answers.
