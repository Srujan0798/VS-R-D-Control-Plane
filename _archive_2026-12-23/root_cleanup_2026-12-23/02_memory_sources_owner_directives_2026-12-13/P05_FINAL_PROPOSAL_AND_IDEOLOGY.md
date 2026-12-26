# Media's Second Brain

Vinay,

This is the proposal, from me to you. You were on the calls. You have the interviews. You sent the company material. This is the build I would start, written so you can read it and pass it on without me rewriting it.

I have not put a price on it. I have not put a date on it. The client has not accepted it, and the client name stays out. Commercial terms stay open between us. This replaces the earlier proposal drafts. Those were ways of looking. This is the one.


---

## 1. The Problem, as the Company Actually Described It

The creative teams already have the data. What they do not have is a place where a decision, its evidence and its outcome stay attached to each other.

Three specific defects, all named in the interviews rather than invented by me:

1. **Learnings are stored per show, per deck, per person.** Show DNA, "what worked and what did not" and arc lessons sit in documents, not in a queried store, so they cannot be compared across shows. A new executive starts from zero, and when someone leaves, the learning leaves with them. (Vinay requirements call, C16 ASR 01:04–02:02; ledger P05-CLM-0004/0005/0006; interview corroboration in the verified stakeholder quote set — RAHUL, VEENA, APARNA, PRASHANT, ACQUISITION derived texts, 27 rules / 84 exact quote matches)

2. **Scene-level attribution is manual.** Minute-level ratings are published, but mapping those minutes onto scenes is done by hand and only on request, so the signal arrives after the decision window. (Prashant interview, PRASHANT derived text; Vinay requirements call C16 ASR 03:30–04:21; ledger P05-CLM-0011)

3. **Earlier predictions came from a system that could not show its work.** A prior model rated a market-wide hit as a likely failure and produced generic advice. That is the negative requirement this design is built against: **if the system cannot show evidence, it must not answer.** (Vinay, requirements call C16 ASR 03:30–04:21, ledger P05-CLM-0011; Vinay restating the prior-model failure, 11 Dec meeting C17_DERIVED_TEXT)

The operating reality that shapes all of this: **a fiction show is planned for roughly 300–350 episodes, and closing before about 200 loses the setup money** for the client and the production house (Veena interview, VEENA derived text; Vinay cloud note, OVERALL_SOLUTION L45). Learning is therefore cumulative per episode across a multi-hundred-episode run — not per season. And the second data shape is real: **FGD/CATI comments run into thousands of rows**, read through agency decks plus chatbots, and the agency deck is not trusted on its own — the raw file and the session the person attended are used alongside it (OVERALL_SOLUTION L30; Prashant interview, PRASHANT derived text; Aparna interview, APARNA derived text).

The consequence is not "we need AI". It is: the organisation cannot currently retrieve its own evidence at the moment of decision, and cannot tell a remembered fact from a confident guess.

---

## 2. The Ideology: What This System Is

**Media's Second Brain is a governed memory for creative decisions — not a chatbot, not a prediction engine, not an autonomous agent.**

The core commitments:

| Principle | What It Means |
|---|---|
| **The memory is the asset** | Models are replaceable. The governed store of entities, learnings, metrics and decisions is what appreciates. |
| **Evidence before answer** | Every response must cite into the content graph, learning ledger and metric store. No unsourced claims. |
| **Abstention is a first-class answer** | "Leave as is" and "I do not have enough to answer that" are valid, desired outcomes — not failures. |
| **Human creative authority is final** | The system proposes; humans confirm, challenge, expire or supersede. No model output reaches a user without passing deterministic checks. |
| **Deterministic where correctness matters** | Identity, hashes, schemas, timecode arithmetic, permissions, scope, expiry, conflict resolution, citation checks and replay are code, not model behaviour. |
| **Run before Create before Invest** | Start where correction is cheap, data exists, and the memory builds itself for later phases. |
| **Advice at three levels — story, track, making** | The system answers at the level the decision actually happens: story, track, or making — and it knows when to leave a show alone. (Vinay, 11 Dec meeting C17_DERIVED_TEXT L281; Rahul, RAHUL derived text: "It has to be a story level recommendation"; Vinay cloud note OVERALL_SOLUTION L47) |

