# WHAT WE SHOULD COMPLETE — transcript-derived priority plan (2026-12-23)

**Basis:** all 26 canonical call/meeting records (`raw_call_transcripts.md`, `raw_call_transcripts_refined.md`, `CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md`), the 18–21 Dec owner/protocol inputs, and the installed 2026-12-22 unified final protocol set.
**Latest recording:** 2026-12-21 16:29 IST (Record 26). No 22 Dec recording exists; Downloads has nothing unprocessed.
**Rule:** this is a prioritised completion map, not a claim of completion. Each row names the existing version contract/gate that owns it and the evidence that would count as done.

---

## 1. What we should complete first (in this order)

### Priority 1 — Theme B (Video RAG): one hosted, manually testable product
Stakeholder basis: Vinay R26 (21 Dec): "host the repo on a server and set it up so I can see it", "just message me when you post it", video extraction is the **first priority**; R25 (20 Dec): "I need it live on my system so that I show from my system", asks measured retrieval speed. Nilesh 20 Dec message: "Please host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually".

| # | Must complete | Source | Owning contract / work item | Status at 2026-12-23 00:19 IST | Done means |
|---|---|---|---|---|---|
| B1 | Host full frontend + backend on the VaultStack PC, independent of the owner's laptop | R25, R26, Nilesh 20 Dec | TB-V1.2 `W6` | In progress (L0-B r4 running) | Service reachable from outside the laptop; remote reachability + health + restart verified |
| B2 | Honest match states: no-result, unsupported, backend-down, loading/error | R25/R26 + contract | TB-V1.2 `W3` | In progress | Every state implemented and tested, no fabricated match |
| B3 | Valid timestamp/segment localisation with honest labels | contract | TB-V1.2 `W4` | In progress | Measured timestamp evidence; approximate locations labelled honestly |
| B4 | Security/access/robustness basics | contract | TB-V1.2 `W5` | In progress | Access control + failure-path tests pass |
| B5 | Manual-tester pack: URL/access path, sample queries, expected behaviour, corpus scope, limitations, feedback path, restart/health instructions | R26 + contract | TB-V1.2 `W7` | In progress | One authoritative tester guide + operator runbook on disk |
| B6 | Report retrieval speed as measured numbers | R25 | TB-V1.2 `W2` / acceptance | Frozen 108-query set committed `2370760`; judge labels pending | Honest measured latency/accuracy numbers from frozen evaluation |
| B7 | One full acceptance run + release bundle + completion report | portfolio | TB-V1.2 `W8` | Not yet; no completion report on disk | L1-B independent review passes the contract gates; then **owner** sends URL/key to Vinay |
| B8 | Device/network access for Vinay (where he opens it) | R25/R26 | Owner decision | Open | Owner chooses path and confirms Vinay can reach it |

### Priority 2 — Theme A (Contract OCR): close one thing, hosted and reachable
Stakeholder basis: Vinay R26: OCR is second priority; "close one thing"; code quality / production structure; Srujan reported the OCR "server problem, unable to connect". R25: structured output across many contracts — table of media/rights terms with yes/no indicator and reference; study the tool he shared ("open contract or something" — confirmed as OpenContracts; Vinay also asked about ContextGem and LexNLP on 18 Dec WhatsApp). R21 (15 Dec): target ≥90% accuracy (a spoken target, not an accepted metric), 4–5 good + 4–5 failing samples, try alternative OCR/extraction methods.

