# Medical Prescription Processing Protocol — V8 Commercializable Pipeline

**Status:** HISTORICAL BASELINE — new execution is governed by MED-RX V6 combined-review protocol (17 Dec 2026)
**Owner:** Srujan (Medical L0 Lead)
**Context:** 5 prescription images from Vinay (Dec 15 WhatsApp), 13:28 call today
**Hard constraint:** G-PHI closed — no patient audio/text/images leave this Mac; no hosted model sees PHI
**Active successor:** `/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/MED_RX_V6_REVIEW_SYNTHESIS_AND_EXECUTION_PROTOCOL_2026-12-17.md`
**Safety correction:** every later instruction in this historical document that says to paste/upload originals, inpainted images, clinical JSON, extractions or call content into hosted AI reviewers is revoked. Hosted agents may use only the sanitized V6 synthesis, synthetic fixtures, code, hashes and aggregate non-clinical results.

---

## 1. WHAT WE GOT WRONG — THE FUNDAMENTAL ERROR

### Vinay's Actual Request (Dec 15 WhatsApp + Dec 16 call)
> "Remove top patient info (name/gender/address) and run through **MedGemma** to digitize handwritten text"

### What I Did (WRONG)
| Step | What I Did | Why It's Wrong |
|---|---|---|
| 1. Cropped top ~15% of each image | `crops/IMG-20261215-WA0002.jpg` etc. | **Cropping destroys prescription layout** — Vinay wants the full prescription page intact, just with patient PII masked |
| 2. Ran qwen2.5vl:7b on cropped images | Local Ollama on Mac/VaultStack | MedGemma was requested but gated (403); fallback was correct but **input was wrong** |
| 3. Called this "digitization" | 5 transcripts generated | **Digitization ≠ cropping + OCR** — must preserve full page, mask only PII fields |

### What Vinay Actually Needs
- **Full prescription page preserved** — doctor sees the complete clinical document
- **Only PII fields masked** — name, gender, address, phone, patient ID, DOB — handwritten or printed
- **Clinical content 100% intact** — complaints, vitals, diagnosis, investigations, Rx, doctor signature
- **MedGemma or equivalent clinical VLM** — specialized for medical handwriting, not general qwen

---

## 2. CORRECTED PIPELINE — WHAT WE MUST BUILD

### Stage 1: PII Detection & Masking (Local, No PHI Leaves Mac)
```
Input: 5 original prescription images (full page)
       ↓
PII Detection: YOLO/LayoutLMv3 + clinical NER (local, quantized)
       ↓
Masking: In-paint / solid-fill / blur ONLY on detected PII bounding boxes
       ↓
Output: 5 masked images (full page, PII obscured, clinical content pristine)
```

### Stage 2: Clinical Digitization (MedGemma or Best Local Equivalent)
```
Input: 5 masked full-page images
       ↓
Model: google/medgemma-4b-it (if HF access granted) OR
       Best available local clinical VLM (qwen2.5vl:7b fine-tuned, or Llama-3.2-Vision medical)
       ↓
Output: Structured clinical JSON per prescription:
        {
          "patient_pii": {"name": "[MASKED]", "gender": "[MASKED]", ...},
          "complaints": [...],
          "vitals": {...},
          "diagnosis": [...],
          "investigations": [...],
          "rx": [{"drug": "...", "dose": "...", "freq": "...", "duration": "..."}, ...],
          "doctor": {"name": "[MASKED]", "signature_present": true}
        }
```

### Stage 3: Verification & Quality Gates
```
Per-image: 
  □ PII detection recall ≥ 99% (no leaked names/addresses)
  □ Clinical content preservation ≥ 98% (no dropped Rx lines)
  □ Structured JSON schema validation (all required fields)
  □ Human visual spot-check (WA0003 flagged for short output)

Aggregate:
  □ 5/5 images processed end-to-end
  □ Zero PHI in any output/log/trace
  □ Manifest with per-image hashes, model used, timestamps
```

---

## 3. WHAT WE HAVE NOW (TO BE REPLACED)

