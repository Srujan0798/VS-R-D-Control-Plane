# VINAY CALL DECODE + OWNER TRAINING — 20 Dec 20:04 call (read this before every call)

Source: `Vinay Gahlot(00917976828201)_20261220200429.mp3` (591.2 s, sha256 4f6e8835…), transcript at
`02_memory/sources/recordings/2026-12-20/vinay_20261220_2004_transcript.txt` (110 segments).
This file is your training sheet. L2 updates it after every call.

## 1. What Vinay actually said (decoded, in his order)

| # | Vinay's words (paraphrase + key quote) | What it MEANS | What was missed before |
|---|---|---|---|
| 1 | "What is the status in that video rag type of thing… I need to demo it tomorrow evening… **no no, I need it LIVE on my system so that I show from my system**" | He has an EXTERNAL EVENT and will demo the Video Finder himself, from his own machine, to other people. It must be hosted, reachable, and stable — not a video, not a report, not "we built it". | Nobody treated "live on my system" as the deadline. It was buried in a status chat. |
| 2 | "The video finding part is working good, yeah? Yes." | He already believes the product works. His risk is not quality — it's ACCESS. If it fails during his demo, the damage is total. | Work kept going into evaluation polish instead of deployment proof. |
| 3 | "Contract OCR… it is normal now, we need to make it more clear… **the main only thing is it need to match**… what it should match and how it should extract" | His bar for OCR: output must MATCH the contract text, verifiably. Clarity = traceability, not more features. | "Clear" was heard as "better UI/accuracy" instead of "provable match to source". |
| 4 | "I want to make a very structured output… a proper table… **with the yes/no button where and the reference also so that one can easily verify** these are the terms and conditions the contract was signed on" | He described the product spec HIMSELF: table + yes/no + reference to source. This is the exact acceptance test. | The spec existed in his words for weeks; it was never written as THE acceptance criteria. |
| 5 | "I think **open contract** or something — the tool I shared… built specifically for the task… see how it's working, some of its ideas we can take" | He handed a reference implementation. Not optional homework — he checks whether you studied it. | Nobody could answer questions about it on the call. |
| 6 | Prescription redaction: "this is not the highest priority, you can work by taking time" + the whole inpainting discussion | MED-RX-05 is SLOW lane. He explained fine-tuned removal vs blunt white bands and said no top-tier benchmark claims without references. | Effort kept leaking into medical at the expense of his two live asks. |
| 7 | "It has already crossed the 90 percent technology… if we are making it 95, 90, that's it" | "90%" is his informal hope, NOT a spec number. He said himself there's no benchmark for this. | Risk: reporting "90%" as a validated accuracy. Never do that. |
| 8 | "Nilesh is doing separate… I have sent him the entire code… I'll check with Nilesh" + boundaries talk | Two parallel implementations exist. He wants updates shared, NOT code overwritten. Don't merge without agreement. | — |

## 2. The pattern to internalize (why the scolding happened)

Vinay's trust formula: **LIVE + VERIFIABLE > PERFECT**. He scolds when:
- Something he was told works can't be shown working in 60 seconds.
- Answers are status updates ("in progress", "one of ten done") when he asked for outcomes.
- His own words (the spec) get reinterpreted instead of executed literally.

His trust grows when: he clicks a link / runs one command / sees the table with references, himself, without you explaining.

## 3. What to LISTEN for on every call (the 5 captures)

1. **Deadline words**: "tomorrow", "tonight", "by evening", "I need to demo/show" → that's the delivery clock, write it down as the top priority.
2. **Access words**: "live on my system", "send me", "I'll test it" → the deliverable is ACCESS, not code.
3. **Spec words**: when HE describes the output ("table, yes/no, reference") → that IS the acceptance criteria, verbatim.
4. **Priority words**: "not the highest priority", "take time", "first/only thing" → his explicit ranking; never reorder it yourself.
5. **Reference words**: tool/paper/person names he drops → he expects a studied answer next time, not "I'll look into it".

## 4. What to SAY (scripts for the next call)

