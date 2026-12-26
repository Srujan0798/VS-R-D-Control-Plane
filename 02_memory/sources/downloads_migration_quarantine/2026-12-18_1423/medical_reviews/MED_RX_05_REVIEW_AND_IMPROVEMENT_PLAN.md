# MED-RX-05 — Review, Defect Analysis & Improvement Plan

**Review basis:** `MED_RX_05_COMPACT_PACKAGE(2).zip`, `PROTOCOL_v5.1(1).md`, `RX_STRUCTURED_ALL_5.json`, `RX-01.txt`–`RX-05.txt`, and `RX-01.webp`–`RX-05.webp` supplied in the latest upload.

**Review type:** Artifact integrity, extraction-quality review, data-contract review, and next-iteration engineering plan.

**Disposition:** `NON_AUTHORITATIVE / NOT_ACCEPTED — INCIDENT EVIDENCE PACKAGE`

**Proposed next milestone:** `MED-RX-NEXT-02 — Template Intelligence + Spatial Medication Reconstruction`

---

## 1. Executive assessment

The latest upload does **not** contain a new OCR or structured-extraction experiment. The three uploaded ZIP copies are byte-identical; the standalone protocol and JSON match the copies inside the ZIP; and all five standalone TXT files match the corresponding archived extraction files. The five WebP files are additional image derivatives, but they do not represent new extraction outputs.

The package has a working foundation for source preservation, checksum verification, archive construction, and basic JSON serialization. Its principal weakness is not simply handwriting recognition. The system loses document geometry, confuses static form content with patient-specific selections, associates medication tokens with the wrong fields, and does not retain evidence coordinates for individual extracted values.

**Engineering conclusion:** Preserve the existing files as experimental evidence. Do not accept the TXT or JSON as verified clinical data. The next iteration should fix page layout, spatial line reconstruction, field-level uncertainty, provenance, and independent evaluation before changing OCR models or tuning prompts.

### Status summary

| Area | Finding | Status |
|---|---|---|
| ZIP readability and CRC | Archive opens; all 18 members pass CRC testing | PASS |
| Original-image manifest | All five listed hashes match the delivered originals | PASS |
| Extraction-file integrity | Five TXT hashes and byte counts match the protocol manifest | PASS |
| JSON syntax | Consolidated JSON parses | PASS |
| Latest upload novelty | ZIP, protocol, JSON and TXT outputs are unchanged | NO NEW OCR RUN |
| Image derivatives | Five WebPs have matching page dimensions and no EXIF blocks | TECHNICAL CHECK PASS; PRIVACY NOT CLEARED |
| Image lineage | JSON points to PNG hashes whose PNG files are absent from the ZIP | FAIL |
| Medication reconstruction | Field association and form parsing defects remain | FAIL |
| Uncertainty references | 27 references point to nonexistent medication line IDs | FAIL |
| Printed-template interpretation | Diagnosis/investigation arrays do not reliably prove selected state | FAIL |
| Human gold and independent QA | Not included in this package | MISSING |
| Release readiness | Protocol marks package non-authoritative and incident-open | NO-GO |

---

## 2. What changed in the latest upload

### 2.1 Byte-level comparison

The following SHA-256 checks were performed in the working environment:

| Artifact | SHA-256 | Comparison result |
|---|---|---|
| `MED_RX_05_COMPACT_PACKAGE.zip` | `3c072e4094bd97c16fb4413d13c0b4ed3279aa7ae9a248edad0dc33de290bf16` | Identical to `(1)` and `(2)` uploads |
| `PROTOCOL_v5.1(1).md` | `6a9c0127ba0777661b9145cd4c9008fc3232b4477ab55660b36c5829bd414ef7` | Identical to archived protocol |
| `RX_STRUCTURED_ALL_5.json` | `1f0a0eb6f8f40967b9e06c3dcbfcb05a9cbf71afb6334d374f0e888c70784ba4` | Identical to archived JSON |

All five TXT files also match their recorded byte counts and SHA-256 values in the protocol. See Appendix A.

