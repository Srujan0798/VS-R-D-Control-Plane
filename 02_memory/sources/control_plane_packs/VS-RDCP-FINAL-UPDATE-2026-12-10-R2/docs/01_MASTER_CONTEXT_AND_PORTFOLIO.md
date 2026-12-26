# VS-RDCP Master Working Context — 10 December 2026

**Status:** Consolidated working checkpoint after three user evidence batches.  
**Coverage:** WhatsApp exports and embedded attachments; Batch 01 and Batch 02 call materials; final Batch 03 material; latest 10 December project-intake note.  
**Important:** This is a source-grounded working memory artifact, not a claim that all audio has been transcribed or that the local IDE repository was directly edited.

## 1. Control-plane identity and governance

VS-RDCP means **Vault Stack R&D Control Plane**. It is the portfolio memory, governance, prioritisation, source-provenance, reporting and task-routing layer. It is not a sixth product or a project competing with the workstreams.

The current operating split supported by the recorded discussions is:
- **Srujan:** technical R&D ownership, architecture, experiments, engineering outcomes, validation and technical reporting.
- **Vinay Gahlot:** commercial direction, customer/client pathway, partnerships, resources and headcount.
- The 29 November call supports remote work and output quality over physical presence or hours; Vinay described five-to-seven productive hours as preferable to unproductive long hours.
- Vinay's one-to-two-month commercial target in the 29 November call was a goal he proposed, not a contractual deadline or guaranteed sale.
- A September chat mentions an offer letter was being prepared; the supplied exports do not confirm that an offer was issued or establish the final legal/employment/compensation terms. Do not invent a formal title, equity, compensation or legal status.

### Hack7 / operating architecture

The 9 December screenshots in the Vinay WhatsApp export show:
- Central Command — Chief Architect: final decisions, architecture authority, priority management and integration approval.
- Seven **parallel** operating modes, not seven sequential phases:
  1. Council of Kangs — independent model reasoning and adversarial debate.
  2. Hierarchical orchestration — senior architects, specialists and execution workers.
  3. Research integration — papers, algorithms and reproducible technical evidence.
  4. Skills and tool ecosystem — specialist skills, MCP, plugins and CLI tooling.
  5. Harness and loop engineering — context, execution, persistent state, tests, traces, feedback and continuous evaluation.
  6. Graph engineering — dependencies, relationships, DAGs and optimisation.
  7. Dual-layer integration — development-time intelligence and product-time engineering.
- Output flow: Implementation → Evaluation → Refinement → Verified submission.
- Foundations F8–F9, specialist layer A1–A7, protocols P01–P11, P12 continuous evolution and the 30-plugin/tool layer remain separate architectural layers. The plugin catalogue is not the whole of Hack7.
- Existing local VS-RDCP is reported by the user to be current through 9 December. This package is an **incremental update overlay**; it must not replace the local repository or trigger a gratuitous rebuild.

## 2. Current portfolio registry

| ID | Workstream | Current status | Immediate gate |
|---|---|---|---|
| P01 | RAG-RL | Financial evidence engine is the product; current learning-policy experiment does not justify RL adoption. | Client-specific pilot of deterministic evidence workflow; separately design untouched-company scientific evaluation. |
| P02 | Medical Dataset Intelligence | Audio preprocessing/PII-removal trial reported on four Bengali recordings; residual QC remains open. | Close manual review and validation before widening processing or calling the set training-ready. |
| P03 | Vault Vision | Indic OCR product direction active; base selection/smoke result and server readiness require fresh confirmation. | Resolve server blockers, record approved model base and run the documented smoke test. |
| P04 | MediaCell | Commercial media/music dataset sales exploration; explicitly a side activity on 8 Dec, no concrete plan. | Keep in separate workspace/session; no outreach or scope expansion from this package. |
| P05 | Media's Second Brain | Project name registered by the user on 10 Dec; scope not yet received. | Await the user's project brief; then create charter, architecture, protocols and task dispatch. |

**Do not conflate MediaCell (P04) with Media's Second Brain (P05).** They are distinct names and distinct workstreams until the user says otherwise.

## 3. Evidence chronology and project updates

### September–October: OCR direction and data foundation

