# MED-RX-05 — Owner Concern Correction: True PII Erasure, Not Paint or Masking

**Revision:** 2026-12-25 owner concern delta  
**Scope:** exactly five prescription images RX-01…RX-05  
**Status:** governing correction/addendum to MED-RX-05 v5.0; preserve earlier protocol and review history.

## 1. Owner's concern — preserve the intent

The owner is angry because the image outputs have repeatedly been interpreted as covering or hiding the patient details with black bars, white bars/paint, blur, or other visible patches. That is not the requested outcome. The owner has repeatedly said that removing a name/date/patient identifier means **the actual unwanted writing must disappear from the page**, not be hidden behind a colored shape, blurred, cropped away, or covered.

This is a previously settled requirement, not a new feature request. The owner says this has been discussed in raw concerns, calls, decisions, and multiple AI/model reviews. L1/L0 must retrieve those records and existing review artifacts before proposing a new basic approach. Do not make the owner repeat or re-teach this requirement.

## 2. Exact output requirement

For each of the five original prescription pages:

- Keep the entire original page, dimensions, borders, framing, orientation, and layout.
- Identify only the authorized PII handwriting/fields to remove (e.g. patient name, date, personal contact/details as explicitly designated on that sample).
- Remove the visible ink/characters themselves so they are no longer present; restore the underlying paper/background naturally, as if the unwanted writing were erased before the page was scanned or photographed.
- The result should look like a clean, continuous, plausible original page—not a visibly edited document.
- Preserve every non-target element: medicine names, dose, strength, units, frequency, route, duration, instructions, doctor/clinic details unless specifically designated, stamps, signatures where not targeted, other handwriting, ruling, texture, gradients, shadows, folds, and page edges.
- Do not reconstruct or hallucinate clinical text. The model may infer background texture for the removed region, but it must not invent prescription content or alter neighboring words.

**Rejected final methods:** black/white bars, solid color blocks, paint/coating, stickers, blur/pixelation, opaque masks left in the output, cropping/cutting/trimming, or replacing the page with a generated lookalike.

## 3. Meaning of “erase like magic” — engineering translation

The owner's desired user-visible result is effortless, natural disappearance of only the target writing. It is not a demand that the same ink pixels remain after their content is removed. The technical operation is localized text/ink removal plus background reconstruction, with minimal changes outside the approved region.

The model/pipeline must therefore:

1. Detect or receive a target PII region; classify it as patient-identifying rather than clinical prescription content.
2. Produce a tight pixel mask around the unwanted glyph strokes, including only a justified tiny anti-alias/pen-edge margin.
3. Protect nearby non-target writing and page structure with exclusion masks/geometry checks.
4. Remove the target ink and reconstruct only the small underlying background region using a tested restoration approach appropriate to paper texture, lines, shadows, and local structure.
5. Composite the restored patch into the untouched original page; do not regenerate the whole page.
6. Inspect for ghost strokes, residual letters, color shifts, seams, repeated texture, altered adjacent words, and synthetic artifacts.
7. Run OCR/HTR and pixel-diff checks before/after to prove that only approved PII was removed and clinical content remained.

A generative model is not “conscious” of privacy by default. Its behavior must be grounded in explicit PII detection, approved target masks, preservation constraints, and measured validation. A large model may help identify or restore, but it cannot self-certify the result.

## 4. Mandatory source recovery before any redesign

L1 and L0 must inspect, not merely mention:

- `/mnt/data/raw.md` and `/mnt/data/raw(2).md` (compare as distinct corpus versions; do not assume duplicate);
- `raw_refined.md` and `raw_refined(1).md`;
- owner call transcripts and refined transcripts;
- Vinay and Nilesh WhatsApp exports relevant to Medical Dataset / RX;
- the current MED-RX-05 v5.0 master protocol and Dec 19 / Dec 21 call-amended variants;
- all five original images, previous edited images, masks, code, outputs and per-image QA;
- every available AI/model review (including the owner-mentioned Sakana/Fugu/Qwen/Claude/Kimi reviews); read original review content and preserve attribution, date, prompt, inputs, and verdict—not only summaries.

Recover the decision history on target scope, natural removal, prior 20%/partial performance concerns, model selection, local laptop/GPU constraints, and earlier rejection of visible bars/blur/paint. Build a decision ledger with source IDs/locations and statuses (`CONFIRMED`, `SUPERSEDED`, `OPEN`, `CONFLICT`, `NOT_FOUND`). Do not invent details of a review that is not available.

