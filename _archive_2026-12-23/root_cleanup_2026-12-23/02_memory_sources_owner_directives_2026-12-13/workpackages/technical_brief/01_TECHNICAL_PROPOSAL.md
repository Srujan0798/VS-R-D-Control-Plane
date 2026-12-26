# Technical proposal — one governed memory for creative decisions

**Project codename:** Project Gut
**Prepared by:** Srujan (technical input)
**Pricing owner:** Vinay — commercial terms are not set here
**Date:** 11 December 2026
**Document status:** internal high-level technical proposal. Not a POC, not client-accepted, not priced, not sent, not a production commitment.

**How to read the labels.** Every statement carries its evidence class:

- `VINAY_VERBATIM` — said by Vinay in the Dec 11 call, with a line reference. Attribution is checked line by line, not assumed.
- `OWNER_STATEMENT` — said by me (Srujan) in the call and not contradicted; my framing, not a client instruction.
- `OBSERVED_SOURCE` — a fact about a file on disk, with its hash.
- `MEASURED_RESULT` — produced by a command I ran; the command is quoted.
- `SUPPORTED_SYNTHESIS` — a conclusion drawn across several sources.
- `PROPOSAL_ONLY` — my recommendation for scope, phase, metric or timing. Not agreed.
- `INFERENCE` — my judgement where no source settles the point.
- `UNKNOWN` — I do not know, and I say so rather than filling the gap.

`STAKEHOLDER_TESTIMONY` appears only where the underlying source records a stakeholder's own words, and HOLD/`CONFLICT` where a source contradicts itself.

---

## 1. The problem, stated as an engineering problem

The creative teams already have the data. What they do not have is a place where a decision, its evidence and its outcome stay attached to each other.

Three specific defects, all named in the interviews rather than invented here (`SOL:18-37`):

1. **Learnings are stored per show, per deck, per person.** Show DNA, "worked / did not work" and arc lessons are not in a queried store, so they cannot be compared across shows. `SUPPORTED_SYNTHESIS` from five of six interviews (`SOL:7`, `SOL:26-28`).
2. **Scene-level attribution is manual.** BARC publishes minute-level ratings; mapping those minutes onto scenes is done by hand and only on request, so the signal arrives after the decision window. `VINAY_VERBATIM`: "they do scene by scene analysis also… but all sets into this PPTs, no structured database" (`DEC11:120-123`).
3. **Predictions came from a system that could not show its work.** An earlier vendor's model rated a market-wide hit as a likely failure and produced generic advice. `VINAY_VERBATIM` (`DEC11:182-189`). That is the negative requirement this design is built against: if the system cannot show evidence, it must not answer.

The consequence is not "we need AI". The consequence is: **the organisation cannot currently retrieve its own evidence at the moment of decision, and cannot tell a remembered fact from a confident guess.**

## 2. The workflow the system has to fit

The creative process is not one job. It is three value pools with different data and different cost of error (`SOL:38-52`). The system must serve them from one memory, not three products.

| Pool | What the person is doing | What the system answers | Data reality today | Cost of a wrong answer |
|---|---|---|---|---|
| **Run** | Protecting a show already on air. Weekly: which scene held or lost viewers, what the audience said, is this trend a fit. | Scene-level evidence, show memory, early warning, research synthesis | Ratings and decks exist; scene mapping is manual | Survivable — the episode has aired and can be corrected next week |
| **Create** | Raising the hit rate on new content. Pitches, tracks, story options, simulated audiences. | Precedent, story/track/making recommendations, option sets | Fragmented in decks and people | Expensive — a wrong track costs months |
| **Invest** | Capital bets: movie buys, remakes, production risk. | Longevity and fit estimates with intervals, production benchmarks | Thinnest, most restricted, needs years of history | Highest — a single title decision is large |

`INFERENCE`: **Run first.** Ease of correction, presence of data, and the fact that Run builds the memory that Create and Invest need all point the same way. This ordering also matches the source proposal's own prioritisation (`SOL:52`), which I am treating as a proposal, not a client instruction.

