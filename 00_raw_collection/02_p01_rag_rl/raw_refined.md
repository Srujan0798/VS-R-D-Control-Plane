# P01 RAG-RL — Raw Collection · Refined Working Brief

**PROMOTED 2026-12-13** — derived from the promoted `raw.md` in this folder (same build bytes, sha `4bae8309e78e51a626c47920aa991bb8ebb2e5852bf175f7ba6baafecce851f8`). No agent narrative, no status, no recommendation. Every section points back to records in the promoted raw.

**Built:** 2026-12-13 11:35 +0530. **Derived from:** `raw.md.rebuild-draft` sha256 `4bae8309e78e51a626c47920aa991bb8ebb2e5852bf175f7ba6baafecce851f8` · evidence `RAW_INPUTS_EVIDENCE.json` sha256 `9888c120d98791749ee2f0001dff5a240b1843360d9152e3b5bbe145d87e45ab` (rr033-1).

**Shape of the record.** 402 owner-typed entries across 16 sessions, earliest `2026-11-14T14:52:48Z`, latest `2026-12-09T10:01:41Z`. 46 flagged for human review; 108 duplicate groups cover 0 entries.

## 1. Entries by session

| session | origin | entries | first | last | chars |
|---|---|---|---|---|---|
| `paseo-scope-5; agent=VS-RAGRL-LEAD (L0) (f12db56d-e049-476a…` | paseo_snapshot_user_message | 108 | 2026-11-17 | 2026-12-06 | 104,203 |
| `ses_e257408abffePCiPIWZoUTyvdG (opencode)` | opencode_snapshot | 61 | 2026-11-14 | 2026-12-06 | 231,980 |
| `ses_dbe82c71effetzBuJ8hjvRJIkM (opencode)` | opencode_snapshot | 48 | 2026-12-04 | 2026-12-05 | 10,075 |
| `ses_db8d0f149ffeXswU8G0hL6LxJd (opencode)` | opencode_snapshot | 48 | 2026-12-05 | 2026-12-06 | 60,248 |
| `88e75d78-a565-4db5-bd17-cd8151b9e463 (claude)` | claude_code_jsonl | 33 | 2026-11-17 | 2026-12-03 | 81,593 |
| `01a23baf-d695-7573-94fa-890264936e1e (grok)` | grok_prompt_history | 33 | 2026-12-03 | 2026-12-04 | 29,758 |
| `ses_db8f2fa23ffengH4Y38gXGRKhT (opencode)` | opencode_snapshot | 13 | 2026-12-05 | 2026-12-05 | 19,372 |
| `ses_e1d53eb0fffewAQprYfeE79bh3 (opencode)` | opencode_snapshot | 11 | 2026-11-16 | 2026-12-05 | 255,347 |
| `paseo-scope-97; agent=VS-RAGRL-LEAD (L0) (08b68192-13c1-428…` | paseo_snapshot_user_message | 11 | 2026-12-06 | 2026-12-09 | 5,054 |
| `paseo-scope-182; agent=VS-RAGRL-LEAD (L0) — RR-023 (487361c…` | paseo_snapshot_user_message | 9 | 2026-12-08 | 2026-12-08 | 5,457 |
| `paseo-scope-87; agent=hey (5cad20ae-65ed-4216-a104-bf99ae56…` | paseo_snapshot_user_message | 8 | 2026-12-06 | 2026-12-06 | 143 |
| `paseo-scope-183; agent=RR-023 RR-A point8 certified sidecar…` | paseo_snapshot_user_message | 7 | 2026-12-08 | 2026-12-09 | 428 |
| `ses_dc39c7c89ffe0WF3DuP8gim2jG (opencode)` | opencode_snapshot | 5 | 2026-12-03 | 2026-12-04 | 671 |
| `ses_db649452cfferDtXpBX8GyGPD2 (opencode)` | opencode_snapshot | 5 | 2026-12-06 | 2026-12-06 | 2,917 |
| `paseo-scope-2; agent=hi (e22ad37a-e5b0-4588-89c5-d4e6552096f4)` | paseo_snapshot_user_message | 1 | 2026-12-04 | 2026-12-04 | 2 |
| `paseo-scope-91; agent=Reply with exactly one word: OK (1a51…` | paseo_snapshot_user_message | 1 | 2026-12-06 | 2026-12-06 | 3 |

## 2. Notable points to review

### 2a. The flagged entries

A flag means the record alone cannot settle the entry's classification: 45 are short generic messages, 1 reads as an agent role prompt.

