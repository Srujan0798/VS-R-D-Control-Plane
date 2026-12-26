# RAG-RL ledger status (RR-L01 to RR-L09), from disk

Set by VS-RAGRL-LEAD, session ragrl-21, 2026-12-03. Paths are relative to /Users/srujansai/Desktop/RAGRL. The live work list is `RAGRL/BACKLOG.md`.

| ID | Item | Status | Evidence on disk |
|---|---|---|---|
| RR-L01 | Implement the ARI paper for due diligence; demos for the Singapore FinTech Festival | IN-PROGRESS | **Done:** reimplemented, test plan written first, measured, lost to BM25 (`experiment/RESULTS.md`, `trial/TRIAL.md`, `experiment/DIAGNOSIS.learning-step.md`). **Not yet:** the faithful run with the paper's student model (F1b) is planned (`experiment/PLAN.ari-faithful.2026-11-18.md`) and its weights are on disk (`private/models/ettin-reranker-400m-v1/`); now GO. **GAP:** the festival demo; the booth script (D5) was written as a protocol and never run, and the festival (18-20 Nov) has passed. |
| RR-L02 | Vinay's products: the due-diligence app (rules, deterministic), autonomous research, the search product | NOT-STARTED | Interface proposal lane W2 queued (propose only). |
| RR-L03 | The brief: compliance retrieval plus rule check with full source; compare ARI vs simple RAG vs deterministic | DONE | `experiment/RESULTS.md` (three-way, 166 pages); `experiment/RESULTS.generalize-v8.2026-11-19.md` (the engine on 7 issuers); coverage in `05_returns/rag_rl/RR-2026-12-03-004_return.md` |
| RR-L04 | Explain it simply, in his own mental model: why no training beats BM25, why training collapses | IN-PROGRESS | Srujan texted his own explanation on 17 Nov (Vinay opened call 2 with "I saw the message"). The diagnosis is in `experiment/DIAGNOSIS.learning-step.md`. The one-page note is lane W1. |
| RR-L05 | Processing time at 10,000 documents; index/TOC-first ranking | IN-PROGRESS | **Done:** estimate of about 69 min from measured timings (`experiment/RESULTS.timing2.md`); index-first tested on 2 rooms (`experiment/RESULTS.indexfirst-b.2026-11-18.md` 0.643 vs 0.286, `RESULTS.indexfirst-c.2026-11-18.md` 0.905 vs 0.476). **Not yet:** the measured multi-room timing (T3, protocol `private/boss/protocols/T3-timing-multiroom.md`) and a TOC-first arm in the STAIR style are NOT-STARTED. |
| RR-L06 | Checklist fixed; map documents per point; his team's tool exists; share findings with the professor | IN-PROGRESS | The professor note was sent with the 18 Nov files (`reports/findings-for-professor.md`). The update draft is lane W1. |
| RR-L07 | Which method got the highest evidence recall; summary of the LinkedIn post (lnkd.in/p/dKYJbcbF) | IN-PROGRESS | **Recall answered:** the model ranking over the folder-and-date pick, 0.643 on his room and 0.905 on TCS; on the 166-page room, the model's order 0.714 against BM25 0.571 (`reports/vinay-detailed-2026-11-18.md`). **LinkedIn summary:** lane R4, GAP if a login is needed. |
| RR-L08 | "Check this one" (LinkedIn lnkd.in/p/gM_jzB8U) | NOT-STARTED | Lane R4, GAP if a login is needed. |
| RR-L09 | Reproduce the intern's method; make the engine beat any player on financial accuracy | IN-PROGRESS | B1 done and re-run by Level 0 (`experiment/RESULTS.peer-protocol.2026-12-02.md`); GLM review (`experiment/REVIEW.peer-protocol.2026-12-03.md`); B1b running; E10b (engine v9) running; P2 proposal (`experiment/PROPOSAL.accuracy-benchmark.2026-12-02.md`), whose run is now GO. |
| RR-L10 | ARI critique (14 Nov): per-role adapters, drift rollback, distillation, a stateful proxy; ACL leak | IN-PROGRESS | Lane D7: `experiment/DESIGN.acl-leak.2026-12-03.md` (a measured CPU experiment if under 10 min, otherwise a design card). Our engine learns nothing at query time, so it cannot leak across users that way. |
| RR-L11 | Certify figures: value, period, scope, arithmetic, page; the wrong-year figure that still reconciles | IN-PROGRESS | Lane D7: `experiment/AUDIT.certify-figures.2026-12-03.md` (the five parts against the engine JSON and the P2 benchmark, measured on the v9 outputs of 7 rooms). Engine v8 already blocks the restated-comparative wrong year (`experiment/RESULTS.generalize-v8.2026-11-19.md`). |
| RR-L12 | The reports Vinay received; "summary please"; the 3 Dec 1:35pm ask | DONE (draft, rewritten 3 Dec evening; the earlier six lines are withdrawn) | `05_returns/rag_rl/UPDATE_FOR_VINAY_2026-12-03.md`. Not sent. |
| RR-L13 | "Any experiment results?" on 3 Dec at 1:35pm. No priority named in the export. | DRAFT READY | The evening draft. Measured results are labelled as ours. The 56-question note is labelled as reported. Not sent. |
| RR-L14 | Five attachments, 13 Nov to 18 Nov, from the phone export of 3 Dec. | CLASSIFIED | No new experiment. Mapping is in the 3 Dec evening update below. |

