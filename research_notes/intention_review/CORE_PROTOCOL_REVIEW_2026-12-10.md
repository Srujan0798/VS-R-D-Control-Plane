# Core Intentions Execution Protocol — independent review

**Review date:** 2026-12-10  
**Reviewer:** independent C, fresh context (SubQ Savant 1.4 via OpenCode), read-only  
**Subject:** `01_portfolio/CORE_INTENTIONS_EXECUTION_PROTOCOL_2026-12-10.md` — 172 lines, sha256 `8a2e03ff0da9b13302fd76a1da02f1d2a9f0c290cd911a409aae287fdc4677f4`  
**Mode:** read-only. No canonical-memory edit, no training, no external contact, no `git push`, no `rm`.

## VERDICT: VERIFIED

Every measured number, hash, count and hard boundary that could be reproduced matches the cited sources. No privacy, owner or admin gate is violated by the protocol's next actions. Six corrections (D1–D6) are required before the document should be used as the final operating contract, plus four low-severity observations (L1–L4). None changes a measured value, and none supports a claim of running, accuracy, RL, checkpoint, client, revenue, employment or release that the evidence does not carry.

The verdict is about the protocol's factual and boundary accuracy. It is not an approval of every sentence as final.

## 1. What was checked

| Check | Method | Result |
|---|---|---|
| Reviewed bytes | `shasum -a 256` + `wc -l` on the protocol | `8a2e03ff…67f4`, 172 lines |
| Six return hashes cited in §3 | Recomputed with `shasum -a 256` and compared with `CURRENT_LIVE_STATE.md` | All six match: RR-031 A `d880aecaf…`, B md `08d1635af…`, B json `a5921a88…`, D `72df82b4…`, MD-033 `2ddd765b…`, VV-037 `fd2e763f…` |
| Import line counts in §1 | `wc -l` | 2,217 / 9,469 / 33,870 exactly as stated; Kimi export 6,867 |
| "Fewer than 250 distinct typed owner inputs" | Counted the per-session headers in the human-inputs import | 29 + 20 + 12 + 1 = 62 typed messages (distinct count lower after dedup), so the "fewer than 250" statement is supported |
| mediaCell §3.4 | Read `STATUS.md`, `MEDIACELL_VERIFICATION.md`, `work/FINAL_QA.md`; ran `shasum -a 256 -c MANIFEST.sha256` | 6/6 OK; 196 rows = 165 active + 31 unique HOLD; 7 P1 / 99 P2 / 59 P3; seven P1 names exact |
| South core in I-05 | Read `South/harness/hack7/VERSION` | `0.1.2` |
| Meeting 14 citations | Read the event; matched transcript hash | `d7c872b5…` matches; C14-F04 (bank), C14-A03 (phases), C14-D02/D03 (evals, mental model), C14-D04 (cadence), C14-O01 (referral), C14-F06 (post-quantum/GPU) all say what the protocol attributes to them |
| RR-031 state | Read A/B/D returns; checked `04_dispatch/delivery_log.jsonl` | A is `SOURCE_MISSING (0/4)` bounded; B has exactly B01–B15; D holds the bank boundary; C was released against final B bytes at 2026-12-10T02:10 and has no return yet |
| RR-031 writer variants | Delivery log | A late-writer reconciliation at 02:59 preserved `A_sources.build2.*`; B race preserved; the protocol's "all writer variants disclosed" is a correct pending seal condition, not a completed claim |
| 7 Dec unrecorded time | Read the event and the account file | `2026-12-07_call_vinay_003.json` records the first ~16 minutes as unrecorded; the account is Srujan's recollection, not verbatim audio |
| Muni reference | Grepped the Kimi export | "muni" appears at lines 13, 22, 76, 82, 401 as a separate setup/project; the export does not establish that it is "personal" or a "future concept" |
| PF-L25 in I-03 | Grepped `VINAY_LEDGER.md` | Exists at line 131 |
| Medical and Vault Vision baselines | Read MD-033 and VV-037 returns | 9/9 corrected synthetic records; sequential preferred only for the tested tiers; disk 94% / 76 GB; NVML `595.99.02` vs `595.112`; `nvidia-smi` rc 18; no reboot since 2026-12-02 |

## 2. Required corrections

