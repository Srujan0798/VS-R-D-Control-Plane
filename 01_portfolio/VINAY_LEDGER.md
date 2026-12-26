# Vinay ledger: every ask, concern, suggestion and resource (chat 8 Sep to 7 Dec, 11 calls + community exports)

Sources: `02_memory/sources/whatsapp/_chat.txt` ("L" = line), `02_memory/sources/whatsapp/_chat_2026-12-05.txt` ("chat261205 L" = line), the pasted 1 Dec chat, and `02_memory/sources/transcripts/local_whisper/*.txt` / `02_memory/knowledge/calls/call_*.checked.json` (call date + timecode). Links: `02_memory/LINKS_REGISTER.csv`.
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
| RR-L13 | 3 Dec | Vinay asks "Any experiment results?" -> resolved 4:55 pm Dec 3: Vinay specifies `"rag RL"` + shares AravSrinivas X post (`"Let's speed up things"`); Srujan sends 3 Dec RAG-RL Word pair at 7:46 pm | RAG-RL reports sent 3 Dec 19:46; next: complete 12-company coverage fix (RR-L14/L15) | chat261205 L1152-1174 |
| RR-L14 | 13 Nov-18 Nov | Phone export 5 Nov 13–18 attachments (`DOC-20261113-WA0002.pdf`, `DOC-20261114-WA0005.docx`, `IMG-20261114-WA0004/0006.jpg`, `RAGRL - Short note - 2026-11-18.docx`) | Purged 5 Dec from `RAGRL/_inbox_from_L1/` after confirming all 5 were outbound messages sent by Srujan (`no need`), per Standing Order L31 | chat261205 L945, L1000, L1008, L1012, L1072 |
| PF-L09 | 3 Dec | Srujan reports all three projects running with parallel agents and the new control plane; Vinay responds "Good" | recorded; no automated reply | chat261205 L1156-1160 |

## Added 4–5 Dec (Call 10 `call_2026-12-04_1347` + WhatsApp Dec 3–4 `_chat_2026-12-05.txt`)
| ID | Date | Item | Source |
|---|---|---|---|
| RR-L15 | 4 Dec | Complete the 12-company test and share the 12-company datasets/filings with Vinay; a previously shared WhatsApp folder failed to reopen and was fixed live on the call (`"Yes, I got it."`) | `call_2026-12-04_1347` 00:57-03:03 |
| RR-L16 | 4 Dec | Vinay's own HF + ChatGPT financial page-finding experiment: created samples with crore figures (`2.1 CR, 11 CR, 30 CR`), ChatGPT (even with plugins) converted them into wrong zero counts; Srujan explained plugins/Deep Research and why online chat agents underperform local IDE/ADE agents | `call_2026-12-04_1347` 07:16-10:01 |
| RR-L16a | 4 Dec | Method clarity gap: `"which method exactly we are, you are experimenting and that was not clear from the text"` | `call_2026-12-04_1347` 03:08-03:19 |
| MD-L04 | 4 Dec | Medical results exist on hold pending review; Vinay: `"just review it and share it with me"` (patient data stays local; aggregates only) | `call_2026-12-04_1347` 06:31-07:01 |
| PF-L10 | 4 Dec | Nailesh messaged about agents/models; directed to chat with Srujan about agent setup; Srujan shared stack (free models + Claude + X CLI Grok Rs. 3,000->700 glitch) | `call_2026-12-04_1347` 04:02-05:33 |
| PF-L11 | 4 Dec | Srujan pitched ADE harnesses (Orca `orca.dev`, T3, Paradev — `"the harness and the OS"`, sending `@alexmichael` chart `IMG-20261203-WA0008.jpg` at 13:59) and suggested developers set them up on the server side; Vinay confirmed he deleted Claude Desktop over privacy concerns and supports open local harnesses with own/on-prem providers | `call_2026-12-04_1347` 10:01-15:17, chat261205 L1182 |
| PF-L11b | 4 Dec | Vinay offered an extra MacBook to be repaired at an Apple center and kept free of proprietary info for ADE experiments (`"no like proprietary information on things are there"`) | `call_2026-12-04_1347` 15:19-15:44 |
| PF-L12 | 4 Dec | Reporting friction: `"these are agent generated things when where is your mind what's next to do"` — every update must open with Srujan's own thinking and explicit next steps | `call_2026-12-04_1347` 00:16-00:37 |
| PF-L13 | 4 Dec | Vinay asked for Srujan's Twitter follower list; Srujan taught comment-graph sourcing; Vinay also shared LinkedIn (`gmdY67QQ`) and YuanGao31 X video | `call_2026-12-04_1347` 15:49-16:37, chat261205 L1179, L1183 |
| VV-L28 | 4 Dec | Vinay shared NVIDIA Nemotron + Open Indic Data Pipeline (2.8T Tokens) slide (`IMG-20261204-WA0000.jpg`, routed to `South/docs/knowledge/vinay_shared/2026-12-04_vinay_nemotron_indic_data.jpg`) | chat261205 L1180 |