- **8 September:** Vinay introduced himself from VaultStack AI, said an offer letter was being worked on, and planned to share onboarding resources. The export does not confirm the offer's issuance.
- **9 September:** Vinay said the first focus should be labelling the dataset already available and that he would share the full dataset.
- **30 September:** Vinay stated that SSH access to a 24 GB VRAM GPU would be provided, that company registration was complete, and that Bhashini had not communicated a clear deadline. This is a historical resource statement, not proof that the later server environment was healthy.
- **1 October:** Vinay said the OCR corpus contained around 2 lakh page images (one image per page), with the amount selected for use to be decided. He advocated a stepwise path toward identifying the correct character, word and sentence. The discussion included layout detection, Indic language identification, a possible visual OCR fallback and an intermediate classifier. Those were ideas under exploration, not all approved components.
- **28 October image attachment:** a language inventory screenshot reports **202,790** pages in total. The screenshot lists Assamese 4,236; Bengali 9,076; Bodo 3,349; Dogri 446; English 51,377; Gujarati 13,406; Hindi 31,060; Kannada 5,825; Kashmiri 1,027; Konkani 419; Maithili 875; Malayalam 2,348; Manipuri 1,358; Marathi 2,110; Nepali 4,339; Odia 1,762; Punjabi 23,420; Sanskrit 18,218; Santali 207; Sindhi 10,725; Tamil 6,610; Telugu 8,231; Urdu 1,835; Mixed 531. Treat this as a screenshot-reported inventory, not a new audited dataset scan.
- **28 October:** the product naming discussion converged on Vault Vision (with versions such as 1.0/1/2 discussed).
- **29 October:** Vinay discussed air-gapped CPU model deployment for healthcare after OCR and described enterprise pilots. This is a historical proposed direction; it does not itself authorize a current medical model-training project.
- **6 October message thread:** Vinay asked whether the classification and mapping approach could be made fully deterministic; he suggested a small Hindi/English experiment, asked Srujan to lead, and said to use open code. This is an exploratory idea, not the final OCR architecture.
- **12 November direction paper:** commercialisation is the filter for OCR. The paper records that the Bodhan weights and a licence to keep using them were discarded for commercial reasons; the pipeline above the reader should be preserved while the underlying model changes. PaddleOCR-VL 1.6 was the first base recommended for discussion, **not an owner-approved final selection**. Qwen with Indic-token additions was a conditional alternative; GLM-OCR was scoped to forms/Latin rather than the Indic brain; Surya was framed as a comparator, not a foundation. Training, benchmark publication, price and buyer choices were gated, not approved. The paper's smoke/read-gap rule and test-set separation remain historical gates to confirm against the local current repo.
- **12 November chat:** Vinay said to develop first and sell only after outputs exist; he asked whether only Paddle was being considered and said the VaultStack GPU could be used.
- **14 November ARI architecture image:** a concept slide compared standard RAG, the MIT ARI paper and a proposed hybrid architecture using RBAC-shared LoRA adapters, reasoning plus deterministic execution rewards, an asynchronous shadow loop, and hash/source-triggered Fisher weight reset. It is conceptual research material, not evidence of an implemented or approved product architecture.

### November: RAG-RL, OCR commercial direction and owner expectations

