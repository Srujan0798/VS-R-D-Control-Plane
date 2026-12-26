# MED-RX-05 — FINAL REVIEW RESPONSE v3 (Authoritative PNGs received, 17 Dec 2026)

**Package:** 19 files incl. the 5 authoritative modified PNGs (`RX-01.png`–`RX-05.png`), 5 originals + manifest, 5 extraction TXTs, consolidated JSON, `PROTOCOL_v5.1.md` (consolidated), compact ZIP.
**Lineage status:** Track A/B outputs = non-authoritative incident evidence (hosted-route exposure documented in protocol §5). This audit verified *bytes and pixels only*; scoring/GO use remains prohibited until clean-lineage re-run.

---

## 1. PACKAGE INTEGRITY — ALL VERIFIED (no second-hand claims remain)

| Check | Result |
|---|---|
| Originals vs `SHA256_MANIFEST.txt` | **5/5 OK** |
| Modified PNGs vs protocol manifest hashes (`4885e555…` `fe187409…` `d116f43b…` `9804c4d7…` `bda57087…`) | **5/5 OK** — received PNGs ARE the authoritative E1 PNGs |
| PNG chunk audit | **5/5 clean** — `IHDR + IDAT×N + IEND` only; zero `tEXt`/`iTXt`/`zTXt`/`eXIf` (protocol claim independently VERIFIED) |
| Geometry original↔PNG | **5/5 identical** (1132–1145×1600) |
| PNG ↔ JPG-95 preview agreement | mean abs diff 0.33–0.51 → prior preview-based audit fully representative of PNGs |

---

## 2. PIPELINE A — VERDICT: **FAIL** (scores unchanged from v2: 55/40/60/40/55)

MEASURED on authoritative PNGs (diff vs originals, threshold |Δ|>25):

| Metric | RX-01 | RX-02 | RX-03 | RX-04 | RX-05 |
|---|---|---|---|---|---|
| Changed px (mask footprint) | 3,037 (0.168%) | 3,335 (0.182%) | 3,214 (0.175%) | 3,972 (0.217%) | 2,945 (0.161%) |
| Changed y-range | [186,295] | [196,298] | [190,299] | [191,294] | [196,296] |
| Fill mean (RGB) | 250.6/250.2/252.8 | 252.3/252.1/253.6 | 252.4/251.8/253.6 | 252.2/252.1/253.7 | 251.3/251.0/253.3 |
| **Fill std vs paper std** | **3.8–4.2 vs 39.6** | **2.1–2.4 vs 16.8** | **2.0–2.2 vs 14.7** | **2.2 vs 23.0** | **2.7–2.8 vs 14.8** |
| Clinical zone (y>300) | untouched ✓ | untouched ✓ | untouched ✓ | untouched ✓ | untouched ✓ |

**PASS:** geometry 5/5; lossless unmasked compositing 5/5 (≤0.22% changed, all in header value rows); metadata/flattening 5/5; clinical preservation 5/5 (quantitative — zero changes below y≈300; signatures, Rx, vitals handwriting pixel-intact).
**FAIL (unchanged, now VERIFIED on authoritative bytes):**
1. **Target removal** — readable ghost remnants: RX-02 name prefix + gender + full age + alias/entry digits; RX-04 gender/age/alias/entry digits; RX-05 gender; **visit Date fully readable on 5/5** (never masked).
2. **Natural reconstruction** — fills are textureless (std ≈ 2–4 vs paper 14–40, i.e. ~1/10 grain): visible as flat speckle + dotted ghost halos at 100% zoom.

**Next correction (deterministic, unchanged):** expand masks to full field-value rectangles (colon→column end), add `Date`/`Alias No`/`Entry No` values to the mask list, fill with LaMa or paper-patch texture transfer; gate = header re-OCR returns zero alnum tokens in value zones AND fill-std within [0.5×,2×] paper-std.

## 3. PIPELINE B — VERDICT: **FAIL** (structured JSON audit adds 5 new findings)

