# Srujan — relationship, learning and communication guide

**Date:** 10 December 2026  
**Status:** Owner-only working guide. Not sent to Vinay or anyone else.  
**Source basis:** Meeting 14 (`2026-12-09_meeting_vinay_006`) and the refreshed WhatsApp exports (`2026-12-10_chat_exports_refresh_001`).

## 1. What the relationship actually needs now

The relationship is supportive and long-term in intent. Vinay sees complementary strengths: his business, market and evaluation reading; your technical execution and project ownership. He praised your direction and proposed a 30-minute sync every three days. That is evidence of trust and mutual learning, **not** a new formal title, compensation, equity or employment commitment.

The recent chats also show the main friction clearly. On 8 December, a Drive folder was shared before its contents were ready. Vinay asked whether agents had built it and it had been shared blindly. He also said, “Mistakes do happen… When you get to know it, just correct it,” and thanked you when the refreshed link worked.

**The stabilizer is therefore not more automation, more apologies or more frequent messages. It is reliable personal verification, concise ownership and visible correction.**

The 28 November disagreement remains resolved. Do not reopen it or turn this guide into another apology.

## 2. The working agreement to follow

### Before anything is shared

Personally check all six:

1. The exact link opens.
2. The expected files are visible and non-empty.
3. Counts, hashes or examples match what you are claiming.
4. There is one current canonical version, not several competing variants.
5. The message states the result **and** its limit.
6. Vinay’s original source documents are not being sent back as though they were our product.

Do not say “sent” until the content is actually available. Do not say “received” or “opened” unless the other person confirms it.

### Between meetings

Send an update only when at least one is true:

- a measured result changed;
- a usable output is ready and personally checked;
- a real blocker needs Vinay’s action;
- a decision is needed.

No manufactured daily activity is required.

### For the proposed three-day sync

The cadence is still a proposal until you and Vinay choose the actual slot/invite. Use this 30-minute structure:

- **5 minutes — what changed:** only new, verified outcomes.
- **10 minutes — evidence:** one real example, output or failure.
- **10 minutes — meaning:** method and commercial implication in plain language.
- **5 minutes — decisions:** exact next action, owner and required resource.

Open with: **“Today I’ll cover only what changed, what is verified, what is blocked, and the decision I need from you.”**

## 3. What I should train you on

Every meaningful packet should teach you five lines, not merely return a file:

1. **Baseline:** what works now?
2. **Candidate:** what single thing changed?
3. **Environment/task:** what data and workflow does it run on?
4. **Independent grader:** who or what decides correct, wrong or abstain without grading itself?
5. **Decision:** adopt, reject or blocked—and what commercial action follows?

You should be able to explain those five lines without using “agents,” “swarm,” “orchestration” or model names as a substitute for understanding.

## 4. Lesson one now — evals before RL

Use RAG-RL as the example:

- **Baseline:** current production coverage is 22/260; 42/260 is an unadopted sidecar.
- **Candidate:** one selected idea from the four phase documents—not all one hundred ideas at once.
- **Environment/task:** a fixed bank-relevant document set and the exact checklist/workflow the buyer cares about.
- **Independent grader:** frozen answer keys, exact page/period/value checks and a named reviewer who did not build the candidate.
- **Outcome:** correct, wrong and abstained figures; untouched-company evidence; latency/cost; regressions.
- **Commercial decision:** show it, reject it or gather the missing evidence. An interesting idea is not an offering.

The sentence to rehearse is:

**“I have a baseline and one candidate. I froze the task and answer key before looking at candidate output. An independent grader measures correct, wrong, abstained, cost and regressions on untouched evidence. That result—not the demo narrative—decides whether we adopt it.”**

## 5. Lesson two now — what RL is, and what it is not

Learn these terms in order: **state → action → reward → policy → episode → exploration → held-out evaluation.**

Then distinguish four things that are often confused:

- **Agent harness:** coordinates tools and work. It does not learn merely because it runs agents.
- **RL environment:** defines state, actions, transitions and rewards so a policy can be evaluated or improved.
- **Offline bandit/controller:** updates selection weights over recorded outcomes. RR-029’s four-arm EXP3 did this and was not adopted; it did not update neural weights.
- **Neural retriever adaptation:** updates model weights from gradients. RR-030 separated this ARI-faithful offline lane from EXP3; its registered transfer bar killed it.

Do not say “RL works” from a prompt loop, a reranker or a weight-update narrative. Say exactly what was updated, by what signal, on what data, and what untouched result followed.

Rehearse:

**“The harness is the execution environment. The learning method is the update rule. The evaluation is the independent evidence that the update helped somewhere it was not tuned.”**

## 6. Lesson three — research filtering and commercial judgment

Use this evidence order:

1. primary papers, official documentation and raw data;
2. independently reproduced local evidence;
3. generated research documents such as the four Gemini phases;
4. newsletters and social posts.

The four phase captures are valuable source material, but their generated claims are not automatically true or validated. Phase IV’s 100-candidate catalogue is a prioritization input, not 100 working methods.

Today’s LinkedIn post about a scientific-discovery prompt is useful only as a reminder to specify compute constraints, examples, research techniques and a target metric. It is not evidence that a “magic prompt” produces valid science.

For each candidate, ask:

**“Who is the buyer, what exact workflow improves, what independent result proves it, who reviews it, and what is the smallest honest demonstration?”**

## 7. Exact wording you can use

These are drafts for you to review and send yourself. Nothing here has been sent.

### No meaningful update

> Vinay, there is no new measured result to report today. I don’t want to manufacture activity. I’m resolving the current evidence/source blocker and will update you when there is a verified output or a decision we need.

### After a sharing mistake

> You were right—the folder was not ready when I shared it. I have checked the files and opened the link myself now. The issue is corrected. I’ll verify the contents and link before sharing going forward.

Use this only when the correction is actually complete. Do not repeat a long apology thread.

### Four-phase review

> The four phase documents are now preserved for review. I’m checking their claims against primary sources and our measured results before recommending anything. I’ll bring back at most three source-backed options, with the evidence and limits for each—not a hundred unstructured ideas.

### Bank direction

> The bank interest is promising. Before another presentation, we should name the exact workflow, fixed document set and reviewer. I’ll compare the strongest candidate against our current baseline and show correct, wrong, abstained, cost and limitations. Then we can decide whether a client session is justified.

This does not claim that a new demo or pilot is scheduled.

### Asking for the next meeting slot

> The three-day, 30-minute rhythm works for me. What exact slot should we fix? I’ll keep it focused: verified changes, one real example, blockers and decisions.

Send this only if you want to accept and schedule the proposed cadence.

## 8. What not to say

- “We have 100 validated ideas.”
- “The bank pilot/demo is scheduled,” unless it actually is.
- “RL is working,” without the update mechanism and untouched result.
- “The GPU is sorted,” while the fresh NVML check still fails.
- “Medical is ready/released,” while privacy, listening, human review and consent gates remain open.
- “Vinay received/opened everything,” when only a send or attachment is evidenced.
- “The agents did it,” as an explanation for an unchecked output.

## 9. Going forward

Your next useful actions are:

1. Confirm the real three-day sync slot only if you want that cadence.
2. Review the four-phase evaluation when RR-032 returns; then help choose at most three directions.
3. Get the exact bank workflow, fixed document set and named reviewer before any client session.
4. Continue the evals-first rehearsal above, then RL fundamentals; do not start a new training run as a learning substitute.
5. Keep the existing Medical owner/privacy actions, Vault Vision admin/NVML action and mediaCell real-asset/rights gate unchanged.

The operating rule is simple: **check it yourself, explain it simply, state the limit, make the next decision explicit, and let verified work stabilize the relationship.**
