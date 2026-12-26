# MED-RX-05 — Dual-Track Prescription OCR, Patient-Identifier Removal, and Independent Verification Protocol

**Version:** v5.0 — supersedes v4.0 for execution and review  
**Date:** 16 December 2026  
**Parent:** Medical Dataset Intelligence  
**Workstream:** Prescription Image Intelligence (`MED-RX-05`)  
**Pilot:** exactly five authorized prescription images (`RX-01` … `RX-05`)  
**Execution target:** existing local repository + Hack7 harness, using the established owner → L2 → L1 → L0 → worker hierarchy  
**Primary objective:** high-fidelity prescription OCR/HTR  
**Second objective:** natural, tightly localized removal of only owner-designated patient-identifying writing  
**Review objective:** one rigorous, evidence-based verdict across both tracks, with separate per-track acceptance gates.

---

## 0. READ FIRST — WHAT THIS TASK ACTUALLY IS

This is a continuation of an existing five-prescription-image task. It is not a new generic OCR project, not an audio project, and not an instruction to blindly install every new model.

There are **two distinct technical tasks**, both mandatory:

1. **Track A — OCR / HTR (prescription image → faithful text):** read the original prescription images and produce accurate, traceable text. The output must preserve what is actually written, especially medicine names, strengths, doses, units, frequency, route, duration, quantity, and instructions. Never complete illegible writing by guessing.
2. **Track B — Image de-identification (original image → natural full-page image):** make only the specifically instructed patient-identifying handwriting disappear from the image. The prescription page must remain complete and natural-looking. No cropping, cutting, black/white cover, sticker, blur-only concealment, or replacement with a fabricated page.

These tracks share source images and a final consistency check, but they must have separate methods, outputs, metrics, and verdicts. A strong OCR score does not prove good image removal. A visually clean image does not prove correct OCR.

### 0.1 User's exact image requirement

The wanted visual outcome is a complete prescription page in which the selected patient detail is no longer visible, while the page continues to look like the original paper/document. Only the unwanted handwritten information should disappear. The paper texture, lighting, shadows, ruling, layout, page edges, all other writing, and clinical material must remain intact.

**Hard failures:**

- Cropping, trimming, cutting away, or hiding any portion of the page to remove an identifier.
- Black rectangles, white paste/paint, opaque labels, stickers, or visible bars.
- Blur or pixelation used as the final concealment method.
- Replacing the page with a newly generated lookalike.
- Removing adjacent medicine/dose/instruction text.
- Inventing, rewriting, correcting, or reconstructing clinical text from an OCR guess.
- Calling the output "verified" because a model says it looks good without per-image tests.

### 0.2 Pixel-level truth — do not promise an impossible condition

The target ink pixels cannot remain unchanged while the ink is erased: those are the pixels being removed. The technically testable objective is:

- Outside the approved target mask, preserve decoded source pixels exactly where lossless output makes this possible.
- Reconstruct only the smallest justified target region, including a minimal pen-edge/anti-alias halo where needed to remove visible strokes.
- Preserve full-page dimensions, framing, orientation, colour appearance, paper grain, ruling, shadow, and local lighting.
- Do not allow mask spill into non-target text.
- Record exact pixel differences and mask coverage. Do not say "all pixels are unchanged" if the diff proves otherwise.

Use a lossless derivative (prefer PNG or TIFF) if exact outside-mask pixel equality is required. Re-encoding as JPEG can change pixels globally; if JPEG delivery is mandatory, quantify and document codec-induced changes separately. Never overwrite the original.

---

## 1. CURRENT EVIDENCE STATUS — DO NOT MISREPRESENT IT

The current chat-side file check found v3/v4 protocol artifacts, but did not find an authoritative pack of the five prescription originals, five latest OCR text outputs, five latest redacted image outputs, or the actual Claude/Kimi verdict documents. Some similarly named library images were unrelated gym screenshots and must not be repurposed as prescription inputs.

The owner says two new high-level reviews from **Claude** and **Kimi** have been brought. Their actual review text/files were not present in the accessible conversation or Library inventory at the time this v5 document was prepared. Therefore:

| Evidence item | Current status | Required handling |
|---|---|---|
| v4 execution protocol | `FOUND_AND_READ` | Preserve as historical version; v5 supersedes it. |
| Five authoritative original prescription images | `NOT_FOUND_IN_CHAT_WORKSPACE` | Local IDE must search the authoritative project/staging locations and verify the exact five by content and hashes. |
| Five current extracted TXT files | `NOT_FOUND_IN_CHAT_WORKSPACE` | Generate from the existing pipeline or run it against the real five originals. No placeholders. |
| Five latest edited/redacted outputs | `NOT_FOUND_IN_CHAT_WORKSPACE` | Find and verify existing outputs; otherwise create only after target masks and OCR baseline are established. |
| Claude review verdict | `NOT_AVAILABLE_TO_THIS_CHAT` | Local IDE must search the repo/inbox/import folders for the actual source file. Do not invent its findings. |
| Kimi review verdict | `NOT_AVAILABLE_TO_THIS_CHAT` | Same rule. |
| Sakana/Fugu and Qwen reviews | Mentioned in the owner history; exact source documents not supplied in the accessible evidence pack | Search locally, ingest only actual documents, preserve their versions and hashes. |
| LaMa installation/checkpoint | Owner indicates that LaMa work/assets exist; local state not verified here | Inspect repository, package environment, checkpoints and hashes. Do not report an install based on a folder name. |
| Hack7 execution in this session | `NOT_RUN_HERE` | Local IDE must report real harness invocation IDs and logs. |
| New processed images / new OCR text generated in this chat | `NOT_GENERATED` | Do not claim they exist. The local IDE must generate them from actual source images. |

These are workspace evidence labels, not claims that files do not exist on the owner's computer. If local IDE finds an asset, update the inventory and record the exact path, hash, version and pairing.

### 1.1 Review-ingestion rule for Claude and Kimi

Do not write "Claude recommended X" or "Kimi found Y" unless their actual verdict source has been read. When located:

1. Preserve the original review byte-for-byte and calculate SHA-256.
2. Record reviewer/model name, model/version if known, date, prompt, exact artifact version reviewed, and whether the reviewer saw originals, TXT files, edited images, code or logs.
3. Extract each concrete claim, not just the summary.
4. Tag each claim as `CONFIRMED`, `PARTLY_CONFIRMED`, `CONTRADICTED`, `GENERIC`, `ALREADY_IMPLEMENTED`, `UNTESTABLE`, or `OUT_OF_SCOPE`.
5. Map the claim to `RX-01` … `RX-05`, an image region, OCR token, file, run or test.
6. Reproduce the claim before changing the pipeline.
7. Record whether it is adopted, rejected, deferred or needs owner approval, with reasons.

The two reviews are expected inputs to the next iteration; they are not presumed to agree or to be correct. If local search cannot find either document, report `NOT_FOUND` and continue the independent baseline work.

---

## 2. MANDATORY ARCHITECTURE — TWO TRACKS, ONE EVIDENCE SYSTEM

```text
                      FIVE IMMUTABLE ORIGINAL PRESCRIPTIONS
                                      |
                     Intake / hash / quality / language audit
                                      |
                    Page layout + text-region + script analysis
                                      |
             +------------------------+-------------------------+
             |                                                  |
       TRACK A — OCR / HTR                                TRACK B — IMAGE REMOVAL
       PRIMARY TEXT DELIVERABLE                            FULL-PAGE VISUAL DELIVERABLE
             |                                                  |
   Printed + handwritten regions                     Exact target instruction
   Layout/read-order analysis                          Human-confirmed target mask
   Multi-engine OCR/HTR                                Background/structure classification
   Candidate reconciliation                            Restoration candidate benchmark
   Confidence + abstention                              Localized reconstruction
   Human-adjudicated reference                          Full-page / pixel integrity check
             |                                                  |
      Five de-identified TXT files                    Five redacted full-page images
             |                                                  |
             +------------------------+-------------------------+
                                      |
                        JOINT CONSISTENCY / RELEASE GATE
                                      |
         OCR fidelity + clinical token integrity + privacy + natural restoration
                                      |
                   PASS / CONDITIONAL / FAIL / HOLD per image
```

