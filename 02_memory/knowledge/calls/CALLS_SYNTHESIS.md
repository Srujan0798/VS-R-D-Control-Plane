# CALLS SYNTHESIS — Vault Stack R&D Control Plane

Generated from 9 canonical checked.json files (Nov 4-29, 2026) + CALLS_QUOTE_CHECK.json drop counts. Only checked inputs used; unchecked/archived/test JSON ignored. Deduplicated conservatively; measured status distinguished from requests.

---

## 1. How Vinay Works and Decides

**Commercial-first framing.** Vinay evaluates every technical choice through a commercialization lens (call_2026-11-11_2306:01:28, 05:46, 06:03; call_2026-11-29_1534:09:27). He rejects licensed/competitor models because they block monetization. He pushes for open-source bases with Indic tokenizers that can be commercialized freely.

**Decision style: directive + course-correct.** Vinay states the outcome he wants, gives a concrete format/deadline, then iterates when reality diverges. Examples: "report by tomorrow morning" (call_2026-11-11_2306:05:22), "slides by 12:30" (call_2026-11-04_2208:01:46), "think of it till tomorrow how you want to pursue" (call_2026-11-28_2305:10:32). He does not negotiate scope — he sets priority and expects alignment.

**Priority sequencing via hard stops.** When Singapore FinTech Festival approached, he explicitly paused OCR/fine-tuning: "from my side the updates of the current OCR process and stop it for now and focus on this paper" (call_2026-11-13_1615:33:17). He reorders workstreams by what wins clients now.

**Trust-gated resource allocation.** GPU access, dataset sharing, and professor introductions were granted based on "I am putting effort with you as you mentioned that you want to join full time" (call_2026-11-28_2305:05:37). When trust wavered (job applications), he demanded a binary decision by next day.

**Two-track execution model.** Vinay owns commercialization, client relationships, hiring, and external partnerships. Srujan owns technical R&D, model selection, implementation, and evaluation. This split was codified Nov 29: "that i will take care of the commercial part only part is like whatever the three are like building on three things now" (call_2026-11-29_1534:09:34).

**Learning by doing + external signals.** He reads papers (MIT RAG+RL), tries tools (Kimi Ultra, Grok CLI), follows AI Twitter, and expects Srujan to do the same (call_2026-11-13_1615:28:28, 19:54, 33:38). He values replicated results over claims: "check if reproducible and not random" (call_2026-11-29_1534:00:11).

**Timezone awareness.** He tracks Srujan's Singapore offset and schedules accordingly (call_2026-11-17_0743:02:59, 03:17).

---

## 2. Recurring Requests

| Request Pattern | Calls (ts) | What He Actually Wants |
|---|---|---|
| Concrete sample outputs / realistic demos | call_2026-11-04_2208:02:32, 03:36; call_2026-11-13_1615:31:50; call_2026-11-17_0743:04:41 | Files he can open (CSV in downloads), screenshots that look programmatic, not copied. "Make it look realistic [ellipsis] it should not like some thing we just copied from anywhere." |
| Plain-language explanations with examples | call_2026-11-04_2208:00:58; call_2026-11-13_1615:08:15; call_2026-11-17_0726:02:42; call_2026-11-29_1534:10:54 | "Give me in very simplistic terms and don't write it via AI write it in your terms [ellipsis] with your hand" (call_2026-11-17_0726:02:42). He reads docs himself once questions are pointed out. |
| Two-three line writeups for decisions | call_2026-11-13_1615:06:12; call_2026-11-14_1847:10:24 | "Give me two three line write up. I'll check with our tech team, the CTO, my younger brother." |
| Processing-time numbers / latency benchmarks | call_2026-11-17_0743:01:22; call_2026-11-17_0726:03:00 | "What's the processing time it's taking to rank each" for 10k docs. One concrete number. |
| Specific pointed answers, not full reports | call_2026-11-17_0743:03:33; call_2026-11-29_1534:11:00 | "If you go to last, you can see the last 3 questions" — answer only those. "Out of these three things maybe we are working on three one will eventually work out." |
| Same folder shape for data drops | call_2026-11-17_0743:01:38, 02:00 | "I need more folders from you [ellipsis] same shape." More data is better: "The more the documents, the more will be good for you." |
| SOP with step-by-step + screenshots/recording | call_2026-11-13_1615:08:01, 08:15 | "Give me the SOP, give me the full picture like what exactly needs to be done and how [ellipsis] give me samples also, maybe like a step by step process with some screenshot on a dog pile or maybe if you can record one small screen recording." |
| Chat as canonical channel for links/doubts | call_2026-11-17_0743:11:34, 17:47 | "Put the docs link on the chat." "Okay if I have any doubts I will mention in the chat." |
| Weekly 30-min sync cadence | call_2026-11-13_1615:38:55 | "Let's at least have this 30 minutes conversation at least a week." |
| Reproducibility verification | call_2026-11-29_1534:00:11; call_2026-11-13_1615:27:14 | "Check if reproducible and not random." "They have implemented [ellipsis] I'll share you that paper." |

