# Owner narrative — what I would build and why

**For:** Vinay
**From:** Srujan
**Date:** 11 December 2026
**Status:** internal high-level proposal content. Not client-approved, not priced, not sent.

---

## 1. The problem, as I actually understand it

The show runs on judgement. That is not a flaw — the people who read a room correctly are the reason the show works. The problem is that their judgement is not written down in a form the next person can use.

Three things leak. I did not invent these; they came out of the interviews and the call.

**Knowledge leaks.** Show DNA, "top three things that worked and did not work", arc learnings — these sit inside decks, Word files and people's heads, per show, per person, per year. A new executive starts from zero. When someone leaves, the learning leaves. Five of the six interviewees said some version of this.

**Signal leaks.** BARC gives minute-by-minute ratings. Matching those minutes to scenes is done by hand, on request. Thousands of FGD and comment lines are read through agency decks. So the answer to "which scene lost the viewer" exists but arrives late, or not at all.

**Bets leak.** Pitches, remakes and movie buys are judged on experience. An earlier AI attempt got called out for the worst possible reason: it read a hit as a likely failure, and its advice came back generic — "increase information". That failure is the most useful thing in this brief, because it tells us what not to build.

And the constraint that sits above all of it: a creative call cannot be automated. We settled that early — the brain advises, the human decides — and you repeated it back when you walked through the design principles, so I am treating it as fixed. Everything below is shaped by it, together with your instruction that this must not be a pure LLM system.

## 2. What the first slice actually is

Not a chatbot over PDFs. One governed memory, with one workflow sitting on top of it.

Take one scene. It has a timecode range, a synopsis, a few tags, and a set of minute ratings under it. The system stores the source, the version, the hash and the exact locator for each of those things. When someone asks "what worked in this show at the story level", the answer comes back as *evidence*, not as an opinion:

- the claim, in one line, marked `human_confirmed` or `proposed`;
- the exact source ID and version behind it;
- counter-evidence, shown next to the support, not hidden;
- the review date, so an old learning cannot quietly pass as current;
- and, where the honest answer is "no evidence" or "the evidence conflicts", an explicit abstention instead of a confident sentence.

I would rather ship a system that says "I do not have enough to answer that" than one that always has an answer. Every failure mode in this domain — the Vasudha miss, the generic advice, a number pulled out of the air — is a system being confident where it had no right to be.

That is why the first slice is **Run, not Create and not Invest.** Run is where the data already exists, where four interviewees asked for it, and where a wrong answer is cheap to catch because the episode has already aired. Create and Invest carry much larger decisions and much thinner evidence today.

## 3. How I would keep it honest — the part that matters technically

The phrase "deterministic LLM" gets used loosely. I want to be precise about what I can actually promise.

I cannot make a language model infallible by setting temperature to zero. What I can do is make the *system around it* deterministic:

- the source is identified by hash and version before anything is read;
- joins between episode, scene, timecode and rating are code, not inference;
- permissions are applied before retrieval, so a restricted row cannot leak into a prompt or a citation;
- every number that appears as a number is computed by code over validated rows;
- LLM text is allowed to phrase and summarise what retrieval already found, and it is checked against citations before it is shown;
- anything that cannot be resolved abstains, and the abstention is visible.

So when I say deterministic, I mean versioned workflows, schema-validated records, typed failure states, a fixed retrieval path, replayable traces and a human approval gate. That is engineering, and it is testable. "The model is deterministic" is not a claim I will make, because it is not true.

## 4. What exists today, and what does not

I want to be exact here, because a proposal that inflates its own evidence destroys the only argument we have.

**Exists and is measured.** A sealed local baseline that passes 10 of 10 frozen cases with zero external calls, mean 0.389 ms. A Show Memory module with 33 passing tests that answers with cited evidence, separates proposed from human-confirmed learnings, refuses agent self-approval and returns `leave_as_is` when that is the right answer. A Scene Lab that aligns minutes to scenes deterministically — I re-ran it on a shuffled copy of the same fixture and got a byte-identical digest. A local workbench whose 17 tests pass, including the replay contract test; that suite was broken when I started, and the UI workstream fixed it while I was writing this.