| ID | Protocol section | Defect | Evidence pointer | Minimal correction |
|---|---|---|---|---|
| **D1** | §1 source table, row "Calls and meeting evidence" | Calls the local call records "complete through Call 13", but the protocol itself records an unrecorded segment and the event confirms it | `02_memory/events/2026-12-07_call_vinay_003.json` line 188: "First ~16 minutes of the call were not recorded"; `02_memory/sources/transcripts/provided/2026-12-07_1225_unrecorded_16min_srujan_account.txt` line 4 | Write "call records through Call 13, except the first ~16 minutes of the 7 Dec call, which are unrecorded and exist only as Srujan's account" |
| **D2** | §3.1 "Drive now" item 2; §4 row "Four online RAG-RL phases" | Treats the four phases as the complete set. The source says phase 2 is a fraction still to be merged and a fifth phase remained | `05_returns/rag_rl/RR-2026-12-09-031_A_sources.md` line 13 ("one-tenth or one-fifteenth part … 15 parts", "a phase 5 remains"); `RR-2026-12-09-031_B_method_eval.md` §5; `RR-2026-12-09-031_D_bank_product.md` §5 | Add "(four completed phases; merging incomplete and a fifth phase remained per the transcript)" wherever the four are named |
| **D3** | §3.3 "Drive now" item 3 | Names "human-gold transcription/order reference" as the next evidence investment while VV-036 has stopped the order track for lack of qualifying documents | `CURRENT_LIVE_STATE.md` line 55: VV-036 `COMPLETE / ORDER TRACK STOPPED`, 4/17 vs 20 required, 74.9% reference-unstable; `VV-2026-12-09-037_return.md` §9: "the order track is stopped (VV-036)" | Keep human-gold work to content/labelling transcription; state that any order-reference human gold requires a new owner decision and ≥20 qualifying documents before the stop is lifted |
| **D4** | §3.3 "Drive now" item 1 | Assigns the fresh preflight authorization to the `vaultstackai` admin. The admin owns the reboot; the preflight is separately authorized and the pilot is an owner act | `VV-2026-12-09-037_return.md` §6 (lines 72–74): reboot "by whoever administers it"; preflight "as a separately authorized step"; "the pilot (`CV.PILOT`) remains an owner authorization" | Write "the admin performs one host reboot or alternative driver alignment; Srujan (or L1 under his delegation) authorizes one fresh same-shape read-only preflight; the owner then decides CV.PILOT" |
| **D5** | §5 step 5 | Defines the four roles as "A evidence/files, B method/eval, C independent reality check, D product/commercial", which conflicts with the cited governing swarm protocol | `01_portfolio/CONTINUOUS_AGENT_SWARM_PROTOCOL.md` §1 table: B is "Vinay intent & owner output"; D is "Method/product execution" | Either align the labels to the swarm protocol, or state explicitly that the A/B/C/D letters in this protocol are packet-local and do not redefine the swarm roles |
| **D6** | §2 core-intention table (missing row) | Omits a repeated, material owner intention: two reporting levels and formats. Srujan gets the decision-oriented technical report; Vinay gets a plain CEO report in Word/Excel, never raw markdown, and Srujan alone reviews and sends | `00_governance/STANDING_ORDERS.md` Q60–Q61 (lines 226–227) and V86 (line 267); `CURRENT_LIVE_STATE.md` §"Required owner voice and delivery discipline" (lines 82–87) | Add one row (e.g. I-15) with verified completion (the methodology DOCX, the automation walkthrough, the owner evals brief) and the rule "plain CEO format for Vinay; technical decision report for Srujan; no agent sends" |

## 3. Low-severity observations

| ID | Section | Observation | Minimal correction |
|---|---|---|---|
| **L1** | §4 row "Three-day / weekly sync" | Conflates the earlier weekly 30-minute open item with the 9 Dec three-day proposal | State which cadence is current (the 9 Dec proposal) and that neither has an invite |
| **L2** | §4 row "Muni" | "Personal future concept" is an interpretation; the export shows a separate "muni" project but not its nature | Say "owner's separate muni project (purpose not established); not a Vault Stack project; no Vault Stack data routed into it" |
| **L3** | §5 execution loop | Omits the standing machine-wide heavy-job rule (one heavy job, `~/.vs-rdcp/heavy.lock`, ≥25% free memory, ≤4 threads) | Add it to the environment/forbidden-boundaries line of step 3 or 5; it is an existing rule, not new work |
| **L4** | Header "Status: ACTIVE" | No owner-adoption record for this specific document was found in the sources reviewed | Record the basis for ACTIVE (owner acceptance or L1 delegation), or mark it pending acceptance |

## 4. Core-intentions audit