- **4 November 21:07 call:** Vinay reviewed the Vault Vision deck. He asked to add a missing open-OCR benchmark entry heard in ASR as “Bothan” (verify exact model name), and to explain the next accuracy leap, target better than the named comparator (ASR renders it “server”; possibly Sarvam, but verify), gap and plan. This is a target-setting request, not a result claim.
- **11–12 November:** the OCR internal direction document says the product is an Indic document system for 22 scheduled languages plus English, with layout, recognition, human review when uncertain and structured outputs. The document is internal, not a public scorecard.
- **17 November 07:26 call:** Vinay asked for a simple first-principles explanation of the model-ranking step, what happens without training, why the apparent 13–14 percentage-point uplift over BM25 occurred, and why the learning step regressed. He explicitly wants an independent mental model, not AI-generated prose or unexamined agent output.
- **17 November 07:43 call:** Vinay challenged the cost of ranking whole corpora, discussed 10,000 documents and roughly 15 calls per question, asked for more folders of similar structure, clarified that the most important result is which figure belongs to which period and citation (including a timeline and prior-filing comparison), and confirmed that threshold rules sit in the shared checklist. “Key” was discussed as a scanning/filing reference, but the exact data semantics remain unresolved. “Engine” means a runnable local script that takes a folder and checklist and emits structured rows (the transcript mentions figure/page/period; exact output schema must be confirmed). He wants both deterministic source mapping and an independent model-ranking experiment, kept separate, and findings that may be shared with the professor. Any MIT connection is only a possibility, not an existing affiliation or commitment.
- **18 November RAG report:** our local Qwen teacher-ordering experiment on seven questions showed evidence recall@20 of 0.714 versus BM25 0.571; the from-zero RankNet step dropped to 0.214. Index-first folder/date selection was reported at 0.643 versus 0.286 on the Reliance room and 0.905 versus 0.476 on TCS, with caveats that the same seven questions appeared in both rooms, the answer-key vocabulary was in the index, and this was not an untouched test. The report explicitly states that the experiment used Qwen2.5:3B and a from-zero hashed scorer, not Kimi or the paper's pretrained scorer.
- **29 November 15:34 call:** Vinay described another intern's combined method and reported 97–98% accuracy against checklist answers, asking Srujan to reproduce and verify it. This is the other intern's result as recounted by Vinay, not an independently verified VaultStack result. The same call starts the Medical Dataset Intelligence scope (remove patient PII from supplied samples before any fine-tuning) and discusses replacing Bodhan for Vault Vision. Vinay says he owns the commercial pathway while Srujan builds the technical capability; remote work from home is acceptable and output quality matters more than hours.
- **29 November chronology:** the prior Batch 01/02 record says the 28 November misunderstanding was resolved in a separate WhatsApp conversation between the 28 and 29 November recordings. The 29 November recorded call is constructive and post-resolution. Do not reopen the earlier issue absent new evidence.

### December: evidence consolidation and operational constraints

- **1 December General group:** Vinay supplied a peer experiment summary for RAG-RL using 11 Reliance filings, 20 rules and 126 questions, with six filings for development and five held out (56 test questions). He reported BM25 correct-page-first at 65%, ARI and STAIR at 96%, handwritten rules at 48/56 with zero wrong, Phi-3 alone around 35/56 with 13 wrong, and a combined rules/re-OCR/vision/human system at 54/56 with zero wrong and two routed to human review. This is peer work reported by Vinay; the repo, raw outputs and the same 56 questions/answers are needed before reproduction or external use. Vinay also shared medical audio samples and asked for preprocessing to make them training-ready.
- **3 December:** Vinay asked for results and speed. He questioned the peer accuracy and said he wanted to inspect the intern's repo. Srujan shared RAG-RL reports; the 3 December report documents low coverage and the need for same-question comparison.
- **7 December RAG-RL chat update:** Srujan sent Vinay a status message claiming a run across 19 NSE companies, 1,235 filings and 6,876 pages in 32 minutes with zero wrong returned figures, and described a planned RLVR pass. The supplied 9 December methodology does not independently reconcile this specific claim with a run ID, answer-key version and scope. Keep it as a separate owner-reported claim until supporting records are attached.
- **7 December Medical group:** Srujan reported a trial on four Bengali recordings totalling 952.6 seconds: 100 identifying spans detected/blanked (93 patient names, 4 doctor names and 3 locations), 700.2 seconds blanked, and a second pass with zero detections inside blanked regions but 21 possible detections in retained audio and 9 around boundaries still under manual review. Srujan also said original speaker voices remained; Vinay replied that original voices would work. This removes the requirement to anonymise speaker identity for the immediate trial, but it does **not** clear residual spoken PII or prove the data training-ready.
- **7–8 December server thread:** access/verification was still being sorted. On 8 December Srujan reported `nvidia-smi` failing with a driver/library mismatch (NVML 595.112 vs driver 595.99.02), `peft` missing in `~/akd/venv`, 23 GB free disk / 98% full, and a need for approximately 40 GB free (ideally 50 GB); Srujan separately asked for 50–70 GB. PaddleOCR-VL-1.6 (1.8 GB) and Qwen3-VL-4B (8.4 GB, two shards) were already present. Vinay said to share the issues and that he would get them fixed. The supplied messages do not confirm the fixes were completed.
- **8 December MediaCell:** Vinay asked for people/contacts at model-training companies to explore selling media/music data. He named large labs such as OpenAI, Meta, Google and Anthropic; asked for likely job titles such as Data Partnerships or similar. He said there was no concrete plan, that Srujan's main focus remained the experiments, and that this was a side exploration he was also investigating. This is not a mandate to reprioritise the core portfolio.
- **9 December:** Srujan sent the RAG-RL methodology report and shared two Hack7/Control Plane screenshots in the chat. The screenshots clarify seven parallel modes and Central Command authority, consistent with the existing Hack7 layer.
- **10 December:** WhatsApp export includes a LinkedIn link from Vinay. The 9 December 14:07 recording (26:24) and 10 December 16:59 recording (8:18) are preserved as audio sources without verified transcripts. A separate 10 December 16:55 short call (1:04) was transcribed and confirms a new project/proposal discussion, but contains no substantive brief. The user supplied the project name **Media's Second Brain**.

