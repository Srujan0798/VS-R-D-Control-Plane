# Paseo transcript — VS-L2-ORCHESTRATOR

- agent_id: `2a3aa31c-bfa3-4bac-8c7e-f7277890d696`
- subagent_id: `ses_d9511f878ffeIKD364HO2HWES1`
- epoch: `19cd3133-c413-4427-93a9-fa7c3f6e5d72`  scope_id: `476`
- provider: `hermes`  model: `nous:upstage/solar-mini-4-5:free`
- cwd: `/Users/srujansai/Desktop/VS R&D CP`
- created: `2026-12-04T14:20:30.045Z`  archived: `None`
- exported_at: `2026-12-27T09:06:55.965021+00:00`
- note: tool-call payloads are summarised (file reads and command output are reproducible from disk); messages, reasoning and agent prompts are verbatim.


### USER  2026-12-12T15:45:14.153Z
You are a subagent spawned by another session.
You are a senior engineer at an outside firm. You have NEVER seen this project, this client, or this workspace. You have zero context beyond the files I give you.

Read these five files completely, cold, in this order. Do not look at any other file in the repository. Do not explore. Read only these:

1. /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_VINAY/01_Proposal_and_Ideology.md
2. /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_VINAY/02_Architecture_and_Methodology.md
3. /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_VINAY/03_Implementation_Blueprint.md
4. /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/01_Technical_Proposal.md
5. /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/02_Architecture_Appendix.md

The first three are going to a business principal who is NOT an engineer. The last two are going to a team of senior engineers who have never heard of this project.

Your job is to be brutally honest. Answer these, with exact quotes and line references:

A. List EVERY term, acronym, identifier, phrase or reference you did not understand on first reading. For each, quote it, give the file and line, and say what you think it means — or say "I cannot tell."

B. List every place where the document assumes you know something it never told you. Quote it.

C. List every section, sentence or paragraph that you think is unnecessary — internal working notes, process narration, things a reader outside the team does not need, or padding. Quote it and say why.

D. Is there anything that reads as an admission of internal failure, a confession, an apology, or an explanation of the team's own process? Quote it.

E. For the three business documents: would a non-engineer business principal understand what is being proposed, what it costs them, and what they must decide? Where does it lose them?

F. For the two technical documents: is the architecture actually specified well enough that you could build it, or is it hand-waving? Name the specific gaps.

G. Overall verdict: are these sendable to an outside party as-is, or not? If not, list exactly what must be fixed before sending.

Do not be kind. Do not soften. If something is fine, say so briefly and move on — I need the problems, not reassurance. Report findings only; do not edit any file.

### ASSISTANT  2026-12-12T15:45:18.936Z
I'll read all five files cold, in order, and report findings only.

### TOOL read [completed]  2026-12-12T15:45:14.169Z
{"filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_VINAY/01_Proposal_and_Ideology.md"}

```json
{"type": "read", "filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_VINAY/01_Proposal_and_Ideology.md", "content": "Read file /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_VINAY/01_Proposal_and_Ideology.md, lines 1-297\n1: # Media's Second Brain — Proposal & Ideology\n2: \n3: **Version:** 1.0  \n4: **Date:** 2026-12-12\n5: \n6: ---\n7: \n8: ## 1. The Problem\n …[truncated]
```

### TOOL read [completed]  2026-12-12T15:45:14.169Z
{"filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_VINAY/02_Architecture_and_Methodology.md"}

```json
{"type": "read", "filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_VINAY/02_Architecture_and_Methodology.md", "content": "Read file /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_VINAY/02_Architecture_and_Methodology.md, lines 1-282\n1: # Media's Second Brain — Architecture & Methodology\n2: \n3: **Version:** 1.0  \n4: **Date:** 2026-12-12\n5: \n6: ---\n7: \n8 …[truncated]
```

### TOOL read [completed]  2026-12-12T15:45:19.512Z
{"filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_VINAY/03_Implementation_Blueprint.md"}

```json
{"type": "read", "filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_VINAY/03_Implementation_Blueprint.md", "content": "Read file /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_VINAY/03_Implementation_Blueprint.md, lines 1-272\n1: # Media's Second Brain — Implementation & Integration Blueprint\n2: \n3: **Version:** 1.0  \n4: **Date:** 2026-12-12\n5: \n6: ---\n7: …[truncated]
```

### TOOL read [completed]  2026-12-12T15:45:19.512Z
{"filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/01_Technical_Proposal.md"}

```json
{"type": "read", "filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/01_Technical_Proposal.md", "content": "Read file /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/01_Technical_Proposal.md, lines 1-264\n1: # Technical proposal — one governed memory for creative decisions\n2: \n3: **Prepared by:** Srujan\n4: **Date:** 12 December 20 …[truncated]
```

### TOOL read [completed]  2026-12-12T15:45:36.059Z
{"filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/02_Architecture_Appendix.md"}

```json
{"type": "read", "filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/02_Architecture_Appendix.md", "content": "Read file /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/02_Architecture_Appendix.md, lines 1-374\n1: # Architecture appendix\n2: \n3: **Companion to:** the technical proposal\n4: **Date:** 12 December 2026\n5: **Status:**  …[truncated]
```

### REASONING  2026-12-12T15:50:46.635Z
Let me now write the brutally honest report. Let me re-verify specific line numbers for quotes I want to use.

Let me collect the key findings systematically.

**A. Terms/acronyms/identifiers/phrases not understood on first reading**

From doc 1 (FOR_VINAY/01):
- L14 "Show DNA" — never defined. Business doc to a non-engineer. I can guess: a document describing a show's characteristics, but it is never defined. Used again at L238 "Show DNA documents, arc decks" and doc 3 L251.
- L22 "FGD/CATI" — never expanded. Focus Group Discussion / Computer-Assisted Telephone Interviewing presumably. A business principal in media may know FGD; CATI is less certain. But not expanded anywhere.
- L23 "Weekly ratings cycle is Saturday to Friday" — fine, self-explaining.
- L40 "Run before Create before Invest" — the three pools are defined in section 4 but AFTER this line (section 2 refers to them before defining). Ordering issue — B.
- L41 "Advice at three levels — story, track, making" — "track" is never defined. This is the single biggest undefined term. It appears throughout: L62 "Scope (show, episode, scene, track)", L113 "tropes, emotion tags, pitches", L158, L220 taxonomy workshop. "Track" is clearly a domain term of art at this client — possibly "story track" (a narrative strand). Never defined once.
- L43 "conviction rule" — "It keeps the conviction rule" — this is an internal artifact name, sounds like it refers to a rule from an earlier internal document. Never defined.
- L43 "a creative spark can fail the test and still be made" — OK-ish, but "the test" undefined (presumably the garden filter / evidence threshold).
- L49 "Show Memory on top of Scene Lab" — both are product names invented here; Scene Lab defined in 3.1, Show Memory in 3.2. Acceptable.
- L66 status enum `proposed | human_confirmed | expired | superseded` — fine, self-documenting.
- L74 `leave_as_is` — defined inline. OK.
- L80 "idea bank, story doctor, story room, audience simulator, movie reckoner, adaptation advisor, or production sentinel" — seven named components introduced with zero description in a business document. Says "They are named in Section 6 as later options" — WRONG. Section 6 is "Databases and Retrieval, Per Capability". They are NOT in section 6 of this document. This is a broken cross-reference. (In the technical doc, section 5 does list them.) This is a real defect.
- L96 "Garden filter before greenlight" — "garden filter" never defined. Bizarre phrase. Presumably a pre-greenlight checklist. It's explained by the sentence that follows, sort of ("A small set of checks runs on every concept before a pitch is written up"), but the term itself is unexplained and reappears at doc 3 L173 as "Garden filter gate" with no explanation.
- L99 "Katha canvas and character canvas" — "Katha" is entirely unexplained. Sanskrit for "story" presumably. A business principal may or may not know. Never defined. This is the single most opaque term in the business doc.
- L100 "Bible lock" — explained in the same sentence ("Bible lock is that sign-off plus one pilot episode") but the term is jargon; in TV, "bible" is a known term, "bible lock" is not standard.
- L102 "Synopsis written to ~100 episodes, then ~200, then ~300. Writer briefed once that stretch is graded." — "graded" here is ambiguous; unclear what is graded. Also "Closure is the call after that window" — grammar/number error: "they talk to regular viewers, correct the show, give it ~two weeks. Closure is the call..." The subject is unclear.
- L103 "the system can hold its shape and pointers" — vague/meaningless.
- L113 "emotion tags" / L220 "emotion taxonomy" — never defined; presumably a controlled vocabulary of emotions. A business principal would ask "whose taxonomy?"
- L114 "any claim without a resolvable source version" — clear enough.
- L115 "coded responses" — undefined. Coded by whom, to what?
- L123 "Immutable bytes" — engineering jargon in a business doc.
- L127 "vector only after measured recall gap on permission-filtered chunks" — this is engineering jargon in a business doc. "Vector", "recall", "permission-filtered chunks" — a non-engineer will not follow.
- L135 "picking a database before knowing the query shapes is how these projects acquire three stores and no truth" — aphorism; "three stores and no truth" is an internal rhetorical flourish.
- L146 "Hinglish transcription" — "Hinglish" undefined (Hindi-English mix). A non-engineer Indian media principal likely knows it. Borderline.
- L146 "no download or training is authorised now" — authorised by whom? Unclear referent.
- L157 "Candidate extraction: scene segmentation, OCR/ASR, entity-resolution candidates, semantic reranking, theme clustering" — dense ML jargon in business doc; OCR/ASR acronyms never expanded (Optical Character Recognition / Automatic Speech Recognition).
- L158 "creative temperature control" / `creative_level` — LLM jargon. "model temperature" is never explained.
- L161 "On 'deterministic LLM'" — this is an internal debate being continued in the document. A business principal has no idea what "deterministic LLM" means or why it is in quotes.
- L174-183 "Built and Measured"/"Graded" — "Graded" as a heading is odd; means "the checks were graded against". L181 is a 120-word run-on sentence listing 13 checks. Unreadable.
- L187 "an annotation that names no episode is counted as kept, and is neither placed in an episode nor listed as unresolved" — I understood it, but it is engineering defect narration in a business document.
- L191 "no real row can leak into a system that was never approved to hold one" — fine.
- L201 "global ban on probability-shaped output" — "probability-shaped" is unusual phrasing; I can infer.
- L205 "Pass requires every applicable assertion. `HOLD` means unresolved. `UNKNOWN` is never a pass." — HOLD and UNKNOWN are never introduced. Where do they come from? Presumably the internal grading vocabulary.
- L220 "a taxonomy workshop done so 'emotion,' 'trope,' 'track,' and 'high point' mean the same thing" — "high point" is a new term introduced here for the first time, never defined. "trope" too (never defined).
- L225 "That is the only way this stays credible with a client who has already been disappointed once." — this is an admission; see D. Also "client" — the document is addressed to Vinay, who appears to be the intermediary/client-side principal. Is Vinay the client? Ambiguous throughout. Doc 4 L189 says "the no-third-party constraint comes from the client by way of Vinay" — so Vinay is NOT the client. But doc 1 is addressed FOR_VINAY and calls the recipient "a client who has already been disappointed once" — that is ambiguous and potentially insulting.
- L239 "The earlier model's inputs and outputs, especially its judgement on the show it got wrong. That is the cheapest negative test set." — "cheapest" is an odd word to use to a client about their own failure.
- L266 Pricing section — see E.
- L272 "The meeting says the proposal does not need one" — "The meeting" is a definite reference to an event the reader is assumed to know. See B.
- L277 "aggregate parity with real FGD findings; subgroup coverage checks" — "aggregate parity" and "subgroup coverage" are technical evaluation terms.
- L278 "The legacy scorecard was arithmetically inconsistent and was withdrawn" — admission of internal failure, and also unexplained ("legacy scorecard" of what?).
- L286 "I would treat them that way" — first person "I" in a document with no author attribution (the business docs have no "Prepared by" line at all, whereas the tech doc says "Prepared by: Srujan").