- Opening, when asked for status: **"Two things live right now: [X] at [URL] — here are 3 test queries I ran 10 minutes ago with results. [Y] runs with one command; I'll show it in 30 seconds."** Never a percent, never "almost done".
- If something is not ready: **"It is not ready for your demo yet. What IS ready is [X], working now. [Y] will be live by [exact hour]; if it slips I'll tell you 2 hours before, not after."** He punishes surprises, not honesty.
- Never say: "90%", "almost", "we are working on it", "the agents are doing it". Say: what runs, where, how to see it, what's missing, when it closes.
- When he names a tool: **"I studied it. Here are 2 ideas we are taking, 1 thing we do differently, and why."**

## 5. Your knowledge gaps to close (study list, in order)

1. **OpenContracts / contract-OCR reference tools** — how they do span-level extraction + PDF highlight anchoring (this is Theme A's "match" mechanic).
2. **What "deployment proof" means**: URL 200 + a real query returning results + logs. You should be able to do this check yourself in 1 minute (curl the URL, read the JSON).
3. **Read the Theme A/B acceptance contract once end-to-end** (`00_governance/CURRENT_PROTOCOLS_2026-12-21/THEME A + THEME B EXECUTION PROTOCOL.md`) — then you can verify Vinay-level acceptance yourself instead of trusting agent words.
4. **One-command demo rehearsal**: before ANY call, run the demo yourself, twice. If you can't demo it in 60 seconds, Vinay can't either.

---

# CALL 2 — 21 Dec 16:29 (375.6 s, sha256 ddac5b02…, transcript: 02_memory/sources/recordings/2026-12-21/vinay_20261221_1629_transcript.txt)

## What Vinay said (decoded)

| # | Vinay's words | Meaning | Action |
|---|---|---|---|
| 1 | "the video extraction part is **the first one priority** from my side and **the OCR is second**" | Explicit ranking: Theme B #1, Theme A #2. | When he asks, answer in THIS order. Never invert it. |
| 2 | "Can you show me anything that is **full completed**?" → "I haven't completed anything" | 15–20 days of work = zero closed items. This is the wound. | ONE thing fully closed > five things 80%. Theme B is designated "the one thing". |
| 3 | "**Try to close one thing**, please" | Completion demand, repeated. | Never report % progress again. Report: closed / not closed, and what closes it. |
| 4 | "you shared some repo also — **can you host it on server and set it up for me** so that I can see it… **just message me when you host it**" | Deliverable = hosted URL + a message from Srujan when live. | Hosting proof = URL 200 + a real query returning results. THEN send the message. Never before. |
| 5 | "let the agents do the thing and **you reply**… the way you reply… doesn't feel like you have put your brain power in it" | Your value = critical REVIEW of agent output, not relaying it. | Before forwarding anything an agent made: open it, test it, find one flaw, fix or flag it. |
| 6 | "agents… will put up a very **rubbish code**… you need to learn… **production level code, how to structure it**" | Your growth track: frameworks, code structure, production patterns. | Study list below. This is how you become "a real master instead of a duplicate master". |
| 7 | "you are not from computer science background… that portion you need to **level up**… you are already doing good" | He rates your effort HIGH; the gap is CS fundamentals, not work ethic. | No shame in it. It is a learnable list (below). |

## The 60-second demo rule (from both calls)
Before ANY call or message to Vinay: run the demo yourself, twice. If you cannot show it working in 60 seconds, it is not done. "Almost ready" is not a state you ever say to him.

## Your study list (production-code fundamentals, in order)
1. **Project structure**: how a real FastAPI app is laid out (routers, services, schemas, config, tests) — study `theme_a_product/product/server/app.py` against a production layout guide; ask the Theme A L1 for the gap list.
2. **Git discipline**: branches, commits per feature, PR review. One hour learning beats a week of chaos.
3. **Testing**: what a unit vs integration vs E2E test is; read the Theme A pytest suite and run it yourself once.
4. **Deployment**: what "hosted" means end-to-end — process manager, port, health check, logs, restart. You did this tonight via the tunnel; know WHY each piece exists.
5. **Reading code before running agents**: 20 minutes reading the agent's diff before accepting it. Ask: would a senior engineer merge this?

## What to say when Vinay next asks "is it done?"
- If closed: "Closed. Here is the URL / the command. I tested it 10 minutes ago with these 3 queries — here are the results."
- If not: "Not closed. [One specific thing] is blocking. It closes by [exact hour]. I will message you the moment it is live." — and then actually send that message.
