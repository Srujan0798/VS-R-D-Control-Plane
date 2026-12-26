# THEME A (Contract OCR) — L1-A LEDGER
## Source / decision ledger · acceptance matrix · version register
**Owner of this file:** L1-A, complete product owner of Theme A. Control plane, `/Users/srujansai/Desktop/VS R&D CP`.
**Authority:** `00_governance/CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/` and `04_dispatch/central/L1_STANDING_ORDER_UNIFIED_2026-12-22.md`.
**Last updated:** 2026-12-24 (L1-A — TA-V1.4 defect closure complete; TA-V1.4 verified locally on branch `ta-v1.4` HEAD `a46b86a`, manifest `23f231b6…` 150/150 OK, engine frozen `1.1.0`, G21 `NOT_TESTED`, **NOT deployed**; TA-V1.3 live & healthy on VaultStack PC serving both canonical PC `https://afe7-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app` and transient Mac `https://8f0c-2401-4900-88e1-80b79ca9-34ba-36a3-5e31.ngrok-free.app` (200/200/401); `correctness vs human gold: NOT MEASURED` — 0 human labels; qwen2.5vl:7b hallucinated 82/238 reference-diff slots).
**How to use after a context reset:** read sections A and G first, then the active contract named in A. Re-run the commands in G before trusting any "verified" line.

---

## A. Version register

| Version | Status | Evidence | Active contract / notes |
|---|---|---|---|
| **TA-V1.2** | Accepted (L2, 22 Dec 02:25 IST). **Re-verified by L1-A 22 Dec 20:08 IST**: `gate_checks.py` → 11/11 PASS, `all_pass=True` | `ZEE/outputs/l2_1423/theme_a_product/release/` (manifest-hashed; ZEE is not git). Local only, `127.0.0.1:8766`. `DEFECTS.md` D1–D9. Honest gap: `correctness vs human gold: NOT MEASURED` | Being preserved by L0 as `releases/TA-V1.2/` (rollback). Baseline git tag `ta-v1.2-accepted` |
| **TA-V1.3 "Hosted & Closed"** | **ACCEPTED (L1-A, 23 Dec 10:35 IST)** — **21/21 gates PASS (`all_pass=True`)**, tagged `ta-v1.3` (`4f023be`). **Code ZIP packaged & verified 15:04 IST for Nilesh** | Contract `04_dispatch/central/L1A-L0-TA-V1.3-VERSION-CONTRACT-2026-12-22.md` (incl. §13 + §14 Option 1 VaultStack PC addendum, sha256 `343ce7d8…`). L0 completion: `ZEE/outputs/l2_1423/theme_a_product/L0_COMPLETION_TA-V1.3.json`. L1 acceptance: `05_returns/zee/L1_THEME_A_TA_V1_3_ACCEPTANCE_2026-12-23.json`. Nilesh code ZIP: `/Users/srujansai/Desktop/ZEE_THEME_A_CONTRACT_TA-V1.3_2026-12-23.zip` (`2,478,196` B, 153 members, `sha256: 6fbc1123…73b1913`, 0 keys, 0 real contracts) | **Deployed engine truth:** deterministic **PyMuPDF (`1.27.2.3` Mac / `2.2` PC `zee-ocr-venv`) + RapidOCR `3.10.1` / ONNX Runtime CPU — 0 external model calls**. *(Local Ollama `Qwen2.5-VL 7B` on VaultStack PC was only the earlier W5 scanned-page candidate route, NOT part of TA-V1.3.)* Live on VaultStack PC (`vaultstackai`, `127.0.0.1:8766`, `zee-theme-a.service` + `zee-theme-a-ngrok.service` on shared ngrok agent, `Linger=yes`, cron watchdog). Public HTTPS URL: `https://afe7-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app` (gated, key at `/home/srujan/zee-theme-a/app/secrets/access.key` mode `0600`). **Dual URL truth (24 Dec):** canonical PC `https://afe7-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app` AND transient Mac `https://8f0c-2401-4900-88e1-80b79ca9-34ba-36a3-5e31.ngrok-free.app` both serve TA-V1.3 (200/200/401), engine `1.1.0`. Theme B (`https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app`) verified untouched. `correctness vs human gold: NOT MEASURED` |
| TA-V1.4 "Many contracts & attribute accuracy" | **VERIFIED LOCALLY (branch `ta-v1.4`, HEAD `a46b86a`), NOT deployed, cutover NOT AUTHORIZED** — release manifest `23f231b6…` (150 content files, 43,114,150 bytes, verifier 150/150 PASS), gates 26/27 PASS (G21 `NOT_TESTED`, 0 FAIL), pytest 127 passed, vitest 95 passed, ruff 0, tsc 0, npm build green, E2E grid 7/7 green (7 unique screenshots, loopback labels). Engine frozen `1.1.0` (no engine bump). Honest gaps documented below. | Draft: `04_dispatch/central/L1A-L0-TA-V1.4-VERSION-CONTRACT-DRAFT-2026-12-23.md` | (1) **E8 Many Contracts:** batch upload (multi-PDF / safe ZIP), N×14 cross-contract comparison grid, cell → `/runs/<id>?field=<key>` PDF highlight deep link, batch CSV/JSON export, per-cell reviewer `corrected_value` (gold-set seed for TA-V1.5); (2) **E15 Nilesh accuracy debug loop:** larger local contract test set, attribute-by-attribute comparison vs reference extraction (privacy-guarded: cloud Gemini on non-confidential/approved/redacted docs only; local Ollama Qwen / manual on real client contracts), per-field mismatch log with page/quote/root cause, targeted fixes for recurring misses with before/after denominator metrics (`correctness vs human gold: NOT MEASURED`); (3) VaultStack PC pinned-venv & `DEFECTS.md` D12/D13 cleanup |
| TA-V1.5 "Measured" | Planned — not dispatched | — | Human-reviewed gold set from reviewer decisions; honestly defined metrics |
| TA-V1.6 "Alternatives" | Planned — needs an owner decision (D6) | — | ContextGem, LexNLP and OpenContracts run on the same frozen 12-contract corpus and scored against the gold set. Adopt only on measured improvement (owner directive R-B1) |