**Frozen but not yet graded.** Seventeen evaluation cases covering alignment, citation, scope, expiry, conflict, permissions, proposed-versus-confirmed, no-causal-claim-from-one-rating-move, no-LLM-probability and replay. The case set and ground truth are frozen with hashes before any candidate was scored. Grading has not run.

**Not run at all.** Any real client row. Any model call. Any deployment. Those three are deliberate boundaries, not gaps I am papering over.

**Fabricated throughout.** Every show, episode, scene, rating and claim in the working slice is invented. That is a deliberate boundary, not a shortcut: no real row can leak into a system that was never approved to hold one.

## 5. What I would build in what order — and this is a proposal, not a commitment

Phases, durations and gates below are `PROPOSAL_ONLY`. The only deadline that exists is Vinay's internal EOD target for this document, and the meeting explicitly says no POC is required for the proposal (`DEC11:37`).

**Phase 0 — foundations.** Rights, retention and role mapping agreed in writing. Source inventory confirmed: scripts, video, timecodes, minute-rating history, raw FGDs, Show DNA documents. One taxonomy workshop so "emotion", "trope", "track" and "high point" mean the same thing to the system and to the creative team. Exit gate: a real source is ingested, hashed, permissioned and cited end to end, with the owner's sign-off.

**Phase 1 — Run slice on live shows.** Scene Lab, Show Memory, Ask the Brain, and the learning ledger with human confirmation. Exit gate: for a named set of episodes, every minute is either aligned to a scene or explicitly reported as unalignable, and a creative reviewer accepts the cited answers on a sampled set.

**Phase 2 — Create options.** Idea bank over pitches and story discussions with consent recorded; story/track/making recommendations that must cite an internal precedent; audience simulation only after it is calibrated against real FGDs. Exit gate: design partners rate the recommendations specific and useful, and the system's abstention rate is acceptable to them.

**Phase 3 — Invest options.** Movie grading, remake fit, production risk. These need years of airing history and the most restricted financial data, so they come last and run in shadow mode beside the current process before anyone relies on them.

Each gate is an evidence checkpoint, not a date. If a gate fails, the phase does not start. That is the only way this stays credible with a client who has already been disappointed once.

## 6. What I need from you and from the client

Nothing here can start on its own. The blockers are real, not procedural:

1. **A named first user and an acceptance owner.** Without a person who will use this weekly and say whether it helped, Phase 1 has no exit condition.
2. **Data rights, retention and residency, in writing.** Which sources, whose consent, how long, who may see what.
3. **The actual source inventory.** Scripts and video with timecodes, minute ratings beyond the launch month, raw FGD material, and the Show DNA / arc documents.
4. **The earlier model's inputs and outputs**, including how it judged the show it got wrong. That is our cheapest negative test set.
5. **A hit-test set** — shows whose outcome is already known — so any predictive component has something to be measured against before a creative ever sees it.
6. **The on-prem decision and the hardware envelope.** The stated preference is that data does not leave and no third party sees it. I have designed to that envelope. I have not selected a model, a GPU or a cloud, because the meeting did not select one and I will not guess.

## 7. What I am not claiming

- Not claiming the client requires a POC. The meeting says the proposal does not need one.
- Not claiming client validation, acceptance or sign-off of anything in this brief.
- Not claiming production readiness, deployment or a delivery date.
- Not selling a price. Pricing and commercial terms are Vinay's, and this document deliberately contains no number, no currency and no cost model. The cost workpackage's earlier figures were explicitly withdrawn as unsourced assumptions, and I am not reintroducing them.
- Not claiming any accuracy figure for simulated audiences. A spoken remark in the call referenced unnamed papers for a high accuracy figure; no benchmark and no citation exist in this project, so it is recorded as unverified and is not used as a design input.
- Not claiming a star score or a single percentage ranking between architectures. That scorecard's displayed totals did not follow its own stated weights and ratings, so it was withdrawn; the architecture decision is made on hard gates instead (`E-B1ADR §11.2`).

## 8. The one-line version

The memory is the asset. Models are replaceable, and I would treat them that way. Build the memory so that every claim it makes can be traced to a source version and a named human — and run it first on the shows already on air, where being wrong is survivable and being right is worth money.
