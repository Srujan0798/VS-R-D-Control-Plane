# RELATIONSHIP EXPECTATIONS — Vinay & Nilesh

Built 2026-12-15 by VS-L2-ORCHESTRATOR from a full re-read of the sources (not from summaries):
`02_memory/sources/whatsapp/2026-12-14/overnight_ingest/vinay/WhatsApp Chat with Vinay Gahlot.txt` (all 1,506 lines, 08 Sep 2026 → 14 Dec 2026),
`.../nilesh/WhatsApp Chat with Nilesh.txt` (all 106 lines), and the call transcripts for 10, 11, 12, 14 Dec plus the 12-11 meeting event.
Every claim below is grounded in a quoted line. Read this before drafting any reply or planning any deliverable. STANDING_ORDERS 146 and 161 govern all contact.

## Vinay Gahlot — business side, VaultStack AI

**Who he is to this portfolio:** introduced himself 08 Sep 2026 ("Vinay here from VaultStack AI") with an offer letter for Srujan under IIT-G guidelines ("might be released in next few days" — never confirmed received in any source I have read; payment processing form sent 10 Nov). He supplies direction, clients, resources (GPU box via Tailscale, Drive folders, Nilesh); Srujan owns the technical build. Warm, casual, personally considerate ("Take care man" when sick, "Best of luck for your exams").

**The arc (what happened, evidence-quoted):**
- **Owner-defined relationship chain (15 Dec directive):** L2 → Srujan (owner) → Vinay, where Vinay acts as **direct CEO and is willing to behave and work as CTO** — a partner who takes technical direction seriously, not just a client manager. The L2 serves the owner; the owner serves this partnership.
- **07 Dec 2026 — learning mentorship:** Vinay asked Srujan to spend the week on RL basics ("at least you should understand all the basics very deep. Then only you will be able to do something confidently and commercialize things") and offered to study in parallel and discuss together.
- **08 Dec 2026 — engineering collaboration:** RAG-RL test dataset sharing; medical-audio PII removal discussed at pipeline level (timestamp-mapped removal, parallelize steps, "combination of both" sequential/parallel scaling).
- **09 Dec 2026 — the ADE/Harness demo (meeting, Fathom-recorded):** Srujan demonstrated the full setup to Vinay — ADE (Paseo/Orca) over IDEs, the **Hack7 Harness** ("personal intelligence layer... adopts and merges the best methodologies from other harnesses"), the **VaultStack R&D Control Plane** (L1→L0 hierarchy, protocols over prompts, hybrid merging), Free LLM API. Vinay's action items from that meeting: set up Paseo + Free LLM API, study the harness/control-plane concepts, learn EVALS and RL environments, review ~100 RAG-RL commercialization ideas, **recurring 30-min sync every 3 days**. Bank demo interest was inbound. NOTE: this is the one context where Vinay has legitimately seen the Hack7/Control-Plane vocabulary — a deliberate deep-dive. It still does not license jargon in casual chat replies.
- **Sep–Oct 2026 — AksharDrishti/Bhashini OCR hackathon:** first joint deliverable. Srujan built models, PPTs, test kits; presented to the jury alone (28 Oct) while Vinay was in another meeting. Joint naming decision: "All our products are named in vault nomenclature" → VaultVision. Post-jury, the story agreed was "we did in small scale and hope to get better accuracy than sarvam".
- **04–05 Nov 2026 — license awakening:** after the Bodhan custom-license discovery, Vinay: "man we need to ditch bodhan / need to take a fully open source model / We will not be able to commercialize our work on top of it". He thinks commercially first.
- **12–18 Nov 2026 — RAG-RL origin:** Vinay sent VINAY_DIRECTION PDF + plans; Srujan replied with numbered action items; Vinay: "Bro..let's first develop then we will be able to sell". Detailed RAGRL reports sent; Vinay repeatedly: "Man.. summary please", "Please summarise in 5-6 points", "Overall summary and your observations".
- **08 Dec 2026 — mediaCell origin:** "if we want to sell media, music data to all the model training companies across the globe - give me list of all the people and their contacts" → then scoped: "Your main focus is experiment. This is side thing we are exploring."
- **10 Dec 2026 — Second Brain origin (call 16:59):** confidential media company (TV serials), a previous vendor's pilot was scrapped for wrong geography recommendations, wants "a second brain for their creative process", autonomous + interactive, POC first then scale. "this is so important then all the three runs".
- **11 Dec 2026 — Project GUT meeting:** internal EOD proposal, "Vinay owns pricing and Srujan supplies the technical input", "all serious client stuff should be on email".
- **12 Dec 2026 — proposal calls:** "these are very senior people. So we need to give something kind of final thing only to them"; **"use your mind man... we can't just rely on agents to tell us what to build... you'll be just get into that loop"**; accepted ARI(RAG+RL)-as-search-engine + ontology on retrieved chunks for the demo; introduced outcome (worked/did-not-work) and emotion-across-geographies as schema requirements ("label at emotion level across geographies").
- **14 Dec 2026 — ZEE pivot (call 11:47):** ~50,000 contracts, 14-16 attributes for the legal team, exact one-click provenance, video finder ("give me movie scenes where a dog is there"), work with Nilesh, client has own AI head + other vendors so "we need to show something extra", "next 2-3 days let's try to finish". Evening: honest accuracy exchange — Srujan explained uncertain values are never counted as correct; Vinay: "Great!".