### 2.1 Shared intake contract

For each `RX-0N`, create an immutable source record:

- Original file path and neutral ID.
- Original SHA-256, file size, format, dimensions, colour mode/profile and orientation.
- EXIF/metadata inventory, including potential GPS/device identifiers.
- Source provenance and permission to process.
- Visible script/language(s), printed/handwritten/mixed status, image-quality observations.
- Per-image instruction specifying exactly which writing must be removed.
- Original page-edge coordinates and page geometry.
- Current OCR run ID, image-edit run ID and all artifact versions.

Never put patient names or the removed values into filenames, logs, reviewer labels, issue titles or public reports. Use only `RX-01` … `RX-05` and neutral region labels such as `target_region_A`.

### 2.2 Versioning and immutability

Preserve and separate:

- `source_original/` — never overwritten.
- `historical_outputs/` — previous candidate images and text, immutable.
- `ocr_runs/<run_id>/` — model outputs and derived views.
- `redaction_runs/<run_id>/` — masks and candidate restored images.
- `references_restricted/` — raw OCR candidates and human-verified references containing identifiers.
- `review_packages/` — de-identified review materials only, subject to the approved privacy gate.
- `final_candidate/` — latest candidate only after tests pass.

No cleanup/deletion until duplicate identity and provenance have been proven by hash and the owner-approved retention policy. Never delete originals or unrelated folders.

---

## 3. TRACK A — PRESCRIPTION OCR / HTR: REQUIRED PROCESS

The target is not plausible medical text. The target is a faithful transcription of what the image visibly contains, with uncertainty represented explicitly.

### 3.1 OCR input quality and reversible preprocessing

For each original:

1. Decode at native resolution. Keep an untouched source byte copy.
2. Record original width/height, orientation, format, colour profile, file size, SHA-256 and relevant metadata.
3. Assess blur, focus, glare, shadow, perspective, skew, compression, page curvature, bleed-through, low contrast and pen-stroke thickness.
4. Create separate OCR-only derived views: native RGB; grayscale; mild contrast-normalized; mild denoise; deskew; perspective-corrected; and targeted line/region crops where justified.
5. Preserve coordinate transforms so every line/word region maps back to the original image.
6. Never overwrite the source with a preprocessed version.
7. Do not aggressively binarize, denoise, sharpen, threshold or super-resolve by default. Such steps can erase thin pen strokes, decimal points, minus signs, fraction bars, units and punctuation.
8. Use native-resolution or tiled high-resolution OCR rather than a thumbnail-only pass. Do not claim upscaling has recovered information not present in the source.
9. Save preprocessing parameters and outputs with hashes, not just screenshots.

### 3.2 Determine document composition before selecting OCR

For each page and, where mixed, each region/line, identify:

- language(s) and script(s); do not assume English-only;
- printed, handwritten, or mixed writing;
- reading direction and line/column order;
- headings, patient/doctor fields, medicine lines, dosage directions, stamps, signatures and non-text graphic regions;
- cursive/block handwriting, abbreviations, overwriting, faint writing and illegible spans.

Use region-level or line-level routing when the page contains both printed fields and handwritten entries. A single whole-page handwritten-vs-digital classifier can be a baseline, but must not force mixed regions through the wrong recognizer.

### 3.3 Candidate recognition stack — test each, do not blindly install

The local IDE must first identify the exact current installed stack and reuse a valid current baseline. Then benchmark only candidates that support the detected language/script and local hardware.

**Candidate set and intended role:**

| Candidate | Use in this project | Important limit |
|---|---|---|
| PaddleOCR 3.8.0 / PaddleOCR-VL-1.8 / PP-DocLayoutV4 | Current document parsing, page layout, reading order, printed text, structured region detection; use as a strong printed/layout candidate. | Its very high general document benchmark scores are not proof of handwritten prescription accuracy. Benchmark handwriting separately. |
| PP-OCRv6 | Strong compact printed-text detector/recognizer baseline; useful for printed fields and mixed pages. | Not a substitute for a handwriting-specific HTR model. Verify language support and model version. |
| TrOCR or a script-matched HTR recognizer | Line-level handwritten recognition candidate where script and handwriting match the model's capabilities. | Fine-tuning and pretraining data domain mismatch can be substantial; exact critical tokens still need human validation. |
| Tesseract 5.x | Transparent baseline; include in benchmark and route only where it measurably helps. | Do not assume it is best for difficult cursive prescription handwriting. |
| Independent local/private VLM (e.g. Qwen-family vision model if available and authorized) | Second opinion for disagreement localisation, alternate candidate transcription and error discovery. | Not ground truth. It can confidently hallucinate medication names and quantities. |
| Existing installed medical OCR/HTR models | Reuse if actual checkpoint, code, language coverage and run history can be proven. | A model folder or dependency is not proof of a successful run. |

**Current release note:** PaddleOCR's official release page identifies v3.8.0 and PaddleOCR-VL-1.8 as released on 3 December 2026; the project reports 97.44% on OmniDocBench v1.6 and 91.02% on MDPBench and PP-DocLayoutV4 layout/order functions. These are general document benchmarks, not evidence of accuracy on this five-page handwritten prescription set. Use it to evaluate layout and printed regions, then compare handwriting models separately. See the official PaddleOCR release and documentation in Section 14.

### 3.4 Literature-backed routing hypothesis — reproduce and challenge

A 2026 Frontiers in Medicine study proposed a lightweight handwritten/digital classifier, routing digital content to PaddleOCR and handwritten content to Tesseract, with an LLM output used as an independent comparator. This is a useful baseline design, not an answer to copy blindly.

The paper's own limitations matter:

- The overall 508-image corpus included 175 handwritten images and 333 digital images; the digital side included pharmaceutical product labels/packaging as well as prescriptions, so it is not a prescription-only evaluation.
- Its classifier's original single split gave 99.0%, but 5-fold stratified cross-validation gave 93.1% ± 3.0%; the single-split result was optimistic.
- The reported whole-set OCR figures were CER 4.1% / WER 7.6%, with Tesseract CER 5.0% on their handwritten subset and PaddleOCR CER 3.2% on their digital subset. These figures must not be treated as expected results for our five images or as proof that Tesseract is optimal for our handwriting.
- The paper notes PaddleOCR's English-only configuration despite Arabic-script content and leaves bilingual re-evaluation open.

Therefore test routing, but use region-level recognition and an independent adjudication stage where needed. Do not promote GhostNetV2/Tesseract/PaddleOCR solely because the article reports these aggregate results.

### 3.5 Candidate reconciliation without hallucination

For each detected line/region:

1. Run the primary recognizer.
2. Run at least one independent recognizer on uncertain or critical regions; use a full second pass where computationally practical.
3. Compare candidates at character, word and field level.
4. Flag disagreement, low confidence, language mismatch, and critical-token anomalies.
5. Return an uncertainty marker for unreadable parts, for example `[ILLEGIBLE: line 4, token 2]` or `[UNCERTAIN: 0.5?]`; do not fill from context.
6. Keep original OCR outputs unchanged in the restricted run record; any human correction belongs in a separate adjudicated reference.
7. A medicine lexicon/formulary may flag possible spelling variants for human review only. It must never automatically replace the written string with the most common drug name.
8. Do not use a language model to "correct" a dosage, extend abbreviations, infer a common regimen, or select the most likely medicine from a prompt.

### 3.6 What must be transcribed and separately checked

Retain the page's visible non-target text and structure, including as applicable:

- medicine name/brand/generic spelling exactly as written;
- dosage form and strength/concentration;
- dose amount and units;
- decimal points, fractions, signs, ranges and numeric values;
- route of administration;
- frequency and timing;
- duration, start/end dates and quantity;
- instructions, warnings and conditionals;
- line ordering and the relationship between each medicine and its directions;
- abbreviations and punctuation as written.

The transcription must not silently normalise `0.5` to `5`, `mg` to `mcg`, `OD` to `BD`, a handwritten `1` to `7`, or one medicine to a similar-looking alternative. These are examples of critical confusions, not a list of allowed corrections.

### 3.7 Human reference and evaluation protocol

Create a human-adjudicated reference before making a claim about accuracy:

- Two independent annotators transcribe the five originals without seeing the model's proposed final text where feasible.
- A qualified adjudicator resolves disagreements; unresolved spans remain ambiguous/illegible.
- Preserve line breaks, original spelling, abbreviation, punctuation, numeric notation and language/script.
- Maintain a restricted raw/reference version if it includes patient identifiers. The reviewer-facing TXT files must not expose target identifiers.

Measure at least:

| Metric | What it reveals | Rule |
|---|---|---|
| CER | Character-level mismatch | Report per image and aggregate; define any normalisation. |
| WER | Word-level mismatch | Report per image and aggregate; do not let a low aggregate hide one failed note. |
| Line completeness / omission rate | Missing lines or fragments | Audit each visible text block. |
| Reading-order accuracy | Wrong sequence or associations | Preserve medicine/directions relationship. |
| Critical-field exact match | Medicine, strength, dose, unit, route, frequency, duration, quantity | Report each critical field separately. |
| Critical-token error count | Dangerous misread numerical/medicine tokens | Zero unresolved silent substitutions allowed. |
| Unsupported insertion count | Hallucinated text | Every inserted token must map to visible evidence. |
| Uncertainty calibration / abstention | Does the system know when it cannot read? | Prefer explicit uncertainty over confident guessing. |

Do not claim a meaningful percentage accuracy from only five pages without a reference and a clearly defined scoring method. Even a perfect five-page pilot does not prove 100% performance on future prescriptions.

### 3.8 Five TXT output contract

Generate exactly these five non-empty files from the latest selected OCR candidate:

- `RX-01.txt`
- `RX-02.txt`
- `RX-03.txt`
- `RX-04.txt`
- `RX-05.txt`

Requirements:

- Each TXT maps to exactly one original image via the manifest.
- Preserve order, line relationships, wording, punctuation and visible abbreviations.
- Replace only the explicitly instructed patient identifier(s) with `[REDACTED_PATIENT_IDENTIFIER]` in the reviewer-facing/delivery TXT.
- Do not include the actual removed identifier in comments, metadata, filenames, debug output or review notes.
- Mark uncertain/illegible text, do not guess.
- Do not make an empty placeholder or copy another image's text to achieve a count of five.
- Save the raw engine output and human reference separately under restricted access if needed for metrics and audit.
- Record OCR model name/version, weights hash, preprocessing, run ID, timestamp, script commit, and file hash in the manifest.

### 3.9 Training/fine-tuning gate

Do not train a new model on these five images alone. Five images are a pilot/evaluation sample, not a valid general training set.

Training may be proposed only if:

- the error analysis shows a repeated, learnable recognition failure;
- an adequately sized, authorized, language/script-matched corpus is available;
- dataset rights explicitly permit the intended training and commercial use if commercialization is intended;
- train/validation/test splits are separated by writer/clinician/source where possible to avoid leakage;
- no image or text from the five final evaluation pages leaks into training or validation;
- a frozen baseline and pre-registered evaluation protocol exist;
- the fine-tuned model beats the frozen baseline on a genuinely held-out set and does not worsen critical-token exact match or hallucination rate.

Research candidates:

- **BHCP-DOC:** 893 real-world English/Urdu handwritten clinical prescriptions, 11,008 annotated lines, with stratified train/validation/test partitions. The dataset page says academic research only; non-commercial conditions and written authorization are required for commercial use. Do not use it for commercial training unless the owners grant written permission and all terms are satisfied.
- **RxHandBD:** 5,578 cropped handwritten prescription word images, including pharmaceutical vocabulary; Mendeley version 3 states CC BY 4.0. It is word-crop data, not a five-page full-document corpus. Verify the exact data version, attribution, any additional dataset terms, script/domain fit and rights before integration.
- **Image-to-Text Bilingual Dataset from Medical Prescriptions:** candidate only; inspect annotation, image quality, redaction method, split leakage, consent/ethics and licence before use. Do not assume its blacked-out sample identifiers satisfy the natural-removal target.

Never mix academic-only data into a commercial training run without written permission. Keep dataset provenance and licence decisions in `DATASET_RIGHTS_REGISTER.md`.

---

## 4. TRACK B — NATURAL PATIENT-IDENTIFIER REMOVAL: REQUIRED PROCESS

This track modifies only the approved identifier region in the page image. Its objective is not simply "hide the name"; it is a faithful document restoration with a strict edit boundary.

### 4.1 Establish exactly what should disappear

For each `RX-0N`:

1. Read the owner-supplied per-image instruction.
2. Identify the exact handwritten target region(s) on the original.
3. Create a target mask in original pixel coordinates.
4. Have a human reviewer confirm that the mask contains the entire target ink and only the required minimal edge/anti-alias halo.
5. Check for overlap with medicine names, doses, units, directions, diagnosis, dates or other clinically relevant content.
6. If there is any overlap or ambiguity, mark `HUMAN_REVIEW_REQUIRED`; do not automatically erase.

OCR/NER may suggest a likely patient-name location, but must never be the sole authority for deletion. The owner instruction and human mask confirmation control the edit.

### 4.2 Classify the background before selecting restoration

Inspect the target region and neighbouring page area. Classify it as:

- **B0 — flat/uniform paper:** plain background with little texture or gradient.
- **B1 — ruled/structured paper:** printed lines, boxes, grid, table borders, form rules or other geometry crosses the target.
- **B2 — textured paper:** visible paper grain, fibres, stains, mottling, compression or uneven lighting.
- **B3 — complex/overlap:** target crosses stamps, signatures, printed lines, clinical writing, or layered marks.

Select restoration according to the background class; do not run one whole-image inpainting model indiscriminately.

### 4.3 Recommended restoration hierarchy

The exact winner must be established on the five actual regions using identical masks and the same source pixels. The default strategy is **smallest mask + document-structure-aware deterministic reconstruction first; learned generative restoration only as a controlled candidate for harder cases**.

| Candidate | When to test | Strength | Risk / limit |
|---|---|---|---|
| Local background estimation and deterministic reconstruction | B0 flat paper; mild illumination gradient | Predictable, controllable, local; can keep all pixels outside the mask unchanged. | Can leave a tone seam if lighting varies or the paper has texture. |
| Rule/line continuation + local patch/exemplar synthesis | B1 ruled forms; repeated nearby paper/line pattern | Preserve rule continuity and local page structure; donor patches can maintain natural grain. | Donor area must be genuinely equivalent; avoid copying text, stains or unrelated marks. |
| PatchMatch/exemplar-based fill | B2 paper grain or repeated texture | Uses real source texture rather than inventing clinical strokes. | Repeated texture or seams if the exemplar is poor; inspect carefully. |
| OpenCV Telea / Navier–Stokes inpainting | Very small narrow strokes on simple smooth background; baseline comparison | Deterministic classical baselines using neighbouring pixels. | Can smear edges or fail on larger/structured regions; not a universal handwriting eraser. |
| Existing LaMa checkpoint | Benchmark candidate for larger or irregular masks / complex background | General large-mask inpainting baseline; can synthesize plausible background. | General image inpainting, not prescription-specific; may alter ruling, grain or adjacent handwriting. Must verify local checkpoint and output carefully. |
| DocWaveDiff | Strong document-specific benchmark candidate for degraded document regions and handwriting removal | Paper describes a predict-and-refine diffusion model with wavelet U-Nets and reports document restoration tests including handwriting removal. | Repository currently reports licence as “coming soon”; do not use for commercial delivery until rights are clarified. Validate outputs for fabricated strokes and clinical damage. |
| DiffEraser | Research candidate for harder document text-erasure regions | 2026 latent-diffusion text-erasure research explicitly targets both scene and document images. | Research result, not verified on our prescriptions; document texture is a known challenge for scene-trained erasers. Generative output can invent detail. Test only inside approved masks. |