**Interpretation:** A repeated upload is not a new experiment. To claim an OCR improvement, the next package must contain a new run ID, new model/run metadata, new extraction artifacts, and a comparison against the same independently reviewed reference set.

### 2.2 WebP derivative checks

All five standalone WebP images were inspected for dimensions, format, color mode, and EXIF metadata.

| Page | WebP dimensions | EXIF blocks |
|---|---:|---:|
| RX-01 | 1132 × 1600 | 0 |
| RX-02 | 1147 × 1600 | 0 |
| RX-03 | 1146 × 1600 | 0 |
| RX-04 | 1142 × 1600 | 0 |
| RX-05 | 1145 × 1600 | 0 |

The dimensions match the corresponding original JPEG dimensions. No EXIF metadata was found in the WebP files.

This proves only a technical metadata check. It does **not** prove visual de-identification. The images retain visible document content, handwriting, and signature marks. They must not be described as approved anonymized or privacy-safe outputs.

---

## 3. Package and provenance findings

### 3.1 Archive structure

The ZIP contains 18 members:

- 1 protocol file;
- 5 original JPEG images;
- 1 original-image SHA-256 manifest;
- 5 JPEG preview derivatives under `modified_jpg95_preview/`;
- 5 extraction TXT files;
- 1 consolidated JSON file.

The protocol's “19 files” count is understandable only if it counts the ZIP archive itself in addition to its 18 members. The archive itself contains 18 entries.

### 3.2 PNG/JPEG lineage mismatch

The protocol's core manifest lists five `modified/RX-*.png` artifacts and their SHA-256 hashes. Those PNG files are not present in the delivered ZIP. The ZIP contains five `modified_jpg95_preview/RX-*.jpg` files instead.

The consolidated JSON's `image_sha256` fields refer to the PNG hashes listed in the protocol. Therefore, the JSON refers to a derivative representation that is absent from the archive, while the delivered preview JPEGs have no corresponding hash entries in the core manifest.

**Required correction:** The next manifest must list every delivered derivative using its exact relative path, byte count, dimensions, format, parent-image hash, and SHA-256. Do not relabel a JPEG as a PNG or infer that two differently encoded files are the same artifact.

### 3.3 Original-image integrity

The five hashes in `originals/SHA256_MANIFEST.txt` match the five original JPEG files in the ZIP. This is a valid source-preservation result. Keep these originals immutable.

### 3.4 Model-route provenance and incident status

The protocol records that prescription content was processed through a hosted model route during experiments E0–E5, and it marks the incident `OPEN / LOCAL ONLY`. The JSON separately records a local Ollama/Qwen execution method for the extraction artifacts. These records do not independently reconcile every artifact's execution history.

Treat the incident statement in the protocol as the controlling safety disposition until the owner resolves it. Do not interpret the JSON model metadata as proof that no hosted processing occurred. Do not use the package's own model-derived pseudo-labels as human gold or as evidence for a GO decision.

---

## 4. Extraction-quality review

The consolidated JSON contains **42 medication records** and **46 page-level uncertainty references**. Of those references, **27 are orphaned**: they point to medication line IDs that do not exist in the corresponding page's `medications` array.

### 4.1 Per-page defect matrix

| Page | Medication records | Uncertainty references | Orphan references | Main findings |
|---|---:|---:|---:|---|
| RX-01 | 11 | 11 | 0 | Every medication record is also marked illegible. The TXT nevertheless renders a single confident-looking sequence. This is internally contradictory and gives downstream users no field-level reliability information. |
| RX-02 | 7 | 23 | 23 | All 23 uncertainty references point beyond the seven medication records. Two entries identified as syrups are assigned tablet form in the structured output. |
| RX-03 | 6 | 4 | 4 | All four uncertainty references point beyond the six medication records. The page contains a recorded blood-pressure value, but no field-level source coordinates are retained. |
| RX-04 | 11 | 1 | 0 | Medication name, form, and strength values are visibly mis-segmented across fields. The same uncertainty is represented inside a medication object and again at page level. |
| RX-05 | 7 | 7 | 0 | All seven medication records are marked uncertain, while the TXT presents flattened medication strings. Several instructions remain embedded in the raw drug field rather than being separately represented. |
| **Total** | **42** | **46** | **27** | **27 orphan uncertainty references; remaining uncertainty is not consistently expressed at field level.** |