---

## B. Acceptance matrix — stakeholder requirement → implementation → gate → status

Labels per governing contract section D: **exact** = verified quote with source; **paraphrase**; **inference**; **unclear**.

| # | Requirement (label, source) | Implementation | Test / gate | Status |
|---|---|---|---|---|
| E1 | OCR "server problem, unable to connect" (exact, Vinay call 21 Dec seg 4–6) | One-command launch (V1.2) → reachable gated URL on VaultStack PC (V1.3) | G11, G19, G20 | **Met in V1.3** (`https://afe7-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app`) |
| E2 | "Close one thing" (exact, 21 Dec seg 77–79, 124–125) | V1.3 closes the single-contract journey end to end | all 21 gates | **Met in V1.3** (21/21 PASS) |
| E3 | OCR second to video (exact, 21 Dec seg 140–143) | Theme B non-disturbance protocol in contract W6 + §14 | G21 | **Met in V1.3** (Theme B URL & uptime untouched) |
| E4 | "Host it … so that I can see it" (exact, 21 Dec seg 148–158; **which repo is unclear**) → applied to Theme A as **inference, medium** | Access-key gated hosted mode on VaultStack PC | G17–G20 | **Met in V1.3** (owner sends link + key) |
| E5 | Production-level code, not "rubbish code" (exact, 21 Dec seg 105–106, 157–166) | D9 lint debt paid (ruff=0); git tagged `ta-v1.3`; typed modular code | G12, G13 | **Met in V1.3** |
| E6 | OCR "normal now … need to make it more clear … it need to match" (exact, 20 Dec) | Not addressed by engineering alone; needs reviewer workflow + gold set | V1.4/V1.5 | Open |
| E7 | Study the OpenContracts tool he shared, take its ideas, find the clause (exact, 20 Dec). **Tool identity confirmed 22 Dec 20:15 IST:** Vinay sent `https://github.com/Open-Source-Legal/OpenContracts` himself on WhatsApp, 17 Dec 2026 23:09 | Bounded idea review (`docs/OPENCONTRACTS_IDEA_REVIEW.md`, incl. ContextGem & LexNLP) | docs only | **Docs review done in V1.3** (code adoption deferred to V1.4+/V1.6) |
| E8 | Many contracts → one structured table, yes/no + reference (exact, 20 Dec) | V1.4 | — | Not started |
| E9 | Attributes + values + exact source location in a right-side viewer (paraphrase, Nilesh, owner contract) | V1.2 table + pdf.js viewer | G1, G4–G7 | Met in V1.2; preserved |
| E10 | Exactly the 14 approved attributes | `schema.py` `FIELDS` = `List of attributes.docx` | G2 | Met; frozen |
| E11 | "90 percent" is not a metric | No accuracy claim anywhere | G10 | Met; preserved |
| E12 | **"are you using them as well ?"** — about ContextGem ("every fact traced to its source paragraph or page") and LexNLP (exact, Vinay WhatsApp 18 Dec 2026 01:13) | Not in use. Honest status for the owner: the 21 Dec probe agents (`ZEE-A-CG`, `ZEE-A-LX`) both ended in error; no benchmark result exists | V1.6 | **Unanswered stakeholder question.** Owner answers; L1 supplies the evidence |
| E13 | "Please share the samples without pii" (exact, Vinay WhatsApp 18 Dec 2026 03:38) | Supports D-A2: real contracts never in the hosted store or the public URL | G18 | Reflected in V1.3 |
| E14 | Shared the LlamaIndex post "OCR is dead, long live agentic OCR" and asked how the project is going (exact URL, Vinay WhatsApp 6 Oct 2026 20:45). His intent is **inference** | Product direction input | — | Noted for roadmap |
| R-B1 | **Owner directive** (18–21 Dec protocol packs): benchmark the current extractor against ContextGem, LexNLP and OpenContracts on a common corpus; keep the current system as baseline; "adopt only if measured improvement is demonstrated" | V1.6, after a gold set exists (V1.5) so "improvement" is measurable | — | Not done. Blocked on D6 (installs) and on a gold set |
| E15 | **"And in contract one it seems good but we have to do more and more testing by putting contracts and checking are we getting exact attributes" / "As for some it is still not getting correct while for most it is giving correct ones" / "put contracts on gemini etc , anything and ask that to extract attributes and then upload same contract here and test each attributes value and try to debug where they went wrong"** (exact, Nilesh WhatsApp 23 Dec 2026 14:52–14:57 IST, export `WhatsApp Chat with Nilesh (1).zip` sha256 `70a8759a…`, lines 207–223) | Scoped into TA-V1.4: larger contract test set, privacy-guarded attribute-by-attribute reference comparison (cloud Gemini on non-confidential/approved/redacted docs only; local Ollama Qwen / manual on real client contracts), per-field mismatch log with page/quote/root cause, targeted fixes for recurring misses with denominator metrics (still `correctness vs human gold: NOT MEASURED`) | TA-V1.4 W3b/W4b + G26–G27 | **Active stakeholder requirement pressure — scoped in TA-V1.4 draft** |
| E16 | **"Can you share you code on github" → owner declined GitHub ("i havent set it up") → "Okay then share me the whole folder in zip format and not files" → "Contract"** (exact, Nilesh WhatsApp 23 Dec 2026 14:53–14:54 IST, lines 210–217) | Clean contract-only folder ZIP built & verified on disk: `/Users/srujansai/Desktop/ZEE_THEME_A_CONTRACT_TA-V1.3_2026-12-23.zip` (`2,478,196` B, 153 members, `sha256: 6fbc1123…73b1913`, 9 synthetic PDFs only, 0 real contracts, 0 keys) | ZIP integrity + key/real-contract scan | **Artifact ready on Desktop — owner sends to Nilesh** (agents never send) |
| E17 | **"See first of all don't focus on video rag much for now / So coming on contract part"** (exact, Nilesh WhatsApp 23 Dec 2026 14:50 IST, lines 201–202) | Recorded as Nilesh technical input. Per governing contract §D, latest direct **Vinay** source (R26, 21 Dec: Video first, Contract second) outranks Nilesh until Vinay confirms a change | Priority reconciliation | **Recorded — priority tension noted; await Vinay confirmation** |