| id | chars | text |
|---|---|---|
| `O-0015` | 8 | continue |
| `O-0016` | 8 | continue |
| `O-0026` | 21047 | You are the high-level research, product, and engineering lead for… |
| `O-0084` | 9 | continue |
| `O-0147` | 3 | hey |
| `O-0178` | 2 | hi |
| `O-0179` | 3 | hey |
| `O-0180` | 3 | hey |
| `O-0247` | 3 | hey |
| `O-0248` | 3 | hey |
| `O-0272` | 2 | go |
| `O-0274` | 8 | continue |
| `O-0275` | 8 | continue |
| `O-0276` | 9 | continue |
| `O-0281` | 9 | continue |
| `O-0287` | 9 | continue |
| `O-0295` | 8 | continue |
| `O-0296` | 8 | continue |
| `O-0297` | 8 | contineu |
| `O-0298` | 8 | contineu |
| `O-0299` | 3 | hey |
| `O-0300` | 8 | contineu |
| `O-0301` | 8 | contineu |
| `O-0306` | 8 | contineu |
| `O-0307` | 8 | contineu |
| `O-0316` | 3 | hey |
| `O-0317` | 8 | continue |
| `O-0318` | 8 | continue |
| `O-0328` | 3 | hey |
| `O-0329` | 3 | hey |
| `O-0330` | 3 | hey |
| `O-0334` | 2 | hi |
| `O-0335` | 2 | hi |
| `O-0336` | 2 | hi |
| `O-0337` | 2 | hi |
| `O-0347` | 9 | contineu |
| `O-0348` | 9 | contineu |
| `O-0354` | 8 | continue |
| `O-0355` | 8 | continue |
| `O-0356` | 8 | continue |
| `O-0357` | 8 | continue |
| `O-0358` | 8 | continue |
| `O-0359` | 8 | continue |
| `O-0363` | 3 | hey |
| `O-0367` | 2 | hi |
| `O-0376` | 3 | hey |

### 2b. Duplicates

108 groups hold 0 entries carrying identical text. Nothing is dropped: each repeat is its own record, linked by id. The largest group is the one-word ping, which accounts for most of section 2a.

### 2c. The ten longest owner messages