This is the direct answer to the prior model's failure: that system was confident where it had no right to be. This system is built to be right about what it knows, and silent about what it does not. And it keeps the conviction rule Rahul stated: a creative spark can fail the test and still be made, because a person owns the call — including the call to ignore the evidence (RAHUL derived text; ledger P05-CLM-0011).

---

## 3. The First Slice, Precisely

Not a chatbot over PDFs. **One governed memory, with one workflow sitting on top of it.** The first slice is **Show Memory on top of Scene Lab**, for shows already on air, on fabricated data until real data is approved.

### Scene Lab (Deterministic Ingestion)
Ingests an episode with its scenes, minute ratings and annotations, and outputs an alignment record:
- Which minutes belong to which scene
- Which minutes are unassigned and why
- Which scenes could not be resolved
- A digest over the normalised inputs and output

### Show Memory (Governed Store)
Holds a living record per show — episodes, scenes, decisions and learnings — with each learning carrying:
- Scope (show, episode, scene, track)
- Support (citations into metric store and content graph)
- Counter-evidence (explicit, not hidden)
- Owner, approver, review date and revision history
- Status: proposed | human_confirmed | expired | superseded

### Ask the Brain (Scoped Retrieval + Assembly)
Takes one question, one show, one decision area, one role and one as-of date, and returns one explicit outcome with:
- Citations into all three stores
- Support and counter-evidence
- Unknowns and limits
- `leave_as_is` when the evidence does not reach the threshold

**Two states are as important as the answers: "leave as is" and "abstain".** I would rather ship a system that says "I do not have enough to answer that" than one that always has an answer. Every failure mode in this domain — the prior model reading a hit as a likely failure, advice that sounds like "increase information", a number pulled out of the air — is a system being confident where it had no right to be.

What Ask the Brain returns in this slice is advice at the three decision levels — story, track, making — with cited evidence and an explicit "leave it alone" option (Vinay, 11 Dec meeting C17_DERIVED_TEXT L281; RAHUL derived text; OVERALL_SOLUTION L47).

The first slice deliberately does **not** include the idea bank, story doctor, story room, audience simulator, movie reckoner, adaptation advisor or production sentinel. They are named in §6 as later options with their own gates, because shipping them now would mean shipping them without evidence.

---

## 4. The Workflow It Has to Fit

| Pool | What the person is doing | What the system answers | Cost of a wrong answer |
|---|---|---|---|
| **Run** | Protecting a show already on air: which scene held or lost viewers, what the audience said, is this trend a fit | Scene-level evidence, show memory, early warning, research synthesis | Survivable — the episode has aired and can be corrected next week |
| **Create** | Raising the hit rate on new content: pitches, tracks, story options, simulated audiences | Precedent, recommendations, option sets | Expensive — a wrong track costs months |
| **Invest** | Capital bets: buys, remakes, production risk | Longevity and fit estimates with intervals, production benchmarks | Highest — a single title decision is large |

**Run first.** Ease of correction, presence of data, and the fact that Run builds the memory that Create and Invest need all point the same way.

Four workflow facts this system must respect (all first-party):

