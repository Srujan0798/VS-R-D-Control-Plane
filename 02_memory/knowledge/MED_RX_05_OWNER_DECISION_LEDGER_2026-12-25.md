# MED-RX-05 — Owner Decision Ledger (five prescriptions)

**Compiled:** 2026-12-25, ~20:20 IST
**Compiled by:** VS-L2-ORCHESTRATOR
**Purpose:** the owner demanded retrieval of every prior word and decision about the five-prescription work, so that the pipeline correction is bound to his actual decisions instead of re-deriving them. This ledger is the citable authority for MED-RX-05.
**Corpora:** `raw.md` (root, 91,260 lines) and `00_raw_collection/03_p02_medical_dataset/raw.md` (15,543 lines).
**Privacy:** owner method directives only. No patient identifiers, no prescription OCR text, no clinical content. Clinical material is marked `[CLINICAL REDACTED]` and excluded.

---

## 1. What "remove" means to the owner

| Source | Verbatim | Grade |
|---|---|---|
| `raw.md:79814` (16 Dec 17:29) | "are you thinking removing means cropping? ... It means something like disappearing or removing those aspects" | EXPLICIT_REQUIREMENT |
| `raw.md:83031` (16 Dec 19:03) | "remvoe the name it self like magic dissapieineg" | EXPLICIT_REQUIREMENT |
| `raw.md:84077` (16 Dec 19:26) | "i am expection just like magic thos e,, patients deteild the just that penmark shuld vanish thats ll" | EXPLICIT_REQUIREMENT |
| `raw.md:84457` (16 Dec 19:45) | "image it has clear image and which clearly vanish like some magic" | EXPLICIT_REQUIREMENT |
| `raw.md:89957` (19 Dec 14:44) | "I am saying you to disappear that message. I am saying disappear that items." | EXPLICIT_REQUIREMENT |
| `raw.md:89957` | "if the doctor has only written the prescription and given the paper without mentioning or typing All the spatial details, how the paper will look as magic, it should look like that" | EXPLICIT_REQUIREMENT |

**Settled meaning:** the designated identifying handwriting disappears from the page; the page itself remains whole and looks like an untouched original.

---

## 2. Explicit rejections (owner voice)

| Source | Verbatim | Grade |
|---|---|---|
| `raw.md:79766` (16 Dec 16:53) | "when I asked if it is just a cropping, even a fucking kid can do it?" | EXPLICIT_REJECTION |
| `raw.md:79814` | "those Name should be removed, man, not the paper itself to cut" | EXPLICIT_REJECTION |
| `raw.md:80588` (16 Dec 18:30) | "why the hell have you fucking idiot have you just removed the top layer? That's all the cut." | EXPLICIT_REJECTION |
| `raw.md:83031` | "u ditio nt cuttign or croping it an also nto ,, makign black ink r balck labell mthesee some cheap thrich" | EXPLICIT_REJECTION |
| `raw.md:84077` | "pastjing white pasteign balck cuttignth enti re,, paeg this some fuckign bullshit" | EXPLICIT_REJECTION |
| `raw.md:89941` (19 Dec 14:28) | "its not osome blody white band or some wors man it shoudl clealryc lean or wipe out the unwated" | EXPLICIT_REJECTION |
| `raw.md:89957` | "I am not saying to remove the cut of the paper or keep some white labels, you idiot." | EXPLICIT_REJECTION |
| `raw.md:89957` | "Don't fucking add some white labels or such things, dumbest things, okay?" | EXPLICIT_REJECTION |

---

## 3. The top-20% / bottom-20% band — full dated arc