## Added 7 Dec (Call 11 `2026-12-07_call_vinay_003`: recorded 4m24s tail + Srujan expanded account of unrecorded 16 min)
| ID | Date | Item | Source |
|---|---|---|---|
| RR-L18 | 7 Dec | 10-12 min RAG-RL push: stop repeating old RAG/rules; the MIT professor's RAG+RL paper (like his early JEV work) is our frontier edge — explain what new RL/RAG methods are running, compare Qwen vs Kimi, ship executable client outputs, and study RL basics deeply this week + run clean RL experiments (Vinay reads in parallel) | `2026-12-07_call_vinay_003` (16m account + tail 02:08-03:42) |
| MD-L05 | 7 Dec | "Not the report": strip PII from the exact Bengali audio samples Vinay shared and send playable de-identified audio files so he can listen; pause extra medical training/benchmarking effort until core RL basics and audio delivery are done | `2026-12-07_call_vinay_003` (tail 00:11-01:46, 03:26-03:32) |
| VV-L29 | 7 Dec | Vault Vision scolding: why was training stopped after Bodhan? State the new methods and open-source model variants to beat Sarvam, use the already-provided Vaultstack Linux GPU SSH access (`srujan@100.105.243.101` over Tailscale via `~/.ssh/vinay_ocr_rsa`), and resume fine-tuning to complete the product | `2026-12-07_call_vinay_003` (16m account + tail 00:00-00:09) + Srujan clarification 13:29 IST |
| PF-L14 | 7 Dec | Strict Owner-only communication rule: L1 acts as Srujan's R&D Owner replica and never feeds back-end harness jargon even to Srujan; answer in CEO/Owner terms (frontier method, results, executable outputs, next commercial steps, resource asks) | `2026-12-07_call_vinay_003` (16m expanded account + tail 02:30-03:42) |

## Added 7 Dec (community exports + latest Vinay WhatsApp delta)
| ID | Date | Item | Source |
|---|---|---|---|
| RR-L19 | 3 Dec | Vinay said he would share what the intern tested and "Need to check her repo". No repository URL, 56-question answer key or run evidence is present. Keep as a resource dependency; do not accept the reported 96%/54-of-56 as our measurement. | `RAGRL/_inbox_from_L1/sources/whatsapp/2026-12-07/WhatsApp Chat with RAG RL 📥.zip`, TXT L19–31 |
| MD-L06 | 1 Dec | Assess all preprocessing required to make the Drive audio samples ready for model training; no target model/task or acceptance checklist was specified. The MD-020 readiness checklist now exists; second-pass residual evidence and human release gates remain separate. | `Med Dataset/_inbox_from_L1/sources/whatsapp/2026-12-07/WhatsApp Chat with Medical Dataset 🗃️.zip`, TXT L4–11; `MD-2026-12-07-020` |
| VV-L30 | 7 Dec | The Vault Vision community export is Srujan's outbound status, not Vinay approval or independent verification. Later evidence supersedes its launch framing: two runnable bases, LightOn blocked, local preparation complete, remote peer unavailable and no training started. | `South/_inbox_from_L1/sources/whatsapp/2026-12-07/WhatsApp Chat with Vault Vision🧾.txt`, L4–11; `VV-2026-12-07-028/029` |
| PF-L15 | 6–7 Dec | Latest direct export adds 13 messages and 10 historical timestamp corrections. Quick-call coordination links to Call 11; a deletion tombstone has no recoverable content. No new URLs or attachments; all three projects `NO_CHANGE`. | `2026-12-07_whatsapp_delta_001`; `_chat_2026-12-07.txt` LF1141–1153 |
| PF-L16 | 7 Dec | Reporting-level correction to PF-L14: Srujan receives a decision-oriented technical owner report; only Vinay's CEO report is stripped of internal telemetry. One official email/report, not the earlier informal WhatsApp draft. | `00_governance/MASTER_OWNERSHIP_DIRECTIVE_2026-12-07.md` sections 11–12; `2026-12-07_owner_master_directive_001` |

