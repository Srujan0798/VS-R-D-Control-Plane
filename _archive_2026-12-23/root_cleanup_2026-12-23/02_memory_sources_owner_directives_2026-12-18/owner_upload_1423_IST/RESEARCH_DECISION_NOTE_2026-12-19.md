# RESEARCH DECISION NOTE — 19 DECEMBER 2026

## ZEE Theme A

| Candidate | Fit to requirement | What to benchmark | Decision rule |
|---|---|---|---|
| ContextGem | Typed extraction for text, numbers, dates, booleans and JSON; maps facts back to source paragraphs/sentences. Its recent Docling integration carries page numbers and source-item bounding boxes in paragraph metadata. | Exact 14-field contract test, type validity, `NOT_PRESENT` handling, paragraph/page provenance, coordinate completeness, cost/latency, parser loss | Integrate only if same-corpus benchmark improves both values and source evidence; validate current API/version and migration changes first |
| LexNLP | Legal-aware segmentation and facts for amounts, dates/durations, entities and citations | Clause/heading segmentation, date/amount/condition precision/recall, false positives, provenance join to PDF blocks | Use as a complementary classical feature extractor, not as a replacement for OCR/PDF geometry |
| OpenContracts | MIT-licensed open document-intelligence application/platform with parsing and extraction workflows | Ingestion/annotation usability, parser lineage, extraction adapter effort, deployability, security, operating cost | Use only where platform features reduce integration effort; platform popularity is not accuracy proof |

Theme A's minimum output contract remains: field key + typed value + state + document/version + page + bounding box or exact source span + supporting quote + confidence/uncertainty + validation state. ContextGem paragraph references should be joined to parser geometry, not treated as coordinates by assumption.

## Medical RX-05 image restoration

The five-page target is local removal of patient-specific ink while preserving the paper and the entire non-target page. Test cheap/local approaches first and compare at full page and 100% crops. DocWaveDiff is particularly relevant because its WACV 2026 paper evaluates document inpainting and handwriting removal; however its official repository declares its licence “coming soon”, so do not ship commercially before rights clarification. LaMa is a strong general inpainting baseline, but verify pretrained-weight licence separately from the repository code.

## References

- ContextGem: https://contextgem.dev/ ; https://github.com/shcherbak-ai/contextgem
- ContextGem release showing Docling page/bounding-box support: https://github.com/shcherbak-ai/contextgem/releases
- LexNLP: https://publicdocs.contraxsuite.com/lexnlp/about.html
- OpenContracts: https://github.com/Open-Source-Legal/OpenContracts
- DocWaveDiff paper: https://openaccess.thecvf.com/content/WACV2026/papers/Marulli_DocWaveDiff_A_Predict-and-Refine_approach_for_Document_Image_Enhancement_with_Wavelet_WACV_2026_paper.pdf
- DocWaveDiff licence status: https://github.com/miccunifi/DocWaveDiff
- LaMa code licence: https://github.com/advimman/lama/blob/main/LICENSE
- LaMa pretrained-weight clarification thread: https://github.com/advimman/lama/issues/366