| # | Must complete | Source | Owning contract / work item | Status at 2026-12-23 00:19 IST | Done means |
|---|---|---|---|---|---|
| A1 | Fix the connection/server blocker: one-command launch → reachable gated hosted URL | R26 | TA-V1.3 `W3, W6, W7` (gates G11, G19, G20) | In progress (L0-A r2 running; W4 committed `4c3c6c9`) | Hosted end-to-end check passes from a second device/network |
| A2 | Access control for hosted mode; synthetic-only store (no real contracts served) | R-B / contract | TA-V1.3 `W4` (G18) | Evidence files written 00:12 IST | Gated access verified; real contracts excluded |
| A3 | Close the single-contract journey end to end: upload → typed attributes → click field → exact PDF page/highlight → export | Nilesh + R26 | TA-V1.3 `W5, W9`, gates G1–G11 | In progress | Full demo gate passes with evidence bundle |
| A4 | Code quality: git hygiene, lint debt paid, engine byte-identical | R26 | TA-V1.3 `W1, W2` (G12, G13) | W4 committed; W1b de-identification verification running | Baseline commit/tag + lint gate pass + engine equivalence proof |
| A5 | Study OpenContracts / ContextGem / LexNLP ideas for clause extraction | R25, 18 Dec WhatsApp | TA-V1.3 `W8` | `docs/OPENCONTRACTS_IDEA_REVIEW.md` written (19,121 B); addendum §13 widened to ContextGem + LexNLP | Documents-only idea review delivered, no new dependency without approval |
| A6 | Multi-contract structured table: media/rights terms, yes/no indicator, reference per contract | R25 | TA-V1.4 "Many contracts" | Planned — not dispatched | Batch upload + cross-contract table (14 attributes × N docs) with cell→source links |
| A7 | 4–5 good + 4–5 failing Contract OCR samples; alternative extraction methods benchmark | R21, R-B1 | TA-V1.6 "Alternatives" (needs owner decision D6) | Not started — blocked on gold set + isolated-install approval | Same-corpus measured comparison; adopt only on measured improvement |
| A8 | Honest quality measurement (no ungrounded "90%" claims) | R21, contract §E | TA-V1.5 "Measured" | Planned — needs reviewer-correction workflow and human gold set | Defined gold set + measured metrics with labelled limits |

### Priority 3 — Portfolio working standard (applies to both themes now)
| # | Must complete | Source | Status / owner |
|---|---|---|---|
| P1 | One visible, completed, verifiable artifact hosted so Vinay can open it | R26 | In progress via B1–B7 / A1–A4 — not yet complete |
| P2 | Own-quality production code and thinking, not relaying agent output | R26 | Contract §E evidence standard enforced; L0 owns code, L1 reviews independently |
| P3 | Update Vinay when posted (owner sends; agents never contact him) | R26 | Waiting on version acceptance + owner send decision |

---

## 2. Other projects — current transcript-stated position (do not start ahead of Theme A/B)

| Project | Latest call-stated position | What remains | Blocking owner decision |
|---|---|---|---|
| Medical Dataset / RX | R25 (20 Dec): RX not highest priority now; can be taken slowly. R22 (16 Dec): verify 2–3 medicine items with a clinician | Local candidate evidence only; release gates open | Visual/privacy/clinical review; independent reviewer designation; masked-representation permission; 2–3 medicine verification |
| MediaCell | R21/R23: no new build request; external delivery remains blocked | Mechanical package verified 79/79; rights 10/10 missing | Rights/asset clearance + explicit send approval |
| RAG-RL | Owner-held/paused (18 Dec) | Paused | Owner |
| Vault Vision / South | Owner-held/stopped (18 Dec) | Paused | Owner |
| Media Second Brain | Contract/domain/compatibility only | Not active in current two-theme priority | Owner |
| Portfolio memory / transcripts | 26/26 records complete and verified | G8 owner decision on 13 call-event schema drifts; 22 recordings still inference-attributed (G9) | Owner decision on G8 |

---

## 3. Immediate execution plan on disk right now

1. **L0-B r4 (`51464616`)** completes TB-V1.2 W1–W8 in `/Users/srujansai/Desktop/ZEE`; **L1-B r4 (`88047fab`)** reviews the integrated completion report against the contract gates and accepts/rejects with evidence.
2. **L0-A r2 (`09bc311b`)** completes TA-V1.3 W1–W9 in `/Users/srujansai/Desktop/ZEE`; **L1-A r4 (`abacd93a`)** reviews and accepts/rejects.
3. After both reviews: L1-A dispatches TA-V1.4 (multi-contract table), L1-B dispatches TB-V1.3 (library growth) — both already pre-planned in their roadmaps.
4. Owner actions needed to make the hosted products testable by Vinay: choose/share access path, confirm ngrok/tailnet privacy position, send URL/key.
5. Agents never message Vinay and never claim acceptance without evidence.

**Live route:** only `antigravity/gemini-4-neon` (`full-access`) verified working on 22 Dec 18:31 UTC (23 Dec 00:02 IST); see Standing Order §6.
