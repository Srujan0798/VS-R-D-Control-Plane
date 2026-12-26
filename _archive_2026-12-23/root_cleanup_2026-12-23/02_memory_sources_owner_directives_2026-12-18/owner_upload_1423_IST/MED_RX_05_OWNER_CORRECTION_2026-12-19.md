# MED-RX-05 — OWNER CORRECTION & IMPLEMENTATION DIRECTIVE

**Date:** 19 December 2026  
**Scope:** exactly five authorized prescription images, RX-01…RX-05.  
**Authority:** latest owner instruction + Vinay's 15–18 December messages. This document supersedes any older instruction that permits white bands, opaque masks, labels, stickers, blur-only concealment or cropping.

## 1. Understand the requested result

The task is not “cover the patient details.” It is not “hide the top 20%.” It is not “make a white strip.” It is not “redraw the whole prescription.” The requirement is:

**Make only the specified patient-identifying writing disappear from the original page, naturally, as though that writing had never been there. Keep the rest of the page unchanged.**

The failure Vinay identified—gender still visible—means the previous redaction was incomplete. A mechanically successful run or a model's statement that the page is clean does not override the visual evidence. Recheck the actual final flattened images.

The image-restoration target is local clean-paper reconstruction. Inpainting is permitted only to reconstruct the paper/background in the approved erased area. It must not generate, rewrite, infer or modify any clinical writing.

## 2. Controlling target and preservation contract

