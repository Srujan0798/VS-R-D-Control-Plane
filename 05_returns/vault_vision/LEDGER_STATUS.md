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

- DONE (3): L10, L14 (decision only; code still wired), L17 (compare part; GPU part is IN-PROGRESS).
- IN-PROGRESS (9): L01, L04, L05, L06, L08, L09, L15, L18, L20.
- NOT-STARTED (2): L07, L16.
- GAP (6): L02, L03, L11, L12, L13, L19.
- Each row below carries its own evidence.

## Rows

### VV-L01 (9 Sep): label the dataset we already have. IN-PROGRESS (preparation done; labelling itself waits on Vinay's hires)
- `harness/pre_lv5/data/LABEL_QUEUE.csv`: 4,331 queued pages (queue_id, path, language, script, ground-truth route).
- `harness/pre_lv5/data/LABELLING_GUIDE.md`: the transcription conventions per script.
- `harness/pre_lv5/call_2026-11-13/details/drafts/LABELING_SOP.md`: the SOP for Vinay's labelling team.
- Missing: no labelled output exists yet; the labelling is Vinay's to run (L18).

### VV-L02 (26 Sep): read the two papers (tokenizer expansion for Indic; RL's impact on Indic). GAP
- The ledger gives only two lnkd.in links, no titles. I found no card, note or file that names either paper or cites those links (searched `harness/kb/cards/*.jsonl`, `docs/`, `harness/pre_lv5/research/`, `harness/hack7_phase0_2026-12-02/research_vv002/`). `grep` for `dJP3X6k4` and `lnkd.in` in those folders: no hit.
- Nearby, but not the same: `harness/pre_lv5/research/R4_TOKENS_DECODING.md` section 2 and 3 (tokenizer extension: IndicSuperTokenizer arXiv 2511.03237, BrahmicTokenizer arXiv 2605.29379, FOCUS, WECHSEL, ZeTT) and `harness/pre_lv5/research/R2_RECIPE.md` lines 51-54, 83-84 (GRPO/RLVR for OCR: olmOCR 2, LightOnOCR-2). None of these is "RL's impact on Indic".
- Kb cards: `harness/kb/cards/` holds 5 jsonl files (w1..w5). Only 10 lines mention Indic (OCR datasets, Surya, Sarvam bench). No tokenizer-expansion or RL-for-Indic card.
- Missing: the two papers have to be identified from the links, then read and carded.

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