### B.1 Verbatim source log — Nilesh WhatsApp feedback (2026-12-23 14:49–14:58 IST)

**Primary source:** `~/Downloads/WhatsApp Chat with Nilesh (1).zip` (`10,675` B, `sha256: 70a8759aafb91484028de7c0aa5bf5bb839fb260fa13861a26f6fff8bb88f39d`), `WhatsApp Chat with Nilesh.txt` lines 199–224 (also relayed by owner via L0-A at 15:04 IST). Access keys redacted; verbatim otherwise:

- `23/12/26, 2:49 pm - Nilesh: Seems fine`
- `23/12/26, 2:50 pm - no need: what else we need to do to make this excellent man`
- `23/12/26, 2:50 pm - Nilesh: See first of all don't focus on video rag much for now`
- `23/12/26, 2:50 pm - Nilesh: So coming on contract part`
- `23/12/26, 2:50 pm - Nilesh: Just to know which model are we using now`
- `23/12/26, 2:50 pm - no need: fine is not, what i expected man say what else to do`
- `23/12/26, 2:51 pm - Nilesh: ?`
- `23/12/26, 2:52 pm - no need: i am using qwen` *(Model-truth correction: deployed TA-V1.3 engine uses deterministic PyMuPDF + RapidOCR 3.10.1 / ONNX Runtime CPU with 0 external model calls; local Ollama `qwen2.5vl:7b` on VaultStack PC was only the earlier W5 scanned-page candidate route, NOT part of TA-V1.3. Owner should clarify truthfully when sharing the code ZIP.)*
- `23/12/26, 2:52 pm - Nilesh: And in contract one it seems good but we have to do more and more testing by putting contracts and checking are we getting exact attributes`
- `23/12/26, 2:53 pm - Nilesh: As for some it is still not getting correct while for most it is giving correct ones`
- `23/12/26, 2:53 pm - no need: ok i wil improve thsoee`
- `23/12/26, 2:53 pm - Nilesh: Can you share you code on github`
- `23/12/26, 2:54 pm - no need: i will send the files bro i cant send the github` / `i havent set it up`
- `23/12/26, 2:54 pm - Nilesh: Okay then share me the whole folder in zip format and not files`
- `23/12/26, 2:54 pm - no need: ok` / `do u need both or only contract`
- `23/12/26, 2:54 pm - Nilesh: Are you using claude for now` / `Contract`
- `23/12/26, 2:55 pm - no need: no` → `2:55 pm - Nilesh: So what agent` → `2:55 pm - no need: free models from nvdia NIM n also keys from freeLLMAPI`
- `23/12/26, 2:56 pm - Nilesh: I would recommend you to put contracts on gemini etc , anything and ask that to extract attributes and then upload same contract here and test each attributes value and try to debug where they went wrong`
- `23/12/26, 2:57 pm - no need: ha i am aslo usng gemini ,,`
- `23/12/26, 2:57 pm - Nilesh: Do this it will help you`
- `23/12/26, 2:58 pm - no need: okay`

