# Vinay ledger: every ask, concern, suggestion and resource (chat 8 Sep to 3 Dec, 9 calls)

Sources: `02_memory/sources/whatsapp/_chat.txt` ("L" = line), `02_memory/sources/whatsapp/_chat_phone_2026-12-03.txt` ("phone L" = line), the pasted 1 Dec chat, and `02_memory/sources/transcripts/local_whisper/*.txt` (call date + timecode). Links: `02_memory/LINKS_REGISTER.csv`.
Status is set by the owning project from its disk (DONE+path / IN-PROGRESS / NOT-STARTED / GAP) in its return. L1 maintains this file.

## Vault Vision (South)
| ID | Date | What Vinay said, asked or gave | Source |
|---|---|---|---|
| VV-L01 | 9 Sep | Overall strategy deck; first focus: label the dataset we already have | L17-28, gslides 1wNio… |
| VV-L02 | 26 Sep | Read the 2 papers on tokenizer expansion for Indic and on RL's impact on Indic; "these 2 steps are in our current process" | L86-94, lnkd.in/p/dJP3X6k4 |
| VV-L03 | 26 Sep | "We will beat this accuracy" (benchmark post) | L96-97, lnkd.in/p/dPiFf8cp |
| VV-L04 | 30 Sep-1 Oct | A JEV-like classifier layer in between (language + which word); Laya as the open alternative | L136-143, L190 |
| VV-L05 | 1 Oct | Pipeline: DocLayout-YOLO localise, then crop, then IndicLID per block; fallback visual LID with trocr-indic. (Our open notes: DocLayout-YOLO is AGPL; IndicLID is text-only.) | L145-181 |
| VV-L06 | 1 Oct | Deep-feature font alignment to Noto / Sakal Bharati / gazette fonts; ChatGPT plans; the high-level approach doc | L186-216, chatgpt x2, gdoc 1zaF5… |
| VV-L07 | 6 Oct | Fully deterministic approach: map every akshara with its images, then a decision model; start with Hindi + English; run 3 approaches (Vinay's, Srujan's, hybrid); plan them in OpenCode | L262-290 |
| VV-L08 | 2-14 Oct | Data and method links: X (more data), agentic OCR (LlamaIndex), LightOn, Datalab/Surya posts | L225-344 |
| VV-L09 | 15-16 Oct | Methodology doc; revised architecture | gdoc 1K-_…, drive 128PI… |
| VV-L10 | 28 Oct | Jury: give annotation samples; the annotation method explained clearly | L608-659 |
| VV-L11 | 28 Oct | Names: VaultVision (M1), VisionAlpha (M2); the "Vault" naming convention | L492-513 |
| VV-L12 | 4 Nov | Deck: add Bodhan to the benchmark table; state the plan to beat Sarvam and the target accuracy | call 04-11 21:07 |
| VV-L13 | 4 Nov | Slides: a heading must carry the message; real sample outputs, one page per output | call 04-11 22:08 |
| VV-L14 | 5 Nov | Ditch Bodhan; build on a fully open-source model so we can commercialise | L769-772 |
| VV-L15 | 11 Nov | Base on open models with an Indic tokenizer (Qwen, Paddle, Surya), or add Indic tokenizers; the work built on top is the right direction; a best-model options report | call 11-11 01:28-06:25 |
| VV-L16 | 11 Nov | 2-3 winter interns for the OCR roles | call 11-11 04:25-04:50 |
| VV-L17 | 12 Nov | Develop first, then sell; use the Vaultstack GPU; compare with Vinay's plan doc | L824-836, gdoc 1y1oh… |
| VV-L18 | 13 Nov | The five answers: the hackathon data is ours; the 2-lakh pages are usable (mostly PDFs; typed text via Wikipedia+Noto); add a non-Chinese base (Mistral/NVIDIA); a 2-3 line compute write-up for his CTO; a labelling SOP with samples and a screen recording (Vinay hires and operationalises) | call 13-11 02:19-08:46 |
| VV-L19 | 13 Nov | Vinay sets up the 2-lakh data on his system so we can use the GPU | call 13-11 10:18-11:20 |
| VV-L20 | 29 Nov | OCR continues; watch Indic encoder releases; how Bodhan was built on Qwen VLM | call 29-11 03:51-07:00 |

## RAG-RL
| ID | Date | Item | Source |
|---|---|---|---|
| RR-L01 | 13 Nov | Implement the MIT RAG+RL (ARI) paper for due diligence; good demos for the Singapore FinTech Festival | call 13-11 27:14-33:12, L860 |
| RR-L02 | 13 Nov | Vinay's products: the due-diligence app (rules, deterministic), autonomous research (a PE 50-60 point list, on-prem), the search product (Firecrawl, no Google); suggested Mirofish and Kimi ultra mode for research | call 13-11 16:03-20:18, 40:24 |
| RR-L03 | 14 Nov | The brief: compliance retrieval + rule check with full source; compare ARI vs simple RAG vs deterministic | call 14-11 07:02-13:38 |
| RR-L04 | 17 Nov | Explain it simply, in your own mental model; why no-training beats BM25 and training collapses | call 17-11 07.26 |
| RR-L05 | 17 Nov | Processing time at 10,000 documents; index/TOC-first ranking idea | call 17-11 07.43 01:08-01:34, 00:29 |
| RR-L06 | 17 Nov | The checklist is fixed; map documents deterministically per point; the team's deterministic tool exists; share the findings with the professor (MIT collaboration) | call 17-11 07.43 14:26-16:31 |
| RR-L07 | 17 Nov | Which method got the highest evidence recall; summary of the LinkedIn post | L945-948 |
| RR-L08 | 23 Nov | "Check this one" (LinkedIn) | L1015 |
| RR-L09 | 29 Nov | Reproduce the intern's method; make the engine beat any player on financial accuracy; banks interested; sale in 1-2 months | call 29-11 |