## 3. The design position: one governed memory, three lenses

**One memory.** A single governed layer holds sources, shows, episodes, scenes, ratings, learnings and decisions. The three pools are *lenses over that memory*, not separate systems. Otherwise the client ends up with three tools that disagree, which is worse than the manual process.

**Governed** means four properties, and each is enforced by a component rather than by policy text:

1. **Every source is immutable and identified.** Content hash, version, effective date and a reproducible locator. A correction is a new version; history is never overwritten.
2. **Every join is deterministic.** Episode, scene, timecode and minute boundaries are computed by code with declared rules; unresolvable rows go into explicit unresolved buckets.
3. **Every learning is scoped and reviewed.** A claim carries show/genre/market/period scope, an owner, a review date and a status. Agents may propose; only a named human confirms.
4. **Every answer is cited or it abstains.** Support, counter-evidence, unknowns and limits are part of the answer object, not an afterthought.

`SUPPORTED_SYNTHESIS` from `B1-ADR §8` and `003A.instructions[5]`, and consistent with the six design principles in the source proposal (`SOL:56-63`), which I treat as proposal-level input.

**Inside the memory there are three distinct stores, and keeping them distinct is what stops the system from confusing a fact with an opinion.**

| Store | Holds | Written by | Never contains |
|---|---|---|---|
| **Content graph** | Entities and relations: shows, episodes, scenes, characters, arcs, tropes, emotion tags, pitches, people. Typed edges with provenance and validity dates, so "this character led this arc in this season" is a claim about documents rather than a remembered fact | Ingestion plus a human review of extracted entities | Interpretations, ratings of quality, or predictions |
| **Learning ledger** | Scoped claims: *what worked*, *what did not*, with support, counter-evidence, owner, approver, review date, status and revision history | Agents and people may propose; only a named human confirms | Anything unscoped, and any claim without a resolvable source version |
| **Metric store** | Observations: minute ratings, reach, engagement, FGD counts and coded responses, each with market, segment, period, unit and source version | Ingestion of validated source rows only | Conclusions, causal statements, or derived scores presented as data |

The graph answers *what is connected to what*; the ledger answers *what we believe and on whose authority*; the metric store answers *what was measured*. A recommendation is assembled across all three and must cite into all three. `INFERENCE` on the split; the field set for each store is `OBSERVED_SOURCE` from `B1-REQ §4`.

## 4. What slice 1 is, precisely

Slice 1 is **Show Memory on top of Scene Lab**, for running shows, on fabricated data until real data is approved.

**Scene Lab.** Ingests an episode with scenes (start/end timecode), minute rating rows and annotations. Outputs an alignment record: which minutes belong to which scene, which minutes are unassigned and why, which scenes could not be resolved, and a digest over normalized inputs plus output. Rules that matter:

- half-open scene intervals; a minute belongs to a scene by its **start** offset only;
- an open-ended scene never absorbs following minutes;
- shuffled input rows produce the same output bytes;
- missing scene or episode identifiers become unresolved sentinels, never invented identities;
- overlapping scenes are reported, not silently partitioned.

`MEASURED_RESULT`: on the fabricated fixture, a shuffled copy of the same content produces the identical digest `sha256:1af31a676de0d7e2125efbeb1cf4eeb7dd60277d4e70d3be28f177689f81baf8`. On the deliberately defective fixture the aligner aligns 2 of 8 scenes and abstains on 6 with named defect codes — abstention is the designed behaviour, not a failure.

**Show Memory.** A living record per show: episodes, scenes, decisions, and learnings grouped by status (`proposed`, `human_confirmed`, `challenged`, `rejected`, `expired`, `superseded`). Each learning carries scope, support, counter-evidence, owner, approver, review date and revision history.

**Ask the Brain (scoped).** One question, one show, one decision area, one role, one `as_of` date. The answer is one explicit outcome — `evidence_worked`, `evidence_not_worked`, `evidence_mixed`, `leave_as_is`, `pending_review`, `abstain_review_due`, `abstain_conflicting_evidence`, `abstain_no_evidence`, or `permission_denied` — plus citations, support, counter-evidence, unknowns, limits and an explicit human-decision flag.

