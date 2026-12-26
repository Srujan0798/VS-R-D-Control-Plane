# VINAY EXPECTATION DECODE + OWNER TRAINING — 23 Dec 2026

> **SUPERSEDED IN PART — read `07_training/2026-12-24_VINAY_DECODE_AND_OWNER_CONFIDENCE.md` first.**
> Two facts below are now WRONG and were L2's own error: §1 row 1 and §4 both state that live is **TB-V1.2**
> with cut-over paused. The W8 cut-over executed at **19:56 IST on 23 Dec**; live is **TB-V1.3**. Corrected
> 23 Dec 22:05 IST. The reasoning in §2, §3, §5 and §6 still stands.

**Purpose:** make you able to hold any Vinay conversation from evidence, not from memory or hope.
**Companion:** `07_training/2026-12-21_VINAY_CALL_DECODE_AND_TRAINING.md` (20 Dec call, line-by-line decode).
**Sources:** 20 Dec 20:04 call (591.2 s, sha `4f6e8835…`, 110 segments) · 21 Dec 16:29 call (375.6 s,
sha `ddac5b02…`, 160 segments) · Nilesh 1:1 chat 23 Dec 14:49–14:58 · L2 verification pass 23 Dec 21:56 IST.

---

## 1. What Vinay has actually asked for — in his own priority order

| # | His ask | Evidence | Status right now |
|---|---|---|---|
| 1 | **Video RAG live on HIS system** for a demo — *"no no, I need it LIVE on my system so that I show from my system"* | 20 Dec 20:04 | **Partly met.** A live public URL exists and answers (200 root, 401 gated health) — but it is **TB-V1.2**, not the newest TB-V1.3. |
| 2 | **Video extraction FIRST, Contract OCR second** | 21 Dec 16:29 | Held. TB-V1.3 is staged; cut-over is paused for your ratification. |
| 3 | **"Try to close one thing, please"** — *"Can you show me anything that is full completed? — I haven't completed anything"* | 21 Dec 16:29 | **Not met.** TA-V1.3 is the closest thing to closed (21/21 gates, tag `ta-v1.3`, production live). Medical and MediaCell were reported closed and **failed verification**. |
| 4 | **Host it and just message me when you host it** | 21 Dec 16:29 | You send. Agents never contact him. |
| 5 | **Contract OCR "it need to match"** — structured table, yes/no buttons, references so anyone can verify | 20 Dec 20:04 | **Unmeasured.** TA-V1.4 is active on branch `ta-v1.4`; E2E grid passes 7/7 — but `correctness vs human gold: NOT MEASURED`. On a 5-contract batch, **16 of 70 cells are flagged "Needs verification"**. |
| 6 | **Study OpenContracts, take its ideas** | 20 Dec 20:04 | Folded into TA-V1.4 scope. |
| 7 | **Code quality** — agents produce rubbish code; you learn production structure and review their output | 21 Dec 16:29 | **On you.** No agent can do this for you. |
| 8 | Prescriptions are the slow lane — *"you can work by taking time"* | 20 Dec 20:04 | Correctly still open, with owner gates. |
| 9 | Nilesh runs a parallel implementation — share updates, don't overwrite | 20 Dec 20:04 | Boundaries held. |

## 2. Why the scolding happened — the actual pattern

Vinay's trust formula is **LIVE + VERIFIABLE > PERFECT**. He does not punish imperfect work. He punishes
three specific things:

1. **Being told something works, then not being able to see it work in 60 seconds.** He asked for a live
   demo on his own machine. Anything that needs an explanation before it runs is a failure in his eyes.
2. **Status updates when he asked for outcomes.** "In progress", "one of ten done" — he heard that and said
   *"I haven't completed anything."*
3. **His words being reinterpreted instead of executed.** He said the OCR output *needs to match*. That is a
   correctness requirement, not a UI requirement.

His trust grows when he clicks a link, or runs one command, or sees the table with references — himself,
without you narrating. **Every hour you spend making something more polished is worth less than one minute
of him verifying something himself.**

## 3. The 23 Dec signal you should not ignore

Nilesh tested the contract OCR live on 23 Dec and wrote: *"in contract one it seems good but we have to do
more and more testing by putting contracts and checking are we getting exact attributes."*

That is Vinay's requirement #5 arriving through a third party. A second person, unprompted, found the
attribute-accuracy gap. It is now requirement **E15** in the TA-V1.4 contract. The correct reading: the UI is
good enough that a tester moves past it and starts asking whether the numbers are right. **That is the exact
moment the product becomes sellable or dies.** If attribute accuracy is not measured against human gold, you
cannot answer the next question — "how accurate is it?" — and that question is coming.

## 4. The honest gap, stated plainly

| Vinay's bar | Where you actually are | Gap |
|---|---|---|
| One thing fully closed | Nothing cleanly closed. TA-V1.3 is closed but its correctness is unmeasured. | **Close one lane end-to-end and prove it.** |
| Video RAG live and current | Live is TB-V1.2; TB-V1.3 staged, cut-over held | Ratify the cut-over, or ship TB-V1.3 as the demo build. |
| OCR "needs to match" | Engine unchanged since TA-V1.3; ablation showed net improvement 0 | Build a real gold set. Until then you cannot claim accuracy — and L0-A correctly refused to. |
| Production-credible code | Agents still produce code you must review | Read their diffs. This is the skill he is asking you to build. |

## 5. What to do in the next call

**Lead with the one closed thing and its proof, not with the list.** Something like: *"Video RAG is live at
this URL — open it now. Contract OCR is on the same pattern; here is the table with references. Here is the
one thing I have not measured yet, and here is when I will."*

Then:

- **Show, don't narrate.** Hand him a URL he can open while you are on the call. If it needs a tunnel or a
  login, say so before he clicks.
- **Name the unmeasured thing yourself, first.** "Correctness against human gold is not measured — no gold
  set exists" is a strength when you say it before he finds it. It is a defeat when he finds it.
- **Never say "closed" for anything whose evidence you have not personally opened.** Tonight two lanes were
  reported closed and did not survive a hash check. That is exactly how trust dies in one sentence.
- **Do not bring the prescription work into the conversation** unless he asks. He explicitly parked it.

## 6. The one-line rule to carry

**If you cannot open it, click it, or hash it in front of him, it is not done — no matter what any agent
told you it is.**