## 4. RAG-RL — latest source-of-truth state

The latest dated methodology document is `RAG-RL-methodology-2026-12-09.docx`. It supersedes older shorthand when describing current learning status.

### Product thesis
This is a **financial evidence engine**, not a generic PDF chatbot. The workflow is:
Company filings → candidate pages → financial fact binding → evidence checks → filled checklist plus explicit gap list.

A returned fact must bind:
1. exact value;
2. reporting period;
3. consolidated/standalone scope;
4. reproducible arithmetic, with operands bound to their own period and scope;
5. exact source filing/page identity.

The system must expose answered, partial, not-extractable, not-in-folder and threshold-not-testable states. Refusal is an explicit evidence status, not an error; however, refusal rate must not be confused with commercial usefulness. Coverage and correctness must be reported together.

### Current product and research status
- Current Reliance sample described in the 9 December document: 5 answered, 2 partial, 1 not extractable, 7 absent from supplied folder, 5 not testable against thresholds. The example calculates goodwill plus other intangible assets / total assets = 8.67%, with inputs linked to filing pages. The report says the run was replayed independently with the same page-level outputs, but it does not claim a general Reliance accuracy rate because there is no separately checked answer key.
- Production coverage is stated as 22/260 scored checklist cells. A separate 42/260 candidate measurement remains unadopted sidecar evidence.
- The current learning experiment is a four-arm EXP3 adversarial bandit selecting among retrieval strategies; it does not fine-tune the answer model. Only the chosen arm is updated; exploration floor is 2.5% per arm under exploration setting 0.10. Reward is strict and depends on at least one known fact being bound, no wrong binding, and the evidence being available.
- In 18 leave-one-company-out folds, the forced single preferred strategy had 0 wins, 0 losses and 18 ties against either static baseline. The full policy, including exploration, had 70.1% mean expected success versus 83.3% for static baselines.
- The experiment does not demonstrate a learned advantage; the decision in the 9 December report is **no adoption**. It is not in production and is not presented as an RL breakthrough.
- The report also states the test is not a clean untouched external evaluation because all 18 companies had influenced earlier development.
- The 9 December document recommends a client-specific pilot of the deterministic evidence workflow with an independent reviewer, and a separate research evaluation on 2–3 genuinely new companies with answer keys frozen before any tuning.

### RAG-RL next dispatch
1. Freeze the current deterministic engine build, checklist version, corpus manifest and answer-key version.
2. Run one client/internal pilot on a fixed document room; independently review both answered and refused points.
3. Get the intern's repo and the same 56 questions plus answer key; reproduce the reported peer method under controlled conditions before comparing claims.
4. For learning research, choose 2–3 untouched companies, prepare/freeze answer keys before tuning, register the metric and kill criteria, and only adopt a learned policy if it beats static baselines without degrading evidence correctness.
5. Measure corpus build time, page count, candidate generation, ranking calls, per-question latency, cost and coverage; separate measured results from projections.
6. Do not present the 97–98%, 96%, 54/56 or the 7 December 19-company run as a verified VaultStack benchmark unless the underlying records and scopes support it.

## 5. Medical Dataset Intelligence — current state