### 4.2 Medication extraction defects

The current data contract uses a single record per medicine, but it does not preserve the visual grouping that links the handwritten medicine name to nearby dose, frequency, duration, and quantity annotations.

Observed defects include:

1. **Wrong-field assignment:** tokens that appear to be medicine/form/strength information are distributed across the wrong JSON properties.
2. **Dosage-form classification errors:** at least two syrup entries on RX-02 are classified as tablets.
3. **Raw-text flattening:** the TXT combines many prescription entries into one semicolon-separated string, losing row geometry and token association.
4. **Uncertainty contradiction:** some entries contain populated values while the same line is marked fully illegible.
5. **Orphan uncertainty references:** RX-02 and RX-03 contain uncertainty IDs without corresponding medication records.
6. **Duplicate uncertainty representation:** RX-04 contains an uncertainty object nested in a medication and also repeated at document level.
7. **No field-level confidence or review state:** a medicine name may be partly readable while its strength or frequency is not; the current representation cannot express that distinction cleanly.

Do not repair these entries by guessing medicine names or using a drug dictionary to fill ambiguous handwriting. A dictionary may offer candidates to a human reviewer, but it must not silently convert a candidate into a clinical fact.

### 4.3 Document understanding defects

The JSON diagnosis arrays repeatedly contain labels from the printed form. The presence of a label in a printed template does not prove that the corresponding checkbox was selected or that the condition was recorded for that patient.

The same distinction applies to the investigation area. Printed investigation options, selected options, handwritten additions, and uncertain marks must be represented separately.

The current schema also has limited support for:

- checkbox position and state;
- printed versus handwritten provenance;
- signature presence;
- source coordinates for extracted values;
- review-date evidence;
- distinctions between blank, absent, illegible, and not reviewed.

### 4.4 Signature and review-date handling

All five TXT outputs report `Signature: False`, despite signature marks being visible in the supplied page images. This indicates that the signature check is not reliable enough to be used as an automated negative finding.

The JSON leaves the review-date field empty on RX-01 through RX-04 and contains a value on RX-05. The review region should be detected and transcribed as a separate field with source coordinates and uncertainty status. Do not infer a date from ambiguous marks.

### 4.5 Spatial evidence is missing

Neither the TXT files nor the consolidated JSON provide bounding boxes or crop references for individual extracted fields. As a result, a reviewer cannot reliably click an extracted value and locate the exact source region that produced it.

This is a core architectural defect. Source-linked extraction should be part of the data contract, not deferred to a user-interface phase.

---

## 5. Root-cause analysis

The observed defects cluster into five interacting causes.

| Root cause | Consequence | Corrective direction |
|---|---|---|
| Page treated primarily as a text canvas | Printed labels, checkboxes, handwriting, and annotations become mixed | Template registration and region segmentation before OCR |
| Whole-page or broad-region recognition | Medication lines and adjacent instructions become associated incorrectly | Individual line/crop recognition with stable IDs and coordinates |
| Recognition and semantic parsing combined | A plausible interpretation replaces uncertain handwriting | Separate visual transcription from field reconstruction |
| Document-level uncertainty | A whole line is either populated or called illegible | Field-level candidate, uncertainty, and reviewer status |
| No independent gold/reference workflow | Accuracy cannot be measured reliably | Human reference transcription and independent adjudication |

The next iteration should address these root causes before changing the model family, model size, or prompt wording.

---

## 6. MED-RX V2 proposed architecture

### L0 — Immutable source and provenance

**Purpose:** Establish an unambiguous source-to-output chain.

Required capabilities:

- immutable original image storage;
- source SHA-256 and byte count;
- stable document and page IDs;
- explicit parent-child links for every derivative;
- run ID, tool version, model digest, configuration, and execution-route record;
- additive manifests; never overwrite prior evidence.

**Output:** source manifest and provenance graph.

### L1 — Template registration and page geometry