- **The garden filter comes before greenlight.** "We call it garden filter, before we green light, any concept, any story, we ensure there…" — a small set of checks run on every concept before a pitch is written up (Veena interview, VEENA derived text; Vinay, 11 Dec meeting C17_DERIVED_TEXT L261). The system's first Create-phase job is to run that filter with cited evidence, not to generate pitches.
- **The weekly ratings cycle is Saturday to Friday, and show rows are not stable.** "The cycle is Saturday to Friday. So it's not like a Monday to Sunday cycle" — and specials get renamed, so a straight match on the show name fails (Prashant interview, PRASHANT derived text). Weekly aggregates must use the company's week boundary, and show identity needs aliasing/renames handled explicitly.
- **A show is planned for 300–350 episodes; closing before ~200 loses the setup money** (Veena interview, VEENA derived text; Vinay cloud note OVERALL_SOLUTION L45). Per-episode learning accumulates across the run; the system must think in episode ranges, not seasons.
- **The unstructured half is FGD/CATI at thousands of rows**, read through agency decks plus chatbots, with the agency deck not trusted on its own — the raw file and the attended session are used alongside it (OVERALL_SOLUTION L30; PRASHANT derived text; APARNA derived text). That material is unstructured and permission-bound: the system can hold its shape and pointers, but cannot ingest it as facts without explicit rights — proposal-only until then.

---

## 5. How It Is Built: Three Stores, Seven Layers

### Three Distinct Stores (Keeping Fact, Opinion and Measurement Separate)

| Store | Holds | Written by | Never contains |
|---|---|---|---|
| **Content graph** | Entities and relations — shows, episodes, scenes, characters, arcs, tropes, emotion tags, pitches — with typed edges, provenance and validity dates | Ingestion plus human review of extracted entities | Interpretations, quality ratings or predictions |
| **Learning ledger** | Scoped claims: *what worked*, *what did not* — with support, counter-evidence, owner, approver, review date, status and revision history | Agents and people may propose; **only a named human confirms** | Anything unscoped, or any claim without a resolvable source version |
| **Metric store** | Observations: minute ratings, reach, engagement, coded responses — each with market, segment, period, unit and source version | Ingestion of validated source rows only | Conclusions, causal statements, or derived scores presented as data |

The graph answers *what is connected to what*; the ledger answers *what we believe and on whose authority*; the metric store answers *what was measured*. A recommendation is assembled across all three and must cite into all three.

### Seven Layers on Top

Each layer has one job and a defined failure behaviour:

1. **Source ingestion and registry** — Immutable bytes + registry rows (hash, version, locator, permissions)
2. **Canonical relational model** — Explicit schemas, foreign keys, typed edges
3. **Deterministic compute** — Timecode arithmetic, scene joins, aggregation, scope, expiry, conflict, citation resolution
4. **Permission layer** — Row-level policy in the same transaction, not application code after the fact
5. **Retrieval** — Exact/lexical first; vector only after measured recall gap on permission-filtered chunks
6. **Answer assembly** — Cross-store query with mandatory citation verification
7. **Surface** — Local browser workbench and replay path that must render the same domain answer

---

## 6. Databases and Retrieval, Per Capability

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

---

## 7. Who Owns What: The Layer Contract

This is the table I would put in front of any technical reviewer. It is the answer to "is this just an LLM".

| Layer | Owns | Must never own | How it is controlled |
|---|---|---|---|
| **Deterministic code + relational stores** | Identity, hash, version; schema and unit validation; timecode and scene joins; metric aggregation; permissions; scope; expiry and conflict; state transitions; citation resolution; replay and audit | Creative judgement; implicit alias or overlap resolution; probabilities | Fixed config hashes; typed error states; idempotent ingestion; append-only revision history |
| **ML (only after a named benchmark)** | Candidate extraction: scene segmentation, OCR/ASR, entity-resolution candidates, semantic reranking, theme clustering | Canonical truth before human or rule review; numeric prediction without a defined target and back-test; access decisions | Labelled evaluation set, model/version/config hash, uncertainty treatment, review state, fallback path |
| **LLM (bounded, grounded)** | Query reformulation; metadata extraction candidates; summarising *retrieved* evidence; exploring options; drafting | Numbers, probabilities, causal claims; direct canonical writes; permission bypass; final creative or commercial decisions; invented citations | Post-filter evidence only; schema-constrained output; citation verification; abstention on mismatch; model/prompt hash logged; human gate |
| **Human** | Creative direction; confirming, challenging, expiring or superseding learnings; scope and review dates; rights and access; approving ambiguous mappings; the final use of any recommendation | Being replaced by an aggregate score or an agent | Named actor, role, timestamp, reason, review state |