| Intention | Status | Note |
|---|---|---|
| I-01 L1 orchestrates, L0 leads, L-1 workers execute | Supported | Matches AGENTS.md and the human inputs' repeated "Claude plans, workers labour" |
| I-02 Ingest every useful source and preserve originals | Supported | Matches B4/B11 and the source-preservation record |
| I-03 Turn every Vinay ask into routed work | Supported | PF-L25 exists; the ledger/boundary is real |
| I-04 Continuous execution with recovery, no silent stalls | Supported | 75–85% rule and the 7 Dec idle recovery are recorded |
| I-05 Durable self-evolving Hack7, South first | Supported | South VERSION 0.1.2; RAG-RL/Medical on 0.1.0 with adapters per STANDING ORDERS 64 |
| I-06 Evidence before claims | Supported | Certifier 165/165 clean, 330/330 mutations caught; E1–E6 active |
| I-07 Build commercial products, not infrastructure | Supported | RR-027 sealed; MD-032/033; VV local evidence; mediaCell 196 |
| I-08 Srujan must understand baseline, change, flow, job, output, failure | Supported | Meeting 14 C14-D03; methodology DOCX exists |
| I-09 Vinay business, Srujan technical; no inferred HR contract | Supported | Calls 13–14 evidence; no title/equity/comp claim |
| I-10 Privacy, confidentiality, credentials, permissions absolute | Supported | G-PHI closed; no agent-to-Vinay messages; no git push/rm |
| I-11 Efficient model use, no permanent free-tier assumption | Supported | Live probes, separate endpoints, owner lock-lists untouched |
| I-12 One canonical control plane, no hoarding | Supported | Downloads consolidation and quarantine record |
| I-13 mediaCell bounded public-source side exploration | Supported | Canonical counts and manifest independently checked |
| I-14 Evals and RL fundamentals govern the next method level | Supported | CP-001 limits retained; harness ≠ RL environment |

**Missing material intention:** the two-level reporting/format intention (D6). The L1 decision delegation in STANDING ORDERS K26 is partly captured by I-04's "no repeated permission requests"; it is not a separate row, and that is acceptable if the reporting row is added.

## 5. Legacy-concerns audit

All 18 rows of §4 were checked against the record. None is false.

- **Supported exactly:** intern repo/56-question key; Vinay's two extra issuer folders; owner-selected PDF upload; eleven documents/five restricted Drive items; 7 Dec unrecorded time; VV-L27; VV-L09/L13; Qwen identity; offer letter/formal terms; external referral; research paper/professor contact; post-quantum; provider catalogue; Downloads/duplicates; final v2.0 archive.
- **Supported in substance, needs the qualifier:** "Four online RAG-RL phases" (D2).
- **Supported but ambiguous:** "Three-day / weekly sync" (L1); "Muni" (L2).

No legacy row was found to overstate what we possess. The bounded missing-source statements are correctly bounded: RR-031 A says `SOURCE_MISSING within declared search coverage`, and §3.1/§4 preserve "no substitution, no ranking" rather than claiming the phases do not exist.

## 6. Overbroad missing-source statement

Only D1 was found. The RR-031 A statement is not overbroad: it names its declared coverage and its unswept bounds (CP `.playwright-mcp` captures, `.agentsroom` deep logs, remote cloud spaces), and the protocol repeats "within declared search coverage". The "eleven documents / five Drive items" row is also correctly bounded to "not read and not claimed as read".

## 7. Privacy / owner / admin gate audit

- **Privacy:** the protocol's next actions send no patient content to any hosted provider. Medical actions are owner listening, local human review and consent. G-PHI remains closed. No violation.
- **Owner:** bank workflow, fixed document set, named reviewer, MD-031 adoption, CV.PILOT and external send all remain owner decisions. Correct.
- **Admin:** the only issue is D4's wording that the admin authorizes the preflight. The reboot is an admin act; the preflight and pilot are owner-authorized. No action beyond the wording is authorized.
- **External contact:** §5 step 10 and the lane drives keep agents from messaging Vinay, the bank or the professor. Correct.
- **Destructive actions:** no git push/rm is instructed; the protocol preserves raw evidence and reversibly quarantines. Correct.

## 8. Confidence and limits

**High confidence:** all hashes, counts, line numbers, manifest checks, South VERSION, mediaCell counts and the Medical/Vault Vision measured boundaries. These were reproduced from the files.

**Medium confidence:** the qualitative judgements D3, D5, D6, L1 and L2. They rest on exact text in the cited sources but require interpretation of how the protocol intends the sentence.

**Not independently verified here:** whether the RR-031 C process is still live at this minute (no C return exists; the delivery log supports its release and the current-state record says it is active); the full content of the Kimi export beyond the Muni grep; the 7 Dec call audio; and the internal state of South's 0.1.2 gate beyond the VERSION file. Claims about those rest on the current-state and governing records, not on this review's own measurement.

**Scope note:** I read the full protocol and the full listed sources. I did not re-read the 9,469-line or 33,870-line import corpora; I verified their presence and counts and used the human-inputs import for owner intentions.
