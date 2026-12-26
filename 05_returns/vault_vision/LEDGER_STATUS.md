# Vault Vision: status of every VINAY_LEDGER row, from South's disk

Audit date: 2026-12-03. Read-only. Source ledger: `01_portfolio/VINAY_LEDGER.md` (VV-L01..VV-L20).
Paths are relative to `/Users/srujansai/Desktop/South` unless they start with `/`.
Rule used: a status needs a real path, or it is GAP. Nothing is inferred. "PARTIAL" is not a status in the ledger, so a half-done row is IN-PROGRESS and the missing half is named.

## Scope

- Vault Vision / South rows: VV-L01 to VV-L20 (20 rows). All are assessed below.
- RAG-RL rows (RR-L01..RR-L09): OUT-OF-SCOPE for this file.
- Medical rows (MD-L01..MD-L03): OUT-OF-SCOPE for this file.
- Portfolio rows (PF-L01..PF-L06): not dispatched, OUT-OF-SCOPE.

## Summary count

- DONE (4): L02, L10, L14 (decision only; code still wired), L17 (compare part; GPU part is IN-PROGRESS).
- IN-PROGRESS (9): L01, L04, L05, L06, L08, L09, L15, L18, L20.
- NOT-STARTED (2): L07, L16.
- GAP (5): L03, L11, L12, L13, L19.
- Each row below carries its own evidence.

## Update 2026-12-04 (South lead; Hack7 blocks lead-verified, return `VV-2026-12-03-005_return.md`)

Deltas against the 2026-12-03 audit below; row texts left unchanged.

- **L02**: DONE — both papers read in full on 4 Dec 2026 (arXiv 2610.15373v1, 17 pp; arXiv 2611.16228v2, 14 pp) and both cards upgraded to PRIMARY with page cites (`harness/hack7/research/cards/tokenizer-expansion-indic.md`, `rl-indic-impact.md`, `INDEX.md`). Four evidence files written alongside them. Licence now verified from the PDF files themselves (4 Dec 23:33): both papers are CC-BY 4.0 in the PDF Info dictionary and XMP (`dc:rights`) — metadata only, zero licence words rendered on any page; the Evon v3.3 weights licence stays a Hugging Face model-card claim and is not provable from either PDF. Evidence: `evidence-licence-2610.15373.md`, `evidence-licence-2611.16228.md`, `evidence-licence-recheck-2026-12-04.md`.
- **L04, L05, L06**: decision rows drafted with file:line evidence and reopen conditions (`harness/hack7/decisions/VV-L04_L05_L06.md`); L04 REJECT, L05/L06 TRIAL — all "lead-draft, owner confirms". Stay IN-PROGRESS.
- **L07**: text side DONE — akshara NOT_WORTH_IT_ON_TEXT_EVIDENCE on Hindi, NO_LOSS on English (`harness/hack7/experiments/akshara/REPORT.md`); Vinay's arm + image side stay NOT-STARTED.
- **L08**: LlamaIndex, OpenDocRouter, Surya 2.5, LightOnOCR-2 carded (9 cards, confidence-graded); the X-data link was never supplied — that item stays GAP.
- **L10, L13, L16, L25**: jury drafts written, marked NOT SENT (`harness/hack7/drafts/`); they wait on the deck files and the owner's read. L12/L13 stay GAP (no deck on disk).
- **L21, L22, L23**: plans written (`harness/hack7/plans/`). **L23 gate SIGNED 4 Dec 2026** on Srujan's delegation (standing order 26): independent-writers validation >= 85%, GPU <= 6 h, profile 1,000 of the 2-lakh pages first, then the 300-page hand-checked set; 92% stays withdrawn (K-16); the earlier 87.39 Sarvam-parity proposal is superseded. No-GPU prep of the data order is DONE — see `L21_pilot_checklist.md`, `PROFILE_1000_JOB.md`, `TEST_SET_300_HANDCHECKED.md`: 1,000-page profile slice (sha `0b22fc1d…`) and 300-page test set (sha `ad11e845…`), rendered at 150 DPI, doc-disjoint, zero overlap with the probe/GT/EXAM/DEV/labelled pools. Pilot itself still needs CV.PILOT + the GPU box.
- **L24**: DONE (re-verified) — 76.10% and 62.84% reproduced byte-identically; R-LEAK re-measured at 85.5% (vs 78.9% in `20_SCORES.md`); safe wording and must-not-say list in `harness/hack7/analysis/L24/REPORT.md`.
- **L26**: analysis DONE — Urdu re-extract, Malayalam drop, Punjabi/Odia/Hindi/Bengali score-as-is (`harness/hack7/analysis/L26/REPORT.md`); the re-score itself stays blocked on the exam freeze.
- **L27**: 5 of 6 reds fixed — t2 fixed 4 Dec via the owner-approved one-line path fix (`verification.py:288` → `_archive/M2_LIVE_DEMO.md`; measured: targeted test PASS, suites 15 passed / 1 failed); t1 needs `level2/training_assets/v3/` restored (truly external, the only remaining red).
- **Core (not a ledger row)**: hack7 core 0.1.2 sealed, gate 16/16 (see `VV-2026-12-03-003_gate_return.md`, 4 Dec addendum).

## Rows

### VV-L01 (9 Sep): label the dataset we already have. IN-PROGRESS (preparation done; labelling itself waits on Vinay's hires)
- `harness/pre_lv5/data/LABEL_QUEUE.csv`: 4,331 queued pages (queue_id, path, language, script, ground-truth route).
- `harness/pre_lv5/data/LABELLING_GUIDE.md`: the transcription conventions per script.
- `harness/pre_lv5/call_2026-11-13/details/drafts/LABELING_SOP.md`: the SOP for Vinay's labelling team.
- Missing: no labelled output exists yet; the labelling is Vinay's to run (L18).

### VV-L02 (26 Sep): read the two papers (tokenizer expansion for Indic; RL's impact on Indic). DONE (closed 4 Dec 2026)
- The ledger gives only two lnkd.in links, no titles. I found no card, note or file that names either paper or cites those links (searched `harness/kb/cards/*.jsonl`, `docs/`, `harness/pre_lv5/research/`, `harness/hack7_phase0_2026-12-02/research_vv002/`). `grep` for `dJP3X6k4` and `lnkd.in` in those folders: no hit.
- Nearby, but not the same: `harness/pre_lv5/research/R4_TOKENS_DECODING.md` section 2 and 3 (tokenizer extension: IndicSuperTokenizer arXiv 2511.03237, BrahmicTokenizer arXiv 2605.29379, FOCUS, WECHSEL, ZeTT) and `harness/pre_lv5/research/R2_RECIPE.md` lines 51-54, 83-84 (GRPO/RLVR for OCR: olmOCR 2, LightOnOCR-2). None of these is "RL's impact on Indic".
- Kb cards: `harness/kb/cards/` holds 5 jsonl files (w1..w5). Only 10 lines mention Indic (OCR datasets, Surya, Sarvam bench). No tokenizer-expansion or RL-for-Indic card.
- Missing: the two papers have to be identified from the links, then read and carded.

**Closure, 4 Dec 2026 (South lead):** both papers identified, downloaded (the only two downloads this window) and read end to end.
- Tokenizer paper (arXiv 2610.15373v1, Gnani.AI, NeurIPS 2026 GlobalSouthAI workshop, 17 pp): vocab 131,072 -> 163,072; mean fertility 3.55 -> 2.18 = -38.6% **against the ORIGINAL tokenizer**, not against direct token addition (p.2; p.12 Table 10); MILU +12.9 and ARC-Challenge-Indic +13.0 (p.4 Table 1); MMLU -3.4, MMLU-Pro -9.4; 31.75B total / 3.31B active; ~1.27T CPT tokens; ~35,112 GPU-hours on 256 H200 (p.11 Table 8); latency and serving cost not measured (p.4; p.17).
- RL paper (arXiv 2611.16228v2, 14 pp): two parallel RL runs from one SFT initialization, not a two-phase pipeline (p.2 Fig. 1); Campaign A MATH +36.07 with XQuAD-Indic F1 -19.32, IndicQA F1 -8.64 and English-answer share 8.7% -> 91.7% (p.1; p.3; p.9 Table 3); Campaign B (unreleased) Indic recovery against MMLU-Pro -13.92 and LiveCodeBench -13.06 (p.4 Fig. 2); script compliance 95.1% -> 84.6% despite the added language reward (p.4; p.12); Latin-script reward premium +0.168, CI [0.149, 0.187] (p.11 Table 6); single seed, no reward term isolated (p.1; p.4).
- Cards corrected on the strength of the full text: "+11.8 MILU" -> +12.9; the RL card's "drops up to 11 points" -> no such figure, the printed maximum drop is 19.32 F1; "two-phase pipeline", "math-focused RL" and "Indic/English parity" removed as contradicted or absent; the LinkedIn-only serving-cost and voice-reply figures quarantined as post claims. Neither paper mentions OCR, so both cards label the OCR sections as our own inference.
- Evidence: `harness/hack7/research/cards/evidence-2610.15373.md`, `evidence-2611.16228.md`, `evidence-L02-caveats.md`, `evidence-L02-claim-audit.md`; index and grades in `harness/hack7/research/cards/INDEX.md`; status row in `harness/STATUS.log` (4 Dec 2026).
- Licences: neither PDF carries a licence line (searched licence/license/CC-BY/Creative Commons/copyright across all pages). Paper licences remain as first read from the arXiv listing pages (CC-BY 4.0, not re-verified); Evon v3.3 weights are Apache 2.0 with an inherited NVIDIA Nemotron Open Model License notice per the HF model card read 4 Dec 2026, also not re-verified this pass.
- Still open (not blockers for this row): the RL-INDIC run behind the recovery numbers was never released, so it cannot be tested; no number in either paper was independently re-run.

### VV-L03 (26 Sep): "we will beat this accuracy" (benchmark post). GAP
- No file records the post or a target number. `harness/pre_lv5/PLAN_V2_2026-11-13.md:143` says "No claim to beat Sarvam until the same rule is applied to our own exam."
- The exam itself exists: `harness/pre_lv5/data/EXAM_PROPOSAL_CLEAN.csv` (proposal, not frozen by the owner: GAP on a frozen manifest).
- Missing: the target figure and the frozen exam.