## 5. Model and method research must be serious, hardware-aware, and evidence-led

The task is to make the best viable local pipeline for the available laptop/GPU—not to install an oversized model blindly or revert to a primitive overlay.

- Inspect actual hardware, VRAM/RAM, OS, installed models, checkpoints, dependencies, Hack7 capabilities, and current code first.
- Research official model cards/repos, supported inference sizes, license/usage restrictions, document/text-erasure capabilities, local resource requirements, and known failure modes.
- Evaluate relevant document image restoration / text erasure / inpainting models and techniques, including existing LaMa work, DocWaveDiff, DiffEraser, Qwen-family vision assistance where appropriate, and structure-preserving classical baselines. Use the actual available model versions; do not assume a name implies installation or successful use.
- Consider Google-hosted/Google image models or official Llama-family models only if privacy rules, access, license, availability and hardware/latency requirements are satisfied. Distinguish cloud inference from local inference; raw prescription PII must not be sent to an unapproved external service.
- Compare candidates on the same original images and same approved target masks. Report per-image output, runtime, peak memory, artifacts, mask spill, residual text, and non-target-content preservation.
- Existing reviews are inputs to a research/implementation decision. Reproduce their concrete claims; integrate useful findings; explain rejected or infeasible suggestions. Do not merely list model names or paste a generic research report.

## 6. Two separate deliverables remain mandatory

### Track A — OCR/HTR extraction

Faithfully extract prescription content from the original images. Preserve medicine, dose, strength, units, route, frequency, duration, instructions and line relationships. Mark illegible/uncertain text explicitly; do not guess. PII handling in the text output must follow the approved privacy requirement and have a separate QA gate.

### Track B — natural PII image removal

Make only the approved PII writing disappear naturally from each full page. The final image must have no black/white coating, blur, bar, crop, or visible patch. Keep originals immutable and output lossless when practical.

OCR success does not prove image-removal success; image appearance does not prove OCR correctness. Five per-image reports and a combined review are required.

## 7. Five-image QA and completion gate

For RX-01…RX-05 individually, record:

- original/output dimensions, orientation, file hashes, and exact target instructions;
- approved target mask and reviewer/approval provenance;
- target PII removal: `PASS / FAIL / REVIEW` (any visible residual or recoverable target text fails);
- non-target clinical text preservation, including neighboring words and critical tokens;
- page completeness and geometry preservation;
- outside-mask pixel difference and mask spill;
- visual naturalness: seams, halos, texture mismatch, lighting/shadow discontinuity, ghost writing, synthetic artifacts;
- OCR before/after delta and any newly introduced/removed text;
- model/method/checkpoint/version, parameters, run ID, hardware, time and memory;
- human visual review at native resolution and normal display size;
- remaining issue and correction status.

Overall RX-05 is not complete unless all five samples pass both tracks or have explicit, owner-approved exception dispositions. Never call the pipeline complete because one sample or a model's visual self-rating passed. Never claim 100% general accuracy based on five examples.

## 8. L1/L0 corrective command

Stop generating another protocol-only response. Read the source corpus and existing MED-RX-05 protocol/reviews; inspect the current outputs; identify the exact failure; implement the best feasible correction in the existing repository/Hack7 workflow; run the five-image QA; and return tangible artifact paths, diffs, logs, model/resource evidence, and per-image verdicts. If originals/reviews/runtime are missing, report precisely what was inspected and what remains unavailable—do not fabricate completion.

## 9. Source-backed history already confirmed

- `raw.md` contains owner records explicitly rejecting cropping as a misunderstanding of “remove”; the owner says only the names/identifying details should disappear, not the paper/page.
- MED-RX-05 v5.0 already defines two separate tracks, full-page natural removal, no black/white covers, no blur-only, no page replacement, and preservation of all non-target clinical content.
- The refined Vinay call record for Dec 20 reports the owner described current blur/white-band outputs as unprofessional and said the target was only unwanted name/company/patient data; Vinay confirmed image quality was not professional, and prescription work was lower priority than Video Finder/Contract OCR at that point.
- The Dec 16 owner raw concern record (O-0967/O-0969 in raw.md) explicitly corrects the cropping interpretation and asks for the protocol to be updated while retaining the five prescription images as the actual task.

These sources corroborate the correction. The full AI-review contents and current five outputs still require direct inspection before claiming a final method or pass verdict.
