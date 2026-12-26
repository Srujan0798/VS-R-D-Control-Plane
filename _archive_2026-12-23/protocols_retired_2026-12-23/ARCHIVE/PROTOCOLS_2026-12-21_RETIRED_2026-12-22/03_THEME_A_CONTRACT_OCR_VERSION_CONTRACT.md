# THEME A — CONTRACT OCR / ATTRIBUTE EXTRACTION
## Product Version Contract | Stakeholder-Aligned Acceptance

**Project:** ZEE Theme A  
**Outcome:** Upload a contract, extract relevant attributes and values, and show the exact evidence location in the source PDF so a reviewer can verify each result. This contract is based on the previously recorded Nilesh requirement; new Vinay call requirements must be added only after the recording is transcribed/reviewed.

## User journey
1. User uploads a supported contract PDF.
2. System validates file type, size, readability and page count; reports actionable errors.
3. System extracts text/layout and identifies the configured attribute schema.
4. Each output attribute has a value, status, confidence/evidence metadata and source reference.
5. Results appear in a usable attribute/value view.
6. Selecting an attribute/value opens the source PDF at the exact page and highlights or clearly marks the source region on the right-side viewer.
7. Reviewer can verify, correct or flag an extraction; corrections are stored with source and version lineage if supported by the existing product contract.
8. Export or downstream API output preserves attribute values and provenance.

## Required provenance record
At minimum, each extracted field should carry:
- document ID and immutable document version/hash;
- page number;
- source text snippet;
- bounding box/region coordinates when available;
- extraction method/model/version;
- confidence or uncertainty status, where meaningful;
- normalized value and raw source value;
- traceable relation between displayed result and source evidence.

If exact coordinates are not available for a field, do not fabricate a highlight. Provide page + quote/snippet and mark the locator as bounded/partial.

## Acceptance gates
- [ ] Upload-to-results works on supported real PDFs.
- [ ] Attribute schema is explicit and versioned.
- [ ] Values are not hallucinated when absent or unreadable; status distinguishes missing, uncertain and unreadable.
- [ ] Every displayed field has a provenance record or explicit “source not located” state.
- [ ] Clicking evidence opens the correct PDF page.
- [ ] Highlight/region matches the cited source where coordinate evidence exists.
- [ ] Right-side source viewer works on realistic multi-page documents.
- [ ] Failure cases: malformed PDF, scanned-only PDF, OCR failure, unsupported field, duplicate upload, timeout, large file, partial extraction.
- [ ] Regression set and expected outputs are versioned.
- [ ] Quality claims use a human-reviewed gold set and clearly defined metrics; no unsupported “90%/top-tier” assertion.
- [ ] Demo can be run from clean setup by a reviewer without developer-only hidden steps.

## L0 version deliverable
A runnable integrated app/API, frontend flow, extraction and provenance pipeline, test data/report, reproducible launch instructions, demo contract and known limitations. Research, screenshots of a mock, or a backend-only result do not satisfy the end-to-end contract.