| Date | Source | Event | Status |
|---|---|---|---|
| 15 Dec 21:51–22:25 | `00_SOURCE_VAULT/chats/2026-12-23_vinay-gahlot-1to1/CHAT_HYBRID.md:1556-1561` | Vinay proposes removing "the patient info from the top"; "Removing the name gender adress block would work" | **Origin is the client, not the owner** |
| 16 Dec 00:58 | `raw.md:77157` | "prescitonyest it is right the top 20 % will go" | EXPLICIT_DECISION (endorsed) |
| 16 Dec 13:25 | `raw.md:89709` | "The top 20% is gone" (status report to Vinay) | AMBIGUITY |
| 18 Dec 22:50 | `raw.md:89764` | "It's so simple but it won't be good but from r nw it is ok .. I am working on this parallel that's all" | EXPLICIT_DECISION — **interim tolerance only** |
| 19 Dec 14:28 | `raw.md:89941` | "th white band have u veirfed dhow worst it had done u should be see th reresuslt" | EXPLICIT_REJECTION — **band retired** |
| 19 Dec 15:42 | `raw.md:89989` | "instead of doing one variant, do some different three or four types of different variants. Runs and check what is the best output" | EXPLICIT_REQUIREMENT |
| 25 Dec 11:20 | `02_memory/events/2026-12-25_1120_medrx05_owner_decision_clean_removal_v2_lama.json` | Owner decision recorded FINAL: black fill, white paste, blur, coloured bands, stickers, visible patches all banned | EXPLICIT_DECISION |

**Settled:** the band method is dead. The owner's last word on it is rejection, 19 Dec 14:28 IST. Any output still confined to top/bottom bands contradicts his standing decision.

---

## 4. Mask tightness

| Source | Verbatim | Grade |
|---|---|---|
| `raw.md:84077` | "the just that penmark shuld vanish thats ll" | EXPLICIT_REQUIREMENT |
| `raw.md:84457` | "removing the parts or unwanted words or those are clearly without in the background reflecting the pixels" | EXPLICIT_REQUIREMENT |
| `raw.md:89757` (18 Dec 22:47) | "Without disrupting background" | EXPLICIT_REQUIREMENT |
| `raw.md:89957` | "we need to remove only those patient details ... We should be removing only that unwanted data" | EXPLICIT_REQUIREMENT |

**Settled:** word/glyph/stroke level only, background undisturbed. The owner's own words do not use the terms "tight mask", "glyph" or "stroke level" — that vocabulary comes from reviewers and agents (`raw.md:84176`, `85750`, `85865`). The requirement is his; the wording is not.

---

## 5. On the word "inpainting"

| Source | Verbatim | Grade |
|---|---|---|
| `raw.md:89957` | "there is some that impainting or something impai what is that? In pay something uh in painting." | AMBIGUITY — the owner used the word himself, uncertainly |
| `raw.md:89957` | "previously that Lama or something brought some images on images, some text, but it is something like a Removing all the text, but here it's not something like removing all the things" | EXPLICIT_REQUIREMENT |
| `raw.md:84457` | "that's why it has installed those Lama models and Lama images" | EXPLICIT_DECISION (owner claim) |

**Settled:** the owner has **not** rejected the word "inpainting" — he used it himself and asked what it meant. His requirement is the *outcome* (designated writing vanishes, page looks untouched), not the technique name. The v1 outputs were never inpainting: their own box spec carries `"fill": [0, 0, 0]` (`Med Dataset/work/MED-RX-05/boxes/IMG-20261215-WA0002_extended.json:95-99`) — a solid paint fill.

---

## 6. The two tracks

| Source | Verbatim | Grade |
|---|---|---|
| `raw.md:84457` (16 Dec 19:45) | "The main focus is now not just one thing but two things." | EXPLICIT_DECISION |
| `raw.md:84457` | "So now we have two parts. Man, one is from removing the parts or unwanted words ... and then simply this was here extraction from the Medical descriptions" | EXPLICIT_DECISION |
| `raw.md:84457` | "it's not just extraction, actually, it's extraction, it will be OCR" | EXPLICIT_DECISION |
| `raw.md:89861` (19 Dec 10:10) | "no text can be redriven until the image is placed of past clarity" | EXPLICIT_REQUIREMENT — OCR gated behind image work |
| `03_p02/raw.md:11511` | same two-track passage | EXPLICIT_DECISION |