## Added 8–9 Dec (Calls 12–13, complete local recordings)
| ID | Date | Item | Source |
|---|---|---|---|
| RR-L20 | 8 Dec | Share the prepared company sample/test datasets used for RAG-RL; Vinay recalled approximately 19–20 companies, but the exact referent/count must come from project evidence. Later original-PDF back-reference remains a hard delivery gate. | `2026-12-08_call_vinay_004` segments 3–8, 15; `2026-12-08_vinay_original_pdf_feedback_001` |
| MD-L07 | 8 Dec | Try timestamped transcript -> PII span detection -> word/time mapping -> interval blanking; profile quality, time, memory and storage before sequential/parallel/hybrid scaling. Bounded method preparation only, not full patient-data/release authorization. | `2026-12-08_call_vinay_004` timestamp-mapping and resource items |
| VV-L31 | 9 Dec | Vinay said most technical-team requests were done, NVIDIA-SMI appeared to need a restart, and Srujan could take the system. Fresh read-only preflight is required; no readiness/training inference. | `2026-12-09_call_vinay_005` segments 0–4, 00:00–00:35 |
| RR-L21 | 9 Dec | Share experimental results across approximately 19–20 companies; scale only if the method works really well. Unclear spoken coverage/accuracy fragments do not change the measured 22/260 and no-adoption boundaries. | `2026-12-09_call_vinay_005` segments 32–35, 03:34–04:07 |
| RR-L22 | 9 Dec | Spend 10–15 minutes and share the exact RAG-RL note: what happens, which layers change, and how the new idea becomes an accurate offering that can sell or win clients. | `2026-12-09_call_vinay_005` segments 55–67, 144–152, 182–188 |
| PF-L17 | 9 Dec | Before firing agents, Srujan must visualize the baseline, changed layers, information flow, each agent's exact job and expected output. Vinay praised the experiments/direction but will be confident when Srujan shows that clarity and control. | `2026-12-09_call_vinay_005` segments 125–156, 14:52–19:18 |
| PF-L18 | 9 Dec | Show the setup around 4–5 PM for 10–15 minutes. Give a protocol, not a prompt: intention -> roles/cycle -> required output -> continuation -> merged commercial opportunity, using local + online work. | `2026-12-09_call_vinay_005` segments 194–218, 23:07–25:57; owner-reviewed `06_reports/AUTOMATION_PROTOCOL_FOR_VINAY_2026-12-09.docx` |
| PF-L19 | 9 Dec | Relationship signal: Vinay explicitly praised good experiments/direction and single-handed effort, offered reading material and mentoring, and checked food/fitness/wellbeing. Early-January meeting/Ahmedabad move remain tentative; no formal role/equity decision. | `2026-12-09_call_vinay_005` segments 144–181 and relationship assessment |