## Medical Dataset
| ID | Date | Item | Source |
|---|---|---|---|
| MD-L01 | 29 Oct | After OCR: an air-gapped model deployment on CPU for healthcare | L670 |
| MD-L02 | 29 Nov | Remove PII (blank it) before any fine-tuning; datasets for frontier companies; a CPU-based fine-tune idea | call 29-11 02:18-08:23 |
| MD-L03 | 1 Dec | Samples on Drive: make these audio ready for model training; check what pre-processing training needs | pasted 1 Dec |

## Portfolio / working relationship (L1 holds these; not dispatched)
| ID | Item | Source |
|---|---|---|
| PF-L01 | Short plain summaries in Srujan's own words; read every line; "we/our"; check AI output | L824, L986; calls 13-11 00:00-02:02, 17-11 07.26 |
| PF-L02 | Confidentiality and full focus: Vault Stack access and work are not used outside | call 28-11 |
| PF-L03 | Weekly 30-minute sync | call 13-11 38:52 |
| PF-L04 | Ownership like a startup ("that's how you get equity"); trust; full-time onboarding intent | call 28-11 11:39-12:02, L7, L60 |
| PF-L05 | Follow AI leaders on X; distribution and security are where things are going; YC lists 1-2 years back | call 13-11 11:46-15:01, 33:31 |
| PF-L06 | Offer letter (8, 17 Sep); payment form (10 Nov) | L7, L60, L789 |

## Added 3 Dec (second pass over the chat): Srujan's proposals Vinay endorsed, and the decision-relevant facts
| ID | Date | Item | Vinay's response | Source |
|---|---|---|---|---|
| VV-L21 | 29 Sep | Srujan's researched methods: GRPO/RLVR with binary unit-test rewards (olmOCR 2, LightOnOCR-2-1B); region-aware data + progressive post-training (PaddleOCR-VL 1.6); single-VLM layout+text+reading order (dots.ocr: licence later found to forbid document scanning, 13 Nov); task-arithmetic checkpoint merging + temperature calibration; mmBERT/Laya System-1 classifier; 5M synthetic OCR + LoRA SFT + visual CoT | "Looks good... brainstorm and finalise" | L102-114, L839 |
| VV-L22 | 6 Oct | Beat Sarvam by changing the game: (1) agentic verifier OCR (output + code that proves it, e.g. table sums); (2) test-time compute: 8 candidates + small verifier (Laya); (3) historic/degraded-document moat (land records, court stamps, carbon copies, faxed IDs; 20M synthetic degraded documents) | "This looks good" | L240-260 |
| VV-L23 | 1 Oct | Srujan's training gate: IIIT Bengali validation ≥ 92%, independent writers ≥ 85%, GPU capped at 6 h; profile 1,000 of the 2-lakh pages, then a 300-page hand-checked test set | no explicit answer | L200-214 |
| VV-L24 | 14 Oct | Measured: best system 76.10% exact on the 5,344 Bengali words vs Bodhan 62.84% | - | L382 |
| VV-L25 | 28 Oct | Annotation story for the jury: synthetic Wikipedia/Noto lines (13k per language); 3 label tiers never pooled (300 human gold, 825 PDF-layer, 158 Sarvam-bench); 274 of 400 pages dropped for thin or corrupt text; for real scans, two passes + adjudication at ≥ 98% char agreement, about 491 annotator-hours, AI4Bharat Shoonya for scale | "Provide the annotation samples"; he would email the jury | L627-659 |
| VV-L26 | 13 Nov | Broken PDF text layers in Urdu, Punjabi, Odia and Malayalam: check before scoring; dots.ocr dropped (licence) | - | L839 |
| RR-L10 | 14 Nov | Srujan's ARI critique: ACL/permission leakage (→ permission-isolated per-role adapters), drift on live corpora (→ temporal decay/EWC rollback), cross-encoder latency at scale (→ distil into a bi-encoder/ColBERT); product: a stateful retrieval proxy with outcome-verified rewards | "This looks good to go. Valid concerns over access control" | L880-923 |
| RR-L11 | 17 Nov | Thesis: the dangerous error is a figure from the wrong year that still reconciles. Bind each figure to its period, check it against the previous filing, stay silent on absence. The product certifies figures (figure, period, scope, arithmetic proof) | (call followed; Vinay agreed timeline matters) | L969-977; call 17-11 07.43 06:18-06:36 |
| RR-L12 | 16-18 Nov | The reports sent: checklist update, summary, short note, detailed report, professor findings note | "Man.. summary please" | L944-986 |
| PF-L07 | 29 Oct | Vinay: experienced team doing enterprise air-gapped pilots; YC categories 10 and 11 relevant | - | L663-670 |
| PF-L08 | 6 Oct | "Use open code to plan these experiments"; OpenCode free models; Srujan leads ("You can take the lead") | - | L276-287 |
| RR-L13 | 3 Dec | Vinay asks "Any experiment results?"; Srujan asks which result and priority. No answer is present in the export. | awaiting clarification; verified results go in Srujan's evening draft | phone L1104-1120 |
| RR-L14 | 13 Nov-18 Nov | Phone export supplies five new RAG-RL attachments: 13 Nov PDF, 14 Nov access-control images/DOCX, and 18 Nov short note | files routed to `RAGRL/_inbox_from_L1/`; classification pending | phone L901, L956, L964, L968, L1028; `phone_2026-12-03_index.json` |
| PF-L09 | 3 Dec | Srujan reports all three projects running with parallel agents and the new control plane; Vinay responds "Good" | recorded; no automated reply | phone L1110-1116 |