### Remove from the shareable image and its paired shareable text
- Patient name / handwritten patient-name value.
- Patient gender value (verify that no `M`/`F` or equivalent value remains in the demographic field; if Vinay's review is treating the remaining field marker itself as a defect, remove the field label together with the value and reconstruct the paper naturally).
- Patient address value / address writing.
- Calendar date values Vinay asked to remove, including the prescription/visit/review date where present. Keep the distinction between calendar dates and clinical durations/medication instructions: do not remove “x 10 days”, dosage, frequency, strength, route, age or other clinical values merely because they contain digits.

Use the original message-specific target regions and the latest owner correction. Keep generic printed form elements only where they do not leave the rejected demographic field visibly present; the page should retain the same template and overall structure. Do not remove doctor/clinic identity, signatures, stamps, clinical history, medicine content or unrelated identifiers unless an explicit source-backed target instruction includes them.

### Preserve
- Original page edges, framing, dimensions, orientation, aspect ratio and complete page.
- All non-target handwritten and printed content, including medicine names, strengths, dosages, units, route, frequency, duration, quantity, instructions, vitals, complaints, diagnosis marks and signatures.
- Paper grain, texture, illumination, shadows, rules, borders, form geometry and surrounding strokes.
- The exact source-to-output relationship and a record of the mask applied.

### Hard reject
- White/black bars, opaque rectangles, pasted labels, stickers, visible fill regions, “white band” top/bottom blocks.
- Crop, trim, remove a page section, or replace the page with a generated lookalike.
- Blur/pixelation as final concealment; blur is not erasure.
- Broad inpainting that alters nearby clinical writing; AI-generated replacement of clinical text; fabricated medicine or numbers.
- Leaving target data recoverable in layers, annotations, embedded originals, EXIF, OCR text, filenames, package comments or metadata.

## 3. Required experiment matrix — no one-method attempt

Run at least **four materially different methods on every one of the five source pages** using a consistent target mask and the same original image. Keep the originals immutable. Do not assume the same approach wins on all pages.

| Variant | Method | What it tests | Risks to watch |
|---|---|---|---|
| V1 | Tight manual/semantic mask + local background interpolation and low-frequency illumination reconstruction | Smallest controlled removal with no generative model | Flat/smeared paper if the mask is broad or the illumination model is wrong |
| V2 | OpenCV Telea inpainting with controlled mask dilation/radius sweep | Fast classical local fill for small handwritten regions | Texture blur, stroke halos, fill not matching paper grain |
| V3 | OpenCV Navier–Stokes inpainting with controlled radius/mask sweep | Edge/isophote continuation around local texture and ruling | Weak texture reconstruction, contour leakage |
| V4 | Patch/exemplar reconstruction using nearest clean paper region on the same page, followed by seam/illumination matching | Restore paper grain and local surface using same-page donor texture | Repeated texture, copy seams, copied marks, mismatch across shadows |
| V5 (optional research candidate) | Document-aware learned inpainting (e.g. DocWaveDiff) or approved LaMa-based pipeline | Compare learned restoration against classical methods | Weights, package licence, model deployment, hallucinated marks, non-target alteration |
| V6 (optional) | Hybrid: conservative mask + exemplar fill + low-frequency illumination correction + minimal edge harmonization | Combine strengths of classical variants | Complexity and difficult reproducibility |

Use at least four variants per page (20 candidate outputs minimum); five or six is preferred when the additional route is actually executable. Every run records method, parameters, mask hash, model/code version, random seed if relevant, runtime, output hash and parent image hash.

Do not install a large model blindly. Check package and **pretrained-weight** licenses separately, dependencies, hardware, privacy route and measured expected benefit. A model with no clear commercial weight licence is a research-only candidate until resolved.

## 4. Selection and measurement — compare, do not guess

For each page, produce a side-by-side full-resolution comparison and a 100% crop of each restored region. Score these dimensions independently:

1. Target removal: zero visible residual name/gender/address/date values; inspect at 100%, normal scale and with OCR-assisted search.
2. Local paper naturalness: grain, tone, illumination, shadow, ruling and boundary continuity.
3. Non-target fidelity: no lost/changed prescription content or adjacent handwriting.
4. Boundary quality: no halo, hard seam, texture repetition, ghosting or blurry patch.
5. Whole-page integrity: same dimensions/framing/page edges; no crop or replacement.
6. Text-image consistency: no redacted identifier in TXT; no clinical text newly created by image restoration.
7. Metadata/package privacy: no unnecessary patient details in EXIF, filenames, hidden layers or manifests.

Quantitative checks:
- Pixel difference outside the approved edit mask should be zero for a pixel-preserving pipeline, or explained with a bounded and measured transform if a necessary orientation/colour transform is used.
- Record mask area and dilation halo as a fraction of page area; justify every extra pixel.
- OCR the output as a residual-leakage aid, but visually inspect the whole demographic area; OCR absence is not proof of privacy.
- Check non-target text/line structure before and after. Any changed clinical mark is a hard failure.
- Compare edge and texture continuity metrics only as supporting evidence; model metrics never replace visual review.

Select the best candidate **per page**, not one global winner. A failed variant is retained as evidence and triggers a different mask/reconstruction/retry. No white/black masking fallback is allowed under this owner directive.

## 5. OCR / digital text — independent track

The five TXT files must reflect what is actually visible in the original prescription, not what an inpainting model thinks should be there. Keep image restoration and text generation independent; join them only for final consistency checks.

### Baseline defects already documented
The 17 Dec review of `MED_RX_05_COMPACT_PACKAGE(2).zip` marked that package `NON_AUTHORITATIVE / NOT_ACCEPTED — INCIDENT EVIDENCE PACKAGE`. It found no new OCR run in repeated ZIP copies; 42 medication records; 46 uncertainty references with 27 orphans; RX-02 included two syrup items misclassified as tablets; RX-04 had medicine/form/strength field segmentation problems; text flattened medication rows; uncertainty statuses contradicted populated values; printed diagnosis/investigation labels were confused with selected states; signature detection reported false negatives despite visible marks; and per-field page coordinates were absent. The next version must address these specific defects, not just change a model name.

### Reference benchmark policy
- Use `MED_RX_05_CANDIDATE_REFERENCE_TRANSCRIPTION.md/.json` as a model-generated reference candidate; it is explicitly provisional/non-authoritative and not human gold. It is still useful for model-relative comparison.
- Locate and compare all additional model-review/reference outputs the owner supplied. The five newly mentioned review MD files were not present in the accessible inventory at this revision; do not invent their content. Add them to the matrix when accessible, but do not wait to improve against the available references.
- Compare on identical source images and same page set. Report character/token agreement, medicine-name candidate agreement, strength/dose/unit/frequency/duration exact agreement, field completeness, uncertainty, unsupported additions, and internal schema consistency.
- Owner target: move close to the strongest demonstrated outputs among the reference AI models (the practical top-model benchmark). No need to demand impossible human-gold parity before proceeding.
- Keep the distinction explicit: model-reference agreement is a comparative engineering metric, not verified clinical accuracy. For uncertain medicine/dose/numeral fields, preserve the candidate alternatives or `[UNCERTAIN]`; never invent a value. High-risk clinical use still requires qualified human validation.

### Text data contract
Every medicine/document field should carry `raw_text`, optional normalized value, status (`PRESENT`, `NOT_PRESENT`, `UNCERTAIN`, `ILLEGIBLE`, `NOT_REVIEWED`, `ERROR`), source image/page/region/bounding box, supporting crop or line ID, engine/model/version/run, confidence or candidate set, and review status. Keep medication-line groupings and do not flatten dose/frequency instructions into one string. Distinguish printed template labels from handwritten selections and checkbox states.

## 6. Required deliverables

For each RX-01…RX-05:
- Selected full-page natural-restoration PNG (source dimensions, unchanged framing).
- Matching de-identified digital TXT file.
- At least four experimental variants and the comparison evidence.
- Original-to-output manifest: source attachment name, RX mapping, original SHA-256, target mask/regions, variant IDs, selected run, output SHA-256, dimensions and parent lineage.
- OCR/reference comparison and per-page uncertain-field list.
- Visual/privacy QA checklist and non-target clinical-content preservation checklist.

Package-level outputs:
- `MED_RX_05_VARIANT_COMPARISON.pdf` or HTML/contact sheet with 20+ candidates.
- `MED_RX_05_RUN_MANIFEST.json`.
- `MED_RX_05_OCR_REFERENCE_COMPARISON.csv`.
- `MED_RX_05_PRIVACY_AND_VISUAL_QA.md`.
- `MED_RX_05_DELIVERY_PACKAGE.zip`.

The package is `PARTIAL_DELIVERY_WITH_DISCLOSED_DEFECT` until both tracks' outputs exist and have been inspected. A protocol or run manifest alone is not delivery.

## 7. Vinay-facing response when asked for current accuracy

Never invent a single “accuracy %” from subjective inspection. Report a measured value only when the denominator, matching reference and run are explicit. Suitable wording before a full model-relative calculation:

> We have a working OCR baseline, but the latest review identified remaining number/dose and field-association errors. I am comparing the same five prescriptions against the supplied AI reference transcriptions, fixing the medication-line and numeric-field issues, and will share the measured page-wise agreement with the five digital outputs. I will separate model-reference agreement from independently verified clinical accuracy.

Do not say “top-tier accuracy”, “100%”, “doctor-level” or “finished” without the corresponding evidence.

## 8. Current evidence and missing inputs

Available in the current source collection: five original prescription attachments from Vinay's WhatsApp export (WA0002–WA0006; RX mapping must follow the source manifest/message order), five old TXT outputs, five WebP derivatives, consolidated JSON, compact ZIP packages, RX-05 v5.0, prior image review and master verification, the review/improvement plan, and candidate reference transcription MD/JSON. A prior audit found the compact package's WebP derivatives were not privacy-cleared; a technical metadata pass is not a privacy pass.

Not found in the accessible inventory at this revision: the five newest separate RX reviewer MD files the owner said were in Downloads. The exact current Downloads versions and live repository implementation also require the owner's connected execution runtime. Record these as missing in this session; continue with the available originals and references.

## 9. Research candidates — use only after controlled tests

- **DocWaveDiff (WACV 2026):** a document restoration / inpainting research line using a predict-and-refine diffusion approach and wavelet U-Nets; paper reports handwriting removal/document inpainting benchmarks. Its official GitHub README says the licence is “coming soon”, so treat the repository as research-only until commercial rights are clear. Do not let its benchmark result imply it works on these five prescriptions without a controlled test.
- **LaMa:** relevant as a general large-mask inpainting baseline with support for high-resolution/periodic structure. The source repository code is Apache-2.0, but the published pretrained-weight licence has been questioned in open upstream issues; verify the precise weights used before commercial deployment. A permissive code licence does not by itself settle every model-weight/data question.
- **Classical OpenCV inpainting and same-page exemplar patching:** inexpensive, local, deterministic baselines worth running first. They are not guaranteed to look natural; compare the actual images.

Research references:
- DocWaveDiff paper: https://openaccess.thecvf.com/content/WACV2026/papers/Marulli_DocWaveDiff_A_Predict-and-Refine_approach_for_Document_Image_Enhancement_with_Wavelet_WACV_2026_paper.pdf
- DocWaveDiff repository / licence status: https://github.com/miccunifi/DocWaveDiff
- LaMa repository: https://github.com/advimman/lama
- LaMa model-weight licensing discussion: https://github.com/advimman/lama/issues/366

## 10. Execution truth

Do not say that four variants have been run, five new images/texts exist, MedGemma is installed, OCR accuracy improved, or a model is commercially cleared unless run logs and files prove it. This document defines the corrected work. The actual implementation must be executed in the connected local/Hack7 runtime using the real source images. Report the exact run IDs and artifact paths. Continue until the outputs meet the stated requirements; do not turn a specific failure into a project-wide stop.