---

## 3. Recurring Friction and What to Do Differently

| Friction Pattern | Evidence | What to Do Differently |
|---|---|---|
| AI-generated content sent unreviewed | call_2026-11-13_1615:00:03 ("you are interns, you are 2 lakh PJs") — Vinay embarrassed by "interns, 2 lakh PJs" hallucination | Build a mandatory pre-send checklist: read every line, verify numbers/names, confirm no hallucinated phrases. Treat AI output as draft, never final. |
| Scope ambiguity on deliverables | call_2026-11-17_0743:06:20 (page-finding vs figure-to-citation mapping); call_2026-11-14_1847:01:37, 06:27 (Vinay unclear on paper approach) | Before starting, confirm the exact output format and success metric in writing. Ask: "What does done look like for this specific ask?" |
| Resource access blocked by dataset/memory limits | call_2026-11-13_1615:04:54, 09:29, 10:58 (100 GB GPU box, 30-40 GB memory) | Proactively benchmark memory/latency before committing. Provide the "processing time per page" number Vinay asks for before he asks. |
| Trust erosion from divided focus | call_2026-11-28_2305:06:06, 07:33, 08:57, 09:15 (job apps while using GPU) | Be explicit about commitment. If external pressure exists (parents), communicate it early with a plan, not after Vinay discovers it. |
| Miscommunication on task ownership | call_2026-11-28_2305:11:04 (Srujan thought work stopped; Vinay said "we have not stopped") | Confirm task status in chat after each call: "I'm doing X by Y time. Confirm?" Use the chat channel Vinay mandated. |
| Licensing surprises mid-stream | call_2026-11-29_1534:05:23, 06:11 (BODAN model license); call_2026-11-11_2306:01:28, 05:46 (Qwen/Paddle licensed) | License-check every model/dataset before investing implementation time. Maintain a license registry. |
| Deadline pressure without clear date | call_2026-11-14_1847:14:04 ("tile/tight deadline"); call_2026-11-11_2306:05:22 ("tomorrow morning") | When deadline given, immediately confirm exact date/time in chat. If vague, ask: "Confirm deadline is [date] [time] [timezone]." |
| Whisper transcript errors creating ambiguity | call_2026-11-17_0743 notes: "Quinn=Qwen, Kimmy=Kimi, cab=can, reward=read"; call_2026-11-28_2305 notes: "VTI, air gap, NNCs=MNCs, Wallstine=Vault Stack" | Keep a running glossary of recognized terms. When uncertain, flag in notes and verify in next sync rather than assuming. |

---

## 4. What He Values in an Update

1. **One concrete number or artifact** — processing time, accuracy %, CSV file, screenshot (call_2026-11-17_0743:01:22, 04:41; call_2026-11-04_2208:03:36).
2. **Plain words, no jargon** — "I'm unable to get the intuition of yours because I'm in the beginner stage" (call_2026-11-29_1534:10:54).
3. **Answers to the specific questions he pointed out** — not a full report (call_2026-11-17_0743:03:33).
4. **Reproducible evidence** — "check if reproducible and not random" (call_2026-11-29_1534:00:11).
5. **Progress toward a commercializable milestone** — "out of these three things maybe we are working on three one will eventually work out" (call_2026-11-29_1534:11:00); "if we are able to pull good demos now, I think even getting one client from there makes things very easy" (call_2026-11-13_1615:31:50).
6. **Quality over hours** — "quality matters man like in today's time like it doesn't matter like how many hours you put like but 5-6 hours or 7 hours you'll put there will be much more quality" (call_2026-11-29_1534:13:35).
7. **Ownership signals** — "we need to take ownership that's how you get equity for all" (call_2026-11-28_2305:11:52).

---

## 5. Consolidated Ordered Action Lists

### Portfolio (PF) — Cross-cutting