- The 29 November call describes a request to prepare medical data for a larger/frontier-model company. The first task is removal of personally identifying information; fine-tuning is not the immediate first task.
- The 1 December group message says the supplied samples are audio and should be made ready for model training.
- The 7 December trial numbers are reported by Srujan in the group, not independently verified by the archive. Four Bengali recordings, 952.6 seconds total; 100 identifying spans reported; 700.2 seconds blanked; 21 candidate detections in retained audio and 9 near blank boundaries still required manual review.
- Vinay explicitly accepted retaining original speaker voices for this immediate task. This is not the same as confirming the absence of patient names, phone numbers, dates, locations or other residual spoken identifiers.
- **Current gate:** keep output at sample/QC status until manual review is complete and the processing report, residual-risk check and source permissions are recorded. Do not store patient-level content in VS-RDCP memory. Do not claim the four samples or the larger dataset are cleared for training until the responsible data owner approves.

## 6. Vault Vision — current state

- Product: Indic document intelligence/OCR for the 22 scheduled Indian languages plus English, with layout, script routing, recognition, human review for uncertain cases and structured outputs.
- The 12 November internal direction paper records a move away from Bodhan weights because the licence was considered a commercialisation barrier. It recommends discussing PaddleOCR-VL 1.6 first but explicitly says the base was **not yet chosen**. Qwen with added Indic tokens is conditional; GLM-OCR is not the Indic foundation; Surya is a comparator/yardstick, not the base.
- The 28 October screenshot reports an OCR data inventory of 202,790 pages by language. This is a historical snapshot from the image, not current audited coverage.
- The 4 November 21:07 call requests a missing OCR benchmark entry on slide 7 (ASR name “Bothan”, verify) and a final-slide explanation of target accuracy beyond a named competitor (ASR name “server”, verify), including the gap and execution plan.
- On 8 December the server reportedly contained PaddleOCR-VL-1.6 and Qwen3-VL-4B already downloaded. That does not establish which one was approved or which one has passed the smoke test.
- Reported blockers: `nvidia-smi` driver/library mismatch, missing `peft`, low disk space. Vinay said he would get them fixed; no completion confirmation appears in the supplied texts.
- **Current gate:** ask the local control plane/repo for latest actual state before scheduling compute. Do not re-request SSH/Tailscale setup that is already documented as configured from earlier context. Validate the server by checking `nvidia-smi`, available disk, environment and package versions; do not delete files without owner approval. Then record model/licence decision and run the pre-registered smoke.

## 7. MediaCell — side exploration only

- 8 December request: explore potential buyers for licensing/selling media/music and related datasets to model-training companies, and identify decision-maker roles such as Data Partnerships.
- Named example targets included OpenAI, Meta, Google and Anthropic, with further labs beyond them.
- Vinay explicitly said there was no concrete plan and that the work was a side exploration; Srujan's main focus remained the experiments.
- This bundle does not perform prospect research or outreach. Rights, provenance, exclusivity, geography, dataset composition and seller authority need to be established in the separate MediaCell workspace before commercial claims or contact.
- MediaCell is not the same as the new project Media's Second Brain.

## 8. P05 — Media's Second Brain: registered intake

The user named the fifth project **Media's Second Brain** on 10 December. The 10 December 16:55 recording (64.368 sec) was transcribed: Vinay asked to reconnect after travel and said there was a new project for which a proposal was needed. It contains no substantive project brief. The 9 December 14:07 (26:24) and 10 December 16:59 (8:18) recordings remain untranscribed in this checkpoint; do not guess their contents.

The next project intake should capture:
1. Problem statement and who experiences the problem.
2. User/customer roles and first target use case.
3. Data/media/content types, provenance, access rights and privacy/security rules.
4. Inputs, outputs, expected interaction and system boundaries.
5. Core workflow and success metric/acceptance criteria.
6. Required model capabilities, retrieval/indexing, memory and integrations.
7. Deployment constraints: local IDE/ADE, server/cloud, offline mode, identity, access control and data retention.
8. MVP scope, first experiment, non-goals, milestone, deadline and dependencies.
9. Vinay's commercial decisions versus Srujan's technical decisions.
10. Expected deliverables: project charter, architecture, protocol pack, repo skeleton, configuration, evaluation plan, reporting and IDE/ADE dispatch.