`MEASURED_RESULT`: the current module returns `evidence_worked` for a story-area query on the fabricated show, citing `SRC-AUD-HL@v1` with span `minute 00:00:30-00:01:10`, marking the claim `human_confirmed`, flagging confidence as `evidence_coverage / partial` with basis "one fabricated observation", and setting `human_decision_required: true`. It emits no score and no probability.

**The learning ledger.** The part that makes this institutional rather than personal: a claim is proposed by an agent or a person, and can only become `human_confirmed` through an authorised human action with a review date. Feedback ("leave as is", "revisit this") is recorded as pending and never mutates retrieval, confidence or the claim.

**What slice 1 deliberately does not include:** the idea bank, story doctor, story room, audience simulator, movie reckoner, adaptation advisor and production sentinel. They are named in §5 as later options with their own gates, because shipping them now would mean shipping them without evidence.

## 5. Create and Invest, as gated options rather than promises

Both are `PROPOSAL_ONLY` in scope and sequence. Nothing here is costed, scheduled or committed.

| Option | What it would do | Entry condition before it is built |
|---|---|---|
| **Idea bank** | Capture pitches, narrations and story discussions with recorded consent; make them searchable with citations | Consent and retention rules agreed; corpus rights clear |
| **Story doctor** | Recommend at story / track / making level, each citing an internal precedent; "leave as is" is a valid output | A precedent base that the creative team accepts as complete enough to cite |
| **Story room** | Draw 4–5 situation options from the archive and flag repetition against show DNA | A repetition measure the team trusts; DNA documents parsed |
| **Audience simulator** | Synthetic FGD panels built from past FGDs | **Calibrated against real FGD findings before any use**, and any accuracy claim measured on a held-out set. No accuracy figure exists today, so none is offered |
| **Show Pulse** | Weekly health check against the show's own baseline, with likely causes and past fixes | A baseline per show and a back-test showing earlier warning than today's manual flag |
| **Movie reckoner / adaptation advisor / production sentinel** | Longevity and regional-fit estimates, production risk benchmarks | Years of airing history, restricted finance data, and a shadow-mode period beside current practice |

The one rule that applies to all of them: **no component enters the product because it is impressive.** It enters because a frozen test set shows it closes a named requirement that the simpler path cannot.

## 6. How it is built

Seven layers. Each layer has one job and a defined failure behaviour.

1. **Ingestion and source registry.** Hash, version, effective date, locator, rights reference, classification. Rejects malformed sources into a defect record rather than partially registering them.
2. **Canonical relational model.** Shows, episodes, scenes, timecodes, minute ratings, entities and aliases, learning claims, decisions, feedback, rights assertions, permissions.
3. **Deterministic compute layer.** Timecode arithmetic, scene joins, metric aggregation, scope filters, expiry and conflict detection, citation resolution, replay digests.
4. **Permission layer.** Role resolution before retrieval. Denied is distinct from absent; restricted existence, counts, titles, hashes and locators are not disclosed to an unauthorised caller.
5. **Retrieval layer.** Exact and lexical retrieval over permission-filtered candidates, with scope and time filters applied before ranking.
6. **Answer assembly.** Typed outcome, citations resolved against the registry, support and counter-evidence, unknowns, missing joins, abstention reason, provenance block.
7. **Surface.** A local browser workbench and a CLI/replay path that must render the same domain answer. Optional bounded wording helper sits behind the assembler and cannot write canonical records.

The architecture decision behind this shape, including the two richer alternatives that were rejected for slice 1, is recorded in `B1-ADR` with the comparison labelled by decision effect rather than a numeric score. `OBSERVED_SOURCE`.

## 7. Who owns what

This is the table I would put in front of any technical reviewer. It is the answer to "is this just an LLM".