**Purpose:** Determine where each form section is located before interpreting its content.

Required capabilities:

- page orientation and skew estimation;
- perspective and scale normalization without changing the immutable source;
- anchor detection and template registration;
- reusable coordinates for demographic, complaint, vital, diagnosis, investigation, prescription, review-date, and signature regions;
- template-version detection and fallback when registration fails.

**Output:** registered page plus versioned template geometry.

### L2 — Region and ink segmentation

**Purpose:** Separate distinct visual information types.

Regions should include:

- printed/static template text;
- handwritten text;
- checkboxes and their labels;
- numeric annotations;
- signature region;
- review-date region;
- approved identity-redaction regions.

Color-based blue-ink separation may be tested as one signal, but it must not be assumed to work on every scan. Validate it against the page images and preserve the original pixels.

**Output:** region objects with bounding boxes, masks, and region types.

### L3 — Privacy transformation and independent privacy QA

**Purpose:** Produce only owner-approved derivatives for permitted downstream use.

Required capabilities:

- owner-approved identity-field boxes;
- deterministic, irreversible opaque masking;
- no generative reconstruction of masked identity areas;
- verification of visible content, borders, and metadata;
- derivative-specific hashes and a link to the immutable original;
- a reviewer receipt for every page.

**Gate:** No downstream patient-content processing until the owner has resolved the incident and approved the representation and local route. Metadata removal alone is not de-identification.

### L4 — Handwriting recognition

**Purpose:** Transcribe local image evidence without silently interpreting it.

Required capabilities:

- individual line and word crops;
- local-only inference on an explicitly approved route;
- candidate text alternatives where recognition is ambiguous;
- region-level model metadata;
- confidence and uncertainty values;
- preservation of original crop coordinates;
- explicit abstention when the text cannot be read.

**Output:** recognition candidates, not verified clinical facts.

### L5 — Spatial and semantic reconstruction

**Purpose:** Associate recognized text with the correct document field.

For medication lines, maintain a hierarchy:

`Page → Prescription region → Medication line → Word/mark regions → Candidate fields`

Separate these operations:

1. visual transcription of the source marks;
2. association of words and numeric annotations with a medication line;
3. field parsing into name, strength, form, dose, route, frequency, duration, quantity, and instructions;
4. optional normalization, only after the raw transcription is preserved;
5. human verification for critical clinical fields.

For checkboxes, represent the printed label and the selected-state evidence separately. Allowed states should include `SELECTED`, `NOT_SELECTED`, and `UNCERTAIN`.

### L6 — Independent verification and evaluation

**Purpose:** Measure performance against evidence that was not generated by the OCR system being evaluated.

Required capabilities:

- independently prepared human reference transcriptions;
- second-reviewer adjudication of disagreements;
- character error rate (CER) and word error rate (WER);
- field-level exact-match metrics;
- checkbox selected-state precision, recall, and F1;
- bounding-box intersection-over-union (IoU);
- mechanical schema and provenance validation;
- explicit reviewer identity/role and signed receipt, stored in the approved local evidence system.

Model-generated pseudo-gold must never be used as independent ground truth.

### L7 — Dataset export and packaging

**Purpose:** Produce a reproducible dataset with complete lineage.

Required outputs:

- versioned JSON;
- normalized CSV views where permitted;
- source-region references;
- derivative manifest;
- execution manifest;
- mechanical QA receipt;
- privacy QA receipt;
- independent human verification receipt;
- package inventory and final checksums.

The package must clearly separate incident evidence, experimental outputs, and any owner-approved canonical lineage.

---

## 7. Proposed data contract: `med_rx_2`

The current `rx-1` structure should be superseded by a schema that makes source evidence and uncertainty first-class fields.

### 7.1 Required field structure

Each extracted field should contain:

- `raw_text`: literal transcription candidate;
- `normalized_value`: optional reviewed normalization; null until approved;
- `status`: explicit recognition/review state;
- `source.image_id`;
- `source.bbox`: coordinates in the source image coordinate system;
- `source.crop_id`: stable crop reference;
- `recognition`: model/run reference and confidence, if available;
- `review`: reviewer status and adjudication reference.