| # | Action | Owner | Check | Source |
|---|---|---|---|---|
| 1 | Implement mandatory pre-send review checklist for all AI-generated content (read every line, verify numbers/names, no hallucinations) | Srujan | Zero unreviewed AI sends; Vinay confirms no "interns, 2 lakh PJs" repeats | call_2026-11-13_1615:00:03, 00:13, 09:47 |
| 2 | Set up weekly 30-min recurring sync (calendar invite with timezone) | Both | Recurring invite accepted; first sync completed | call_2026-11-13_1615:38:55 |
| 3 | Create chat group with 3 project channels (RR, VV, MD) — Vinay to create | Vinay | Group exists with 3 channels; all comms routed there | call_2026-11-29_1534:08:43 |
| 4 | Maintain a license registry for every model/dataset before implementation | Srujan | Registry documented; no mid-stream license surprises | call_2026-11-11_2306:01:28, 05:46; call_2026-11-29_1534:05:23, 06:11 |
| 5 | Confirm exact deadline date/time in chat immediately when given | Srujan | Chat shows "Confirmed deadline: YYYY-MM-DD HH:MM TZ" for every ask | call_2026-11-14_1847:14:04; call_2026-11-11_2306:05:22 |
| 6 | Post-call status confirmation in chat: "I'm doing X by Y. Confirm?" | Srujan | Chat shows confirmation for each call's commitments | call_2026-11-28_2305:11:04; call_2026-11-17_0743:17:47 |
| 7 | Two-three line writeup for GPU/server needs to CTO | Srujan | Writeup delivered; Vinay confirms CTO review | call_2026-11-13_1615:06:12, 06:24 |
| 8 | Follow leading AI people on Twitter; crawl for insights | Srujan | List of followed accounts; weekly insight summary in chat | call_2026-11-13_1615:33:38 |
| 9 | Document recognized Whisper error glossary (Quinn=Qwen, Kimmy=Kimi, etc.) | Srujan | Glossary file in repo; updated per call | call_2026-11-17_0743 notes; call_2026-11-28_2305 notes |
| 10 | Prepare short findings summary for professor (Qwen results, no Kimi) | Srujan | Summary doc ready; Vinay reviews before sending | call_2026-11-17_0743:16:01, 17:37 |

### RAG-RL (RR) — Financial Due Diligence

| # | Action | Owner | Check | Source |
|---|---|---|---|---|
| 1 | Benchmark ranking latency: measure per-page processing time for 10k docs; send concrete number in chat | Srujan | Number posted in chat (e.g., "X ms/page -> Y hours for 10k") | call_2026-11-17_0743:01:22; call_2026-11-17_0726:03:00 |
| 2 | Build deterministic folder+checklist engine: folder + fixed checklist (~20 rows: figure, page, period, place, episode) -> answers, no full-document scan | Srujan | Engine runs on new folder with shared checklist; returns populated rows | call_2026-11-17_0743:14:12, 15:06 |
| 3 | Run independent model ranking on same corpus; produce side-by-side comparison with deterministic answers | Srujan | Comparison doc exists; Vinay can see how close model gets | call_2026-11-17_0743:15:36, 15:42 |
| 4 | Add period binding + citation mapping for every figure; cross-check checklist against previous filings | Srujan | Every figure row has page, period, citation filled; diff vs prior filing documented | call_2026-11-17_0743:06:39, 07:07 |
| 5 | Answer the 3 pointed questions in latest docs; reply in chat | Srujan | Each of 3 questions has written answer in chat | call_2026-11-17_0743:03:33, 07:30 |
| 6 | Ingest new 'new' folder dataset (Reliance financial results, board meetings, company updates ~300-500 docs) | Srujan | Dataset counted, indexed, available for engine | call_2026-11-17_0743:10:48, 12:04 |
| 7 | Verify 'key' = scanning/filing reference; work through its 3 follow-ups | Srujan | All 3 follow-ups answered | call_2026-11-17_0743:13:04, 12:46 |
| 8 | Review intern's Lab 3 work (encoder fine-tuning + IBM STAIR -> 97-98% accuracy); reproduce independently | Srujan | Reproduction confirms/not; notes in chat | call_2026-11-29_1534:00:11, 01:16, 02:23 |
| 9 | Explore ARI/MIT RAG+RL paper for due diligence integration; assess implementation feasibility | Srujan | Paper read; implementation plan or rejection with reasons | call_2026-11-13_1615:27:14, 28:28; call_2026-11-14_1847:01:09 |
| 10 | Build timeline of figures across filings (Vinay: "very important") | Srujan | Timeline artifact exists; linked to checklist rows | call_2026-11-17_0743:06:31 |
| 11 | Use index/TOC rules to rank page numbers instead of reading every page (speed optimization) | Srujan | Latency benchmark shows improvement vs full-page scan | call_2026-11-17_0743:00:31 |
| 12 | Debug training degradation: why accuracy drops steeply after training despite 13-14% zero-shot gain | Srujan | Root cause documented (overfitting/distribution shift/optimization) | call_2026-11-17_0726:03:07, 03:12, 03:32 |
| 13 | Write hand-written simplistic explanation of model ranking (GVEN) with concrete example; text to Vinay | Srujan | Document sent via text; Vinay confirms clarity | call_2026-11-17_0726:01:33, 02:42 |
| 14 | Evaluate Grok CLI harness + VLI for agent development | Srujan | Evaluation notes; decision to adopt/reject | call_2026-11-14_1847:05:09, 05:39 |
| 15 | Test Kimi Ultra mode council-of-agents architecture for autonomous research | Srujan | Tested; assessment for RR integration | call_2026-11-13_1615:19:54, 20:18, 40:40 |
| 16 | Evaluate Mirofish autonomous research tool for due diligence | Srujan | Evaluation complete; Vinay shared name | call_2026-11-13_1615:17:13 |