### VV-L04 (30 Sep-1 Oct): JEV-like classifier layer (language + which word); Laya as the open alternative. IN-PROGRESS (decision exists; no build)
- Decision rows: `docs/canon/04_DECISIONS.md:33` (D-U30 "Laya NOT used in model or project"), `:90` D-L1 (Laya not used: reads text, near-random on Indic: Hindi 0.100, Tamil 0.113), `:91` D-L2 (JEV not used: closed, hosted, paid), `:92` D-L3 (reopen path), `:93` D-L4 (Laya file-triager trial, advisory only).
- Evidence file named there: proto-31-w3-laya-jev-verdict.md.
- No row in `harness/kb/decisions.csv` (193 rows; they are about agent-harness recipes, none about JEV, Laya or an OCR classifier layer).
- `harness/pre_lv5/PLAN_V2_2026-11-13.md` does not mention JEV, Laya or a classifier layer.
- Missing: nothing in the Plan v2 era says whether Vinay's "classifier layer in between" is dropped or replaced (script ID by Unicode range, `docs/canon/24_OPS.md:520`).

### VV-L05 (1 Oct): DocLayout-YOLO then crop then IndicLID per block; fallback visual LID. IN-PROGRESS (decided against the AGPL part; replacement is planned)
- AGPL finding: `harness/pre_lv5/REPLY_TO_VINAY_2026-11-13.md:35` (DocLayout-YOLO depends on AGPL-3.0 Ultralytics code, unusable for closed SaaS).
- Replacement: `harness/pre_lv5/PLAN_V2_2026-11-13.md:53` (layout = PP-DocLayoutV3, Apache-2.0, card only). Licence folder: `harness/pre_lv5/licences/pp_doclayout_v3/` (CARD_README, CARD_API json, OWNER_ACCEPTED.txt, ABSENT.txt = no LICENSE file in the repo).
- IndicLID: `docs/canon/24_OPS.md:766` (RF-35: strong on text, weak on OCR-page evidence; ACCEPT with a caveat). `docs/canon/10_M1/07_PLAN.md:23`: the layout + language-detection bake-off is "dry run; NEVER measured".
- Layout-crop smoke run exists but failed: `harness/pre_lv5/smoke/BAKEOFF.md` column "paddle layout-crop CER (P1.9)" = 1.0000 (all rows error) for every language.
- Not in `harness/kb/decisions.csv`.
- Missing: a working layout-crop run; any per-block language ID measurement.

### VV-L06 (1 Oct): deep-feature font alignment (Noto / Sakal Bharati / gazette fonts); approach doc. IN-PROGRESS (code stub exists, blocked, never measured)
- Code: `product/m1/font_align.py` (FontAligner.align; three-font bank; alignment only).
- Status text: `docs/canon/10_M1/02_COMPONENTS.md:17` and `:48` (Stage 3 Deep-Feature Font Alignment = BLOCKED); `docs/canon/12_M3.md:85, 121`.
- Not in `harness/kb/decisions.csv` and not in Plan v2. No result file.
- Missing: any measurement of what it does to CER; a decision on whether it stays in the open-model plan.

### VV-L07 (6 Oct): fully deterministic akshara-mapping approach; Hindi + English; Vinay's vs Srujan's vs hybrid. NOT-STARTED (as an experiment); only the pieces exist
- I searched the repo for `akshara` (harness, docs, level2, product, kb, root canon files). No result file for a three-way experiment (Vinay vs ours vs hybrid) on Hindi + English exists. GAP for a result.
- What exists, none of it a result of this experiment:
  - `product/m1/akshara.py`: Unicode akshara split and compose; `docs/canon/10_M1/01_DESIGN.md:78, 131`: `split_unicode` LIVE (Bengali NFC round trip), `predict` BLOCKED (needs weights).
  - `docs/canon/10_M1/03_DATA.md:47`: glyph bank "build from per-language character matrix (Unicode ranges + akshara templates)", "Step 1, no model run" (a plan line, not a result).
  - `harness/pre_lv5/research/R4_TOKENS_DECODING.md:43-55`: akshara-level constrained decoding research; "Expected effect: UNVERIFIED. No study reports a CER gain"; Plan v2 line 39 ships it first as an output flag, not a hard mask.
  - `harness/pre_lv5/PLAN_V2_2026-11-13.md:39`: same.
- Missing: the Hindi + English test set choice, the three approaches, and any run. The "plan them in OpenCode" step: no plan file found.

### VV-L08 (2-14 Oct): data and method links (X, LlamaIndex agentic OCR, LightOn, Datalab/Surya). IN-PROGRESS (partly covered)
- LightOn: `harness/pre_lv5/research/R1_LICENCE_LINEAGE.md:91` (LightOnOCR-3 PASS licence, no Indic) and `R2_RECIPE.md:54`.
- Surya: `harness/kb/cards/w5.jsonl` card `w5-card-surya` (MIT claim).
- Datalab/Surya posts and the LlamaIndex agentic OCR link: no card found. The "X (more data)" link: not identifiable from the ledger.
- Missing: card or one-line disposition per link. `docs/knowledge/05_RESEARCH/` was not exhaustively read.

### VV-L09 (15-16 Oct): methodology doc; revised architecture. IN-PROGRESS (docs exist on South; the Google docs are outside the repo)
- Architecture on disk: `docs/canon/10_M1/01_DESIGN.md`, `docs/canon/10_M1.md`, `docs/canon/12_M3.md`.
- The 16 Oct revised architecture was folded into the canon; the Google doc and Drive file named in the ledger were not opened (outside South).
- Missing: a cross-check of the Google docs against the canon.

### VV-L10 (28 Oct): annotation samples and a clear annotation method. DONE
- `harness/pre_lv5/call_2026-11-13/details/drafts/LABELING_SAMPLES/` (SAMPLES.md, labels/, pages/) and `LABELING_SAMPLES.zip`: three filled examples (Hindi, Bengali, English).
- `harness/pre_lv5/call_2026-11-13/details/drafts/LABELING_SOP.md`: the method.
- Not sent (README of drafts says NOT SENT). Done on disk, not delivered.