**Selection rules:**

- Do not assume LaMa is the answer simply because the project has a LaMa folder or prior LaMa examples.
- Verify model weights, architecture/config, code commit, dependencies, licence, GPU/runtime and hash.
- Compare at least one deterministic/local baseline against LaMa and at least one document-specific candidate if its code, weights, licence and runtime are available.
- Run each candidate with exactly the same source image, target mask, output geometry and evaluation conditions.
- If a candidate cannot run, record exact blocker and continue with available safe candidates.
- Do not adopt DocWaveDiff if the licence remains unclear for the intended use. Research quality is not a licence grant.
- Do not allow any model to modify clinical strokes outside the explicit target mask.

### 4.4 Mask quality is a major determinant of quality

The restoration model cannot rescue a poor target mask. For each target:

- draw/segment only the selected handwritten strokes;
- include a small, justified halo for anti-aliased edges, pen feathering and shadows that would otherwise leave visible remnants;
- avoid large rectangular masks around an entire field;
- avoid including nearby printed text, rules, signatures or clinical content unless expressly approved;
- store mask coordinates, raster mask, reviewer and approval status;
- calculate mask area as a fraction of the full page and flag unexpectedly large masks;
- inspect a zoomed overlay against the original before inpainting;
- if the target partly overlaps a clinical line, stop and ask for human adjudication rather than extending the mask.

### 4.5 Localized restoration implementation

For each approved region:

1. Preserve the source image and make a working copy.
2. Generate candidate restorations using the selected method(s) only inside the mask.
3. Preserve the original decoded pixels outside the approved mask. After restoration, explicitly composite the restored pixels into the original at mask coordinates rather than accepting a model's full-page regenerated output.
4. If the method needs context, feed a crop/patch as internal model context but map results back into the original coordinate frame; do not crop the delivered page.
5. Keep full-page width, height, orientation, colour profile and framing.
6. Save a lossless output derivative for pixel-diff tests.
7. Do not add new writing, numbers, medicine-like marks, stamps, logos, lines or page features.
8. Keep raw target mask and restoration logs in the restricted internal record, not in the client-facing package.

### 4.6 Image quality and privacy tests

Run all of the following per image:

- Complete page and all four edges remain.
- Dimensions/aspect ratio unchanged.
- No crop, trim, framing loss, warp or unexplained geometric shift.
- No target letters or strokes remain legible or recoverable in the delivered flattened raster.
- No black/white patch, sticker, blur-only concealment, sharp-edged fill, halo, smearing, repeated texture or colour seam is visible.
- Nearby paper texture, lighting, shadow and ruling continue naturally.
- No non-target text, medicine, dose, unit, instruction, symbol, signature or stamp is changed unless separately authorized.
- All decoded pixels outside the approved mask are bit-identical where lossless output permits; provide exact count and percentage of changed pixels, plus a diff image and bounding box.
- All hidden layers/annotations/embedded source previews are removed from the final flattened image; no original target is recoverable from an editable overlay layer.
- Review EXIF/metadata for unnecessary patient/device/location identifiers and clean only as per the approved policy; retain original metadata in restricted evidence if required.
- Open the final file independently and inspect it at native resolution and normal viewing scale.

A quality score or similarity metric cannot substitute for inspection. A model can produce a plausible-looking patch that changes a medicine stroke. Clinical preservation and target removal are hard gates.

---

## 5. JOINT VERIFICATION — HOW THE TWO TRACKS MUST AGREE

The OCR and image-removal outputs must be compared, but one must not rewrite the other.

### 5.1 Correct ordering

1. Run OCR/HTR on the immutable original images.
2. Preserve each engine's raw output in restricted storage.
3. Create human-adjudicated reference text and uncertainty labels.
4. Produce the five de-identified `RX-0N.txt` reviewer/delivery files.
5. Establish exact approved image-removal masks.
6. Generate redacted image candidates from the originals.
7. Run OCR/HTR again on each redacted image as a **post-edit integrity check**.
8. Compare retained OCR content from the redacted images with the pre-edit human-verified reference, excluding only the approved patient-identifier spans.
9. Any newly missing/different clinical token blocks release until human adjudication.

### 5.2 What should match

- All retained clinical text on the original and redacted image should match the human-adjudicated reference.
- Only the specific target identifier span(s) may be absent in the redacted image and de-identified transcript.
- The target removal must not cause a new OCR error in nearby content.
- The text files and redacted images must represent the same image version and run manifest.

### 5.3 Hard stop conditions

- Unclear target identity or ambiguous target boundary.
- Target overlaps clinical content.
- OCR proposes an unverified medicine/dose correction.
- Restoration alters any non-target clinical content.
- Patient identifier remains visible or can be recovered from a layer/embedded asset.
- Full-page framing is not preserved.
- Output/text pair cannot be tied to its source hash.

A hard stop means `HOLD`/`HUMAN_REVIEW_REQUIRED`, not automatic pass.

---

## 6. INDEPENDENT REVIEW PACKAGE — ONE MASTER VERDICT, TWO SEPARATE AUDITS

The independent reviewer is to understand the actual project pipeline and examine both the OCR extraction and the image-removal quality. The reviewer must not start from generic assumptions or review unrelated audio/JSON projects.

### 6.1 Review package contents after local execution

The combined review package must contain:

1. Exactly five original prescription images.
2. Exactly five matching latest de-identified TXT files (`RX-01.txt` … `RX-05.txt`).
3. Exactly five latest full-page redacted image outputs (`RX-01_redacted.png` … `RX-05_redacted.png`) once those outputs exist.
4. The exact five per-image redaction instructions, without copying patient values into the manifest.
5. This v5 protocol.
6. One compact manifest with all source/output/TXT hashes, image-to-text pairings, model versions, run IDs, timestamps and run stage.
7. A short evidence summary identifying the actual code/config/model/checkpoint and tests that ran. Do not include credentials or unneeded raw PHI.
8. The actual prior Claude, Kimi, Sakana/Fugu and Qwen review artifacts or an evidence register linking to them, if found and approved for this review.

If the redacted images do not yet exist, package the OCR items now and mark the image-removal verdict `NOT_REVIEWABLE_YET`. Do not pretend to verify an image restoration from a plan or model description.

### 6.2 Two staged evaluations within the combined review

**Stage A — OCR quality:** originals + five TXT files + protocol + manifest. The reviewer assesses extraction correctness, completeness, critical medical tokens, layout/reading order, omissions, hallucinations and uncertainty.

**Stage B — image removal and joint integrity:** originals + five redacted images + same five TXT files + target instructions + protocol + manifest. The reviewer checks that the target disappears naturally, the full page remains, background/pixels are preserved outside the authorized mask, and no clinical text is damaged.

The final report must provide one combined conclusion but two independent per-track results. If the image outputs are absent, Stage A may proceed; Stage B stays `NOT_REVIEWABLE_YET`.

### 6.3 Reviewer instructions — strict scope

Act as an independent senior technical review group covering prescription HTR/OCR, document image restoration, privacy engineering and clinical-document quality assurance. This is an existing five-image pilot; do not design a generic OCR stack from zero. Inspect what is supplied. Do not assume local files, code, logs, LaMa checkpoints, training runs, previous reviews, installed models or claimed outputs exist unless included as evidence.

For each statement, distinguish:

