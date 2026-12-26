# Theme A + Theme B — source-cited acceptance matrix

Written 2026-12-21 ~02:35 IST by VS-PORTFOLIO-ORCHESTRATOR per the 21 Dec owner directive
(`02_memory/sources/owner_directives/2026-12-21/owner_intent_v2_uploads/THEME_A_THEME_B_COMPLETE_ACCEPTANCE_AND_IMPLEMENTATION.md`, SHA-256 `cb38934…ee8fb`).
Every stakeholder claim below cites its source. The 20 Dec Vinay call is transcribed locally
(faster-whisper large-v3 int8, 110 segments, per-segment timestamps in
`02_memory/sources/recordings/2026-12-20/vinay_20261220_2004_transcript_segments.json`).
Single-stream ASR, no diarization; speaker attribution follows turn logic, marked where uncertain.

## 1. Stakeholder source → requirement

| # | Source | Requirement (as stated) | Lane |
|---|---|---|---|
| R1 | Nilesh WhatsApp 20 Dec 20:23:59 (verbatim in `TODAY_CALL_AND_NILESH_MESSAGE_SOURCE_STATUS.md`): "Please host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually" | Host Video RAG on VaultStack PC **with frontend**, ready for Vinay's manual test | B |
| R2 | Vinay call 20 Dec, seg047–048 [261.3–262.1], seg054 [267.6], seg070 [280.3–285.3]: "demo it tomorrow… I need it **live on my system** so that I show from my system" | Vinay demos **tomorrow evening (21 Dec)**, live from his system — the app must run on/ be reachable from Vinay's machine with a demo path | B |
| R3 | Vinay call 20 Dec, seg030–031 [230.6–246.6]: "what is the status in that video rag… **what's the speed** for that" | Speed/latency of video retrieval is an explicit demo dimension; report indexing + query latency | B |
| R4 | Vinay call 20 Dec, seg104–106 [540.6–562.8]: "from these contracts I want to make a **very structured output**… **proper table or proper structure**… with the **yes/no button** and **the reference also** so that one can **easily verify** like these are the terms and conditions on which the contract was signed" | Theme A output = structured table of contract terms; per-term presence (yes/no); exact reference (source location in PDF) so a human verifies each term | A |
| R5 | Nilesh WhatsApp (17 Dec export): upload contract → see extracted attributes + values; every value points to the exact source PDF location shown on the right side; missing attributes get explicit states, never hallucinated; accuracy before UI polish | Field-level provenance + honest missing-state handling | A |
| R6 | Vinay WhatsApp 18 Dec 01:13 + call seg097 [478.8–484.5], seg108 [573.9–582.3]: OpenContracts "built specifically for the task we were doing from OCR and PDFs… see how it's working… some of its ideas we can take"; ContextGem + LexNLP shared 18 Dec; "are you using them as well?" | Benchmark/use candidate tools' ideas; Vinay will connect Nilesh on OpenContracts | A |
| R7 | Vinay call 20 Dec, seg085–087 [375.7–399.2]: OCR "already crossed the 90 percent… making it 95, 90, that's it"; "**this prescription thing… is not the highest priority**… but this OCR and this video thing now" | Priority order confirmed: OCR + video now; prescription (RX-05) deprioritized | A+B |
| R8 | Vinay call 20 Dec, seg004–028 [37.6–229]: RX inpainting — use fine-tuning, not generalized AI; train to remove **only** the patient's data; blur/white-band "not looking so professional"; 7–8 variants being compared; "for text part we are not having any benchmarks, I have tried online" | RX-05 direction confirmed (fine-tuned, natural removal); no public benchmark exists; quality bar is "can't tell it was used" | RX |
| R9 | Vinay call 20 Dec, seg000–001 [0.5–31.6]: Vinay traveling today; **tomorrow he has an event**; cannot be messaged tomorrow but work continues | Time context: the demo event is tomorrow; asynchronous updates only | both |
| R10 | Vinay call 20 Dec, seg074–075 [306.2–319.5]: "were you able to connect with Harshal?" — "I haven't got any call with Harshal" | Harshil contact has not happened; stays draft-only per standing rules | both |