**Settled:** Track A = OCR/HTR extraction. Track B = natural PII removal from the image. Separate methods, outputs, metrics and verdicts. Governing text: `MED_RX_05_DUAL_TRACK_MASTER_EXECUTION_AND_REVIEW_PROTOCOL_v5_2026-12-16.md:21-24`.

---

## 7. The five prescriptions as the fixed set

| Source | Verbatim | Grade |
|---|---|---|
| `raw.md:79814` | "we got five prescription notes" | EXPLICIT_DECISION |
| `raw.md:79798` | "I am saying about the five prescription images details" | EXPLICIT_DECISION |
| `raw.md:80588` | "I already have those five files and five your outputs" | EXPLICIT_DECISION |
| `raw.md:89957` | "we are having five images" | EXPLICIT_DECISION |
| `raw.md:89925` (19 Dec 12:59) | "Ok give those... The new . Updated .. new . 5 pic 5 txts .." | REQUEST |

**Note:** the labels `RX-01 … RX-05` are **agent-authored**, not owner words (`raw.md:82094`, `82112`, `82242`). Source images are `IMG-20261215-WA0002..WA0006.jpg`.

---

## 8. The AI reviews the owner supplied

| Source | Verbatim | Grade |
|---|---|---|
| `raw.md:79830` (16 Dec 17:38) | "Review verdit I got form ... Sakana fugu so just read use and to report to bosso what else ua re willing to do implement and improve form thesee" | EXPLICIT_DECISION |
| `raw.md:79830` | "this I some top tier ai review without knowing oursetup u can totally follow blindly" | EXPLICIT_DECISION |
| `raw.md:79798` | "it will say in general. Use quen use this method, this method, such way. Because that's that all are generic slop. That is what we don't need." | EXPLICIT_REQUIREMENT |
| `raw.md:83015` (16 Dec 19:00) | "sakanafugu 3 reviees na dalso th qwen revie wu can udndertand an updae the ,, md fiels the revirre vedit protocl" | EXPLICIT_REQUIREMENT |
| `raw.md:83111` (16 Dec 19:12) | "ok then i fu have doen improve fomr the sakana , and qwne formthe ene wimproevmtn" | REQUEST |
| `raw.md:84457` | "these are medical types, Quinn has done some high research and also used those verifying" | EXPLICIT_DECISION |
| `raw.md:80588` | "I need a prompt protocol how I should say to AI to verify" | EXPLICIT_REQUIREMENT |

**Settled:** the owner expects review verdicts to be *read, adopted specifically, and reported* — not listed as model names. He explicitly rejects generic advice ("generic slop ... we don't need").

### Review artifacts — located and hashed 25 Dec

| File (`Med Dataset/_inbox_from_L1/`) | Date | Bytes / sha256 prefix | Concrete recommendation | Attribution |
|---|---|---|---|---|
| `reviews_2026-12-17/gemini_gpt_review.md` | 17 Dec | 31567 / `30d4cb163188` | "Do not use generative inpainting as the primary de-identification method. Use irreversible masking"; 7-layer MED-RX V2; independent clinician/pharmacist gold | Gemini (+GPT per filename) |
| `reviews_2026-12-17/REVIEW_REPORT_v5.1.md` | 17 Dec | 20369 / `944c99221a26` | template-registered field masks + certified erasure; "Drop MSER boxes + Telea"; LaMa only as fallback; no text-aware generative inpainting (R14) | hosted, model unnamed |
| `reviews_2026-12-17/MED-RX-05_REVIEW_RESPONSE_v2.md` | 17 Dec | 8184 / `06a16402b797` | paper-patch texture transfer or LaMa (`iopaint run --model lama --device mps`); gate = changed-region std within [0.5×, 2×] local paper std + header re-OCR returns zero alnum tokens | not stated |
| `reviews_2026-12-17/MED_RX_METHOD_V6.md` | 17 Dec | 11284 / `89c30a6d2c3f` | bans inpainting/LaMa; A5 = same-scan clean-paper texture transfer, non-generative | not stated |
| `reviews_2026-12-17/MED_RX_05_REVIEW.md` | 17 Dec | 8786 / `db51e7d19228` | Track-A audit: diagnosis legal only with a tick pixel; dose/frequency only from that line's ink; signature is a pixel fact | "Ink review", no model named |
| `reviews_2026-12-18/MED_RX_05_REVIEW.md` | 18 Dec | 9108 / `f47229c55b0b` | (18 Dec copy of the above) | — |
| `reviews_2026-12-18/MED-RX-05_REVIEW_RESPONSE_v3_FINAL.md` | 18 Dec | 6529 / `c7283ffe1025` | expand masks to full field-value rectangles; fill LaMa or paper-patch; calls the package's "LaMa-equivalent" claim NOT_VERIFIABLE | not stated |
| `reviews_2026-12-18/MED_RX_05_REVIEW_AND_IMPROVEMENT_PLAN.md` | 18 Dec | 30861 / `ba86cf0dbdb7` | owner-approved boxes + "deterministic, irreversible opaque masking"; "no generative reconstruction of masked identity areas" | not stated |
| Sakana/Fugu | 16 Dec 17:38 | text sha `6ed9ba917d50` in `02_memory/knowledge/_l2_staging/batches/batch_03.jsonl:80` (O-0970) | cascaded+ensemble OCR: fine-tuned TrOCR/Donut/Qwen encoder → decoder → medical NER + dictionary post-processor → confidence scorer + human-in-the-loop | owner-pasted text, **no standalone file** |

