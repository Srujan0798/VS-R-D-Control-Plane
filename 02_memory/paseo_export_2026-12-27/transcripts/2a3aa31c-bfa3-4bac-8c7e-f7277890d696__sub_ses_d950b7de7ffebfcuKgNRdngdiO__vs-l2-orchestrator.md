# Paseo transcript — VS-L2-ORCHESTRATOR

- agent_id: `2a3aa31c-bfa3-4bac-8c7e-f7277890d696`
- subagent_id: `ses_d950b7de7ffebfcuKgNRdngdiO`
- epoch: `54e8acbb-3c1d-4412-b607-118957ae78ca`  scope_id: `477`
- provider: `hermes`  model: `nous:upstage/solar-mini-4-5:free`
- cwd: `/Users/srujansai/Desktop/VS R&D CP`
- created: `2026-12-04T14:20:30.045Z`  archived: `None`
- exported_at: `2026-12-27T09:06:55.965021+00:00`
- note: tool-call payloads are summarised (file reads and command output are reproducible from disk); messages, reasoning and agent prompts are verbatim.


### USER  2026-12-12T15:52:18.745Z
You are a subagent spawned by another session.
You are a principal engineer with 35 years of experience. You have built production systems at scale, you have reviewed hundreds of architecture documents, and you have no patience for documents written by people who do not understand what they are building. You have NEVER seen this project before.

Read these two files completely and cold. Do not open any other file. Do not explore the repository.

1. /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/01_Technical_Proposal.md
2. /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/02_Architecture_Appendix.md

These are being sent to a team of senior engineers at a client company. If they are weak, the sender loses the engagement.

Be ruthless. Answer each of these with exact quotes and line numbers:

A. Does this read like it was written by someone who has actually built systems, or by someone assembling plausible-sounding architecture language? Quote the specific passages that give it away either way.

B. List EVERY piece of internal vocabulary, invented jargon, or coined product name that an outside engineer would not immediately understand. Quote it, give the line, and say whether it is defined anywhere in the documents.

C. List every place where the document uses AI-generated filler — sentences that sound impressive but carry no information, hedges that commit to nothing, or padding. Quote them.

D. Is the architecture genuinely specified? Could you build from this? Name the specific gaps: missing data models, unspecified failure handling, undefined interfaces, hand-waved performance, absent security detail.

E. Are the claims honest? Where does it overstate what has been built, or state something it cannot possibly know? Quote it.

F. Is anything self-congratulatory, defensive, or apologetic? Anything that reads as the author explaining their own process rather than the system? Quote it.

G. What is the single worst thing in these two documents?

H. Verdict: would you send this to a client engineering team as-is? If not, list exactly what must be fixed.

Do not be kind. Do not pad with praise. I need every problem. Report only — do not edit any file.

### ASSISTANT  2026-12-12T15:52:20.889Z
I'll read both documents completely and cold, then report.

### TOOL read [completed]  2026-12-12T15:52:18.766Z
{"filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/01_Technical_Proposal.md"}

```json
{"type": "read", "filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/01_Technical_Proposal.md", "content": "Read file /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/01_Technical_Proposal.md, lines 1-270\n1: # Technical proposal — one governed memory for creative decisions\n2: \n3: **Prepared by:** Srujan\n4: **Date:** 12 December 20 …[truncated]
```

### TOOL read [completed]  2026-12-12T15:52:18.766Z
{"filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/02_Architecture_Appendix.md"}

```json
{"type": "read", "filePath": "/Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/02_Architecture_Appendix.md", "content": "Read file /Users/srujansai/Desktop/Media Second Brain/P05_SEND_NOW/FOR_TECHNICAL_TEAM/02_Architecture_Appendix.md, lines 1-374\n1: # Architecture appendix\n2: \n3: **Companion to:** the technical proposal\n4: **Date:** 12 December 2026\n5: **Status:**  …[truncated]
```

### REASONING  2026-12-12T15:56:57.981Z
Let me analyze these two documents thoroughly. I have both documents read completely. Now I need to answer each question with exact quotes and line numbers.

Let me be careful and systematic. I have no prior knowledge of this project. Let me go through.

Document 1: 01_Technical_Proposal.md, 270 lines.
Document 2: 02_Architecture_Appendix.md, 374 lines.

**A. Does this read like someone who has built systems?**

Evidence FOR real building experience:
- Line 74-78: scene intervals half-open, minute belongs by start offset only. That's a real, specific engineering decision that only someone who has debugged this would write. "an open-ended scene never absorbs the minutes that follow it" — this is the kind of bug you only write a rule for after you've been bitten.
- Line 76: "shuffling the input rows produces the same output bytes" — reproducibility test.
- Line 77: "a missing scene or episode identifier becomes an unresolved sentinel, never an invented identity"
- Appendix line 205: "An open-ended scene means minutes at or after its start are unassigned, with a reported join gap. They are never attached to the previous scene or to the end of the episode." — specific, real.
- Appendix line 212: "the aligner takes eight scenes, aligns two, and abstains on six with named defect codes — an undeclared episode, an inferred episode window, and a conflict between minute index and timecode. Abstaining on three quarters of a defective fixture is the correct outcome." — this is a genuinely honest and specific statement. A real builder reports a 25% alignment rate on a defective fixture and calls it correct.
- Line 135: mapping_confidence qualitative, "A numeric confidence on a parsed timecode is exactly the false precision this design forbids." (appendix line 135). Good.
- Appendix line 304: "Derived checks are recomputed from the fixture at grade time rather than trusted from the candidate — the expected canonical row order, the out-of-scope claim set, the expired claim set, the resolved conflict group and the probability-leak token list are all recomputed, never read from the output under test." — this is a real anti-gaming detail. Someone who has actually caught a grader trusting its own output.
- Appendix line 288: "The Show Memory test suite includes an agent-attempted approval that must be refused and leave the claim proposed; that test passes."
- Line 209-212: "the shadowed row stays visible" on duplicate resolution. Real.
- Appendix line 350: "A failed index rebuild is reconstructed from canonical relational state. The index is never the truth." — battle-scarred.
- Appendix line 296: "the denial message must not identify the restricted record, its title, excerpt, hash, locator or count" — specific side-channel awareness. Actually this is somewhat standard security knowledge but the enumeration is good.
- Appendix line 295: "Filtering happens before retrieval and before any existence-sensitive count." — knows the count side-channel.

Evidence AGAINST / assembled:
- The vast majority of the document is a rhetorical stance, not a design. The "governed" four properties, the three stores, the seven layers — these are taxonomy, not architecture. Line 115: "Seven layers. Each has one job and a defined failure behaviour." But the failure behaviours are never actually defined for each layer in that section — the section lists one-liners and no failure behaviour is stated per layer. That's a claim immediately contradicted by the content beneath it. That's a strong tell.
- Line 41: "One memory." / "the three pools are lenses over that memory" — metaphor, not mechanism.
- The whole thing is written as a position paper / argument, not a specification. Section 7 "Who owns what" is an ownership matrix of *responsibilities* — good — but it is not an interface.
- Repeated rhetorical devices: "That is the whole of it." (line 148), "History is the product." (line 157), "The index is never the truth." (appendix 350), "A system that silently filled those scenes would be producing fiction." (appendix 212). These are aphorisms. One or two are earned. Nine of them is a style, and it's a persuasive style, not a specifying style.
- "It climbs a fixed ladder and stops at the first rung that answers the question" (line 146) — but no acceptance criterion for "answers the question" is ever given. The ladder's stop condition is undefined. This is the central mechanism of the retrieval design and it has no definition.
- Line 144: "The system does not use a heavyweight retrieval-augmented-generation pipeline, and it does not reuse an evaluation harness built for a different problem." — the second half is a defensive jab at an unnamed prior thing. An outside engineer reads this and asks "what harness? what are you talking about?"
- "Scene Lab", "Show Memory", "Ask the Brain", "Show Pulse", "Movie reckoner", "Story doctor", "Story room", "Adaptation advisor", "Production sentinel", "Idea bank", "Audience simulator" — eleven coined product names in a document that says it's a technical proposal. That's a marketing artifact.
- "Show DNA" — never defined. Line 15 uses it, line 104 uses it, line 213 uses it. Never defined anywhere in either document. That's a client-side term presumably, but for an outside engineer it's opaque.

**B. Internal vocabulary / invented jargon.**

Let me enumerate carefully with line numbers:

Doc 1:
- "Show DNA" — line 15, line 104, line 213. Not defined anywhere. Capitalised as if a defined entity. No definition in either doc.
- "arc lessons" line 15 — undefined.
- "Scene Lab" — line 66, 68. Named as a component; the heading "Scene Lab — deterministic ingestion" gives a functional gloss but no definition of the boundary. Arguably self-defining by its description. I'd call it defined-by-description but a coined product name.
- "Show Memory" — line 66, 80, 82; appendix line 33, 288, 334. Coined. Glossed at line 82. But it's also the name of the first slice AND the name of a module AND the name of a store (appendix line 33 shows "[Show Memory + ledger]" as a component). Three different referents for one name. That is a real defect.
- "Ask the Brain" — line 84. Coined product name. Never defined beyond the heading gloss. And it's the most consumer-marketing-sounding name in a document going to senior engineers.
- "the learning ledger" — line 88, 50, 57. Defined at 57 in the table. OK, but "ledger" is doing metaphor work.
- "Content graph" line 56 — defined in table.
- "Metric store" line 58 — defined.
- "Run / Create / Invest" — lines 29-33, defined in table. But these are the client's or author's invented pool names. "value pools" (line 27) is consulting jargon.
- "governed" / "governed memory" — lines 39, 41, 43, 80, 92. Defined at 43-48 as four properties. Actually reasonably defined. Though "governed" is doing a lot of brand work.
- "movie reckoner" line 92, 107 — coined, never defined, only a six-word gloss in the table ("Longevity and regional-fit estimates"). "Reckoner" is a bizarre word for a client deliverable.
- "story doctor" line 92, 103 — coined, glossed.
- "story room" line 92, 104 — coined, glossed.
- "audience simulator" line 92, 105 — coined, glossed.
- "adaptation advisor" line 92, 107 — coined, glossed.
- "production sentinel" line 92, 107 — coined, glossed.
- "idea bank" line 92, 102 — coined, glossed.
- "Show Pulse" line 106 — coined, glossed. Named with a capital P like a shipping product but listed under "gated options rather than promises".
- "hit-test set" line 215 — undefined. What is a hit test set? Presumably a set of shows with known outcomes. It's a coined term with no definition, and it's a required input (item 8). An outside engineer cannot deliver this because it's not defined.
- "pre-pitch filter criteria" line 213 — undefined client-side term.
- "emotion taxonomy" line 213, "emotion tags" line 56, appendix line 127 — undefined; appendix 184 in doc1 says a taxonomy workshop is needed so "emotion", "trope", "track" and "high point" mean the same thing. So the doc itself admits these terms are not yet defined. Good honesty, but it means the data model (appendix 4.2 scene has `emotion_tags`, `trope_tags`) depends on an undefined vocabulary. That's a spec gap, not just a vocabulary gap.
- "high point" — doc1 line 184. Never defined, never appears in any schema. It is named as a term that must be agreed but it appears nowhere in the record contracts. So a required taxonomy term has no home in the data model.
- "track" — doc1 line 32, 103, 184; appendix line 144 "decision_area": "story|track|making". "Track" is TV/film production jargon (a storyline track). Never defined. An outside engineer reading `decision_area: "track"` has no idea what that means.
- "making" — appendix line 144. `"decision_area": "story|track|making"`. "Making" is not a word an engineer would parse. Undefined. This is the single most opaque enum in the documents.
- "TVR" — appendix line 173 `"unit": "TVR"`. Never expanded. TV rating presumably. Never defined.
- "fabricated" origin / "public_synthetic" confidentiality — appendix lines 109-110. Self-evident-ish but these are coined enum values.
- "replay digest" — doc1 line 119, appendix line 37, 210, 190. Used repeatedly. Defined only by implication (appendix 210: "The output digest covers normalised inputs, config and output"). The digest algorithm is never specified. What canonicalisation? What hash? Over what serialisation? This is load-bearing for the "byte-identical replay" claim and it's unspecified.
- "unresolved sentinel" — doc1 line 77, appendix line 87. Never defined. What is the sentinel value? `SCN-...` with what? Null? A magic string? Undefined. And "A missing identifier becomes an unresolved sentinel, never a generated identity" (appendix 87) — but the Scene record in appendix 4.2 has `scene_id: "SCN-..."` as a required-looking field. So how does a sentinel scene have a scene_id? Contradiction with no resolution.
- "alignment record" — doc1 line 70. Defined by the sentence following. OK.
- "defect record" — doc1 line 117, appendix line 36, 269. Never defined. No schema. What fields? Where does it live? The defect codes are named in appendix 212 ("an undeclared episode, an inferred episode window, and a conflict between minute index and timecode") but there's no enum, no schema, no code list.
- "named abstentions" — doc1 line 86. The abstention names are given in appendix 183 enum. OK, defined there.
- "frozen test set" / "frozen requirement" / "frozen paraphrase set" / "frozen multi-hop set" / "frozen case set" — doc1 109, 159, 160, appendix 218, 223, 224, 246, 248, 304, 306. "Frozen" is the single most-repeated word across both documents. It is used at least 12 times and never once defined as a mechanism. What does freezing mean operationally? Hash file? Read-only directory? Signed? The only concrete hint is appendix 304: "The verifier refuses to grade if any frozen or sealed hash has changed." And "sealed" is a second undefined term (appendix 334 "A sealed baseline evaluation"). Two words for the same concept, neither defined.
- "the existing research harness" — appendix 323, 358. Never named, never described. The client is being told the architecture reuses an existing orchestration layer and that a kill condition is "the design would require rebuilding the orchestration layer rather than reusing the existing one" (appendix 254) — and the client has no idea what that layer is. This is a hard dependency on an undisclosed artifact.
- "control plane" — appendix 74, 356. Used as if known.
- "Vajrastra" / "South" / "Hack7" — not present, good, nothing to flag there.
- "Vinay" — doc1 line 195. A named individual introduced with no role. "the no-third-party constraint comes from the client by way of Vinay." An outside reader asks: who is Vinay, and why is a client's privacy constraint sourced through an unnamed intermediary? That's a provenance weakness in a privacy claim.
- "the earlier model" / "the earlier vendor" / "a prior model" / "the earlier system" — doc1 lines 19, 168, 228, 262; appendix 310. Five references to an unnamed failed system. The document attacks a competitor without naming it, and asks the client to supply "The earlier model's inputs and outputs" as input #7. If the client can't name it, they can't supply it.
- "Show Pulse" vs "the idea bank, story doctor, story room..." — inconsistent capitalisation of product names. "idea bank" lower, "Show Pulse" upper, "movie reckoner" lower, "Story doctor" capitalised at line 92 but "story doctor" lower at 103. Line 92: "the idea bank, story doctor, story room, audience simulator, movie reckoner, adaptation advisor and production sentinel" all lowercase; then the table at 102-107 has "Idea bank", "Story doctor", "Story room", "Audience simulator", "Show Pulse", "Movie reckoner, adaptation advisor, production sentinel". Inconsistent naming for the same components within 10 lines. Small thing but it signals the list was assembled, not maintained.
- "Hinglish" — doc1 line 162, 231. Not defined. An Indian engineer knows it; a global client team may not. Minor.
- "the league season" / "cricket" — doc1 line 230. Assumes the reader knows the client's market has a cricket season driving ratings. Context that is never established. For an outside engineer this is an unexplained confound in the misattribution risk.
- "Show Memory test suite" (appendix 288) vs "a local browser workbench has a passing test suite" (appendix 334) vs "sealed baseline evaluation" (appendix 334) — three test artifacts, no names, no counts, no paths, no coverage.
- "Scene Lab" is called "deterministic ingestion" (doc1 line 68) and also a module that "aligns minutes to scenes deterministically" (appendix 334) — so is it an ingestion pipeline or an aligner? Two jobs.
- "the answer object" / "answer contract" — doc1 48, 122, 229; appendix 183-195, 318. Defined in appendix 4.5. Fine.
- "provenance block" doc1 line 122 — defined in appendix 190. Fine.
- "config hash" doc1 line 133, appendix 190 — what config? Undefined scope.
- "the assembler" doc1 line 123 — shorthand for "answer assembler". Fine.
- "wording helper" doc1 line 123 — "An optional bounded wording helper". This is a coy euphemism for an LLM call. It's called an LLM at line 135 and appendix 322. Calling it a "wording helper" in one place and "model inference" in another is inconsistent naming for the same component, and the coy version reads as minimising.