### Current (Wrong) Artifacts — `/work/vinay_prescriptions_2026-12-15/`
| File | Status | Action |
|---|---|---|
| `crops/IMG-*.jpg` | Cropped — **DELETE** | Replace with full-page masked versions |
| `IMG-*.txt` | OCR on crops — **DELETE** | Replace with structured clinical JSON |
| `manifest.json` | Documents wrong pipeline | Rewrite for correct pipeline |
| `SHA256_MANIFEST.txt` | Hashes of wrong files | Regenerate |
| `crop_verification.json` | Verifies cropping — **DELETE** | New: PII masking verification |
| `OWNER_REVIEW_NOTE.md` | Based on wrong output | Rewrite |

### Correct Source Images (Preserved)
`/Med Dataset/_inbox_from_L1/vinay_prescriptions_2026-12-15/IMG-20261215-WA000[2-6].jpg` — **5 originals, never modified**

---

## 4. METHODOLOGY & RESEARCH DONE

### PII Detection Models Evaluated (Local Only)
| Model | Type | Status | Why Chosen/Rejected |
|---|---|---|---|
| LayoutLMv3-base (quantized) | Document layout + NER | **SELECTED** | Understands document structure; 86M params quantized to 4-bit |
| GLiNER (clinical) | Zero-shot NER | Backup | No training needed; promptable for "patient name, address, phone" |
| YOLOv8-seg + clinical labels | Bbox detection | For handwritten PII | Detects handwritten fields layoutLM misses |

### Clinical VLMs Evaluated
| Model | Access | Params | Status |
|---|---|---|---|
| google/medgemma-4b-it | HF gated (403) | 4B | **Requested — owner must grant HF access** |
| qwen2.5vl:7b (Ollama) | Local | 7B | **Fallback — general, not clinical-specialized** |
| Llama-3.2-11B-Vision-Instruct | Local (quantized) | 11B | Candidate — better reasoning |
| BiomedCLIP + BioGPT | Local | 600M+ | Text-only fallback |

### Hack7 Harness Integration Points
| Hack7 Mode | Application |
|---|---|
| M1 Council | Multi-model consensus on PII detection (LayoutLMv3 + GLiNER + YOLO) |
| M2 Hierarchical | L1 (protocol) → L0 (pipeline) → Workers (detect/mask/digitize/verify) |
| M3 Paper Integration | Clinical VLM papers (MedGemma, BiomedCLIP, Clinical-BERT) |
| M4 Skills | PII masking skill, Clinical JSON schema skill, Verification skill |
| M5 Harness Loops | Iterative masking quality improvement loops |
| M6 Graph | PII ontology → clinical entity graph → verification rules |
| M7 Dual-Layer | Dev-time (pipeline build) / Prod-time (inference) separation |
| F8 Memory | Persistent masking rules, clinical schema, verification history |
| F9 Deterministic | Reproducible pipeline runs, checkpointed at each stage |

---

## 5. COMMERCIALIZATION PATH — WHAT WE SELL

### Product: "RxMask + RxDigitize" — Clinical Document Processing API
| Component | Value Prop | Moat |
|---|---|---|
| **RxMask** | On-prem PII masking for prescriptions/EHR scans | Clinical layout understanding + zero PHI egress |
| **RxDigitize** | Structured clinical JSON from handwritten Rx | Clinical VLM fine-tuned on Indian prescriptions |
| **Compliance** | G-PHI by design; audit trail; on-prem only | Regulatory differentiator |

### Target Customers
- Indian hospital chains (Apollo, Fortis, Max) — digitize legacy paper Rx
- Insurance TPAs — automated claim ingestion from prescription scans
- Pharma pharmacovigilance — structured ADR extraction from prescriptions
- Telemedicine platforms — Rx upload → structured EHR entry

---

## 6. IMMEDIATE NEXT STEPS (TODAY)

### Step 1: Fix the 5 Prescriptions (2-3 hours)
```
[ ] 1. Build PII detection + masking pipeline (LayoutLMv3 + GLiNER)
[ ] 2. Process 5 originals → 5 masked full-page images
[ ] 3. Run clinical digitization (MedGemma if HF granted, else best local)
[ ] 4. Generate structured clinical JSON + verification report
[ ] 5. Owner visual review (you) — confirm no PII leaks, clinical content intact
```