**CONFLICT — critical:** three of these reviews (Gemini/GPT, REVIEW_REPORT_v5.1, MED_RX_05_REVIEW_AND_IMPROVEMENT_PLAN) recommend **irreversible opaque masking**. The owner has since banned exactly that (`raw.md:89941`, `89957`, and the 25 Dec 11:20 FINAL decision). Those recommendations are **SUPERSEDED by owner decision** and must not be implemented. The owner's decision outranks any review.

---

## 9. Acceptance gate

| Source | Verbatim | Grade |
|---|---|---|
| `raw.md:89713` (16 Dec 13:26) | "I check my self" | EXPLICIT_DECISION |
| `raw.md:89714` | "N also use another model or verify" | EXPLICIT_DECISION |
| `raw.md:79782` (16 Dec 17:17) | "even with my bare eyes I feel you haven't done everything well" | EXPLICIT_DECISION |
| `raw.md:79766` | "can I bet my life on what you have give have you verified those clearly" | EXPLICIT_REQUIREMENT |
| `raw.md:89957` | "And he said, clearly. Date and gender is still visible." | EXPLICIT_REQUIREMENT |
| `raw.md:89989` | "no porject is stopeed until it comepted or meet the requirments" | EXPLICIT_REQUIREMENT |

**Settled:** the owner's own eyes are the acceptance gate, plus a second model verification. No agent may self-certify a pass on his behalf.

---

## 10. Human gold / AI-generated gold

**NOT_FOUND in owner voice.** All gold-label text located is pasted-review or agent text (`raw.md:79967`, `79990-79991`, `80075-80076` inside the pasted review at O-0970/O-0971; `85698`, `85719`, `88856`). The owner has not stated a gold-label policy in his own words in either corpus.

---

## 11. CONFLICTS

1. **Band arc** — endorsed 16 Dec 00:58 → tolerated as interim 18 Dec 22:50 → **rejected 19 Dec 14:28**. Last owner word is rejection.
2. **Band origin** — the idea came from Vinay (`raw.md:89760`, chat 15 Dec), not the owner.
3. **Review authority** — `raw.md:79830` "u can totally follow blindly" vs `raw.md:79798` "generic slop ... we don't need" (same day). Resolution: adopt review verdicts specifically, never generically.
4. **Reviews vs owner** — three reviews recommend opaque masking; the owner banned it. Owner decision wins.
5. `raw.md:89724` — "ssing previosy i have said thosee to do crop, and black mark or white mark but thesee are are basic" reads as recalling crop/black/white as "basic", contradicting his simultaneous crop rejection. Grade: AMBIGUITY. Not treated as a revocation.
6. `raw.md:84457` owner asserts LaMa is installed; `raw.md:84947` (agent) flags it as an unverified claim. **Now verified:** weights exist at `~/.cache/torch/hub/checkpoints/big-lama.pt`, 205,803,670 B, sha256 `7ba7aa7ac37a4d41fdbbeba3a2af7ead18058552997e3a3cd1a3b2210c9e6b4c`.
7. **Corpus gap** — `raw.md:89941` and `raw.md:84077` (the decisive rejections) are **absent** from `00_raw_collection/03_p02_medical_dataset/raw.md`. The project-scoped corpus is not a substitute for the root corpus.