### B.2 Honest gaps (recorded 24 Dec)

- **Correctness vs human gold: NOT MEASURED.** Zero human-reviewed gold labels exist for TA-V1.4. The local `qwen2.5vl:7b` reference backend hallucinated **82/238 reference-diff slots** (reference quote not present in the cited page text, `reference_hallucination` category) in `evidence/v1.4/attribute_mismatch_log.json` / `evidence/v1.4/reference_diff_summary.json`. No accuracy rate, precision, recall or F1 is claimed for this release.
- **Vinay 18 Dec WhatsApp question unanswered:** Vinay's `"are you using them as well ?"` (about ContextGem / LexNLP / OpenContracts, WhatsApp 18 Dec 2026 01:13) remains unanswered; L1-A will supply the true status and, once V1.6 runs, the measured comparison. No benchmark result exists against ContextGem, LexNLP or OpenContracts.
- **Model-truth discrepancy (Nilesh 23 Dec):** Nilesh was told `"i am using qwen"` (23 Dec 2:52 pm), but the deployed TA-V1.3 engine is deterministic **PyMuPDF (`1.27.2.3` Mac / `2.2` PC) + RapidOCR `3.10.1` / ONNX Runtime CPU — 0 external model calls**. Local Ollama `qwen2.5vl:7b` was only the earlier W5 scanned-page candidate route, NOT part of TA-V1.3. Owner should clarify truthfully when sharing the code ZIP.

---

## C. Decisions taken by L1-A (with reason and confidence)