### Vault Vision (VV) — Indic OCR

| # | Action | Owner | Check | Source |
|---|---|---|---|---|
| 1 | Evaluate free models for Indic OCR: Paddle, GLM, Qwen (specific versions) — drop BODAN due to license | Srujan | Model evaluation report with accuracy/latency/license matrix | call_2026-11-29_1534:05:23, 05:37; call_2026-11-11_2306:00:42, 03:06 |
| 2 | Create labeling SOP with step-by-step process + screenshots/screen recording; deliver to Vinay | Srujan | SOP document + recording shared; Vinay confirms "operationalize it" | call_2026-11-13_1615:08:01, 08:15, 07:52 |
| 3 | Benchmark Sarvam's latest Indic encoder releases against current approach | Srujan | Comparison notes; competitive intelligence documented | call_2026-11-29_1534:04:22 |
| 4 | Document licensing strategy for process replication vs model usage (BODAN process question) | Srujan | Legal/licensing memo; decision on replication path | call_2026-11-29_1534:06:11 |
| 5 | Use hackathon dataset (fully owned, licensable for testing/publishing) for VV OCR benchmarking | Srujan | License terms documented; dataset used in eval | call_2026-11-13_1615:02:19 |
| 6 | Add 2-3 realistic sample output slides to presentation deck (one page, one output per slide) | Srujan | Slides in main deck (not appendix); look programmatic | call_2026-11-04_2208:02:32, 03:36 |
| 7 | Simplify slide 11 heading to convey whole message (human-in-the-loop) | Srujan | Slide 11 heading self-explanatory | call_2026-11-04_2208:00:58 |
| 8 | Include concrete accuracy target number on final slide (e.g., 1.3 or 95%+) | Srujan | Target number present; better than server baseline stated | call_2026-11-04_2107:00:42, 01:06 |
| 9 | Add "Generated by VaultStack Engine" visual indicator on sample slides | Srujan | Indicator visible on all sample output slides | call_2026-11-04_2208:02:44 |
| 10 | Hire 2-3 winter interns for OCR labeling (Vinay to operationalize once SOP received) | Vinay | Interns onboarded; labeling pipeline running | call_2026-11-11_2306:04:43, 04:50 |
| 11 | Set up dataset on Vinay's system for GPU access (unblock 30-40 GB memory constraint) | Vinay | Dataset accessible; Srujan can train | call_2026-11-13_1615:10:58 |

### Medical Dataset (MD) — De-identification

| # | Action | Owner | Check | Source |
|---|---|---|---|---|
| 1 | Process medical data samples to remove PII (Vinay to share 1-2 samples) | Srujan | PII removed; sample ready for fine-tuning | call_2026-11-29_1534:03:15, 03:27 |
| 2 | Create evaluation framework for medical data quality post-deidentification | Srujan | Framework doc; ensures medical signal preserved | call_2026-11-29_1534:03:27 (add-on) |
| 3 | Verify medical data sample format and PII types before processing | Srujan | Format/PII catalog documented | call_2026-11-29_1534:03:15 (check) |

---

*End of synthesis. All items cite call_id and timestamp from checked.json. Dropped items per CALLS_QUOTE_CHECK.json excluded. Measured status (e.g., "13-14% accuracy improvement") distinguished from requests.*