### 7.2 Status vocabulary

| Status | Meaning |
|---|---|
| `MODEL_CANDIDATE` | Model proposed a value; not independently verified |
| `PARTIAL` | Only part of the field is readable |
| `ILLEGIBLE` | Source mark is present but cannot be read reliably |
| `BLANK` | Region reviewed and no value is present |
| `NOT_DETECTED` | Pipeline did not detect a value; not proof of absence |
| `NOT_APPLICABLE` | Field does not apply to this record |
| `NEEDS_REVIEW` | Candidate exists but requires a reviewer |
| `VERIFIED` | Independently checked against the source |
| `REJECTED` | Candidate was reviewed and found incorrect |

Do not use an empty string to represent all these states.

### 7.3 Medication object design

A medication line should have a stable `line_id`, raw line transcription, a list of source word/mark regions, and separate field objects for:

- drug name;
- strength;
- dosage form;
- dose;
- route;
- frequency;
- duration;
- quantity;
- instructions.

Each field must be independently uncertain or verified. Do not place a whole-line `ILLEGIBLE` flag on a record whose individual fields contain populated values unless the schema explicitly explains which parts are unreadable.

### 7.4 Illustrative object (not extracted prescription content)

```json
{
  "schema_version": "med_rx_2",
  "page_id": "RX-01",
  "source": {
    "original_sha256": "<sha256>",
    "derivative_sha256": "<sha256>",
    "template_version": "<template-id>"
  },
  "medications": [
    {
      "line_id": "RX-01-L01",
      "raw_line_text": {
        "value": "<transcription candidate>",
        "status": "NEEDS_REVIEW",
        "source_bbox": [0, 0, 0, 0],
        "crop_id": "RX-01-L01-C01"
      },
      "fields": {
        "drug_name": {"raw_text": "<candidate>", "normalized_value": null, "status": "NEEDS_REVIEW"},
        "strength": {"raw_text": null, "normalized_value": null, "status": "NOT_DETECTED"},
        "form": {"raw_text": null, "normalized_value": null, "status": "NOT_DETECTED"},
        "dose": {"raw_text": null, "normalized_value": null, "status": "NOT_DETECTED"},
        "route": {"raw_text": null, "normalized_value": null, "status": "NOT_DETECTED"},
        "frequency": {"raw_text": null, "normalized_value": null, "status": "NOT_DETECTED"},
        "duration": {"raw_text": null, "normalized_value": null, "status": "NOT_DETECTED"},
        "quantity": {"raw_text": null, "normalized_value": null, "status": "NOT_DETECTED"},
        "instructions": {"raw_text": null, "normalized_value": null, "status": "NOT_DETECTED"}
      },
      "human_verification": "PENDING"
    }
  ]
}
```

This is a schema example only. It is not a transcription or interpretation of any uploaded prescription.

---

## 8. Next-round work packages

The current protocol's four workstreams should be retained but refined. The order below adds explicit prerequisites and deliverables.

### P0 — Incident containment and owner disposition

**Goal:** Establish the permitted handling boundary before further patient-content processing.

Tasks:

- preserve the current package and its checksums unchanged;
- keep incident evidence separate from the canonical clean-lineage candidate;
- obtain owner disposition of the hosted-route incident;
- confirm the approved local processing route;
- confirm identity-field boxes and permitted masked representation;
- designate the independent human reviewer;
- handle any credential rotation required by the incident record.

**Completion evidence:** owner decision record and approved processing boundary.

### P1 — Manifest and derivative-lineage repair

**Goal:** Make every source and derivative reproducible.

Tasks:

- reconcile the missing PNG versus delivered JPEG preview discrepancy;
- decide which derivative format is canonical for the next run;
- generate a manifest for every actual file;
- link each derivative to its parent original hash;
- record format, dimensions, byte count, encoding settings, and SHA-256;
- validate all references in the JSON against actual manifest entries.

**Completion evidence:** one-to-one source/derivative manifest; zero missing references.

### P2 — Template registration and segmentation

**Goal:** Separate static printed layout from dynamic handwritten content.