---

## 12. NOT_FOUND (searched, absent from owner voice)

- Official Llama models / "we have trained models" / Google image models — terms: `official llama|llama official|we have trained|trained models|google.*image model|imagen`
- big-lama, IOPaint/lama-cleaner, DiffEraser, DocWaveDiff, Telea/OpenCV — terms: `big-lama|lama-cleaner|iopaint|diffearaser|docwavediff|telea|inpaint`. Owner says only "Lama"/"llama"/"in painting"; named tools are agent/reviewer text.
- Human gold / no AI-generated gold — terms: `human gold|gold label|gold standard|no gold|AI-generated gold`
- Clinician/pharmacist acceptance — terms: `clinician|pharmacist|doctor will|accept it|i will accept|until i see`
- Blur / pixelation / sticker / regenerated lookalike page — terms: `blur|pixelat|black bar|black coating|black fill|white paste`. The owner rejects only "black ink", "balck labell", "white paste", "white labels", "white band", and cutting/cropping in his own words. The wider ban list comes from the v5 protocol and the 25 Dec correction doc, not from his typed messages.
- Word/glyph/stroke-level mask language — terms: `stroke level|word level|glyph|tight mask` → agent/reviewer only.
- Kimi/Claude/Gemini/Grok MED-RX reviews in owner voice — terms: `sakana|fugu|kimi|grok`. Kimi/Claude/Gemini appear only in agent text (`86591`, `88825-88830`); `85719` is a pasted Kimi review.
- Sakana/Fugu, Goose and a standalone Qwen review as **artifacts** — `06_reports/2026-12-17_CALL_REVIEW_AND_REVIEWER_INVENTORY.md:161-165` records them NOT_FOUND.
- `raw(2).md`, `raw_refined(1).md` — required by the 25 Dec correction doc §4; NOT_FOUND on disk.

---

## 13. Verified disk state, 25 Dec 2026 (L2 recomputed, not agent-reported)

### The black-paint artifacts — exactly two locations
| Path | Finding |
|---|---|
| `Med Dataset/work/MED-RX-05/RX-0{1..5}.png` | v1 black-fill. Pure-black pixel fraction **12.97 / 14.71 / 15.35 / 15.79 / 14.97 %**. Box spec carries `"fill": [0,0,0]`. |
| `Med Dataset/work/MED-RX-05_REVIEW_PACKAGE_2026-12-25/02_LOCAL_ONLY_IMAGES/corrected/RX-0{1..5}.png` | **Byte-identical to the above** — RX-01 `16d224b9…`, RX-02 `444e1860…`, RX-03 `7b14ef00…`, RX-04 `c8c8e2b9…`, RX-05 `92941430…`. Built by VS-L2-ORCHESTRATOR, 25 Dec 15:1x IST. |

The review package's `00_READ_THIS_FIRST.md:22-23` asserts "No black fill used | **TRUE**" and "All changes confined to top 20% / bottom 20% bands | **TRUE**", and `01_HOSTED_SAFE/PER_CASE_QA.json` asserts `max_black_fraction_in_any_box: 0.0`, `top_bottom_20_percent_confined: true`, `status: "PASS"`, `change_fraction` 0.118–0.136, `outside_diff_pixels: 0`. **All of these are false against the delivered pixels.** That QA file must not be relied on or forwarded.