Do not assume P05 is an AI personal assistant, a music/media dataset sales product, a generic memory platform or a continuation of MUNI. Wait for the actual brief and then derive the architecture from the problem.

## 9. Source discrepancies and open verification items

1. **Peer result:** Vinay-reported 97–98% and 54/56 peer result are not the same as our own RAG-RL outputs; the intern's repo, test questions and answer key are still needed.
2. **7 December scale claim:** the message reporting 19 NSE companies, 1,235 filings and 6,876 pages in 32 minutes with zero wrong figures is owner-reported. The 9 December methodology document does not provide matching run identifiers or an explicit reconciliation. Keep it quarantined from verified scorecards pending artifacts.
3. **Coverage measures:** 9/22, 9 full plus 17 partial out of 140 cells, 22/260 production coverage and 42/260 sidecar evidence are different runs/denominators. Do not combine them into one rate.
4. **Unseen generalisation:** the 18-company leave-one-out learning test is not untouched because earlier development used those companies.
5. **OCR benchmark names:** “Bothan” and “server” are transcript/ASR renders. Confirm source names before a slide or public claim.
6. **OCR base:** PaddleOCR-VL 1.6 was the first recommendation to discuss; file presence on the server is not an approved model-selection decision.
7. **Server state:** the 8 December GPU, disk and PEFT blockers have no verified resolution in the supplied messages.
8. **Medical readiness:** the medical PII-removal trial has unresolved retained-audio and boundary detections; Vinay's acceptance of original voices does not close that.
9. **Professor/MIT:** the 17 November 07:43 conversation raised a possible share-out/collaboration. No collaboration, introduction, affiliation or commitment is established.
10. **Employment terms:** an offer letter was mentioned as in preparation on 8 September; no signed/issued status, title, salary or equity is established here.
11. **10 December calls:** the 16:55 transcript confirms a new project/proposal discussion but provides no requirements. The 16:59 recording remains audio-only. The 9 December 14:07 recording is also audio-only; both must be reviewed before P05 scope is finalised.

## 10. Operating rules for the next cycle

- Architecture before implementation; do not build tooling for its own sake.
- Work from a frozen baseline and versioned source registry.
- Distinguish direct statement, owner-reported result, reproduced measurement, inference and open question.
- Never merge metrics with different corpus, question set, denominator, split or evaluation protocol.
- For RAG-RL, the figure's value, period, scope, arithmetic and source citation travel together.
- For Medical, no patient-level content in portfolio memory; retain only safe processing metadata and QA outcomes.
- For Vault Vision, licence/provenance gate precedes model selection and training.
- Keep project chats/data separated; only cross-project priorities and decisions move into VS-RDCP.
- The 30-plugin/tool layer is a skill/tool registry, not Hack7 by itself.
- Do not replace the local IDE/control-plane repo with this package. Apply the dated overlay and merge changes into the existing canonical files.

## 11. Final Batch 03 consolidation and retrieval rules

The final WhatsApp intake added four chat exports (General, Vinay direct, Medical Dataset and RAG-RL) and their included project attachments. The later call intake added 10 December 16:59 audio; the current final update additionally includes the short 10 December 16:55 scheduling call transcript and the 9 December 14:07 long-call source. The chat exports have been reviewed and relevant project facts folded into the sections above. The included chat text is sanitised to remove service-account credentials, authenticator seed, SSH key material, emails and phone numbers; original uploaded archives are not modified.

### Final state changes
- The control-plane registry now includes P01–P05. P04 MediaCell remains a separate side exploration; P05 Media's Second Brain is a new project intake registered only by name.
- Hack7 is captured from the 9 December screenshots as seven parallel operating modes governed by Central Command / Chief Architect, with implementation → evaluation → refinement → verified submission as the output cycle.
- The latest 9 December RAG-RL methodology supersedes loose historical assumptions about learning-policy performance: no adoption of the EXP3 retrieval policy; deterministic evidence workflow remains the product track.
- Medical audio processing remains QC-gated; no patient-level content is moved into VS-RDCP.
- Vault Vision is still awaiting a confirmed base decision and refreshed server/smoke status. The 4 November short call adds presentation edits but its ASR-rendered model/competitor names need verification.
- Fifteen unique call recordings are indexed and preserved. Five have usable transcripts; ten remain audio-only. The 9 December 14:07 and 10 December 16:59 recordings remain pending transcript verification; the separate 10 December 16:55 call has a short transcript announcing a new project/proposal discussion.
- The Inter IIT LPL problem brief is retained as a historical, unlinked reference, not a sixth active project; its stated 4 December 2026 deadline has passed.

