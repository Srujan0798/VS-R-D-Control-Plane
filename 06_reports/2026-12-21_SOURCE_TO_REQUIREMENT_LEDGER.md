# Source-to-requirement ledger — 21 December 2026

Written by `VS-PORTFOLIO-ORCHESTRATOR` at 21 Dec 2026 10:10 IST.

Governing owner set: `02_memory/sources/owner_directives/2026-12-21/owner_intent_v3_nilesh_control/` (5 files + `MANIFEST_SHA256.json`, all 5 hashes verified against the manifest at ingest).

This ledger keeps **source**, **interpretation**, **implementation decision** and **verification evidence** separate, as the 21 Dec project-control delta requires. Nilesh's requirements are never attributed to Vinay and vice versa.

## Source register

| ID | Source | Locator / hash | Provenance status |
|---|---|---|---|
| S1 | Vinay Gahlot call, 20 Dec 2026 20:04 IST, 591.2 s | `02_memory/sources/recordings/2026-12-20/vinay_20261220_2004_transcript.txt` (6748 B) + `..._segments.json` (12985 B, 110 segments); audio SHA-256 `4f6e8835…09268` | **Transcribed locally on this Mac** (faster-whisper large-v3 int8, CPU). Single-stream ASR, **no diarization** — every speaker label is inferred. |
| S2 | Nilesh message: *"dont focus on ui part because we will do it later. for now just remembed that once contract is uploaded we should see the attributes and its values extracted and from where it is extracted like it should point to the exact location of pdf on right side of screen"* | Quoted verbatim in the 21 Dec project-control delta, `L2_MASTER_EXECUTION_CONTRACT_…_CALL_NILESH_CONTROL_UPDATED.md:1013` | **Owner-attested only.** No Nilesh WhatsApp export containing this message exists on this Mac; newest Nilesh export ends 14–15 Dec. |
| S3 | Nilesh message, 20 Dec 20:23: *"Please host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually"* | Quoted in the same delta, line 1014, and in the 21 Dec focus override | **Owner-attested only**, same reason. |
| S4 | Owner protocol set, 21 Dec (final) | `owner_intent_v3_nilesh_control/`, manifest-verified | Owner upload, 20 Dec 22:09, zipped 21 Dec 03:41. |
| S5 | Owner protocol set, 21 Dec 01:35 | `owner_intent_v2_uploads/`, 7 files | Superseded in priority by S4, retained as history. |
| S6 | Vinay WhatsApp export, ends 18 Dec 22:09 | `02_memory/sources/whatsapp/2026-12-18/vinay_reupload_2209/` (120865 B) | On disk. Contains the OpenContracts share (17 Dec 23:09) and the ContextGem / LexNLP rows (18 Dec 01:13). |
| S7 | Owner decisions, 20 Dec | `05_returns/control_plane/L2_OWNER_CONTINUE_ALL_SEVEN_2026-12-20.json` | `subLicensee = A_KEEP_FROZEN_FORM`; `saina_play = B_PAGE_BACKED_RECOMPOSITION`; `contextgem = INSTALLED_NOT_AUTHORIZED_EXTERNAL_LLM`; `lexnlp = isolated local probe only`. |

**Correction to the protocol text.** S4 states the 20 Dec call produced no transcript and that quotes must not be invented. That is the state of the chat that wrote the protocol, not the state of this Mac: the transcript and segment JSON exist, are hashed, and were read in full. Same class of stale claim as the 17 Dec 17:53 Nilesh call. Requirements below are quoted from the local transcript; nothing is manufactured from unclear passages.

## Requirement ledger