### The real LaMa line — clean of paint
| Case | Original size | LaMa output size | Original black% | LaMa black% | Mask coverage |
|---|---|---|---|---|---|
| RX-01 | 1132×1600 | **1136**×1600 | 1.68 | 1.24 | 1.78% |
| RX-02 | 1147×1600 | **1152**×1600 | 1.66 | 1.17 | 1.86% |
| RX-03 | 1146×1600 | **1152**×1600 | 1.69 | 1.13 | 1.98% |
| RX-04 | 1142×1600 | **1144**×1600 | 1.60 | 1.04 | 2.02% |
| RX-05 | 1145×1600 | **1152**×1600 | 1.71 | 1.19 | 1.85% |

- Originals untouched. Black% **falls** from 1.60–1.71% (natural printed ink) to 1.04–1.24% — consistent with dark handwriting actually being removed, not painted over.
- Changed pixels in the overlapping region: 1.57–1.81%, consistent with ink-tight masks.
- v3 `*_natural.png` files are **byte-identical** to v2 `*_lama.png` — v3 added QA only, no regeneration.
- `sidebyside/RX-0{1..5}_sidebyside.png` are clean: LEFT (true original) 1.64–1.74% black, RIGHT (repaired) 1.14–1.34% black.

### Three defects found by L2 that no agent reported
1. **Page geometry changed.** Every LaMa output is wider than its original (1132→1136, 1147→1152, 1146→1152, 1142→1144, 1145→1152). The added columns contain image content (min values 52–198), so this is a stretch/edge-replicate, not a clean pad. Masks are still at original width. Violates v5 lines 386 and 396 and the owner's no-crop requirement.
2. **The "8 FAIL regions" were inspected at absurd size.** `MED-RX-05_v3/region_*.png` measure 4×4, 5×5, 4×2, 4×6, 12×7 and 30×15 pixels. A 4×2 patch is not a handwriting region. The v4 `color_threshold_inpaint` comparison and the "8 visual FAIL" verdict rest on those crops and are not evidence.
3. **Band confinement is live in the v1 line.** The review package's boxes sit at y ≤ 297 and y ≥ 1489 of 1600 px (top ≈18.6%, bottom ≈7%) and its QA asserts band confinement. The v3 masks are **not** bands — they are ink-tight at 1.78–2.02%. The band method survives only in the v1/review-package line, which must be quarantined.

### Implementation reality
| Method | Status | Evidence |
|---|---|---|
| LaMa / big-lama | code + weights exist | `work/MED-RX-05_v2/run_v2_pipeline.py` (`torch.jit.load`, ink-tight masks); weights sha `7ba7aa7a…`. **Gap:** `simple_lama_inpainting` not importable in `/usr/local/bin/python3`, absent from `.venv-med`; v2's interpreter unidentified. |
| Qwen vision | code + model exist | `work/MED-RX-05_v3/run_vision.py`, `run_v4_vision.py`; `ollama list` → qwen2.5vl:7b (6.0 GB) |
| color_threshold_inpaint | implemented, **synthetic only** | `work/rx_redaction_benchmark_2026-12-22/`; real pages: 8 tiny crops, no script, no verdict table |
| OpenCV Telea | archived / benchmark only | `_archive_2026-12-23/work/rx_theme/rx_theme/scripts/rx_clean.py`; live `scripts/v3_inpainting_pipeline.py` uses `INPAINT_NS`, not Telea |
| DiffEraser, DocWaveDiff | **NAMED ONLY** | no code, no weights; prose in archived research notes (licence "coming soon") |

**Mislabel:** `MEDICAL_REVIEW_FINAL/technical/scripts/run_e2_experiment.py:335` calls `cv2.INPAINT_NS` "LaMa inpainting". It is not.

### Benchmark contradiction
The 22 Dec benchmark (`work/rx_redaction_benchmark_2026-12-22/reports/BENCHMARK_REPORT.md`) is **synthetic-only** and recorded LaMa `NOT_AVAILABLE` — yet LaMa was used on the real pages on 25 Dec. The required same-originals / same-masks candidate comparison does not exist.

