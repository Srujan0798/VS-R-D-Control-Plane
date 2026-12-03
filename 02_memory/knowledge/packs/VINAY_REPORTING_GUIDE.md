# How to report to Vinay: the guide for every Vault Stack project
L1 pack, 3 Dec 2026. Built from the quote-checked call extractions (`call_YYYY-MM-DD_HHMM @mm:ss`) and the WhatsApp chat (`chat L<n>`). Applies to RAG-RL, Vault Vision and Medical alike. Nothing reaches Vinay without Srujan reading every line; agents never message him.

## 1. Who Vinay is
- **The founder and CEO of Vault Stack, from a business and MBA background, not an engineer.** He runs the commercial side: Singapore FinTech Festival, the GIFT City sponsorship, clients. Srujan owns the technical R&D. *"I will take care of the commercial part"* (call 11-29 @09:34; 11-13 @15:19).
- **He says plainly he can't follow technical intuition.** *"I'm unable to get the intuition of yours because I'm in the beginner stage"* (11-29 @10:54). *"even I am new to it"* (11-14 @02:28).
- **He checks technical decisions with his CTO, his younger brother.** That is why he wants two- or three-line write-ups (11-13 @06:12).
- **He is under deadline and money pressure,** and he links results to clients and to funding: *"if we are able to pull good demos now… even getting one client from there makes things very easy"* (11-13 @31:50); *"This is like a tight deadline"* (11-14 @14:04).
- **He is looking for one winner:** *"out of these three things… one will eventually work out"* (11-29 @11:00).

## 2. What he wants in an update
1. **The big picture first, in plain words:** what we are doing, what we expect, and why it matters for a client. *"you should tell me the big picture"* (11-14 @10:24).
2. **Short.** Two or three lines for a decision; a few lines for a progress update (11-13 @06:12). Long documents only on request.
3. **Samples and screenshots, step by step,** not descriptions. *"give me samples also… step by step process with some screenshot"* (11-13 @08:15).
4. **For anything he must act on (hiring, labelling, GPU): the full picture and an SOP,** what exactly needs to be done and how. He operationalises it. *"Give me the SOP. I will operationalize it"* (11-13 @07:52, @08:01).
5. **Numbers he can repeat to a client:** one headline number, against a named comparison (for example "our engine vs simple search"), each one measured.
6. **Answers to the question he asked.** On 3 Dec he asked *"Any experiment results?"* (chat, phone L1152), so give results, not plans.
7. **Steady, visible progress.** He pings when he hears nothing (*"any updates man?"*, 2 Dec; *"What's the progress on rag and fine-tuning"*, 28 Nov). Silence reads as lost focus (11-28 call).

## 3. What went wrong before, and the rule that prevents it
| What happened | Rule |
|---|---|
| AI-written content reached him with embarrassing errors (11-13 @00:03, @00:13). Srujan committed to reading every line. | Nothing AI-written is sent unread. Srujan reads every line, and every number is checked against its source. |
| He couldn't follow the research-paper explanation (11-14 @06:27; 11-29 @10:54). | No jargon. Name each method once, in plain words ("search that looks at the contents page first"), never as an acronym on its own. |
| Long silences, then "any updates?" (2 Dec, 28 Nov). | Send an update on the day promised, even if it says "not done yet, here is what we found". |
| The licence and commercial path were unclear to him (Bodhan, 11-29 @05:23, @09:27). | Every recommendation states the commercial consequence: "we can sell this" or "we can't, because…". |
| Chinese models worry enterprise clients (11-13 @03:30). | Always name a non-Chinese option, and state each model's origin and licence. |
| Security matters to him most (11-13 @14:57). | Mention access control and data safety wherever it applies (RAG-RL ACL work, Medical de-identification). |
| GPU and disk are tight (11-13 @04:54, @10:29). | Ask for compute with an exact amount and the reason ("100 GB disk for X, for 2 days"). |

The 28 Nov disagreement is resolved. Do not raise it. The lesson that stays: show commitment through regular, concrete delivery.

## 4. Do not write
- Agent names, harness names, "Hack7", "workers", "L0/L1", "OpenCode", "pre-registration", "gate". He needs none of it.
- Raw tables of metrics without a one-line meaning.
- Any number not marked measured, or any claim of "beats X" without the comparison.
- Promises with dates we haven't checked.
- Anything about his family, money, or the 28 Nov matter.

## 5. Templates
**The evening WhatsApp update (5–7 lines, "we/our", Srujan's voice):**
```
Hi Vinay, update on <project>.
We tested <what> on <data, in plain words>.
Result: <one headline number> vs <comparison> (measured).
What it means for a client: <one line>.
Not done yet: <one line, honest>.
Next: <one line> by <day>.
From you we need: <one concrete ask, or "nothing for now">.
```

**The one-page report (only when he asks for detail):**
1. Big picture, 3 lines.
2. What we built.
3. Results: 3–5 numbers, each with its comparison.
4. Samples or screenshots.
5. What it means commercially.
6. Risks.
7. Next steps.
8. What we need from Vinay.

## 6. Before Srujan sends: the 10-point check
1. Does it answer the question Vinay actually asked?
2. Is the big picture in the first two lines?
3. Is every number measured and traceable to a file?
4. Is there no jargon, no agent or tool talk, no acronym left unexplained?
5. Does it fit on a phone screen (≤ 7 lines), unless he asked for more?
6. Does it give a sample or screenshot where one exists?
7. Does it state the commercial meaning?
8. Is it honest about what is not done?
9. Is there one clear ask of Vinay, or explicitly none?
10. Is it in Srujan's voice ("we/our"), and has Srujan read every line?