Update 2026-12-03 08:20: E10b DONE (engine v9 verified and frozen; Maruti and Asian Paints 2 of 3, 0 wrong, as development results); B1b DONE (verified by re-run); W1 DONE (three drafts: `reports/mental-model-2026-12-03.md`, `reports/findings-for-professor-DRAFT-2026-12-03.md`, `reports/PROPOSAL.app-interface-2026-12-03.md`); R4 DONE (both LinkedIn posts read, `research_notes/linkedin-posts-2026-12-03.md`). P3a (the 12-company download) waits for Srujan's direct yes.

Update 2026-12-03 13:20 (VS-RAGRL-LEAD, ragrl-21, after the usage-limit pause):
- RR-L05: T4 DONE, verified by Level 0 re-run (`experiment/RESULTS.toc-first.2026-12-03.md`). Only 3 of 230 Reliance filings and 0 of 292 TCS filings carry a table of contents (MEASURED). The TOC-first arm equals flat BM25: 0.2857 on Reliance and 0.3571 on TCS for evidence recall@20. The folder-and-date pick scores 0.5000 and 0.5476. A STAIR-style method would need a built index, as STAIR itself assumes. T3 (multi-room timing) is still NOT-STARTED.
- RR-L10: D7 DONE, verified by re-run (`experiment/DESIGN.acl-leak.2026-12-03.md`). The registered verdict was LEAK NOT DEMONSTRATED: 2 of 3 conditions fired, and A's training took B's rank-1 slot on 15 of 15 questions. This is our linear ranker, not ARI itself.
- RR-L11: D7 DONE (`experiment/AUDIT.certify-figures.2026-12-03.md`). 36 of 64 bound figures carry all five parts; 0 of 10 arithmetic proofs name a year or a scope; 8 gaps are named as proposals.
- RR-L01: F1b2's worker session was lost in the pause. The bm25 stage was done; the a3 stage had crashed in torch checkpointing, and the runner was left uncompilable. Continuing as F1b3: the pre-registration stays unchanged, and the fix is disclosed in an AMEND note.
- RR-003: the Hack7 core 0.1.0 is installed and sealed by Level 0 (seal OK, 49 files, TREE equals the pin; 20 of 20 core tests PASS). Adapter worker A3 is RUNNING.

Update 2026-12-03 evening (RAGRL board, after packet RR-2026-12-03-006):
- RR-L12 and RR-L13: the six-line draft is withdrawn. The evening draft is `UPDATE_FOR_VINAY_2026-12-03.md`, with the same words in `RAGRL/reports/vinay-results-draft-2026-12-03.md`. Not sent. The Asian Paints fix is done (v9 and v10). Maruti and Asian Paints are 2 of 3 with 0 wrong, as development results.
- RR-L14: five attachments classified. Return: `RR-2026-12-03-006_return.md`. Ack: `RAGRL/_inbox_from_L1/ACK_RR-007.md`. No new experiment. The 13 Nov PDF is an Inter IIT problem statement. The 14 Nov essay and the architecture slide map to RR-L10, already done as D7. The plugins poster has no RAG-RL task. The short-note docx is the phone-export copy of RR-L12 and is not resent.
- RR-L09: P3a is running (twelve names picked, no manifest, no new keys). The pick note records a full-versus-free-float deviation for Srujan. P3b has not started. B1b and E10b are done, as the 08:20 update already said.
- RR-L01: F1b3 is running. stages_done is still bm25. No results file yet.
- RR-003: A3 is done. Gate 15 of 15, re-run 3 Dec 14:17. The 13:20 line that said A3 was running is the state at 13:20.

