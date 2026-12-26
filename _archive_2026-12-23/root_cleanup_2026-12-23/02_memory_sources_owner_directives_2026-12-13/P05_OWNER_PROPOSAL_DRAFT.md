# P05 — Media's Second Brain: the high-level technical proposal

**For:** Vinay
**From:** Srujan
**Date:** 11 December 2026
**Project codename:** Project Gut (the client's identity stays confidential; I have not inferred it and nothing here needs it)

**Status:** internal high-level proposal. Not priced — commercial terms are yours.
Not sent. Not client-accepted. Not a commitment to a pilot, a deployment or a date.

---

## 1. The problem, as I actually understand it

The creative teams already have the data. What they do not have is a place where a decision, its evidence and its outcome stay attached to each other.

Three specific defects, all named in the interviews rather than invented by me:

1. **Learnings are stored per show, per deck, per person.** Show DNA, "what worked and what did not" and arc lessons sit in documents, not in a queried store, so they cannot be compared across shows. A new executive starts from zero, and when someone leaves, the learning leaves with them.
2. **Scene-level attribution is manual.** Minute-level ratings are published, but mapping those minutes onto scenes is done by hand and only on request, so the signal arrives after the decision window.
3. **Earlier predictions came from a system that could not show its work.** A prior model rated a market-wide hit as a likely failure and produced generic advice. That is the negative requirement this design is built against: **if the system cannot show evidence, it must not answer.**

The consequence is not "we need AI". It is: the organisation cannot currently retrieve its own evidence at the moment of decision, and cannot tell a remembered fact from a confident guess.

## 2. The first slice, precisely

Not a chatbot over PDFs. **One governed memory, with one workflow sitting on top of it.** The first slice is **Show Memory on top of Scene Lab**, for shows already on air, on fabricated data until real data is approved.

- **Scene Lab** ingests an episode with its scenes, minute ratings and annotations, and outputs an alignment record: which minutes belong to which scene, which minutes are unassigned and why, which scenes could not be resolved, and a digest over the normalised inputs and output.
- **Show Memory** holds a living record per show — episodes, scenes, decisions and learnings — with each learning carrying scope, support, counter-evidence, owner, approver, review date and revision history.
- **Ask the Brain (scoped)** takes one question, one show, one decision area, one role and one as-of date, and returns one explicit outcome with citations, support, counter-evidence, unknowns and limits.

Two states are as important as the answers: **"leave as is"** and **"abstain"**. I would rather ship a system that says "I do not have enough to answer that" than one that always has an answer. Every failure mode in this domain — the prior model reading a hit as a likely failure, advice that sounds like "increase information", a number pulled out of the air — is a system being confident where it had no right to be.

The first slice deliberately does **not** include the idea bank, story doctor, story room, audience simulator, movie reckoner, adaptation advisor or production sentinel. They are named in §6 as later options with their own gates, because shipping them now would mean shipping them without evidence.

## 3. The workflow it has to fit

| Pool | What the person is doing | What the system answers | Cost of a wrong answer |
|---|---|---|---|
| **Run** | Protecting a show already on air: which scene held or lost viewers, what the audience said, is this trend a fit | Scene-level evidence, show memory, early warning, research synthesis | Survivable — the episode has aired and can be corrected next week |
| **Create** | Raising the hit rate on new content: pitches, tracks, story options, simulated audiences | Precedent, recommendations, option sets | Expensive — a wrong track costs months |
| **Invest** | Capital bets: buys, remakes, production risk | Longevity and fit estimates with intervals, production benchmarks | Highest — a single title decision is large |

**Run first.** Ease of correction, presence of data, and the fact that Run builds the memory that Create and Invest need all point the same way.

## 4. How it is built

One governed memory with **three distinct stores** inside it. Keeping them distinct is what stops the system confusing a fact with an opinion:

| Store | Holds | Written by | Never contains |
|---|---|---|---|
| **Content graph** | Entities and relations — shows, episodes, scenes, characters, arcs, tropes, emotion tags, pitches — with typed edges, provenance and validity dates | Ingestion plus a human review of extracted entities | Interpretations, quality ratings or predictions |
| **Learning ledger** | Scoped claims: *what worked*, *what did not* — with support, counter-evidence, owner, approver, review date, status and revision history | Agents and people may propose; **only a named human confirms** | Anything unscoped, or any claim without a resolvable source version |
| **Metric store** | Observations: minute ratings, reach, engagement, coded responses — each with market, segment, period, unit and source version | Ingestion of validated source rows only | Conclusions, causal statements, or derived scores presented as data |

The graph answers *what is connected to what*; the ledger answers *what we believe and on whose authority*; the metric store answers *what was measured*. A recommendation is assembled across all three and must cite into all three.

Seven layers sit on top, each with one job and a defined failure behaviour: source ingestion and registry → canonical relational model → deterministic compute (timecode arithmetic, scene joins, aggregation, scope, expiry, conflict, citation resolution) → permission layer → retrieval → answer assembly → surface (a local browser workbench and a replay path that must render the same domain answer).

## 5. Databases and retrieval, per capability

No vendor, engine or model is selected here. Selection is a Phase 0 decision against measured requirements, because picking a database before knowing the query shapes is how these projects acquire three stores and no truth.

| Capability | Store / technique | Why this and not more | Gate before adding complexity |
|---|---|---|---|
| Source identity, versions, locators | Object store for immutable bytes + registry rows in the relational store | Sources must never be mutated in place; hashes must be checkable years later | None — required from day one |
| Shows, episodes, scenes, ratings, claims, decisions | Relational (SQL) with explicit schemas and foreign keys | These are joins and constraints, not text similarity. SQL is the only place numeric truth should live | None |
| Permission and scope filtering | Row-level policy in the same relational store | Filtering must happen before retrieval, in the same transaction, not in application code after the fact | None |
| Audit, revisions, decision history | Append-only table / log | History is the product. Overwrites destroy the only defensible record | None |
| "What did we learn about X in this show" | Exact/lexical full-text search with permission and scope filters | The questions are mostly term-anchored. Lexical retrieval is explainable, cheap and permission-safe | Vector only after a paraphrased query set shows a measured recall gap |
| Paraphrase-heavy semantic questions | Vector/semantic retrieval over permission-filtered chunks | Genuinely useful for "something like this", but it adds an index that must share the permission and citation contract | Frozen paraphrase set + measured recall improvement + no permission leakage |
| Multi-hop relationships | Relational joins first; graph projection only on evidence | Relationship traversal can be done with joins and typed edges for a long time | Frozen multi-hop set where joins fail the acceptance criterion |
| OCR / ASR / scene segmentation | Deterministic parsing first; a partner model only on measured need | Hinglish transcription and scene detection are real problems, but they are measured problems, and no download or training is authorised now | Measured error rate on permitted data, private deployment available |

## 6. Who owns what

This is the table I would put in front of any technical reviewer. It is the answer to "is this just an LLM".

| Layer | Owns | Must never own | How it is controlled |
|---|---|---|---|
| **Deterministic code + relational stores** | Identity, hash, version; schema and unit validation; timecode and scene joins; metric aggregation; permissions; scope; expiry and conflict; state transitions; citation resolution; replay and audit | Creative judgement; implicit alias or overlap resolution; probabilities | Fixed config hashes; typed error states; idempotent ingestion; append-only revision history |
| **ML (only after a named benchmark)** | Candidate extraction: scene segmentation, OCR/ASR, entity-resolution candidates, semantic reranking, theme clustering | Canonical truth before human or rule review; numeric prediction without a defined target and back-test; access decisions | Labelled evaluation set, model/version/config hash, uncertainty treatment, review state, fallback path |
| **LLM (bounded, grounded)** | Query reformulation; metadata extraction candidates; summarising *retrieved* evidence; exploring options; drafting | Numbers, probabilities, causal claims; direct canonical writes; permission bypass; final creative or commercial decisions; invented citations | Post-filter evidence only; schema-constrained output; citation verification; abstention on mismatch; model/prompt hash logged; human gate |
| **Human** | Creative direction; confirming, challenging, expiring or superseding learnings; scope and review dates; rights and access; approving ambiguous mappings; the final use of any recommendation | Being replaced by an aggregate score or an agent | Named actor, role, timestamp, reason, review state |

**On "deterministic LLM".** I can make the system *around* the model deterministic — retrieval, schemas, validators, citation checks, abstention, replay, approval. I cannot make the model itself guaranteed-correct, and I will not claim it is. What I will promise is that no model output reaches a user without passing the checks in §4, and that the system has a correct answer path which does not need a model at all. That path is what the first slice ships.

## 7. What exists today, and what does not

I want to be exact here, because a proposal that inflates its own evidence destroys the only argument we have. Everything below is reproducible from the workspace with the commands quoted.

**Built and measured.**

- A frozen 17-case evaluation with ground truth written before any candidate was scored, plus a regression gate over 16 sealed baseline artifacts. The freeze check passes and the sealed baseline bytes are unchanged.
- A Show Memory module: 33 unit tests pass. It answers with cited evidence, separates proposed from human-confirmed learnings, refuses agent self-approval, and returns `leave_as_is` when that is the right answer.
- A local browser workbench: 17 tests pass, including the replay contract, plus a recorded browser QA pass.
- The integrated slice — Scene Lab alignment feeding Show Memory's learning ledger, served over a loopback-only HTTP transport that the workbench consumes. 22 tests pass across the two owner adapters and the integration.
- A source ledger: 129 registered sources, 12 of 12 dispositions, 32 claims and 14 unknowns, checked by a 79-check verifier that passes.
- The Vinay quote record: 19 of 19 quotes matched exactly against their named sources by a deterministic `str.find` verifier.
- Scene Lab alignment is order-independent: on a shuffled copy of the same fixture the output digest is byte-identical (`sha256:585ff9be…`).

**Graded.** All 17 frozen cases are graded and pass, covering source fidelity, date/time alignment, out-of-order rows, citation and version resolution, scope limitation, expiry and review, permissions, conflicting evidence, the refusal to read causation into a single rating movement, the no-probability rule, unresolved scene joins, proposed versus human-confirmed, `leave_as_is`, the UI replay contract, and the integrated slice. Regenerating every candidate from the modules produces byte-identical files, and re-grading produces an identical result — the replay gate passes, with zero external calls and zero external cost.

**Two things I am not glossing over.** The eight Scene Lab cases were answered by an owner adapter I published against the real Scene Lab module, because the Scene Lab workstream had not published its own adapter and its module was mid-refactor at the time. That module still has no unit test suite, which it should have. And it has one defect I recorded: an annotation row that declares no episode is counted as kept, but is neither placed into an episode nor listed as unresolved. The slice reports that row as an unresolved join rather than inventing an episode for it, which is the behaviour we want, but the module should be saying so itself.

**Not run at all.** Any real client row. Any model call. Any deployment. Any external contact. Those three are deliberate boundaries, not gaps I am papering over.

**Fabricated throughout.** Every show, episode, scene, rating and claim in the working slice is invented. That is a deliberate boundary: no real row can leak into a system that was never approved to hold one.

## 8. How it gets judged

Evaluation is frozen before implementation is tuned. That is the only way the numbers mean anything, and it is the direct answer to "the earlier model failed a basic test".

**Frozen today:** 17 cases covering source fidelity; date/time alignment; out-of-order rows; citation and version resolution; scope limitation; expiry and review; permissions; conflicting evidence; no causal claim from a single rating movement; no model-generated probability; unresolved scene joins; proposed versus human-confirmed; `leave_as_is`; the UI replay contract; and an integrated scene-aligned slice. Every answer is graded against a fixed result schema, with a global ban on probability-shaped output, on external calls, and on causal sentences tied to one rating movement.

**How a gate is judged.** Pass requires every applicable assertion. `HOLD` means unresolved. `UNKNOWN` is never a pass. Thresholds come from a measured baseline or a declared risk tolerance — never from a round number chosen to look good.

**Permanent gates, at every phase:** zero permission leakage; no probability anywhere in an answer; no causal sentence tied to a single rating movement; every citation resolvable to a source version and hash; zero external calls from the local slice; a human decision right preserved on every answer.

**Phased roadmap.** Every phase, duration and gate below is `PROPOSAL_ONLY` — my recommendation, not an agreed plan, and not a commitment.

| Phase | Exit gate (evidence, not a date) |
|---|---|
| **0 — Foundations** | A real source is ingested, hashed, permissioned and cited end to end; rights, retention and roles signed; a taxonomy workshop done so "emotion", "trope", "track" and "high point" mean the same thing to the system and to the creative team |
| **1 — Run slice** | For a named episode set: every minute is either aligned to a scene or explicitly reported as unalignable; a creative reviewer accepts the cited answers on a sampled set; the abstention rate is acceptable to them; replay is byte-identical |
| **2 — Create options** | Design partners rate the recommendations specific and useful; any audience simulation is calibrated against real focus-group findings before use; the repetition measure is accepted |
| **3 — Invest options** | A shadow-mode period beside current practice; back-tested error beats the current human estimate on the agreed set |

Each gate is an evidence checkpoint, not a date. If a gate fails, the phase does not start. That is the only way this stays credible with a client who has already been disappointed once.

## 9. What I need from you and from the client

Nothing here can start on its own. The blockers are real, not procedural:

1. **A named first user and an acceptance owner**, plus the recurring decision they will actually use this for.
2. **Data rights, consent, retention and residency, in writing**, per source class.
3. **The actual source inventory**: scripts and video with episode/scene identifiers and timecodes, and the episode-to-broadcast-date mapping.
4. **Minute-rating history beyond the launch month**, with the metric definitions and the known gaps.
5. **Raw focus-group material** and the decks it currently lands in.
6. **Show DNA documents, arc decks and the emotion taxonomy** — as documents, not as recollection.
7. **The earlier model's inputs and outputs**, especially its judgement on the show it got wrong. That is our cheapest negative test set.
8. **A hit-test set** — shows whose outcome is already known — so any predictive component has something to be measured against before a creative ever sees it.
9. **The role map**: who may see what, including finance and deal material.
10. **The on-prem hardware envelope** and who operates it.

Inputs 1–3 are hard blockers for any real-data gate. 4–8 are blockers for evaluating anything predictive. 9–10 are blockers for deployment, not for design.

## 10. Open decisions

These are not technical gaps. They are decisions that belong to you or the client, and the design cannot close them by itself.

1. First real user, acceptance owner and the recurring decision.
2. Source inventory, rights, consent, retention, residency, and who signs.
3. On-premises only, or a private cloud after approval.
4. Real volume, refresh cadence, historical depth, metric definitions.
5. Whether scene/track identifiers and alignment annotations exist, and in what quality.
6. Model and hardware choice, and who operates it.
7. Whether Create and Invest enter scope at all, and in what order.
8. Whether a predictive model is ever in scope — and if so, what it must beat.
9. **Commercial terms and price — yours.** See §11.

## 11. Pricing

> **PRICING: NOT SET — OWNED BY VINAY.**
> This document deliberately contains no price, no currency, no rate card, no cost estimate, no day count and no commercial term. Any earlier cost figure produced inside this project was withdrawn as an unsourced assumption and is not reintroduced here. Pricing is a commercial decision for yours, not mine.

## 12. What this document does not claim

- It does not claim the client requires a POC. The meeting says the proposal does not need one.
- It does not claim client acceptance, validation, sign-off or approval of any kind.
- It does not claim production readiness, a deployment date or a delivery commitment.
- It does not claim a pass rate for the eight frozen cases that were not graded.
- It does not claim real-data readiness. No real row has entered the system.
- It does not claim any accuracy figure for simulated audiences, personas or prediction. No benchmark exists in this project, so none is offered.
- It does not claim a numeric score for comparing architectures. The legacy scorecard was arithmetically inconsistent and was withdrawn; selection is by hard gates instead.
- It does not claim the model is deterministic, and it does not claim the system cannot be wrong. It claims the wrongness is visible, cited, bounded and reviewable by a human.
- It does not claim that this design removes the need for creative judgement. It is built on the opposite assumption.

---

## 13. The one-line version

The memory is the asset; models are replaceable, and I would treat them that way. Build the memory so that every claim it makes can be traced to a source version and a named human — and run it first on the shows already on air, where being wrong is survivable and being right is worth money.

---

### Where the detail lives

- `07_proposal/workpackages/technical_brief/01_TECHNICAL_PROPOSAL.md` — the full technical proposal this draft condenses, with an evidence label on every claim.
- `07_proposal/workpackages/technical_brief/02_ARCHITECTURE_APPENDIX.md` — record contracts, state machines, the retrieval ladder, evolution triggers, build/buy, rollback, and the exact implementation status of every claim above.
- `07_proposal/workpackages/technical_brief/03_EVIDENCE_REGISTER.md` — every claim, label, locator and file hash, so a reviewer can check any sentence in this document.
- `01_charter/P05_CAPABILITY_CONTRACT.md` — the capability this slice is contracted to deliver, with its non-goals and human decision rights.
- `02_evidence/P05_SOURCE_LEDGER.json` — the source ledger; every claim in the chain resolves to a registered source, version and effective date.
- `05_prototype/v2/integration/README.md` — the Scene Lab → Show Memory → loopback UI slice and how it is run.