- `OBSERVED` — directly visible in the supplied image/text.
- `MEASURED` — reproducible test result with files/method/metric.
- `IMPLEMENTED` — source code/config and a verifiable run exist.
- `VERIFIED` — independent check passed against explicit criteria.
- `INFERRED` — plausible but not established.
- `UNKNOWN` — supplied evidence is insufficient.

Do not reproduce patient identifiers in the report. Refer to neutral region coordinates/labels only.

---

## 7. REQUIRED REVIEW VERDICT — EXACT OUTPUT STRUCTURE

The reviewer must return the following sections. A brief overall opinion without these tables is incomplete.

### 7.1 Executive verdict

State separately:

- OCR/HTR verdict: `PASS`, `CONDITIONAL`, `FAIL`, or `NOT_REVIEWABLE`.
- Image-removal verdict: `PASS`, `CONDITIONAL`, `FAIL`, or `NOT_REVIEWABLE`.
- Combined five-image verdict: `PASS`, `CONDITIONAL`, `FAIL`, or `HOLD`.
- Exact sample scope: which RX IDs were inspected and which artefacts were missing.
- Top three observed strengths and top three defects.
- Whether the evidence supports the claimed implementation and current pipeline stage.

### 7.2 Per-image OCR table

One row for each `RX-01` … `RX-05`:

| Field | Required result |
|---|---|
| Image/TXT pairing | Confirm exact pair and hashes. |
| Text coverage | All visible lines/regions captured? |
| Printed text | Correct / missing / misread / not applicable. |
| Handwritten text | Correct / ambiguous / illegible / missing. |
| Medicine names | Exact observed text or neutral error location; do not guess. |
| Strength/concentration | Exact match, mismatch or uncertainty. |
| Dose/numeric values | Exact match, mismatch or uncertainty. |
| Units/route/frequency/duration | Exact match or per-field error. |
| Reading order and association | Correct or describe the exact break. |
| Hallucinations/normalisations | List unsupported insertions or transformations. |
| Identifier masking in TXT | Placeholder correctly used; no patient value leaked. |
| Per-image OCR verdict | PASS / CONDITIONAL / FAIL / NOT_REVIEWABLE. |

### 7.3 OCR error register

Every error or uncertainty must include:

- RX ID;
- line/region coordinate or neutral location;
- category (`OMISSION`, `SUBSTITUTION`, `INSERTION`, `READING_ORDER`, `LAYOUT`, `CRITICAL_TOKEN`, `UNCERTAINTY`, `IDENTIFIER_LEAK`);
- what the TXT says (identifier-safe excerpt);
- what the original pixels support;
- confidence and rationale;
- exact pipeline component likely responsible (only if evidence permits);
- smallest correction and retest required.

### 7.4 Per-image image-removal table

One row for each `RX-01` … `RX-05`:

| Field | Required result |
|---|---|
| Original/redacted pairing | Confirm exact pair and hashes. |
| Target instruction | Confirm scope without reproducing the value. |
| Target mask quality | Too tight / appropriate / too broad / unknown. |
| Target disappearance | Complete / partial / still visible / not reviewable. |
| Full page preserved | PASS / FAIL. |
| Non-target pixels | Exact equality outside mask? Provide measured ratio/count. |
| Background naturalness | Tone, grain, ruling, lighting and shadow continuity. |
| Artifacts | Halo, seam, blur, smearing, repeated texture, visible patch. |
| Clinical text preservation | PASS / FAIL / HUMAN REVIEW REQUIRED. |
| Metadata/layers | Flattened and no hidden original exposed? |
| Per-image image verdict | PASS / CONDITIONAL / FAIL / NOT_REVIEWABLE. |

### 7.5 Restoration method comparison

The reviewer must compare only methods actually run on the same sample and mask. For each method report:

- method/model/version/checkpoint hash;
- exact target mask ID and mask size;
- same source image and crop/context rules;
- runtime/hardware;
- changed pixels inside and outside mask;
- adjacent-text damage;
- texture/rule continuity;
- target residual visibility;
- human inspection verdict;
- license/usage status;
- adopt/reject/hold decision and evidence.

At minimum, discuss whether the chosen per-image method was appropriate versus a deterministic local baseline, existing LaMa, and a document-specific method where runnable and licensed. Do not equate a smooth-looking generative patch with correctness.

### 7.6 Research and improvement plan

For each recommendation state:

1. the observed flaw or measured limit;
2. exact RX image/region or pipeline stage it relates to;
3. current approach and why it failed;
4. candidate method/model/paper/tool and source URL;
5. what it changes in the pipeline;
6. privacy/license/compute/integration risks;
7. a reproducible A/B test;
8. expected metric/acceptance threshold;
9. measured outcome and adopt/reject decision.

Do not answer with generic advice like "use OCR", "use LaMa", "use a VLM", "train a model", or "use an LLM" without tying it to evidence.

### 7.7 Implementation reality and stage map

Classify each pipeline component as:

- `VERIFIED_IMPLEMENTED`
- `IMPLEMENTED_NOT_VERIFIED`
- `DESIGNED_ONLY`
- `BLOCKED`
- `NOT_FOUND`
- `NOT_APPLICABLE`

Identify what was already present in the old baseline, what changed in the latest run, what improved, what regressed, and what is still only a proposal. If the code/logs are not supplied, say the method is not established.

### 7.8 Final prioritized action register

Use P0/P1/P2:

- **P0:** privacy leakage, missing/incorrect critical medicine/dose/unit, page crop, clinical-content damage, unpaired artefacts, falsified evidence.
- **P1:** OCR omissions/substitutions, poor reading order, target remnants, restoration seams, mask spill, weak confidence handling.
- **P2:** speed, deployment size, maintainability, broader model benchmarking, future training readiness.

Each action must identify owner/role, dependency, exact file/region, expected output artifact, test and exit criterion.

---

## 8. METRICS, HARD FAILURES, AND RELEASE GATES

### 8.1 OCR gate

A per-image OCR result cannot PASS if:

- medicine or dosage-related content is missing or silently guessed;
- a critical numerical value or unit is wrong/uncertain but reported as certain;
- visible text has unsupported insertions;
- a line is silently omitted;
- patient identifier leaks into reviewer-facing TXT;
- the text file is not paired with its exact source image.

Uncertain clinical writing must be explicitly flagged and held for qualified human review. No aggregate score overrides a critical-token failure.

### 8.2 Image-removal gate

A per-image output cannot PASS if:

- any part of the page is cropped, cut, trimmed, hidden or geometrically lost;
- instructed target writing remains visible or recoverable;
- black/white paste, bar, sticker, obvious cover, blur-only or fake page replacement is present;
- non-target clinical content is altered, missing or fabricated;
- pixel changes outside approved mask are unexplained or material;
- hidden layers, metadata or embedded assets expose the removed data;
- source/output pairing or target instruction cannot be established.

### 8.3 Combined gate

All five images must separately pass both tracks or have an explicit human-adjudication disposition. A high aggregate score cannot conceal one failed sample. The operational target is **zero known residual instructed identifiers and zero known unintended loss or alteration of clinical content across these five reviewed samples**. This does not prove 100% accuracy for future prescriptions.

---

## 9. HACK7 / LOCAL IDE EXECUTION PLAN

This is an execution order, not another theoretical proposal. Use the existing hierarchy and real runtime records. If Hack7 is not available, report the actual blocker; do not fake workers or claim a task ran.

### Phase 0 — Establish control and recover the exact task

- Confirm repository root, current branch/commit, working-tree status and existing project layout.
- Confirm active Hack7 roles from live registry: L2, Medical L1, Medical L0 and available workers.
- Read governing local execution/harness rules that are actually present.
- Search exact source, output, OCR TXT, masks, prompts, model checkpoints, previous review verdicts, run logs and prior versions.
- Locate Claude and Kimi reviews; also search Sakana/Fugu and Qwen reviews.
- Record a file inventory with hashes and state labels. Do not substitute unrelated medical audio or images.