Update 2026-12-03 18:42 (ragrl-21, after the Grok handoff):
- RR-L12: the results for Vinay are built and with Srujan to read; nothing has been sent.
  - `RAGRL/reports/RAGRL - Example results for Vinay - 2026-12-03.docx`: 9 real examples, each checked against the rendered filing page.
  - `RAGRL/reports/Reliance due-diligence checklist - filled by our system.xlsx`: 20 rows, 5 answered and correct, 0 wrong, 2 partly answered, 13 "not found in filings" with reasons.
  - The 7-line WhatsApp text.
- RR-L03 and RR-L07: W3 method table DONE, verified (38 of 38 numbers on their cited lines).
- RR-L06: W4 checklist map DONE, verified (map.tsv byte-identical on re-run; 9 of 140 answered).
- RR-L11: E11 wrong-year certifier DONE. FAIL on both registered bars: 9 false alarms in one room, against at most 1, and an 86.7% catch rate, against 95%. An undisclosed fallback added after the run is recorded. E12 (engine v11, unit as printed: Sun Pharma is INR million) is RUNNING.
- RR-L09: P3a has 2 of 12 keys and is writing the other 10. P3b starts after P3a and E12, on the newest passing freeze.
- RR-L01: F1b3 is running, still before its a3 stage.

Update 2026-12-04 10:30 (L1, final measured results independently verified):
- RR-L09 / P3b: DONE as a registered experiment, with a negative coverage result. The scorer rerun reproduced `scores.json` sha256 `54bd3225e42b32d8f7add900e0d3c58c9a79a71930928540f0c69d2b02d0ca25`: 24 produced of 828, 804 missing, 0 wrong, coverage 2.90%. Dixon alone passed with 2 of 3 balance sheets; JSW Steel bound 1 of 3 and the other ten bound 0 of 3. No wrong-number rate is claimed below the registered 150-value floor. Full result: `RAGRL/experiment/RESULTS.accuracy-benchmark-12.2026-12-03.md`.
- RR-L01 / F1b4: DONE as a registered experiment; the ARI student track is killed on our corpus by the Reliance result. The report rerun was byte-identical. Reliance A3 transfer recall@20 is 0.0000 against 0.5000; TCS is 0.5952 against 0.5476. A1 has no bar; A2 was absent under the cost gate. Full result: `RAGRL/experiment/RESULTS.ari-faithful.2026-12-03.md`.
- RR-L12 and RR-L13: the control-plane draft now carries these final results and remains NOT SENT. The earlier lines saying the twelve-company and faithful-student runs were still pending are historical.
- RR-L05: T3 multi-room timing remains uncompleted; a timing watcher is not a measured result. No new timing claim is made.
- No RAG worktree commit was made from this mixed active tree. No push and no Vinay contact.

Update 2026-12-06 14:00 (L1 verified sync to disk truth + RR-2026-12-06-003 dispatch):
- RR-L05 (T3 multi-room timing): DONE and L1-verified (`experiment/RESULTS.timing3.2026-11-18.md`, completed 4 Dec: 32.32 min end-to-end, 1.295× pre-registered prediction, within the 1.5× bar; 69-minute 10,000-document projection stands).
- RR-L09 / RR-L16 / RR-L17: Engine v18 verified (`05_returns/rag_rl/RR-2026-12-06-002_return.md`, 06 Dec 05:00): 9/9 freeze verified before/after, 10/13 benchmark PASS (TITAN 3/3 and LICI 2/3 joined), 6/6 development PASS, 0 wrong across all 19 rooms, 25/39 bound, 81/144 known-key bindings (56.25%) + 8/12 Reliance UNKNOWN. SBILIFE, COALINDIA and ULTRACEMCO remain honestly diagnosed-blocked on damaged/scope-indeterminate source pages.
- Board/repo cleanup note: `PASTES.md` was intentionally removed on 3 Dec; live work list is this ledger plus `RAGRL/BACKLOG` / `BOSS_NOW.txt`.
- RR-L11 / RR-L12–13 follow-up (`RR-2026-12-06-003` dispatched 6 Dec 14:00): Figure Certifier v2 sidecar (`E11r`, zero edits to frozen v18 9/9) + workspace tracker sync and refreshed dated `2026-12-06` local Vinay drafts (NOT SENT).