**On "deterministic LLM".** I can make the system *around* the model deterministic — retrieval, schemas, validators, citation checks, abstention, replay, approval. I cannot make the model itself guaranteed-correct, and I will not claim it is. What I will promise is that no model output reaches a user without passing the checks in §5, and that the system has a correct answer path which does not need a model at all. That path is what the first slice ships.

---

## 8. What Exists Today, and What Does Not

I want to be exact here, because a proposal that inflates its own evidence destroys the only argument we have. Everything below is reproducible from the workspace with the commands quoted.

### Built and Measured

- **A frozen 17-case evaluation** with ground truth written before any candidate was scored, plus a regression gate over 16 sealed baseline artifacts. The freeze check passes and the sealed baseline bytes are unchanged.
- **A Show Memory module:** 33 unit tests pass. It answers with cited evidence, separates proposed from human-confirmed learnings, refuses agent self-approval, and returns `leave_as_is` when that is the right answer.
- **A local browser workbench:** 17 tests pass, including the replay contract, plus a recorded browser QA pass.
- **The integrated slice** — Scene Lab alignment feeding Show Memory's learning ledger, served over a loopback-only HTTP transport that the workbench consumes. 22 tests pass across the two owner adapters and the integration.
- **A source ledger:** 129 registered sources, 12 of 12 dispositions, 32 claims and 14 unknowns, checked by a 79-check verifier that passes (RECONCILED_79_79_PASS on settled bytes).
- **The Vinay quote record:** 19 of 19 quotes matched exactly against their named sources by a deterministic `str.find` verifier.
- **Scene Lab alignment is order-independent:** on a shuffled copy of the same fixture the output digest is byte-identical (`sha256:585ff9be...`).

### Graded

All 17 frozen cases are graded and pass, covering:
- Source fidelity
- Date/time alignment
- Out-of-order rows
- Citation and version resolution
- Scope limitation
- Expiry and review
- Permissions
- Conflicting evidence
- Refusal to read causation into a single rating movement
- No-probability rule
- Unresolved scene joins
- Proposed versus human-confirmed
- `leave_as_is`
- The UI replay contract
- The integrated scene-aligned slice

Regenerating every candidate from the modules produces byte-identical files, and re-grading produces an identical result — the replay gate passes, with zero external calls and zero external cost.

### Two Things I Am Not Glossing Over

1. **The eight Scene Lab cases** were answered by an owner adapter I published against the real Scene Lab module, because the Scene Lab workstream had not published its own adapter and its module was mid-refactor at the time. That module still has no unit test suite, which it should have. And it has one defect I recorded: an annotation row that declares no episode is counted as kept, but is neither placed into an episode nor listed as unresolved. The slice reports that row as an unresolved join rather than inventing an episode for it, which is the behaviour we want, but the module should be saying so itself.

2. The native audit of the company data is closed. What it measured is in the ledger. The coverage check passes on the settled bytes. No real company row sits in the working slice.

### Not Run at All

Any real client row. Any model call. Any deployment. Any external contact. Those three are deliberate boundaries, not gaps I am papering over.

### Fabricated Throughout

Every show, episode, scene, rating and claim in the working slice is invented. That is a deliberate boundary: no real row can leak into a system that was never approved to hold one.

---

## 9. How It Gets Judged: Frozen Evaluation, Hard Gates

Evaluation is frozen before implementation is tuned. That is the only way the numbers mean anything, and it is the direct answer to "the earlier model failed a basic test".

### Frozen Today

17 cases covering source fidelity; date/time alignment; out-of-order rows; citation and version resolution; scope limitation; expiry and review; permissions; conflicting evidence; no causal claim from a single rating movement; no model-generated probability; unresolved scene joins; proposed versus human-confirmed; `leave_as_is`; the UI replay contract; and an integrated scene-aligned slice. Every answer is graded against a fixed result schema, with a global ban on probability-shaped output, on external calls, and on causal sentences tied to one rating movement.

