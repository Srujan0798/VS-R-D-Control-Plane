# Vinay call — what to say

**25 Dec 2026, 3 pm.** Say it in this order. Do not reorganise it. The order is the argument.

Every line below is something I verified on disk today. Nothing here is a status word from a document.

---

## 1. OPEN — close one thing first (30 seconds)

> "Before anything else: Video Finder is closed and it is live. It has been running on V1.3 since 23 December, 7:57 pm, same process, no restarts. You have the link and the key — open it now, I'll wait."

Then stop talking. Let him open it. **That is the whole point of the first two minutes.**

If the tunnel is slow, say: "The tunnel is on a free tier, it sometimes stalls. Reload once." Do not apologise for it or explain it further.

---

## 2. THE DESIGN CHOICE HE ASKED FOR (45 seconds)

> "The contract app is the second thing. The one decision I want you to notice: it does not call a language model at all. Text layer comes from PyMuPDF, scanned pages go through RapidOCR, and the field logic is deterministic. On 11 December you said it should not be a completely LLM-driven thing. That is the design. There is no model in the path that can invent a clause."

Then show the table:

> "On 20 December you asked for a proper table with a yes/no button and the reference, so anyone can verify. That is what this is. Fourteen fields. Every field shows the page, the quoted sentence, and the box it came from. Click the box, it takes you to the sentence. You are not trusting me — you are checking me."

---

## 3. THE HONEST GAP — say this before he asks (30 seconds)

This is the part that earns you the room. Do not skip it and do not soften it.

> "Here is what I cannot tell you, and I want to say it before you ask. I cannot give you an accuracy number for the contract extractor. Not because it is bad — because there is no human-verified gold set yet. If I gave you a percentage right now I would be making it up.
>
> So what I did instead: I shipped the worksheet. 168 rows, one per contract per field, with the engine's answer, the quote and the box already filled in, and the correct value column empty. One reviewer, one afternoon, and we have a real number. That is the next thing I need from you — a person, not a tool."

If he pushes "so is it working or not":

> "The provenance is measured. On twelve real contracts, 195 locator checks, the cited quote contained the value 194 times. That tells you the pointer is honest. It does not tell you the value is legally right — only a human can tell you that, and that is exactly the gap I just named."

---

## 4. WHAT WE ARE WILLING TO EVOLVE (30 seconds)

> "Three things I am changing, and I want you to hold me to them.
>
> One — the extractor currently emits a status when the cited quote does not actually contain the value. Seven of twelve wrong fields are that one bug. The fix is a refusal rule: no value token inside the cited region, no status. That is a small change and it removes more than half the errors.
>
> Two — video retrieval. The reranker is a small bi-encoder, not a cross-encoder. That is the main reason borderline queries are weak. I have not changed it because it is measured against a frozen index and I will not move it without a before/after on your data.
>
> Three — hosting. Right now the demo runs on my laptop through a free tunnel. That is not a product. It needs a real host with TLS that we control."

---

## 5. PRESCRIPTIONS — one line, then stop (20 seconds)

If he raises them, and only if:

> "Not ready to show you. I will tell you exactly why instead of showing you something wrong.
>
> The five pages are redacted, the prescription body is untouched, and nothing is cropped. But the identity boxes have never been approved by a human, and nobody — not me, not any model — has actually looked at the output and confirmed the name is unreadable. The only check that ran was a pixel check, and a pixel check cannot read handwriting.
>
> Your 17 December condition was: boxes approved, visual and clinical verification done, a designated clinician transcribes the gold. None of the three is done. So I am not sending it. That is not a delay — that is the rule you set, and I am following it."

**Then stop. Do not add anything. Do not offer a partial. Do not explain the incident.**

If he asks about the earlier message with prescription text in it:

> "That was a mistake on my side. It should not have gone out. It is not happening again." — one sentence, no detail, move on.

---

## 6. THE ASK (20 seconds)

> "Two things from you.
>
> One — a named person to fill the gold column on the contract worksheet. That converts everything I just said into a number.
>
> Two — a decision on the prescriptions. Either you approve the identity boxes yourself, or you name the clinician. I cannot approve my own redaction and I should not be the one signing it."

Close with:

> "You said you wanted one thing closed. Video Finder is closed. The rest I have told you exactly where it stands."

---

## IF HE SAYS "you have not sent that report yet"

> "Which report? I want to send the right one, not a guess."

Do not guess. There are several candidates and guessing wrong is worse than asking.

## IF HE ASKS "improved more?" (Nilesh's question)

> "Not in the extractor. What changed is that I ran twelve real contracts through the live app and wrote down every wrong field with its page, quote and box. Twelve wrong fields, one dominant cause. You will get before/after on those, not a claim."

---

## NUMBERS — USE THESE, DO NOT IMPROVISE

| Say this | Source |
|---|---|
| Video Finder live since 23 Dec, 7:57 pm, no restarts | verified today |
| Contract app: no LLM in the extraction path | engine design, TA-V1.3 / engine 1.1.0 |
| 14 fields, page + quote + box per field | app |
| 12 real contracts, 195 locator checks | `locator_accuracy.json` |
| 168-row worksheet, gold column empty | `evidence/review_worksheet.csv` |
| Prescriptions: boxes not approved, no visual review | `boxes/*.json`, `PER_CASE_QA.json` |

## DO NOT SAY

- Any accuracy percentage for the contract extractor. There is no gold set.
- Any headline eval pass count for video retrieval. Two different counts exist in our own records and I have not reconciled them. If he asks, say "I will get you the number with the method, not from memory."
- "5/5 PASS" for the prescriptions. That is a pixel check, not a privacy check.
- Anything about Hack7, harnesses, agent counts, or swarm sizes. He does not care and it will sound like process instead of product.
- "Done", "closed", "clean" about the prescriptions, in any phrasing.