**C. AI-generated filler / hedges / padding.**

Let me pull real candidates:

- Doc1 line 11: "The creative teams already have the data. What they do not have is a place where a decision, its evidence and its outcome stay attached to each other." — Rhetorical, but carries information. Borderline. The second sentence is a bit of a slogan.
- Line 13: "Three specific defects, all named in the stakeholder interviews rather than invented here." — Meta-process. "rather than invented here" is the author defending their own method. Pure padding: the defects are either in the interviews or they aren't; asserting you didn't invent them adds nothing and reads as defensive.
- Line 19: "That failure is the most useful input to this design, because it tells us what not to build." — Rhetoric. Then: "The negative requirement the whole architecture is built against" — grand.
- Line 21: "The consequence is not 'we need AI'." — Strawman nobody in the client org is stated to have said. Padding.
- Line 27: "The creative process is not one job. It is three value pools with different data and different cost of error." — "value pools" is consulting filler. The table carries the content; the sentence is throat-clearing.
- Line 41: "Otherwise the client ends up with three tools that disagree, which is worse than the manual process." — Argument, fine, slightly salesy.
- Line 52: "Keeping these distinct is what stops the system confusing a fact with an opinion." — Slogan, but it's the actual design rationale, so acceptable.
- Line 60: "The graph answers *what is connected to what*. The ledger answers *what we believe and on whose authority*. The metric store answers *what was measured*." — Triadic rhetorical structure, very typical of generated prose. It does carry info though (it's restating the table). Redundant with the table 4 lines above.
- Line 90: "This is the part that makes the system institutional rather than personal." — Pure flourish, zero information. Then appendix line 177 repeats it almost verbatim: "That record is what turns a memory into an institution." Same idea twice across two documents.
- Line 92: "because shipping them now would mean shipping them without evidence." — Fine.
- Line 109: "One rule applies to all of them: **no component enters the product because it is impressive.** It enters because a frozen test set shows it closes a named requirement that the simpler path cannot." — "because it is impressive" is a strawman. Who proposed adding a component because it is impressive? Nobody is named. This is a posture.
- Line 115: "Seven layers. Each has one job and a defined failure behaviour." — FALSE as written. No failure behaviour is defined for any of the seven layers in the section that follows. The seven items are one-line descriptions. This is a claim about the document that the document does not satisfy. This is one of the worst specific defects.
- Line 129: "This is the table I would put in front of any technical reviewer. It is the answer to 'is this just an LLM'." — Self-referential, defensive, and self-congratulatory. Two sentences, no information. "This is the table I would put in front of any technical reviewer" is the author describing their own confidence.
- Line 138: "I can make the system around the model deterministic... I cannot make the model itself deterministic in the sense of guaranteed-correct, and anyone who promises that is selling something." — "anyone who promises that is selling something" is a rhetorical jab at unnamed competitors. It's also the author selling something. And the whole paragraph is a defence of a position the client may not have raised.
- Line 148: "That is the whole of it. The complexity is in the guarantees around the retrieval — permissions, scope, expiry, conflict and citation — not in the retrieval itself." — "That is the whole of it" is a rhetorical closer that asserts completeness the section has not earned (the ladder's stop condition is undefined; the ranking function is unspecified; the as-of semantics are unspecified).
- Line 150: "because picking a database before knowing the query shapes is how these projects end up with three stores and no truth." — Aphorism. Slightly preachy. Also ironic: this design has three stores.
- Line 157: "History is the product. Overwrites destroy the only defensible record." — Two aphorisms in one cell. The second is an overstatement ("the only defensible record").
- Line 168: "Evaluation is frozen before implementation is tuned. That is the only way the numbers mean anything, and it is the direct answer to 'the earlier model failed a basic test'." — "That is the only way the numbers mean anything" is an absolutism that isn't true (post-hoc evaluation with a held-out set also means something). Overstated.
- Line 172: The list of 17 cases is genuinely informative. Good.
- Line 176: "Three limits travel with that result and should be read alongside it." — "travel with" is a verbal tic. Minor.
- Line 180: "Thresholds come from a measured baseline or a declared risk tolerance — never from a round number chosen to look good." — Posture. But the document then never states a single threshold. So it promises a threshold discipline and delivers zero thresholds. Also appendix 308 repeats it: "It cannot come from a round number chosen for presentation." Same sentence twice in two documents.
- Line 189: "Permanent gates at every phase:" — a list of five absolutes, four of which are unverifiable claims about future software ("zero permission leakage", "no model-authored probability anywhere in an answer", "zero external calls from the local slice"). "Zero permission leakage" as a permanent gate is a claim you cannot test in advance.
- Line 195: "The on-premises framing is mine; the no-third-party constraint comes from the client by way of Vinay. I have designed to that envelope rather than around it." — "I have designed to that envelope rather than around it" is a distinction without a difference, and it's the author narrating their own process. Also introduces an unexplained person.
- Line 199: "That gate is not mine to open." — Self-positioning. Performative deference. Two documents, several instances of this: doc1 line 98 "Both are recommendations for scope and sequence. Nothing here is scheduled or committed." line 206 "They are listed as inputs, not as requests I am making on the client's behalf." line 219. line 235 "The failure mode of this project's own documentation". line 257 "The meeting says the proposal does not need one." line 262 "An earlier scorecard was arithmetically inconsistent and was withdrawn". appendix 332 "This section exists so that no claim in the proposal can be read as stronger than the evidence behind it." appendix 340 "Each of these is a boundary, not a gap." appendix 366 "Recorded so the dissent is not lost."
  That is a LOT of process narration. A pattern.
- Line 235: "**Over-claiming our own evidence** | The failure mode of this project's own documentation" — a risk row about the author's own writing, in a risk table meant for the project. This is the author explaining their own process in a deliverable.
- Line 257: "It does not claim the client requires a proof of concept. The meeting says the proposal does not need one." — Why is this in the document? It's a negotiation position. An engineer reading it wonders what meeting.
- Line 262: "It does not claim a numeric score for comparing architectures. An earlier scorecard was arithmetically inconsistent and was withdrawn; selection is by hard gates." — Confessing to a withdrawn artifact in a client-facing doc. This is an own-goal: it tells the client the author has shipped arithmetically inconsistent work before and is now the person auditing them.
- Line 263: "It does not claim the model is deterministic, and it does not claim the system cannot be wrong. It claims the wrongness is visible, cited, bounded and reviewable by a human." — Rhetorical triads: "visible, cited, bounded and reviewable". Four adjectives. Sounds good, and "bounded" is undefined — bounded by what?
- Appendix line 15: "Complexity is admitted by evidence, not by taste." — Aphorism. Nice, but it's a slogan substituting for a decision rule (the actual rule is in section 7).
- Appendix line 63: "Each boundary is a place where untrusted content crosses into a trusted decision, so each needs a named control rather than a convention." — Fine, it's a real definition.
- Appendix line 201: "The hardest engineering in this project is alignment." — Claim. Defensible given the content that follows. Actually this is a good, falsifiable statement.
- Appendix line 212: "Abstaining on three quarters of a defective fixture is the correct outcome. A system that silently filled those scenes would be producing fiction." — The second sentence is a flourish, but the first is a real and honest result. I'd keep the first, cut the second.
- Appendix line 244: "This is the mechanism that keeps the architecture honest after the proposal is signed." — "keeps the architecture honest" is vague moral language for what is a change-control process.
- Appendix line 310: "**Why this matters commercially.**" — a section header in an architecture appendix arguing a commercial point. And "A frozen, hashed case set is the contractual form of 'we agreed in advance what right means'." — this is sales language. Also "contractual" in a document that says (doc1 line 251) "Commercial terms, which sit with the business and are outside this document." So it invokes contract while disclaiming contract.
- Appendix line 318: "This is the differentiating, client-specific governed layer. It stays behind tests" — "differentiating" is a sales word in a build/buy table. "It stays behind tests" is an awkward, ungrammatical phrase.
- Appendix line 332: "This section exists so that no claim in the proposal can be read as stronger than the evidence behind it." — Pure process narration. The section should just exist and state facts. Announcing why it exists is defensive.
- Appendix line 340: "Each of these is a boundary, not a gap." — Rhetorical reframing. It's a slogan asserting that the absence of work is a design choice. Sometimes true, sometimes a gap. Saying it does not make it so.
- Appendix line 360: "This matters because the fastest way to make a system like this unmaintainable is to let the scaffolding become the product." — Preachy generalization. Also reveals there is scaffolding.
- Appendix line 366: "Recorded so the dissent is not lost." — Process narration.

**D. Is the architecture genuinely specified? Could you build from it?**

No. Specific gaps:

1. **No data model.** Appendix section 4 gives five JSON blobs with `...` for most values, and doc1 line 118 lists entities in prose ("Shows, episodes, scenes, timecodes, minute ratings, entities and aliases, learning claims, decisions, feedback, rights assertions, permissions"). There is no schema, no field types beyond a handful, no primary/foreign key declarations, no cardinality, no nullability, no constraints, no indexes. Appendix line 86 says `EP-<SHOW>-<EPISODE>` "Unique inside show" but the Scene contract at 4.2 has `"show_id": "...", "episode_id": "..."` with no shape, contradicting the identifier convention in section 3 (which says episode ids are `EP-<SHOW>-<EPISODE>`). So the record contract and the identifier table disagree. That alone would block implementation.

2. **Entities named in prose but absent from all contracts**: "characters", "arcs", "tropes" appear in doc1 line 56 as graph entities; `characters` appears in the Scene contract (appendix 127) as an empty array with no element type; "arcs" appear in no contract at all. "people" (doc1 line 56) appears in no contract. "rights assertions" (doc1 line 118) appear in no contract. "permissions" (doc1 118) appear in no contract — the Source contract has `rights_id: "RGT-..."` and the Learning claim has `permission` and `required_role`, but there is no rights record, no permission record, no role record. `RGT-...` is a dangling foreign key to a table that is never defined.

3. **Unresolved sentinel is undefined and structurally contradictory.** Doc1 line 77 and appendix line 87 both say a missing scene or episode identifier "becomes an unresolved sentinel, never a generated identity". But the Scene record requires `scene_id` and the identifier table requires `SCN-<SHOW>-<EPISODE>-<SCENE>`. If you cannot generate an identity, what is the sentinel's primary key? What is its `scene_index`? Is it a row in the scene table, a separate table, or an in-memory marker? Unspecified. This is a load-bearing rule with no data structure.

4. **The alignment algorithm is under-specified at exactly the point it claims to be specified.** Appendix section 5 gives 8 rules. Rules 1-8 cover interval semantics, overlap, missing ids, adjacency, duplicates, digest. But:
   - Rule 1: "Minute offset is `observed_at − broadcast_at`, both carrying an explicit timezone or offset." So a minute row has an `observed_at` timestamp and the episode has a `broadcast_at`. But the Metric observation contract (appendix 4.4) has `minute_start: 0, minute_end: 1` — integers, no `observed_at`, no `broadcast_at`, no timezone field. So the rule operates on fields that the record contract does not contain. The contract and the rules are mutually inconsistent.
   - There is no tolerance, no rounding rule, no handling of minute rows with `minute_end - minute_start != 1`.
   - "Duplicate keys resolve by a declared rule" (rule 7) — the rule is declared nowhere. This is the single most common source of silent data corruption in this kind of pipeline and the document says "a declared rule" as if declaring it later is the same as declaring it now.
   - "the shadowed row stays visible" — visible where? In the alignment record? In a separate table? In the UI?
   - No precision for timecodes: `00:12:30:00` (appendix 126) is HH:MM:SS:FF — frames. At what frame rate? 25? 30? 29.97? Never stated. A half-open interval comparison at frame resolution with an unstated frame rate is not implementable, and for a 29.97 drop-frame broadcast timeline it is a genuinely hard problem the document does not acknowledge.
   - No definition of what "minute" means relative to the frame grid (minute boundaries at :00? at first frame?).
   - The digest (rule 8) has no algorithm, no canonical serialisation, no field ordering, no float formatting. "Identical bytes" is claimed (doc1 line 76, appendix 334) with no specification of what bytes.

5. **No failure handling beyond aphorism.** Appendix section 13 is seven bullets, none of which is a procedure. "Every write is idempotent by record identifier and version" — idempotent against what? Retry? Concurrent writers? What happens on a version collision? "Rollback disables the new adapter and reverts to the last known-good artefact set" — what is an artefact set, where is it stored, who can trigger rollback, what is the rollback procedure for a relational migration? There is no migration strategy anywhere in either document. A system whose central claim is append-only versioned history has no described schema-evolution path. When you add a field to the Scene contract, what happens to v1 scene records? Not addressed.

6. **No concurrency model.** Two humans confirming the same claim. Two ingestion runs on the same dataset. A read during a write. As-of queries during an append. Nothing. And the ledger has a state machine with human transitions (appendix 273-286) and no locking or optimistic-concurrency strategy.

7. **No as-of semantics.** Doc1 line 86 says a question carries "one as-of date", appendix line 222 lists "as-of date" as a structured filter, appendix line 29 "workflow and as-of selection". But no document says how as-of is implemented: bitemporal? Valid-time only? Transaction-time only? How do you answer "what did we believe on 1 March about a claim valid from 1 January"? The learning claim has `valid_from`, `valid_to`, `review_date`, `status`, `revision_history` — that is four overlapping temporal concepts with no stated semantics for how they interact under as-of. This is the core of the whole "institutional memory" pitch and it is unspecified.

8. **No interfaces.** Doc1 section 6 lists seven layers. There is not one function signature, one endpoint, one CLI command, one request/response schema for the workbench or the CLI. Appendix section 2 shows a box diagram with arrows and no interfaces. "A local browser workbench and a command-line replay path that must render the same domain answer" (doc1 line 123) — same answer in what serialisation? What is the request object? Never defined. The Application boundary (appendix 26-29) lists four responsibilities and zero inputs/outputs.

9. **Performance is entirely absent.** Not one number. Doc1 line 161 mentions "Approved volume, history depth" as a gate. Appendix line 246 says "storage, indexing, latency and operational cost are measured" before adding vectors. But there is no target latency, no expected row count, no query shape, no concurrency target, no index strategy, no plan for the "minute ratings" table volume (minutes × episodes × markets × segments — could be millions of rows; trivial for SQL, but the document never says so and never estimates). No data volume estimate anywhere in 644 lines. For an on-prem proposal where the client must supply hardware (doc1 line 217 asks for "The on-premises hardware envelope, and who operates it"), asking for hardware without giving a sizing estimate is an unanswerable request. A senior engineer will notice this immediately: you cannot size hardware from a document with no volume numbers and no query patterns.

10. **Security detail is thin and partly wrong.**
   - "the browser binds to loopback only" (doc1 line 198) is the only network control stated.
   - Encryption at rest, in transit: doc1 line 200 says a "specific encryption product" is "not decided". So the on-prem proposal has no encryption story at all — not even "disk encryption is the platform's responsibility".
   - Authentication: appendix line 294 says "Roles are explicit inputs from an authoritative local identity layer." What identity layer? LDAP? AD? OIDC? Local file? Undefined. "Authoritative" is an adjective, not a mechanism.
   - Authorization is described as "row-level policy in the same relational store" (doc1 line 156). Which RDBMS supports row-level security with the semantics described (filter before existence-sensitive counts, denial reveals nothing)? Postgres RLS exists; the doc says no vendor selected, which means the permission model is not portable across candidates. The permission design is silently coupled to a specific database capability that is explicitly deferred.
   - No secrets management, no key management, no audit log integrity (append-only audit with no tamper-evidence: who can edit the audit table?), no log retention, no backup/restore procedure (appendix 319 lists backup and restore as an acceptance gate for the storage layer but nothing about who does it or how it is tested).
   - Audit is described as holding "identifiers, hashes, roles and outcomes rather than source text" (doc1 198, appendix 73). But the audit record must also capture the query and the answer to be useful for a dispute, and the answer object contains `rationale`, `limits`, `support` (appendix 188-189) which are derived from source text. Whether those are audited is unstated. The privacy-preserving audit design may not actually be able to reconstruct a disputed answer.
   - Appendix line 297: "No model adapter receives rows the caller cannot see. Prompts are built from the post-filter candidate set." Good. But no statement about prompt injection from source content (a deck containing "ignore previous instructions"). The document's whole threat model is about permissions and citation, not about adversarial content in ingested sources. Given that source bytes are explicitly untrusted (appendix line 68: "File bytes and extracted values"), the absence of prompt-injection handling in a system that will eventually pass retrieved text to a model is a real omission, and a senior reviewer will flag it.

11. **The lexical search rung is unspecified.** Which engine, what tokenisation, what ranking function, what "permission-filtered candidates" means when the filter is row-level and the index is separate. Doc1 line 158 says "Exact and lexical full-text search with permission and scope filters". If filtering happens in the RDBMS and full-text is in the same RDBMS, fine — but the doc has not committed to that, and appendix line 319 puts lexical search in the "Buy or partner" bucket behind an adapter. Filtering "before search" (appendix 70) with an external search index is a hard problem (you must replicate permissions into the index, and then the index becomes a second source of permission truth, contradicting appendix 350 "The index is never the truth"). This tension is never acknowledged.

12. **The answer assembly is a black box.** Doc1 line 122 and appendix 47-51 list outputs but not the algorithm. How is "support" assembled? How is "counter-evidence" found — is it the same retrieval with an inverted query, or an explicit field on the claim? How is "evidence_worked" vs "evidence_mixed" determined? What is the decision rule for "mixed"? What counts as "conflicting current evidence" (appendix 235) — two confirmed claims with opposite outcomes in the same scope? What if scopes partially overlap? How do you detect a conflict across claims with different scope granularities (one claim scoped to a show, another to a scene)? This is the hardest logic in the system and it is a one-word label in a table.

13. **"Forbidden-language scan" (appendix line 71) is never specified.** What language is forbidden? A regex list? A classifier? What happens on false positives — abstain, which then destroys the answer path? The document claims (doc1 line 189) "no model-authored probability anywhere in an answer" as a permanent gate but never says how it is enforced. A scan is named; its mechanism, its false-positive rate and its failure mode are absent.

14. **Citation verification is named but not specified.** Appendix 48 "citation resolution against registry", 71 "citation existence check", 93 "A citation is valid only when the identifier and version exist, the hash matches the registered version, and the caller may access it." Good rule. But: hash of what — the whole source file or the span? Appendix 84 says `SPAN-<STABLE_ID>` with "Locator and version immutable" — a locator is a `sheet_cell` (appendix 114), so how do you hash a spreadsheet cell? The Source record hashes a `sha256` of presumably the file. A span locator into a spreadsheet has no independent hash. So "the hash matches the registered version" cannot be checked for a span citation, which is the only kind of citation the locator field supports. Structural gap.

15. **Evaluation is asserted, not shown.** "Seventeen cases" (doc1 172, appendix 306). The list of coverage areas is given twice and the two lists differ:
   - Doc1 line 172 lists: source fidelity, date and time alignment, out-of-order rows, citation and version resolution, scope limitation, expiry and review, permissions, conflicting evidence, no causal claim from a single rating movement, no model-generated probability, unresolved scene joins, proposed versus human-confirmed learnings, "leave as is", the replay contract, and an integrated scene-aligned slice. That is 15 named items, described as 17 cases.
   - Appendix line 306 lists the same 15 items, also described as "Seventeen cases".
   So the count and the enumeration disagree by two, in both documents, identically. Either two cases are unnamed or the count is wrong. A senior reviewer counting the list will find this in thirty seconds, and it undermines the single strongest claim in the document ("all seventeen pass").
   Also: no case IDs, no per-case assertions, no fixture names, no pass/fail output, no hash values, no date of the run, no code location, no instruction for how the client reproduces it. Doc1 line 174 and appendix 336 assert a result with no reproducible artefact. "Replaying the same inputs reproduces identical output" — from what command, against what fixture, with what expected digest? Not given.

16. **No test coverage for the things the design says are hardest.** Appendix 201 says alignment is the hardest engineering. The 17 cases include "unresolved scene joins" and "date and time alignment". There is no case for: overlapping scenes, duplicate keys, open-ended scenes, frame-rate mismatch, naive timestamps, unknown timezones (all named as rules at appendix 205-207 but none named as a test). Rules 1-8 are "written as testable statements" (appendix 201) and then no test is named for rules 3, 4, 6, 7. The document claims testability and then does not enumerate the tests.

17. **Nothing about the client's existing systems.** Doc1 asks for inputs (section 11) but never describes integration: how does a rating feed arrive (file drop? API? manual upload?), what format, what cadence, who owns the pipeline, what the failure path is when a weekly file is late. The system is "on-premises" and yet there is no described ingestion path from the client's actual rating vendor. "Minute-level ratings are published" (doc1 line 17) — by whom, in what format? Unknown. The first slice's primary input has no described acquisition mechanism.

18. **No user-facing workflow.** Doc1 line 227 says "delivered into existing rituals" — which rituals, what does the user actually do on Monday morning? No screens, no interaction flow, no wireframe, no CLI example, no sample answer. The answer object schema (appendix 4.5) is the only user-visible artefact and it is a JSON blob with empty arrays. A creative team is not going to read that, and the document never says what they see instead. "A local browser workbench" (doc1 123) is named and never described.

19. **No data lifecycle.** Retention (doc1 209, appendix 298) is an input, not a design. Deletion is forbidden (appendix 352: "No destructive rollback or source deletion is authorised by this design"). So how do you honour a retention obligation or a data-subject deletion request? An append-only, immutable, never-deleted store with a retention requirement is a direct contradiction the document does not resolve. For a client with respondent-level focus-group data (doc1 line 212 asks for "Raw focus-group and survey material"), that is a real compliance exposure and a reviewer will ask it.

20. **Rights model is a stub.** `rights_id: "RGT-..."` (appendix 113) with no rights record, no rights expression language, no expiry, no derived-work rule, no notion of what a right permits (read? quote in an answer? export?). "rights reference" (doc1 line 117). "corpus rights clear" (doc1 line 102). The system cites source text into answers shown to users — that is a use of the source, and the rights model does not distinguish a right to store from a right to display. And doc1 line 232 says "offline mode for deal material" — a mode that appears in one risk row and nowhere in the architecture.

21. **"Offline mode" appears once** (doc1 line 232) and is never defined or architected. Same for "shadow-mode period" (doc1 107, 187) — described as a gate, never as a mechanism.

**E. Are the claims honest?**

Mostly the honesty discipline is real and unusually strong. That is the document's best feature. But there are specific overstatements:

1. **"all seventeen pass" (doc1 line 174, appendix 336) with a coverage list that enumerates 15.** Overstated or miscounted. Quote: doc1 line 172-174: "Seventeen evaluation cases were written with their ground truth before any candidate output existed... **Those seventeen cases have been graded, and all seventeen pass.**" Appendix 306: "Seventeen cases, all of which must pass: source fidelity; date and time alignment; out-of-order rows; citation and version resolution; scope limitation; expiry and review; permissions; conflicting evidence; no causal claim from a single rating movement; no model-generated probability; unresolved scene joins; proposed versus human-confirmed; leave-as-is; the replay contract; and an integrated scene-aligned slice." Count that list: 1 source fidelity, 2 date and time alignment, 3 out-of-order rows, 4 citation and version resolution, 5 scope limitation, 6 expiry and review, 7 permissions, 8 conflicting evidence, 9 no causal claim, 10 no model probability, 11 unresolved scene joins, 12 proposed vs confirmed, 13 leave-as-is, 14 replay contract, 15 integrated slice. Fifteen items. Two cases unaccounted for.

2. **"A local browser workbench has a passing test suite that includes the replay contract" (appendix 334).** A passing test suite for a workbench that is never described, with no test count, no coverage, no artefact. And doc1 line 123 describes the workbench as part of layer 7 of a design that section 4 says is the first slice. Is the workbench built or designed? Appendix 334 says built. Doc1 line 66 says the first slice "is Show Memory on top of Scene Lab, on synthetic data" and lists three components — Ask the Brain, Show Memory, Scene Lab — not the workbench. Then appendix 334 asserts the workbench exists and passes tests. Unreconciled scope. And "that includes the replay contract" — one test category named, nothing else.

3. **"the system has a correct answer path which does not require a model at all. That path is what the first slice ships." (doc1 line 138).** "Correct answer path" is an unverifiable claim. Correct with respect to what? The document simultaneously says the system "cannot be wrong" is not claimed (doc1 line 263) and that it has a "correct answer path". "Correct" here is being used in two senses: deterministic/reproducible, and accurate. The sentence conflates them. A reviewer will catch this.

4. **"Replaying the same inputs reproduces identical output, and the run makes no external calls." (doc1 line 174; appendix 336).** Identical output — as bytes? As digest? The digest algorithm is undefined, so the claim is not checkable by the reader. And "the run makes no external calls" — how was that verified? A network-blocked sandbox? A code inspection? An `external_calls: 0` field in the answer (appendix 191)? A self-reported counter in the output under test is exactly the kind of thing appendix 304 warns against ("never read from the output under test"), yet `external_calls: 0` is a field in the answer object being graded. The document contradicts its own anti-gaming rule: the zero-external-calls claim is evidenced by a field in the candidate output. That is a sharp finding.

5. **"the grader checks the answer objects the system emits; it does not inspect the internals of how they were produced." (doc1 line 176, appendix 338).** Stated as a limit. But this limit means the grader cannot distinguish a system that computed the answer from a system that hardcoded the expected answer for the fixture. For a 17-case suite on synthetic data written by the same author as the system, this is a serious weakness. The document does state it as a limit (good), but then asserts "all seventeen pass" as its headline evidence (doc1 174) without reconciling that the grader cannot detect a fixture-specific hardcode. And appendix 304's defence ("Derived checks are recomputed from the fixture at grade time rather than trusted from the candidate") protects against the grader trusting the candidate, not against the implementation being fixture-specific. The two defences cover different failure modes and the document treats them as one.

6. **"Scene Lab aligns minutes to scenes deterministically: re-running it on a shuffled copy of the same fixture produces a byte-identical digest." (appendix 334).** Determinism on a shuffled copy of the same fixture proves order-independence, which is a real property. But calling it "aligns minutes to scenes deterministically" overstates: appendix 212 says on the defective fixture it "aligns two, and abstains on six". So determinism is proven on the easy path, and the hard path (overlaps, duplicates, open-ended scenes, timezone ambiguity) has no named test. Determinism ≠ correctness, and the sentence invites the reader to read it as correctness.

7. **"Abstaining on three quarters of a defective fixture is the correct outcome." (appendix 212).** Honest and good. But note it is presented as evidence of rigour while simultaneously being evidence that the aligner resolves 25% of scenes on a deliberately defective fixture. The document does not say what the resolution rate is on a non-defective fixture, because there is no non-defective fixture described. The reader cannot tell whether the aligner works at all on good data. That is a material omission dressed as a success.

8. **"Seventeen evaluation cases were written with their ground truth before any candidate output existed, and the case set was hashed before scoring." (doc1 line 172).** A claim about ordering that cannot be verified by the reader. No hash value is published. No timestamp. No version control reference. The claim is unfalsifiable as presented, and an outside engineer has no way to distinguish it from the author asserting it.

9. **"A sealed baseline evaluation passes its frozen case set with zero external calls." (appendix 334).** "Sealed" and "frozen" are both undefined. And this sentence describes a second evaluation artefact distinct from the seventeen-case set in the next paragraph (appendix 336). So there are (a) a sealed baseline evaluation, (b) the Show Memory test suite, (c) the Scene Lab determinism check, (d) the browser workbench test suite, (e) the seventeen-case evaluation. Five claimed test artefacts, zero names, zero paths, zero counts (except 17), zero dates. A reviewer cannot map any of these to a repository.

10. **"That gate is not mine to open." / "They are listed as inputs, not as requests I am making on the client's behalf." (doc1 199, 206).** Position-taking, not a claim about the system. Also slightly dishonest framing: section 11 is titled "Required inputs" and states "Without these, Phase 1 cannot start." So they are requests. Calling them "not requests" is a rhetorical move that a client will see through and that will cost credibility.

11. **"An earlier scorecard was arithmetically inconsistent and was withdrawn" (doc1 line 262).** Self-reported process failure in a client-facing document. Honest, but it raises a question the document does not answer: was the inconsistency in the scorecard only, or did it affect any conclusion drawn from it? "was withdrawn" implies the conclusions survived. Unstated.

12. **"The meeting says the proposal does not need one." (doc1 line 257).** A claim about what a meeting said, sourced to "the meeting", with no date, no attendee, no minute. And it is used to disclaim a proof of concept — which is convenient for the author. An engineer reading it will note that the strongest possible evidence (a working POC) has been disclaimed on the authority of an unrecorded meeting.

13. **"zero permission leakage" as a permanent gate (doc1 line 189, appendix 246).** Stated as an absolute property of software not yet written, and unverifiable in advance. Also undefined: leakage via timing? Via count? Via error message? Appendix 296 enumerates the denial-message rule, which is good, but timing and count side channels are named only as a phrase ("existence-sensitive count", appendix 295) with no mechanism.

14. **"A source identifier without a version is invalid." (appendix 93)** — stated in bold as an absolute. But appendix 95 then says "Existing fixtures carry their own frozen identifiers. The integration adapter preserves those exactly rather than rewriting them to the shape convention". So identifiers exist that do not follow the convention, and therefore may not carry a version. The absolute rule and the compatibility exception are in the same section, 2 lines apart, with no rule for which wins when a frozen fixture identifier has no version. Direct internal contradiction.

15. **"The hardest engineering in this project is alignment." (appendix 201).** A claim the document cannot know, since the project has not been built. Compare appendix 368-374, which concedes alignment could collapse entirely if real data has no scene identifiers. If alignment may turn out to be trivial or impossible, calling it "the hardest engineering" is premature.

**F. Self-congratulatory, defensive, apologetic, process-narrating.**

This is the document's most consistent stylistic flaw. Full list:

Self-congratulatory:
- doc1 129: "This is the table I would put in front of any technical reviewer."
- doc1 138: "anyone who promises that is selling something" — positioning above competitors.
- doc1 148: "That is the whole of it."
- doc1 157: "History is the product."
- doc1 235: "The failure mode of this project's own documentation" — pre-empting criticism by naming it.
- appendix 212: "A system that silently filled those scenes would be producing fiction."
- appendix 244: "This is the mechanism that keeps the architecture honest after the proposal is signed."
- appendix 340: "Each of these is a boundary, not a gap."
- appendix 350: "The index is never the truth."
- doc1 90 / appendix 177: "makes the system institutional rather than personal" / "what turns a memory into an institution" — same flourish twice.

Defensive:
- doc1 13: "all named in the stakeholder interviews rather than invented here"
- doc1 19: "The negative requirement the whole architecture is built against"
- doc1 109: "no component enters the product because it is impressive"
- doc1 144: "it does not reuse an evaluation harness built for a different problem"
- doc1 168: "it is the direct answer to 'the earlier model failed a basic test'"
- doc1 176: "Three limits travel with that result and should be read alongside it"
- doc1 199: "That gate is not mine to open."
- doc1 206: "They are listed as inputs, not as requests I am making on the client's behalf."
- doc1 255-264: the entire "What this document does not claim" section — eight bullets of pre-emptive defence. Sections 14 and 15 together are 15 lines of the document arguing about the document.
- appendix 332: "This section exists so that no claim in the proposal can be read as stronger than the evidence behind it."
- appendix 338: "And this evaluation is not a substitute for an independent review of the system by someone who did not build it."
- appendix 366: "Recorded so the dissent is not lost."

Apologetic / confessional:
- doc1 262: "An earlier scorecard was arithmetically inconsistent and was withdrawn"
- doc1 257: "The meeting says the proposal does not need one."

Process narration (the author explaining how they work rather than what the system is):
- doc1 35: "This ordering is my recommendation, not a client instruction."
- doc1 98: "Both are recommendations for scope and sequence. Nothing here is scheduled or committed."
- doc1 195: "The on-premises framing is mine; the no-third-party constraint comes from the client by way of Vinay. I have designed to that envelope rather than around it."
- doc1 235: risk row about their own documentation
- appendix 358-360: "the fastest way to make a system like this unmaintainable is to let the scaffolding become the product"
- appendix 364-374: "What would change my mind" — a section of the author's own internal debate, with "*My response:*" three times. This is a diary entry. It is useful to the author and almost useless to the client, and it is the last section of the appendix, so it is the last thing the reader sees.

Also: first-person voice throughout ("I can make", "I cannot make", "my recommendation", "My response", "Where I could be wrong"). For a client proposal this is a personal-position paper rather than an engineering document. That is a legitimate choice, but it makes the document read as one individual's argument and not as a team's design. If the sender is a solo operator, fine — but then the document should not say "the team" anywhere. It doesn't, which is consistent. Still, the relentless first person plus the "what would change my mind" section makes it read as a manifesto.

**G. The single worst thing.**

Candidates:
1. The "Seventeen cases... all seventeen pass" claim with a 15-item enumeration, published twice, in the document's single strongest evidential section, unverifiable and unreproducible, with no artefact, no hash, no path, no command, no date. This is the load-bearing credibility claim, and it is both internally miscounted and externally unauditable. A senior client engineer will count the list, find 15, and conclude that the one number the author chose to publish is wrong. Once that happens, every other claim in the document is discounted — including the honest ones.

2. The absence of any data model, interface, or volume estimate while claiming the architecture is specified.

3. The unresolved sentinel contradiction.

I'll name #1 as the single worst because it is a self-inflicted, cheap-to-fix, credibility-destroying error sitting on top of the document's best asset. And I should note #2 as the structural worst.

Actually, let me reconsider. Which is worse for the engagement? A senior engineer reading this will find the 15-vs-17 in a minute and it will poison the well. But the deeper problem is that the document is an argument, not a specification, and there is no artefact. The 17/15 is the most damaging single item because it is checkable in 30 seconds and it undermines the honesty discipline that is the document's entire differentiator. I'll go with that, and name the "no data model / no interfaces / no volumes" as the structural worst.

**H. Verdict.**

No. Do not send. Must-fix list, ordered by damage:

Blocking (credibility):
1. Fix the 17 vs 15 count. Either publish the 17 case IDs or change the number. Then publish the artefact: the case list with IDs, the frozen hash, the run date, the exact command to reproduce, and the expected digest. If you cannot publish a hash, do not claim "hashed before scoring".
2. Publish the code. A client engineering team evaluating a "built and verified" claim (appendix 330-340) with no repository, no commit, no test command is evaluating a claim, not a system. Either attach the repo or downgrade every "built and passing" sentence to "designed, not yet built".
3. Resolve `external_calls: 0` being read from the output under test, given appendix 304's own rule against reading from the candidate.
4. Resolve the source-identifier contradiction: "A source identifier without a version is invalid" (appendix 93) vs frozen fixture identifiers preserved as-is (appendix 95).

Blocking (specification):
5. Write the relational schema. Every entity in doc1 line 118 and doc1 line 56, with types, keys, nullability, constraints, and the RGT/permission/role/decision/feedback/alias tables that are currently dangling references. Fix `EP-<SHOW>-<EPISODE>` vs the `episode_id: "..."` in the Scene contract.
6. Define the unresolved sentinel as a data structure, and reconcile it with the required `scene_id` primary key.
7. Reconcile the alignment rules with the metric observation contract: rule 1 needs `observed_at` and `broadcast_at` with timezone; the contract has `minute_start`/`minute_end` integers and no time fields.
8. State the frame rate and the timecode-to-minute boundary rule. `00:12:30:00` is not implementable without it.
9. Declare the duplicate-key resolution rule (appendix 209 says "a declared rule" and declares none).
10. Specify the digest: canonical serialisation, field order, float formatting, hash function.
11. Specify as-of semantics: valid-time vs transaction-time, and how `valid_from`/`valid_to`/`review_date`/`status`/`revision_history` interact.
12. Specify the conflict-detection rule and the evidence_worked / evidence_mixed decision rule. These are the core logic of the product and are currently one-word table cells.
13. Specify the forbidden-language scan and the citation verification mechanism, including what happens on a false positive.
14. Give the answer request schema and the workbench/CLI interface. One request object, one response object, one worked example end to end.
15. Estimate volumes and give query shapes, so the hardware-envelope request (doc1 217) is answerable. Rows per table, markets, segments, episodes, years, refresh cadence, target p95 latency.
16. Resolve retention vs never-delete (doc1 209 vs appendix 352). This is a compliance question, not a design preference.
17. Define the identity layer (appendix 294) and say which RDBMS capability the row-level permission model depends on, given that no vendor is selected.
18. Add prompt-injection handling to the trust boundary table. Sources are explicitly untrusted bytes (appendix 68) and will eventually be fed to a model.

Must-fix (tone):
19. Delete section 14 of the proposal ("What this document does not claim") except the two lines that are actual scope facts (no real data, no accuracy figure). Eight bullets of self-defence read as anxiety.
20. Delete appendix section 15 ("What would change my mind") or cut it to the "Where I could be wrong" paragraph only. The three "*My response:*" rebuttals are the author arguing with themselves in a client document.
21. Delete or rewrite: doc1 129 ("This is the table I would put in front of any technical reviewer"), doc1 148 ("That is the whole of it"), doc1 138 ("anyone who promises that is selling something"), appendix 340 ("Each of these is a boundary, not a gap"), appendix 332 ("This section exists so that...").
22. Remove doc1 262 (the withdrawn scorecard confession) or move it to a cover email. It is a self-inflicted credibility cost with no engineering content.
23. Remove doc1 257 ("The meeting says the proposal does not need one") or cite the meeting properly.
24. Cut the duplicate sentences that appear in both documents: the threshold policy (doc1 180 / appendix 308), the 15-item case list (doc1 172 / appendix 306), the built-and-verified limits (doc1 176 / appendix 338), the "institutional" flourish (doc1 90 / appendix 177). Two documents repeating each other reads as padding.
25. Rename or delete "Ask the Brain". Sending that to a senior engineering team costs more credibility than the component earns.
26. Define "Show DNA", "track", "making", "TVR", "hit-test set", "high point", or remove them. `decision_area: "story|track|making"` is currently unparseable to an outsider.
27. Replace the eleven coined product names (idea bank, story doctor, story room, audience simulator, movie reckoner, adaptation advisor, production sentinel, Show Pulse, Scene Lab, Show Memory, Ask the Brain) with descriptive component names. If they are the client's own vocabulary, say so and cite where.
28. Fix "Show Memory" meaning three things (first slice, module, store component). Pick one.
29. Explain "Vinay" (doc1 195) with a role, or remove the name. A privacy constraint sourced through an unnamed person is not a sourced constraint.
30. Name the "existing research harness" (appendix 323, 358, 254) or remove the dependency. A kill criterion based on an undisclosed component is unusable.
31. Fix "It stays behind tests" (appendix 318).

Let me also double check a few quotes for exactness.

Doc1 line 115: "Seven layers. Each has one job and a defined failure behaviour." — yes, and the following seven numbered items contain no failure behaviour. Confirmed by reading lines 117-123: each item is a description plus one clause. Line 117: "Malformed sources are rejected into a defect record rather than partially registered." — that IS a failure behaviour for layer 1. Line 120: "Denied is distinct from absent, and a denial discloses nothing about the restricted record." — failure behaviour for layer 4. Line 123: "cannot write canonical records" — constraint for layer 7. So layers 1, 4, 7 have something. Layers 2, 3, 5, 6 do not. So "each has ... a defined failure behaviour" is false for four of seven. Good — I'll be precise about that.

Appendix 4.4 metric observation: `{"series_id": "...", "show_id": "...", "episode_id": "...", "minute_start": 0, "minute_end": 1, "market": "...", "segment": "...", "metric_name": "rating", "metric_value": 0.0, "unit": "TVR", "source_id": "...", "source_version": "v1"}` — confirmed, no observed_at, no broadcast_at, no timezone. And appendix rule 1 at line 203: "Minute offset is `observed_at − broadcast_at`, both carrying an explicit timezone or offset." Confirmed contradiction.

Appendix 4.2 scene: `"start_tc": "00:12:30:00", "end_tc": "00:14:05:00"` — 4-component timecode with frames, no frame rate anywhere. Confirmed.

Appendix line 113: `"rights_id": "RGT-..."` — dangling. Line 114 locator `{"type": "sheet_cell", "sheet": "...", "cell": "..."}`. And line 93: "the hash matches the registered version" — for a span locator into a sheet cell, there's no span hash. Confirmed.

Appendix 149-150 confidence field: `"confidence": {"type": "evidence_coverage", "level": "partial", "basis": "one synthetic observation"}` — interesting: the doc says "there is no `probability` field to populate, deliberately" (line 164) and "mapping_confidence is deliberately qualitative" (135), but the claim record has a `confidence` object with `type` and `level`. A reviewer will ask: what are the allowed `type` values? What are the `level` values? Is `confidence` with a `level` just a renamed probability? This is a place where the document's own anti-false-precision discipline is undercut by a field it does not define. Good additional finding for D.

Also doc1 line 229: "the answer contract has no probability field to fill" — and appendix 183-191's answer object indeed has no probability field, but it has `"recommendation": null` and `"rationale": "..."` and `"limits": "..."` as free-text strings. Free text in `rationale` and `limits` is exactly where a probability or a causal sentence can be written. The "forbidden-language scan" (appendix 71) is the only control, and it is unspecified. So the permanent gate "no model-authored probability anywhere in an answer" (doc1 189) rests on an unspecified regex over two free-text fields. That's a solid finding.

Also: `outcome: "evidence_worked"` etc. is a typed enum, good. But `support: []` and `counterevidence: []` have no element schema. What is an element of `support`? A citation? A claim id? A span? Undefined. Same for `unknowns: []`, `missing_joins: []`, `citations: ["SRC-...@v1"]` (that one is clear). And `provenance.input_hashes: {}` — hashes of what? Inputs to what? Undefined.

One more: doc1 line 86 lists outcomes "the evidence worked, the evidence did not work, the evidence is mixed, leave as is, pending review, or one of several named abstentions" — that's 5 named + abstentions. Appendix 183 has 9 enum values: evidence_worked, evidence_not_worked, evidence_mixed, leave_as_is, pending_review, abstain_review_due, abstain_conflicting_evidence, abstain_no_evidence, permission_denied. So "several named abstentions" = 4 (three abstain_* plus permission_denied, which is not named as an abstention in doc1 — it's grouped separately). Minor inconsistency: doc1 says "one of several named abstentions" and appendix's list includes `permission_denied` which doc1's line 86 does not mention and which is not an abstention, it is a denial. And appendix 231 says "No authorised evidence | Abstain — no evidence, or permission denied" conflating the two, while appendix 296 says "Permission denied is distinct from not found". So the outcome enum merges abstention and denial in one field, while the permission model insists they are distinct. Another internal contradiction. Good finding.

Let me also note: doc1 line 60: "A recommendation is assembled across all three and must cite into all three." — "must cite into all three" is an absolute. But appendix 183's answer object has a single `citations` array of `SRC-...@v1` — source citations only. Learning claims are cited as `LM-<STABLE_ID>@<VERSION>` (appendix 88) and decisions as `DEC-...`. So the answer's `citations` array, typed as `["SRC-...@v1"]`, cannot hold claim or metric citations. The requirement "must cite into all three" is unsatisfiable with the given answer schema. Excellent finding — a hard contradiction between the proposal and the appendix.

Also `support: []` and `counterevidence: []` might be where claim citations go, but their element type is undefined, so it's unresolvable from the document.

Let me count the documents' lengths for the "no numbers" claim: doc1 is 270 lines, appendix 374. Let me verify there are genuinely no performance numbers. Scanning: doc1 mentions "Seventeen", "eight scenes, aligns two, abstains on six", "three quarters", "five teams, twelve jobs" (line 234). No latency, no throughput, no row counts, no storage sizes. Appendix: same. Confirmed: zero performance or volume numbers in 644 lines.

Let me also check doc1 line 234: "Five teams, twelve jobs, one memory" — "Five teams, twelve jobs" appears nowhere else, is never enumerated, and is a slogan. Where did five teams and twelve jobs come from? Presumably stakeholder interviews. Uncited. Also it's an odd thing to put in a risk table cell as a justification.

Let me also flag doc1 line 17: "Minute-level ratings are published" — passive, no source, no cadence, no format. And line 17 "the signal arrives after the decision window" — "decision window" undefined. How long is it? Never quantified. The entire justification for building this depends on a latency claim ("manual mapping is too slow") that is never measured. If manual mapping takes 2 days and the decision window is 2 weeks, the problem does not exist. The document never quantifies either. That is a foundational gap in the problem statement, not just the solution. Strong finding for E.

Similarly doc1 line 15: "A new executive starts from zero" — no evidence. And "when someone leaves the learning leaves with them" — rhetorical, no evidence of attrition.

Line 19: "A prior model rated a market-wide hit as a likely failure and produced generic advice." — the single most important empirical claim in the problem statement. No model named, no show named, no date, no input, no output, no evidence. And then doc1 line 214 asks the client to supply "The earlier model's inputs and outputs, especially its judgement on the show it got wrong." So the document's founding negative requirement rests on a failure it cannot currently exhibit. A reviewer will ask to see the artefact. That is the second-biggest credibility risk after the 17/15.

Let me now also assess: is the architecture itself sound? Honestly, yes, the shape is defensible: relational-first, lexical-first, defer vectors, append-only, human-gated claims, typed abstentions, deterministic alignment with explicit unresolved buckets. If I were reviewing this as a design direction I would agree with the direction. The problem is it is a design direction presented as a specification, with a verification claim attached that cannot be audited. I should say that plainly — it's the fair assessment and it's what a principal engineer would actually say. But the user asked for no praise padding, so I'll keep it to one or two sentences.

Now, format. The user wants exact quotes and line numbers, ruthless, every problem. This should be a long structured report. I'll use headers A-H, and within each, numbered findings with quotes. I'll use tables where a list of items with quotes/lines/verdict is genuinely tabular (B, C, F), and prose/numbered lists elsewhere. I should keep quotes exact.

I need to be careful about length — this is a lot of content but the user explicitly asked for "every problem" and "do not pad with praise" and "I need every problem". So thorough is correct. I'll be dense, avoid repetition, and use compact formatting.

Let me write it. I'll reference files as "P" (proposal) and "A" (appendix) with line numbers for compactness, defining the convention up front.

Let me be careful with the quotes — copy them exactly from the read output.

Quotes I need exactly:
- P:11 "The creative teams already have the data. What they do not have is a place where a decision, its evidence and its outcome stay attached to each other."
- P:13 "Three specific defects, all named in the stakeholder interviews rather than invented here:"
- P:15 "Learnings are stored per show, per deck, per person." / "A new executive starts from zero, and when someone leaves the learning leaves with them."
- P:17 "Minute-level ratings are published, but mapping those minutes onto scenes is done by hand and only on request, so the signal arrives after the decision window."
- P:19 "A prior model rated a market-wide hit as a likely failure and produced generic advice. That failure is the most useful input to this design, because it tells us what not to build. The negative requirement the whole architecture is built against: **if the system cannot show evidence, it must not answer.**"
- P:21 "The consequence is not \"we need AI\"."
- P:27 "It is three value pools with different data and different cost of error."
- P:35 "This ordering is my recommendation, not a client instruction."
- P:43 "**Governed** means four properties, and each is enforced by a component rather than by policy text:"
- P:60 "A recommendation is assembled across all three and must cite into all three."
- P:74-78 the bullets.
- P:76 "shuffling the input rows produces the same output bytes;"
- P:77 "a missing scene or episode identifier becomes an unresolved sentinel, never an invented identity;"
- P:90 "This is the part that makes the system institutional rather than personal."
- P:98 "Both are recommendations for scope and sequence. Nothing here is scheduled or committed."
- P:109 "**no component enters the product because it is impressive.**"
- P:115 "Seven layers. Each has one job and a defined failure behaviour."
- P:129 "This is the table I would put in front of any technical reviewer. It is the answer to \"is this just an LLM\"."
- P:138 "I cannot make the model itself deterministic in the sense of guaranteed-correct, and anyone who promises that is selling something." / "the system has a correct answer path which does not require a model at all. That path is what the first slice ships."
- P:144 "The system does not use a heavyweight retrieval-augmented-generation pipeline, and it does not reuse an evaluation harness built for a different problem."
- P:148 "That is the whole of it."
- P:150 "because picking a database before knowing the query shapes is how these projects end up with three stores and no truth."
- P:157 "History is the product. Overwrites destroy the only defensible record."
- P:168 "That is the only way the numbers mean anything, and it is the direct answer to \"the earlier model failed a basic test\"."
- P:172 the list. P:174 "**Those seventeen cases have been graded, and all seventeen pass.** Replaying the same inputs reproduces identical output, and the run makes no external calls."
- P:176 "The cases run on synthetic placeholder data only. Nothing has been validated against client data or a real-data runtime. The grader checks the answer objects the system emits; it does not inspect the internals of how they were produced."
- P:180 "Thresholds come from a measured baseline or a declared risk tolerance — never from a round number chosen to look good."
- P:189 "**Permanent gates at every phase:** zero permission leakage; no model-authored probability anywhere in an answer; ..."
- P:195 "The on-premises framing is mine; the no-third-party constraint comes from the client by way of Vinay. I have designed to that envelope rather than around it."
- P:198 "the slice runs locally with no external calls; the browser binds to loopback only; no CDN, telemetry, analytics or external API; audit records hold identifiers, hashes, roles and outcomes rather than source text"
- P:199 "That gate is not mine to open."
- P:206 "They are listed as inputs, not as requests I am making on the client's behalf."
- P:209 "**Rights, consent, retention and residency in writing**, per source class."
- P:214 "**The earlier model's inputs and outputs**, especially its judgement on the show it got wrong. That is the cheapest negative test set available."
- P:215 "**A hit-test set** of shows whose outcome is already known."
- P:217 "**The on-premises hardware envelope**, and who operates it."
- P:229 "No number without a back-tested model, a named target and intervals; the answer contract has no probability field to fill"
- P:230 "Ratings move with cricket, the league season, competition and seasonality"
- P:234 "Five teams, twelve jobs, one memory"
- P:235 "**Over-claiming our own evidence** | The failure mode of this project's own documentation"
- P:257 "It does not claim the client requires a proof of concept. The meeting says the proposal does not need one."
- P:262 "An earlier scorecard was arithmetically inconsistent and was withdrawn; selection is by hard gates."
- P:263 "It claims the wrongness is visible, cited, bounded and reviewable by a human."
- A:15 "Complexity is admitted by evidence, not by taste."
- A:63 "Each boundary is a place where untrusted content crosses into a trusted decision, so each needs a named control rather than a convention."
- A:68 "File bytes and extracted values"
- A:70 "Restricted rows and side-channel counts"
- A:71 "Schema validation; citation existence check; forbidden-language scan; abstain on failure"
- A:87 "A missing identifier becomes an unresolved sentinel, never a generated identity"
- A:93 "A citation is valid only when the identifier and version exist, the hash matches the registered version, and the caller may access it. **A source identifier without a version is invalid.**"
- A:95 "Existing fixtures carry their own frozen identifiers. The integration adapter preserves those exactly rather than rewriting them to the shape convention, because rewriting a frozen identifier would invalidate a frozen citation."
- A:113 `"rights_id": "RGT-..."`
- A:114 `"locator": {"type": "sheet_cell", "sheet": "...", "cell": "..."}`
- A:126 `"start_tc": "00:12:30:00", "end_tc": "00:14:05:00"`
- A:135 "`mapping_confidence` is deliberately qualitative. A numeric confidence on a parsed timecode is exactly the false precision this design forbids."
- A:149-150 confidence block.
- A:164 "there is no `probability` field to populate, deliberately;"
- A:173 `"unit": "TVR"`
- A:177 "That record is what turns a memory into an institution."
- A:183 outcome enum.
- A:184 `"citations": ["SRC-...@v1"]`
- A:188 `"rationale": "...",` / A:189 `"limits": "...",`
- A:191 `"external_calls": 0`
- A:201 "The hardest engineering in this project is alignment."
- A:203 "Minute offset is `observed_at − broadcast_at`, both carrying an explicit timezone or offset."
- A:204 "A scene interval is half-open, `[start, end)`. A minute belongs to a scene only if its **start** falls inside the interval."
- A:205 "An open-ended scene means minutes at or after its start are **unassigned**, with a reported join gap."
- A:209 "Duplicate keys resolve by a declared rule, and the shadowed row stays visible."
- A:210 "The output digest covers normalised inputs, config and output, so a shuffled equivalent input yields identical bytes."
- A:212 "the aligner takes eight scenes, aligns two, and abstains on six with named defect codes — an undeclared episode, an inferred episode window, and a conflict between minute index and timecode. Abstaining on three quarters of a defective fixture is the correct outcome. A system that silently filled those scenes would be producing fiction."
- A:231 "No authorised evidence | Abstain — no evidence, or permission denied"
- A:235 "Conflicting current evidence | Abstain — conflicting evidence | A silent winner chosen by ranking"
- A:244 "This is the mechanism that keeps the architecture honest after the proposal is signed."
- A:254 "the design would require rebuilding the orchestration layer rather than reusing the existing one"
- A:288 "The Show Memory test suite includes an agent-attempted approval that must be refused and leave the claim proposed; that test passes."
- A:294 "Roles are explicit inputs from an authoritative local identity layer."
- A:295 "Filtering happens **before** retrieval and before any existence-sensitive count."
- A:296 "Permission denied is distinct from not found, and the denial message must not identify the restricted record, its title, excerpt, hash, locator or count."
- A:304 "Derived checks are recomputed from the fixture at grade time rather than trusted from the candidate — the expected canonical row order, the out-of-scope claim set, the expired claim set, the resolved conflict group and the probability-leak token list are all recomputed, never read from the output under test."
- A:306 the 15-item list.
- A:308 "It cannot come from a round number chosen for presentation."
- A:310 "**Why this matters commercially.** ... A frozen, hashed case set is the contractual form of \"we agreed in advance what right means\"."
- A:318 "This is the differentiating, client-specific governed layer. It stays behind tests"
- A:323 "The existing research harness stays outside the product boundary"
- A:332 "This section exists so that no claim in the proposal can be read as stronger than the evidence behind it."
- A:334 "**Built and passing.** A sealed baseline evaluation passes its frozen case set with zero external calls. ... A local browser workbench has a passing test suite that includes the replay contract."
- A:336 "**Frozen and graded.** The seventeen-case evaluation described in section 10 was frozen and hashed before any candidate output existed, and has since been graded. All seventeen cases pass."
- A:338 "The grader checks the answer objects the system emits; it does not inspect the internals of how they were produced. And this evaluation is not a substitute for an independent review of the system by someone who did not build it."
- A:340 "Each of these is a boundary, not a gap."
- A:346 "Every write is idempotent by record identifier and version, and safe to replay."
- A:350 "A failed index rebuild is reconstructed from canonical relational state. **The index is never the truth.**"
- A:351 "Rollback disables the new adapter and reverts to the last known-good artefact set."
- A:352 "No destructive rollback or source deletion is authorised by this design."
- A:358 "The research and development harness — multi-worker orchestration, task dispatch, evaluation runs — is not the product."
- A:360 "the fastest way to make a system like this unmaintainable is to let the scaffolding become the product."
- A:366 "Recorded so the dissent is not lost."
- A:368 "**The argument for graph-first.** ... *My response:*"
- A:372 "**The argument against starting with Run.** Run is unglamorous, and Create carries the leadership ambition. *My response:*"
- A:374 "If the client's real data turns out to have no usable scene identifiers or timecodes, Scene Lab's value collapses"

Good. Now write the report. Keep it dense and organized. I'll avoid over-long tables where prose is clearer, but B and C benefit from tables.

Length: this needs to be long. That's the job. I'll be efficient with words.

### ASSISTANT  2026-12-12T15:59:17.825Z
# Cold review: `01_Technical_Proposal.md` (P, 270 lines) and `02_Architecture_Appendix.md` (A, 374 lines)

Read both files fully. No other file opened. Line numbers below are exact.

---

## A. Built-it or assembled-it?

**Both, and the seam is visible.** Roughly 15% of this is written by someone who has debugged a timecode join. The other 85% is a position paper wearing a specification's clothes.

### The passages that prove real scars

These could only be written by someone who has been bitten:

- **P:74–78** — "scene intervals are half-open, and a minute belongs to a scene by its **start** offset only; an open-ended scene never absorbs the minutes that follow it; shuffling the input rows produces the same output bytes; a missing scene or episode identifier becomes an unresolved sentinel, never an invented identity; overlapping scenes are reported, not silently partitioned."
  The open-ended-scene rule is a bug someone hit. Nobody invents that rule for a proposal. Same for order-independence and the overlap-not-partitioned rule.
- **A:205** — "An open-ended scene means minutes at or after its start are **unassigned**, with a reported join gap. They are never attached to the previous scene or to the end of the episode."
- **A:209** — "Duplicate keys resolve by a declared rule, and the shadowed row stays visible." The instinct to keep the shadowed row is a scar.
- **A:212** — "the aligner takes eight scenes, aligns two, and abstains on six with named defect codes — an undeclared episode, an inferred episode window, and a conflict between minute index and timecode."
  Reporting a 25% resolution rate on a fixture you built yourself, and calling it correct, is the single most credible sentence in either document.
- **A:304** — "Derived checks are recomputed from the fixture at grade time rather than trusted from the candidate — the expected canonical row order, the out-of-scope claim set, the expired claim set, the resolved conflict group and the probability-leak token list are all recomputed, never read from the output under test."
  This is someone who has caught a grader grading itself. Specific and expensive to know.
- **A:295** — "Filtering happens **before** retrieval and before any existence-sensitive count." Knows the count side-channel.
- **A:350** — "A failed index rebuild is reconstructed from canonical relational state. **The index is never the truth.**"
- **P:135 / A:135** — "A numeric confidence on a parsed timecode is exactly the false precision this design forbids."

### The passages that give away assembly

- **P:115** — "Seven layers. Each has one job and a defined failure behaviour."
  **This is false about its own section.** Reading P:117–123, layers 1, 4 and 7 have a failure clause; layers 2, 3, 5 and 6 have none. A claim about the document that the document does not satisfy, in the sentence immediately preceding the evidence.
- **P:146** — "It climbs a fixed ladder and stops at the first rung that answers the question: exact key lookup, then structured filter, then lexical full-text search…"
  The ladder's stop condition is the entire mechanism, and "answers the question" is never defined. There is no acceptance criterion for a rung. This is the retrieval design's core and it is a sentence.
- **P:41** — "The three pools are lenses over that memory, not separate systems." Metaphor, not mechanism. No document says what a "lens" is in code.
- **P:43** — "each is enforced by a component rather than by policy text" — and then four properties are listed as prose. The components are not named against the properties.
- **P:60** — "The graph answers *what is connected to what*. The ledger answers *what we believe and on whose authority*. The metric store answers *what was measured*."
  Triadic restatement of the table 4 lines above. Classic generated-prose cadence, zero new information.
- **P:92** — "the idea bank, story doctor, story room, audience simulator, movie reckoner, adaptation advisor and production sentinel."
  Eleven coined product names in a document whose own status line (P:5) says "No vendor, model, hardware or cloud is selected here." This is a product roadmap formatted as an architecture.
- **P:144** — "and it does not reuse an evaluation harness built for a different problem."
  An unexplained jab at an unnamed artifact. The outside engineer has no referent. Same for the five separate references to "the earlier model / the earlier vendor / a prior model / the earlier system" (P:19, P:168, P:228, P:262, A:310).
- **A:318** — "This is the differentiating, client-specific governed layer. It stays behind tests"
  Sales adjective plus a broken sentence. Nobody who writes code writes "It stays behind tests."

**Verdict on A:** the alignment section (A:199–212) and the grader-discipline paragraph (A:304) are genuine. The remaining ~600 lines are taxonomy, aphorism and self-defence. The document is an argument that has been labelled an appendix.

---

## B. Internal vocabulary, invented jargon, coined names

| Term | Lines | Defined? |
|---|---|---|
| **Show DNA** | P:15, P:104, P:213 | **No.** Capitalised as an entity. Never defined in either document. |
| **track** (as a decision area) | P:32, P:103, P:184; A:144 `"decision_area": "story\|track\|making"` | **No.** Production jargon; an outside engineer cannot parse the enum. |
| **making** | A:144 | **No.** The most opaque enum value in either document. |
| **high point** | P:184 | **No.** Named as a term that must be agreed, appears in **no** schema or contract. A required taxonomy term with no home in the data model. |
| **emotion tags / trope tags / emotion taxonomy** | P:56, P:213; A:127 | **No.** A:127 has `"emotion_tags": [], "trope_tags": []` as empty arrays with no element type, against a taxonomy the document admits does not exist yet (P:184). |
| **hit-test set** | P:215 | **No.** Listed as required input #8. Undeliverable because undefined. |
| **pre-pitch filter criteria** | P:213 | **No.** |
| **TVR** | A:173 `"unit": "TVR"` | **No.** Never expanded. |
| **frozen** (test set / requirement / paraphrase set / multi-hop set / case set) | P:109, P:159, P:160, P:168, P:172; A:218, A:223, A:224, A:246, A:248, A:304, A:306 | **No.** Used ~12 times as the central evidential mechanism, never once defined operationally. Is it a hash? A read-only directory? A signature? |
| **sealed** | A:304, A:334 | **No.** A second word for the same undefined concept, used alongside "frozen." |
| **unresolved sentinel** | P:77; A:87 | **No.** Load-bearing rule with no data structure (see D.3). |
| **defect record / defect codes** | P:117; A:36, A:212, A:269 | **No.** No schema, no enum. Three codes are named in passing at A:212; the code list does not exist. |
| **replay digest / output digest** | P:119; A:37, A:190, A:210, A:334 | **Partially** (A:210 says it "covers normalised inputs, config and output"). Algorithm, canonicalisation, serialisation, float formatting: all absent. |
| **Ask the Brain** | P:84 | Coined product name. Glossed by its heading only. |
| **Scene Lab** | P:66, P:68; A:334 | Coined. Also given two jobs: "deterministic ingestion" (P:68) and "aligns minutes to scenes" (A:334). |
| **Show Memory** | P:66, P:80, P:82; A:33, A:288, A:334 | Coined, and **means three different things**: the first slice (P:66), a module with a test suite (A:288), and a store component (A:33 `[Show Memory + ledger]`). |
| **Show Pulse** | P:106 | Coined, capitalised like a shipping product, listed under "gated options rather than promises." |
| **movie reckoner / story doctor / story room / audience simulator / adaptation advisor / production sentinel / idea bank** | P:92, P:102–107 | Coined. Six-to-ten-word glosses only. Inconsistent capitalisation between P:92 (all lowercase) and the table at P:102–107 (title case) — same components, 10 lines apart. |
| **value pools** | P:27 | Consulting jargon. |
| **wording helper** vs **model inference** | P:123 vs A:322 | Same component, two names, one of them coy. |
| **offline mode** | P:232 | Appears once, in a risk-table cell. Never architected. |
| **shadow-mode period** | P:107, P:187 | Named as a gate, never as a mechanism. |
| **the existing research harness / orchestration layer / control plane** | A:74, A:254, A:323, A:356, A:358 | **No.** A hard dependency and a kill criterion (A:254) rest on a component the client has never been shown. |
| **Vinay** | P:195 | A person, no role given. A client privacy constraint is sourced "by way of" an unnamed intermediary. |
| **the earlier model / earlier vendor / prior model / earlier system** | P:19, P:168, P:228, P:262; A:310 | Never named. P:214 then asks the client to supply "The earlier model's inputs and outputs." |
| **Hinglish** | P:162, P:231 | Not expanded. |
| **cricket / the league season** | P:230 | Assumes the reader knows the client's ratings are confounded by a cricket season. Never established. |
| **"Five teams, twelve jobs"** | P:234 | Never enumerated, never cited, used as a slogan in a risk-table cell. |
| **fabricated / public_synthetic** | A:109–110 | Coined enum values. |
| **config hash / input_hashes** | P:133; A:190 | Scope of "config" undefined. |

---

## C. Filler, hedges, padding

**Rhetorical closers and aphorisms (assert completeness or virtue instead of stating a fact):**

- P:148 — "That is the whole of it." (The section has not earned it: no stop criterion, no ranking function, no as-of semantics.)
- P:157 — "History is the product. Overwrites destroy the only defensible record." Two aphorisms in one table cell; the second is an overstatement.
- P:150 — "because picking a database before knowing the query shapes is how these projects end up with three stores and no truth." (Ironic: this design has three stores.)
- P:90 — "This is the part that makes the system institutional rather than personal." Zero information. **Repeated at A:177** — "That record is what turns a memory into an institution."
- A:15 — "Complexity is admitted by evidence, not by taste."
- A:212 — "A system that silently filled those scenes would be producing fiction."
- A:244 — "This is the mechanism that keeps the architecture honest after the proposal is signed."
- A:350 — "**The index is never the truth.**"
- P:263 — "It claims the wrongness is visible, cited, bounded and reviewable by a human." Four adjectives; "bounded" by what is never said.

**Strawmen — arguing against a position nobody is recorded as holding:**

- P:21 — "The consequence is not \"we need AI\"."
- P:109 — "**no component enters the product because it is impressive.**" Who proposed that?
- P:138 — "anyone who promises that is selling something." (In a sales document.)
- P:144 — "it does not reuse an evaluation harness built for a different problem."

**Absolutisms that are not true:**

- P:168 — "That is the only way the numbers mean anything." Post-hoc held-out evaluation also means something.
- P:157 — "the only defensible record."
- P:180 — "Thresholds come from a measured baseline or a declared risk tolerance — never from a round number chosen to look good." **Repeated at A:308.** And then *not one threshold appears anywhere in either document.* The discipline is asserted twice and exercised zero times.
- P:189 — "**Permanent gates at every phase:** zero permission leakage; no model-authored probability anywhere in an answer; no causal sentence tied to a single rating movement; … zero external calls from the local slice." Four of five are properties of unwritten software, stated as absolutes. "Zero permission leakage" is undefined — timing? count? error text?

**Padding and throat-clearing:**

- P:11 — "The creative teams already have the data. What they do not have is a place where a decision, its evidence and its outcome stay attached to each other." Slogan.
- P:27 — "It is three value pools with different data and different cost of error." The table carries the content.
- P:52 — "Keeping these distinct is what stops the system confusing a fact with an opinion."
- P:60 — the triadic restatement (quoted above).
- P:176 — "Three limits travel with that result and should be read alongside it." Verbal tic; "travel with."
- P:206 — "They are listed as inputs, not as requests I am making on the client's behalf." Section 11 is titled "Required inputs" and says "Without these, Phase 1 cannot start." They are requests. The disclaimer is a rhetorical move a client will see through.
- A:63 — "so each needs a named control rather than a convention." Fine as a definition; the table beneath then names a control for each boundary, which is good.

**Duplicated content across the two documents (padding by repetition):**

| Content | Proposal | Appendix |
|---|---|---|
| Threshold policy | P:180 | A:308 |
| The case-coverage list | P:172 | A:306 |
| The three evaluation limits | P:176 | A:338 |
| "institutional" flourish | P:90 | A:177 |
| "all seventeen pass" + replay + zero external calls | P:174 | A:336 |

---

## D. Is the architecture specified? Could you build from it?

**No. You could build a direction. You could not build a system, and you could not size hardware, and you could not write the first migration.**

### D.1 No data model
P:118 lists entities in prose — "Shows, episodes, scenes, timecodes, minute ratings, entities and aliases, learning claims, decisions, feedback, rights assertions, permissions." P:56 adds "characters, arcs, tropes, … pitches, people." A:§4 gives five JSON blobs with `...` for most values.

No schema. No field types beyond a handful. No keys, no cardinality, no nullability, no constraints, no indexes.

Dangling references with no defining table anywhere:
- `rights_id: "RGT-..."` (A:113) — no rights record exists.
- `permission`, `required_role` (A:154) — no permission or role record exists.
- `owner`, `approver`, `reviewer` (A:131, A:151) — no actor/identity record exists.
- "rights assertions, permissions" (P:118) — no contract.
- "arcs", "people", "pitches" (P:56) — no contract. `characters` appears at A:127 as `[]` with no element type.
- `support`, `counterevidence`, `unknowns`, `missing_joins` (A:185) — empty arrays, element schema undefined.
- `provenance.input_hashes: {}` (A:190) — hashes of what, exactly.

**Direct contradiction:** A:86 says Episode id is `EP-<SHOW>-<EPISODE>`. A:125 gives `"show_id": "...", "episode_id": "..."`. The identifier convention and the record contract disagree.

### D.2 `confidence` is an undefined probability in disguise
A:149–150 — `"confidence": {"type": "evidence_coverage", "level": "partial", "basis": "one synthetic observation"}`.
A:164 — "there is no `probability` field to populate, deliberately". A:135 — "`mapping_confidence` is deliberately qualitative."
So the claim record *does* carry a `confidence` object with a `type` and a `level`, and neither enum is enumerated. A reviewer will ask whether `level` is a probability with a different name, and the document cannot answer.

### D.3 The unresolved sentinel is structurally impossible as specified
P:77 — "a missing scene or episode identifier becomes an unresolved sentinel, never an invented identity." A:87 repeats it. But A:124 makes `scene_id: "SCN-..."` a field of the Scene record, and A:87 gives Scene the shape `SCN-<SHOW>-<EPISODE>-<SCENE>`.
If you may not generate an identity, what is the sentinel's primary key? What is its `scene_index`? Is it a row in the scene table, a separate table, or an in-memory marker? Unspecified. This is a load-bearing rule with no data structure behind it.

### D.4 Alignment is under-specified at exactly the point it claims to be specified
A:201 — "The hardest engineering in this project is alignment. The rules are therefore written as testable statements." Then:

- **The rules operate on fields the contract does not have.** A:203 — "Minute offset is `observed_at − broadcast_at`, both carrying an explicit timezone or offset." The metric observation contract (A:170–174) has `minute_start: 0, minute_end: 1` — integers, no `observed_at`, no `broadcast_at`, no timezone field. **The rule and the record contract are mutually inconsistent.**
- **No frame rate.** A:126 — `"start_tc": "00:12:30:00", "end_tc": "00:14:05:00"`. That is HH:MM:SS:FF. 25? 30? 29.97 drop-frame? Never stated. Half-open interval comparison at frame resolution with an unstated frame rate is not implementable, and 29.97 drop-frame broadcast timelines make it genuinely hard — a difficulty the document never acknowledges.
- **No minute-to-frame boundary rule.** What is a "minute" against the frame grid?
- **No tolerance, no rounding.** `minute_end - minute_start != 1` is unhandled.
- **A:209 — "Duplicate keys resolve by a declared rule"** — and the rule is declared nowhere. This is the most common source of silent corruption in this class of pipeline, and "a declared rule" is treated as equivalent to declaring it.
- **"the shadowed row stays visible"** — visible where? In the alignment record? A table? The UI?
- **A:210 — the digest has no algorithm.** No canonical serialisation, no field order, no float formatting, no hash function. "Identical bytes" (P:76, A:334) is claimed with no specification of what bytes.
- **Rules 3, 4, 6, 7 have no named test.** The rules are "written as testable statements" and then four of the eight are not tested in the 17-case list (A:306). No case for overlapping scenes, duplicate keys, open-ended scenes, naive timestamps, or unknown timezones — all named as rules at A:205–207.

### D.5 As-of semantics are entirely absent
P:86 — "one question, one show, one decision area, one role, one as-of date." A:222 lists "as-of date" as a structured filter. A:29 — "workflow and as-of selection."
The claim record (A:153) carries `valid_from`, `valid_to`, `review_date`, `status`, `revision_history` — four overlapping temporal concepts. Nothing states whether as-of is valid-time, transaction-time, or bitemporal, or how these interact. "What did we believe on 1 March about a claim valid from 1 January" is unanswerable from this document. This is the core of the "institutional memory" pitch and it is unspecified.

### D.6 No interfaces
P:§6 lists seven layers. A:§2 draws a box diagram with arrows. There is not one function signature, one endpoint, one CLI command, one request schema. P:123 — "A local browser workbench and a command-line replay path that must render the same domain answer" — same answer in what serialisation? The Application boundary (A:26–29) lists four responsibilities and zero inputs or outputs. A:334 asserts the workbench has a passing test suite; it is never described anywhere.

### D.7 Zero performance or volume numbers in 644 lines
Not one latency target, row count, storage estimate, concurrency target, query shape, or index strategy. Meanwhile P:217 asks the client for "**The on-premises hardware envelope**, and who operates it." **You cannot size hardware from a document with no volumes and no query patterns.** A senior reviewer will notice this in the first five minutes. A:246 requires that "storage, indexing, latency and operational cost are measured" before adding vectors, but no baseline exists to measure against.

### D.8 No concurrency model
Two humans confirming the same claim. Two alignment runs on the same dataset. A read during a write. An as-of query during an append. The ledger has a human-driven state machine (A:273–286) and no locking or optimistic-concurrency strategy. "Every write is idempotent by record identifier and version" (A:346) — idempotent against what? Retry, concurrent writers, version collision? Unsaid.

### D.9 No schema-evolution or migration strategy
The system's central claim is append-only versioned history. There is no described path for adding a field to the Scene contract, no answer for what happens to v1 records, no migration procedure. A:351 — "Rollback disables the new adapter and reverts to the last known-good artefact set." What is an artefact set, where is it stored, who triggers rollback, and what is the rollback for a relational migration? Nothing.

### D.10 Security is thin, and partly self-contradictory
- **No encryption story at all.** P:200 lists "a specific encryption product" as undecided. Nothing on at-rest, in-transit, key management, or whose responsibility it is.
- **Identity is an adjective.** A:294 — "Roles are explicit inputs from an authoritative local identity layer." LDAP? AD? OIDC? A file? "Authoritative" is not a mechanism.
- **The permission model is silently coupled to a deferred vendor choice.** P:156 — "Row-level policy in the same relational store." Row-level security with filter-before-search and no existence leakage is a specific RDBMS capability. P:150 and A:5 say no vendor is selected. The permission design is not portable across candidates, and the document does not notice.
- **The search index becomes a second source of permission truth.** A:70 — "Filter before search and before ranking; withhold restricted existence entirely." A:319 puts lexical search in the buy/partner bucket behind an adapter. Filtering before search with an external index requires replicating permissions into the index — which contradicts A:350, "**The index is never the truth.**" The tension is never acknowledged.
- **No prompt-injection handling.** A:68 declares "File bytes and extracted values" untrusted. A:297 — "No model adapter receives rows the caller cannot see." Good. But nothing addresses a deck containing "ignore previous instructions." The threat model covers permissions and citations, not adversarial content in ingested sources — and this system is designed to eventually feed retrieved text to a model. A senior reviewer will flag this.
- **Audit cannot reconstruct a disputed answer.** P:198 / A:73 — "Identifiers, hashes, roles and outcomes only; no source text or secrets." But the answer object (A:188–189) contains free-text `rationale` and `limits`, and `support`/`counterevidence` derived from source text. Whether those are audited is unstated. The privacy-preserving audit may be unable to answer "why did the system tell me X in March."
- **No audit tamper-evidence, no retention, no backup test.** A:319 lists backup/restore as an acceptance gate for the storage layer; nobody is assigned to it and no restore test is described.
- **Retention contradicts never-delete.** P:209 requires "retention … in writing, per source class." A:352 — "No destructive rollback or source deletion is authorised by this design." P:212 asks for "Raw focus-group and survey material." An immutable, never-deleted store with a retention obligation is a direct contradiction with a real compliance exposure, and the document does not resolve it.

### D.11 The core answer logic is a black box
A:47–51 and P:122 list outputs. The algorithm is absent. How is `support` assembled? How is `counterevidence` found — inverted retrieval, or an explicit field? What is the decision rule for `evidence_mixed`? What counts as "conflicting current evidence" (A:235) — two confirmed claims with opposite outcomes in the same scope? What when scopes partially overlap, one claim scoped to a show and another to a scene? **This is the hardest logic in the product and it is a one-word table cell.**

### D.12 The two enforcement mechanisms are named and never specified
- A:71 — "forbidden-language scan." What language? A regex list, a classifier? What is the false-positive rate, and what happens on a false positive — abstain, which destroys the answer path?
- A:48, A:71, A:93 — citation verification. A:93 states the rule well: "A citation is valid only when the identifier and version exist, the hash matches the registered version, and the caller may access it." But A:114 gives the only locator type as `{"type": "sheet_cell", "sheet": "...", "cell": "..."}` — a spreadsheet cell has no independent hash. The Source record hashes a file (A:107). **A span citation into a sheet cell cannot satisfy "the hash matches the registered version."** The rule is unsatisfiable for the only locator the design defines.
- The permanent gate "no model-authored probability anywhere in an answer" (P:189) rests on an unspecified scan over two free-text fields (`rationale`, `limits` — A:188–189). Free text is exactly where a probability or a causal sentence gets written.

### D.13 The answer schema cannot satisfy the proposal's own citation rule
P:60 — "A recommendation is assembled across all three and **must cite into all three**."
A:184 — `"citations": ["SRC-...@v1"]` — source citations only. Learning claims are cited as `LM-<STABLE_ID>@<VERSION>` (A:88), decisions as `DEC-<STABLE_ID>@<VERSION>` (A:89), metrics carry `source_id`/`source_version`. There is no field in the answer object that can hold a claim citation or a metric citation. **The proposal's mandatory citation rule is unsatisfiable with the appendix's answer schema.**

### D.14 Permission-denied is simultaneously distinct and merged
A:296 — "Permission denied is distinct from not found." A:231 — "No authorised evidence | Abstain — no evidence, **or permission denied**." A:183 puts `abstain_no_evidence` and `permission_denied` in the same `outcome` enum. The permission model insists on the distinction; the outcome contract collapses it.

### D.15 No ingestion path from the client's real world
P:17 — "Minute-level ratings are published" — by whom, in what format, at what cadence, via what mechanism? Never stated. File drop, API, manual upload? Who owns the pipeline? What happens when a weekly file is late? The first slice's primary input has no described acquisition path. There is no integration section in either document.

### D.16 No user workflow
P:227 — "delivered into existing rituals." Which rituals? What does a creative exec do on Monday morning? No screens, no flow, no sample answer, no CLI example. The only user-visible artefact in 644 lines is a JSON blob with empty arrays (A:181–193). A creative team is not reading that, and the document never says what they see instead.

---

## E. Are the claims honest?

**The honesty discipline is real and better than 95% of what gets sent to clients.** P:235, P:255–264, A:330–340 are genuinely good practice. The specific overstatements are these:

**E.1 The headline number is miscounted — in both documents.**
P:172–174 — "Seventeen evaluation cases were written… **Those seventeen cases have been graded, and all seventeen pass.**"
A:306 — "Seventeen cases, all of which must pass: source fidelity; date and time alignment; out-of-order rows; citation and version resolution; scope limitation; expiry and review; permissions; conflicting evidence; no causal claim from a single rating movement; no model-generated probability; unresolved scene joins; proposed versus human-confirmed; leave-as-is; the replay contract; and an integrated scene-aligned slice."
**Count that list: fifteen items.** Two cases are unaccounted for, identically in both documents. A reviewer will count it in thirty seconds, and it undermines the one number the author chose to publish.

**E.2 Five test artefacts, zero names, zero paths, zero dates.**
A:334 — "A sealed baseline evaluation passes its frozen case set"; "The Show Memory module has a passing test suite"; "Scene Lab aligns minutes to scenes deterministically"; "A local browser workbench has a passing test suite that includes the replay contract." A:336 — the seventeen-case evaluation. A:288 — "The Show Memory test suite includes an agent-attempted approval… that test passes."
Five distinct claimed artefacts. Not one repository, commit, path, test count, coverage figure, run date, frozen hash value, or reproduction command. "the case set was hashed before scoring" (P:172) publishes no hash. **The claims are unfalsifiable as presented**, and an outside engineer cannot distinguish them from assertion.

**E.3 The zero-external-calls claim is evidenced by the output under test — violating the document's own rule.**
A:304 — checks are "recomputed… never read from the output under test." A:191 — the answer object contains `"external_calls": 0`. P:174 / A:336 — "the run makes no external calls." A self-reported counter in the candidate output is the only stated evidence. The document's own anti-gaming rule forbids exactly this.

**E.4 The grader cannot detect a fixture-specific hardcode, and the document says so without reconciling it.**
P:176 / A:338 — "The grader checks the answer objects the system emits; it does not inspect the internals of how they were produced." Stated as a limit (good), then P:174 asserts "all seventeen pass" as headline evidence without noting that this limit means the grader cannot distinguish a computed answer from an expected answer written into the implementation. A:304's defence covers the grader trusting the *candidate*; it does not cover the *implementation* being fixture-specific. Two different failure modes, treated as one.

**E.5 "Correct answer path" conflates two senses of correct.**
P:138 — "the system has a correct answer path which does not require a model at all. That path is what the first slice ships." P:263 — "it does not claim the system cannot be wrong." The first sentence means reproducible; the reader will hear it as accurate. A reviewer will catch this.

**E.6 Determinism is presented where correctness is implied.**
A:334 — "Scene Lab aligns minutes to scenes deterministically: re-running it on a shuffled copy of the same fixture produces a byte-identical digest." Order-independence is a real property and proves nothing about correctness. A:212 says on the defective fixture it "aligns two, and abstains on six." **No resolution rate on a non-defective fixture is ever given, because no non-defective fixture is described.** The reader cannot tell whether the aligner works at all on good data. A material omission dressed as a success.

**E.7 "The hardest engineering" is a claim the document cannot know.**
A:201 — "The hardest engineering in this project is alignment." A:374 concedes "If the client's real data turns out to have no usable scene identifiers or timecodes, Scene Lab's value collapses." If alignment may be trivial or impossible, calling it the hardest engineering is premature.

**E.8 The founding negative requirement has no exhibit.**
P:19 — "A prior model rated a market-wide hit as a likely failure and produced generic advice. That failure is the most useful input to this design." No model, no show, no date, no input, no output. P:214 then asks the client to supply "The earlier model's inputs and outputs, especially its judgement on the show it got wrong. That is the cheapest negative test set available." **The architecture's founding constraint rests on a failure the author cannot currently produce.** A reviewer will ask to see the artefact.

**E.9 The problem statement's latency claim is never quantified.**
P:17 — "mapping those minutes onto scenes is done by hand and only on request, so the signal arrives after the decision window." How long does manual mapping take? How long is the decision window? Neither is measured. If mapping takes two days and the window is two weeks, the problem does not exist. The entire justification for building this depends on an unmeasured latency gap.

**E.10 Unsupported assertions in the problem statement.**
P:15 — "A new executive starts from zero, and when someone leaves the learning leaves with them." No evidence of attrition or of executives starting from zero.

**E.11 An absolute rule contradicted two lines later.**
A:93 — "**A source identifier without a version is invalid.**" A:95 — "Existing fixtures carry their own frozen identifiers. The integration adapter preserves those exactly rather than rewriting them to the shape convention." No rule for which wins when a frozen fixture identifier has no version.

**E.12 "Not requests" is a framing the client will see through.** (See C, P:206.)

**E.13 A self-reported process failure, with the consequences unaddressed.**
P:262 — "An earlier scorecard was arithmetically inconsistent and was withdrawn; selection is by hard gates." Did the inconsistency affect only the scorecard, or any conclusion drawn from it? Unstated. This tells the client the author has shipped arithmetically inconsistent work and is now the person auditing them.

**E.14 A negotiation position sourced to an unrecorded meeting.**
P:257 — "It does not claim the client requires a proof of concept. The meeting says the proposal does not need one." No date, no attendee, no minute. It disclaims the strongest possible evidence on the authority of an unrecorded meeting.

**E.15 "Zero permission leakage" as a permanent gate on unwritten software** (P:189, A:246). Untestable in advance, and undefined as to vector — timing, count, error text.

**E.16 The evaluation gates reference a baseline that does not exist.**
P:185 — "a creative reviewer accepts the cited answers on a sampled set; the abstention rate is acceptable to them." P:186 — "audience simulation calibrated against real focus-group findings." P:187 — "back-tested error beats the current human estimate on the agreed set." Acceptable to whom, at what rate, on what sample? The "current human estimate" is never characterised, so "beats" is undefined. A:324 — "**Keep as the comparison baseline**" — "Retired only when the same task is faster, equally traceable, and accepted by the named user." Faster by how much? Equally traceable by what measure? The baseline that every gate is judged against is never specified.

---

## F. Self-congratulatory, defensive, apologetic, process-narrating

This is the most consistent stylistic flaw in both documents. **I count at least 24 instances.**

**Self-congratulatory:**
- P:129 — "This is the table I would put in front of any technical reviewer. It is the answer to \"is this just an LLM\"."
- P:138 — "anyone who promises that is selling something."
- P:148 — "That is the whole of it."
- P:157 — "History is the product."
- P:235 — "The failure mode of this project's own documentation"
- A:212 — "A system that silently filled those scenes would be producing fiction."
- A:244 — "This is the mechanism that keeps the architecture honest after the proposal is signed."
- A:340 — "Each of these is a boundary, not a gap."
- A:350 — "**The index is never the truth.**"
- P:90 / A:177 — the "institutional" flourish, twice.

**Defensive:**
- P:13 — "all named in the stakeholder interviews rather than invented here"
- P:19 — "The negative requirement the whole architecture is built against"
- P:109 — "no component enters the product because it is impressive"
- P:144 — "it does not reuse an evaluation harness built for a different problem"
- P:168 — "it is the direct answer to \"the earlier model failed a basic test\""
- P:176 — "Three limits travel with that result and should be read alongside it"
- P:199 — "That gate is not mine to open."
- P:206 — "They are listed as inputs, not as requests I am making on the client's behalf."
- A:332 — "This section exists so that no claim in the proposal can be read as stronger than the evidence behind it."
- A:338 — "And this evaluation is not a substitute for an independent review of the system by someone who did not build it."
- A:366 — "Recorded so the dissent is not lost."
- **P:255–264, the whole of §14 "What this document does not claim"** — eight bullets of pre-emptive self-defence. Together with §15, that is 15 lines of a 270-line proposal arguing about itself.

**Apologetic / confessional:**
- P:262 — "An earlier scorecard was arithmetically inconsistent and was withdrawn"
- P:257 — "The meeting says the proposal does not need one."

**Process narration (the author explaining how they work, not what the system is):**
- P:35 — "This ordering is my recommendation, not a client instruction."
- P:98 — "Both are recommendations for scope and sequence. Nothing here is scheduled or committed."
- P:195 — "The on-premises framing is mine; the no-third-party constraint comes from the client by way of Vinay. **I have designed to that envelope rather than around it.**" (A distinction without a difference, narrated in the first person.)
- P:235 — a risk-table row about the author's own writing, in a table meant for project risks.
- A:360 — "the fastest way to make a system like this unmaintainable is to let the scaffolding become the product." Preachy, and it reveals scaffolding.
- **A:364–374, "What would change my mind"** — the author arguing with themselves, with "*My response:*" three times (A:368, A:370, A:372), ending on "Where I could be wrong." This is a diary entry, and it is the **last section of the appendix** — the final thing the reader sees.

**Voice.** First person throughout: "I can make", "I cannot make", "my recommendation", "My response", "Where I could be wrong". This is a personal position paper, not an engineering document. That is a legitimate choice for a solo operator, and the document is at least consistent about it — but combined with §14 and A:§15 it reads as a manifesto with a specification stapled on.

---

## G. The single worst thing

**P:172–174 and A:306: "Seventeen evaluation cases… all seventeen pass" — over a coverage list that enumerates fifteen items, published twice, with no artefact, no hash, no path, no command, no date.**

This is the worst thing in the two documents because it is the cheapest to fix, the fastest to detect, and it destroys the only asset the document has. The honesty discipline is the differentiator — P:235, P:255–264, A:330–340 are the reason a client would trust this author over a vendor. And the one hard number the author chose to publish, in the one section the whole proposal leans on, does not match the list printed directly above it. A senior engineer counts fifteen, concludes the author's own headline figure is wrong, and then discounts every other claim — including the four that are true and unusual.

It is compounded by three things in the same passage:
1. A:304 forbids reading evidence from the output under test, and `"external_calls": 0` (A:191) is the only stated evidence for "zero external calls."
2. P:176 / A:338 concede the grader cannot see internals — meaning it cannot detect a fixture-specific hardcode — and the document treats that as a footnote rather than a reason to soften "all seventeen pass."
3. A:334 asserts four more passing artefacts with no names, counts or paths.

**The structural worst thing** — second place, and more damaging over a long engagement — is that there is no data model, no interface, no volume estimate, and no performance target anywhere in 644 lines, while P:217 asks the client to supply a hardware envelope. The document asks the client to answer a question the document gives them no means to answer.

---

## H. Verdict

**No. Do not send this.** A senior client engineering team will find the 15-vs-17 count in the first five minutes, the `observed_at`/`minute_start` contradiction in the next ten, and the absent schema within the hour. The direction is defensible — relational-first, lexical-first, deferred vectors, append-only, human-gated claims, typed abstentions, explicit unresolved buckets is the right shape, and I would agree with it in a design review. But it is a design direction presented as a specification, with an unauditable verification claim attached. Send it in this state and the conversation becomes about the author's credibility rather than the architecture.

### Must fix before sending — blocking, credibility

1. **Fix 17 vs 15.** Publish the 17 case IDs or change the number. Then publish the artefact: case IDs, the frozen hash value, the run date, the exact command to reproduce, the expected digest. If you cannot publish a hash, delete "hashed before scoring" (P:172, A:336).
2. **Publish the code, or downgrade the claims.** A:330–340 asserts "Built and passing" across five artefacts with no repository, commit, path, count or date. Either attach the repo or change every "built and passing" to "designed, not yet built."
3. **Resolve `external_calls: 0` (A:191) as evidence**, given A:304's own rule against reading from the candidate. Show the network-block mechanism.
4. **Resolve A:93 vs A:95.** "A source identifier without a version is invalid" cannot coexist with preserved frozen fixture identifiers without a precedence rule.
5. **Name the "existing research harness" (A:254, A:323, A:358)** or remove the dependency. A kill criterion resting on an undisclosed component is unusable.

### Must fix — blocking, specification

6. **Write the relational schema.** Every entity at P:118 and P:56, with types, keys, nullability, constraints, indexes — including the dangling `RGT-`, permission, role, actor, decision, feedback, alias and rights tables. Reconcile `EP-<SHOW>-<EPISODE>` (A:86) with `"episode_id": "..."` (A:125).
7. **Define the unresolved sentinel as a data structure** and reconcile it with the required `scene_id` primary key (P:77, A:87 vs A:124).
8. **Reconcile A:203 with A:170–174.** The alignment rule needs `observed_at` and `broadcast_at` with timezone; the metric contract has integer `minute_start`/`minute_end` and no time fields.
9. **State the frame rate and the timecode-to-minute boundary rule.** `00:12:30:00` (A:126) is not implementable without it.
10. **Declare the duplicate-key resolution rule** (A:209 says "a declared rule" and declares none).
11. **Specify the digest**: canonical serialisation, field order, float formatting, hash function.
12. **Specify as-of semantics** — valid-time, transaction-time or bitemporal — and how `valid_from` / `valid_to` / `review_date` / `status` / `revision_history` interact.
13. **Specify the conflict-detection rule and the `evidence_worked` / `evidence_mixed` decision rule.** Currently one-word table cells (A:183, A:235).
14. **Specify the forbidden-language scan and citation verification**, including false-positive behaviour and how a sheet-cell span citation satisfies "the hash matches the registered version" (A:71, A:93, A:114).
15. **Reconcile P:60 with A:184.** "must cite into all three" is unsatisfiable with `"citations": ["SRC-...@v1"]`.
16. **Reconcile A:296 with A:231/A:183** on whether permission-denied is distinct from abstention.
17. **Give the answer request schema and one end-to-end worked example** — request, retrieval, answer, rendered. The workbench and CLI (P:123, A:334) are asserted and never described.
18. **Estimate volumes and give query shapes** so the hardware-envelope request (P:217) is answerable: rows per table, markets, segments, episodes, years of history, refresh cadence, target p95.
19. **Resolve retention vs never-delete** (P:209 vs A:352). This is a compliance question, not a preference, and P:212 asks for raw respondent-level material.
20. **Define the identity layer (A:294) and name the RDBMS capability the row-level permission model depends on** (P:156), given P:150 / A:5 defer vendor selection.
21. **Add prompt-injection handling to the trust-boundary table.** A:68 declares source bytes untrusted; nothing addresses adversarial content reaching a model.
22. **Characterise the comparison baseline** (A:324) and every gate threshold (P:185–187). "Acceptable to them", "faster", "beats the current human estimate" are currently unmeasurable.

### Must fix — tone

23. **Delete P:§14** except the two lines that are actual scope facts (no real data; no accuracy figure). Eight bullets of self-defence read as anxiety.
24. **Delete A:§15** or cut it to the "Where I could be wrong" paragraph (A:374). Three "*My response:*" rebuttals are the author arguing with themselves in a client document, and it is the last thing the reader sees.
25. **Delete or rewrite:** P:129, P:148, P:138's "anyone who promises that is selling something", A:340, A:332.
26. **Remove P:262** (the withdrawn scorecard) or move it to a cover email. No engineering content, pure credibility cost.
27. **Remove P:257** or cite the meeting properly.
28. **Cut the cross-document duplication:** threshold policy (P:180 / A:308), case list (P:172 / A:306), evaluation limits (P:176 / A:338), "institutional" (P:90 / A:177). Two documents repeating each other reads as padding.
29. **Rename or delete "Ask the Brain"** (P:84). It costs more credibility with a senior engineering team than the component earns.
30. **Define or remove:** Show DNA, track, making, TVR, hit-test set, high point, pre-pitch filter criteria. `decision_area: "story|track|making"` is unparseable to an outsider.
31. **Replace the eleven coined product names** with descriptive component names, or state that they are the client's own vocabulary and cite where.
32. **Fix "Show Memory" meaning three things** — first slice (P:66), module (A:288), store component (A:33). Pick one.
33. **Give "Vinay" a role** (P:195) or remove the name. A privacy constraint sourced through an unnamed person is not a sourced constraint.
34. **Fix "It stays behind tests"** (A:318).
35. **Delete P:115's "Each has one job and a defined failure behaviour"** or add the four missing failure behaviours. As written it is a false claim about the document, immediately above the evidence.

**Bottom line:** the thinking is sound, the honesty instincts are better than most, and the alignment section is real engineering. The document is nonetheless unready — one checkable arithmetic error on its headline claim, four internal contradictions in the data contracts, and no schema, interface or volume estimate to build or size from. Fix items 1–5 and this becomes sendable with the honest caveats intact. Send it now and the 15-vs-17 count is what the client remembers.