## 2. Implementation state on disk (checked 21 Dec ~02:00 IST)

| Area | Evidence | State |
|---|---|---|
| Theme A repo | `/Users/srujansai/Desktop/ZEE/contract_ocr` — `frontend/` (Vite/TS), `ui_verification/` (pytest UI checks, `UI_VERIFICATION_REPORT.md`), `recovery_002/`, `frozen_evidence/` (immutable), `candidate_attempt2/` | Implemented core; product-path completion dispatched to THEME-A-PRODUCT agent (`0b5e4cb3`) |
| Theme A 20 Dec decisions | `05_returns/control_plane/L2_OWNER_CONTINUE_ALL_SEVEN_2026-12-20.json` — subLicensee A_KEEP_FROZEN_FORM; saina_play B_PAGE_BACKED_RECOMPOSITION; ContextGem local-only | Standing |
| Theme B repo | `/Users/srujansai/Desktop/ZEE/video_finder` — `backend/hosting_api.py` + hosting_api_check/crosscheck, `zee_pipeline.py`, FAISS build, eval scripts, workers, `frontend/`, `tests/test_theme_b.py` | Implemented core; hosting + demo dispatched to THEME-B-HOSTING agent (`c676155c`) |
| Theme B prior acceptance | `05_returns/zee/L2_THEME_B_FOLLOWUP_ACCEPTANCE_2026-12-21.json` — W3 route weights live, 15 tests passed by L2 rerun; flair2 SSH unreachable (exit 255); demo not run | Standing; VaultStack PC identity/access being established from evidence |
| Theme B sealed state | V5 15/15 PASS / NO-GO preserved; holdout consumed; `NEXT_HYPOTHESIS.txt` BLOCKED | Unchanged, excluded from reruns |
| Accepted handoff zips | `NILESH_SHARE_2026-12-17.zip` `a8f7675f…9572` + inner zips — pinned, do not rebuild | Unchanged |
| RX-05 | W3 comparison accepted 20 Dec (no variant qualifies); detector replacement eval agent errored on provider limits 20 Dec; Rx deprioritized per R7 | Keep at low priority; no new RX agents today |

## 3. Dispatches (this wave)

| Packet | Agent | Focus |
|---|---|---|
| `04_dispatch/outbox/L2-THEME-A-PRODUCT-2026-12-21-001.json` | THEME-A-PRODUCT `0b5e4cb3` (opencode/glm-5.4, build) | Full product path + R4 table/yes-no/reference output + ContextGem/LexNLP local benchmark + targeted tests + run instructions |
| `04_dispatch/outbox/L2-THEME-B-HOSTING-2026-12-21-001.json` | THEME-B-HOSTING `c676155c` (opencode/glm-5.4, build) | Local end-to-end run → VaultStack PC diagnosis with evidence → deploy or local-LAN + deploy package + recovery task + manual tester path + latency numbers (R2, R3) |

QA/benchmark worker to be dispatched on the implementers' first returns, per directive item 4.

## 4. Acceptance gaps to close (honest list)

1. Theme A: no verified end-to-end demo of table+yes/no+reference on a representative contract yet (R4); benchmark table vs ContextGem/LexNLP not yet run on the common test set.
2. Theme B: app not yet shown running end-to-end as a hosted app with frontend (R1/R2); VaultStack PC access identity not yet established from evidence; latency numbers not yet recorded (R3).
3. Theme A exact agreed field list: to be recovered from sources by the implementation agent; not asserted here.
4. Vinay 20 Dec call quality: network fade mid-call (segments ~250–280 region); no content fabricated around the fade.

## 5. Evidence boundary

- The 20 Dec call transcript is machine ASR, single-stream, no diarization; speaker turns are inferred, not proven. Quotes above are verbatim from the transcript with segment references.
- No hosted transcription was used; the Descript failure produced nothing and is not claimed.
- No external send to Vinay, Nilesh, or Harshil has been made; the owner sends.