| ID | Decision | Reason | Confidence |
|---|---|---|---|
| D-A1 | **First version = reachability + closure**, not batch | The stakeholder's recorded symptom is "unable to connect"; a loopback demo has not closed it. Small shippable versions also survive route deaths that killed earlier L0s mid-integration | High |
| D-A2 | Hosted mode is **access-key gated** with a **synthetic-only store**; the 12 real contracts are never served | D5: the V1.2 release carries third-party executed contracts. Public exposure of them is not authorised | High |
| D-A3 | Tunnel is **added to the running ngrok agent only**; no second agent, no `0.0.0.0`, Theme B before/after check every time | E3. A wrong guess about ngrok's multi-agent behaviour could evict Vinay's first-priority demo | High |
| D-A4 | **Engine behaviour frozen in V1.3.** Lint cleanup only, proven byte-identical on the full corpus; `ENGINE_VERSION` stays `1.1.0` | `config_hash` excludes source bytes, so identity is provable. Any output diff = revert | High |
| D-A5 | Version control scoped to the Theme A **product tree**; no real-contract bytes or extracted terms tracked; no remote | Contract E requires "version/commit"; ZEE is not a repo | High |
| D-A6 | Roadmap V1.3 → V1.4 (many contracts) → V1.5 (measured) | E8 is real but secondary to being reachable; a gold set needs a reviewer workflow first | Medium |
| D-A7 | Keeper holds `caffeinate -i` while hosting is on | A sleeping laptop reproduces "unable to connect". Reversible with `stop-hosted.sh`; no system setting is changed | Medium |
| D-A8 | OpenContracts: bounded documents-only review now; code adoption decided by L1 afterwards | Direct stakeholder ask, unanswered; identity of the tool he shared is unconfirmed | Medium |
| D-A9 | TA-V1.4 verified locally on branch `ta-v1.4` (HEAD `a46b86a`): manifest `23f231b6…` 150/150 OK, gates 26/27 PASS (G21 `NOT_TESTED`), pytest 127, vitest 95, ruff 0, tsc 0, npm build green, E2E grid 7/7 green; engine frozen `1.1.0`; `correctness vs human gold: NOT MEASURED`; **NOT deployed**, cutover not authorized; TA-V1.3 left completely untouched in production | L0-A defect closure complete (Tasks 1–3 done; Task 5 packet packaged by L1-A); **Task 4 unit tests NOT done at closure — L1-A added tests/test_upload_guards.py (MAX_PDF_BYTES/MAX_ZIP_BYTES/symlink/encrypted/nested-archive rejection, 5 tests, pytest exit 0) after L0-A closed** | High |

---

## D. Owner decisions — recorded, NOT executed

