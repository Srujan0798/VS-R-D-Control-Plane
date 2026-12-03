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