**Gate 0:** exact five original IDs + per-image instructions + baseline artefact status proven. If the originals are absent, stop image/OCR generation and return exact searched paths and missing items. Continue source/research planning only.

### Phase 1 — Freeze baseline and reconstruct old work

- Freeze original images, old code/config, current OCR text, historical redacted images and masks.
- Identify which files were actually produced by which run.
- Read previous Claude/Kimi/Sakana-Fugu/Qwen verdicts if present and register findings.
- Identify earlier crop/page-loss mistakes or white/black fill/blur artefacts from actual candidate images.
- Establish current model inventory and LaMa checkpoint hashes.

**Gate 1:** reproducible baseline record; no historical files overwritten.

### Phase 2 — OCR baseline and five TXT outputs (first delivery)

- Run currently valid OCR/HTR baseline on the five authoritative originals if no current run is proven.
- Run candidate engines on the same images/regions where the environment permits.
- Create a two-annotator human reference and adjudicate disagreements.
- Produce exactly five de-identified reviewer TXT files.
- Check every TXT against its matching original and inspect critical medical tokens.
- Create `01_OCR_REVIEW_NOW/` containing five originals + five TXT files + manifest + this protocol. Make a ZIP only after verifying exact contents.

**Gate 2:** five non-empty TXT files exist, pair correctly, contain no identifier leaks and have OCR baseline metrics. Send Stage A for review only through the approved privacy route.

### Phase 3 — OCR research/optimization in parallel

Parallel bounded packages, each tied to a measurable outcome:

- **Worker A — OCR/layout:** compare existing stack with PaddleOCR-VL/PP-DocLayout and printed-region candidates; report layout and printed accuracy.
- **Worker B — handwritten HTR:** compare existing HTR/Tesseract/TrOCR or suitable language-specific recognizers on the actual handwritten lines; report line-level and critical-token results.
- **Worker C — evaluation and clinical safeguards:** prepare annotation protocol, critical-token scoring, disagreement/abstention tests and reference quality checks.
- **Worker D — literature/data rights:** verify relevant papers, model code/weights/licences, and training dataset rights. No dataset download or training without approval.

L0 integrates worker returns. L1 verifies measurements. No worker can self-certify its own model as ground truth.

**Gate 3:** select a candidate stack based on measured improvement, not model prestige or benchmark marketing.

### Phase 4 — Redaction masks and image-restoration benchmark

- Confirm exact owner instruction for every target.
- Create tight masks in original coordinates and obtain human approval.
- Classify target backgrounds B0–B3.
- Benchmark deterministic local/patch restoration, OpenCV small-stroke baselines, existing LaMa, and DocWaveDiff/DiffEraser only if runnable and licensing permits.
- Use identical image/mask/geometry for all comparisons.
- Select per-image method based on evidence.
- Composite restored target regions back onto the original; preserve all outside-mask pixels.

**Gate 4:** all five target masks approved; any ambiguous overlap is explicitly held. No final image is created from an unapproved target.

### Phase 5 — Generate five redacted images and post-edit validation

- Generate five lossless full-page images, one per original.
- Preserve geometry and framing; no crop, trim, mask bars or page replacement.
- Measure exact pixel difference outside mask.
- Rerun OCR over redacted images and compare retained clinical content with the original adjudicated reference.
- Inspect all five pages at full resolution and normal viewing size.

**Gate 5:** five images pass image-removal and joint consistency checks or are marked conditional/fail with correction tickets.

### Phase 6 — Combined review using all actual verdicts

- Incorporate Claude and Kimi verdicts if recovered; if not, mark unavailable and leave attribution blank.
- Incorporate Sakana/Fugu/Qwen verdicts if recovered.
- Ask independent reviewers to judge both OCR and image removal with the exact combined Stage A/Stage B evidence package.
- Reproduce every new technical claim before implementing it.
- Adopt only changes that improve measured quality without violating privacy or clinical integrity.
- Re-run affected tests after every adopted change.

**Gate 6:** per-image OCR verdicts + per-image removal verdicts + reviewer synthesis and adopted/rejected-change register.

### Phase 7 — Final handoff and clean packaging

Produce the files listed in Section 10. Verify the ZIP contents by listing and hashing them. Keep raw originals and sensitive artifacts in protected internal storage. Do not send externally without owner approval.

---

## 10. REQUIRED OUTPUTS AND CANONICAL STRUCTURE

Use the existing repository's naming conventions if they are already established; otherwise create a dedicated run directory under the existing `MED-RX-05` workstream. Do not create or mutate a separate unrelated project.

```text
MED-RX-05/
  source_original/
    RX-01.<original-ext> ... RX-05.<original-ext>
  historical_outputs/
  runs/<run_id>/
    00_INVENTORY_AND_BASELINE.md
    01_OCR/
      RX-01.txt ... RX-05.txt
      raw_engine_outputs_restricted/
      human_reference_restricted/
      OCR_METRICS.csv
      OCR_ERROR_REGISTER.csv
      OCR_RUN_MANIFEST.json
    02_IMAGE_REMOVAL/
      RX-01_redacted.png ... RX-05_redacted.png
      masks/
      restoration_candidates_restricted/
      IMAGE_QA.csv
      IMAGE_RUN_MANIFEST.json
    03_JOINT_VERIFICATION/
      JOINT_CONTENT_CHECK.csv
      PIXEL_DIFF_REPORT.csv
      FINAL_VERIFICATION_REPORT.md
      manifest.sha256
    04_REVIEW/
      review_register.csv
      review_synthesis.md
      claude_original_verdict.<ext>        # only if actually found
      kimi_original_verdict.<ext>          # only if actually found
      sakana_fugu_original_verdict.<ext>   # only if actually found
      qwen_original_verdict.<ext>          # only if actually found
    review_packages/
      01_OCR_REVIEW_NOW.zip
      02_COMBINED_OCR_AND_IMAGE_REVIEW.zip
```

The file tree is a target contract, not a claim that these paths already exist. Do not create empty review files or fake model reports.

### 10.1 Minimum reviewer package — Stage A

- exactly 5 original images;
- exactly 5 matching non-empty de-identified TXT files;
- v5 protocol;
- compact manifest and SHA-256 inventory;
- no edited images required at this first OCR review gate.

### 10.2 Combined package — Stage A + Stage B

- exactly 5 originals;
- exactly 5 de-identified TXT files;
- exactly 5 latest redacted images;
- exact target instructions;
- v5 protocol;
- pixel-diff/mask and image QA summary;
- OCR metrics and text QA summary;
- review register/synthesis and prior verdicts only if actually found/approved.

Do not mix outputs from different run IDs. A package manifest must identify which TXT and image version are current.

---

## 11. REQUIRED REPORTS FROM LOCAL IDE / HACK7

The final return to the owner must state:

1. **What was found:** exact original image paths, current output paths, five TXT paths, previous versions, target instructions and hashes.
2. **What existed before:** prior pipeline and verified prior OCR/image outputs, separated from unverified assumptions.
3. **What changed now:** actual model/method/config/code/parameter changes and why.
4. **What was run:** exact commands, run IDs, runtime/hardware, model/checkpoint hashes, worker IDs and logs.
5. **OCR results:** five TXT files, per-image scores, line errors, critical token errors, human adjudication and uncertainty.
6. **Image-removal results:** five redacted images, per-image target removal, full-page checks, mask size, outside-mask equality and artifacts.
7. **Joint results:** retained clinical text comparison after image editing.
8. **Reviews:** exact findings from Claude/Kimi/Sakana-Fugu/Qwen only if raw verdicts were located; findings reproduced, conflicts and decisions.
9. **Research:** papers/models/datasets considered; licenses and whether code/weights were really downloaded/installed/run.
10. **Remaining work:** exact blocked item, owner decision or human review required.
11. **Delivery:** exact folder and ZIP paths, artifact counts and SHA-256 manifest.