### How a Gate Is Judged

Pass requires every applicable assertion. `HOLD` means unresolved. `UNKNOWN` is never a pass. Thresholds come from a measured baseline or a declared risk tolerance — never from a round number chosen to look good.

### Permanent Gates, At Every Phase

- Zero permission leakage
- No probability anywhere in an answer
- No causal sentence tied to a single rating movement
- Every citation resolvable to a source version and hash
- Zero external calls from the local slice
- A human decision right preserved on every answer

### Phased Roadmap (PROPOSAL_ONLY — My Recommendation, Not an Agreed Plan)

| Phase | Exit gate (evidence, not a date) |
|---|---|
| **0 — Foundations** | A real source is ingested, hashed, permissioned and cited end to end; rights, retention and roles signed; a taxonomy workshop done so "emotion", "trope", "track" and "high point" mean the same thing to the system and to the creative team |
| **1 — Run slice** | For a named episode set: every minute is either aligned to a scene or explicitly reported as unalignable; a creative reviewer accepts the cited answers on a sampled set; the abstention rate is acceptable to them; replay is byte-identical |
| **2 — Create options** | Design partners rate the recommendations specific and useful; any audience simulation is calibrated against real focus-group findings before use; the repetition measure is accepted |
| **3 — Invest options** | A shadow-mode period beside current practice; back-tested error beats the current human estimate on the agreed set |

Each gate is an evidence checkpoint, not a date. If a gate fails, the phase does not start. That is the only way this stays credible with a client who has already been disappointed once.

---

## 10. What I Need from You and from the Client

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

---

## 11. Open Decisions

These are not technical gaps. They are decisions that belong to you or the client, and the design cannot close them by itself.

1. First real user, acceptance owner and the recurring decision.
2. Source inventory, rights, consent, retention, residency, and who signs.
3. On-premises only, or a private cloud after approval.
4. Real volume, refresh cadence, historical depth, metric definitions.
5. Whether scene/track identifiers and alignment annotations exist, and in what quality.
6. Model and hardware choice, and who operates it.
7. Whether Create and Invest enter scope at all, and in what order.
8. Whether a predictive model is ever in scope — and if so, what it must beat.
9. Commercial terms and price stay open between us.

---

## 12. Pricing

There is no price in this document. No currency, no rate, no day count. An earlier cost figure was a guess and I took it out. Price stays open between us.

---

## 13. What This Document Does Not Claim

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

## 14. The One-Line Version

**The memory is the asset; models are replaceable, and I would treat them that way. Build the memory so that every claim it makes can be traced to a source version and a named human — and run it first on the shows already on air, where being wrong is survivable and being right is worth money.**

---

## 15. Where the Detail Lives

- `07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md` — The consolidated end-to-end architecture and methodology
- `07_proposal/P05_FINAL_IMPLEMENTATION_INTEGRATION_BLUEPRINT.md` — The execution blueprint with phases, dependencies and gates
- `01_charter/P05_CAPABILITY_CONTRACT.md` — The capability this slice is contracted to deliver, with its non-goals and human decision rights
- `02_evidence/P05_SOURCE_LEDGER.json` — The source ledger; every claim in the chain resolves to a registered source, version and effective date
- `05_prototype/v2/integration/README.md` — The Scene Lab → Show Memory → loopback UI slice and how it is run
- `08_hybrid/ONLINE_OFFLINE_HANDOFF.md` — The online/offline handoff contract and merge manifest
- `03_research/W10_final_synthesis.md` — Deduplicated 32 user jobs, evidence levels, contradictions, coverage gaps and tertiary-source limitations
- `02_evidence/P05_SOURCE_CONSOLIDATION_REGISTER.json` — Internal traceability: every source classified, every contribution integrated or rejected with reasons

---

*End of Final Proposal & Ideology*