| Layer | Owns | Must never own | How it is controlled |
|---|---|---|---|
| **Deterministic code + relational stores** | Identity, hash, version; schema and unit validation; timecode and scene joins; metric aggregation; permissions; scope; expiry and conflict; state transitions; citation resolution; replay and audit | Creative judgement; implicit alias or overlap resolution; probabilities | Fixed config hashes; typed error states; idempotent ingestion; append-only revision history |
| **ML (only after a named benchmark)** | Candidate extraction: scene segmentation, OCR/ASR, entity-resolution candidates, semantic reranking, theme clustering | Canonical truth before human or rule review; numeric prediction without a defined target and back-test; access decisions | Labelled evaluation set, model/version/config hash, uncertainty treatment, review state, fallback path |
| **LLM (bounded, grounded)** | Query reformulation; metadata extraction candidates; summarising *retrieved* evidence; exploring options; drafting | Numbers, probabilities, causal claims; direct canonical writes; permission bypass; final creative or commercial decisions; invented citations | Post-filter evidence only; schema-constrained output; citation verification; abstention on mismatch; model/prompt hash logged; human gate |
| **Human** | Creative direction; confirming, challenging, expiring or superseding learnings; scope and review dates; rights and access; ambiguous mapping approval; final use of any recommendation | Being replaced by an aggregate score or an agent | Named actor, role, timestamp, reason, review state |

**On "deterministic LLM".** I can make the system around the model deterministic — retrieval, schemas, validators, citation checks, abstention, replay, approval. I cannot make the model itself deterministic in the sense of guaranteed-correct. Anyone who promises that is selling something. What I will promise is that no model output reaches a user without passing the checks in §6, and that the system has a correct answer path which does not require a model at all. That path is what slice 1 ships.

## 8. Databases and retrieval, per capability

No vendor, engine or model is selected here. Selection is a Phase 0 decision against measured requirements, because picking a database before knowing the query shapes is how these projects acquire three stores and no truth.

| Capability | Store / technique | Why this and not more | Gate before adding complexity |
|---|---|---|---|
| Source identity, versions, locators | Object store for immutable bytes + registry rows in the relational store | Sources must never be mutated in place; hashes must be checkable years later | None — required from day one |
| Shows, episodes, scenes, ratings, claims, decisions | Relational (SQL) with explicit schemas and foreign keys | These are joins and constraints, not text similarity. SQL is the only place numeric truth should live | None |
| Permission and scope filtering | Row-level policy in the same relational store | Filtering must happen before retrieval, in the same transaction, not in application code after the fact | None |
| Audit, revisions, decision history | Append-only table / log | History is the product. Overwrites destroy the only defensible record | None |
| "What did we learn about X in this show" | Exact/lexical full-text search with permission and scope filters | The questions are mostly term-anchored (show, character, trope, option). Lexical retrieval is explainable, cheap and permission-safe | Vector only after a paraphrased query set shows a measured recall gap |
| Paraphrase-heavy semantic questions | Vector/semantic retrieval over permission-filtered chunks | Genuinely useful for "something like this" questions, but it adds an index that must share the permission and citation contract | Frozen paraphrase set + measured recall improvement + no permission leakage |
| Multi-hop relationships (character → scene → arc → outcome) | Relational joins first; graph projection only on evidence | Relationship traversal can be done with joins and typed edges for a long time | Frozen multi-hop set where joins fail the acceptance criterion |
| Metric history at scale | SQL over validated tables; lakehouse only on volume evidence | A metric warehouse before metric definitions are agreed is premature | Approved volume, history depth, reconciliation need |
| OCR / ASR / scene segmentation | Deterministic parsing first; partner model only on measured need | Hinglish transcription and scene detection are real problems, but they are measured problems, and no download/training is authorised now | Measured error rate on permitted data, private deployment available |

`SUPPORTED_SYNTHESIS`. The evolution triggers, including the kill conditions, are written out in `02_ARCHITECTURE_APPENDIX.md` §7.

## 9. Evaluation and phase gates

Evaluation is frozen before implementation is tuned. That is the only way the numbers mean anything, and it is also the direct answer to "the earlier model failed a basic test".