Use truth labels consistently: `FOUND_AND_VERIFIED`, `OBSERVED`, `MEASURED`, `IMPLEMENTED_NOT_TESTED`, `DESIGNED_ONLY`, `NOT_FOUND`, `BLOCKED`, `UNKNOWN`. Never say "done", "trained", "integrated", "tested", "generated", "verified", "100%" or "reviewed by Claude/Kimi" without corresponding evidence.

---

## 12. REVIEW SYNTHESIS REGISTER — HOW TO USE THE EXTERNAL AGENTS

When the Claude and Kimi verdicts become available, create one row per concrete claim:

| ID | Reviewer | Exact claim | Track | RX/region | Evidence type | Reproduced? | Decision | Change/test | Result |
|---|---|---|---|---|---|---|---|---|---|

The synthesis must answer:

- What did both reviewers independently identify?
- Where did they disagree?
- Which findings were already covered by v4/v5?
- Which suggestions were generic and not applicable to these five pages?
- Which claimed flaws can be reproduced on the actual source/output files?
- What was actually improved versus the previous run?
- What remains untested?
- Which improvement is worth implementing next, and what evidence will prove it helped?

Do not merge reviews into a single blended recommendation before preserving their disagreements. An independent model's transcript is a candidate, not ground truth. A confident reviewer can be wrong.

---

## 13. PRIVACY, CLINICAL SAFETY, AND DATA GOVERNANCE

- Confirm authorization to process and share the prescription records.
- Keep originals, raw OCR that includes identifiers, human reference text and masks in the authorized restricted workspace.
- Do not upload raw patient-level images to public/free model endpoints or unapproved providers.
- External AI review of originals requires explicit approval of the reviewer/provider's retention, training, access and data-processing terms. If not approved, keep raw-image review local or use a properly de-identified derivative.
- Reviewer-facing `RX-0N.txt` files must use the agreed patient placeholder and avoid leaking the removed value in metadata or filenames.
- Preserve an audit trail sufficient to reproduce every edit and identify which exact image was processed.
- Do not use the text extraction to give treatment advice, modify prescriptions or perform medication recommendations.
- Do not use patient data for model training unless the necessary consent, authority, dataset rights and data-governance conditions are established.
- Avoid broad claims of anonymization; removal of one patient name does not guarantee absence of indirect identifiers.

---

## 14. VERIFIED RESEARCH REGISTER — CANDIDATES, NOT CLAIMED IMPLEMENTATIONS

The following sources were checked while preparing v5. They guide experiments; they do not prove anything was installed or run in the local repository.

### OCR / HTR / prescription-specific research

1. **PaddleOCR release v3.8.0 (3 Dec 2026)** — release notes identify PaddleOCR-VL-1.8 as the default document parser and PP-DocLayoutV4 for quadrilateral layout/read-order/page geometry. The reported 97.44% OmniDocBench v1.6 and 91.02% MDPBench are general document benchmark scores, not handwritten prescription metrics.  
   https://github.com/PaddlePaddle/PaddleOCR/releases
   https://www.paddleocr.ai/main/en/index.html

2. **Ameer et al., “A hybrid deep learning–based OCR model for handwritten medical prescriptions,” Frontiers in Medicine, 5 Oct 2026, DOI 10.3389/fmed.2026.1856485.** — supports testing a routing hypothesis (PaddleOCR on digital/printed regions, Tesseract on handwritten regions, independent LLM comparison). The dataset contains 508 mixed prescription/pharmaceutical imagery, not prescription-only data; its cross-validated GhostNetV2 accuracy is 93.1% ± 3.0%, materially below its original 99% single-split figure. Its reported OCR results are not transferable ground truth for this pilot.  
   https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1856485/full
   https://pubmed.ncbi.nlm.nih.gov/42898190/

3. **BHCP-DOC, 2026** — 893 real-world bilingual English/Urdu handwritten clinical prescriptions, 11,008 lines. Its page describes academic-only/non-commercial research use and requires written authorisation for commercial use. Do not use for commercial model training without permission.  
   https://l3i-share.univ-lr.fr/2025BHCP-DOC/

4. **RxHandBD, Mendeley Data v3, 20 Mar 2026, DOI 10.17632/dsb5r6vskg.3** — 5,578 cropped prescription-word images, 1,559 vocabulary entries, page states CC BY 4.0. It is word-crop data and does not replace full-page annotated prescriptions. Verify exact licence and attribution before use.  
   https://data.mendeley.com/datasets/dsb5r6vskg/3

### Image restoration / handwritten text removal

5. **LaMa — Resolution-robust Large Mask Inpainting with Fourier Convolutions, WACV 2022.** — general image inpainting baseline, not a dedicated prescription-handwriting remover. Its ability to handle large masks/resolution does not establish clinical-document safety.  
   https://github.com/advimman/lama
   https://arxiv.org/abs/2109.07161

6. **DocWaveDiff, WACV 2026.** — document image enhancement/restoration using a predict-and-refine diffusion framework with wavelet U-Nets; paper includes handwriting-removal scenarios. The inspected GitHub repository lists its license as “coming soon”; confirm permission before commercial use. Evaluate for adjacent-text changes and mask-boundary artifacts.  
   https://openaccess.thecvf.com/content/WACV2026/papers/Marulli_DocWaveDiff_A_Predict-and-Refine_approach_for_Document_Image_Enhancement_with_Wavelet_WACV_2026_paper.pdf
   https://github.com/miccunifi/DocWaveDiff

7. **DiffEraser, IEEE Transactions on Image Processing, 2026, DOI 10.1109/TIP.2026.3659329.** — latent-diffusion prior for text erasure in scene and document images. Its abstract explicitly describes difficulty estimating background features on dense, complex document textures. Use only as an experimental candidate, not a default production method.  
   https://pubmed.ncbi.nlm.nih.gov/41706774/

8. **OpenCV inpainting documentation** — Telea and Navier–Stokes algorithms restore selected regions using neighbourhood information. Include as a deterministic baseline for very small, simple target strokes, not as a universal solution for patterned or structured prescription backgrounds.  
   https://docs.opencv.org/4.x/d7/d8b/group__photo__inpaint.html

### Research decisions

- The strongest current architecture is a region-aware multi-engine OCR/HTR benchmark with human-adjudicated ground truth and critical-token gates—not one magic OCR model.
- For image removal, the best first-line strategy is a human-approved tight mask and background-aware local restoration with deterministic/structure-preserving methods tested before larger generative methods. LaMa is a candidate baseline. DocWaveDiff is promising but has a licence caveat. DiffEraser is a newer candidate but must demonstrate no adjacent clinical damage.
- Neither research stack may be adopted until it passes matched tests on the same five source images and target masks.
- Five images are not sufficient to train a robust general prescription model or to claim production/generalization performance.

---

## 15. FINAL EXECUTION COMMAND

Start from the **actual five prescription originals** and establish the true current baseline. Do not use unrelated images or unrelated project files. Recover the real prior OCR outputs, modified images, masks and review verdicts. Locate the Claude and Kimi reviews before attributing findings to them.

Execute both tracks:

- **Track A:** extract the prescription faithfully; compare multiple suitable OCR/HTR engines; generate five correct de-identified TXT files; validate every medicine-critical token against human evidence.
- **Track B:** remove only the specifically instructed patient handwriting with natural localized restoration; preserve the full page; preserve all non-target decoded pixels exactly outside approved masks where possible; produce five full-page images and per-image pixel/visual checks.

Then run the joint check: the redacted images must still retain the same clinical text represented by the original human-verified transcription, excluding only approved patient-identifier spans.

Use Hack7 and parallel workers only when the real runtime is accessible and the outputs are auditable. Research only defects found in the actual five samples. Preserve prior results and versions. Do not train on five images. Do not claim 100% accuracy. The target is zero known critical OCR errors, zero known unintended clinical-content edits, zero known residual instructed identifiers, complete-page preservation and reproducible evidence for all five samples.