1. **Send the URL and key to Vinay and Nilesh.** **DONE BY OWNER (2026-12-23 14:16–14:31 IST)** — verified in `~/Downloads/WhatsApp Chat with Vinay Gahlot.zip` (sha256 `da834adb…`, sent 14:16–14:21 IST; Vinay reply pending) and `~/Downloads/WhatsApp Chat with Nilesh.zip` (sha256 `a25be6dd…`, sent 14:31 IST; Nilesh replied `"Okay"` at 14:31 IST). Agents never send externally and never log keys. *(Minor note: owner message mentioned "30-day cookie"; TA-V1.3 `access.py` uses a 12-hour in-memory session cookie `Max-Age=43200`, while TA-V1.4 `access.py` `SESSION_TTL_SECONDS = 30 * 24 * 60 * 60` (30 days absolute = 2592000 s).*
2. **Privacy of the access path.** The free tunnel terminates TLS at ngrok, so uploaded contracts are visible to ngrok. Synthetic-only tests were mandated; uploading real contracts through the public URL is an owner call. A tailnet-only path (this Mac is `100.125.67.18`) avoids the third party but needs Vinay's device on the tailnet.
3. **Permanent hosting** (VaultStack PC or a cloud host). **VaultStack PC Option 1 is now live** (`srujan@100.105.243.101`, `Linger=yes`, systemd + cron watchdog, laptop-independent); static domain / permanent TLS termination remains an owner decision.
4. **Seeding real contracts** into the hosted store for Vinay's convenience.
5. **LAN / tailnet binding.**
6. **Approve isolated installs for the alternatives benchmark** (R-B1, E12). ContextGem, LexNLP and OpenContracts need downloads into throwaway venvs. The owner's rule is "ask before downloading", so this does not start without a yes.
7. **Answer Vinay's 18 Dec question** "are you using them as well ?" — only the owner answers. L1 will supply the true status and, once V1.6 runs, the measured comparison.
8. **TA-V1.4 kickoff vs hold for Vinay feedback.** Draft contract is updated with Nilesh's 23 Dec feedback at `04_dispatch/central/L1A-L0-TA-V1.4-VERSION-CONTRACT-DRAFT-2026-12-23.md`. **L1-A recommendation:** keep TA-V1.3 completely untouched in production while Vinay & Nilesh test; authorize L0-A to start **TA-V1.4 locally on branch `ta-v1.4`** (combining E8 cross-contract grid + E15 attribute-level reference debugging) without touching VaultStack PC production until ready & Vinay's feedback lands.
9. **Send Nilesh the verified TA-V1.3 Contract ZIP + clarify engine model truth.** Owner sends `/Users/srujansai/Desktop/ZEE_THEME_A_CONTRACT_TA-V1.3_2026-12-23.zip` (`sha256: 6fbc1123…73b1913`, verified 0 keys / 0 real contracts). Owner should also note truthfully that the deployed TA-V1.3 build uses deterministic PyMuPDF + RapidOCR (CPU, zero LLM calls) while local Qwen2.5-VL was the earlier scanned-page experiment, so Nilesh isn't surprised when reading `product/contract_extractor/`.
10. **Hosted store hygiene after Nilesh's live test (PRIVACY NOTICE — NO AUTONOMOUS DELETION).** During his 14:35–14:57 IST live test, Nilesh uploaded **5 real executed client contracts** (`TA-FF26D6650A7F5825`, `TA-EFD9906ACCF450B9`, `TA-908D3D99BBDFE2B4`, `TA-C9D05D3D95449942`, `TA-630186D895768372`) into `/home/srujan/zee-theme-a/app/runs/` on VaultStack PC (all returned HTTP 200, 0 errors). Because ngrok terminates TLS at ngrok's edge and the hosted store was designed synthetic-only (D-A2/G18/D10), owner must decide whether to leave those 5 stakeholder-uploaded runs in place while Vinay/Nilesh test or authorize archiving/purging them from the public hosted store afterward. Agents will NOT delete them autonomously.
11. **Cloud Gemini privacy boundary for E15 debugging.** Confirm which non-confidential / synthetic / redacted documents may be run through cloud Gemini as reference, vs keeping all real client contracts strictly local (VaultStack PC Ollama `qwen2.5vl:7b` / manual review only).

## E. Open questions and ambiguities

- Which repo did Vinay mean by "you shared some repo also" (21 Dec seg 148–149)?
- Vinay, 20 Dec: "we are having both things now we have what it should match and how it should extract". Is there a stakeholder-held expected-values set? **Not found by L1-A so far; not proven absent.** If it exists it unlocks a real quality measure.
- Vinay's 18 Dec "share the samples without pii": which samples, and for whom (Harshil was to "reach out … regarding ocr and video finding", 17 Dec 18:06)? Context only; Harshil's role is unknown.
- No stakeholder deadline is on record for Theme A specifically.
- The 20 Dec transcript has an acoustic diarization file; L1-A read the plain transcript, speaker attribution is inferred.
- Resolved 22 Dec: the identity of "open contract or something" (see E7). `02_memory/knowledge/calls/CALLS_MAIN_FINDINGS_2026-12-22.md` §23 still lists it as open; that file is L2's and was not edited.

---

## F. Superseded or mislabelled artefacts (do not execute)

- `04_dispatch/outbox/L1A-L0-TA-V1.3-RELEASE-CONTRACT-2026-12-22.md` and the copies in `ZEE/_inbox_from_L1/2026-12-22_TA-V1.2/` and `..._TA-V1.3/` — these are **TA-V1.2 continuations** (their own header says so), despite the "V1.3" file name.
- `04_dispatch/central/L1_CONTINUOUS_LOOP_STANDING_ORDER_2026-12-22.md` and `L1_LANE_STATE_2026-12-22.md` — reporting rules superseded by the unified standing order. Their lane facts were useful and are carried here.
- Protocol set `00_governance/CURRENT_PROTOCOLS_2026-12-21/` — retired, archived by L2.
- Nothing was deleted. History is preserved.

---

## G. Verified personally by L1-A (command → output)

| When (IST) | Command | Output |
|---|---|---|
| 22 Dec 20:08 | `cd ZEE/outputs/l2_1423/theme_a_product && /usr/local/bin/python3 tools/gate_checks.py` | 11/11 PASS, `all_pass=True`. (Seen through a pipe to `tail`; re-read the exit code directly at review time) |
| 22 Dec ~20:05 | `git -C /Users/srujansai/Desktop/ZEE status` | `fatal: not a git repository` |
| 22 Dec 20:13 | `lsof -nP -iTCP -sTCP:LISTEN`, `ps` | No listener on 8766. ngrok pid 93418, ssh pid 57085, keeper pid 69831 |
| 22 Dec 20:13 | `curl 127.0.0.1:4040/api/tunnels` | one tunnel `command_line` → `https://5e34-2401-4900-88e1-8a8a-994e-4f1e-40c5-f34c.ngrok-free.app` → `127.0.0.1:18102` |
| 22 Dec 20:17 | `curl <Theme B URL>/` and `/api/health` | 200 (0.64 s) and 200 `status: ok`, build `bcb21a57…`, uptime 117 243 s — **Theme B baseline** |
| 22 Dec 20:17 | `shasum -a 256` of the V1.3 contract | `2b69cb67…d12` |
| 22 Dec ~20:10 | Python read of `runs/TA-*/result.json` | 12 runs; engine `1.1.0`; 14 fields; 5 states; e.g. Parimala `NEEDS_REVIEW 5, FOUND 5, NOT_FOUND_IN_DOCUMENT 3, NOT_PRESENT 1` |
| 22 Dec ~20:10 | Viewed `evidence/e2e_browser/02_click_territory_row.png` | Table with Yes / Needs-verification indicator, value, state; right-hand PDF with "TERRITORY" and "Singapore" highlighted |
| 22 Dec 20:15 | `grep` for tool URLs in `02_memory/sources/whatsapp/`, then `sed -n '1552,1572p'` of the Vinay export (sha256 `a533e40d…964ec`) | Line 1561: `17/12/26, 11:09 pm - Vinay Gahlot: https://github.com/Open-Source-Legal/OpenContracts`. 18 Dec 01:13: ContextGem and LexNLP described, then `are you using them as well ?`. 18 Dec 03:38: `Please share the samples without pii` |
| 22 Dec 20:21 | Appended contract §13; `shasum -a 256` | `3c0a94d7…29d`, 39 123 B |
| 23 Dec 00:05 | L1-A r4: checked `list_agents` (`wks_b6bb33db51071719`), `PROGRESS.md`, `evidence/worker_logs/`, `git status` | Prior L0-A `ce8cef3c…` status=`closed`; `PROGRESS.md` at step 2b; `evidence/v1.3/worker_logs/` absent (logs are at `evidence/worker_logs/{W1,W8}-V1.3.md`); `git` initialized with no commits; no `L0_COMPLETION_TA-V1.3.json`. Spawned L0-A r2 `09bc311b-b5b6-4953-b85b-b17efc30010f` (`antigravity/gemini-4-neon`, `full-access`, subscribed) |
| 23 Dec 10:12–10:35 | L1-A TA-V1.3 Option 1 dispatch + independent acceptance review: appended §14 Addendum (`343ce7d8…`); ran `tools/gate_checks.py` (exit 0), `ruff check product tests tools e2e` (exit 0), `git status/tag/log/fsck/remote`, `verify_release_tree.py release`, live public `curl` checks against `https://afe7-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app` + Theme B `https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app`, PC vs Mac 5-fixture field diff, and inspected hosted E2E screenshots (`01`, `04`, `05`, `09`) | **21/21 gates PASS (`all_pass=True`)**; `ruff=0`; git clean at `4f023be` (`ta-v1.3`), 0 remotes, `fsck` clean; release `148/148` verified; public `/api/health` 200, unauth `/api/runs` 401, auth login 200, 5 synthetic runs only, real run ID 404, synthetic 01 extract 14 fields; PC vs Mac 0/14 field diffs on all 5 seeds; Theme B `/healthz` 200 (uptime 35441.1 s), URL unchanged; screenshots clean with 0 key leaks. **VERDICT: ACCEPTED** |
| 23 Dec 14:33–14:36 | L1-A continuous-loop activation audit: public `curl` probes (Theme A + Theme B); `ssh -i ~/.ssh/vinay_ocr_rsa srujan@100.105.243.101` systemd, `Linger`, loopback health, `CURRENT_URL.txt`, `zee_theme_a_8766.log`, ngrok `4040` API, `/home/srujan/zee-theme-a/app/runs/`; inspected `raw.md` (`O-1152`), `raw_refined.md`, `raw_call_transcripts_refined.md` (R21/R23/R25/R26), and new Dec 23 14:33 IST Downloads WhatsApp zips | **TA-V1.3 HEALTHY**: public `/api/health` 200 (0.234 s), unauth `/api/runs` 401 (0.204 s), `/` 200 (0.271 s); loopback `/api/health` 200 (1.37 ms); `zee-theme-a.service` `active (running)` PID 2124329 (`NRestarts=0`, up since 10:29:26 IST); `zee-theme-a-ngrok.service` `active (running)` PID 2108076 (`NRestarts=0`, up since 10:20:23 IST); `Linger=yes`; cron watchdog polling every 60 s; **0 5xx errors, 0 tracebacks** across 694 log lines (`200: 553`); URL unchanged (`afe7-…`); runs dir = 5 synthetic seeds + 1 owner smoke test (`AirG.A.P — IITGN IDE Pitch (2).pdf`, 0 hallucinations); Theme B `/healthz` 200 (0.251 s, uptime 50026.4 s). Live sources: owner sent live URLs + guides to Vinay (14:16–14:21 IST) & Nilesh (14:31 IST; Nilesh replied `"Okay"`); no new `raw.md` inputs past `O-1152` |
| 23 Dec 15:30–15:34 | Scheduled wake + Nilesh feedback verification: public `curl` probes; VaultStack PC SSH systemd/log/runs check; verified `/Users/srujansai/Desktop/ZEE_THEME_A_CONTRACT_TA-V1.3_2026-12-23.zip` (`shasum -a 256`, `testzip`, member/PDF/key scan); read primary `~/Downloads/WhatsApp Chat with Nilesh (1).zip` (`sha256: 70a8759a…`, lines 175–224, redacted) | **TA-V1.3 HEALTHY UNDER LIVE STAKEHOLDER LOAD**: public `/api/health` 200 (0.252 s), unauth `/api/runs` 401 (0.158 s), `/` 200 (0.306 s); `zee-theme-a.service` PID 2124329 (`NRestarts=0`) & `zee-theme-a-ngrok.service` PID 2108076 (`NRestarts=0`); URL unchanged (`afe7-…`); **0 5xx errors, 0 tracebacks** across 797 log lines (`200: 653`); Theme B `/healthz` 200 (0.415 s, uptime `53,436.1 s`). **Live test observed:** Nilesh uploaded 5 real client contracts (`TA-FF26D6650A7F5825`, `TA-EFD9906ACCF450B9`, `TA-908D3D99BBDFE2B4`, `TA-C9D05D3D95449942`, `TA-630186D895768372`) — all 5 extracted HTTP 200 (aggregate 70 slots: `32 FOUND, 11 NEEDS_REVIEW, 2 AMBIGUOUS, 22 NOT_FOUND_IN_DOCUMENT, 3 NOT_PRESENT`); privacy notice raised in §D #10. **Nilesh ZIP verified:** `2,478,196` B, `sha256: 6fbc1123…73b1913`, `testzip=None`, 153 members, 9 synthetic PDFs only, 0 keys, 0 real contracts. `raw.md` still at `O-1152`; no new Vinay reply yet |

---

## H. What L1-A does next

1. **Continuous production monitoring active** (30-minute Paseo heartbeat `2608f62f` `L1-A-ThemeA-Continuous-Monitor`): verifies TA-V1.3 public URL, VaultStack PC services/logs/5xx/URL rotation, Theme B non-disturbance, and live sources silently.
2. **Keep TA-V1.3 live and completely untouched** on VaultStack PC while Vinay and Nilesh finish testing.
3. **TA-V1.4 ("Many contracts & attribute accuracy", E8 + E15): defect closure complete.** Verified locally on branch `ta-v1.4` (HEAD `a46b86a`, manifest `23f231b6…`, 150/150 OK, gates 26/27 PASS with G21 `NOT_TESTED`, pytest 127, vitest 95, ruff 0, tsc 0, npm build green, E2E grid 7/7 green, engine frozen `1.1.0`, `correctness vs human gold: NOT MEASURED`). **NOT deployed**, cutover not authorized; TA-V1.3 left completely untouched in production. Completion report: `04_dispatch/outbox/L0-A-TA-V1.4-DEFECT-CLOSURE-COMPLETE-2026-12-24.md`. Draft contract still at `04_dispatch/central/L1A-L0-TA-V1.4-VERSION-CONTRACT-DRAFT-2026-12-23.md`, pending owner go-ahead.