Doc 2 (FOR_VINAY/02 — Architecture & Methodology, going to a non-engineer):
This entire document is engineering content addressed to a business principal. That is the top-level problem.
- L12 "three operational pools (Run → Create → Invest) in sequence" — the arrows imply Run feeds Create; OK.
- L16-60 ASCII box diagram — a non-engineer will not read this.
- L57 "Loopback HTTP transport" — jargon.
- L58 "Byte-identical replay gate" — jargon.
- L73-98 raw SQL DDL in a business document. `CREATE TABLE entity (id UUID PRIMARY KEY, ...)`, `JSONB`, `TIMESTAMP DEFAULT NOW()`, `NUMERIC`, `REFERENCES source_registry(id)`. This is the most jarring thing in the pack: a business principal receives `CREATE TABLE` statements.
- L75 comment "show, episode, scene, character, arc, trope, emotion_tag, pitch" — `emotion_tag` snake_case in a business doc.
- L92 "weight NUMERIC, -- for ranked traversal" — undefined purpose.
- L93 "provenance TEXT, -- extraction method, model version if ML" — "if ML" is a dangling conditional.
- L103 "Alias resolution via canonical_name; show identity survives renames through ShowAlias table" — `ShowAlias` table is referenced but not defined in the schema. Also "ShowAlias" vs L185 "alias table" — inconsistent naming.
- L119 `support_citations JSONB NOT NULL -- array of {source_id, version, span_locator}` — `span_locator` is introduced here and never defined in doc 2 (it is in doc 5's identifier table as `SPAN-<STABLE_ID>`).
- L123 comment "proposed | human_confirmed | expired | superseded" — note this contradicts doc 4 L82 which lists SIX statuses: "proposed, human-confirmed, challenged, rejected, expired, superseded" and doc 5 L274-281 state machine which has CHALLENGED and REJECTED. So doc 2's schema is stale relative to docs 4/5. That's a real contradiction.
- L133 "Counter-evidence is mandatory field (empty array permitted, NULL not permitted)" — grammar error ("is mandatory field"), and contradicts doc 5 L148 `"counterevidence": []` naming (supporting_evidence/counterevidence vs counter_evidence_citations). Inconsistent field naming across the two docs.
- L145 "tvr" — never expanded. TV Rating presumably. Lowercase enum in a business doc.
- L154 "TVR%, millions, ordinal_level, sentiment_score" — mixed units in one enum; `ordinal_level` and `sentiment_score` undefined. Note doc 5 L173 uses `"unit": "TVR"` while doc 2 L154 says `TVR%` — inconsistent unit token.
- L157 "ingestion_batch_id" — never defined anywhere.
- L164 "no unitless numbers" — fine.
- L176-187 the deterministic compute table — dense.
- L177 "`unresolved_scene_ids`" — identifier; fine as an output field name but unexplained.
- L178 "`pending_alias_resolution`" — same.
- L179 "`expired_learning_ids`" — same.
- L180 "`conflicting_evidence: true`" — same.
- L181 "`citation_gap`" — same.
- L186 "300–350-episode planning reality" — fine.
- L187 "story, track, making" — "track" again undefined.
- L200 "Row-level policy" — jargon (row-level security).
- L224 "Owner Adapter Mapping (Frozen v2)" — "Frozen v2" of what? An internal artifact version. Case IDs V01–V17 are entirely unexplained: what is a "case"? What does V01 mean? The reader is assumed to know the evaluation case set. This is the worst B item in doc 2 for a business reader.
- L226 "`owner_adapter` label" — a snake_case internal field name in a business doc.
- L228-233 "V02, V03, V04, V11, V15, V17" etc. — opaque.
- L239 "Fixture stores ratings as ordinal tokens (`LEVEL_PLACEHOLDER_A`)" — `LEVEL_PLACEHOLDER_A` is literally a placeholder token; a reader sees a string that is obviously not real data. Also "ordinal tokens encoded in sorted order as 1.0, 2.0, ..." — this is an encoding decision that is arguably a correctness smell: assigning numeric values to ordinal levels by sort order is an assumption, and it's stated as "Fixed encoding of tokens fixture already defines; no new rating value." That is a rationalisation, not an argument — sorted order of ordinal labels does not imply an interval scale. Worth flagging to the technical team.
- L242 "Role vocabulary mismatch: {creative, owner_reviewer, viewer} vs {creative, learning_owner, approver, agent}" — two role vocabularies, neither explained; `viewer → agent` mapping is conceptually weird (mapping a viewer role to an agent role).
- L244 "Claim carries probability string (`P=0.87`)" — fine.
- L245 "`probability_leak_tokens`" — internal field name.
- L248 "answer cites `LM-FAB-02@v1` and `SC-FAB-102@v2`" — `SC-FAB-102` does not match any identifier convention in doc 5 (`SCN-<SHOW>-<EPISODE>-<SCENE>` or `SRC-...`). It looks like a source identifier used with a scene-like number. Inconsistent with the canonical identifier table. Also `LM-FAB-06@v1`, `LM-FAB-04@v1` — "FAB" = fabricated presumably, never stated.
- L250 "`CAUSALITY_UNKNOWN`" and "Scene Lab's guardrails report `causality: NOT_ESTABLISHED`" — two different tokens for the same thing (`CAUSALITY_UNKNOWN` vs `NOT_ESTABLISHED`), in two different naming styles (SCREAMING_SNAKE vs lowercase_key:value). Inconsistent.
- L258 "Graded checks cover:" — 15 items in a single sentence.
- L261 "Regenerating every candidate produces byte-identical files" — "candidate" is used here as a synonym for "answer"/"output"; it is never defined. "byte-identical files" — which files?
- L269-271 "Known Gaps in Current Freeze" — item 3 "The coverage check on the source ledger passes on the settled bytes" is not a gap. It is a non-sequitur in a list of gaps. Copy/paste error.
- L271 duplicates L270 which duplicates doc 1 L187 which duplicates doc 3 L225/L238. The same Scene Lab defect is stated FOUR times across three documents.

Doc 3 (FOR_VINAY/03 — Implementation Blueprint, to a non-engineer):
- L16 "Built, mid-refactor, no unit test suite" — admitting a module is mid-refactor to a business principal.
- L19 "Source Ledger | Coverage check passes on settled bytes | Internal record" — "settled bytes" is internal jargon; "Internal record" as a status is meaningless to an outside reader.
- L20 "Spoken-Line Record | Lines in documentation verified against recordings | Internal record" — this is an internal QA artifact about the team's own documentation. Zero value to a business reader. See C/D.
- L21 "Interview Rules | Rules used in documentation verified against interviews | Internal record, not sealed" — same. "not sealed" — what does sealed mean? Internal vocabulary.
- L25 "The frozen cases, the replay rule, and the four adapters constitute the measured slice. The byte record of that slice is retained internally." — "the four adapters" — where are four adapters defined? Doc 2 L226-233 lists SIX adapter labels. "four adapters" contradicts "six owner_adapter labels". Contradiction. Also "the byte record" — what is a byte record?
- L35 "The evaluation set has not yet been read independently by someone who did not write it." — this is an admission that the eval is self-graded. Good honesty, but it is stated three times (doc 3 L35, doc 4 L170 "The grader checks the answer objects...", doc 5 L338). Also: if it's self-graded and unfalsified, "all seventeen pass" is a weak claim and the docs never say who ran the grader or how the grader itself was validated. Doc 5 L304 says the verifier recomputes derived checks from the fixture — that's good — but the *assertions* themselves are self-authored. That gap is not stated plainly.
- L54 "Duration: Not time-bound — evidence-gated only." — a business principal reading a blueprint with no timeline and no price has no way to make a decision. See E.
- L64 "interface not yet built" — an admission embedded in a verification column.
- L65 "Scene Lab mid-refactor; alignment exercised through its adapter" — "through its adapter" is a euphemism: the module is not tested directly, only through an adapter. Combined with "no unit test suite", this means the alignment module — "the hardest engineering in this project" per doc 5 L201 — has zero direct tests and is mid-refactor. The docs say this in pieces but never connect it.
- L76 "Scene Lab unit test suite added (recommended before G1)" vs L225 "### 6.1 Before Phase 1 Can Start (Blocking) | Scene Lab unit test suite ... Not started". DIRECT CONTRADICTION: the same item is "recommended before G1" (i.e. before Phase 1 exit) at L76 and "Blocking / Before Phase 1 Can Start" at L221/L225. A business reader will read both and not know which is true.
- L142 "Scene Lab unit tests RECOMMENDED before 1.2" — third restatement, again "recommended".
- L187 "Decision process: Requirements → Measured baseline on synthetic → Vendor evaluation → Phase 0 gate." — fine.
- L197 "Check over sampled answers (not a separate program yet)" — repeated four times in a "permanent gates" table. This is the single most damaging table in the pack for credibility: it lists six permanent gates and then admits four of the six are not enforced by any program. "Zero permission leakage" is a permanent gate with no checker. A business principal cannot tell whether "zero permission leakage" is a tested property or an aspiration.
- L204 "**Note:** Seven checker programs named in earlier drafts do not exist. They are future interfaces, to be taken out of the adapters once real-data work begins." — this is a note about earlier drafts of the team's own documents. An outside reader does not know what "earlier drafts" were, does not care, and is now told that the document's own gate table refers to programs that do not exist. Pure internal process narration. Also confusing: "to be taken out of the adapters" — taken out of what?
- L210 "no numeric coverage gate invented — the actual gate is documented creative acceptance of sampled answers plus a reported abstention rate" — this is the doc arguing with itself about a previous draft. Also "reported abstention rate" — a system that abstains a lot passes its own gate. No upper bound on abstention is set anywhere. The Phase 1 gate says "the abstention rate is acceptable to them" (doc 1 L221, doc 4 L179) — acceptable to the reviewer. If the reviewer finds 95% abstention acceptable, the gate passes. That is an unfalsifiable gate. Real gap.
- L213 "Design partner rating ≥ threshold on specificity/usefulness (threshold to be agreed)" — a gate with no threshold. Same L214 "RMSE vs focus-group ≤ threshold (threshold to be agreed)". Two of five phase-specific gates have no numbers, and the doc says elsewhere that thresholds must never be "a round number chosen to look good" (doc 4 L174) — but here there is no number at all.
- L215 "MAE/RMSE beats human estimate on hit-test set" — MAE/RMSE acronyms never expanded; also "beats human estimate" with no margin. Beats by 0.1%? Unspecified.
- L257 "**Remaining call recordings** — a portion of the recorded material has not yet been transcribed | Phase 0 source recovery | UNKNOWN" — this is an internal housekeeping item appearing in a client-facing list of "The Real Blockers". It tells the client the team's own recordings are incomplete. Also "call recordings" — whose calls? The client will ask. Also "source recovery" — recovering the team's own recordings is not a client input, yet it sits in a table titled "Owner/Client Inputs Required".
- L246-255 all statuses are "UNKNOWN" — eleven of twelve rows say UNKNOWN. A table where every row says UNKNOWN carries no information.

Doc 4 (FOR_TECHNICAL_TEAM/01):
- L3 "Prepared by: Srujan" — first name only, no role, no company. For an outside firm, that is thin.
- L13 "all named in the stakeholder interviews rather than invented here" — the reader has no access to the interviews. Which interviews, with whom, when? Never cited. This is B.
- L19 "A prior model rated a market-wide hit as a likely failure" — the reader does not know what "prior model" or which vendor. And "The earlier vendor's failure" (doc 5 L310) — naming "the earlier vendor" to an outside engineering team without naming them is odd; it is either a legal hedge or an omission.
- L33 "movie buys" — unclear, presumably film acquisition.
- L35 "This ordering is my recommendation, not a client instruction." — good, but the "I" voice shifts throughout (L129 "This is the table I would put in front of any technical reviewer", L138 "I can make...", L144 "how these projects end up"). Inconsistent register for a firm-to-firm document.
- L56 content graph includes "people" — a new entity type not in the other docs (doc 1 L113 lists "shows, episodes, scenes, characters, arcs, tropes, emotion tags, pitches"). Contradiction/divergence.
- L82 six statuses vs doc 2's four. Already noted.
- L86 "the evidence worked, the evidence did not work, the evidence is mixed, leave as is, pending review, or one of several named abstentions" — matches doc 5 L183 outcome enum. Fine.
- L90 "Feedback such as 'leave as is' or 'revisit this' is recorded as pending and never mutates retrieval, confidence or the claim itself." — "confidence" is used here as a thing that exists, but doc 5 L149 has `"confidence": {"type": "evidence_coverage", ...}` and doc 5 L164 says "there is no probability field". So there IS a confidence field with a "level". A `confidence.level` of "partial" is a confidence statement. And the answer object (doc 5 L181-193) has no confidence field. So the claim has confidence, the answer does not, and the docs simultaneously say "no confidence figure" (doc 3 L198: "No probability, no confidence figure, no `P=` in output"). Direct contradiction: doc 3 L198 bans confidence figures in output while doc 5 L149-150 puts a confidence block in the claim record. This is a substantive contradiction, not a nit.
- L105 "No accuracy figure exists today, so none is offered" — fine, good.
- L106 "Show Pulse" — a new component name introduced in a table with no prior mention; in doc 1 L80 the excluded list is "idea bank, story doctor, story room, audience simulator, movie reckoner, adaptation advisor, or production sentinel" — seven items, no Show Pulse. Doc 4 L92 has the same seven. Then L106 adds Show Pulse as an eighth. Inconsistent component inventory between the business doc and the technical doc.
- L109 "no component enters the product because it is impressive" — rhetorical, slightly condescending to the reader.
- L118 "Canonical relational model. Shows, episodes, scenes, timecodes, minute ratings, entities and aliases, learning claims, decisions, feedback, rights assertions, permissions." — "rights assertions" as a table is new; doc 2's schema has no rights table (doc 2 L113 source_registry has no rights column either, despite doc 5 L113 requiring `rights_id`). So the logical schema in doc 2 is missing a rights table and a rights_id column that doc 5's record contract requires. Real spec gap.
- L120 "replay digests" — fine.
- L123 "An optional bounded wording helper sits behind the assembler and cannot write canonical records." — fine, well-specified.
- L134 "OCR and speech recognition" — spelled out here, good, whereas doc 1/2 use OCR/ASR unexpanded. Inconsistent.
- L155 "a lakehouse only on volume evidence" — "lakehouse" is a fairly specific modern data-architecture term, used once, never defined; for senior engineers it's understood but it is the only place it appears and the criteria are "Approved volume, history depth, reconciliation need" — vague.
- L166 "Seventeen evaluation cases were written with their ground truth before any candidate output existed, and the case set was hashed before scoring." — then L168 "all seventeen pass". But doc 2 §6.1 maps cases V01–V17 to adapters, and doc 2 §7.3 says the Scene Lab defect exists and "the coverage check on the source ledger passes on the settled bytes". Nothing contradicts the 17/17. However doc 1 L275 says "It does not claim a pass rate for the frozen cases that were not graded." Which cases were not graded? If 17 exist and 17 are graded, that sentence is vacuous. If more than 17 exist, the doc never says how many. Ambiguous and it undercuts the 17/17 claim: a reader cannot tell whether 17 is the whole set or the graded subset.
- L170 "The grader checks the answer objects the system emits; it does not inspect the internals of how they were produced." — an honest and important limit. But it means a bug in Scene Lab that produces a correctly-shaped wrong answer would pass. Combined with "no unit test suite" on Scene Lab, the alignment correctness is effectively untested end-to-end for internal correctness. Doc 5 L338 says the same. Good that it's disclosed; bad that it's true.
- L189 "The on-premises framing is mine; the no-third-party constraint comes from the client by way of Vinay." — "by way of Vinay" — hearsay attribution in a formal document. For an outside engineering team this raises: is the constraint documented anywhere? Also Vinay has no role stated anywhere in any of the five documents. Who is Vinay? Doc 1 is "FOR_VINAY" and never says what his role is. A cold reader cannot tell whether Vinay is the client, the boss, the investor, or the intermediary.
- L192 "the browser binds to loopback only; no CDN, telemetry, analytics or external API" — good, concrete.
- L194 "Where the meetings mention specific runtimes, those remain candidates, not requirements." — "the meetings" — again an unciteable source.
- L213 "Inputs 4–8 are blockers for evaluating anything predictive." — but input 5 (raw focus group material) and 6 (Show DNA) are not predictive inputs per se. Minor.
- L222 "delivered into existing rituals" — "rituals" is odd for a business process; probably means recurring meetings.
- L224 "Ratings move with cricket, the league season, competition and seasonality" — "cricket" is a real and correct confound for Indian TV, good detail. But "the league season" is ambiguous (which league? IPL presumably).
- L229 "**Over-claiming our own evidence** | The failure mode of this project's own documentation | Unbuilt work is stated as unbuilt; no pass rate is reported for anything ungraded; no accuracy figure is offered where no benchmark exists" — this is a confession about the team's own documentation failures. See D. Also note: doc 4 L168 DOES report a pass rate (17/17) and the same doc says "no pass rate is reported for anything ungraded" — consistent, but the sentence in the risk table is about the team's past behaviour, which an outside party does not need.
- L245 "Commercial terms, which sit with the business and are outside this document." — fine.
- L251 "The meeting says the proposal does not need one." — again "The meeting".
- L256 "An earlier scorecard was arithmetically inconsistent and was withdrawn" — an admission of an internal error with no explanation of what the scorecard was. An outside engineering team will wonder what else was arithmetically inconsistent. See D.
- L264 "**Architecture appendix** — component map, trust boundaries, record contracts, alignment rules, retrieval ladder, state machines, permission model, evolution triggers and kill criteria, build-versus-buy, and failure and rollback semantics." — this is a table of contents. Fine.

Doc 5 (FOR_TECHNICAL_TEAM/02 — Architecture Appendix):
This is the strongest document in the pack. Specific issues:
- L5 "Status: Design detail for the first slice." — fine.
- L22 "[CLI / replay]" — fine.
- L26 "request validation (types, enums, lengths; unknown fields rejected)" — good.
- L27 "role and scope resolution (never inferred from query text)" — good.
- L74 "Product runtime → control plane | Orchestration state | Separate processes; control-plane state is never a product dependency" — good but "control plane" is only explained in §14.
- L82-91 identifier table. `SCN-<SHOW>-<EPISODE>-<SCENE>` — a composite identifier. But `SHOW-<STABLE_ID>` is itself a token, so SCN-FAB-02 in doc 2 L248 does not conform. Also `ALIGN-<DATASET>-<CONTENT_HASH>` — the content hash here vs `config_hash` in the answer provenance (L190): "Same content and config must reproduce the digest" — but the identifier shape only encodes content hash, not config. So two runs with the same content and different config collide on the identifier. Spec defect. Doc 2 L177 says "shuffled input = same digest" but doc 5 L210 says "The output digest covers normalised inputs, config and output". If config is in the digest, the identifier `ALIGN-<DATASET>-<CONTENT_HASH>` is not a unique key for a digest. Real gap.
- L95 "Existing fixtures carry their own frozen identifiers. The integration adapter preserves those exactly rather than rewriting them to the shape convention, because rewriting a frozen identifier would invalidate a frozen citation." — this is an admission that the canonical identifier convention is NOT actually implemented; the shipped system uses fixture-specific identifiers that violate the convention. And then doc 2 L248 shows `SC-FAB-102@v2` which matches no convention at all. So the "canonical identifiers" section describes a convention the built system does not follow. A senior engineer will catch this immediately.
- L104-115 source contract: `"origin": "fabricated"`, `"confidentiality": "public_synthetic"`, `"effective_date": "2026-12-11"` — note the date is one day before the document date. Fine. `rights_id` required "even for fabricated data" — good design.
- L114 `"locator": {"type": "sheet_cell", "sheet": "...", "cell": "..."}` — the locator type enum is never given. Which locator types exist? sheet_cell is one; what about video timecode, script page, PDF span? Doc 5 L84 defines `SPAN-<STABLE_ID>` as a "source span" but the source contract's locator has no span id, and L165 says support/counter-evidence "resolve to a source identifier, version and locator". The relationship between `SPAN-` identifiers and `locator` objects is never specified. Real gap.
- L122-133 scene contract: `"start_tc": "00:12:30:00"` — this is an SMPTE-style timecode with a 4th field (frames), but no frame rate is specified, and §5 rule 1 says minute offset is `observed_at − broadcast_at` "both carrying an explicit timezone or offset". So scenes are in timecode and minutes are in wall-clock timestamps, and the conversion between them is never specified. What is `broadcast_at` for a scene? There is no `broadcast_at` field in the scene contract. This is the central join of the whole system and its inputs are underspecified: scene has start_tc/end_tc (timecode), metric observation has minute_start/minute_end (integers), and alignment needs broadcast_at (a timestamp with timezone). None of the three records carry `broadcast_at`. **This is the single biggest specification hole.** The "hardest engineering in this project" (L201) has an unspecified unit conversion between its two input record types.
- L135 "A numeric confidence on a parsed timecode is exactly the false precision this design forbids." — good reasoning.
- L139-157 claim contract: `claim_type` includes `causal_hypothesis` and `model_output`. But the permanent gate says "no causal sentence tied to a single rating movement" and "no model-authored probability". A `causal_hypothesis` claim type is permitted in the store while the answer contract bans causal sentences. Is a causal_hypothesis citable in an answer? Unspecified. Also `model_output` as a claim_type means a model's output can be stored as a claim — with what status? Doc 5 L288 says agents can only create proposals. So model_output claims are always proposed. That's coherent but never stated.
- L143 `"decision_area": "story|track|making"` — "track" still undefined, even here, in the document aimed at engineers who must implement the enum.
- L145 `"option": "...", "outcome": "worked|not_worked|mixed"` — `option` and `outcome` are flat strings with no linkage; and the answer outcome enum (L183) uses `evidence_worked|evidence_not_worked|evidence_mixed`. Two different vocabularies for the same three concepts. Inconsistency.
- L149-150 `"confidence": {"type": "evidence_coverage", "level": "partial", "basis": "one synthetic observation"}` — as noted, contradicts "no confidence figure". Also the `level` enum is never given (partial / ? / ?). And `type` enum is never given. Under-specified.
- L154 `"permission": "internal", "required_role": null` — `permission` and `required_role` are two different fields with overlapping meaning; the permission model's levels are never enumerated (L292-298 §9 mentions "Future real-data levels" without listing current levels). Gap.
- L161-166 rules: good.
- L166 "a claim past its review date yields a review-due or expired *view*; the stored status is never silently rewritten" — good design. But then L285 says "Human-confirmed → expired: authorised human, or a read-time expiry view." Consistent.
- L171-174 metric observation: `"minute_start": 0, "minute_end": 1` and `"unit": "TVR"`. No `period_start`/`period_end` timestamps, no timezone, no broadcast_at. Yet §5 rule 1 requires `broadcast_at`. And doc 2's metric_observation has `period_start TIMESTAMP NOT NULL, period_end TIMESTAMP NOT NULL` but no minute_start/minute_end. **The two metric schemas are different.** Doc 2: period_start/period_end/value/unit/ingestion_batch_id. Doc 5: series_id/minute_start/minute_end/metric_name/metric_value/unit. Different field names, different granularity, no mapping. A senior engineer cannot build from this. Major contradiction.
- L183 outcome enum: nine values. `abstain_review_due`, `abstain_conflicting_evidence`, `abstain_no_evidence`, `permission_denied` — but §6's abstention table (L229-238) lists "Abstain — no evidence, or permission denied", "Clarification", "Abstain — review due, or an expired view". "Clarification" is an outcome in the table but NOT in the answer enum. And "pending review" appears in the enum but the table row is "Proposed-only learning → Pending review". So the enum is missing `clarification`. Gap.
- L184 `"citations": ["SRC-...@v1"]` — citations are a flat array of source-version strings. But §4.3 says supporting_evidence must resolve to "a source identifier, version and locator". A citation string has no locator. And the answer has `support: []` and `counterevidence: []` as separate arrays with no schema given. So the answer object's citation structure cannot express a span. Real gap — and it is the mechanism by which "evidence before answer" is enforced, so it matters.
- L190 `"provenance": {"input_hashes": {}, "config_hash": "...", "replay_digest": "..."}` — no model/prompt hash field, though doc 4 L135 and doc 5 L72 require "model and prompt hash logged". If a model is used, where does the hash go? Missing field. Gap.
- L191 `"external_calls": 0` — good, clever.
- L195 "`human_decision_required` is explicit for any creative change, learning confirmation, rights decision or consequential use." — fine.
- L201 "The hardest engineering in this project is alignment." — then the rules. Rule 3: "An open-ended scene means minutes at or after its start are unassigned". So an open-ended scene yields nothing. Then why allow an open-ended scene at all? Never justified; presumably because the fixture has one. Design smell, and the doc presents it as a rule without rationale.
- L204 "A scene interval is half-open, [start, end). A minute belongs to a scene only if its start falls inside the interval." — clear. But combined with doc 4 L74 "scene intervals are half-open, and a minute belongs to a scene by its start offset only" — consistent.
- L212 "On a deliberately defective fixture, the aligner takes eight scenes, aligns two, and abstains on six with named defect codes — an undeclared episode, an inferred episode window, and a conflict between minute index and timecode." — "named defect codes" but the codes are not named. And "a conflict between minute index and timecode" confirms that minute index and timecode are two different things — reinforcing the unit-conversion gap above. Also "Abstaining on three quarters of a defective fixture is the correct outcome" — 2/8 aligned, so "three quarters" is 6/8 = 75%, arithmetically right. Fine. But this is a result on a fixture the team wrote to be defective; it proves the abstention path fires, not that alignment is accurate. The doc never reports an accuracy figure on a non-defective fixture. The only positive alignment evidence in the whole pack is "aligns two". That is a big deal for a system whose core claim is scene-level attribution.
- L246 "the vector candidate improves recall on the same set with zero permission leakage; and storage, indexing, latency and operational cost are measured" — "preregistered recall threshold" at L246 — good practice, and consistent.
- L254 "the design would require rebuilding the orchestration layer rather than reusing the existing one" — "the existing one" — the existing what? Undefined. The reader has not been told there is an existing orchestration layer. B.
- L288 "The Show Memory test suite includes an agent-attempted approval that must be refused and leave the claim proposed; that test passes." — good, concrete.
- L294 "Roles are explicit inputs from an authoritative local identity layer." — "authoritative local identity layer" is a phrase with no referent. What identity layer? Not specified, not selected. For an on-prem system, identity is a major component (AD/LDAP/OIDC) and it is hand-waved in one phrase. Gap.
- L304 "The verifier refuses to grade if any frozen or sealed hash has changed." — good. "sealed" is used here and in doc 3 L21 ("Internal record, not sealed") without definition.
- L310 "**Why this matters commercially.** The earlier vendor's failure was not that it used AI..." — "The earlier vendor" is unnamed. In a document going to an outside engineering firm, referring to "the earlier vendor" without naming them is a strange choice: it invites the question and answers nothing. Also "commercially" in an architecture appendix is a sales pitch.
- L318-324 build/buy table — the strongest table in the pack. Good.
- L334 "A sealed baseline evaluation passes its frozen case set with zero external calls." — "A sealed baseline evaluation" — a different thing from "the seventeen-case evaluation" in the next paragraph? Two evaluations? Ambiguous.
- L338 "this evaluation is not a substitute for an independent review of the system by someone who did not build it." — good, honest. Third restatement of the same caveat.
- L350 "**The index is never the truth.**" — good.
- L358 "The research and development harness — multi-worker orchestration, task dispatch, evaluation runs — is not the product." — "multi-worker orchestration" is the first hint the reader gets that the team has an agent harness. Unexplained and out of place.
- L364-374 "What would change my mind" — this is genuinely good and unusual. But "Recorded so the dissent is not lost" is process narration about the team's own note-keeping. And "that is precisely the system that already failed on the client" — "the client" now used of the end client, while doc 1 L225 also says "a client who has already been disappointed once". Mixed referents for "client".
- L368 "character → scene → arc → outcome → next season" — "next season" contradicts the whole "300–350 episodes, not seasons" premise stated in docs 1, 2, 3. Minor but a sharp reader notices.

**B. Assumed knowledge**

Let me list the top ones with quotes:
1. "The meeting says the proposal does not need one." (doc1 L272, doc4 L251) — which meeting.
2. "all named in stakeholder interviews" (doc1 L12, doc4 L13) — which interviews, no dates/participants/citations.
3. "a client who has already been disappointed once" (doc1 L225) — assumes the reader knows the history.
4. "the prior model" / "The earlier vendor" (doc1 L18, doc4 L19, doc5 L310) — assumed history.
5. "The legacy scorecard was arithmetically inconsistent and was withdrawn" (doc1 L278, doc4 L256) — assumes the reader knows a scorecard existed.
6. "Seven checker programs named in earlier drafts do not exist" (doc3 L204) — assumes the reader has seen earlier drafts.
7. "Owner Adapter Mapping (Frozen v2)" and case IDs V01–V17 (doc2 L224-233) — assumes the reader knows the case set.
8. "`LEVEL_PLACEHOLDER_A`" (doc2 L239) — assumes the reader knows the fixture.
9. "the four adapters" (doc3 L25) — assumes the reader knows what adapters are; and contradicts the six in doc2.
10. "Katha canvas" (doc1 L99) — assumes the reader knows Katha.
11. "It keeps the conviction rule" (doc1 L43) — assumes the reader knows the conviction rule.
12. "the existing research harness" (doc5 L323) / "the existing one" (doc5 L254) — assumed.
13. "the client by way of Vinay" (doc4 L189) — assumes the reader knows who Vinay is and what he relayed.
14. "Where the meetings mention specific runtimes" (doc4 L194) — assumed.
15. "Remainder: Remaining call recordings" (doc3 L257) — assumes the reader knows what recordings.
16. "HOLD" / "UNKNOWN" (doc1 L205, doc2 L265) — grading vocabulary never introduced.
17. "Sealed" / "settled bytes" (doc3 L19/L21, doc5 L304) — internal vocabulary.
18. "It is the answer to 'is this just an LLM'" (doc1 L152, doc2 L... , doc4 L129) — assumes the reader has asked that question. Twice.
19. "the direct answer to 'the earlier model failed a basic test'" (doc1 L197, doc4 L162) — assumes the reader knows the test.
20. "Show DNA" (doc1 L14, L238; doc3 L251) — assumed term.
21. "the garden filter" (doc1 L96, doc3 L173) — assumed.
22. "track" — assumed throughout, never defined.
23. "coded responses" (doc1 L115, doc4 L58) — assumed.
24. "FGD/CATI" (doc1 L22, L103; doc3 L174) — assumed, never expanded.
25. "closure" / "Closure is the call" (doc1 L102) — a TV-industry term (show cancellation), used without gloss; borderline for a non-engineer but probably fine for a media principal.
26. "design partners" (doc1 L222, doc3 L89, L93, L213) — who are design partners? Not the client? Never defined. Appears in exit gates for Phase 2 as if a known party.
27. "hit-test set" (doc1 L240, doc3 L111, L253; doc4 L209) — defined inline as "shows whose outcome is already known" in doc1 L240. OK in doc1; used bare in doc3.
28. "shadow-mode" (doc1 L223, doc3 L110; doc4 L181) — never defined; doc3 L110 glosses it: "Runs beside current practice, no decisions affected". OK there, bare elsewhere.

**C. Unnecessary content**

Business docs:
- doc1 L181 (Graded paragraph): 13 checks in one 120-word sentence. Unreadable. Also duplicated almost verbatim at L201.
- doc1 L187 (Known Limitations): engineering defect narration. A business principal does not need to know that an annotation naming no episode is "counted as kept". Also stated 4× across the pack (doc1 L187, doc2 L270, doc3 L225, doc3 L238).
- doc1 L266 (Pricing section): the entire section exists to say there is no price. Two sentences would do; "Any earlier cost figure produced inside this project was withdrawn as an unsourced assumption" is an admission about the team's own process. See D.
- doc1 L278 "The legacy scorecard was arithmetically inconsistent and was withdrawn" — internal history, irrelevant to the reader, and it damages credibility without informing.
- doc1 L161 "On 'deterministic LLM'" — an internal debate with an imaginary interlocutor.
- doc1 L152 "This table answers 'is this just an LLM.'" — answering an objection the business reader has not raised.
- doc1 L43 "It keeps the conviction rule" — internal reference.
- doc1 L127, L143-145 (vector/recall/permission-filtered chunks) — engineering ladder in a business doc; §6 is mostly unusable for the audience.
- doc1 §5.2 seven layers (L119-129) — duplicate of doc2 §1.2 diagram and doc4 §6. Three statements of the same seven layers across three documents.
- doc1 L101 duplicates L23 (weekly cycle / renames) verbatim-ish. L103 duplicates L22 (FGD/CATI). L102 duplicates L21 (300-350). §4 "Workflow Facts" is a re-listing of §1 "Operating reality". Internal redundancy.
- doc1 §13 (L270-280) "What This Document Does Not Claim" — nine bullets of disclaimers. Some are useful (no real data, no price). Others are process narration ("It does not claim a pass rate for the frozen cases that were not graded", "The legacy scorecard was...").
- doc1 L286 "I would treat them that way" — first person in a document with no author line.
- doc2 entire document — see verdict. A SQL DDL section (L71-98, L111-128, L142-159) in a document going to a non-engineer is unnecessary by definition.
- doc2 L224-233 (adapter mapping), L235-245 (encodings), L246-250 (what the cases prove) — internal test-harness narration. Zero value to a business principal.
- doc2 L267-271 "Known Gaps in Current Freeze" — item 3 is not a gap.
- doc2 §7.1 L258-261 duplicates doc1 §9 L201 almost word for word.
- doc3 L19-21 "Source Ledger / Spoken-Line Record / Interview Rules | Internal record" — three rows that describe the team's own documentation QA. Pure internal working notes. An outside reader cannot act on any of them. Delete.
- doc3 L25 "The byte record of that slice is retained internally." — meaningless to the reader.
- doc3 L204 "Seven checker programs named in earlier drafts do not exist..." — process narration about earlier drafts.
- doc3 L197-202 "(not a separate program yet)" ×4 — this is useful honesty but it is phrased as a parenthetical aside; it belongs as a headline caveat, not a footnote.
- doc3 L257 "Remaining call recordings — a portion of the recorded material has not yet been transcribed" — internal housekeeping in a client blocker list.
- doc3 §3 ASCII dependency diagram (L124-162) duplicates §2's phase tables. Two representations of the same content, neither adding information.
- doc3 §4 (L166-187) duplicates doc1 §6 (L133-146) and doc4 §8 (L142-156) — the same capability/technique/gate table appears three times across the pack with small variations. The variations are where the contradictions live.
- doc3 L168-174 "Company-operational determinism requirements (first-party)" — duplicates doc1 L21-23 and doc2 L183-187. Third copy.

Technical docs:
- doc4 L129 "This is the table I would put in front of any technical reviewer." — self-narration.
- doc4 L144 "picking a database before knowing the query shapes is how these projects end up with three stores and no truth" — aphorism; duplicated from doc1 L135.
- doc4 L229 (Over-claiming our own evidence risk row) — confession.
- doc4 L256 scorecard admission.
- doc4 L109 "no component enters the product because it is impressive" — rhetoric.
- doc5 L310 "Why this matters commercially" paragraph — sales pitch inside an architecture appendix, and it names an unnamed "earlier vendor".
- doc5 L332 "This section exists so that no claim in the proposal can be read as stronger than the evidence behind it." — process narration about why the section exists.
- doc5 L366 "Recorded so the dissent is not lost." — process narration. The section itself is valuable; the preamble is not.
- doc5 L360 "This matters because the fastest way to make a system like this unmaintainable is to let the scaffolding become the product." — editorialising.
- doc5 L201 "The hardest engineering in this project is alignment." — fine as a statement of priority, arguably padding.
- doc5 L212 "A system that silently filled those scenes would be producing fiction." — rhetoric, but earned. Keep.

**D. Admissions / confessions / apologies / process explanations**

1. doc1 L266: "Any earlier cost figure produced inside this project was withdrawn as an unsourced assumption and is not reintroduced here." — confession of a prior unsourced number.
2. doc1 L278: "The legacy scorecard was arithmetically inconsistent and was withdrawn" — confession of an internal arithmetic error. Also doc4 L256.
3. doc1 L187: "Scene Lab has no unit test suite of its own, and one defect remains" — admission.
4. doc1 L191: "No real company row has entered the system. No model has been called. Nothing has been deployed" — boundaries, honest, fine.
5. doc1 L225: "That is the only way this stays credible with a client who has already been disappointed once." — an admission about the client's history, phrased as a justification.
6. doc1 L272: "The meeting says the proposal does not need one." — process reference.
7. doc2 L269-270: "Scene Lab module has no unit test suite (should have one)." / "Scene Lab defect..." — admissions.
8. doc3 L16: "Built, mid-refactor, no unit test suite" — admission of a module being mid-refactor.
9. doc3 L21: "Internal record, not sealed" — admission of incomplete process.
10. doc3 L35: "The evaluation set has not yet been read independently by someone who did not write it." — admission that the eval is self-authored and self-graded.
11. doc3 L64: "interface not yet built" — admission.
12. doc3 L197-201: "(not a separate program yet)" ×4 — admission that four of six permanent gates have no enforcement.
13. doc3 L204: "Seven checker programs named in earlier drafts do not exist." — admission that earlier drafts described non-existent software.
14. doc3 L225/L238: Scene Lab defect restated.
15. doc3 L257: "a portion of the recorded material has not yet been transcribed" — admission of incomplete work.
16. doc4 L170 / doc5 L338: "The grader checks the answer objects the system emits; it does not inspect the internals of how they were produced." — admission of shallow verification.
17. doc4 L229: "Over-claiming our own evidence | The failure mode of this project's own documentation" — this is literally a confession, in a risk table, about the team's own documentation. An outside engineering firm does not need to be told this; it only raises the question of what else was over-claimed.
18. doc4 L256: scorecard admission.
19. doc5 L310: "nobody had pre-agreed what correct looked like, so a market-wide hit could be scored as a likely failure and still be delivered" — an indictment of the prior vendor's process, and implicitly of the client's procurement.
20. doc5 L338: "this evaluation is not a substitute for an independent review of the system by someone who did not build it."
21. doc5 L340: "Not run, and deliberately so." — framing.
22. doc5 L372: "Run is unglamorous, and Create carries the leadership ambition." — an admission about internal politics / the client's ambition. This is the kind of sentence that should never leave the building.
23. doc5 L374: "If the client's real data turns out to have no usable scene identifiers or timecodes, Scene Lab's value collapses" — an admission that the core module's value is contingent, in the last line of the document.

**E. Business docs: would a non-engineer understand?**

What is proposed: mostly yes, in §1-4 of doc 1. The problem statement (L10-25) is the best writing in the pack and a business principal will follow it. The three pools table (L86-90) is clear. §3 first slice is mostly clear.

What it costs them: **No.** There is no price, no day count, no team size, no duration, no hardware cost, no run cost. §12 (L264-266) explicitly refuses to provide any. Doc 3 §2 says "Duration: Not time-bound — evidence-gated only" (L54). A business principal cannot decide to buy anything without a number, and this pack deliberately contains none while also listing 10-12 inputs the client must supply. The asymmetry is stark: the documents are exhaustive about what the client must give and silent about what the client must pay. From a business principal's perspective, this reads as "we have done a lot of thinking and you will hear from us later about money" — which is a legitimate posture for an early technical proposal but must be stated as such, and §12 does not state it as a posture; it states it as a withdrawal of a prior number.

What they must decide: partially. §11 "Open Decisions" (L248-260) lists nine, and item 9 is "Commercial terms and price — open". So the decision list includes a decision the document refuses to inform. §10 lists 10 required inputs. A business principal can see the shape of what is being asked, but cannot prioritise because nothing is costed, sequenced in time, or traded off.

Where it loses them, specifically:
1. doc1 §5.2 (L119-129) and §6 (L133-146): "vector only after measured recall gap on permission-filtered chunks", "frozen paraphrase set", "graph projection only on evidence", "OCR / ASR / scene segmentation". Lost.
2. doc1 §7 (L150-166): "creative temperature control", `creative_level`, "model temperature", "Post-filter evidence only; schema-constrained output". Lost. The phrase "model temperature" appears at L165 without explanation.
3. doc1 §8 "Graded" (L181): one 120-word sentence enumerating 13 checks. Lost.
4. doc1 L187 (Scene Lab defect): lost, and it also reads as "the thing we built has a bug" without context for how much that matters.
5. doc2 in its entirety. The ASCII diagram (L16-60), three SQL DDL blocks (L71-98, L111-128, L142-159), the adapter mapping (L224-233), the encodings table (L235-245). A business principal will open doc 2, see `CREATE TABLE entity (id UUID PRIMARY KEY, ...)`, and stop reading. This document is not for this reader.
6. doc3 §5.1 (L193-204): the permanent-gates table with four "(not a separate program yet)" caveats. A business principal will read "Zero permission leakage — Check over sampled answers (not a separate program yet)" and reasonably conclude the security claim is unverified. That conclusion is correct, and the table makes it obvious. This is the most self-damaging table in the pack.
7. doc3 §5.2 (L206-215): "RMSE vs focus-group ≤ threshold (threshold to be agreed)", "MAE/RMSE beats human estimate". Lost, and reads as unfalsifiable.
8. doc3 L19-21: "Spoken-Line Record | Lines in documentation verified against recordings | Internal record". A business principal has no idea what this is and will wonder why it is in a document about their show.
9. doc3 L257: "Remaining call recordings — a portion of the recorded material has not yet been transcribed". They will ask "which recordings?" and there is no answer in the pack.
10. doc1 L99 "Katha canvas and character canvas" — a term with no gloss at all.
11. doc1 L43 "conviction rule" — no gloss.
12. "track" — the single most-used undefined term; appears in the advice levels, the scope enum, the taxonomy workshop, and the decision_area enum. A business principal in this domain probably knows it, but a cold reader (me) does not, and the document never defines it once in 1,489 lines.

Also: the business docs have no author, no company, no addressee line, no "prepared for". Doc 1 opens with title/version/date and nothing else. Doc 4 has "Prepared by: Srujan". Inconsistent, and a business document with no author is odd.

**F. Technical docs: buildable?**

Partially. Doc 5 is genuinely good — the identifier table, the record contracts, the alignment rules as testable statements, the abstention mapping, the build/buy table, the kill criteria, and "what would change my mind" are all above the median for a design doc. A senior engineer could build the record layer, the ledger state machine, the permission filter, and the abstention mapping from doc 5.

But it is not buildable end-to-end. Specific gaps:

1. **The core join is underspecified and the two metric schemas contradict each other.** Doc 5 §4.4 (L171-174) metric observation: `series_id, show_id, episode_id, minute_start, minute_end, market, segment, metric_name, metric_value, unit, source_id, source_version`. Doc 2 §2.3 (L143-159) metric_observation: `metric_type, show_id, episode_id, scene_id, market, segment, period_start, period_end, value, unit, source_id, source_version, ingestion_batch_id, created_at`. Different field names (`metric_type` vs `metric_name`, `value` vs `metric_value`), different time representation (`period_start/period_end` timestamps vs `minute_start/minute_end` integers), one has `scene_id` and `ingestion_batch_id` and the other has `series_id`. No mapping is given. Doc 4 L118 lists "minute ratings" in the canonical model, consistent with neither exactly.

2. **`broadcast_at` does not exist in any record contract.** Doc 5 §5 rule 1 (L203): "Minute offset is `observed_at − broadcast_at`, both carrying an explicit timezone or offset." No record in §4 carries `broadcast_at` or `observed_at`. The scene contract has `start_tc`/`end_tc` in `00:12:30:00` format (a 4-field timecode with a frame field, frame rate unspecified). The metric observation has integer minutes. So the aligner must convert integer minutes → wall-clock timestamps → timecode, and the conversion is nowhere specified. This is the project's self-declared hardest problem and its central conversion is a gap. Doc 2 L176 says "Minute-to-scene alignment" with "Typed error on malformed timecode" but never defines the conversion.

3. **Frame rate and timecode format are unspecified.** `00:12:30:00` — SMPTE with frames? Non-drop or drop-frame? At 25fps (Indian broadcast) or 30? No mention anywhere.

4. **Timezone is unspecified.** Doc 5 rule 1 requires "explicit timezone or offset"; rule 5 says "a naive timestamp or an unknown timezone produces an unresolved join". Indian broadcast is IST (UTC+5:30, no DST) so this is tractable, but the doc never says what the canonical zone is or how a rating row that arrives in UTC is normalised.

5. **The identifier convention is not implemented and the documents admit it.** Doc 5 §3 (L78-93) defines `SCN-<SHOW>-<EPISODE>-<SCENE>`, then L95 says fixtures carry their own identifiers preserved as-is. Doc 2 L248 shows `SC-FAB-102@v2` and `LM-FAB-02@v1` and `SCN-FAB-02` — three different shapes, none matching `SCN-<SHOW>-<EPISODE>-<SCENE>`. A senior engineer will ask which is canonical and get no answer.

6. **`ALIGN-<DATASET>-<CONTENT_HASH>` cannot key a config-dependent digest.** Doc 5 L91 says "Same content and config must reproduce the digest" and L210 says "The output digest covers normalised inputs, config and output". The identifier contains only the content hash. Two runs with the same content and different config collide.

7. **Answer citations cannot express a span.** Doc 5 L184 `"citations": ["SRC-...@v1"]` — flat source-version strings. But L165 requires support and counter-evidence to "resolve to a source identifier, version and locator", and §3 defines `SPAN-<STABLE_ID>` as a source span. The answer object has no span or locator field. The `support`/`counterevidence` arrays have no schema at all. So the mechanism that enforces "evidence before answer" — the central claim of the whole design — is not specified at the field level.

8. **No model/prompt hash field in the answer provenance.** Doc 4 L135 and doc 5 L72 require "model and prompt hash logged". Doc 5 L190 provenance has `input_hashes`, `config_hash`, `replay_digest` only. Where the model hash goes is unspecified.

9. **The `confidence` contradiction.** Doc 5 L149-150 puts a `confidence` block with `type` and `level` on the claim. Doc 3 L198 bans "confidence figure" in output. Doc 4 L90 says feedback never mutates "confidence". Doc 5 L164 says "there is no `probability` field to populate, deliberately" — but `confidence.level` is a confidence field by another name. Neither `type` nor `level` enums are given. Whether claim confidence is ever surfaced in an answer is unspecified.

10. **The claim status enum differs between documents.** Doc 2 L123: `proposed | human_confirmed | expired | superseded` (4). Doc 4 L82: proposed, human-confirmed, challenged, rejected, expired, superseded (6). Doc 5 L273-281 state machine: PROPOSED, HUMAN_CONFIRMED, SUPERSEDED, CHALLENGED, EXPIRED, REJECTED (6) — matches doc 4, contradicts doc 2. Doc 2's SQL has no `challenged` or `rejected` and has no `reason` column, though doc 5 L284 requires "authorised human, reason required" for challenged/rejected. So the doc-2 schema cannot express two of the six states or the reason field.

11. **`clarification` is an outcome in the abstention table but not in the answer enum.** Doc 5 L233 "Ambiguous request | Clarification | A silent assumption of intent". Doc 5 L183 enum has nine values, none of which is clarification. So one of the eight rows of the abstention mapping has no representable outcome.

12. **The learning `option`/`outcome` vocabulary does not match the answer outcome vocabulary.** Claim: `"outcome": "worked|not_worked|mixed"` (L145). Answer: `"outcome": "evidence_worked|evidence_not_worked|evidence_mixed|..."` (L183). Two enums, same three concepts, different tokens, no stated mapping.

13. **Permission levels are never enumerated.** Doc 5 L154 `"permission": "internal"`. §9 (L292-298) describes the model but never lists the levels. Doc 2's schema has no permission column on `learning` at all and no `permission` table, despite doc 4 L118 listing "permissions" as a canonical model table. And `permission` vs `required_role` on the claim (L154) are two overlapping fields with no precedence rule.

14. **"Authoritative local identity layer" is hand-waved.** Doc 5 L294. For an on-premises system with row-level security and need-to-know roles including finance, identity is a major design decision (directory, protocol, session, revocation) and it gets one phrase.

15. **Row-level policy mechanism is unspecified.** Doc 1 L141 / doc 4 L150: "Row-level policy in the same relational store... in the same transaction". Doc 5 L319 says relational storage is "Buy or partner, provider-neutral". But the entire permission guarantee depends on the chosen RDBMS supporting row-level security in-transaction with the query planner honouring it. Postgres does; several others do not or do it differently. The doc states the requirement but never notes that it constrains vendor choice — while simultaneously claiming "no vendor selected". The selection gate for the relational store (doc 3 L181) is "G0.1", which is the rights-and-consent gate, not a technical gate. So the single hardest technical constraint on the storage choice is gated on a legal signature.

16. **Full-text search "in the same store" with "the permission filter in the same step" (doc 3 L182) is a strong constraint stated as a requirement with no fallback.** Most RDBMS full-text indexes cannot apply RLS to index scans in the same step. This is asserted three times (doc 1 L143, doc 3 L182, doc 4 L152) and never examined.

17. **Scene Lab has no tests, is mid-refactor, and its only positive alignment evidence is "aligns two" on a fixture the team designed to fail.** Doc 5 L212. No accuracy figure on a well-formed fixture exists anywhere in the pack. Doc 3 L16 "Built, mid-refactor, no unit test suite"; doc 3 L65 "alignment exercised through its adapter"; doc 4 L170 "The grader checks the answer objects... not the internals". So the module that the design calls the hardest engineering has: no unit tests, an open defect, verification only through an adapter, and one documented positive result of two aligned scenes out of eight deliberately broken ones.

18. **Ordinal ratings are encoded as numbers by sort order.** Doc 2 L239: "Distinct tokens encoded in sorted order as `1.0, 2.0, ...`". Ordinal levels have no interval property; assigning 1.0/2.0/3.0 implies equal spacing. The safety note ("Fixed encoding of tokens fixture already defines; no new rating value") does not address the interval assumption. A senior engineer will flag this. Also, if the ordinal scale is later aggregated (doc 2 L176 "Metric Aggregation"), means over ordinal encodings are meaningless. No guard is stated.

19. **"17 of 17 pass" is not falsifiable from the pack.** Doc 4 L166-168, doc 5 L306, L336. The assertions were written by the same person who wrote the system. Doc 3 L35 admits no independent reader. Doc 4 L170 / doc 5 L338 admit the grader does not inspect internals. Doc 1 L275 says "It does not claim a pass rate for the frozen cases that were not graded" — which implies some frozen cases were not graded, and the pack never says how many exist in total or which were excluded. So the reader cannot tell whether 17/17 means 17 of 17 or 17 of 23.

20. **The lexical baseline is unmeasured.** Doc 4 L152 / doc 1 L143 say vector is gated on "a paraphrased query set shows a measured recall gap". Doc 3 L231 "Lexical recall baseline | Not started". So the retrieval design's central gate has no baseline, and the paraphrase set does not exist. Fine as a gate, but then the Phase 1 exit gate (doc 3 L70-75) does not include measuring it, and Phase 2 step 2.2 depends on it.

21. **No volume, latency, concurrency, or availability numbers anywhere.** "Metric history at scale" (doc 4 L155) with "a lakehouse only on volume evidence" — but volume is an open decision (doc 4 L240 "Real volume, refresh cadence, historical depth"). The whole scale question is deferred, yet the design commits to a relational-first model. Reasonable, but a senior engineer will ask what the back-of-envelope is: 350 episodes × ~30 scenes × minute ratings × markets × segments is plausibly 10^7-10^8 rows per show. Never estimated.

22. **Abstention rate has no upper bound.** Phase 1 gate: "the abstention rate is acceptable to them" (doc 1 L221, doc 4 L179, doc 3 L73). Acceptable to the reviewer. A system that abstains on 90% of questions passes its own gate. Doc 3 L210 even says "no numeric coverage gate invented". So the gate is unfalsifiable by construction and the doc presents that as virtue.

23. **"Design partners" are undefined and appear in exit gates.** Doc 3 L89, L93, L213; doc 1 L222; doc 4 L180. Who are they, how many, contracted how? Phase 2 cannot start without them and they are not in the required-inputs list (doc 3 L244-256).

24. **`replay_digest` is in the answer provenance but the digest's input set is not specified.** Doc 5 L190 `replay_digest`, L210 "output digest covers normalised inputs, config and output". Does the digest include the answer's `rationale` free-text? If so, a wording change breaks replay. If not, what is "output"? Unspecified.

25. **`rationale` and `limits` are free-text strings in a system whose whole premise is typed, checkable output.** Doc 5 L188-189. The forbidden-language scan (L71) has to catch causal sentences and probability-shaped text in free text, and no mechanism (regex, classifier, deterministic template) is specified. Doc 5 L71 "forbidden-language scan" — how? A senior engineer will immediately ask whether this is a regex list, and the pack says nothing. And if `rationale` is free text, "byte-identical replay" of an answer is only as stable as the string formatting.

26. **Missing `rights` table and `rights_id` column.** Doc 5 L113 requires `rights_id` on every source, and doc 4 L118 lists "rights assertions" as a canonical table. Doc 2's `source_registry` (L80, referenced but never defined as DDL) has no rights column in any shown schema, and no rights table exists in doc 2. Retention, residency, and expiry of rights are required by doc 1 L234 and doc 4 L203 but have no record.

27. **No backup, restore, disaster recovery, or migration story.** Doc 5 L319 lists "backup and restore" as an acceptance gate before vendor selection — but there is no design for it, no RPO/RTO, and "history is the product" (doc 1 L142) with "no destructive rollback or source deletion is authorised" (doc 5 L352) means the store grows without bound and nothing in the pack addresses retention of the audit log itself. Doc 1 L234 requires "retention" to be agreed — retention of what, including the append-only audit log? Unaddressed.

28. **Multi-tenancy / multi-market is unaddressed.** `market` is a field (doc 5 L173, doc 2 L149) and the client is described as operating across markets, but there is no statement of whether one deployment serves multiple markets, whether markets have separate permission domains, or whether a single "show" entity spans markets.

**G. Verdict**

Not sendable as-is. Let me structure the must-fix list.

Blocking (fix before sending to anyone):
1. doc2 is the wrong document for the wrong reader. Either strip the SQL and the adapter/case tables and keep it as a 2-page architecture summary, or do not send it to Vinay. Right now it will read as "they sent me their database schema."
2. Remove or rewrite the four "admissions" that damage credibility without informing: doc1 L266 pricing-withdrawal sentence, doc1 L278 / doc4 L256 scorecard-arithmetic sentence, doc3 L204 "seven checker programs named in earlier drafts do not exist", doc4 L229 "the failure mode of this project's own documentation". These are process confessions. An outside party does not need them; they raise questions the pack cannot answer.
3. Fix the L76 vs L225 contradiction in doc3 (Scene Lab unit tests: "recommended before G1" vs "Before Phase 1 Can Start (Blocking)").
4. Fix the "four adapters" (doc3 L25) vs six `owner_adapter` labels (doc2 L226-233) contradiction.
5. Fix doc1 L80's broken cross-reference ("They are named in Section 6" — Section 6 is Databases and Retrieval; they are in doc4 §5).
6. Reconcile the learning status enum: 4 states (doc2) vs 6 (doc4, doc5). Pick one and fix doc2's DDL.
7. Reconcile the metric observation schemas (doc2 §2.3 vs doc5 §4.4). These are two different tables.
8. Reconcile the `confidence` contradiction: banned in output (doc3 L198) vs present on the claim (doc5 L149).
9. Define "track". It is the most-used undefined term in the pack and it is an enum value in the schema the engineers must implement.
10. Add an author/addressee block to docs 1-3 (docs 4 has "Prepared by: Srujan"). A document going to a business principal with no author, no company, and no "prepared for" line is not a professional artifact.
11. Define who Vinay is, or remove the references. doc4 L189 "the client by way of Vinay" is the only clue, and it tells the reader Vinay is not the client — which makes "FOR_VINAY" on docs 1-3 ambiguous.
12. Remove doc3 L19-21 (Source Ledger / Spoken-Line Record / Interview Rules rows). Internal documentation-QA artifacts.
13. Remove doc3 L257 (remaining call recordings) from a table titled "Owner/Client Inputs Required".
14. Remove the "(not a separate program yet)" pattern from doc3 §5.1, or promote it. Four of six permanent gates have no enforcement; burying that in parentheses is worse than stating it plainly. If stated plainly, the honest framing is: "these six properties are asserted by the architecture and spot-checked on sampled answers; automated enforcement is Phase 1 work." That is survivable. The current phrasing is not.
15. Remove doc5 L372 "Run is unglamorous, and Create carries the leadership ambition." Never send internal politics to an outside party.
16. Remove doc5 L310 "Why this matters commercially" paragraph, or name the earlier vendor or drop the reference. Half-indicting an unnamed vendor in an architecture appendix is the worst of both options.

Should fix (quality, not blocking):
17. doc1 L181 — split the 120-word sentence.
18. Remove the triple/quadruple duplication: the Scene Lab defect appears 4×, the seven layers 3×, the capability/technique/gate table 3×, the weekly-cycle/rename/300-350 block 3×, the "17 cases" enumeration 3×. Across 5 documents, 1,489 lines, roughly a third is repeated content.
19. doc1 §5.2 / §6 / §7 — rewrite for a business reader or cut. `creative_level`, model temperature, vector recall gaps, permission-filtered chunks.
20. Add a price posture that is a posture, not a withdrawal. "Pricing follows scope; here is what drives it" is different from "there is no price and an earlier figure was withdrawn as unsourced."
21. Add a Phase 0 duration estimate or an explicit "we cannot estimate until inputs 1-3 land; here is what we need to estimate" statement. "Not time-bound — evidence-gated only" (doc3 L54) is technically honest and commercially useless.
22. Bound the abstention rate, or state that it is unbounded and why.
23. Set or explicitly defer the Phase 2/3 thresholds with a named owner and a date for setting them. "threshold to be agreed" twice.
24. Add the missing `broadcast_at`/`observed_at` fields and the timecode↔timestamp conversion to doc5 §4 and §5. This is the core join.
25. Add `clarification` to the answer outcome enum.
26. Specify the forbidden-language scan mechanism.
27. Specify the locator type enum and the span↔locator relationship.
28. Reconcile `TVR` (doc5 L173) vs `TVR%` (doc2 L154) and `tvr` (doc2 L145).
29. Reconcile `CAUSALITY_UNKNOWN` (doc2 L250) vs `causality: NOT_ESTABLISHED` (doc2 L250, same line, two tokens).
30. Fix doc2 §7.3 item 3 ("The coverage check on the source ledger passes on the settled bytes") — not a gap.
31. Fix "Counter-evidence is mandatory field" grammar (doc2 L133).
32. Fix doc5 L368 "next season" — contradicts the 300-350-episode-not-seasons premise.
33. Expand FGD, CATI, TVR, OCR, ASR, MAE, RMSE on first use (or at least in a glossary). Doc4 expands OCR/speech at L134 but docs 1-2 do not.
34. Add a glossary to each pack. Cheap, and it resolves about a third of section A.

Let me also count: total lines 297+282+272+264+374 = 1,489.

One more thing to verify: doc1 L80 "They are named in Section 6 as later options with their own gates". Doc1 section 6 = "## 6. Databases and Retrieval, Per Capability" (L133). Confirmed wrong. And the excluded components are indeed not in doc1 at all — doc1 has no section listing them. Let me double check: doc1 sections are 1 Problem, 2 Ideology, 3 First Slice, 4 Workflow, 5 How It Is Built, 6 Databases and Retrieval, 7 Who Owns What, 8 What Exists Today, 9 How It Gets Judged, 10 What Is Needed, 11 Open Decisions, 12 Pricing, 13 What This Document Does Not Claim, 14 One-Line Version, 15 Companion Documents. Correct — the idea bank / story doctor / story room / audience simulator / movie reckoner / adaptation advisor / production sentinel are NEVER described anywhere in doc1. So a business principal reading doc1 alone learns that seven named things exist and are excluded, and is told to find them in a section that does not contain them. Confirmed defect.

Also doc1 L220 taxonomy workshop mentions "high point" — and "high point" appears nowhere else. And doc4 L207 mentions "the pre-pitch filter criteria" which is the garden filter under a different name — a third name for the same thing (garden filter / pre-greenlight checklist / pre-pitch filter criteria).

Also let me note: "the meeting" / "the meetings" appears at doc1 L272, doc4 L189, L194, L251 — four references to an unnamed meeting, never dated or cited.

One more contradiction: doc1 L174 "Show Memory answers with the evidence it cites... refuses to approve its own learning" and doc3 L14 same. doc5 L334 "The Show Memory module has a passing test suite" and doc5 L288 "The Show Memory test suite includes an agent-attempted approval that must be refused... that test passes." But doc5 L334 says "A local browser workbench has a passing test suite that includes the replay contract" — so workbench has tests, Show Memory has tests, Scene Lab has none. Consistent. Good.

Also doc3 L18 "Frozen Evaluation | Checks written before scoring; same inputs = same answers; zero external calls | Graded on synthetic shows" — status "Graded on synthetic shows". Fine.

Also note doc1 §8 "Built and Measured" L174-177 vs doc3 §1.1 L12-21 — the same component inventory twice with different status granularity. doc1 says Scene Lab "aligns a minute with a scene. The same rows in a different order produce the same result" (positive framing, omits mid-refactor and no tests); doc3 L16 says "Built, mid-refactor, no unit test suite". So doc1 presents Scene Lab more favourably than doc3 does, in the same pack. A business principal who reads both will notice. Worth flagging.

Let me also check doc1 L174 "Show Memory answers with the evidence it cites, keeps a proposed learning apart from one a person has confirmed, refuses to approve its own learning, and can leave a show as it is." vs doc4 L82 six statuses. Fine.

Now let me write this up. I need to be thorough but organized. I'll use headers A-G. I should be concise per item but complete. Let me not soften.

Length: this needs to be long because the task demands exhaustiveness. I'll keep each item tight.

Let me make sure I attribute lines correctly. Let me recheck a few line numbers I'm citing.

doc1:
- L14 Show DNA ✓
- L18 prior model ✓
- L21 300-350 ✓
- L22 FGD/CATI ✓
- L23 weekly cycle ✓
- L40 Run before Create before Invest ✓
- L41 story/track/making ✓
- L43 conviction rule ✓
- L66 status enum ✓
- L74 leave_as_is ✓
- L80 seven excluded components + Section 6 ref ✓
- L96 garden filter ✓
- L99 Katha canvas ✓
- L100 bible lock ✓
- L102 synopsis/graded/closure ✓
- L103 "hold its shape and pointers" ✓
- L113 content graph entity list ✓
- L115 coded responses ✓
- L123 immutable bytes ✓
- L127 vector/recall/permission-filtered chunks ✓
- L135 aphorism ✓
- L146 Hinglish / no download or training authorised ✓
- L152 "is this just an LLM" ✓
- L157 OCR/ASR etc ✓
- L158 creative temperature ✓
- L161 deterministic LLM ✓
- L164 creative_level ✓
- L165 model temperature ✓
- L174-177 Built and Measured ✓
- L181 Graded run-on ✓
- L187 Scene Lab defect ✓
- L191 boundaries ✓
- L197 "the earlier model failed a basic test" ✓
- L201 frozen today ✓
- L205 HOLD/UNKNOWN ✓
- L220 taxonomy / high point ✓
- L225 client disappointed ✓
- L239 cheapest negative test set ✓
- L266 pricing ✓
- L272 the meeting ✓
- L275 pass rate not graded ✓
- L277 aggregate parity ✓
- L278 legacy scorecard ✓
- L286 "I would treat them that way" ✓

doc2:
- L12 pools ✓
- L16-60 diagram ✓
- L57 loopback HTTP ✓
- L58 byte-identical replay gate ✓
- L71-98 DDL entity/relation ✓
- L92 weight NUMERIC ✓
- L93 provenance "if ML" ✓
- L103 ShowAlias ✓
- L111-128 learning DDL ✓
- L119 support_citations JSONB span_locator ✓
- L123 status comment 4 states ✓
- L133 counter-evidence mandatory field ✓
- L142-159 metric DDL ✓
- L145 tvr ✓
- L154 units ✓
- L157 ingestion_batch_id ✓
- L176-181 compute table ✓
- L185 alias table ✓
- L187 story/track/making ✓
- L200 row-level policy ✓
- L224 Owner Adapter Mapping Frozen v2 ✓
- L226-233 six labels ✓
- L239 LEVEL_PLACEHOLDER_A ✓
- L242 role vocab ✓
- L244 P=0.87 ✓
- L245 probability_leak_tokens ✓
- L248 V16 citations ✓
- L250 V09 CAUSALITY_UNKNOWN ✓
- L258 graded checks ✓
- L261 candidate byte-identical ✓
- L265 HOLD/UNKNOWN ✓
- L267-271 known gaps ✓

doc3:
- L12-21 components ✓
- L14 Show Memory status ✓
- L16 Scene Lab mid-refactor ✓
- L19-21 internal records ✓
- L25 four adapters ✓
- L29-35 not done ✓
- L35 independent reader ✓
- L45-54 Phase 0 gates ✓
- L54 duration ✓
- L64 interface not yet built ✓
- L65 adapter ✓
- L70-76 G1 ✓
- L76 recommended before G1 ✓
- L84-96 Phase 2 ✓
- L106-118 Phase 3 ✓
- L124-162 diagram ✓
- L142 unit tests recommended ✓
- L166-187 db decisions ✓
- L168-174 company-operational ✓
- L173 garden filter gate ✓
- L176-187 capability table ✓
- L187 decision process ✓
- L193-204 permanent gates ✓
- L197-201 not a separate program yet ✓
- L204 seven checker programs ✓
- L206-215 phase gates ✓
- L210 no numeric coverage gate ✓
- L213-214 threshold to be agreed ✓
- L215 MAE/RMSE ✓
- L221-225 6.1 blocking ✓
- L227-232 6.2 ✓
- L236-238 ongoing ✓
- L244-256 inputs ✓
- L257 call recordings ✓
- L263-268 does not claim ✓

doc4:
- L3 prepared by Srujan ✓
- L13 stakeholder interviews ✓
- L19 prior model ✓
- L33 movie buys ✓
- L35 my recommendation ✓
- L56 people entity ✓
- L82 six statuses ✓
- L86 outcomes ✓
- L90 feedback/confidence ✓
- L92 seven excluded ✓
- L105 audience simulator ✓
- L106 Show Pulse ✓
- L109 no component because impressive ✓
- L118 canonical relational model list ✓
- L123 wording helper ✓
- L129 table I'd put in front ✓
- L134 OCR and speech recognition ✓
- L138 deterministic LLM ✓
- L144 aphorism ✓
- L155 lakehouse ✓
- L162 earlier model failed basic test ✓
- L166-170 seventeen cases ✓
- L168 all seventeen pass ✓
- L170 grader limits ✓
- L174 thresholds ✓
- L176-181 phase gates ✓
- L183 permanent gates ✓
- L189 on-prem framing / Vinay ✓
- L192 loopback ✓
- L193 that gate is not mine ✓
- L194 meetings / runtimes ✓
- L202-211 required inputs ✓
- L213 inputs 4-8 ✓
- L221-229 risks ✓
- L222 rituals ✓
- L224 cricket / league season ✓
- L229 over-claiming our own evidence ✓
- L245 commercial terms ✓
- L251 the meeting ✓
- L256 scorecard ✓
- L264 where the detail lives ✓

doc5:
- L5 status ✓
- L11 in scope ✓
- L13 out of scope ✓
- L15 principle ✓
- L22 CLI/replay ✓
- L26-29 application boundary ✓
- L61-74 trust boundaries ✓
- L74 control plane ✓
- L78-93 identifiers ✓
- L82 SRC ✓
- L84 SPAN ✓
- L87 SCN shape ✓
- L91 ALIGN ✓
- L93 citation validity ✓
- L95 fixtures preserve ids ✓
- L103-116 source contract ✓
- L113 rights_id ✓
- L114 locator sheet_cell ✓
- L118 rights_id even fabricated ✓
- L120-133 scene contract ✓
- L126 timecode ✓
- L129 mapping_method ✓
- L130 mapping_confidence ✓
- L135 numeric confidence false precision ✓
- L139-157 claim contract ✓
- L143 claim_type ✓
- L144 decision_area ✓
- L145 option/outcome ✓
- L146-147 scope ✓
- L149-150 confidence ✓
- L154 permission/required_role ✓
- L159-166 rules ✓
- L164 no probability field ✓
- L166 review-due view ✓
- L171-174 metric observation ✓
- L177 metrics are observations ✓
- L181-193 answer ✓
- L183 outcome enum ✓
- L184 citations flat ✓
- L190 provenance ✓
- L191 external_calls ✓
- L195 human_decision_required ✓
- L201 hardest engineering ✓
- L203-210 alignment rules ✓
- L205 open-ended scene ✓
- L212 defective fixture 2 of 8 ✓
- L218-225 retrieval ladder ✓
- L227-238 abstention table ✓
- L233 clarification ✓
- L244-254 evolution/kill ✓
- L246 preregistered recall threshold ✓
- L254 existing one ✓
- L260-269 source lifecycle ✓
- L271-288 learning lifecycle ✓
- L274-281 state machine ✓
- L284 reason required ✓
- L288 agent-attempted approval test ✓
- L292-298 permission model ✓
- L294 identity layer ✓
- L298 future real-data levels ✓
- L302-310 evaluation design ✓
- L304 verifier refuses / recomputed ✓
- L306 seventeen cases ✓
- L308 threshold policy ✓
- L310 why this matters commercially ✓
- L314-326 build buy partner ✓
- L319 backup and restore gate ✓
- L326 no named product ✓
- L330-340 built and verified ✓
- L334 sealed baseline evaluation ✓
- L336 seventeen frozen and graded ✓
- L338 limits ✓
- L340 not run deliberately ✓
- L344-352 failure/rollback ✓
- L350 index never truth ✓
- L352 no destructive rollback ✓
- L356-360 control plane ✓
- L358 multi-worker orchestration ✓
- L364-374 what would change my mind ✓
- L368 next season ✓
- L372 Run unglamorous ✓
- L374 Scene Lab value collapses ✓

Good. Now write the report.

I should note in A that I'm reporting what I did not understand *on first reading* — being honest that some of these I resolved later by inference or cross-document reading.

Let me write it now. I'll aim for a well-organized, dense report.

### ASSISTANT  2026-12-12T15:52:55.137Z
# Cold read of the P05 send pack — findings only

Read all five files, 1,489 lines, no other file consulted. I am an outside senior engineer with zero context on this client, this project, or this team.

---

## A. Terms, acronyms, identifiers, phrases, references I did not understand on first reading

### Undefined domain terms (the serious ones)

| # | Quote | File:Line | What I think it means |
|---|---|---|---|
| A1 | "Advice at three levels — story, track, making" | 01:41 | "track" is never defined anywhere in 1,489 lines, yet it is a scope enum value (01:62), a decision-area enum value (05:144), a taxonomy-workshop item (01:220), and a content-graph entity type. **I cannot tell** whether it means a narrative strand, a production track, a broadcast slot, or a story variant. This is the most-used undefined term in the pack and it is load-bearing in the schema the engineers must implement. |
| A2 | "FGD/CATI comments run into thousands of rows" | 01:22 (also 01:103, 03:174) | Focus Group Discussion / Computer-Assisted Telephone Interviewing. Never expanded. |
| A3 | "Katha canvas and character canvas" | 01:99 | **I cannot tell.** "Katha" is presumably a product or tool name (Sanskrit for story). No gloss, no context, single occurrence. Most opaque term in the business pack. |
| A4 | "It keeps the conviction rule" | 01:43 | **I cannot tell.** Reads as the name of a rule from an internal document I have not been given. "Conviction" as in belief, or as in a prior decision? |
| A5 | "Show DNA, 'what worked and what did not,' and arc lessons" | 01:14 (also 01:238, 03:251, 04:207) | A per-show document describing its characteristics. Never defined. Required from the client as an input, so the client must know — but I do not. |
| A6 | "Garden filter before greenlight" | 01:96 (also 03:173) | The sentence after explains it as "a small set of checks runs on every concept before a pitch is written up." But the term itself is unexplained, is called "the garden filter gate" at 03:173, and is called "the pre-pitch filter criteria" at 04:207. Three names for one thing. |
| A7 | "Bible lock is that sign-off plus one pilot episode" | 01:100 | Explained inline. "Bible" is standard TV jargon; "bible lock" is not. Borderline acceptable. |
| A8 | "coded responses" | 01:115, 04:58 | **I cannot tell.** Coded by whom, against what scheme, to what scale? |
| A9 | "a taxonomy workshop done so 'emotion,' 'trope,' 'track,' and 'high point' mean the same thing" | 01:220, 04:178 | "high point" appears exactly once in the pack and is never defined. "trope" likewise. |
| A10 | "design partners rate the recommendations specific and useful" | 01:222, 03:89, 03:93, 03:213, 04:180 | Who are design partners? Not the client? How many? Contracted how? They appear in Phase 2 exit gates but never in the required-inputs list (03:244-256). |
| A11 | "Hinglish transcription" | 01:146, 04:156, 04:225 | Hindi-English code-mixed speech. Probably fine for the intended audience; flagging because it is used as a risk driver without saying so. |
| A12 | "Closure is the call after that window" | 01:102 | Show cancellation. Inferable from context but the sentence is also ungrammatical — subject lost between "give it ~two weeks" and "Closure is the call." |
| A13 | "delivered into existing rituals" | 04:222 | Presumably recurring meetings. Odd word choice for a business process. |
| A14 | "the league season" | 04:224 | Which league? IPL presumably. Ambiguous. |

### Undefined engineering terms in the *business* documents

| # | Quote | File:Line | Note |
|---|---|---|---|
| A15 | "vector only after measured recall gap on permission-filtered chunks" | 01:127 | Three undefined concepts in one clause, in a document for a non-engineer. |
| A16 | "Immutable bytes + registry rows (hash, version, locator, permissions)" | 01:123 | "Immutable bytes" is engineering idiom. |
| A17 | "OCR/ASR", "entity-resolution candidates, semantic reranking, theme clustering" | 01:146, 01:157 | Acronyms never expanded in docs 01/02. Doc 04:134 spells them out. Inconsistent. |
| A18 | "creative temperature control", "`creative_level` parameter… `factual` \| `balanced` \| `exploratory` \| `highly_exploratory`", "Maps to: model temperature" | 01:158, 01:164-165, 02:215-218 | "Model temperature" is never explained, in a document going to a business principal. |
| A19 | "On 'deterministic LLM'" | 01:161, 04:138 | An internal debate with an unnamed interlocutor. I understand the argument; I do not understand why a business principal is being told about it. |
| A20 | "`HOLD` means unresolved. `UNKNOWN` is never a pass." | 01:205, 02:265 | `HOLD` and `UNKNOWN` are never introduced. Where do these tokens come from? |
| A21 | "probability-shaped output" | 01:201 | Unusual phrasing. I can infer it means "anything that looks like a number that could be read as a probability." |
| A22 | "aggregate parity with real FGD findings; subgroup coverage checks" | 01:277 | Evaluation jargon, undefined. |
| A23 | "tvr", "TVR%", "millions, ordinal_level, sentiment_score" | 02:145, 02:154 | `tvr` never expanded. `ordinal_level` and `sentiment_score` are undefined. Doc 05:173 uses `"unit": "TVR"` — a third variant. |
| A24 | "Row-level policy in the same relational store" | 01:141, 02:200, 04:150 | Row-level security. Undefined, and the mechanism is never specified (see F15). |
| A25 | "Loopback HTTP transport", "Byte-identical replay gate" | 02:57-58 | Jargon in a business doc. |
| A26 | "a lakehouse only on volume evidence" | 04:155 | Used once, never defined. |
| A27 | "MAE/RMSE beats human estimate" | 03:215 | Acronyms never expanded, in the business pack. |

### Opaque identifiers and internal artifact names

| # | Quote | File:Line | Note |
|---|---|---|---|
| A28 | "Owner Adapter Mapping (Frozen v2)", "`owner_adapter` label", "V02, V03, V04, V11, V15, V17" | 02:224-233 | **I cannot tell what a "case" is, what V01–V17 mean, or what "Frozen v2" is a version of.** Six `owner_adapter` labels map to 17 case IDs with no key, no legend, no definition of "adapter." Worst instance of assumed knowledge in the pack. |
| A29 | "Fixture stores ratings as ordinal tokens (`LEVEL_PLACEHOLDER_A`)" | 02:239 | `LEVEL_PLACEHOLDER_A` is literally a placeholder string. A reader sees a token that is obviously not real data and is told it is "fixed encoding of tokens fixture already defines." |
| A30 | "`probability_leak_tokens`", "`out_of_scope_claim_ids`", "`unresolved_scene_ids`", "`pending_alias_resolution`", "`expired_learning_ids`", "`citation_gap`", "`conflicting_evidence: true`" | 02:177-181, 02:243, 02:245 | Internal field names used as if self-explanatory. Not defined anywhere. |
| A31 | "answer cites `LM-FAB-02@v1` and `SC-FAB-102@v2`" | 02:248 | **`SC-FAB-102` matches no identifier convention in the pack.** 05:87 defines scenes as `SCN-<SHOW>-<EPISODE>-<SCENE>` and 05:82 sources as `SRC-<STABLE_ID>`. `SC-` is a fourth shape. "FAB" presumably = fabricated; never stated. |
| A32 | "records `CAUSALITY_UNKNOWN`. Scene Lab's guardrails report `causality: NOT_ESTABLISHED`" | 02:250 | Two different tokens for the same concept, in two different naming styles, on the same line. |
| A33 | "the four adapters constitute the measured slice" | 03:25 | **Contradicts** 02:226-233, which lists six `owner_adapter` labels. |
| A34 | "Source Ledger \| Coverage check passes on settled bytes" | 03:19 | "settled bytes" — **I cannot tell** what this means. |
| A35 | "Internal record, not sealed" | 03:21 | "Sealed" is never defined (also 05:304, 05:334 "sealed baseline evaluation"). |
| A36 | "A sealed baseline evaluation passes its frozen case set" | 05:334 | Is this the same as "the seventeen-case evaluation" in the next paragraph (05:336), or a second evaluation? Ambiguous. |
| A37 | "the existing research harness", "the existing one" | 05:323, 05:254 | The reader is never told an orchestration layer or harness exists. 05:358 mentions "multi-worker orchestration, task dispatch" as a first hint. |
| A38 | "an authoritative local identity layer" | 05:294 | **I cannot tell what this is.** No directory, protocol, or component named. For an on-premises need-to-know system this is a major design element described in one phrase. |
| A39 | "the client by way of Vinay" | 04:189 | The only clue in the pack about who Vinay is, and it tells me Vinay is *not* the client — which makes the `FOR_VINAY` folder label on docs 01–03 ambiguous. |
| A40 | "Seven checker programs named in earlier drafts do not exist" | 03:204 | I have not seen the earlier drafts. I do not know what programs were named. |

---

## B. Places where the document assumes I know something it never told me

1. **01:272 / 04:251** — "The meeting says the proposal does not need one." *Which meeting? When? With whom?* No meeting is ever dated or cited. Same problem at 04:194: "Where the meetings mention specific runtimes."
2. **01:12 / 04:13** — "all named in stakeholder interviews rather than invented here." *Which interviews, with whom, on what dates?* No citations. The entire problem statement rests on sources the reader cannot inspect.
3. **01:18 / 04:19** — "A prior model rated a market-wide hit as a likely failure." *What prior model? Whose?* Never named. 05:310 escalates this to "The earlier vendor's failure."
4. **01:278 / 04:256** — "The legacy scorecard was arithmetically inconsistent and was withdrawn." *What scorecard? Of what?* The reader is told a scoring artifact existed and was wrong, with no referent.
5. **01:225** — "the only way this stays credible with a client who has already been disappointed once." Assumes I know the disappointment history.
6. **02:224-233** — assumes I know the V01–V17 case set, what an "adapter" is, and what "Frozen v2" versions.
7. **02:239** — assumes I know the fixture.
8. **03:25** — "the four adapters", "the byte record" — assumes I know both.
9. **03:204** — "Seven checker programs named in earlier drafts do not exist." Assumes I have read earlier drafts.
10. **03:257** — "Remaining call recordings — a portion of the recorded material has not yet been transcribed." *Whose recordings? Of what calls?* No referent anywhere in the pack.
11. **01:43** — "It keeps the conviction rule."
12. **01:99** — "Katha canvas."
13. **01:152 / 04:129** — "This table answers 'is this just an LLM.'" / "This is the table I would put in front of any technical reviewer." Answers an objection the reader has not raised.
14. **01:197 / 04:162** — "the direct answer to 'the earlier model failed a basic test'." *What basic test?*
15. **01:205 / 02:265** — `HOLD` / `UNKNOWN` grading vocabulary, never introduced.
16. **05:254** — "the design would require rebuilding the orchestration layer rather than reusing the existing one." *Existing what?*
17. **05:323** — "The existing research harness stays outside the product boundary."
18. **05:364** — "Recorded so the dissent is not lost." Assumes I know there is dissent and that someone might lose it.

---

## C. Unnecessary content — internal working notes, process narration, padding

### Doc 01 (business)
- **01:181** — the entire "Graded" paragraph: 13 checks in one ~120-word sentence. Unreadable by construction. Then repeated almost verbatim at 01:201.
- **01:187** — "Scene Lab has no unit test suite of its own, and one defect remains: an annotation that names no episode is counted as kept…" Engineering defect narration in a business document. **Stated four times across the pack** (01:187, 02:270, 03:225, 03:238).
- **01:266** — the Pricing section exists solely to say there is no price, and its second sentence is a confession about a withdrawn number. See D.
- **01:278** — the scorecard sentence. Internal history with no informational value to the reader and negative credibility value.
- **01:161** — "On 'deterministic LLM'" — an internal debate.
- **01:152** — "This table answers 'is this just an LLM.'"
- **01:127, 01:143-145** — the retrieval ladder. A business principal cannot use "Frozen paraphrase set + measured recall improvement + no permission leakage."
- **01:119-129 (§5.2)** — the seven layers, duplicated at 02:16-60 and 04:115-123.
- **01:101-103** — "Workflow Facts" re-lists 01:21-23 nearly verbatim. Internal redundancy inside one document.
- **01:270-280 (§13)** — nine disclaimer bullets, of which three are process narration rather than scope limits.
- **01:286** — "I would treat them that way." First person in a document that has no author line at all.

### Doc 02 (business)
- **02:71-98, 02:111-128, 02:142-159** — three blocks of raw SQL DDL (`CREATE TABLE`, `UUID`, `JSONB`, `TIMESTAMP DEFAULT NOW()`, `REFERENCES source_registry(id)`) in a document addressed to a non-engineer. **This is the single worst audience mismatch in the pack.**
- **02:224-250** — adapter mapping, encodings table, "what the integrated cases prove." Internal test-harness narration with zero decision value for a business reader.
- **02:258-261** — duplicates 01:201 nearly word for word.
- **02:271** — "The coverage check on the source ledger passes on the settled bytes." This is item 3 of a list titled "Known Gaps in Current Freeze" and it is not a gap. Copy/paste error.

### Doc 03 (business)
- **03:19-21** — "Source Ledger", "Spoken-Line Record", "Interview Rules", all status "Internal record." These describe the team's own documentation QA. An outside reader cannot act on any of them. Delete all three rows.
- **03:25** — "The byte record of that slice is retained internally." Meaningless to the reader.
- **03:204** — the "seven checker programs named in earlier drafts do not exist" note. Process narration about earlier drafts, and it tells the reader the document's own gate table refers to software that does not exist.
- **03:197-201** — four instances of "(not a separate program yet)" buried as parentheticals in the permanent-gates table. See E6.
- **03:257** — "Remaining call recordings" in a table titled "Owner/Client Inputs Required (The Real Blockers)". Internal housekeeping presented as a client blocker.
- **03:124-162** — the ASCII dependency diagram duplicates §2's phase tables without adding information.
- **03:166-187 (§4)** — duplicates 01:133-146 and 04:142-156. Third copy of the capability/technique/gate table.
- **03:168-174** — "Company-operational determinism requirements (first-party)" — third copy of 01:21-23 / 02:183-187.
- **03:246-255** — eleven of twelve rows have status "UNKNOWN". A table where every cell says UNKNOWN carries no information.

### Doc 04 (technical)
- **04:129** — "This is the table I would put in front of any technical reviewer." Self-narration.
- **04:144** — the "three stores and no truth" aphorism, duplicated from 01:135.
- **04:109** — "no component enters the product because it is impressive." Rhetoric, slightly condescending.
- **04:229** — the "Over-claiming our own evidence" risk row. A confession in a risk table.
- **04:256** — the scorecard admission.

### Doc 05 (technical)
- **05:310** — the "Why this matters commercially" paragraph. A sales pitch inside an architecture appendix, and it half-indicts an unnamed vendor.
- **05:332** — "This section exists so that no claim in the proposal can be read as stronger than the evidence behind it." Process narration about why the section exists.
- **05:360** — "the fastest way to make a system like this unmaintainable is to let the scaffolding become the product." Editorialising.
- **05:366** — "Recorded so the dissent is not lost." The section below it is valuable; this preamble is not.

---

## D. Admissions of internal failure, confessions, apologies, process explanations

1. **01:266** — "Any earlier cost figure produced inside this project was withdrawn as an unsourced assumption and is not reintroduced here." **A confession that a prior number was unsourced.** No apology, but it is an admission of internal error.
2. **01:278 / 04:256** — "The legacy scorecard was arithmetically inconsistent and was withdrawn." **A confession of an arithmetic error**, with no explanation of what the scorecard scored. An outside reader will wonder what else was arithmetically inconsistent.
3. **04:229** — "**Over-claiming our own evidence** | The failure mode of this project's own documentation | Unbuilt work is stated as unbuilt; no pass rate is reported for anything ungraded…" **This is literally a confession, in a risk table, about the team's own documentation.** An outside firm does not need this; it only raises the question of what else was over-claimed.
4. **03:204** — "Seven checker programs named in earlier drafts do not exist. They are future interfaces, to be taken out of the adapters once real-data work begins." **An admission that earlier drafts described software that does not exist.**
5. **03:35** — "The evaluation set has not yet been read independently by someone who did not write it." **Admission that the eval is self-authored and self-graded.** Stated three times (03:35, 04:170, 05:338).
6. **03:16** — "Built, mid-refactor, no unit test suite." **Admission that the core module is mid-refactor.**
7. **03:21** — "Internal record, not sealed." Admission of incomplete process.
8. **03:64** — "interface not yet built."
9. **03:197-201** — "(not a separate program yet)" ×4. **Admission that four of six permanent gates have no enforcement.**
10. **03:225 / 03:238 / 01:187 / 02:270** — the Scene Lab defect, stated four times.
11. **03:257** — "a portion of the recorded material has not yet been transcribed." Admission of incomplete work, placed in a client-facing blocker list.
12. **04:170 / 05:338** — "The grader checks the answer objects the system emits; it does not inspect the internals of how they were produced." **Admission of shallow verification**, and it applies to the module with no unit tests.
13. **05:338** — "this evaluation is not a substitute for an independent review of the system by someone who did not build it."
14. **01:225** — "That is the only way this stays credible with a client who has already been disappointed once." Admission about the client's history, used as a rhetorical justification.
15. **05:310** — "nobody had pre-agreed what correct looked like, so a market-wide hit could be scored as a likely failure and still be delivered." An indictment of the prior vendor's process and implicitly of the client's procurement.
16. **05:372** — "Run is unglamorous, and Create carries the leadership ambition." **An admission about internal politics and the client's ambition. This sentence should never leave the building.**
17. **05:374** — "If the client's real data turns out to have no usable scene identifiers or timecodes, Scene Lab's value collapses." **An admission that the core module's value is contingent, in the final line of the document.**

Note the asymmetry: the pack contains 17 admissions and zero statements of what the team has actually proven to a third party.

---

## E. Business documents (01, 02, 03): would a non-engineer principal follow it?

### What is being proposed — mostly yes
01:10-25 is the best writing in the pack. The problem statement is concrete, the three defects are specific, and the "operating reality" bullets (300–350 episodes, Saturday–Friday week, specials get renamed) are the kind of detail that makes a business reader trust the author. The three-pools table (01:86-90) is clear. §3 "The First Slice, Precisely" is followable.

### What it costs them — **no**
- There is no price, no day count, no team size, no duration, no hardware cost, no run cost, anywhere.
- 01:264-266 refuses to provide any, and frames the refusal as a withdrawal of a prior unsourced figure rather than as a commercial posture.
- 03:54 — "**Duration:** Not time-bound — evidence-gated only." Technically honest, commercially useless.
- The asymmetry is stark and a business principal will feel it: the pack is exhaustive about what the client must supply (10 inputs at 01:233-242, 12 at 03:244-257) and silent about what the client must pay. From the principal's seat this reads as "they have thought a lot and will tell us the number later" — which is a legitimate position for an early technical proposal, but the pack never states it *as* a position.

### What they must decide — partially
01:248-260 lists nine open decisions, and item 9 is "Commercial terms and price — open." So the decision list includes a decision the document refuses to inform. The principal can see the shape of the ask but cannot prioritise, because nothing is costed, sequenced in time, or traded off against anything.

### Where it loses them, specifically

1. **01:119-129 (§5.2) and 01:133-146 (§6)** — "vector only after measured recall gap on permission-filtered chunks", "Frozen paraphrase set + measured recall improvement + no permission leakage", "graph projection only on evidence." Lost.
2. **01:150-166 (§7)** — `creative_level`, "model temperature", "Post-filter evidence only; schema-constrained output; citation verification; abstention on mismatch; model/prompt hash logged." Lost.
3. **01:181** — one 120-word sentence listing 13 checks. Lost.
4. **01:187** — the Scene Lab defect. Lost, and it also reads as "the thing they built has a bug" with no framing of how much it matters.
5. **Doc 02 in its entirety.** A business principal opens it, sees the ASCII box diagram at 02:16-60, then `CREATE TABLE entity (id UUID PRIMARY KEY, type TEXT NOT NULL, …)` at 02:73, and stops. This document is not written for this reader. It should not be sent to this reader.
6. **03:193-204** — the permanent-gates table. "Zero permission leakage | No answer cites a source the requester cannot access | Check over sampled answers (not a separate program yet)". A principal will correctly conclude the security claim is unverified. **This is the most self-damaging table in the pack** — not because the honesty is wrong, but because the phrasing buries a material caveat in a parenthetical while the row label reads as an absolute guarantee.
7. **03:206-215** — "RMSE vs focus-group ≤ threshold (threshold to be agreed)", "MAE/RMSE beats human estimate on hit-test set." Lost, and reads as unfalsifiable.
8. **03:19-21** — "Spoken-Line Record | Lines in documentation verified against recordings | Internal record." The principal has no idea what this is and will wonder why it is in a document about their shows.
9. **03:257** — "Remaining call recordings — a portion of the recorded material has not yet been transcribed." They will ask which recordings. Nothing in the pack answers.
10. **01:99** — "Katha canvas and character canvas." No gloss.
11. **01:43** — "conviction rule." No gloss.
12. **01:80** — "They are named in Section 6 as later options with their own gates." **Section 6 of doc 01 is "Databases and Retrieval, Per Capability" (01:133) and contains none of them.** The seven excluded components (idea bank, story doctor, story room, audience simulator, movie reckoner, adaptation advisor, production sentinel) are *never described anywhere in doc 01*. The principal is told seven named things exist, are excluded, and are documented in a section that does not document them. Broken cross-reference.
13. **No author, no company, no addressee line** on docs 01–03. Doc 04 has "Prepared by: Srujan." A business document with no author is not a professional artifact.

### Inconsistency that will undermine trust on re-read
01:174-177 presents Scene Lab positively ("aligns a minute with a scene. The same rows in a different order produce the same result"). 03:16 presents the same module as "Built, mid-refactor, no unit test suite." Same pack, same reader, two different characterisations. The principal will notice.

---

## F. Technical documents (04, 05): buildable, or hand-waving?

Doc 05 is genuinely above the median for a design document. The identifier table (§3), the record contracts (§4), the alignment rules written as testable statements (§5), the fixed failure→outcome mapping (§6), the build/buy table (§11), the kill criteria (§7) and "What would change my mind" (§15) are real specification, not posture. A senior engineer could build the record layer, the ledger state machine, the permission filter, and the abstention mapping from doc 05 alone.

It is **not** buildable end-to-end. Specific gaps, in rough order of severity:

### F1. The core join is underspecified, and the two metric schemas contradict each other
- 05:171-174 metric observation: `series_id, show_id, episode_id, minute_start, minute_end, market, segment, metric_name, metric_value, unit, source_id, source_version`
- 02:143-159 metric_observation: `metric_type, show_id, episode_id, scene_id, market, segment, period_start, period_end, value, unit, source_id, source_version, ingestion_batch_id, created_at`

Different field names (`metric_type` vs `metric_name`, `value` vs `metric_value`), different time representation (`period_start`/`period_end` timestamps vs `minute_start`/`minute_end` integers), one has `scene_id` and `ingestion_batch_id`, the other has `series_id`. No mapping given. Two different tables.

### F2. `broadcast_at` and `observed_at` do not exist in any record contract
05:203 rule 1: "Minute offset is `observed_at − broadcast_at`, both carrying an explicit timezone or offset." No record in §4 carries either field. The scene contract (05:126) has `start_tc`/`end_tc` as `00:12:30:00`. The metric observation has integer minutes. So the aligner must convert integer minutes → wall-clock timestamps → timecode, and that conversion is specified nowhere. **This is the project's self-declared hardest problem (05:201) and its central conversion is a hole.**

### F3. Frame rate and timecode format unspecified
`00:12:30:00` has a fourth field (frames). No frame rate. No drop/non-drop. No mention anywhere in 1,489 lines.

### F4. Canonical timezone unspecified
05:203 requires "explicit timezone or offset"; 05:207 says a naive timestamp is an unresolved join. The canonical zone is never stated. Trivial for IST, but it must be written down.

### F5. The canonical identifier convention is not implemented, and the pack admits it
05:87 defines `SCN-<SHOW>-<EPISODE>-<SCENE>`. 05:95 then says "Existing fixtures carry their own frozen identifiers. The integration adapter preserves those exactly rather than rewriting them to the shape convention." 02:248 shows three shapes in one sentence: `SCN-FAB-02`, `LM-FAB-02@v1`, `SC-FAB-102@v2`. None conforms. A senior engineer will ask which is canonical and the pack has no answer.

### F6. `ALIGN-<DATASET>-<CONTENT_HASH>` cannot key a config-dependent digest
05:91 says "Same content and config must reproduce the digest." 05:210 says "The output digest covers normalised inputs, config and output." The identifier contains only the content hash. Same content + different config collide on the key.

### F7. The answer object cannot express a span — the central guarantee is unspecified at field level
05:184: `"citations": ["SRC-...@v1"]` — flat source-version strings. But 05:165 requires support and counter-evidence to "resolve to a source identifier, version and locator", and 05:84 defines `SPAN-<STABLE_ID>` as a source span. The answer has no span or locator field, and `support`/`counterevidence` (05:185) have no schema at all. **The mechanism that enforces "evidence before answer" is not specified.**

### F8. No model/prompt hash field in the answer provenance
04:135 and 05:72 both require "model and prompt hash logged." 05:190 provenance has `input_hashes`, `config_hash`, `replay_digest` only.

### F9. The `confidence` contradiction
05:149-150 puts a `confidence` block on the claim with `type` and `level`. 03:198 bans "confidence figure" in output. 04:90 says feedback never mutates "confidence." 05:164 says "there is no `probability` field to populate, deliberately" — `confidence.level` is a confidence field by another name. Neither `type` nor `level` enums are given. Whether claim confidence ever surfaces in an answer is unspecified.

### F10. Learning status enum differs across documents
- 02:123 — `proposed | human_confirmed | expired | superseded` (4 states)
- 04:82 — proposed, human-confirmed, challenged, rejected, expired, superseded (6)
- 05:274-281 — PROPOSED, HUMAN_CONFIRMED, SUPERSEDED, CHALLENGED, EXPIRED, REJECTED (6)

02's DDL has no `challenged` or `rejected` and no `reason` column, though 05:284 requires "authorised human, reason required" for both. The doc-02 schema cannot express two of the six states.

### F11. `clarification` is an outcome with no enum value
05:233 — "Ambiguous request | Clarification | A silent assumption of intent." The answer enum at 05:183 has nine values; none is `clarification`.

### F12. Two different vocabularies for the same three concepts
Claim (05:145): `"outcome": "worked|not_worked|mixed"`. Answer (05:183): `evidence_worked|evidence_not_worked|evidence_mixed`. No mapping stated.

### F13. Permission levels never enumerated; `permission` and `required_role` overlap
05:154 has both `"permission": "internal"` and `"required_role": null` on the same claim, with no precedence rule. §9 (05:292-298) describes the model but never lists the levels; 05:298 defers them to "future real-data levels." Doc 02's `learning` table has no permission column and no permission table at all, despite 04:118 listing "permissions" as a canonical model table.

### F14. Identity is hand-waved
05:294 — "Roles are explicit inputs from an authoritative local identity layer." For an on-premises, need-to-know, row-level-secured system that includes finance and deal material, identity (directory, protocol, session, revocation, break-glass) is a major design element and gets one sentence.

### F15. The row-level-security requirement is stated as a guarantee but never examined as a constraint
01:141, 02:200, 04:150 all assert "row-level policy in the same relational store… in the same transaction, not in application code after the fact." 05:319 then says relational storage is "Buy or partner, provider-neutral." The entire permission guarantee depends on the chosen RDBMS implementing RLS that the planner honours for the query in question. The doc never notes this constrains vendor choice — and the selection gate for the relational store (03:181) is **G0.1, the rights-and-consent legal gate**, not a technical one.

### F16. Full-text search "in the same step" as the permission filter is asserted three times and never tested
01:143, 03:182, 04:152. Most RDBMS full-text indexes cannot apply RLS to index scans in the same step. This is the hardest single technical claim in the pack and it is never examined.

### F17. Scene Lab has no tests, is mid-refactor, and its only positive alignment evidence is "aligns two"
- 03:16 — "Built, mid-refactor, no unit test suite"
- 03:65 — "alignment exercised through its adapter" (i.e. not tested directly)
- 04:170 / 05:338 — "The grader checks the answer objects… it does not inspect the internals of how they were produced"
- 05:212 — the only alignment result in the pack: "the aligner takes eight scenes, aligns two, and abstains on six" **on a fixture the team designed to be defective**

There is no accuracy figure on a well-formed fixture anywhere. For a system whose core claim is scene-level attribution, the only positive evidence is two aligned scenes.

### F18. Ordinal ratings are numerically encoded by sort order
02:239 — "Distinct tokens encoded in sorted order as `1.0, 2.0, ...`" with the safety note "Fixed encoding of tokens fixture already defines; no new rating value." Sorted order of ordinal labels does not imply an interval scale. If these values are ever aggregated (02:176 "Metric Aggregation"), means over them are meaningless. No guard is stated. A senior engineer will flag this on sight.

### F19. "17 of 17 pass" is not falsifiable from the pack
04:166-168, 05:306, 05:336. The assertions were written by the same party that wrote the system (03:35 admits no independent reader). The grader does not inspect internals (04:170). And 01:275 says "It does not claim a pass rate for the frozen cases that were not graded" — which implies some frozen cases were *not* graded, and the pack never states the total. The reader cannot tell whether 17/17 means 17 of 17 or 17 of 23.

### F20. The retrieval gate has no baseline
01:143 / 04:152 gate vector on "a paraphrased query set shows a measured recall gap." 03:231 — "Lexical recall baseline | Not started." So the central retrieval decision has no baseline and the paraphrase set does not exist. Fine as a gate; but Phase 1's exit gate (03:70-75) does not include measuring it, while Phase 2 step 2.2 depends on it.

### F21. No volume, latency, concurrency or availability numbers anywhere
350 episodes × ~30 scenes × minute ratings × markets × segments is plausibly 10^7–10^8 rows per show. Never estimated. 04:155 mentions "a lakehouse only on volume evidence" while 04:240 lists volume as an open decision. The design commits to relational-first without a back-of-envelope.

### F22. The abstention rate has no upper bound
01:221, 04:179, 03:73 — "the abstention rate is acceptable to them." Acceptable to the reviewer. A system that abstains on 90% of questions passes its own gate. 03:210 even presents the absence of a numeric gate as a virtue: "no numeric coverage gate invented." **The gate is unfalsifiable by construction and the pack presents that as rigor.**

### F23. "Design partners" appear in exit gates but nowhere in the inputs list
03:89, 03:93, 03:213, 01:222, 04:180. Phase 2 cannot start without them; they are not among the 12 required inputs (03:244-257).

### F24. `replay_digest` input set unspecified
05:190 `replay_digest`; 05:210 "covers normalised inputs, config and output." Does it include the answer's free-text `rationale`? If yes, a wording change breaks byte-identical replay. If no, what is "output"? Unspecified.

### F25. `rationale` and `limits` are free text in a system whose premise is typed, checkable output
05:188-189. 05:71 requires a "forbidden-language scan" to catch causal sentences and probability-shaped text — **and no mechanism is specified.** Regex list? Classifier? Deterministic template? Nothing. A senior engineer will ask immediately. And if `rationale` is free text, byte-identical replay is only as stable as string formatting.

### F26. No rights table; no retention design for the audit log
05:113 requires `rights_id` on every source; 04:118 lists "rights assertions" as a canonical table. Neither doc 02's schema nor doc 05's contracts contain a rights table or a rights record. 01:234 requires "retention" to be agreed — retention of what, including the append-only audit log? 01:142 says "History is the product" and 05:352 says "No destructive rollback or source deletion is authorised by this design." The store grows without bound and nothing addresses it.

### F27. No backup, restore, disaster recovery, or migration story
05:319 lists "backup and restore" as a vendor acceptance gate. There is no RPO/RTO, no migration plan, no design for it.

### F28. Multi-market / multi-tenancy unaddressed
`market` is a field (05:173, 02:149). Whether one deployment serves multiple markets, whether markets are separate permission domains, and whether one `show` entity spans markets is never stated.

---

## G. Overall verdict

**Not sendable as-is.** Doc 05 is close to sendable with targeted fixes. Docs 01 and 04 are sendable after cuts. **Doc 02 is not sendable to its stated recipient in any form** — it is a database schema and a test-harness report addressed to a business principal. Doc 03 needs a rewrite of §5.1 and the removal of internal artifacts.

### Must fix before sending — blocking

1. **Do not send doc 02 to Vinay.** Either strip the three SQL blocks (02:71-98, 02:111-128, 02:142-159), the diagram (02:16-60), and the adapter/case sections (02:224-250) and reduce it to a two-page architecture summary, or keep it as an internal artifact. As written it will read as "they sent me their database schema."
2. **Fix 01:80** — "They are named in Section 6" points at the wrong section, and the seven excluded components are described nowhere in doc 01. Either add a short list or cut the sentence.
3. **Fix the 03:76 vs 03:221/225 contradiction.** Scene Lab unit tests are "recommended before G1" at 03:76 and 03:142, and "Before Phase 1 Can Start (Blocking)" at 03:225. A reader cannot tell which is true.
4. **Fix 03:25** — "the four adapters" vs six `owner_adapter` labels at 02:226-233.
5. **Reconcile the learning status enum** — 4 states (02:123) vs 6 (04:82, 05:274-281). Pick six; fix doc 02's DDL; add the `reason` column 05:284 requires.
6. **Reconcile the metric observation schemas** — 02:143-159 vs 05:171-174 are two different tables.
7. **Resolve the `confidence` contradiction** — banned in output (03:198), present on the claim (05:149-150).
8. **Define "track."** It is an enum value in the schema the engineers must implement (05:144), a scope value (01:62), and the most-used undefined term in the pack.
9. **Delete 03:19-21** (Source Ledger / Spoken-Line Record / Interview Rules). Internal documentation-QA artifacts.
10. **Delete 03:257** (remaining call recordings) from a table titled "Owner/Client Inputs Required."
11. **Rewrite 03:193-204.** Four of six permanent gates have no enforcement and the caveat is buried in parentheses under labels that read as absolute guarantees. State it as a headline: "these six properties are asserted by the architecture and spot-checked on sampled answers; automated enforcement is Phase 1 work." That is survivable. The current form is not.
12. **Delete 04:229** (the "Over-claiming our own evidence" risk row) and **01:278 / 04:256** (the scorecard arithmetic admission) and the second sentence of **01:266**. These are confessions about the team's own process that inform no one and invite questions the pack cannot answer.
13. **Delete 03:204** (the "seven checker programs named in earlier drafts do not exist" note).
14. **Delete 05:372** — "Run is unglamorous, and Create carries the leadership ambition."
15. **Delete or rewrite 05:310.** Half-indicting an unnamed "earlier vendor" in an architecture appendix is the worst of both options: either name them or drop the paragraph.
16. **Add an author/addressee block to docs 01–03.** Doc 04 has "Prepared by: Srujan"; the business docs have nothing. A document going to a principal with no author, no company and no "prepared for" line is not a professional artifact.
17. **State who Vinay is, or remove the references.** 04:189 is the only clue and it establishes that Vinay is not the client, which makes the `FOR_VINAY` label on docs 01–03 ambiguous.

### Should fix — quality

18. **Split 01:181.** 13 checks in one 120-word sentence.
19. **Remove the duplication.** Across 1,489 lines, roughly a third is repeated: the Scene Lab defect ×4, the seven layers ×3, the capability/technique/gate table ×3, the weekly-cycle/rename/300-350 block ×3, the 17-case enumeration ×3. The contradictions live in the variations.
20. **Rewrite 01:§5.2, §6, §7 for a business reader, or cut them.** `creative_level`, model temperature, vector recall gaps, permission-filtered chunks.
21. **Make the price posture a posture, not a withdrawal.** "Pricing follows scope; here is what drives it" is a different message from "there is no price and an earlier figure was withdrawn as unsourced."
22. **Add a Phase 0 duration estimate, or state explicitly why none is possible and what input would unlock one.** 03:54 "Not time-bound — evidence-gated only" is honest and commercially useless.
23. **Bound the abstention rate, or state that it is unbounded and why.** Currently a 90%-abstaining system passes its own gate.
24. **Name an owner and a date for setting the two "threshold to be agreed" values** (03:213, 03:214), and specify the margin by which a back-test must beat the human estimate (03:215).
25. **Add `broadcast_at`/`observed_at` to the record contracts and specify the minute↔timestamp↔timecode conversion** (05:§4, §5). This is the core join.
26. **Specify frame rate and canonical timezone.**
27. **Add `clarification` to the answer outcome enum** (05:183).
28. **Specify the forbidden-language scan mechanism** (05:71).
29. **Specify the locator type enum and the span↔locator relationship** (05:84, 05:114, 05:165).
30. **Reconcile `TVR` (05:173) / `TVR%` (02:154) / `tvr` (02:145)**, and `CAUSALITY_UNKNOWN` / `causality: NOT_ESTABLISHED` (02:250, same line).
31. **Fix 02:271** — item 3 of "Known Gaps in Current Freeze" is not a gap.
32. **Fix 02:133** — "Counter-evidence is mandatory field" (grammar).
33. **Fix 05:368** — "next season" contradicts the 300–350-episodes-not-seasons premise stated at 01:21, 02:186, 03:172.
34. **Add a glossary to each pack.** Cheap, and it closes roughly a third of section A.
35. **Harmonise 01:174-177 with 03:16.** Doc 01 presents Scene Lab positively; doc 03 calls it mid-refactor with no tests. Same reader, same pack.

### One thing worth saying plainly
The pack's honesty is real and mostly well-placed — the abstention design, the frozen-before-scoring discipline, the kill criteria, and 05:15 ("Complexity is admitted by evidence, not by taste") are the strongest things in it. But the honesty is currently *undirected*. It is aimed at the team's own past mistakes rather than at the reader's decisions, and it is not paired with any externally verifiable result. The result is a pack that is simultaneously the most self-critical and the least externally convincing document set I have read: 17 admissions, zero third-party evidence, no price, no timeline, no independent review, and a core module that is mid-refactor with no unit tests and one documented positive result of two aligned scenes out of eight deliberately broken ones.

Cut the confessions, keep the boundaries, add the missing join specification, and put a number on the table. Then it sends.