Tasks:

- implement deterministic template alignment;
- create section and field coordinates;
- detect checkbox regions and label regions independently;
- segment prescription rows into stable medication line IDs;
- detect the review-date and signature zones;
- add unit tests for page shifts, skew, contrast changes, and template drift.

**Completion evidence:** annotated region overlays and deterministic self-tests for all five pages.

### P3 — Human reference set

**Goal:** Establish independent ground truth before model tuning.

Tasks:

- create a transcription form for the five pages;
- obtain two independent reviewers for transcription;
- route medication-field disagreements to the designated qualified adjudicator;
- preserve uncertain/illegible decisions instead of guessing;
- store reference labels separately from model output;
- record reviewer and adjudication metadata locally.

**Completion evidence:** reviewer-approved reference set with disagreement log.

### P4 — Local recognition and spatial reconstruction

**Goal:** Generate candidate transcriptions with traceable evidence.

Tasks:

- run recognition on approved local crops, not unsegmented whole-page text alone;
- preserve multiple candidates for ambiguous handwriting;
- reconstruct medication line membership from spatial layout;
- parse fields without automatic clinical completion;
- separate printed checkbox labels from selected-state detection;
- add signature and review-date region detection.

**Completion evidence:** versioned candidate JSON with a source crop/bounding box for every candidate field.

### P5 — Independent evaluation and packaging

**Goal:** Decide whether the new iteration improves over the baseline.

Tasks:

- compare predictions to the human reference set;
- calculate CER/WER and field-level accuracy;
- calculate checkbox precision/recall/F1;
- calculate bounding-box IoU;
- run schema, orphan-reference, provenance, and privacy QA;
- package results without mixing incident, experimental, and canonical lineage.

**Completion evidence:** reproducible evaluation report, mechanical receipts, privacy receipts, reviewer receipts, and manifest.

---

## 9. Acceptance gates for the next iteration

These are proposed engineering acceptance conditions. They are **not** claims that the present package has passed them.

| Gate | Required condition |
|---|---|
| Source integrity | 5/5 original hashes match; originals remain unchanged |
| Derivative lineage | Every delivered derivative has a manifest entry and exactly one declared parent |
| JSON referential integrity | Zero orphan medication/uncertainty references; zero duplicate line IDs |
| Schema validity | All records pass the versioned JSON Schema |
| Spatial traceability | Every extracted field has a page ID, crop ID, and source bounding box |
| Printed/handwritten separation | Printed labels are not automatically emitted as patient-specific selected values |
| Checkbox state | Every detected checkbox has `SELECTED`, `NOT_SELECTED`, or `UNCERTAIN` plus source coordinates |
| Medication field safety | Every critical medication field is independently reviewed before any accepted clinical export |
| Uncertainty preservation | Blank, not detected, illegible, partial, unreviewed, and verified are distinct states |
| Signature/review detection | Positive and negative cases are measured against human-reviewed labels; no blanket `False` default |
| Gold provenance | Gold labels are independently human-produced and adjudicated; no model-derived pseudo-gold |
| Privacy | Owner-approved masks are reviewed visually on 5/5 pages; no external or hosted patient-content processing without authorization |
| Reproducibility | Run ID, code/version, model digest, configuration, source hashes, and output hashes are recorded |
| Release authorization | Separate owner approval after technical and privacy gates |

Do not invent a target CER/WER threshold before the human reference set exists. First establish a reproducible baseline; then set acceptance thresholds based on the intended use and risk. Regardless of aggregate OCR scores, critical medication fields require human verification before clinical use or release.

---

## 10. What to retain, rebuild, and avoid

### Retain

- original images and original-image hash manifest;
- archive and extraction files as historical experimental evidence;
- existing run metadata as evidence of what was recorded;
- versioned protocol and explicit lineage separation;
- local OCR experiments as a baseline, not as verified truth.

### Rebuild

- derivative manifest and image lineage;
- template registration and region segmentation;
- handwriting line segmentation;
- medication field reconstruction;
- checkbox selected-state extraction;
- field-level uncertainty and provenance;
- signature and review-date detection;
- independent human-reference evaluation.