**Deliver the five TXT files and the OCR verdict first; deliver the five redacted full-page images and the image-removal verdict as the second gate; then issue the combined five-image verdict.**


---

# 21 DECEMBER 2026 — VINAY CALL + NILESH MESSAGE: PROJECT-CONTROL UPDATE
**Status:** Append-only stakeholder delta. Preserve the complete original protocol and prior amendments. This update changes dispatch priorities and acceptance focus; it does not claim that any code, deployment, or test has been executed.

## Source record and interpretation discipline

- **Primary source:** Vinay Gahlot call recording dated 20 December 2026, approximately 9:51 minutes. Available automatic transcription recovered to approximately 9:47; some ASR phrases are unclear. The requirements below use only clear/repeated content and flag ambiguity rather than inventing exact wording.
- **Separate source:** Nilesh's message: **“dont focus on ui part because we will do it later. for now just remembed that once contract is uploaded we should see the attributes and its values extracted and from where it is extracted like it should point to the exact location of pdf on right side of screen”.**
- **Separate source:** Nilesh's Video RAG deployment request: **“host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually”.**
- Keep the source, interpretation, implementation decision, and verification evidence distinguishable in the source-to-requirement ledger. Do not attribute Nilesh's requirements to Vinay or vice versa.

## Portfolio and project boundaries

- **ZEE Theme A:** Contract OCR / contract attribute extraction and source provenance.
- **ZEE Theme B:** Video Finder / Video RAG, retrieval and demo.
- **ZEE Second Brain:** Main product contract/integration; neither Theme A nor Theme B is a synonym for the whole Second Brain.
- **MED-RX-05:** Five-prescription OCR/HTR and patient-detail/date removal, as separate tracks; not Theme A and not Medical Cell.
- **Medical Cell, Medical Audio, MediaCell:** remain independent workstreams with their own contracts, deliverables, and acceptance evidence.
- **RAG-RL and Vault Vision:** remain owner-paused. Do not revive them from this stakeholder update.

## Current stakeholder priority adjustment

1. **Theme A and Theme B are the immediate focus for Vinay's requested progress/demo.**
2. Theme A must satisfy Nilesh's explicit upload → attributes/values → exact PDF source-location viewing requirement. UI polish is deferred; a minimal functional source-view/locator is required, not a polished frontend.
3. Theme B must preserve the working Video Finder baseline, produce a demo-ready Video RAG/Finder, and satisfy Nilesh's manual-test deployment request on VaultStack PC with frontend.
4. MED-RX-05 continues under its own protocol and is lower immediate priority for this Theme A/B push. Do not stop it or mix its outputs into contract OCR.

## Theme A — Contract OCR: controlling product requirement

For an uploaded contract, the system must:
1. Extract the agreed attributes/conditions and their values into a structured result.
2. Show each extracted attribute and value clearly.
3. Associate each result with the exact source location in the original PDF.
4. Provide a source locator suitable for verification: document/version identity, page number, exact supporting text, and available span/bounding-box coordinates or equivalent location metadata.
5. In the viewing experience, selecting an extracted result should take the reviewer to or highlight the relevant PDF location on the right-hand side, as requested by Nilesh.
6. Distinguish `PRESENT`, `ABSENT`, `UNCLEAR`, and `UNREADABLE` where the schema supports these states. Do not infer absent values or invent clauses.
7. Keep UI styling/polish deferred until the functional extraction, evidence, and locator contract works. Build only the minimal functional interface needed to demonstrate the requirement.
8. Review the shared purpose-built extraction tool and compare its useful methods against the current baseline; do not replace working code without evidence.

**Evaluation:** Use an agreed/representative contract corpus and reference annotations. Report attribute/value correctness, clause/evidence matching, source page/location correctness, absent/uncertain handling, and end-to-end review success. The call mentions an approximately “90 percent” result, but the transcript does not establish metric, denominator, or test set. Treat it as an unverified stakeholder-reported figure, never a measured system benchmark unless independently defined and reproduced.

**Theme A acceptance:** upload a contract → extract attributes/values → select a result → see the exact supporting location in the original PDF → reviewer can verify it. Evidence includes sample documents, extracted outputs, source locator records, run/test logs, known defects, and demo instructions.

## Theme B — Video Finder / Video RAG: controlling product requirement

Vinay's call indicates that the existing Video Finder is working well and asks to see the built system for a demo. He needs a demo-ready artifact; the immediate task is not a speculative framework rewrite.

L2/L1/L0 must:
1. Identify and preserve the actual working baseline, version, repository, and current capabilities.
2. Make the end-to-end query/retrieval/result path reproducible.
3. Test representative queries and document retrieval relevance, timestamp/segment evidence where supported, latency, failures, and limitations.
4. Prepare a clear demo runbook and ensure the system can be shown from the intended setup.
5. Keep parallel developer implementations separate where the call/message says work is being done separately. Share updates and compare compatible artifacts; do not silently overwrite or merge another developer's code.
6. Fulfil Nilesh's separate deployment request: host Video RAG on **VaultStack PC with frontend and backend** so Vinay can test manually.
7. Confirm actual host health, access path, frontend/backend connection, sample corpus availability, query path, and manual test steps. Deployment is not complete just because code or a plan exists.
8. If VaultStack access fails, record the specific failure, use the documented recovery/alternate/local path, continue independent work, and retain a deployable package. An unreachable host is a recovery incident, not a portfolio stop.
9. Explore improvements only against a specific observed weakness and compare against the baseline on the same test set. Keep or reject variants based on evidence.

**Theme B acceptance:** a real user can access the deployed/demo system, submit a query, receive relevant video results with evidence/timestamps where available, and manually test it. Provide deployment proof, demo steps, run ID, test set/results, failure notes, and honest limitations.

## Control-plane dispatch and execution requirements

- L2 owns source reconciliation, cross-project boundaries, dependency resolution, acceptance evidence, and stakeholder handoff.
- L2 assigns each theme to its responsible L1; L1 appoints the L0 lead; L0 dispatches workers by bounded task with input/output paths and tests.
- Theme A and Theme B must have separate task trees, baselines, run IDs, test sets, and deliverable folders. Integrate only through explicit interfaces.
- Dispatch implementation, evaluation, deployment/recovery, and independent QA in parallel where dependencies permit.
- Every task must state: source requirement, project/lane, baseline, change, execution command/runtime, expected artifact, test/metric, owner/worker, dependency, and next action.
- A plan, protocol, report, claimed worker count, or historical status is not execution evidence. Record actual process/host/run/artifact/test evidence.
- Failed tests trigger repair and rerun. A blocked external dependency isolates only that subtask; all non-dependent work continues.
- No unnecessary owner permission loops for routine reversible execution already authorized by project scope.
- Do not claim `RUNNING`, `DEPLOYED`, `DEMO-READY`, `90%+`, or `COMPLETED_VERIFIED` without corresponding live/runtime or artifact/test evidence.

## Required handoff bundle

For Theme A and Theme B, produce:
- source-to-requirement matrix referencing the call and Nilesh messages;
- baseline/version/repository record;
- working implementation or deployment artifact;
- structured output and sample evidence;
- test set, metrics, run logs, failure cases, and independent QA;
- demo/manual test runbook;
- exact artifact paths and checksums;
- unresolved defects, recovery actions, and next dispatch;
- concise stakeholder update draft grounded in verified status.

## MED-RX-05 priority boundary

The call's prescription-redaction discussion is a separate, lower-priority workstream. Continue its established dual-track protocol without blocking Theme A/B delivery. It discusses removing only specified unwanted prescription content, preserving needed text, avoiding crude blur/white-band/visible patch artifacts, and comparing roughly 7–8 approaches for visual quality. The call acknowledges the absence of a defensible text/redaction benchmark; establish a reference set and metrics before performance claims. Do not relax existing privacy, OCR integrity, or clinical-content QA requirements.