## Added 9 Dec evening (Meeting 14 `2026-12-09_meeting_vinay_006`, Fathom setup walkthrough)
| ID | Date | Item | Source |
|---|---|---|---|
| RR-L23 | 9 Dec | Unnamed large-bank inbound followed a liked Singapore demo; no new demo is scheduled. Vinay wants a differentiated offering and will help prioritize four exploratory RAG-RL phases/about 100 ideas, starting with phase one. Later merging is incomplete; only the first link was explicitly opened. | Meeting 14, 1:04:09–1:10:05 |
| RR-L24 | 9 Dec | Evals first, then RL fundamentals/environments: build conceptual command and independent workflow/product checks, not a training claim. | Meeting 14, 50:08–54:14 and 57:23–59:30 |
| PF-L20 | 9 Dec | Vinay will try Paseo and Free LLM API; Srujan offered harness/control-plane ZIPs/model screenshot. Transcript alternates between sent/not-sent, so actual artifact delivery/receipt remains unresolved; Srujan alone sends anything missing. | Meeting 14, 5:07–18:00, 34:22–40:18 and 54:14–54:39 |
| PF-L21 | 9 Dec | Investigate the ASR-uncertain Microsoft `FreeHand` research lead and the claim that a harness can cage intelligence. No identity/benchmark/adoption is accepted without primary sources. | Meeting 14, 47:59–49:36 |
| PF-L22 | 9 Dec | Vinay proposed a 30-minute sync every three days to combine his business/market/evals reading with Srujan's execution/harness work; Friday/Saturday contact was also mentioned, but no recurring invite is evidenced. | Meeting 14, 1:02:03–1:03:00 |
| PF-L23 | 9 Dec | Possible external paid-work/RL referral offered for learning. No acceptance/application/selection or Vault Stack role/scope change; confidentiality and focus remain binding. | Meeting 14, 37:00–40:18 and 54:40–58:18 |
| PF-L24 | 9 Dec | Business context: data business/prospects are not yet closed; optimism is not revenue. Current preference is growth without raising a round. Post-quantum was a market example, not an authorized project. | Meeting 14, 1:00:08–1:02:00 |
| PF-L25 | 9 Dec | Supportive long-term complementary relationship: Vinay praised effort/direction and wants mutual learning plus simple mental models that cut AI slop. No formal HR/equity/compensation change. | Meeting 14, 28:21–31:15, 1:02:03–1:02:49 and 1:10:05–1:10:43 |

## Added 10 Dec (refreshed WhatsApp exports `2026-12-10_chat_exports_refresh_001`)
| ID | Date | Item | Source |
|---|---|---|---|
| RR-L25 | 9 Dec | The four actual Gemini phase links are now source-preserved: Phase I ARI reconstruction, Phase II related research, Phase III commercial discovery and Phase IV initial 100-candidate catalogue. They are generated research inputs, not validated methods; RR-032 must inventory/deduplicate/count them before ranking at most three. | RAG RL 10 Dec canonical TXT L41–48; `RAGRL/_inbox_from_L1/sources/phases/MANIFEST.json` |
| RR-L26 | 8 Dec | PDF access/receipt is now evidenced: Vinay confirmed the PDFs were what he wanted and later said the refreshed link was working. Earlier empty-folder friction was corrected. This does not independently prove all 3,182 local PDFs completed upload or every folder was complete. | Vinay 10 Dec canonical TXT L1271–1283, L1303–1308 |
| PF-L26 | 9 Dec | `RAG-RL-methodology-2026-12-09.docx` was sent at 15:32; setup images were also sent. Attachment/send is evidenced, not opening/reading; every setup ZIP remains unconfirmed. | Vinay 10 Dec canonical TXT L1373–1374, L1387–1388 |
| PF-L27 | 8 Dec | Relationship operating lesson: Vinay challenged delayed/blind sharing, also said mistakes should be corrected, and thanked Srujan when the refreshed link worked. Stabilize through personal content/link checks, concise ownership and correction—not repeated apologies or more automation. | Vinay 10 Dec canonical TXT L1230–1267, L1303–1308; owner guide `06_reports/SRUJAN_RELATIONSHIP_AND_LEARNING_GUIDE_2026-12-10.md` |
| MC-L01 | 8 Dec | Vinay explicitly said the main focus is experiments and mediaCell is a side exploration. No change to the real-asset/rights gate before outreach. | Vinay 10 Dec canonical TXT L1330–1337 |
| VV-L32 | 7–8 Dec | Chat records reboot/fix coordination and Vinay's offer to get GPU issues fixed. It does not override VV-037's later measured NVML failure or authorize training. | Vinay 10 Dec canonical TXT L1202–1214, L1352–1364; `VV-2026-12-09-037` |
| PF-L28 | 10 Dec | Vinay shared one LinkedIn post about structured scientific-discovery prompting. Treat as a learning resource only; no new assignment, decision or scientific-validity evidence. | Vinay 10 Dec canonical TXT L1398; public LinkedIn activity `7536453334396993537` |