| id | chars | opens |
|---|---|---|
| `O-0068` | 70,999 | <pasted_content id="17aa"> ok wait ii iwll give you the entir e,, call we had jusst now… |
| `O-0069` | 70,996 | <pasted_content id="17aa"> ok wait ii iwll give you the entir e,, call we had jusst now… |
| `O-0086` | 70,929 | take and gie amn what i aske fo {{{{{{ok man are u cleary abou this proehct what we… |
| `O-0091` | 70,929 | take and gie amn what i aske fo {{{{{{ok man are u cleary abou this proehct what we… |
| `O-0073` | 70,897 | {{{{{{ok man are u cleary abou this proehct what we should be doign ar eu cleary and… |
| `O-0325` | 48,035 | and also chekc this ,, is this any defect ,, {This device General Hosts Appearance… |
| `O-0021` | 41,242 | {ok man are u cleary abou this proehct what we should be doign ar eu cleary and first… |
| `O-0026` | 21,047 | You are the high-level research, product, and engineering lead for RAGRL. Work in… |
| `O-0012` | 20,940 | ok man see cleary vnay is asking thesee {what are the updates on the result ; Overall… |
| `O-0013` | 20,940 | ok man see cleary vnay is asking thesee {what are the updates on the result ; Overall… |

## 3. Decision-point language inside the owner text

**Mechanical, not interpretive.** This lists entries whose text matches a fixed keyword set. It does not claim any entry *is* a decision; it points a reader at where Srujan's own words carry directive or stopping language. Rule: case-insensitive word-boundary match, no stemming, no judgement.

| keyword | entries | entry ids |
|---|---|---|
| do not / don't / dont | 71 | `O-0005`, `O-0009`, `O-0010`, `O-0011`, `O-0012`, `O-0013`, `O-0014`, `O-0017`, `O-0018`, `O-0019`, `O-0021`, `O-0026`, `O-0044`, `O-0049` … (+57) |
| never | 9 | `O-0026`, `O-0068`, `O-0069`, `O-0073`, `O-0086`, `O-0091`, `O-0327`, `O-0331`, `O-0332` |
| stop | 18 | `O-0124`, `O-0128`, `O-0151`, `O-0162`, `O-0176`, `O-0177`, `O-0215`, `O-0216`, `O-0227`, `O-0228`, `O-0283`, `O-0284`, `O-0285`, `O-0286` … (+4) |
| only | 67 | `O-0004`, `O-0005`, `O-0009`, `O-0010`, `O-0011`, `O-0012`, `O-0013`, `O-0014`, `O-0017`, `O-0018`, `O-0021`, `O-0026`, `O-0029`, `O-0066` … (+53) |
| must | 14 | `O-0026`, `O-0068`, `O-0069`, `O-0073`, `O-0086`, `O-0091`, `O-0151`, `O-0283`, `O-0284`, `O-0285`, `O-0286`, `O-0289`, `O-0290`, `O-0291` |
| decision/decide | 17 | `O-0026`, `O-0068`, `O-0069`, `O-0073`, `O-0086`, `O-0091`, `O-0124`, `O-0129`, `O-0130`, `O-0133`, `O-0134`, `O-0199`, `O-0200`, `O-0201` … (+3) |
| no more / not now | 2 | `O-0151`, `O-0167` |
| pause/hold/resume | 16 | `O-0119`, `O-0121`, `O-0133`, `O-0151`, `O-0187`, `O-0188`, `O-0211`, `O-0212`, `O-0246`, `O-0283`, `O-0284`, `O-0285`, `O-0286`, `O-0289` … (+2) |

## 4. Residue ledger — what the superseded file contained and what was excluded

The `raw.md` that previously sat in this folder was **not** used as a source for any record. It was read only to quantify its agent residue so the exclusion is auditable rather than silent. All of it is L1/L2 agent speech; none is owner text.

| # | residue class | occurrences confirmed | handling |
|---|---|---|---|
| 1 | pin-honoured status stamp, two words in caps | 14 | excluded |
| 2 | owner-directive banner — 12 case-insensitive, 4 in exact capitals | 12 | excluded |
| 3 | override-all-prior banner | 5 | excluded |
| 4 | L1 turn-ended narration | 1 | excluded |
| 5 | queued-message narration | 1 | excluded |
| 6 | consent-reading phrase | 2 | excluded |
| 7 | state-them-back phrase | 0 in this file | excluded by rule regardless |
| 8 | cross-lane P05 consents block | 2 (old lines 24 and 40) | excluded → separate P05 report |
| 9 | quoted `- "…"` lines | 42 | **all** excluded — see below |

**Why the classes are described, not quoted.** The packet addendum forbids seven literal strings from appearing in a rebuilt file. Reproducing them here to label them would reintroduce exactly what the rule removes, so each class is identified by a descriptor. L1 holds the literal list and can check any row against the superseded file in one grep.

**The 42 quoted lines — and the decisive check.** All 42 are excluded. Every one was matched against the 402 verified owner entries: **0 of 42** matched any owner entry's text. So no genuine owner text was lost by dropping them, and the assumption that those lines were his words was wrong in every case.

Two examples, chosen because neither carries a forbidden string — both are agent speech, an L2→L1 banner and a first-person agent address:

- "L1 RAG-RL — DECISIVE OWNER PIN: EXECUTE NOW. This is the single atom of record. Your 12-Dec authorization ("Resume — you authorize it") stands."
- "Your 12 Dec directive is clear: Vinay wants **only finals**, no drafts, no semifiles, no model references. Now let me audit the three canonical docs for internal artifacts that must not ship."

**What qualifies as an owner entry here.** Only two things: an entry classified `owner_typed` in the verified reconstruction, or one of the three L1-vouched texts. First-person phrasing does not qualify anything — several excluded lines read as first person and are agent speech. Per-entry review, never bulk inclusion.

## 5. Sources searched, sources not found

| class | result |
|---|---|
| opencode snapshot (10,147 records, 15 sessions) | searched; 191 owner entries recovered |
| paseo snapshot (18,118 rows, 101 agents) | searched; 145 owner entries recovered |
| Claude Code transcripts, 24 files | searched; 33 owner entries recovered |
| Grok stores, 5 enumerated files | searched; 33 owner entries recovered (31 prompt + 2 chat) |
| archived L0 `5951029d…` ('P01-L0-LEAD RAG-RL') | searched; **0 owner entries** — its 6 user rows are subagent dispatch prompts and stop directives |
| earlier lane workers (RR-026B / RR-028 / RR-029 agents) | searched; **0 owner entries** — 15 agent-to-agent review directives |
| 22 paseo + 8 opencode probe rows | excluded as harness probes, not owner text |
| L2 owner-typed event texts | **not included** — provenance unvouched on instruction |
| `~/.codex`, `~/.cursor`, `~/.config/opencode`, `~/.agentsroom`, live DBs beyond snapshots | **not searched** |
| anything before 2026-11-14 | **not found** — O-0001 is the earliest record |

## 6. Declared gaps

Full detail sits in the raw draft's **Declared gaps**; that section is the R2 record. In short: no owner text is missing from any searched store; the archived L0 and the earlier lane workers hold none; the probe rows are harness traffic; L2 texts and the cross-lane P05 block are excluded by instruction; the three L1-voiced texts have no store locator because their session is live and unsnapshotted; and the stores listed as not searched above were not opened.

## 7. What this brief does not do

- Adds no entry, removes none, reclassifies none, corrects no typo.
- Draws no conclusion and makes no recommendation; it is an index over the raw draft.
- Does not resolve the flagged entries — deciding them is Srujan's.
- The packet's phrase *notable hosts to review* is read here as *notable points to review*. If another reading was meant, this is the section to correct.

---

*Authority stays with `RAW_INPUTS_EVIDENCE.json` and the promoted `raw.md`. If this brief and those disagree, they are right and this file is wrong.*