Update 2026-12-06 14:30 (L1 verified — `RR-2026-12-06-003` verified & `RR-2026-12-06-004` dispatched):
- `RR-2026-12-06-003` L1-VERIFIED (`05_returns/rag_rl/RR-2026-12-06-003_return.md`, sha `c0548b1f...`): 9/9 engine v18 freeze untouched; `tests_rr_l11_v2.py` `11/11` pass; `certify_v2.py --all` caught `316/316 (1.0000)` mutations (`>=0.95` bar MET), `158/165` clean figures certified, `0` false alarms in 18 of 19 rooms, `7` false alarms in Grasim (`P3_SCOPE_NOT_ON_PAGE` on untitled continuation page `...e859dbc8a75d::p31`, `<=1` bar NOT MET, honest negative preserved); `scorer_sanity_rr_003.py` matched all 19 rooms with `0` differences.
- L1 audit caught stale line 57 in `RAGRL/reports/vinay-results-draft-2026-12-06.md` (`"The three companies that pass from the exchange set are a set of three..."`, contradicting line 13's `10 of 13` passing). `ollama list` returned zero local Ollama models.
- `RR-2026-12-06-004` dispatched (`opencode/subq-savant-1.4-free`): fix draft line 57 + regenerate 2026-12-06 `.docx` (NOT SENT), pre-register & evaluate `RR-L11` Certifier v3 (`E11r2` continuation-page scope inheritance sidecar), and execute `N2` Part B deterministic retrieval-pool ablation (`full` vs `BM25 top-20` vs `folder-date top-40`) on frozen v18 across the 18 keyed rooms.

Update 2026-12-06 15:30 (L1 verified — `RR-2026-12-06-004` COMPLETE & L1-VERIFIED):
- `RR-2026-12-06-004` L1-VERIFIED (`05_returns/rag_rl/RR-2026-12-06-004_return.md`, sha `3fcc13fe...`): Engine v18 9/9 freeze OK before/after, `certify_v2.py` hash unchanged. Task 1: line 57 fixed to "10 of 13 pass on the exchange set, which is 9 of 12 keyed companies plus Reliance at 2 of 3 with no key" (aligns with line 13); .docx regenerated, NOT SENT; 3/4 Dec files preserved. Task 2: Certifier v3 (`E11r2`) — PREREG → tests (9/9 fixtures PASS) → `certify_v3.py --all`: **165/165 clean figures certified, 0 false alarms in every room (≤1 bar MET), 330/330 mutations caught (1.0000, ≥0.95 bar MET)**. The 7 Grasim continuation inheritances fixed precisely the v2 gap. Task 3: Retrieval-pool ablation on 18 keyed rooms — Arm A (full): 39/54 bound, 136 known-key, 0 wrong, 15 pass; Arm B (BM25-20): 37/54, 132, 0 wrong, 14 pass (loss: NTPC PASS→FAIL); Arm C (recency-40): 0/54 (SE notices/transcripts, no audited statements) — registered as negative result; Arm C2 (folder-date-40, exploratory): 5/54 bound, 25 known-key. No arm produced a wrong figure. Two corrections: (1) reproduction requires `/usr/local/bin/python3` (Homebrew `python-docx`, `PyMuPDF`); (2) new experiments registered in `harness/EXPERIMENTS.md`. No Ollama pull, no downloads, no training, no git push, no deletion, no Vinay contact.

## Update 2026-12-06 17:44 IST — L1 verification of RR-2026-12-06-006: PASS

Return `05_returns/rag_rl/RR-2026-12-06-006_return.md`, sha256 `eb9926310e00df0513aa5050dfbe1c17815e390c58f01dcdeafbc0a771605c10`. Verification event `02_memory/events/2026-12-06_rr_006_verified_001.json`. Executed by fresh lead `4eb8bbd3` on `opencode/opencode/subq-savant-1.4-free` (prior RR lead's minimax-code route hit Token Plan limit 2056 after RR-005).

**Third registered certifier-v2 measurement MET:** 165 emitted certificates over 19 v18 rooms, 165 with `proof_year_scope_bound` true = 1.0000 against the registered 100% bar (158/158 among certified rows; literal period/scope string check also 165/165). L1 re-ran `private/tmp/measure_proof_bound_v2.py` read-only and reproduced all totals (rc=0). First recording — RR-003 never ran it separately — now in `harness/EXPERIMENTS.md` append-only (diff 17 insertions / 0 deletions incl. RR-005's 16). Engine freeze 9/9 OK, keys 12/12 OK, `certify_v2.py` unchanged at `0cb7ed3c...`. No defects found.

The v2 lane is now completely recorded: catch bar MET (316/316), false-alarm bar NOT MET (7 Grasim P3 alarms, preserved honestly), bounded-proof bar MET (165/165). No Vinay draft change — the draft's certifier claims are v3 numbers and do not depend on this.

Dispatched `RR-2026-12-06-007` (L1-recommended, decline freely, same lead continued): pre-registered cheaper-ranker measurement from RR-005's cost split (BM25 ranking 3.443s dominates pool construction, r=0.875 with page count). Local deterministic candidates only, no pulls; adoption remains Srujan's decision.

## Update 2026-12-06 17:53 IST — L1 verification of RR-2026-12-06-007: PASS (1 low defect)

Return `05_returns/rag_rl/RR-2026-12-06-007_return.md`, sha256 `891d0c203e17a778c7365e7dc9e261b07696d51977e5061de9e6f0c1337a71d3`. Verification event `02_memory/events/2026-12-06_rr_007_verified_001.json`. Executed by lead `4eb8bbd3` (continued from RR-006), pre-registration `91a9c337...` written 17:45:33 before any timing run (mtimes confirm ordering).

**D1 (inverted-index BM25-20): all three bars MET.** Same BM25 scoring over an inverted index; pool identical to BM25-20 in 18/18 rooms (JSON `pool_identity`), coverage identical (37 bound, 132/136 known-key, 0 wrong, 14 passing, NTPC still FAIL under the pool). Total **3.261s** vs registered bar 6.506s and same-run reference 5.326s; ranking 2.895s -> 0.825s (-71.5%), tokenization unchanged 0.58s; aggregate ranges non-overlapping, per-room median lower in all 18 rooms. **D2 (binary-idf): time and accuracy bars MET, coverage bar NOT MET** (36 bound, 126 known-key; NTPC recovered to PASS, MARUTI lost to FAIL) — reported straight, not rounded up. Results JSON totals match the return exactly; L1 did not re-run the timing runner in place (would overwrite hashed artefacts). Freezes 9/9 + 12/12, registered pools 54/54, EXPERIMENTS diff 18/0.

**Low defect:** the cheaper-pool manifest reproduction command is stated from the project root but its paths are relative to `private/experiment/n2/` (verifies 54/54 from there). Recorded in the verification event.

**Consequence:** the RR-005 named lever (ranking, not pool size) is measured and works. Adoption is Srujan's decision; nothing recommended as adopted. Vinay draft updated (NOT SENT): the "measuring what it actually saves" sentence now carries the measured 3.3s vs 6.5s at identical coverage, NTPC caveat retained, adoption undecided. **RR disposition: NO_CHANGE** pending Srujan's D1 decision and direction on SBILIFE/COALINDIA/ULTRACEMCO.

## Update 2026-12-06 21:38 IST — L1 verification of RR-2026-12-06-008: PASS, no defects

Return `05_returns/rag_rl/RR-2026-12-06-008_return.md`, sha256 `cf8f7a9cc220ec90331ac52db1c3ef36d7cf7fec5c0dfb09a4362763cff54212`. Verification event `02_memory/events/2026-12-06_rr_008_verified_001.json`. Executed by fresh deepseek lead `0a8f3679` under Srujan's keep-working directive.

**Census reproduced where checkable:** frozen scores verdicts bound 0/3 wrong 0 for SBILIFE/COALINDIA/ULTRACEMCO; L1 summed `simulate.json` directly — baseline 41 bound/136 correct/0 wrong, M1+M2 (the two DRAFT rules) 42/144/0, M1+M2+M4 43/146/0 — all matching the return. Three different failure layers: SBILIFE scope/precision (standalone key vs consolidated pages; admitting twins binds 4 of 6 fact-years wrong — owner scope decision), COALINDIA damaged captions/text + unbound columns from empty stored headers (2024/2023 corpus-rebuild class), ULTRACEMCO missing statement signature + total_equity never printed exact. Split-cell join measured (+2 correct, 42,499 cells rewritten) and left unregistered. Freezes 9/12/54 intact, registry diff 19/0, no engine edits.

Dispatched `RR-2026-12-06-009`: D1 adoption evidence package (certify_v3 over D1 pools), fresh lead on probed subq route.

## Update 2026-12-06 21:52 IST — L1 verification of RR-2026-12-06-009: PASS, no defects

Return `05_returns/rag_rl/RR-2026-12-06-009_return.md`, sha256 `ad67df302ee6e3e9ca7d5b9249433602fe376f7e900b6736608abbe824d36221`. Verification event `02_memory/events/2026-12-06_rr_009_verified_001.json`. Executed by fresh subq lead `2b688a1f`.

**D1 inputs reconciled to RR-007 exactly before certification** (bound-figures JSON status RECONCILED: 37 bound / 132 known-key / 0 wrong / 14 passing; zero-figure rooms = the three blocked rooms). **Certifier pass clean:** 132 presented / 132 certified / 0 false alarms in every room / 264/264 mutations caught / 5 Grasim inheritances / fixtures 9/9 — against the honestly-distinguished RR-004 baseline (165/165 over 19 rooms full-scan inputs; different universe, stated). Freezes 9/12/54/54, certifiers byte-unchanged, registry diff 20/0. The D1 adoption evidence table is now complete on time, coverage, wrongs and certifier cleanliness, with the NTPC pool-loss caveat carried verbatim. Adoption remains Srujan's decision.

Dispatched `RR-2026-12-06-010`: COALINDIA corpus-rebuild candidate measurement (sidecar only, control-simulation required), fresh lead rotated to deepseek.

## Update 2026-12-06 22:12 IST — L1 verification of RR-2026-12-06-010: PASS, no defects

Return `05_returns/rag_rl/RR-2026-12-06-010_return.md`, sha256 `d420e814be46345268f1fbf430faafbfea45d5c0bc7c5ed63abf672cf9054c27`. Verification event `02_memory/events/2026-12-06_rr_010_verified_001.json`.

Honest negative reproduced: control and re-extract candidate corpus sha both `b206d895...` (byte-identical — registered corpus equals fresh build output, check_cells 0 differing cells/labels on all three pages); OCR candidate recovers column dates yet binds 0/0/0 alongside control for three measured reasons (srATEMENT title misread kills consolidated_bs, fill-columns guard refuses p10 rows, split numeric tokens parser will not join). Text layer itself carries wrong borrowings digits vs image/key on p12. Freeze logs byte-identical; recommendation not to adopt recorded.

Dispatched `RR-2026-12-06-011`: split-numeric-token census + key-blind join-rule simulation (preregistered shapes, baseline-reproduction halt required).

## Update 2026-12-06 22:20 IST — L1 verification of RR-2026-12-06-011: PASS, no defects

Return `05_returns/rag_rl/RR-2026-12-06-011_return.md`, sha256 `67fbdca97ac69be3211db905935861fecc1bce3ebf58edc09e9c0b29c14d8d4a`. Verification event `02_memory/events/2026-12-06_rr_011_verified_001.json`.

Preregistration (22:21:17) precedes all census/simulation outputs; baseline reproduced exactly (41/136/0, summed by L1 from simulate.json). Key-blind join variants V1/V2 null (41/136/0), V3 net-negative (40/136/0: loses DIXON 2024 total_assets via identity_ok flip, gains COALINDIA cash in extra arm), zero wrong binds throughout; every rewritten cell is an M4 cell (835/10,618/16,189) — token joining does not escape the unregistered split-cell mechanism's blast radius. No variant is adoption evidence, correctly reported.

Dispatched `RR-2026-12-06-012`: ULTRACEMCO statement-signature census + simulation (preregistered variants, distinct from M1/M2), fresh lead rotated to deepseek.

## Update 2026-12-06 22:58 IST — L1 verification of RR-2026-12-06-012: PASS, no defects

Return `05_returns/rag_rl/RR-2026-12-06-012_return.md`, sha256 `4acffa415f391771473e3ba41d873c5bd9d75e5cf36ec749054c40e44360f9b2`. Verification event `02_memory/events/2026-12-06_rr_012_verified_001.json`.

L1 summed simulate.json directly: baseline 41/136/0; V1 41/144/1 (sole wrong = ULTRACEMCO 2025 borrowings 23,030.99 vs key 23,031.03, verbatim record); V2 42/138/9 (LT 8 wrong incl. assets 186,416.35 vs 379,524.1, plus the same UC wrong); V3 42/133/8 (LT 8 wrong, UC clean via resolver refusal). Census surface is 2 rooms / 11 pages, not 19. Decisive discriminator: one printed scope word (LT standalone header on p33) — V1 reads it and leaves LT untouched; V2/V3 type LT standalone as consolidated and bind every figure wrong (correct 6->0). All variants NOT MET, correctly reported; preregistration (22:44:49) precedes all outputs; freezes intact; registered corpus unchanged.

Dispatched `RR-2026-12-06-013`: ULTRACEMCO borrowings near-miss root-cause trace (key decomposition + declared arithmetic search + resolver-refusal mechanism), fresh lead rotated to deepseek.

## Update 2026-12-06 23:18 IST — L1 verification of RR-2026-12-06-013: PASS, no defects

Return `05_returns/rag_rl/RR-2026-12-06-013_return.md`, sha256 `3f748770721cc9efd7b3f2699cf37e4a9f6472558871a43237f838fc25625fce`. Verification event `02_memory/events/2026-12-06_rr_013_verified_001.json`. Completed by continuation lead `4072108c` on tinsel-alpha after prior lead's deepseek free-limit death mid-trace (archived by L1; inherited artefacts re-verified byte-identically before completion).

**Decisive find, verified by L1 directly from the frozen key:** ULTRACEMCO 2025 total_borrowings is DERIVED-labelled with arithmetic "15780.77 plus 7250.22 is 23031.03" — the components sum to 23,030.99, so the key's stated total is wrong by 0.04. 2024 (5,307.78+4,990.61=10,298.39) and 2023 (5,356.41+4,544.37=9,900.78) arithmetic is correct. No same-page pair/triple sums exactly to 23,031.03 in the declared search (25,816 primary / 159,410 secondary evaluations, 0 exact). The page was right; the key is wrong, isolated to 2025. V3's refusal mechanism traced to run_checklist.py:891-903 cross-filing disagreement. Recommendation (owner-level): correct the key total via a separate approved packet with re-freeze, or accept permanent unbound/wrong on this fact. No mechanism packet warranted.

Dispatched `RR-2026-12-06-014`: SBILIFE insurer-scope simulation (preregistered key-blind variants over copies), fresh lead rotated to seaglass-alpha-free.

## Update 2026-12-06 23:40 IST — L1 verification of RR-2026-12-06-014: PASS, no defects

Return `05_returns/rag_rl/RR-2026-12-06-014_return.md`, sha256 `3e4b08cdecca26239fa41b629eed9f3c6b047aded99e86dc0b58ac039ad49bdc`. Verification event `02_memory/events/2026-12-06_rr_014_verified_001.json`.

L1 summed simulate.json directly: baseline 41/136/0 exact; S1 41/136/0 (SBILIFE unchanged, 5 HDFCBANK promotions unscored); S2 44/138/4 NOT MET (SBILIFE 0->3 bound, +2 correct, 4 paisa wrongs verbatim: 2024 assets +0.12, equity -0.06; 2023 assets +0.33, equity -0.21); S3 41/136/0. Preregistration 22:44:49 precedes all outputs. Decisive finding: SBILIFE insurer pages print no scope word (own_scope/nearby_scope(3) None on all 10 signature pages) — the audited-standalone key scope cannot be read keylessly, and standalone page values differ from key at paisa level. Scope/keying decision remains Srujan's; nothing adopted.

Dispatched `RR-2026-12-06-015`: all-keys DERIVED arithmetic audit (exact Decimal 2dp), fresh seaglass lead.

## Update 2026-12-07 08:52 IST — L1 verification of RR-2026-12-06-015: PASS, no defects

Return `05_returns/rag_rl/RR-2026-12-06-015_return.md`, sha256 `9401993b4b7a21cb6df9c575e6353372cb9ebfb62cb5b827ff71e53641fd6903`. Verification event `02_memory/events/2026-12-06_rr_015_verified_001.json`. Completed by continuation lead `4695993b` on tinsel after prior seaglass lead's header-timeout death (archived by L1); inherited census artefacts re-verified by recomputation, not trusted blindly.

L1 independently re-read entries.json: 1,140 entries, exactly one mismatch-flagged row — ULTRACEMCO 2025-03-31 total_borrowings (the known +0.04 control). The other 26 DERIVED-with-components entries recompute exact at Decimal 2dp; 3 TITAN segment_revenue string-vs-stated differences (+23/+20/+8) are supplementary rows explained in-string, not primary mismatches; 8 DERIVED comparative entries lack arithmetic strings (listed). Canonical 12-file key set unchanged (12/12 freeze re-verified).

Dispatched `RR-2026-12-06-016`: RELIANCE UNKNOWN-key census (inventory + page-value trace, read-only), fresh deepseek lead.

## Update 2026-12-07 08:58 IST — L1 verification of RR-2026-12-06-016: PASS, no defects

Return `05_returns/rag_rl/RR-2026-12-06-016_return.md`, sha256 `0f84a86cfd9d252d705148a457f603cb224f5725010173f8e0324fa123fc6874`. Verification event `02_memory/events/2026-12-06_rr_016_verified_001.json`. Completed by continuation lead `851d23a7` on tinsel after prior lead's deepseek free-limit death mid-trace (inherited artefacts re-verified).

L1 independently counted 12 UNKNOWN-labelled entries in the canonical RELIANCE key (private/experiment/issuers-20261203/keys/RELIANCE.json, sha 147aacff...; scope audited consolidated, INR crore, frozen 2026-12-05) and confirmed RELIANCE is absent from the 12-file keys-freeze manifest with no experiment/keys/RELIANCE.json — the packet's manifest assumption corrected on disk evidence. Reconciliation exact: 136 key-equal + 8 UNKNOWN reads = 144 (2025x4 + 2024x4 non-null bindings; remaining 4 UNKNOWN are 2023 missing_bindings). Page candidates exist for all 12 UNKNOWNs; 2025 cash remains ambiguous (106502 garbled-row vs scores-page absence).

Dispatched `RR-2026-12-06-017`: draft RELIANCE key completion sidecar (canonical untouched, ambiguous stays UNKNOWN), fresh tinsel lead.

## Update 2026-12-07 09:01 IST — L1 verification of RR-2026-12-06-017: PASS, no defects

Return `05_returns/rag_rl/RR-2026-12-06-017_return.md`, sha256 `588d678ce18c73defa053f3b8a0b21d814b1a9b65d33d0d9e498d7996586acfc`. Verification event `02_memory/events/2026-12-06_rr_017_verified_001.json`.

L1 compared draft vs canonical recursively: schema key-sets identical (no extra/missing fields anywhere); 34 differing leaf paths confined to facts by period (2025: 10, 2024: 12, 2023: 12). Filled values read directly from draft match RR-016 traces exactly — 2025 assets 1950121 / equity 1009626 SOURCE, borrowings DERIVED 347530.00; 2024 assets 1755986 / equity 925788 / cash 97225 SOURCE, borrowings DERIVED 324622.00; 2023 assets 1607431 / equity 828881 / cash 68664 SOURCE, borrowings DERIVED 313966.00. 2025 cash remains UNKNOWN null with both readings annexed (correct non-guess). Canonical key sha 147aacff... unchanged; freezes 9/12/54.

Dispatched `RR-2026-12-06-018`: draft-key scoring simulation (canonical control arm + blast-radius no-leakage proof), fresh tinsel lead.

## Update 2026-12-07 09:05 IST — L1 verification of RR-2026-12-06-018: PASS, no defects

Return `05_returns/rag_rl/RR-2026-12-06-018_return.md`, sha256 `6cfceda9edde57bb14c8c1e529281e0d798790dc3757c0ba9789a77e4b5b2619`. Verification event `02_memory/events/2026-12-06_rr_018_verified_001.json`.

L1 summed simulate.json directly: control totals 41/136/0 exact; draft arm 41/143/0 (+7 correct, bound unchanged, 0 lost, 0 wrong); reliance_control_check bound 2 correct 0 wrong 0 with 8 UNKNOWN reads (2025 cash engine-read 106502.0 on fb1d955d020a::p16 vs draft null = unbound, never correct); blast_radius_other18_identical=true, leakage rooms []. Preregistration 09:00:56 precedes outputs 09:01:44. Canonical key/corpus unchanged; freezes intact.

Dispatched `RR-2026-12-06-019`: RELIANCE 2025 cash page-image verification (single-page render, three readings, CONFIRMED/GARBLED/INDETERMINATE verdict), fresh deepseek lead.