**What is frozen today.** 17 cases, with ground truth written before any candidate was scored, covering: source fidelity; date/time alignment; out-of-order rows; citation and version resolution; scope limitation; expiry and review; permissions; conflicting evidence; no causal claim from a single rating movement; no LLM-generated probability; unresolved scene joins; proposed versus human-confirmed; `leave_as_is`; UI/replay contract; and an integrated scene-aligned slice. Plus a baseline-regression gate over the 16 sealed v1 artifacts.

`OBSERVED_SOURCE`: `06_eval/v2/frozen_eval_v2.json` sha256 `e72345bd…77e036`, freeze check PASS. **These cases have not been graded yet** — no candidate outputs exist. I will not report a v2 pass rate until they are.

**How a gate is judged.** Pass requires every applicable assertion. `HOLD` means unresolved. `UNKNOWN` is never a pass. Thresholds come from a measured baseline or a declared risk tolerance — never from a round number chosen to look good.

| Phase | Exit gate (evidence, not a date) | Label |
|---|---|---|
| **0 — Foundations** | A real source is ingested, hashed, permissioned and cited end to end; rights, retention and roles signed; taxonomy workshop done | `PROPOSAL_ONLY` |
| **1 — Run slice** | For a named episode set: every minute aligned to a scene or explicitly reported as unalignable; a creative reviewer accepts cited answers on a sampled set; abstention rate acceptable to them; replay byte-identical | `PROPOSAL_ONLY` |
| **2 — Create options** | Design partners rate recommendations specific and useful; audience simulation calibrated against real FGD findings; repetition measure accepted | `PROPOSAL_ONLY` |
| **3 — Invest options** | Shadow-mode period beside current practice; back-tested error beats the current human estimate on the agreed set | `PROPOSAL_ONLY` |

**Additional permanent gates**, which apply at every phase: zero permission leakage; no LLM-authored probability anywhere in an answer; no causal sentence tied to a single rating movement; every citation resolvable to a source version and hash; zero external calls from the local slice.

## 10. On-prem and privacy

The stated intent is on-premises, and the client does not want its data shared with any third party. The on-prem framing is mine; the no-third-party constraint is Vinay's, relaying the client (`DEC11:198-201`, `SUPPORTED_SYNTHESIS`). I have designed to that envelope rather than around it.

- **Target envelope:** on-premises deployment, need-to-know roles, no third-party processing of client rows.
- **What that means concretely:** the slice runs locally with no external calls; the browser binds to loopback only; no CDN, telemetry, analytics or external API; audit records hold identifiers, hashes, roles and outcomes rather than source text; restricted finance and deal material sits behind its own role.
- **What is blocked:** any runtime over real minute, respondent, script or finance rows, until data-flow, rights, retention and residency are approved in writing. That gate is not mine to open.
- **What is *not* decided:** private cloud, online fallback, a named model, a named GPU, or a specific encryption product. The meeting did not select these and neither do I. Where the call discusses specific runtimes, those remain candidates, not requirements.

`SUPPORTED_SYNTHESIS` across `003A.instructions[6]`, `B1-REQ §7.3` and `SOL:63`. Earlier cost workpackage figures were withdrawn as unsourced; no cost model is reintroduced here.

## 11. Required inputs

Without these, Phase 1 cannot start. They are listed as inputs, not as requests I am making on the client's behalf.

1. **A named first user and an acceptance owner**, plus the recurring decision they will actually use this for.
2. **Rights, consent, retention and residency in writing**, per source class.
3. **Scripts and video with episode/scene identifiers and timecodes**, plus the episode-to-broadcast-date mapping.
4. **Minute-rating history** beyond the launch month, with the metric definitions and the known gaps.
5. **Raw FGD / CATI material** and the decks it currently lands in.
6. **Show DNA documents, arc decks, emotion taxonomy** (the said-to-be ~23 emotions), and the "garden filter" criteria — as documents, not as recollection.
7. **The earlier model's inputs and outputs**, especially its judgement on the show it got wrong.
8. **A hit-test set** of shows with known outcomes.
9. **Role map**: who may see what, including finance and deal material.
10. **The on-prem hardware envelope** and who operates it.