**What Vinay expects (operating rules for every draft and deliverable):**
1. **Short summaries first.** 5-6 points, structured, the numbers up front; detail only on request.
2. **Honest numbers, never inflated.** He rewarded the "we don't count uncertain values as correct" answer. Correction of a wrong metric increases trust.
3. **Speed and deadlines.** "Let's speed up things", "10 pm is deadline" — same-day crunches are normal. Silence frustrates him ("Man why it's taking time").
4. **Senior-ready output.** No rough drafts to senior/client people; framework-level content to clients (never internal tech, since "they have their own AI head").
5. **Srujan's own technical judgment.** He explicitly rejected agent-loop dependency: the architecture thinking must be Srujan's.
6. **Commercial framing.** License-safe choices, sellable outputs, proposals with pricing on his side.
7. **Daily check-in rhythm.** His pattern: "what are the updates for today?" — an evening status in plain language fits his rhythm.

**Open items with Vinay (as of 15 Dec):** he still owes Srujan the medical audio samples (variant 2) and the company lists (asked again 14 Dec 5:34pm); Srujan owes Theme A completion + the hosting port hand-off (done via owner, 8101). No message from him yet on 15 Dec — no reply should be pre-drafted (STANDING_ORDERS 161).

**Voice when Srujan writes to him (from the actual chat):** lowercase, "vinay"/"man", short lines, numbered detail lists when needed, honest admissions ("i havent completed yet"), no internal words.

## Nilesh — engineer, VaultStack AI

**Who he is:** peer engineer building the same two ZEE deliverables. First contact 03 Dec 2026 (asked which coding models Srujan uses → claude/grok/minimax/glm/kimi via opencode, free NVIDIA keys). Introduced by Vinay on 14 Dec for the two projects.

**What he expects (from his 14 Dec call + chat):**
1. **Engineer-to-engineer exchange:** real ports, models, metrics, defects, next actions. His own style: "Yes bro", "Hii", "Okay good one", short sharp messages.
2. **Mutual testing:** he asked "host your videofinder on vaultstack... After hosting tell me the port so I can also run some test cases" — he will run test cases on our 8101; Srujan tests his 8100. Comparison on identical queries is the implied next step.
3. **Stack rules he set:** Contract OCR as a separate project, React+TypeScript frontend only, Python backend only, models must run on the VaultStack box (Qwen2.5-VL 7B via Ollama, PaddleOCR CPU); demo is shown on that machine.
4. **His three open technical suggestions (next-stage inputs, not yet implemented):** per-case weighting between SigLIP and Qwen instead of plain RRF ("we had to get a accurate formula or some algo that in which case we had to give which model a greater score"), voice-vs-visual query routing now that Whisper is in, and a re-ranker on the top-10 clips.
5. **Honest scope note:** he benchmarked "qwen vl was way better than siglip" but "still we have to use both for better accuracy".

**Open items with Nilesh:** his pending "have u implemented anything more" (reply drafted at `04_dispatch/central/DRAFT_REPLY_NILESH_2026-12-15.md`, owner sends); the joint next-stage work on his three suggestions; his 8100 remains a comparison target, not a dependency.

**Voice when Srujan writes to him:** short, casual, lowercase, "bro"/"man", numbers and model names only, no internal words.