### VV-L11 (28 Oct): names VaultVision (M1), VisionAlpha (M2); the "Vault" naming. GAP
- The names appear in 8 files under `harness/pre_lv5/` (for example `PLAN_V2_2026-11-13.md`, `REPLY_TO_VINAY_2026-11-13.md`, `CALL_2026-11-11_VINAY.md`, `call_2026-11-13/details/CALL_DECISIONS.md`) but no file records a naming decision or a rename plan. `docs/canon/` uses M0/M1/M2/M3, not these names.
- Missing: a decision row (owner's call whether to adopt them in docs).

### VV-L12 (4 Nov): deck: add Bodhan to the benchmark table; state the plan to beat Sarvam and the target accuracy. GAP (deck not on South's disk)
- No deck file in the South repo root or harness (searched for deck/pptx/pdf at depth 3). Related facts: `docs/canon/20_SCORES.md:17-18` has "Bodhan, published (vendor table) 84.94" and "Ours (Bodhan IndicOCR, crop-level harness) 82.93 [Bodhan-era, retired reference]".
- The 5 Nov decision to drop Bodhan (VV-L14) overtakes the ask in part.
- Missing: the deck itself, and a target accuracy.

### VV-L13 (4 Nov): slides: heading carries the message; real sample outputs. GAP
- No deck on disk; `harness/pre_lv5/REPLY_TO_VINAY_2026-11-13.docx` and `.md` and `strategy after removing bodhan.docx` (repo root) are documents, not slides. Lessons recorded in memory only (not a South file).
- Missing: the deck to apply the rule to.

### VV-L14 (5 Nov): ditch Bodhan; build on a fully open-source model. DONE as a decision; the code is still wired (see the Bodhan code section)
- Decision on disk: `harness/pre_lv5/PLAN_V2_2026-11-13.md:13` (rebuild the design on Apache parents instead of using Bodhan's weights); `harness/pre_lv5/research/R1_LICENCE_LINEAGE.md:75-87` (Bodhan weights FAIL; recipe parents PASS); `harness/hack7_phase0_2026-12-02/research_vv002/R2_licences.md:15` (the licence does not forbid selling outright; what blocks is the approval-to-host and share-alike terms).
- Code state: see "Bodhan code state" below. Bodhan is still imported on live product paths.

### VV-L15 (11 Nov): base on open models with an Indic tokenizer; best-model options report. IN-PROGRESS
- Options report: `harness/hack7_phase0_2026-12-02/research_vv002/R3_candidates.md` (180 lines); `harness/pre_lv5/research/R1_LICENCE_LINEAGE.md` (licence/lineage verdict per model: Qwen3.5-0.8B PASS, Qwen3-VL-4B PASS, PaddleOCR-VL-1.6 PASS, Sarvam-30B tokenizer PASS with a paper-trail gap).
- Tokenizer work: `harness/pre_lv5/tokenizer/TOKENIZER_COVERAGE.md` and `TOKENIZER_COVERAGE_B.md`; `research/R4_TOKENS_DECODING.md`; `program/BLOCKS.md:507` asks for `tokenizer/TOKENS_TO_ADD.txt` (the file is not in `harness/pre_lv5/tokenizer/`: GAP).
- Base choice: not made. The learnability pilot is written, not run: `harness/pre_lv5/program/out/P3_5_PILOT.md` ("GPU run waits for the owner"); `harness/pre_lv5/train/pilot/results/` is empty; `harness/pre_lv5/program/state/CV.PILOT.waiting` exists.

### VV-L16 (11 Nov): 2-3 winter interns for the OCR roles. NOT-STARTED on South's side
- Only trace: `harness/pre_lv5/REPLY_TO_VINAY_2026-11-13.md:72` asks whether his interns can type text for about 7,000 pages. No role description for interns exists. This is Vinay's hiring; the owner decides whether South supplies anything.

### VV-L17 (12 Nov): develop first, then sell; use the Vaultstack GPU; compare with Vinay's plan doc. DONE (compare) / IN-PROGRESS (GPU)
- Compare: `harness/pre_lv5/research/VINAY_STRATEGY_2026-11-13.txt` and `.body.txt` (Vinay's plan text) vs `harness/pre_lv5/PLAN_V2_2026-11-13.md` (lines 13-39 take his architecture and mark contradictions); `strategy after removing bodhan.docx` at the repo root.
- GPU: scripts only, `harness/pre_lv5/vaultstack/` (setup.sh, pilot.sh, run_model.sh, README); smoke results of three bases on the box: `harness/pre_lv5/smoke/results/*_vaultstack.jsonl`. No training run (see VV-L15).

### VV-L18 (13 Nov): the five answers. IN-PROGRESS (record done, deliverables drafted, not sent)
1. Hackathon data is ours: recorded in `harness/hack7/evidence/OWNER_ANSWERS_2026-11-13.md` item 1 and `call_2026-11-13/details/CALL_DECISIONS.md`. The written terms file was not verified (CALL_DECISIONS says so). Licence table: `harness/pre_lv5/C1_DATA_LICENCES.md`.
2. 2-lakh pages usable: recorded (same files). No data move yet: GAP on the box (VV-L19).
3. A non-Chinese base: GAP as a choice. Candidates on paper only: `harness/pre_lv5/research/R1_LICENCE_LINEAGE.md:91-119` (LightOnOCR-3 France, Granite-Docling IBM, Nemotron-3.5-Parse NVIDIA = NEEDS OWNER, Florence-2). No Mistral model assessed; no non-Chinese base in Plan v2's pilot (Qwen, Paddle, Qwen3-VL are all Chinese).
4. Compute write-up for his CTO: `harness/pre_lv5/call_2026-11-13/details/drafts/DISK_NOTE.md` (636 bytes) and the control plane draft `05_returns/vault_vision/drafts_for_srujan/COMPUTE_WRITEUP_DRAFT.md`. Not sent.
5. Labelling SOP + samples + recording: `drafts/LABELING_SOP.md`, `LABELING_SAMPLES/`, `LABELING_SAMPLES.zip`, `LABELING_RECORDING/labelling_demo.mp4`. Not sent. `drafts/CHECK_BEFORE_SEND.md` is the pre-send check.

### VV-L19 (13 Nov): Vinay sets up the 2-lakh data on his system. GAP
- No file shows the data on his system or a GPU run using it. The Vaultstack scripts exist (`harness/pre_lv5/vaultstack/`), and the disk note is unsent. No reply from Vinay on disk.

### VV-L20 (29 Nov): OCR continues; watch Indic encoder releases; how Bodhan was built on Qwen VLM. IN-PROGRESS
- Pause not lifted: `harness/pre_lv5/program/state/OCR_PAUSED` ("paused 2026-11-13 23:29 IST", owner order).
- Encoder releases: `harness/hack7_phase0_2026-12-02/research_vv002/R4_indic_landscape.md` (dated 2026-12-02; whether Vinay's "Tarbam" is Sarvam: unconfirmed, medium-high).
- Bodhan build: `harness/pre_lv5/research/R4_TOKENS_DECODING.md:12` (grafting UNVERIFIED; card says only "IndicBlockOCR uses the Sarvam-30B tokenizer" on Qwen3.5-0.8B) and `PLAN_V2` line 13.

## Bodhan code state (VV-L14 check)

Module: `product/recognizers/bodhan_indic_ocr.py`. Its own top imports are standard library plus `.constants` only (lines 21-32), so moving it raises ImportError only where it is imported by name. `level2/models_bodhan/` (weights) exists on disk.

Importers, with line numbers (all in `product/`):
- `product/recognizers/dispatcher.py:129`: `from . import bodhan_indic_ocr` inside the crops branch, NOT in try/except. The calls at 131-132 are wrapped (`try/except Exception` at 131-140), the import is not. Moving the module would raise ImportError here and break the crops path when no METER_CROP_ENGINE route has already returned.
- `product/recognizers/dispatcher.py:182`: `from . import bodhan_indic_ocr` in the pages path, NOT in try/except (the call at 185 is wrapped). It would break the pages path.
- `product/recognizers/picker_recognizer.py:29`: top-level `from . import bodhan_indic_ocr`, NOT guarded. The dispatcher imports `picker_recognizer` at line 111 outside any try (only when METER_PICKER is set, line 110). Would break that opt-in path.
- `product/recognizers/m2_parseq_recognizer.py:206`: `from . import bodhan_indic_ocr, picker` inside `recognize_r2`, NOT in try/except. The use at 219-221 is in a try. The default crop engine is `m2_parseq` (dispatcher line 62-64) and `recognize_r2` is used for `METER_CROP_ENGINE=m2_r2`; `recognize_final` and `recognize` may reach other code (not traced). Would break the R2 path.
- `product/m1/hypotheses.py:130` and `:269`: `from product.recognizers import bodhan_indic_ocr as _bod` inside `try/except Exception` that returns a "blocked" ReaderResult with a note. Safe: a move degrades to "blocked", no crash.
- `product/cli.py`: no import. Lines 61-96 only compare the label strings `"bodhan_stub"` and `"bodhan_indic_ocr_page"` in block dicts. Safe.
- `product/recognizers/bodhan_stub.py` (a separate stub module; imported by dispatcher line 205 and `__init__.py`) is not part of this check.
- Tests and scripts that import it by name: `level2/tests/test_meter.py:760`, plus scripts such as `scripts/m1_third_engine_bodhan.py`, `scripts/bodhan_local_bench_271.py`, `scripts/gpu/bodhan_5344_cuda.py` (not guarded; would fail).

Answer: moving the module would break the product at dispatcher.py:129, :182, picker_recognizer.py:29 and m2_parseq_recognizer.py:206. It would NOT break `m1/hypotheses.py` (guarded) or `cli.py`. A shim file at the old path, or wrapping those four imports in try/except, is the smallest safe change (not made here: read-only audit).

Note: `product/bodhan_recognizer.py` also exists at the product root with a hardcoded `/Users/srujansai/Desktop/South/level2/models_bodhan` path (line 15); it is not imported by the files above.

## Bake-off evidence (VV-L15 / L18 / L20)

Licence evidence:
- `harness/pre_lv5/research/R1_LICENCE_LINEAGE.md`: verdicts per model (lines 9-87, 91-114).
- `harness/pre_lv5/program/out/P3_0_LINEAGE.md`: upstream-part licence check; "paddle: not namable yet (1 ABSENT)", "qwen3vl: not namable yet (1 ABSENT, 1 UNKNOWN)", "qianfan: fails gate 0".
- `harness/pre_lv5/licences/LINEAGE.csv` and per-model folders (qwen35, qwen3vl, paddle, pp_doclayout_v3, qianfan, deepseek2, dots/GATE0.md).
- `harness/hack7_phase0_2026-12-02/research_vv002/R2_licences.md` (Bodhan and Qwen, primary sources).

Score evidence:
- `harness/pre_lv5/smoke/BAKEOFF.md`: G6 smoke, 334 pages, 23 languages. Three bases measured on Vaultstack, whole page: paddle, qwen3vl, qwen35 (334 rows each). Example mean CER: English 0.0927 / 0.0794 / 0.1173; Hindi 0.3337 / 0.3090 / 0.3878; Bengali 0.8456 / 0.6599 / 0.8321 (paddle / qwen3vl / qwen35). Only English reaches READ in the rows I read; Hindi and Bengali are GAP under the fixed rule.
- Layout-crop: all rows error (CER 1.0000), so no crop result.
- Raw: `harness/pre_lv5/smoke/results/{paddle,qwen3vl,qwen35,qianfan}_vaultstack.jsonl`. deepseek2 and dots only have `.bad_*` files (failed runs).
- Corruption caveat: `harness/pre_lv5/data/GT_CORRUPTION.csv` marks only 122 of 334 smoke rows as clean reference; the BAKEOFF "all pages" column is the verdict of record.
- Learnability pilot (the real base-choice test): written, NOT run (`harness/pre_lv5/program/out/P3_5_PILOT.md`; empty `harness/pre_lv5/train/pilot/results/`).
- No score evidence for any non-Chinese candidate.

## Conflicts and surprises (reported, not resolved)

1. Qwen3-VL-4B and PaddleOCR-VL licences: R1 says PASS, P3.0 says "not namable yet" (missing licence file for Qwen3-VL-4B; PP-DocLayoutV3 has no LICENSE file). They measure different things (card tag versus licence file) but both sit in the owner's paper trail.
2. The OCR pause: `harness/pre_lv5/program/state/OCR_PAUSED` is still in place. `OWNER_ANSWERS_2026-11-13.md` says Vinay's own pause was two to three days and that on 28-29 Nov he said work continues. Lifting it is the owner's call; nothing in South says it was lifted.
3. Non-Chinese base: Vinay asked for at least one on 13 Nov. Plan v2's pilot has Qwen3.5-0.8B, PaddleOCR-VL-1.6 and Qwen3-VL-4B, all from Chinese labs. The Sarvam-30B tokenizer is Indian but the model is not a base candidate. No Mistral assessment exists.
4. Bodhan is "ditched" (VV-L14) yet it is still on the live product paths (dispatcher, picker, m2 R2) and `docs/canon/20_SCORES.md` still has Bodhan-era rows tagged "retired reference". Also `bodhan_indic_ocr_page` is stamped `handwritten=True` for every block (dispatcher.py:197).
5. Laya/JEV: `docs/canon/04_DECISIONS.md` rules both out (30 Sep), but Vinay's 30 Sep-1 Oct asks keep Laya as the open alternative. The decision rows predate his request by a day and carry a reopen condition (D-L3), not a rejection of the request.
6. Memory index says "the licence blocks selling" about Bodhan; R2 (research_vv002) says the licence grants the right to sell and the block is approval-to-host and share-alike. The ledger/owner-answers file already corrects this.
7. `program/BLOCKS.md:507` demands `harness/pre_lv5/tokenizer/TOKENS_TO_ADD.txt`; it does not exist.
8. `harness/kb/decisions.csv` is a harness-agent decision log (193 rows about agent recipes). It has no decision rows for the OCR questions in VV-L04/L05/L06; the OCR decisions live in `docs/canon/04_DECISIONS.md` (JEV/Laya only) and `PLAN_V2` (layout, base, akshara mask).
9. VV-L07 asks for Hindi + English; Plan v2 treats akshara work as an output flag with "no source shows an OCR gain". Nothing contradicts, but the experiment Vinay asked for is not in Plan v2's block list (searched `program/BLOCKS.md`: only a tokens list and a labelling guide mention aksharas).

## Addendum 2026-12-03: rows VV-L21 to VV-L26 (read-only, from South's disk)

Source: `01_portfolio/VINAY_LEDGER.md` lines 63-68. Same rule as above: a status needs a real path, or it is GAP. Summary: IN-PROGRESS (4): L21, L22, L25, L26. DONE (1): L24 (figure verified, but see conflict 1). L23: gate SIGNED 4 Dec 2026 (see the 4 Dec addendum); the training gate itself stays a standing rule (no training without the owner's CV.PILOT).

### VV-L21 (29 Sep): Srujan's researched methods (GRPO/RLVR, region-aware data, single-VLM, merging, mmBERT/Laya, 5M synthetic + LoRA). IN-PROGRESS (carded and planned; none built or scored)
- `docs/canon/11_M2.md:24` and `:79`: the methods are listed as M2 stages (task-arithmetic merging + temperature calibration is item 4 / Stage 4); `docs/canon/12_M3.md:98` repeats the merging line.
- `harness/pre_lv5/research/R2_RECIPE.md` section 4 (from line ~48): olmOCR-2 and LightOnOCR-2 RL recipes, with what transfers to Indic OCR.
- `docs/canon/21_EXPERIMENTS.md` E-07 (SFT+GRPO on synthetic renders): result line says PAUSED on disk (free disk below the 20 GB floor), verdict "not run to completion". E-13 (GRPO on Qwen3.5-0.8B): "parent, not run".
- dots.ocr single-VLM: dropped. `harness/pre_lv5/licences/dots/GATE0.md` line 10: licence section 3.3(c) forbids document scanning; line 21: the 13 Nov Vaultstack run failed on all 334 pages.
- Laya/JEV as classifier: `docs/canon/04_DECISIONS.md` rules both out (see surprise 5 in the section above).
- Missing: no trained or merged checkpoint from these methods. The learnability pilot `harness/pre_lv5/program/out/P3_5_PILOT.md` is written, not run.

### VV-L22 (6 Oct): beat Sarvam by changing the game (agentic verifier, test-time compute, degraded-document moat). IN-PROGRESS (plan on disk; only the degraded-render experiment was run, and it was negative)
- `docs/knowledge/06_PRODUCT/W5_BEAT_SARVAM_PLAN.md`: "Concrete Plan to Beat Sarvam Vision 2.1's 87.39 word-acc" (lines 5-9). I did not read it for the verifier or 8-candidate wording; grep for "agentic verifier" / "8 cand" found nothing in it.
- `docs/canon/23_PRODUCT.md:11`: the OldScan cell (degraded scans) is named as the moat; `docs/canon/30_RESEARCH.md:164` lists domain data (courts, land, archives) as a durable moat.
- `docs/canon/20_SCORES.md:493-506` (20-12.8, M2-BLADDER): training on degraded renders was NOT better than clean renders (D-ladder 85.48 vs the build at 86.1952); recorded as a negative result.
- Missing: no agentic-verifier or 8-candidate + verifier code or score found in `docs/canon`. No 20M synthetic degraded set exists (not searched on disk outside docs/canon, level2/ and harness/pre_lv5).
- `harness/pre_lv5/PLAN_V2_2026-11-13.md:143`: no claim to beat Sarvam until the same rule is applied to our own exam.

### VV-L23 (1 Oct): training gate (IIIT Bengali val >= 92%, independent writers >= 85%, GPU capped 6 h; profile 1,000 of 2 lakh; 300-page test). SIGNED 4 Dec 2026: independent writers >= 85%, GPU <= 6 h, profile 1,000 first then the 300-page hand-checked set; 92% withdrawn (K-16). No-GPU data prep DONE; leakage source-filter correction 5 Dec
- `BOSS_CONCERNS.md:64` (K-16): "IIIT-val 92% stays withdrawn". `BOSS_CONCERNS.md:104` (S-19): "Do not send the old note that requires IIIT-val 92%". So the 92% number is withdrawn, not in force.
- `BOSS_CONCERNS.md:110` (S-25): "No training without a signature." `AGENTS.md` COMMAND block: no training, no GPU job, no download, no Sarvam call without a boss paste or an ACTIVE block; `harness/pre_lv5/program/state/OCR_PAUSED` is in place.
- I found no file holding the 85% independent-writer figure, the 6 h GPU cap or the "1,000 of 2 lakh" profile as a live rule (grep of AGENTS.md, BOSS_CONCERNS.md, `docs/canon/03_LAW.md`, `04_DECISIONS.md`).
- Missing: a current, owner-signed gate with numbers. Training HAS run since (K-16: Mac runs 1-6, a GPU PARSeq run at exact 0.8284, not promoted).
- **5 Dec leakage correction:** the `.pdf`-only pool collector missed 14 image-backed evaluation documents (13 PNGs from `arc_level_1/labeled/`, 1 JPG from `EXAM_PROPOSAL_CLEAN.csv`). The filter now compares normalized document paths across PDF/image extensions; the contaminated candidate CSV is preserved at `harness/hack7/pilot/out/test_set_300_candidates_contaminated_2026-12-05.csv`. The regenerated set has 300 rows / 300 distinct documents, 0 profile/test doc overlap, 0 test/evaluation-pool overlap, 0 test/labelled text matches, and 0 render errors. Four encrypted source documents were excluded before selection.
- **Text-match disposition (5 Dec):** Srujan instructed us to continue and indicated acceptance. This is recorded as approval to use the document-disjoint test set with the 2,393 cross-document PDF text matches over 108 test documents disclosed (217 exact-text, 1,470 word 13-gram, 706 char 13-gram). Exact matched page/doc pairs are in `harness/hack7/pilot/out/text_leakage_matches.csv`; samples are repeated electoral-roll/form templates and publisher marks across distinct documents. Strict audit still exits 2 because it also checks the separate labelled/profile comparison (183 document overlaps and 16 text matches). No ground-truth transcription has started; OCR_PAUSED remains unchanged.

### VV-L24 (14 Oct): best system 76.10% exact on the 5,344 Bengali words vs Bodhan 62.84%. DONE as a measurement (number verified), with a caveat on "best"
- `docs/campaign/gold/m2_picker_r1_run3_5344.json`: n=5344, n_exact=4067, wrr=0.761; 4067/5344 = 0.76104 (I recomputed). Its note: "Pure row recount, no model run ... Beats ... Bodhan 0.6284. Lexicon-assisted: disclose T on entry." Field `is_sarvam_comparison` is False; `is_word_crop_5344` is True.
- `docs/canon/20_SCORES.md:190`: same row, tagged MEASURED, "the '76 %' shown to Vinay on 14 Oct".
- Earlier 0.7378: marked oracle-inflated. `docs/canon/20_SCORES.md:188` ("MEASURED, but inflated: the picker peeked at answers") and `docs/canon/24_OPS.md:657` ("VOID - NEVER QUOTE"; flip branches conditioned on `b_pred == gt`). Its file is `docs/campaign/gold/m2_picker_r1_5344.json` (kept, not overwritten: `docs/canon/06_TIMELINE.md:57`).
- Caveat: 76.10% is no longer the best. `docs/canon/20_SCORES.md:191` and `docs/canon/24_OPS.md:143` list Run 4 0.7659, Run 5 0.7683 (LIVE BAR; seen 0.8037 / unseen 0.6540), and mark Run 3 0.7610 SUPERSEDED. I did not open the run4-run7 JSON files; those figures are from the canon text.

### VV-L25 (28 Oct): annotation story for the jury. IN-PROGRESS (tiers and SOP exist; the adjudication numbers and the 274-of-400 figure are not confirmed)
- Three label tiers never pooled: `docs/canon/22_DATA.md:170` (C06-004) and `:656`: `official_pair_txt` 300 human gold (bn/hi/sa), `official_pdf_layer` 825, `sarvam_bench` fill 158. Matches the ledger.
- `harness/pre_lv5/call_2026-11-13/details/drafts/LABELING_SOP.md`, `LABELING_SAMPLES.zip`, `LABELING_SAMPLES/`, `LABELING_RECORDING/`: the samples and SOP the jury or Vinay's team would get. `harness/pre_lv5/data/LABELLING_GUIDE.md` is the conventions guide.
- "274 of 400 dropped": the nearest text is `docs/campaign/protocols/background/proto-104-project-first-critical-path.md:183` ("South 274/400 pages without CER (219 thin GT, 55 mojibake)", seen via `docs/canon/_build/PLAN/proposals.csv`). It is a count of pages without a CER, not clearly "dropped".
- GAP inside the row: I found no file with the 98% character-agreement rule, the 491 annotator-hours, or Shoonya; no search hit in the files above (not exhaustively searched elsewhere). The 13k-per-language synthetic figure was not checked.

### VV-L26 (13 Nov): broken PDF text layers in Urdu, Punjabi, Odia, Malayalam. IN-PROGRESS (checker built and run on smoke pages; not yet applied to the exam)
- `harness/pre_lv5/PLAN_V2_2026-11-13.md:43`: "Broken PDF text ... Urdu, Kashmiri, Sindhi, Punjabi, Odia and Malayalam ... VERIFIED on our pages"; the P2.4 checker is the "missing validator". Plan v2 lists six languages, the ledger four: Kashmiri and Sindhi are extra.
- `harness/pre_lv5/data/GT_CORRUPTION.csv` (3,540 rows, one verdict per page): CORRUPT counts I recounted: Urdu 20, Punjabi 46 (plus 2 OTHER_LANGUAGE), Odia 20, Malayalam 6, Kashmiri 20, Sindhi 26. Spec: `harness/pre_lv5/program/out/P2_4_GT_CORRUPTION.md`; block `harness/pre_lv5/program/BLOCKS.md:255`.
- `harness/pre_lv5/data/EXAM_PROPOSAL_CLEAN.csv` is the clean-reference exam proposal (not frozen by the owner). dots.ocr dropped: see L21.
- Missing: owner freeze of the clean exam; a rerun of the 334-page bake-off scores against clean rows only (`harness/pre_lv5/smoke/BAKEOFF.md` is the verdict of record on all pages).

### Conflicts and surprises (reported, not resolved)
1. VV-L24 calls 76.10% the "best system", but `docs/canon/20_SCORES.md:191` and `24_OPS.md:143` mark Run 3 0.7610 SUPERSEDED by Run 5 0.7683 (live bar). It is also lexicon-assisted per the JSON note. Quote it as "the figure shown to Vinay on 14 Oct", not as current best.
2. `docs/canon/24_OPS.md:143` also lists "3-way smart 0.8739 (LIVE post-hoc)". Post-hoc, so not a pre-registered number. Not opened further.
3. The Sarvam 87.39 target in `W5_BEAT_SARVAM_PLAN.md` is on `sarvamai/indic-ocr-bench` (6,909 packs); the 76.10% is on 5,344 Bengali word crops (`is_sarvam_comparison: False`). Same-split comparison does not exist (BOSS_CONCERNS K-08). VV-L22's "beat Sarvam" has no common yardstick yet.
4. VV-L23's gate (92%) was withdrawn on the boss side, yet the ledger row still shows it with no answer from Vinay.
5. VV-L26 says four languages; Plan v2 says six. The 13 Nov date matches Plan v2 and the dots.ocr GATE0 run.
6. OCR remains paused (`harness/pre_lv5/program/state/OCR_PAUSED`), so any "next step" below that needs a run waits for the owner.

---

## Addendum 2026-12-05 (South lead; L1 resume dispatch 16:34 IST, Standing Orders L30–L34)

- **Merged Working Input (`harness/hack7/MERGED_INPUT_2026-12-05.md`):** Written — consolidates standing orders, active law, disk-verified completion state, honest deviations audit, ordered next queue, `BOSS_CONCERNS.md` cross-walk, `VV-L01..VV-L28` state, and reproducing commands. Explicitly NOT a completion claim.
- **L30 Orphan Render PNG Cleanup:** Verified and completed on disk (5 Dec 16:39). 1,145 unreferenced orphan PNGs (2,639,988,880 B = **2.46 GiB**) recorded with sha256 in `harness/hack7/evidence/ORPHAN_RENDER_PNGS_2026-12-05.csv` (`sha256: 2efb1ad4ad205bb2...`) and deleted. Post-delete verification: **1,299 PNGs remain** (exact match to 1,300 `page_stats.csv` rows minus the 1 encrypted Malayalam PDF `Malayalam/s_malayalam0003pro_raw.pdf#page=2`), **0 unreferenced orphans**, **0 orphan CSV paths remaining**.
- **Bake-Off Weights Disk Delta (5 Dec 13:46 external removal):** `Qwen__Qwen3.5-4B` (9.34 GB) and `allenai__olmOCR-2-7B-1025` (16.60 GB) were removed externally outside this session. **3 candidates remain on disk (34 files, 8,219,872,742 B = 7.66 GiB):** `PaddlePaddle__PaddleOCR-VL` (1,930,430,918 B), `lightonai__LightOnOCR-2-1B` (2,022,801,518 B), `Qwen__Qwen3-VL-2B-Instruct` (4,266,640,306 B). Free disk: **142 GiB** (`df -h /`).
- **VV-L19 (2-lakh pages):** Local disk clarification folded — all 217,393 pages / 29,414 docs already resolve 100% locally under `Datasets/akshardrishti_official/` (27 GB); only the Vaultstack GPU-box setup remains blocked on sending `DISK_NOTE.md`.
- **VV-L28 (NEW — 4 Dec Vinay slide `docs/knowledge/vinay_shared/2026-12-04_vinay_nemotron_indic_data.jpg`):** IN-PROGRESS (ingested). Slide title: *"Get Started — Four links to try Nemotron, build with it and use the open Indic data"*. Links: (1) NVIDIA Developer Program `nvda.ws/3WktNcJ`, (2) Nemotron on GitHub `nvda.ws/4zRzYmJ`, (3) **Open Indic Data Pipeline: 2.8T Tokens** `nvda.ws/48vKdlm`, (4) Try Nemotron in Your Language `nvda.ws/4C8Binj`. Queued for read-only URL resolution + licence check (maps to `VV-L15` Indic data/tokenizer & `VV-L18 item 3` non-Chinese base).
- **Vinay 1 Oct ChatGPT files ingested (`docs/knowledge/vinay_shared/`):**
  - `chatgpt_2026-10-01_ocr_architecture_critique.txt` (3,732 lines): net-new technical items mapped — zero-leakage multi-hash + 13-gram deduplication before splitting (§22, §30 → CPU `leakage_check.py` built in this pass); remove generic LLM/Indic-BERT spell-correction post-stage (§9, §16); script ID before language ID + Top-K soft routing (§2–3, §5, §12 → `VV-L04/L05`); worst-language balanced late RLVR (§16–17, §35–36 → `VV-L21`, corroborated by L02 `2611.16228v2`); confusion-matrix hard-negative synthetic flywheel (§19, §9, §42 → `VV-L21` Step 2); 22-language per-row Sarvam scoreboard + extended metrics (AER, TEDS, ECE, catastrophic failures; §31–32 → `VV-L03/L22`).
  - `chatgpt_2026-10-01_closed_loop_measurement.txt` (2,053 lines): net-new technical items mapped — Literal Extraction Score (VFR/HR) + empirical abstain-instead-of-guess coverage bands (§36–38 → `VV-L22`); coordinate-aware grapheme consensus + disagreement as compute allocation (§4–5, §14–18, §30 → `VV-L22` Exp B CPU mock); font alignment as mathematical reconstruction test keeping raw crop immutable (§12, §20–22 → `VV-L06`); document-level repeated-text/glyph consistency & page noise model (§24–27); three priority experiments (§44: Exp A adaptive crop, Exp B 3-engine coordinate consensus, Exp C confidence-triggered reread).
- **Previous 5 Dec audit finding — source-filter part fixed; text-level review remains open:** the 14 image-backed source overlaps described above are now 0 in the regenerated test set. The current report has 2,393 text matches across 108 test documents, including repeated form/electoral-roll text and publisher marks; use the current match CSV for the exact residual pairs. Do not treat the strict audit as clean or start transcription before Srujan resolves the text-overlap decision.
- **Verify Gates Re-Run (5 Dec):** `BLOCK_K2.verify` PASS (`cards=9`), `BLOCK_R1.verify` PASS (`cards=9`), `test_leakage_check.py` PASS (`8/8`). Pilot docs (`PROFILE_1000_JOB.md`, `TEST_SET_300_HANDCHECKED.md` `#page=2` fix, `L21_pilot_checklist.md`, `PILOT_DISK_INVENTORY.md`, `DOWNLOAD_PLAN.md`) synced.

## Update 2026-12-06 14:20 (L1 verified — `VV-2026-12-06-004` PASS & `VV-2026-12-06-005` dispatched)

- **`VV-2026-12-06-004` VERIFIED PASS (`05_returns/vault_vision/VV-2026-12-06-004_return.md`):**
  - `VV-L21` raw-grapheme confusion matrix over 5,344 aligned rows across PARSeq-BN, Tesseract-BN, PARSeq-ext, and Bodhan (15,268 unique confusion types; 68 matra/conjunct substitution candidates in preparation-only `hard_negatives_v1.json`; M2 Picker summary-only `n=5,344, n_exact=4,067, WRR=0.761`; `R-LEAK=4,218/5,344 = 78.9%` disclosed). Unit suite re-run by L1: `4/4 OK (0.001s)`.
  - `VV-L15` local tokenizer metadata audit across the 3 Apache-2.0 dirs (`PaddlePaddle__PaddleOCR-VL`, `lightonai__LightOnOCR-2-1B`, `Qwen__Qwen3-VL-2B-Instruct`, zero weight loading/GPU): `BASE_RECONCILIATION_2026-12-06.md` & `TOKENS_TO_ADD_CANDIDATES.json` (all 8 output hashes L1-verified byte-identical; `product/`, `docs/canon/`, `level2/out/`, `level2/reports/` untouched). LightOnOCR-2-1B and Qwen3-VL-2B-Instruct hit `2.4062` tokens/codepoint on Odia and `1.9333` on Gurmukhi (`0` standalone sample graphemes in vocab) vs `1.0938` / `1.0000` on `PaddleOCR-VL` (`byte_fallback=true`); small inline samples could not justify vocab additions.
- **`VV-2026-12-06-005` dispatched (`codex/gpt-6-luna`):** CPU-only corpus-grounded 22-language tokenizer fertility & `TOKENS_TO_ADD_CORPUS_V1.json` across `data/corpus/*_combined.txt`, `VV-L21` Step 7 decision-rule verifier (`P3_5_PILOT.md` §8), and `VV-L22` Exp C two-pass selective reread simulation over the 5,344 JSONs. `CV.PILOT` remains unsigned; `OCR_PAUSED` unchanged.

## Update 2026-12-06 17:00 IST — L1 verification of VV-2026-12-06-005 (VS-PORTFOLIO-ORCHESTRATOR, read-only)

**Disposition: PASS, independently verified. WT block VV-L15-L21-L22 closed.**

Return `05_returns/vault_vision/VV-2026-12-06-005_return.md`, sha256 `372351af4a1f04b931a2e7914ff03fd3032e112c7ba17588ff6f2105194f334e`. Verification event `02_memory/events/2026-12-06_vv_005_verified_001.json`.

Reproduced read-only by L1: **all 16 sha256 values in the return match exactly** — 10 deliverables (`corpus_tokenizer_22lang.py` `3e75d313…`, `test_corpus_tokenizer_22lang.py` `f2e1c4bf…`, `decision_rule_verifier.py` `fd4a38ac…`, `test_decision_rule.py` `642c0059…`, `CORPUS_TOKENIZER_22LANG_2026-12-06.md` `aa1b0c1f…`, `TOKENS_TO_ADD_CORPUS_V1.json` `8cea6d0b…`, `exp_c_selective_reread.py` `6b352ed0…`, `test_exp_c.py` `48ccf048…`, `exp_c_report.json` `d92a6caf…`, `exp_c_curve.csv` `355b2247…`) and 6 read-only inputs (`DATA_CARD.md` `dfb9ca45…`, `hw1_official_5344.json` `6805ce73…`, `parseq_ext_alone_5344.json` `985e7a22…`, `m1_third_engine_bodhan_5344.json` `9066c5f2…`, `P3_5_PILOT.md` `a1c36e96…`, `pilot_train.py` `0bec560f…`). No defects found in the return.

**Scope containment confirmed:** a repo-wide `find` for files modified since 2026-12-06 14:55, excluding `.git` and `harness/`, returns nothing. Zero writes outside `harness/`. **CV.PILOT absent; OCR_PAUSED unchanged** (still moved aside as `OCR_PAUSED.lifted_2026-12-03` per BOSS_NOW ruling 16(b); no OCR job, dispatcher or training started).

Measured results accepted as reported: VV-L15 corpus study 22 languages × 2,000 lines = 44,000 sampled, seed 20261206, three local tokenizer JSONs, ranked candidates Paddle 20,148 / LightOn 20,228 / Qwen 20,228, projections stated as upper bounds, no vocabulary changed. VV-L21 Step 7 fail-closed verifier built from `P3_5_PILOT.md` §8 and `pilot_train.py`, reports incomplete when metrics are missing, uses no pilot scores. VV-L22 Exp C on 5,344 aligned rows at seven budgets: 0% WRR 0.0842065868 / CER 0.8522514007; 5% WRR 0.1178892216 / CER 0.8098448961; 100% WRR 0.8540419162 / CER 0.0505121048.

**Carried risk: R-LEAK 4,218/5,344 (78.9%).** The Exp C curve describes the stored predictions, not an independent measurement, and does not freeze VV-L22(c).

**Open gap L1 identified:** the VV-L21 confusion work produced 15,268 unique observed confusion types but only 68 matra/conjunct substitution candidates in `harness/hack7/pilot/hard_negatives_v1.json`, and no artefact anywhere states what fraction of the actual edit mass those 68 cover. Dispatched as `VV-2026-12-06-006` (L1-recommended, CPU-only, no owner decision needed).

**UNROUTED, awaiting Srujan:** VV-L23's open sub-items "30-row second check" and "3 dhash eyeballs" are listed in `harness/hack7/BACKLOG.md` but L1 found no matching text in `harness/hack7/plans/L23_training_gate.md` and no artefact defining either check. Human transcription has not started, so the 30-row second check may be premature. L1 will not guess the scope.

## Update 2026-12-06 17:15 IST — L1 verification of VV-2026-12-06-006: PASS as a bounded measurement, question NOT answered

Return `05_returns/vault_vision/VV-2026-12-06-006_return.md`, sha256 `17789af30e27210300c3549e519a1224f646d89ddd048ede9b026edc249bce38`. Verification event `02_memory/events/2026-12-06_vv_006_verified_001.json`.

**The return is honest and no defect was found in it.** It disclosed at line 9 that the retained class rows are incomplete, called its coverage values lower bounds, refused to extrapolate unseen class counts, and represented the unreached thresholds as null rather than inferring them. L1 confirmed: return sha reproduces; all created artefacts exist; the ACTIVE task file (17:03) precedes `coverage_analysis.py` (17:04); write scope held to `harness/**` plus the CP return; and the reported matched counts (663 / 0 / 149 / 700) all fall inside the retained mass, so nothing was fabricated or extrapolated.

**But the packet's question is bounded, not answered.** L1 recomputed the ceilings from the stored artefacts:

| engine | reported coverage | retained substitution mass | full denominator | ceiling |
|---|---:|---:|---:|---:|
| PARSeq_bn | 6.15% | 2,642 | 10,776 | **24.52%** |
| Tesseract_ben | 0.00% | 600 | 8,185 | **7.33%** |
| PARSeq_ext | 15.65% | 196 | 952 | **20.59%** |
| Bodhan | 21.28% | 787 | 3,290 | **23.92%** |

The retained source holds **218 distinct substitution classes** against `unique_confusion_types` of PARSeq_bn 6,533, Tesseract_ben 5,930, PARSeq_ext 790 and Bodhan 2,015 — **15,268** in total, roughly 1.4 percent. So Tesseract_ben at 0.00 percent does not mean the candidates cover nothing; it means none matched a class in the retained rows. And the 50/80/90/95 percent class counts could never have been reached, because no engine's retained mass reaches 50 percent at all — that result is a truncation artifact, not a finding about the candidates.

**The bias runs against the candidates' own target class.** The 68 candidates are matra and conjunct substitutions, while the retained top-N is dominated by high-count classes: Tesseract_ben deletion of the Bengali letter ra alone carries 811 edits, and PARSeq_bn insertion of a space carries 1,158. Low-count matra and conjunct confusions are exactly what a top-500 cap drops.

**A better denominator was already available and unused:** `confusion_matrix_report.json` carries `matra_or_conjunct_edits` per engine — PARSeq_bn 10,981, Tesseract_ben 12,530, PARSeq_ext 871, Bodhan 2,986.

**Consequence: VV-L21's 68-candidate adequacy remains UNKNOWN, not inadequate.** No candidate-set sizing or prioritisation decision may be made from VV-006. Dispatched `VV-2026-12-06-007` to emit the complete confusion class table from the stored predictions and recompute coverage against complete class data and against `matra_or_conjunct_edits`. R-LEAK 78.9 percent unchanged and inherited.

## Update 2026-12-06 17:36 IST — L1 verification of VV-2026-12-06-007: PASS, question answered

Return `05_returns/vault_vision/VV-2026-12-06-007_return.md`, sha256 `a149fe1cb9438795aa760d8e342e4a466970fad2268a5cd758105fea5ad60aff`. Verification event `02_memory/events/2026-12-06_vv_007_verified_001.json`.

**All 12 engine/kind sums and all 4 unique_confusion_types recomputed by L1 from `confusion_classes_full.csv` match the stored report exactly** (PARSeq_bn 6,533 classes, sub 10,776; Tesseract_ben 5,930 / 8,185; PARSeq_ext 790 / 952; Bodhan 2,015 / 3,290). Artefact hashes in the return all reproduce.

**Consequence: VV-L21's 68-candidate adequacy is now MEASURED, not UNKNOWN.** Coverage of substitution edit mass: PARSeq_bn 6.15%, Tesseract_ben 0.00%, PARSeq_ext 15.65%, Bodhan 21.28% (exact-match, complete table). The candidates are a minority cover on every engine. The candidate-only 50/80/90/95% thresholds are genuinely unreached; the all-class "not reached" from VV-006 was a truncation artifact (all-class counts now: PARSeq_bn 854/3,618/4,696/5,235; Tesseract_ben 1,101/3,455/4,274/4,683; PARSeq_ext 240/526/621/669; Bodhan 276/1,127/1,456/1,621). Whether that adequacy level is acceptable depends on the set's downstream purpose — an owner decision L1 does not take.

Dispatched `VV-2026-12-06-008` (L1-recommended, decline freely): CPU-only expansion *design* from the ranked gap list — minimal additional classes per engine to 50% coverage, marginal gains, cross-engine overlap, proposal sidecar only. `hard_negatives_v1.json` untouched; no generation/render. R-LEAK 78.9% unchanged and inherited.

## Update 2026-12-06 17:48 IST — L1 verification of VV-2026-12-06-008: PASS (1 low documentation defect)

Return `05_returns/vault_vision/VV-2026-12-06-008_return.md`, sha256 `15a59ee222dfbce7ecb0ca897c617de5f5f966da681d91cc5f19f30f32e081b5` (L1-copied byte-identical from the South workspace; the lead was permission-blocked from the CP path). Verification event `02_memory/events/2026-12-06_vv_008_verified_001.json`. Executed by lead `694bcc5c` under named WT block `WT-VV-L21-EXPAND-20261206` (closed PASS) after an initial correct decline on the PASTES.md board rule.

**L1 reproduced every figure exactly** from `coverage_gap_ranked_full.csv` (matra_or_conjunct_class=True AND edit_mass_gap=True, descending count, rank tie-break; existing mass 663/0/149/700): 50% needs +1,878 / +2,628 / +257 / +368 classes (PARSeq_bn / Tesseract_ben / PARSeq_ext / Bodhan); 80% needs +5,111 / unattainable / +543 / +1,355 — Tesseract_ben's entire eligible matra/conjunct pool is 5,421/8,185 (66.231%), below the 80% need of 6,548. Overlap: 369 shared pair types at 50%, 912 at 80%. All 16 marginal-gain entries match. `hard_negatives_v1.json` byte-unchanged (`03c90b7d...`); proposal sidecar `bed34bba...` labelled PROPOSAL_NOT_APPROVED.

**Low defect:** the return prose omits the `edit_mass_gap=True` filter the script applies (line 93), so prose-only reproduction initially diverges. Numbers are correct under the code's rule; recorded, not held against the measurement.

**Consequence:** 50% coverage requires a 27x-39x expansion on the Bengali engines, and Tesseract_ben cannot reach 80% from eligible gaps at any size. Whether to expand, and how, is Srujan's decision. **VV disposition: NO_CHANGE** — remaining backlog (proposal approval, VV-L15 bases/CV.PILOT, VV-L23 UNROUTED, VV-L26 freeze, VV-L27 assets) is owner-blocked.

## Update 2026-12-06 21:12 IST — L1 verification of VV-2026-12-06-009: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-009_return.md`, sha256 `ce2e8c7abd730a8744bb69f3075b9b1966a1f416d5e8486bfffb9fa81291dd2b` (L1-copied byte-identical from South workspace). Verification event `02_memory/events/2026-12-06_vv_009_verified_001.json`. Executed by fresh lead `2c175f1f` under WT-VV-L22-EXAMFREEZE-20261206 (closed PASS) after Srujan's 20:45 keep-working directive replaced the VV NO_CHANGE idle disposition.

**Re-verified by L1:** manifest 300 rows / 300 unique doc_ids with per-image SHA-256; audit JSON overlaps 0 across test/profile, all five eval pools, and labelled-text, render errors 0; pairs CSV profile/test subset = 2,393 rows (word_13gram 1,470 / char_13gram 706 / exact 217) over exactly 108 distinct test documents, matching the carried disclosure digit-for-digit (the separate 16 labelled/profile matches correctly distinguished); schema contains no scores and marks Malayalam/Tamil NO_CANDIDATE_ROWS and English OUT_OF_SCOPE explicitly. `hard_negatives_v1.json` unchanged; R-LEAK/M2 disclosures retained; no freeze claimed.

Dispatched `VV-2026-12-06-010`: VV-L15 tokenizer-candidate round-trip verification (top-500 per local tokenizer, measured tiers only), WT block first.

## Update 2026-12-06 21:20 IST — L1 verification of VV-2026-12-06-010: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-010_return.md`, sha256 `19164a6ecc4bf3472a280edc2ea1233b57fedb4bdec6fca10fd8a7f5055734e0` (L1-copied byte-identical). Verification event `02_memory/events/2026-12-06_vv_010_verified_001.json`.

Method checked in source: real `Tokenizer.from_file` encode/decode per local tokenizer JSON, defensible = not-single AND round-trip-exact AND fragmented. **L1 independently recomputed Qwen top-500: single 0 / fragmented 500 / exact 500 / defensible 500 — exact match.** CSVs hold 1,500/3,000/6,000 rows, all defensible=true, summaries concur. TOKENS_TO_ADD_CORPUS_V1.json unchanged (`8cea6d0b...`), config unchanged.

Reading note (in event): all-defensible is expected because VV-005 selected candidates as round-trip-safe fragmented graphemes by construction; the measurement confirms candidacy across tiers/tokenizers. Realized savings remain unmeasured upper-bound projections; pilot-base transfer unmeasured (specified bases not in local set).

Dispatched `VV-2026-12-06-011`: VV-L26 clean-exam candidate preparation sidecar (no freeze, no re-score), WT first.

## Update 2026-12-06 21:28 IST — L1 verification of VV-2026-12-06-011: PASS (1 low defect)

Return `05_returns/vault_vision/VV-2026-12-06-011_return.md`, sha256 `18eabb1491eb253b3abd942353a2686c3137790c4a4f9fdbe9c57d8fab06a402` (L1-copied byte-identical). Verification event `02_memory/events/2026-12-06_vv_011_verified_001.json`.

**L1 counted the source directly:** EXAM_PROPOSAL.csv 2,569 rows (Bengali 91, English 1,633, Hindi 334, Konkani 24, Maithili 131, Marathi 101, Punjabi 23, Sanskrit 120, Sindhi 5, Tamil 107) — **zero Urdu/Malayalam/Odia rows**, so the L26 re-extract/drop dispositions are vacuous on the current source and the candidate is byte-identical to source (both sha `e1f0c60c...`, verified). **Freeze hazard surfaced:** a stale `EXAM_PROPOSAL_CLEAN.csv` from 13 Nov (693,187 bytes, sha `7fceeb46...`) already sits at the canonical freeze path with different content — untouched by this packet (mtime proof), but any freeze act must explicitly supersede it. Low defect: WT header still reads ACTIVE while its Result section records CLOSED PASS.

Dispatched `VV-2026-12-06-012`: VV-L27 missing-assets census + options (read-only), WT first with header-close requirement.

## Update 2026-12-06 21:42 IST — L1 verification of VV-2026-12-06-012: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-012_return.md`, sha256 `c1575c0ea08e54ed91bd3d6a5f3659a7b5b4924655a9caad9c31b6389763f377` (L1-copied byte-identical). Verification event `02_memory/events/2026-12-06_vv_012_verified_001.json`.

**L1 reproduced the census independently:** the unittest fails at Card 1 with exactly the two expected paths (merged Bodhan adapter dir + level2/training_assets/v3/); per-card dry_test enumeration gives Cards 1/3/5/6/7 failing with **12 failed checks total** (Cards 2/4/8 pass) — identical to the return. Archived v3 exists but is empty; no v3 source in reachable worktrees or git history. The backlog's 'sole red caused by missing v3' understates the prerequisite set; restoring v3 alone cannot clear T1. Lead recommendation C (keep T1 red as known-fail, update baseline) recorded as recommendation only — restore vs expected-missing is Srujan's decision, now costed per prerequisite.

Dispatched `VV-2026-12-06-013`: VV-L15 realized token-savings measurement (in-memory added tokens on the VV-005 sample), WT first.

## Update 2026-12-06 21:56 IST — L1 verification of VV-2026-12-06-013: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-013_return.md`, sha256 `ff1c083ac06e427a8734cdf1f7781711d810e288477cd7643ddd73ec2eea5152` (L1-copied byte-identical). Verification event `02_memory/events/2026-12-06_vv_013_verified_001.json`. Executed by lead `4cea3e56` after an initial authority decline resolved by L1 clarification (precedent VV-007-012 form); WT header CLOSED correctly this time.

**Measured realized savings (added-token simulation on the exact VV-005 sample):** Paddle 9.75%/12.95%/15.87% at k=500/1000/2000; LightOn and Qwen 21.65%/29.10%/35.45%. **L1 independently proved the LightOn=Qwen identity legitimate:** both tokenizer JSONs encode 1,000 sampled Assamese lines to identical token ids (vocab 151,669 both; baselines equal 12,722,077) — different file hashes, same token model. Derived expansions reach 102-105% of VV-005's LightOn/Qwen projections and 37-50% of Paddle's; return correctly frames >100% as method difference, not validation. Added-token matching is not retrained-vocabulary savings; pilot transfer unmeasured (specified bases not local).

Dispatched `VV-2026-12-06-014`: VV-L22(b) no-silent-rewrite audit (read-only code census), WT first.

## Update 2026-12-06 22:04 IST — L1 verification of VV-2026-12-06-014: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-014_return.md`, sha256 `ae14e3cbd2667eefe1a1df802ff466c28aebc244df5bc986af48d284aeea1a84` (byte-identical to REWRITE_CENSUS.md; L1-copied to CP). Verification event `02_memory/events/2026-12-06_vv_014_verified_001.json`.

**VV-L22(b) compliant on its specific ban:** no spell-correction library, autocorrect, LLM/chat call or LLM output replacement exists in live product recognizer/CLI paths (L1 grep corroborates: NFC sites in picker.py as classified, zero spell/LLM hits in product scope). The broader raw-grapheme contract is not met: picker/M2/M1 paths NFC+strip before selection (pre-normalized strings unrecoverable from returned blocks; picker_* fields hold normalized values), Tesseract wrapper drops empty tokens and rejoins with single spaces, CLI crop mode joins blocks with single spaces, and the opt-in dev-only Bodhan path deletes all whitespace/LaTeX wrappers and can truncate at 800 chars with only a repeat_loop marker. Selection (dispatcher/picker/consensus voting) is correctly classified separately from string edits. Fix proposals (raw_text retention) recorded, none applied — separate owner-approved packet if pursued.

Dispatched `VV-2026-12-06-015`: VV-L07 akshara spec draft (TBDs explicit, no run), WT first.

## Update 2026-12-06 22:12 IST — L1 verification of VV-2026-12-06-015: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-015_return.md`, sha256 `7d30d8149064f6c6e3bdf90e2e776276422e388a00d17e829bcd78b6ed1adebb` (L1-copied byte-identical). Verification event `02_memory/events/2026-12-06_vv_015_verified_001.json`.

L1 counted DEV_SPLIT_CLEAN.csv directly: 514 rows, Hindi 33 + English 406 = 439 selected, file sha `de02d795...` matching the return ledger. Spec keeps Vinay arm and all bars as TBDs with owner Q1-Q5; lead's key grounding find: akshara.py is a Bengali text segmenter only, so even Arm OURS has no defined Hindi/English image behaviour until owner answers Q1/Q2. No run, no CER computed.

Dispatched `VV-2026-12-06-016`: k=5000/10000 round-trip + savings extension tiers, WT first.

## Update 2026-12-06 22:16 IST — L1 verification of VV-2026-12-06-016: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-016_return.md`, sha256 `9787674aa93d8f65bb747d02bc0d498de3f5990bc08e56356b3a494c8975ad74` (lead-written directly to CP). Verification event `02_memory/events/2026-12-06_vv_016_verified_001.json`. Executed by lead `e74a627f` after the VV-013-style authority clarification; WT header CLOSED.

**L1 counted the outputs directly:** top5000 CSV 15,000 rows and top10000 CSV 30,000 rows, every row defensible=true, zero failures; full reproduced ranking's top-2,000 token sequences identical to the immutable candidate file for all three tokenizers (full lengths 20,148/20,228/20,228). Savings curve flattens hard: k=5000->10000 adds only +0.96pts (Paddle) / +1.28pts (LightOn=Qwen) vs +2.92/+6.35pts for k=1000->2000 — k=5000 is the measured knee on this evidence. LightOn=Qwen identity re-measured independently by the lead and consistent with L1's VV-013 tokenization proof.

Dispatched `VV-2026-12-06-017`: VV-L04 decision-row draft + ruling reconfirmation (read-only), WT first.

## Update 2026-12-06 22:32 IST — L1 verification of VV-2026-12-06-017: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-017_return.md`, sha256 `ac557a49e1ae6db681dadd16b3b8e48956e63f2fe2df4a43c5a72346963b1d7b` (L1-copied byte-identical). Verification event `02_memory/events/2026-12-06_vv_017_verified_001.json`.

L1 read docs/canon/24_OPS.md lines 514-526 directly: the script-identification bullet (routing must use Unicode ranges on recognised text, Ol Chiki U+1C50-1C7F / Mayek U+ABC0-ABFF) is present as cited. Proposal CSV header is identical to decisions.csv and its single row is verdict PROPOSAL_NOT_APPROVED carrying the D-L3 reopen conditions; decisions.csv itself byte-unchanged (sha `18edd91d...`, mtime 17:40 predates packet). Code evidence: Unicode-range script detection exists (script_id.py / stage0 detector), no JEV implementation or product caller found, Laya slot blocked on missing weights — VV-L04 awaits Srujan's confirmation that the 30 Sep ruling stands after the 1 Oct Vinay artefacts.

Dispatched `VV-2026-12-06-018`: VV-L15 pilot-base local-availability census (read-only), WT first.

## Update 2026-12-06 22:20 IST — L1 verification of VV-2026-12-06-018: PASS (1 low defect)

Return `05_returns/vault_vision/VV-2026-12-06-018_return.md`, sha256 `6c96ffc460da62b2588504aa289f650863b1c478a9f5b0095d56076901a50827` (L1-copied byte-identical). Verification event `02_memory/events/2026-12-06_vv_018_verified_001.json`.

L1 verified on disk: Qwen3.5-0.8B tokenizer/config at pre_lv5/tokenizer/files/qwen35/ with exact hashes/sizes from the return (metadata only, no weights); Qwen3-VL-4B has only a Dec 3 licence evidence note (apache-2.0 tag, no LICENSE file in source tree) and no artefacts; windows.conf has no exact entry for either; bakeoff weights dirs hold only the three VV-010 sets. Low defect: WT header says CLOSED — FAIL while return says PASS (census complete) — disposition wording inconsistency only.

**Neither specified pilot base is locally runnable today** — Qwen3.5-0.8B lacks weights, Qwen3-VL-4B lacks everything but a licence note. Retain/source-vs-revise is Srujan's decision on this complete local picture.

Dispatched `VV-2026-12-06-019`: full-list completion of VV-L15 curve (ranks 10001..end), WT first.

## Update 2026-12-06 22:54 IST — L1 verification of VV-2026-12-06-019: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-019_return.md`, sha256 `9787674aa93d8f65bb747d02bc0d498de3f5990bc08e56356b3a494c8975ad74` (L1-copied byte-identical from South workspace). Verification event `02_memory/events/2026-12-06_vv_019_verified_001.json`.

Tail measured completely: ranks 10001..end defensible for every tokenizer (Paddle 10,148 tail; LightOn/Qwen 10,228 each; CSV rows 30,604 all defensible=true counted by L1). Full-list sample savings Paddle 20.1323% / LightOn=Qwen 42.1351%, final-segment marginals +26,283 / +50,609 tokens vs k=10000 — curve complete and flattening. Sample digest reproduced; candidates/config unchanged.

Dispatched `VV-2026-12-06-020`: VV-L08 radar local census + draft rows (disk evidence only, no web), WT first.

## Update 2026-12-06 23:03 IST — L1 verification of VV-2026-12-06-020: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-020_return.md`, sha256 `4f29d8bf3a21562795bb17ff798a579345d5e6e843f7cb691a35c02802137d06` (L1-copied byte-identical). Verification event `02_memory/events/2026-12-06_vv_020_verified_001.json`.

All five VV-L08 items GROUNDED on disk — L1 read the cited lines directly: X post URL (schemeless, as recorded) at WhatsApp log line 155, LlamaIndex blog URL at card line 13, Surya/Datalab URLs at surya card line 13. Draft rows are schema-identical to radar.csv (5 rows); radar.csv itself byte-unchanged (`c2e363c0...`). The backlog's 'ledger gives no URLs for X and LlamaIndex' blocker is superseded by disk evidence; rows await owner sign-off into radar.csv.

Dispatched `VV-2026-12-06-021`: VV-L06 font-alignment readiness census + spec draft (read-only grounding), WT first.

## Update 2026-12-06 23:16 IST — L1 verification of VV-2026-12-06-021: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-021_return.md`, sha256 `a149d726ff1b9cfc9f7a602b4dc155fb91fb002f0641705ff22af25e9c92ffd3` (L1-copied byte-identical). Verification event `02_memory/events/2026-12-06_vv_021_verified_001.json`.

L1 read the components table directly (Deep-Feature Font Alignment = BLOCKED, font_align.py:FontAligner.align cited) and confirmed weights/m1/font_matcher.pt absent — with the default weight missing, align() performs deterministic geometric scoring only and returns no transformed image/OCR text, so a with/without CER comparison is undefined until the owner decides crop source, weight provenance, and output semantics (spec Q1-Q7). Census: 20 Hindi CLEAN smoke page/GT pairs exist with hashes, but zero font_align-ready crops (renders are page images, layout dir absent, paddle crops ledger failed pre-inference). No run/CER/crop occurred.

Dispatched `VV-2026-12-06-022`: VV-L18 item-3 lineage draft extension (disk facts only), WT first.

## Update 2026-12-06 23:28 IST — L1 verification of VV-2026-12-06-022: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-022_return.md`, sha256 `b75b9082405d491d69f3405e63478467d89312591ff602b72cff62b04269e9ac` (L1-copied byte-identical). Verification event `02_memory/events/2026-12-06_vv_022_verified_001.json`. Completed by continuation lead `6e33a445` on tinsel-alpha after prior lead's Codex quota death (archived by L1); inherited draft artefacts re-verified line-by-line, two citation fixes inside sidecar only (disclosed).

Canonical LINEAGE.csv byte-unchanged (`f8a7be14...`, L1 shasum). Draft rows schema-identical (6 rows x 7 cols): Pixtral-12B-2409 (Apache tag-only, gated, 24GB gate NO), NVIDIA-Nemotron-Parse-2.0 (OpenMDW-1.1 CONDITIONAL), Nemotron-3.5-Parse (NEEDS OWNER per R1:102, OpenMDW-1.1 recorded, third-party clearance left to user). No candidate chosen, downloaded or sourced; no web access (URLs copied from disk notes only).

Dispatched `VV-2026-12-06-023`: VV-L13 slide-rules readiness census + spec draft, WT first.

## Update 2026-12-06 23:36 IST — L1 verification of VV-2026-12-06-023: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-023_return.md`, sha256 `4c26f7afb61d83337c98e0085bdd998b22cb22f1bb9eeb14cb4d59590f8a2775` (L1-copied byte-identical). Verification event `02_memory/events/2026-12-06_vv_023_verified_001.json`.

L1 verified on disk: both 13-slide decks hash-exact (FINAL 0b84f089..., CORRECTED 92838040..., Nov 4 mtimes), slide counts via zip entries 13/13; L13_slide_rules.md lines 9/12/26/29 read directly (heading-as-sentence, one real output + source path, noun-phrase + brand-claim do-nots); LABELING_SAMPLES inventoried with GT-side-only verdict (human provenance). The backlog's 'no deck on disk (VV-L12)' is superseded as a disk claim; which deck is next remains owner TBD-1.

Dispatched `VV-2026-12-06-024`: read-only L13-rules audit of the FINAL deck (13 slides), WT first, fresh tinsel lead (Codex quota dead).

## Update 2026-12-06 23:42 IST — L1 verification of VV-2026-12-06-024: PASS, no defects

Return `05_returns/vault_vision/VV-2026-12-06-024_return.md`, sha256 `99ad81dd3d67457ab3b629c6bdefba05f59676085835ca441fedb65bac1f050c` (L1-copied byte-identical). Verification event `02_memory/events/2026-12-06_vv_024_verified_001.json`. Executed by fresh tinsel lead `96bc4f5f` after Codex quota death reroute.

L1 read FINAL_extract.json directly: 13 slides, pic counts [4,3,0,0,0,0,0,0,0,2,0,0,0] with slide-10 images at exactly 110,241 B + 419,049 B; deck sha `0b84f089...` unchanged before/after (also asserted in-extractor). Audit table read in full: heading PASS only slides 7/11/13 (complete sentences quoted verbatim), LABEL 9/13 (noun-phrase/fragment headings quoted), slide 1 UNCLEAR cover; no slide carries a source path in its text layer (slide 10 pair plausible by adjacent labels, content UNCLEAR without rendering — excluded by packet); no brand-claim violations (comparative numbers quoted on-slide). Deck designation remains owner TBD-1.

Dispatched `VV-2026-12-06-025`: VV-L01 labelling-package readiness census (read-only), WT first, fresh tinsel lead.

## Update 2026-12-10 14:41 IST — VV-2026-12-10-029/031 pilot launch: RUNNING, staging in progress

- Loader patch `harness/pre_lv5/smoke/run_smoke.py` (`load_model`: positional `dtype` -> keyword `dtype`) verified on the real remote path after sync: `PATCHED_LOADER_OK`, Qwen3-VL-4B 8.88 GB allocated, 15.98 GB free, 24.86 GB free after cleanup.
- Content-checked marker `harness/pre_lv5/program/state/approved_CV.PILOT` (packet VV-2026-12-07-029) passes `approval_validator.py`; launcher gate unchanged.
- Disk cleanup: M2 test kit (1.8 GB) and `m2venv` (5.4 GB) removed after approval; box now 90 GB free (was 23 GB), so the 40 GB launcher gate is met.
- `run_6h_pilot_now.sh` started 2026-12-10 (Paddle 180 min then Qwen3-VL-4B 180 min, sequential, 6 h cap); at last check rsync had staged 759 MB of 1.1 GB / 192 paths.
- Status: RUNNING. No training result or checkpoint claim yet. Next: watch `harness/pre_lv5/vaultstack/out/pilot_paddle.txt` / `pilot_qwen3vl.txt` and `harness/pre_lv5/train/pilot/results/` on the box.

## Update 2026-12-10 14:53 IST — VV-2026-12-10-029/031 pilot run 3: Paddle pilot run started; before eval (RUNNING)

- Fixed two blockers before this start: `pilot.sh` used `nvidia-smi` unguarded and exited on the NVML kernel/user-space mismatch; it now probes `torch.cuda` (True, 23,706 MiB free) and logs the NVML error without exiting. The CV.PILOT marker, manifest, disk and peft gates are unchanged.
- Fixed the hw_ben manifest abort: the 300 handwriting images (`handwriting/iiit_indic_hw_words/bn/val/*.jpg`, 8,351,579 B) are now in the send list; all 300 exist locally, 0 missing.
- `run_6h_pilot_now.sh` restarted 2026-12-10 14:52:46 IST (PID 19974): PaddleOCR-VL full fine-tune 180 min, then Qwen3-VL-4B LoRA 180 min, sequential, 6 h cap.
- Paddle data check: train_lines=8,576, holdout_lines=1,516, real_pages=89, real_unresolved=0, hw_ben_words=300, hw_tam_words=0, hw_tam_status=incomplete. Model total/trainable 905,601,648 params. GPU 21,413 MiB free at last probe.
- Progress at 14:53 IST: BEFORE eval, base paddle — `[before synth 100/1516]`; no training loss/checkpoint yet. Logs: `/tmp/vv029_pilot_run3.log`, `harness/pre_lv5/vaultstack/out/pilot_paddle.txt`; remote process `pilot_train.py --base paddle --minutes 180`.
- Status: RUNNING. No result/checkpoint claim yet. Next: before-eval completion, then training; Qwen3-VL-4B LoRA follows.
