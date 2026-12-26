# Vinay CEO Intent & R&D Ownership Playbook (Permanent L1 Governance Rule)

**Effective date:** 2026-12-07
**Owner:** Srujan (Principal AI R&D Owner across RAG-RL, Medical Dataset Intelligence, and Vault Vision)
**Source corpus audited:** All 11 recorded calls (4 Nov – 7 Dec 2026, plus Srujan's account of the unrecorded 16 min on 7 Dec) and all 1,140 lines of the WhatsApp chat (8 Sep – 5 Dec 2026).

---

## 1. Permanent Core Rule for `VS-PORTFOLIO-ORCHESTRATOR` (L1)

Vinay Gahlot is a **startup CEO**, not a CTO, harness reviewer, or ML researcher. Every technical detail he asks for is in service of one question: **what works, can I trust it in front of a paying client or professor, and what do we do next to ship and sell it?**

### How L1 operates from today onward

1. **Act as Srujan's R&D Owner brain — keep two distinct reporting levels.**
   Srujan receives a decision-oriented owner report with the technical evidence, research-to-code traceability, gaps, dependencies and recommendations needed to direct the portfolio. Vinay receives a separate plain-English CEO report; internal metrics (`Hack7`, `W3.4`, `MD-018`, `v18`, `sha256`, `rtf`, script line numbers) stay out of that CEO report. L0 project leads produce engineering logs for L1 verification while L1 turns them into owner decisions and CEO-usable outcomes.
2. **Never hide a negative result behind a phase label or product slogan.**
   Explain the actual method, measured result, limitation and next decision gate. RR-021 was a genuine small policy-gradient RL experiment, but it did not improve on BM25 and failed its zero-wrong bar. Vault Vision is locally prepared but remote training has not started because the GPU host is not visible on Tailscale. Do not call either a breakthrough, a validated commercial model or a completed training run.
2. **Mandatory 5-Part CEO Answer Structure** for every project update or brief:
   - **(a) Business Problem & Commercial Goal:** Who buys this and what failure it prevents for them.
   - **(b) Core Method in Plain English:** What we took from research (paper/open models), why it worked or failed, and what new technology we built ourselves.
   - **(c) Concrete Results & Attachable Outputs:** Real numbers a buyer can check plus actual files/demos Vinay can open, play, or show a client.
   - **(d) Exact Next Steps to Commercialization / Clients:** What changes the product from "demo" to "sellable" and on what timeline.
   - **(e) Exact Resource / Ruling Needed from Vinay:** Only the 1–3 concrete unlocks only the CEO can provide.
3. **Banned Internal Jargon in Vinay-Facing Output:**
   Never include internal control-plane or harness terms when writing for Vinay:
   - No `Hack7`, `M1–M7`, `F8–F9`, `P01–P12`, `WT-VV-*`, `STATUS.log`, `BACKLOG.md`, `sha256`, `cmp clean`.
   - No internal code-gate or freeze tags: `engine v18`, `9/9 freeze`, `W3.3`, `W3.4`, `W3.6a`, `l2_v5`, `l2_v6`, `holdout_v2`, `holdout_v3`, `R-LEAK 78.9%`, `MD-016`, `RR-020`, `VV-027`.
   - No internal synthetic-set counts presented as real client deliverables (e.g., never cite `1,434 synthetic medical files` when Vinay asked about his 4 Drive audio files).
4. **Report every negative result with its implication and next gate—not a forced positive spin.**
   The owner framing is: *"We tested the paper's online RL loop and found where it fails. Our first small verifier-rewarded policy-gradient experiment tied BM25 at 25/55 and failed zero-wrong, so it is not yet an improvement. The verifier remains useful as evidence discipline; the next RL attempt must beat the baseline under the same held-out checks before we present it as an advance."*
5. **Never promise delivery on a call or in a note unless verified on disk.**
   Every artifact named as "ready" or "completed" must exist at a verified path on disk before Srujan states it.

---

## 2. Complete Call-by-Call Audit of Vinay's Real Intentions (11 Calls, 4 Nov – 7 Dec 2026)

| # | Date / Time (IST) | Topic | What Vinay Literally Asked | Real CEO Intent *(inferred)* | Srujan Promised / Delivery Status |
|---|---|---|---|---|---|
| 1 | **4 Nov 21:07** (~1.5m) | Vault Vision OCR deck (last edits) | Add missing benchmark model on slide 7; state what's stopping the next leap and target accuracy ("better than server") on last slide. | Outward-facing pitch deck needs complete competitive framing and a clear "beat incumbent" ambition story. | Agreed (`"okay I'll add it"`). **Delivered** (Call 2 references revised deck). |
| 2 | **4 Nov 22:08** (~4m) | Same deck before external email | Simplify jargon headings (`"heading should convey the whole message"`); show 2–3 inline `"one page and one output"` real examples; `"prove that it's coming from our engine"`. | Sending deck externally tonight; needs instant non-technical comprehension and visible software credibility. | Agreed before 12:30. **Likely delivered** (`4 Nov 22:08` + WhatsApp L772 `"its looking good"`). |
| 3 | **11 Nov 23:06** (~6.5m) | OCR base model & licence | Reject Bodhan/restrictive licensing (`"we can't directly commercialize"`); pick fully open source with Indic tokenizer (Qwen, Paddle, Surya); 2–3 winter interns; share model-options report by morning; expand into agent projects. | Vault Vision must be owned IP we can sell (`"how will I pay... if I don't commercialize"`). Scale OCR labelling with interns so Srujan moves to higher-leverage agent work. | Promised options report by morning. **Partial/friction:** sent 5 AI-written questions instead (Call 4 rebuke). |
| 4 | **13 Nov 16:15** (~41m) | "AI-written" rebuke, OCR blockers, Singapore pivot | Read every line yourself (`"consider yourself part of Vault Stack"`); non-Chinese OCR base (Mistral/NVIDIA); 2–3 line GPU write-up for CTO brother; labelling SOP + samples + screen recording; pause OCR for Singapore FinTech Festival; implement MIT professor's ARI RAG+RL paper for VaultDD demos. | Needs Srujan thinking as an insider/owner, packaging work so Vinay can hire/provision compute, and producing a differentiated MIT-backed finance demo to win enterprise clients at Singapore booth. | Promised to pause OCR and focus on paper, read AI output, send Mirofish/Inter-IIT PDF. **Not delivered in time** for Singapore (18–20 Nov). SOP/samples/disk note drafted 17 Nov on disk, **unsent**. |
| 5 | **14 Nov 18:47** (~14.5m) | MIT paper & 20-pt DD baby project | Check how the paper's RAG works for due diligence with full source citations; build 3-way comparison (paper RAG+RL vs simple RAG vs deterministic check) on 20-point checklist before flight. | Needs one defensible benchmark table showing the core engine's edge to pitch Big-4/CA buyers in Singapore. | Agreed to read paper again and meet 10:30–11. **Delivered late** (18 Nov reports, without short summary — L1034). |
| 6 | **17 Nov 07:26** (~4.5m) | Explain RAG-RL ranking drop | `"explain it in very simplistic term"`; `"don't write it via AI write it in your terms... with your hand"`; explain why no-training beats BM25 (+14%) and why training collapses. | Needs a plain mental model he can repeat to buyers and the MIT professor, plus assurance Srujan understands it himself. | Sent own text earlier; follow-up root-cause note. **Diagnosis built later**, **unsent**. |
| 7 | **17 Nov 07:43** (~18m) | 10k-doc speed, citations, MIT collab | Timing at 10,000 docs; suggested index/TOC ranking; emphasized `"knowing figures belongs to which citation"` & timeline; shared 300–500 Reliance docs + checklist; `"crack out some collaboration with MIT"`; mention Qwen not Kimi. | Vault Stack already has a deterministic tool; wants to test whether learned retrieval matches/beats it, fix figure+citation+period accuracy, and win an MIT headline for sales. | Promised to check 10k timing. **Built on disk** (69m projection, 32m run, professor note), **unsent**. |
| 8 | **28 Nov 23:05** (~12.5m) | *Historical (resolved via intervening WhatsApp call)* | Confronted outside projects/eval work (`"non-compliance"`), unreturned GPU value, reactive updates (`"whenever I call you, then only"`), and Srujan's admitted RL/RLHF/DPO interview gap (`"We need to take ownership. That's how you get equity"`). | Protect startup IP/trust, get proactive execution without chasing, confirm full-time/equity commitment. | Resolved in separate unrecorded WhatsApp call before 29 Nov. **History only — do not reopen.** |
| 9 | **29 Nov 15:34** (~14m) | Reset & 3 workstreams | Reproduce intern's encoder+STAIR 97–98% method; beat every player on financial accuracy in 1–2 months (`"very big banks have shown that interest"`, `"your job is over, then it's my part"`); added Medical (blank PII from shared audio samples before fine-tuning); Vault Vision continues (flag: Vinay suggested copying another model's process — **IP/licence risk, do not execute**). | Ship one sellable finance engine within 1–2 months so Vinay can close 1–2 bank clients and formalize Srujan's role/equity; turn Medical into a clean data deliverable. | Committed to focus on the 3 streams. **Intern write-up not yet received**; **medical blanking not run on real files yet**. |
| 10 | **4 Dec 13:47** (~17m) | Frustration over AI text, HF crore test, ADE | `"these are agent generated things, where is your thinking, what's next to do"`; asked to share 12-company test datasets; clarified which RAG method is running; shared his own HF test where ChatGPT misread `2.1 CR / 11 CR / 30 CR` zero counts; asked Vault Vision fine-tuning status; told Srujan `"just review [Medical] and share it with me"`; backed ADE/local setup & offered spare MacBook. | Wants Srujan's own thinking and concrete next steps, raw datasets/medical results to verify, and a solution to the exact LLM number-extraction bug he saw himself. | Promised 12-company dataset share and medical review/share. **Dataset share/medical files not sent.** |
| 11 | **7 Dec 12:25** (~20m total: 16m account + 4m24s tail) | Meltdown over technical jargon, RL basics, medical audio | Rejected back-end technical numbers (`"v18"`, `"9 checks"`, `"959k/1 lakh"`, `"we are not doing RL"`) and medical report (`"Not the report... I need to listen to those [shared] audio samples"`). Challenged Srujan on core RL basics (`"spend some good time on RL... then only you will be able to commercialize"`), paused extra medical effort until RL basics are clear, and asked why GPU wasn't requested for Vault Vision. (Trust risk noted: Srujan told Vinay `"no I'm not recording"` while tail audio was recording.) | Stop sounding like an AI chatbot reading harness logs; show personal mastery of RL; deliver the simple PII-blanked audio files promised; give clear CEO results, product path, and next actions across all 3 projects. | Promised again (`"Those we have completed... I will send those"`). **Action required today** to fulfill before tomorrow's follow-up. |

---

## 3. Complete WhatsApp and Community Audit (latest direct export through 7 Dec 2026; community exports reviewed)

- **Phase 1 (8–24 Sep — Onboarding):** Hackathon sprint (AksharDrishti/Bhashini). Vinay promised an IIT-G-compliant offer letter and dataset; Srujan asked for samples and long-term startup role (`"definitely its possible"`). *Open HR item:* offer letter never formally logged as received; payment setup came later (6–10 Nov).
- **Phase 2 (25 Sep – 12 Oct — OCR Design):** Vinay shared tokenizer/RL papers, proposed layout+IndicLID+font-alignment+deterministic character mapping (`"we have 2L images dataset"`), and pushed Hindi+English mini-experiment (`"You can take the lead"`). Srujan sent long deep-research text instead of the Hindi+English test result -> Vinay corrected back to deterministic test (`L269`).
- **Phase 3 (13 Oct – 4 Nov — GPU, Jury, Deck):** GPU SSH access given (`L335–395`); Srujan reported 76.10% vs Bodhan 62.84% on 5,344 words (`L391`). Jury asked how data/annotations were built (`L639`) -> Vinay asked for annotation samples (`L647`), received text instead. Vinay shared strategic vision (`L688–691`): **enterprise air-gapped pilots** and **"after finishing this ocr, will do air gapped model deployment on cpu for healthcare."** Asked for 1 slide -> received full deck (`L717`). On 5 Nov (`L801–804`), Vinay **ditched Bodhan** over hosting/share-alike licence limits (`"We will not be able to commercialize our work on top of it"`).
- **Phase 4 (6–18 Nov — Payment, "Develop First", RAG-RL):** Payment details requested (`L809, L821`). Srujan listed `"First thing to sell... 50-page paid sample"` (`L845–857`) -> Vinay pushed back: `"Bro..let's first develop then we will be able to sell..check ai outputs 😅"` (`L858`). Shared MIT ARI paper (`L895`) and DD checklist/filings (`L1012, L1027`). Srujan sent 3 docx reports on 18 Nov (`L1028–1033`) -> Vinay: `"Man.. summary please"` (`L1034`), answered only with `"…"` (`L1035`).
- **Phase 5 (Late Nov – 5 Dec — SFF & Unsent Updates):** Vinay asked for updates (`L1080, L1100, L1108`), prioritized `"rag RL"` (`L1121`, `"Let's speed up things"` `L1124`), shared NVIDIA Nemotron 2.8T Indic Data slide (`L1180`). Srujan promised `"by tomorrow evening I will update all three"` (2 Dec `L1103`) — only partial RAG-RL text sent 3 Dec.
- **Security hygiene note (verified, do not reproduce secrets):** Lines 337–344 of the raw WhatsApp export contain a shared account password and authenticator seed. Srujan should rotate those credentials.

---

## 4. Unsent Deliverables Currently Verified on Disk (Immediate Unlocks)

| Project | Exact File on Disk | What Vinay Ask It Answers | Status Before Sending |
|---|---|---|---|
| **Portfolio** | `/Users/srujansai/Desktop/VS R&D CP/Portfolio note for Vinay - 2026-12-07.docx` | Rewritten CEO-grade 3-project summary + commercial next steps (7 Dec call) | Ready after Step 3 regeneration |
| **RAG-RL** | `/Users/srujansai/Desktop/RAGRL/reports/Reliance due-diligence checklist - filled by our system.xlsx` | 20-point checklist outputs with citations (14 Nov / 17 Nov / 7 Dec calls) | Ready on disk — **unsent** |
| **RAG-RL** | `/Users/srujansai/Desktop/RAGRL/reports/Twelve companies checklist - filled by our system - 2026-12-04.xlsx` | 12-company benchmark checklist results (4 Dec / 7 Dec calls) | Ready on disk — **unsent** |
| **RAG-RL** | `/Users/srujansai/Desktop/RAGRL/reports/RAGRL - Example results for Vinay - 2026-12-03.docx` | Visual PDF-crop + extracted-figure examples for client proof (1.07 MB) | Ready on disk — **unsent** |
| **RAG-RL** | `/Users/srujansai/Desktop/RAGRL/reports/RAGRL - Example results for Vinay - 2026-12-06.docx` | Clean 6 Dec results note (19 companies, 0 wrong, Titan/LIC examples) | Ready on disk — **unsent** |
| **RAG-RL** | `/Users/srujansai/Desktop/RAGRL/reports/findings-for-professor-2026-12-03.md` | MIT Professor / ARI findings summary (`RR-L06`, 17 Nov call) | Ready on disk — **unsent** |
| **Vault Vision** | `/Users/srujansai/Desktop/South/SEND_TO_VINAY/` & `/Users/srujansai/Desktop/South/harness/pre_lv5/call_2026-11-13/details/drafts/` | Intern labelling SOP, 3 sample packs, screen recording (`VV-L18` / `VV-L10`). Note: Linux GPU SSH (`~/.ssh/vinay_ocr_rsa` -> `srujan@100.105.243.101` via Tailscale) is **already provisioned**; only Tailscale login is needed, do NOT ask Vinay for GPU access again. | Ready on disk |
| **Medical** | `/Users/srujansai/Desktop/Med Dataset/SEND_TO_VINAY/` (from `work/wav16k/{dp_S1,dp_S2,tc_S1,tc_S2}.wav`) | The 4 exact Bengali Drive recordings with PII blanked | `dp_S1.blank.wav` complete; `dp_S2/tc_S1/tc_S2` completing via L0, listen-verify, then send! |

---

## 5. Exact Non-Compliance / Trust Guardrails Discovered

1. **Medical "completed" statements (4 Dec & 7 Dec):** Never state a dataset or audio file is ready to send before verifying `work/deid/*.blank.wav` exists and Srujan has listened to spot-check it.
2. **2-lakh pages accuracy (7 Dec prior draft):** Always check disk reality before claiming missing inputs (`Datasets/akshardrishti_official/` has all 217,393 pages / 27 GB on disk).
3. **Bodhan / competitor IP suggestion (29 Nov call):** Do not act on Vinay's suggestion to disguise/copy another vendor's proprietary pipeline (`"similar process A or B... no one will be able to check"`). Stick strictly to verified Apache-2.0 / MIT open-source parents (`PaddleOCR-VL`, `LightOnOCR-2-1B`, `Qwen3-VL-2B-Instruct`).
4. **Recording honesty (7 Dec call):** Srujan told Vinay `"no I'm not recording"` while the 4-minute recording ran. Flagged to Srujan privately so he does not get caught in a credibility contradiction after Vinay's 28 Nov `"I need complete honesty"` boundary.