Inputs 1–3 are hard blockers for any real-data gate. 4–8 are blockers for evaluating anything predictive. 9–10 are blockers for deployment, not for design.

## 12. Risks, and what actually reduces them

| Risk | Why it is real here | Mitigation that is in the design, not in a slide |
|---|---|---|
| **Creatives ignore it** | The craft is judgement; a tool that second-guesses is dead on arrival | Advise-and-cite; `leave_as_is` as a first-class outcome; abstention instead of a guess; delivered into existing rituals |
| **Output reads generic** | The exact failure of the earlier system | Internal precedent outranks open web; an answer without an internal citation is not offered as a recommendation |
| **False precision** | LLM percentages are the easiest thing to fake | No number without a back-tested model, a named target and intervals; the answer contract has no probability field to fill |
| **Misattribution** | Ratings move with cricket, IPL, competition, seasonality | Report patterns across episodes; single-spike causal claims are a frozen test failure |
| **Data quality** | Hinglish transcription, changing show names, missing boundaries | Entity resolution as an explicit reviewed step; unresolved buckets instead of imputation; human review of transcription samples |
| **Confidentiality** | Finance, NDA pitches, recorded story discussions | On-prem envelope; role-scoped retrieval; audit without source text; offline mode for deal material |
| **Homogenisation** | "More of the same" is a genuine editorial fear | Repetition flagged against the archive; proven patterns kept separate from untested white space |
| **Scope sprawl** | Five teams, twelve jobs, one memory | One memory, strict phase gates, no component without a named requirement |
| **Over-claiming our own evidence** | The failure mode of this project's own documentation | Every claim labelled; unexecuted work marked NOT RUN; no pass rate reported for an ungraded eval |

## 13. Open decisions

These are not technical gaps. They are decisions that belong to the owner or the client, and the design cannot close them by itself.

1. First real user, acceptance owner and the recurring decision.
2. Source inventory, rights, consent, retention, residency, and who signs.
3. On-prem only, or a private cloud after approval.
4. Real volume, refresh cadence, historical depth, metric definitions.
5. Whether scene/track identifiers and alignment annotations exist and in what quality.
6. Model and hardware choice, and who operates it.
7. Whether Create and Invest enter scope at all, and in what order.
8. Whether a predictive model is ever in scope — and if so, what it must beat.
9. **Commercial terms and price — Vinay.**

## 14. Pricing

> **PRICING: NOT SET — OWNED BY VINAY.**
> This document intentionally contains no price, no currency, no rate card, no cost estimate, no day count and no commercial term. Any earlier cost figure produced inside this project was withdrawn as an unsourced assumption and is not reintroduced. Pricing is a commercial decision for Vinay and is outside my remit as technical input.

## 15. What this document does not claim

- It does not claim the client requires a POC. The meeting says the proposal does not need one (`DEC11:37`).
- It does not claim client acceptance, validation, sign-off or approval of any kind.
- It does not claim production readiness, a deployment date or a delivery commitment.
- It does not claim a measured v2 pass rate. The v2 evaluation is frozen and **ungraded**.
- It does not claim real-data readiness. No real row has entered the system.
- It does not claim any accuracy figure for simulated audiences, personas or prediction. No benchmark exists.
- It does not claim a numeric score for comparing architectures. The legacy scorecard was arithmetically inconsistent and was withdrawn; selection is by hard gates.
- It does not claim that this design removes the need for creative judgement. It is built on the opposite assumption.

---

### Where the detail lives

- `00_OWNER_NARRATIVE.md` — the same story without tables.
- `02_ARCHITECTURE_APPENDIX.md` — record contracts, state machines, retrieval ladder, evolution triggers, build/buy, rollback, and the exact implementation status of every claim above.
- `03_EVIDENCE_REGISTER.md` — every claim, label, locator and file hash, so a reviewer can check any sentence in this document.