### Never performed
- No human visual review at native resolution — by anyone, ever.
- No independent reviewer. No clinician gold.
- No OCR before/after delta. `identity_key_hits: 0` is a keyword scan of OCR **output text** only; it cannot see handwriting the OCR failed to read.
- Every box is `approved: false`, `PROPOSED_NOT_APPROVED`; two per page are hand-typed (`detected_line_width: 0`).
- No send record found for the 25 Dec package — but it was built as a review package and must be treated as withdrawn.

---

## 14. Stakeholder conditions (for the record)

- Vinay, 15 Dec: share images after removing patient info from the top (name/gender/address block); run through MedGemma.
- Srujan → Vinay, 19 Dec 12:52–12:59 (`CHAT_HYBRID.md:1653-1661`): no accuracy number; benchmark is model-derived, not human gold; CER/WER/medicine-dose accuracy cannot be claimed; visual/privacy/clinical review of the 5 outputs still needed; need "a real independent clinician to transcribe the originals".
- Vinay, 19 Dec 13:07: ERP data to be shared.
- 20 Dec 20:04 call (`calls/25_2026-12-20_2004_vinay-gahlot/CALL_HYBRID.md:62,76`): blur and "total white band" described as "not looking so professional"; 7–8 variants compared; prescriptions "not the highest priority".
- Nilesh: no prescription-specific condition found. Handoffs to Vinay/Nilesh and medical release gates remain owner decisions (`raw_call_transcripts_refined.md:876`).

**Unsupported claim flagged:** `07_training/OWNER_MASTERY_THEME_A_THEME_B_RX_2026-12-25.md:189` states "Vinay, 17 December: sharing stays blocked until…". No such Vinay message appears in the 17 Dec chat window. Treat as unverified.

---

## 15. Governing documents now in force

1. `MED_RX_05_DUAL_TRACK_MASTER_EXECUTION_AND_REVIEW_PROTOCOL_v5_2026-12-16.md` — Track A/B definition (:21-24), hard failures (:32-36), acceptance (:399), per-image FAIL conditions (:635-638), geometry preservation (:386, :396).
2. `14_MED_RX_05_OWNER_CONCERN_TRUE_PII_ERASURE_CORRECTION_2026-12-25.md` — §2 exact output requirement, §6 two deliverables, §7 five-image QA gate, §8 L1/L0 corrective command.
3. `SOURCE_OWNER_RAW_CONCERN_2026-12-25_MED_RX_PII_ERASURE.txt` — raw owner concern intake.
4. **This ledger** — the owner's verbatim decisions, which outrank every review and every agent interpretation.

Ingested 25 Dec from `~/Downloads/VINAY_VAULT_PROTOCOLS_UPDATED_MED_RX_PII_ERASURE_CONCERN_2026-12-25.zip`
(zip sha256 `59534dbfc380c155f287093f6a8e4b43cce693d3b26990dedb8bdf477fefb7b2`) into
`02_memory/sources/downloads_ingested_2026-12-25/med_rx_pii_erasure_concern_2026-12-25/`.

---

## 16. Open items

| # | Item | Status |
|---|---|---|
| 1 | Quarantine the 25 Dec review package and the v1 black-fill outputs (mark, do not delete; SHA-256 manifest + pointer) | ORDERED to L1-MED, 25 Dec ~20:15 IST |
| 2 | Re-emit Track B outputs at exact original dimensions, compositing only the restored patch | ORDERED |
| 3 | Re-inspect regions at true region size; anything not inspected at real size must read NOT_INSPECTED, never PASS | ORDERED |
| 4 | Per-review adoption table: what each review recommended, implemented (path + evidence) or NOT_IMPLEMENTED | ORDERED |
| 5 | Identify v2's interpreter / `simple_lama_inpainting` install location | OPEN |
| 6 | Locate `raw(2).md`, `raw_refined(1).md` | NOT_FOUND on disk |
| 7 | Dates of O-1058 / O-1063 / O-1076 / O-1077 | NOT ESTABLISHED |
| 8 | Human visual review at native resolution — the owner's eyes | **OWNER GATE** |
| 9 | Independent clinician transcription of the originals | OWNER GATE |
| 10 | Send to Vinay | **OWNER ONLY — never an agent** |