### Retrieval rules
1. Use `docs/03_CALL_ARCHIVE_INDEX.md` to locate a call by date/time and verify whether transcript text exists.
2. Use `docs/04_CALL_TRANSCRIPTS_FULL.md` for full available transcript retrieval; individual `.txt` files are in `transcripts/`.
3. Use `docs/05_DECISION_AND_CONFLICT_REGISTER.md` for reported-vs-verified claims, unresolved issues, ASR uncertainty and decision provenance.
4. Use `docs/02_PROJECT_REGISTRY.yaml` for canonical project IDs and next gates.
5. Use `docs/06_EXECUTION_DISPATCH.md` for work routing, and `docs/07_PROJECT_05_MEDIA_SECOND_BRAIN_INTAKE.md` for P05's current scope boundary.
6. Keep the original recordings immutable. Add future transcripts as new versioned records and update the manifest; do not overwrite original audio.

### Local IDE/ADE handoff
The user reports that the local control plane is current through 9 December. This final package is a dated, non-destructive merge overlay; no local repository files were edited from this chat. Diff and merge only the missing deltas into the local canonical files, preserve its current state and secrets, and do not rebuild the entire harness.


## 12. FINAL TWO-CALL ADDENDUM — 10 DECEMBER 2026

### 12.1 10 December 2026, 16:55 — short scheduling call

**Source:** `Vinay Gahlot(00917976828201)_20261210165507.mp3`, 64.368 seconds. Transcribed using the connected transcription service; speaker diarization is imperfect.

**Supported content:** Vinay asks whether Srujan is travelling and whether he can work from the relative's place. Srujan says he can work while away. Vinay says he wants to discuss another/new project and that a proposal needs to be prepared. He asks Srujan to reconnect when free; the call ends without substantive project requirements.

**Evidence classification:** FACT (a new project/proposal discussion was announced); UNKNOWN (problem, users, domain, deliverables, timeline, budget, data, technical requirements and commercial target).

### 12.2 9 December 2026, 14:07 — 26:24 recording

**Source:** `Vinay Gahlot(07976828201)_20261209140740.mp3`, 1,584.072 seconds. Two uploaded copies were byte-identical and are represented by one canonical source.

**Status:** Audio preserved. No verified transcript available in this update. Do not infer that this call describes Project 05 or assign project requirements from it until a transcript is produced.

### 12.3 10 December 2026, 16:59 — 8:18 recording

**Source:** `Vinay Gahlot(07976828201)_20261210165932.mp3`, 497.928 seconds.

**Status:** Audio preserved. No verified transcript available in this update. It may be the substantive follow-up to the 16:55 scheduling call, but that relationship and its content remain unverified.

### 12.4 Project 05 registration boundary

The owner-provided name is **Media's Second Brain**. Register it as P05 / provisional intake only. The 16:55 transcript confirms that Vinay announced a new project requiring a proposal; it does not define the project. The detailed 9 December and 10 December 16:59 recordings must be transcribed and reviewed before a definitive charter is signed off. Until then, use the separate Phase-0 discovery protocol, not a guessed architecture.


## 13. P05 domain clue update — 10 December 2026, final review

Srujan's latest direct recollection adds a provisional domain clue for P05: media/entertainment work involving serials/series and actors/talent. This is recorded as `OWNER_RECOLLECTION`, not a verbatim Vinay quote. The 9 December 14:07 and 10 December 16:59 call recordings remain the primary source to confirm the actual problem, users, workflows and deliverables.

**Important distinction:** P04 MediaCell is the global media/music dataset buyer and data-partnership contact exploration explicitly called a side exploration by Vinay on 8 December. P05 Media's Second Brain is a new separate project. P05 research must not repeat MediaCell prospect research.

The full zero-context agent handoff is the separate `P05-MEDIAS-SECOND-BRAIN-MASTER-PROTOCOLS-2026-12-10.zip`. The old short Phase-0-only note is superseded by that master protocol pack.
