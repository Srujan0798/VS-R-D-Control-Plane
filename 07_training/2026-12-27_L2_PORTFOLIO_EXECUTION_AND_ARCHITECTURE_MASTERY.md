# L2 Owner Mastery — Portfolio Execution & Architecture Truth (27 Dec 2026)

**DOMAIN:** Control Planes, Evaluation Integrity & Document/Vision Pipelines
**TASK:** 27 Dec Portfolio Re-Ignition & Root-Cause Defect Architecture
**GOAL:** Equip Srujan to explain every active product's real architecture, verified failure classes, and next proof to Vinay and Nilesh in his own words — without parroting agent summaries.
**PILLAR STATUS:** Pillars 6 (Control Planes & Reconciliation), 7 (Orchestration & Agent Hierarchies), 8 (Evaluation & Testing), 9 (AI Infra / RAG / OCR), 11 (Product & Commercialization) — **ACTIVE**

---

## 1. Geometric Provenance vs. Semantic Evidence Support (Theme A — Contract OCR)

- **What happened:** The Theme A scorecard (`direct_text_recovery_results_v2.scorecard.json`) reported **100% provenance compliance (`101/101`, zero failures)** with clean bounding boxes (`absolute_pts`), **while** the title-level draft CSV (`master_rights_table_title_level_draft_2026-12-26.csv`) held unsupported claims at **row 85** (Kshatriya: `Subtitling=yes`, cited span lacks Subtitling) and **row 139** (Baal Shiv: `Dubbing=yes`, cited span never mentions dubbing), plus 3 fragmentary-token extractions (`TVOD`, `Picture`, `India`).
- **Why it happened:** A **locator-existence gate** is not an **entailment gate**. Checking that a bounding box parses inside the PDF page proves *where* a span lives, not *whether* that span actually proves the claimed field value. Meanwhile, `type_of_rights` does not exist in Vinay's workbook (`master data rights.xlsx`, 47 headers / 100 rows, absent from 324 shared strings), and human-gold labels are `0/168`.
- **Reusable principle:** Always split **coverage** (did we return a box/span?) from **evidence correctness** (does the span semantically entail the value?) from **gold accuracy** (does a human agree?). Never relay one number as the other.
- **What changes in `TA-V1.5`:** Separate semantic value-in-span verifier, re-anchored `v2` rows 85 & 139, fragmentary-token rejection, and higher-DPI column-aware table recovery on the 3 scanned PDFs (`Adwise` 106/160, `Dubuzz` 15/17, `Etisalat` p.24–25/30). `type_of_rights` stays empty until Vinay sends the enum.
- **Commercial framing for Vinay/Nilesh:** Say *"Engine 1.1.0 is deterministic PyMuPDF + RapidOCR (no LLM hallucination); here is the 80.2% slot hit rate, here are the two semantic-provenance bugs and three fragmentary tokens we caught ourselves, and here is the 168-row review sheet needed before quoting an accuracy %."*

---

## 2. Holdout Leakage & Display-Layer Masking (Theme B — Video RAG)

- **What happened:** Earlier summaries cited `Hit@5 = 1.0` and "clean retrieval", while raw artifact inspection found:
  1. `accepted_ranks.json` is **97 bytes of precomputed ranks** (`14` rows vs `12` in `VINAY_TEST_GUIDE.md`) with no query ID, video ID, index SHA, or run ID.
  2. `retrieval_collapsed` reports `0.0` near-duplicates while `retrieval_raw` has **44.04% near-duplicates in top-10** (`0.5133` on positive scenes).
  3. The frozen suite declares `held_out_unseen_clip = cosmos_laundromat`, yet **`negatives.unseen_holdout.n = 0`** — zero unseen holdout queries actually ran.
  4. The judged labels file carries **5 errata**, and the cited `n=108` reconciles to **106** sampled cases.
  5. The 3-clip metrics match the **local** Mac index (`127.0.0.1:8102`, ungated), **not** verified PC production (`ddf9-…`, 401-gated).
- **Why it happened:** A **post-processing deduplication filter** (`collapse=true`) hid weak raw ranking, and **declared eval metadata** was mistaken for executed eval coverage. Also, local dev and remote prod were conflated during uptime checks.
- **Reusable principle:** Never let a display heuristic (`collapse=true`) hide the underlying retrieval score — measure and report **raw and collapsed separately**. And an unseen holdout with `n=0` means **generalization is unmeasured**, regardless of what the config declares.
- **What changes in `TB-V1.4`:** Errata cleared, leak-free split (fixing `dp_01↔dp_02`, `dp_07/08↔dp_10`, `ucp_11↔dp_13`), real unseen holdout exercised, `run_tb_v13_eval.py` executed on local `127.0.0.1:8102` (explicitly labeled `LOCAL_INSTANCE_EVAL`), and deduplication / reranking / conditional `Qwen-VL` + `SigLIP` fusion benchmarked against raw top-10 near-duplicate share.

