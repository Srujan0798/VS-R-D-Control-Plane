# Backlog

The live work list, built from Vinay's ledger rows (RR-L01 to RR-L09) and the Vault Stack packets. One row per lane. The boss keeps a lane running on every open row it can. Status: OPEN, RUNNING, VERIFY, DONE, BLOCKED. Worker caps: NVIDIA at most 2 at once; otherwise the MiniMax coding plan, and the GLM coding plan for review.

| Lane | Ledger row | What | Model | Status | Output |
|---|---|---|---|---|---|
| E10b | RR-L09 | Engine v9: the Maruti and Asian Paints fixes, the missing-cell guard | MiniMax CP | DONE (verified, frozen v9, ecc9e45) | experiment/RESULTS.generalize-v9.2026-12-02.md |
| B1b | RR-L09 | Within-question pairs, and the looser-key re-score of B1 | NVIDIA | DONE (verified by re-run: L2 0.409 strict, 0.455 loose) | experiment/RESULTS.peer-protocol-b.2026-12-03.md |
| P3a | RR-L09 | The 12-company benchmark: pick by the registered rule, list, download, freeze keys (no engine run) | NVIDIA | RUNNING (download on disk 3 Dec 17:50: manifest 3194 files, 0 missing; keys not frozen) | private/datasets/issuers-20261203/MANIFEST.tsv, experiment/keys/ |
| P3b | RR-L09 | The 12-company benchmark run on the frozen engine, with the test plan first | after E10b and P3a | OPEN | experiment/RESULTS.accuracy-benchmark-12.*.md |
| A3 | RR-003 | Hack7 adoption: core 0.1.0 installed and sealed by the boss; our adapter harness/hack7/adapters/rag_rl and our gate_items.json | MiniMax CP, fallback NVIDIA, GLM CP | DONE (gate 15 of 15 re-run by the boss; return written 3 Dec 14:25) | harness/hack7/adapters/rag_rl/, private/audit/RR-2026-12-03-003/gate/ |
| F1b | RR-L01 | The faithful ARI run with the Ettin student, test plan first | NVIDIA, fallback MiniMax CP, GLM CP | RUNNING as F1b3 (F1b2 session lost 3 Dec; bm25 stage done, a3 crashed, runner fix to be disclosed in an AMEND note) | experiment/RESULTS.ari-faithful.*.md |
| T3 | RR-L05 | Measured timing on all rooms, projected to 10,000 documents | quiet machine | OPEN | experiment/RESULTS.timing3.*.md |
| T4 | RR-L05 | A TOC-first ranking arm (STAIR style, no model) against index-first and BM25 | MiniMax CP | DONE (verified by re-run 3 Dec; TOC arm equals BM25, 3 of 230 and 0 of 292 filings have a TOC) | experiment/RESULTS.toc-first.*.md |
| W1 | RR-L04, RR-L06, RR-L02 | The mental-model note, the professor note update and the app interface proposal, as drafts for Srujan | GLM CP | DONE (three drafts on disk, for Srujan) | reports/mental-model-2026-12-03.md, reports/findings-for-professor-DRAFT-2026-12-03.md, reports/PROPOSAL.app-interface-2026-12-03.md |
| R4 | RR-L07, RR-L08 | Summaries of the two LinkedIn posts, if they can be read without a login | MiniMax CP | DONE (both read, no GAP) | research_notes/linkedin-posts-2026-12-03.md |
| E9 | RR-L05 note | The per-figure timeline and citation ids (v10) | MiniMax CP | DONE (verified, frozen v10, aac13c6) | experiment/RESULTS.generalize-v10.*.md |
| D7 | RR-L10, RR-L11 | The ACL-leak experiment or design card; the certify-figures audit of the engine output and the benchmark | NVIDIA | DONE (verified by re-run 3 Dec; LEAK NOT DEMONSTRATED; 36 of 64 bound figures carry all five parts) | experiment/DESIGN.acl-leak.2026-12-03.md, experiment/AUDIT.certify-figures.2026-12-03.md |
| L12 | RR-L12, RR-L13 | The 3 Dec 1:35pm question. The evening draft replaces the withdrawn six lines. | none | DONE (draft for Srujan, not sent) | reports/vinay-results-draft-2026-12-03.md |
| W3 | RR-L03, RR-L07 | One table of which method finds the evidence, from the result files only | none | DONE (draft for Srujan, not sent) | reports/method-table-2026-12-03.md |
| W4 | RR-L06 | The checklist mapped point by point from the frozen v10 outputs | none | DONE (draft for Srujan, not sent) | reports/checklist-map-2026-12-03.md |