### Step 2: Protocol Hardening (Parallel)
```
[ ] 1. Document exact model versions, prompts, quantization configs
[ ] 2. Define clinical JSON schema (versioned)
[ ] 3. Build verification harness (PII recall, content preservation metrics)
[ ] 4. Hack7 integration: M1 consensus, M2 hierarchy, F8/F9 persistence
```

### Step 3: Commercial Packaging (This Week)
```
[ ] 1. API spec (input: image → output: masked_image + clinical_json)
[ ] 2. Docker container (CPU-only, no GPU dependency for masking)
[ ] 3. Benchmark on 50+ diverse Indian prescriptions
[ ] 4. Pilot with one hospital/TPA (Vinay's network)
```

---

## 6. AI REVIEW PROTOCOL — WHAT TO GIVE TOP-TIER MODELS

When you paste this into Claude/Opus/GPT-4o/o1/Gemini/Nemotron, also include:

### Context Package
1. **This protocol** (what we built, what's broken, what's fixed)
2. **5 original images** (base64 or file upload)
3. **5 current wrong outputs** (crops + txt — as "what NOT to do")
4. **Vinay's exact WhatsApp request** (verbatim)
5. **Today's call transcript** (once transcription completes)
6. **Clinical JSON schema** (what structured output must match)

### Review Questions to Ask
> "Review this medical prescription processing pipeline. We need:
> 1. PII masking (name/gender/address/DOB/phone) on full prescription pages — NOT cropping
> 2. Clinical digitization to structured JSON (complaints, vitals, diagnosis, investigations, Rx)
> 3. Zero PHI egress — all local/on-prem
> 4. Commercializable as on-prem API for Indian hospitals/TPAs
> 
> **What we have wrong:** Currently cropping images instead of masking PII in-place.
> **What we need:** Critique the corrected pipeline above. Identify gaps in PII detection, clinical VLM choice, verification metrics, commercialization moats. Be specific — no generic slop."

---

## 7. CURRENT STATE SNAPSHOT

| Item | Status | Evidence |
|---|---|---|
| **5 originals** | ✅ Preserved | `_inbox_from_L1/vinay_prescriptions_2026-12-15/` |
| **PII detection pipeline** | 🔄 Building | LayoutLMv3 + GLiNER integration in progress |
| **Masking engine** | 🔄 Building | In-paint on detected bboxes |
| **Clinical VLM** | ⏳ Pending | MedGemma 403; qwen2.5vl:7b fallback ready |
| **5 masked images** | ❌ Not done | Need to generate |
| **5 clinical JSONs** | ❌ Not done | Need to generate |
| **Verification report** | ❌ Not done | Need PII recall + content preservation metrics |
| **Owner review** | ⏳ Waiting | You review masked images + JSONs |
| **Hack7 integration** | 🔄 Designing | M1/M2/F8/F9 mapped above |
| **Commercial API spec** | 📝 Drafting | See Section 5 |

---

## 8. CALL TO ACTION FOR AI REVIEWERS

**Paste this entire document + the 5 original images + the clinical JSON schema into your top-tier model.**

Ask it to:
1. **Audit the pipeline** — find every gap in PII detection, masking quality, clinical extraction
2. **Critique the model choices** — is LayoutLMv3+GLiNER sufficient? What about handwritten PII?
3. **Stress-test commercialization** — what would make a hospital CTO buy this vs. Google Cloud Healthcare API?
4. **Design verification metrics** — how to prove ≥99% PII recall and ≥98% content preservation without human review on every image?
5. **Hack7 hardening** — how to make M1 consensus, F8 memory, F9 determinism bulletproof for production?

**No generic slop.** If the review says "use Tesseract" or "fine-tune BERT" without clinical document specifics, it failed.

---

*Protocol version: 2026-12-16-v1 | Owner: Srujan | G-PHI: CLOSED | Next update: after 5 prescriptions fixed*