Verified against authoritative PNGs:

| # | Finding | Severity |
|---|---|---|
| 1 | Diagnosis field = verbatim printed checkbox template on **5/5** (no box ticked on any form) | MAJOR hallucination — hard fail |
| 2 | Investigations = printed template on 3/5 (RX-02/03/05); empty/inconsistent on RX-01/04; handwritten X-ray on RX-05 dropped | MAJOR |
| 3 | **`Signature: False` on 5/5 TXTs — signatures VERIFIED present in all 5 PNGs** | MAJOR regression |
| 4 | RX-05 `next_review = "12/10"` — PNG shows `13/10/26` | Observable factual error |
| 5 | Complaints guessed on illegible scribbles: RX-04 `P2`, RX-05 `RTH` (must be `[unclear]`) | Policy violation |
| 6 | **JSON internal contradiction (RX-01):** all 11 medication lines flagged `ILLEGIBLE` in `uncertain_lines`, yet structured drug names/doses emitted anyway — uncertainty flag is decorative | MAJOR (trust collapse) |
| 7 | **Phantom lines (RX-02):** `uncertain_lines` lists rx_08–rx_30 (23 lines) while only 7 medications exist — hallucinated line inventory | MAJOR |
| 8 | **Schema violation (RX-04):** `uncertain_lines` nested inside a medication object; empty drug tokens (`T 200 TDS 20`) | MAJOR |
| 9 | **Metadata-content contradiction (all):** `"method": "...template stripping"` while template text present in output 5/5 | MAJOR (method claim false) |
| 10 | Confabulated fields: RX-05 `past_history "GHT"` (no legible past-history content), `Cetux`/`Acm MR`/`Gaba JNT` style unsupported drug strings | MINOR–MAJOR |

**Correct in v5.1 (credit):** RX-01 complaint+past-history correct; RX-03 BP 100/80 correct; RX-03 notes no longer leak Rx text; RX-02 duplicate syrup fixed; PII fields `[MASKED]` everywhere; schema_version/run metadata present.

**Scores:** RX-01: 42 | RX-02: 38 | RX-03: 45 | RX-04: 30 | RX-05: 35.

## 4. CONSISTENT RECOMMENDATION SET (unchanged direction, now all VERIFIED)

1. **Deterministic mask v2** (full field rectangles + Date/Alias/Entry + texture-matched fill) → re-run diff harness (unchanged ≤0.3%, y≤300, fill-std gate, header re-OCR = 0 tokens).
2. **Deterministic template stripper** (OCR blank form once; hard-strip template strings from dx/inv/vitals; keep handwritten additions like X-ray via ink-color/position segmentation — exactly the W1 plan in `NEXT_ROUND_TEMPLATE_STRIP_PLAN.json`; ADOPT).
3. **Crop-based field passes** for signature/date/complaint; char-constrained date decode; complaint = transcribe-or-`[unclear]`.
4. **Kill decorative uncertainty:** if a line is marked ILLEGIBLE, its structured fields must be null — validator-enforced (fixes findings 6–8).
5. **Human gold transcription** (designated independent reviewer) on the 5 clean-lineage outputs — only then can any accuracy number exist. Model-derived pseudo-gold stays banned.
6. Re-run everything on the **local-only clean route**; no hosted models (incident still OPEN per protocol).

## 5. TRUTH LABELS
Manifest 5/5, PNG hashes 5/5, chunk audit 5/5, geometry 5/5, fill stats, y-ranges, changed-px counts, signatures-present-in-PNGs, date-read error, template transcription 5/5: **VERIFIED/MEASURED (this audit, authoritative bytes).**
Canonical clean-lineage PASS receipts (MECHANICAL_QA/OCR_QA/Hack7): **NOT_VERIFIABLE here (files reside on owner Mac; not in any received package).**
`"LaMa-equivalent inpainting"` method claim: **NOT_VERIFIABLE** (plausible for small masks; no model artifact in package).