| # | Source | Exact ask | Project | Interpretation | Owner | Acceptance evidence required | Status | Next action |
|---|---|---|---|---|---|---|---|---|
| R1 | S2 | Contract upload → show extracted attributes and their values, **and where each was extracted from**, pointing to the exact PDF location on the right side of the screen | ZEE Theme A | The product is not "extraction" alone; it is extraction **plus** a verifiable source locator and a right-side viewer that jumps/highlights. | Nilesh (via owner) | Per field: key, label, typed value, exact source quote, page, bounding box or exact text span, confidence, state; selecting a field opens that PDF location | Packet `L2-THEME-A-2026-12-21-002` written | Theme A L1 executes |
| R2 | S1 seg103–107 | *"get into a proper table or a proper structure okay so that with the yes no button where and the reference also so that one can easily verify"* | ZEE Theme A | Output must be a structured table with a yes/no indicator **and** the supporting reference per row, so a human can verify what the contract was signed on. | Vinay (inferred, medium) | Table/structure with yes-no column and per-row reference; reviewer can verify against the PDF | Packet 002, criterion 3 | Theme A L1 executes |
| R3 | S1 seg097–102 | *"some of its ideas we can take and make our thing better so exactly we need to find out what's the clause in the contract"* | ZEE Theme A | The clause-identification goal is the point; the tool he shared is a source of ideas, not a dependency. Tool name is **ASR-uncertain** ("open contract or something") — do not treat as a named product. | Vinay (inferred, medium) | Clause-level identification demonstrated; no claim that a specific named tool was used | Packet 002, criterion 2 | Theme A L1 executes |
| R4 | S2, S4 | UI polish is deferred; functional extraction and source locator are not | ZEE Theme A | Minimal functional interface only. No cosmetic frontend work. | Nilesh (via owner) | Functional, clean UI; no polish scope creep | Packet 002, excluded scope | Theme A L1 executes |
| R5 | S2, S4 | Absent / unclear / unreadable must be explicit; never invent a value or clause | ZEE Theme A | One state vocabulary must be chosen and documented. S4 uses two: `PRESENT/ABSENT/UNCLEAR/UNREADABLE` and `FOUND/NOT_PRESENT/NOT_FOUND_IN_DOCUMENT/AMBIGUOUS/NEEDS_REVIEW`. The mapping must be written down, not silently mixed. | Owner | Documented state mapping; zero hallucinated values in the test set | Packet 002, criterion 4 | Theme A L1 executes |
| R6 | S1 seg081–085 | *"it has already crossed the 90 percent … if we are making it 95"* | ZEE Theme A | **Spoken claim, not a metric.** No denominator, metric or test set was established on the call. Never report as validated accuracy; never collapse into 42/42 graded scanned accuracy or 131/168 FOUND coverage. | Srujan (inferred, medium) | Any accuracy figure must carry its own metric, denominator and test set | Standing constraint | Enforced in packet 002 |
| R7 | S3 | Host the Video RAG on the VaultStack PC **with frontend** so Vinay can test it manually | ZEE Theme B | Deployment is not proven by code being copied to a host. Host health, access path, frontend↔backend connection, corpus availability and manual test steps must each be evidenced. | Nilesh (via owner) | Deployment proof, access path, run ID, manual test steps, test queries and results | Packet `L2-THEME-B-2026-12-21-002` written | Theme B L1 executes |
| R8 | S1 seg046–050, seg061–070 | *"I need to demo it tomorrow evening man … I need to it live on my system so that I show from my system"* | ZEE Theme B | **Hardest deadline in the portfolio: 21 Dec evening.** Making the app reachable from Vinay's own machine is an access-policy decision reserved to Srujan. | Vinay (inferred, medium) | A URL Vinay can actually open, or a truthful statement of the exact blocker | **OPEN — owner decision pending** | Owner answers the access-path question |
| R9 | S1 seg031 | *"what's the speed for that"* (video RAG retrieval) | ZEE Theme B | Latency is an explicit demo dimension and must be measured, not quoted. | Vinay (inferred, medium) | Measured p50/p95 with the measurement path stated | Packet 002, criterion 4 | Theme B L1 executes |
| R10 | S1 seg076–080 | *"The video finding part is working good, yeah? … Yes."* | ZEE Theme B | Status statement on a call, **not** an accuracy claim. | Srujan (inferred, medium) | Baseline preserved and version-pinned before any change | Packet 002, criterion 1 | Theme B L1 executes |
| R11 | S1 seg070–072 | Nilesh is working on a separate track; files and code already sent to him | Portfolio / ZEE | Keep parallel developer implementations separate. Share updates, compare compatible artifacts, **do not silently overwrite or merge another developer's code**. | Vinay + Srujan (inferred, medium) | No overwrite of Nilesh-side artifacts; comparison only at an explicit boundary | Packet 002, excluded scope | Both leads respect it |
| R12 | S1 seg085–086 | *"this prescription thing now … is not the highest priority … but this ocr and this video thing now"* | MED-RX-05 | Matches the owner's 21 Dec directive. RX-05 continues under its own protocol at lower immediate priority; it is not stopped and its outputs must not enter contract OCR. | Vinay (inferred, medium) | RX-05 keeps its own lane; no cross-contamination | No dispatch today | None |
| R13 | S1 seg000 | Vinay is back home, has an event on 21 Dec and **cannot be contacted that day** | Portfolio | Work continues; updates may be sent but no reply can be expected on 21 Dec. | Vinay (inferred, medium) | No agent blocks on a 21 Dec reply | Recorded | None |
| R14 | S1 seg074–075 | *"were you able to connect with Harshal? … I haven't got any call with Harshal"* | Portfolio | Harshil contact still has not happened. He stays draft-only and role-unknown under standing rules. | Srujan (inferred, medium) | None | No change | None |
| R15 | S1 seg070–072, seg108 | Vinay will check with Nilesh and connect with him about the contract tool | Portfolio | Do not assume any Nilesh-side result. | Vinay (inferred, medium) | None | No change | None |

## Ambiguities carried forward

- **Speaker attribution is inferred throughout S1.** Single-stream ASR, no diarization. Nothing above may be represented as a proven speaker attribution.
- **S2 and S3 are owner-attested only.** No Nilesh export on this Mac contains them. They are recorded as requirements because the owner supplied them, not because the message files were independently verified.
- **S1 seg104** contains ASR garble rendered as "the protein things". It must not be treated as a named term.
- **S1 seg000** — it is not resolvable from audio who says *"if you send any updates or any add-ons I will do those"*. Do not represent either reading as agreed.
- **The tool Vinay shared** ("open contract or something", seg097–102) has no recoverable name or link on this Mac.

## Projects not affected

- `RAG-RL` — `NO_CHANGE`. Owner-paused.
- `Medical Dataset Intelligence` — `NO_CHANGE` from this source set. RX-05 direction was restated on the call and is recorded as direction only; no medical dispatch is created today.
- `Vault Vision` — `NO_CHANGE`. Owner-paused.