---

## 3. Non-Generative Template Reconstruction vs. Generative Inpainting (`MED-RX-05`)

- **What happened:** Earlier iterations produced top-20% crops (rejected: destroys the page) or v1 black-paint bars (~12–15% covered, rejected: visible patches). Generative `LaMa` risked altering/hallucinating strokes. The current **TRACE V6** candidate uses ECC affine homography across 4 same-form donors → pixel-wise median template → tight Tesseract+pad+dilate masks → `template × local_illum_ratio + matched_sensor_noise` (2px feather).
- **Why it matters:** Target handwritten ink disappears while `outside_diff_pixels = 0`, `black_fraction_in_mask = 0.0`, and page dimensions stay exact — **without** a generative model inventing clinical content.
- **Why it is still NOT released:** Mechanical pixel checks prove the *mask stayed in-bounds and wasn't painted black*; they **cannot** prove a human reader sees zero residual patient letters or that zero clinical strokes were clipped. Also, `OCR_GATE_SUMMARY_REV2_2026-12-26.json` (`5/5` mechanical) must sit beside and explicitly cross-reference the 23 Dec `3/5` summary inside `Med Dataset/05_returns/medical/` alongside both Track A (5 de-identified TXT) and Track B (5 TRACE PNGs vs LaMa). Release stays `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`.
- **Reusable principle:** In high-stakes domains (healthcare/legal), **non-generative constrained reconstruction** beats unconstrained generative fill on auditability — and **mechanical checks never substitute for domain-expert sign-off.**

---

## 4. Control-Plane Supervision & Heartbeat Isolation

- **What happened (verified 27 Dec 04:45 IST):** The execution layer collapsed **three times** (24 Dec 01:14, 24 Dec 14:15, 26–27 Dec) while production stayed healthy. Two distinct bugs collided:
  1. **No wake-on-settle for L0s:** When `L0-A` hit a transient ~39-second FreeLLMAPI rate-limit cooldown, it closed on error and stayed dark forever because heartbeats only woke L2 (`2a3aa31c`).
  2. **API confusion caused stacked duplicate heartbeats:** Earlier L2 sessions queried `paseo schedule ls` (new-agent schedules only → returned `0`) instead of `paseo schedule ls --all` / `paseo heartbeat`, wrongly diagnosed an "unaddressable schedule API", and stacked **three active L2 heartbeats** (`12035fcb` v7, `9cc1e0c9` v8, `d1fbc814` v9). `v7` and `v8` double-fired 13 ms apart at `04:30:00 IST`.
- **Fix applied today:** Retired all 3 duplicate Paseo heartbeats cleanly before `05:00 IST`, moved active L2 authority to one Orca session with a single 30-minute daemon monitor, preserved Paseo `2a3aa31c` idle/unarchived, and dispatched cohesive bounded contracts to all 5 L1s (`L1-B`/`L1-A`/`L1-SB` evolve via their L0s; `L1-MED`/`L1-MC` run 1-shot reconciliation and stand down).
- **Reusable principle:** Always verify **which resource namespace** an observability command queries (`schedule` vs `heartbeat`), never stack a replacement cron before confirming the old one is gone, and make **reconcilers check worker/child liveness**, not only the coordinator's own pulse.

---

## 5. Whiteboard & Teach-Back Drill (Answer Without Notes Before Your Next Call)

1. **Theme A:** Why can a contract OCR pipeline show `101/101` valid bounding boxes and *still* hand Nilesh wrong attribute values? Give the two concrete failure classes in our own draft.
2. **Theme B:** Why would quoting our `collapse=true` or `accepted_ranks.json` score to Vinay break trust immediately? What exact 3-part fix makes `TB-V1.4` defensible?
3. **`MED-RX-05`:** In one sentence each, why did we reject (a) top-20% cropping, (b) black-bar masking, and (c) unverified generative fill — and why does `5/5` mechanical PASS still not equal release?
4. **Control Plane:** Why did `L0-A` stay closed for hours after a "39-second cooldown", and what happens if two cron jobs point at the same canonical file writer?