### Avoid

- another general-purpose prompt-only iteration before fixing the page representation;
- normalizing uncertain handwriting into a known drug name;
- scoring against model-produced pseudo-gold;
- using printed template options as patient diagnoses or selected investigations;
- flattening the complete prescription into one semicolon-separated string;
- treating EXIF removal as visual de-identification;
- merging this incident package with a separate clean-lineage candidate;
- claiming a new OCR run when the ZIP, protocol, JSON, and TXT hashes have not changed.

---

## 11. Final engineering decision

MED-RX-05 is a readable, checksum-verifiable experimental evidence package. It is **not** a verified medical dataset and is not a release candidate.

The main limitation is the representation of the page. The system currently turns handwritten form images into text and loosely structured fields without preserving enough spatial evidence to prove which visual marks produced each value.

The next iteration should therefore prioritize:

1. privacy incident disposition and approved local-only handling;
2. exact source/derivative lineage;
3. template registration and printed/handwritten/checkbox segmentation;
4. medication line reconstruction with field-level provenance;
5. independent human gold and field-level evaluation.

**Do not start by replacing Qwen or merely increasing prompt complexity. Fix the document representation and evaluation loop first.** Once that foundation is correct, model comparisons become meaningful and measurable.

---

## Appendix A — Verified file-integrity values

### ZIP archive

- Members: 18
- CRC test: passed (`ZipFile.testzip()` returned no failing member)
- SHA-256: `3c072e4094bd97c16fb4413d13c0b4ed3279aa7ae9a248edad0dc33de290bf16`

All three ZIP uploads had this same SHA-256 value.

### Standalone protocol and JSON

| File | Bytes | SHA-256 |
|---|---:|---|
| `PROTOCOL_v5.1(1).md` | 14,379 | `6a9c0127ba0777661b9145cd4c9008fc3232b4477ab55660b36c5829bd414ef7` |
| `RX_STRUCTURED_ALL_5.json` | 23,047 | `1f0a0eb6f8f40967b9e06c3dcbfcb05a9cbf71afb6334d374f0e888c70784ba4` |

Both files are byte-identical to their archive copies.

### TXT extraction files

| File | Bytes | SHA-256 |
|---|---:|---|
| `RX-01.txt` | 545 | `8b223d6ac87a4590d0d35b43d3f3a77e6afbf55a7dcf7a70151b77d63c476f24` |
| `RX-02.txt` | 756 | `50747cdb69690a0e086d4bac46b10aca199a1da8c9ed1b1643d8fd8c6ed1bb83` |
| `RX-03.txt` | 652 | `618171ced9f6c87e19c7905dfcde7d5dbe82b3c9e1676c614be2c69c760a0f79` |
| `RX-04.txt` | 550 | `6515e407891b2da74ac2a88da0c3245275bd164246d744310f39f566cb4c9b14` |
| `RX-05.txt` | 678 | `db735134aebe62a5ee06af4aecbc74e6c6da7bac7e0ed3e70e4d22d264e84e01` |

All five values match the protocol's listed byte counts and SHA-256 values.

### Original-image hashes

| Original image | SHA-256 |
|---|---|
| `IMG-20261215-WA0002.jpg` | `0888ff8266ba11c71fb6f7115bbe6c47e44bd4e5553f4493c8cc16abdf7ad259` |
| `IMG-20261215-WA0003.jpg` | `4638a42921b35730612848e11222fcd935d781f72a6da4e4dacaf40b2c3c00ab` |
| `IMG-20261215-WA0004.jpg` | `c4de5784387a8b4605118116a77e533782c396eea7ae332b39a9925f3fbc4c99` |
| `IMG-20261215-WA0005.jpg` | `ce1d82786214b6a5923f92d3191ddd216da667c5abd6b6759da4cea1769b93d1` |
| `IMG-20261215-WA0006.jpg` | `ac608224761279783b4dbcf59efa74dd7d1eccefaf6ce0efc3ddc715119c6e77` |

All five values match `originals/SHA256_MANIFEST.txt` and the corresponding archived original images.

---

**End of report.**
