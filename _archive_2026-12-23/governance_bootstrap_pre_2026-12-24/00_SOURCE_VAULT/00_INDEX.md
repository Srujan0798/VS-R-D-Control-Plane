# CONTROL PLANE SOURCE VAULT — CANONICAL INDEX

**Established:** 2026-12-23 · **Authority:** `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` §4

This is the **single model-agnostic source of truth** for the whole Vault Stack portfolio.
Every agent (L2, L1, L0, workers — any model, any provider) reads and writes **here**.
Local agent memory (Antigravity / Claude / Nemotron / OpenCode caches) is a **cache only**,
never a competing canonical memory.

Rule: **if a fact is not in this vault with a source link, it is not canon.**

---

## 0. Consolidation status — 23 Dec 2026 22:15 IST (owner clean-restart order)

Full record: `06_reports/2026-12-23_2215_CP_CONSOLIDATION_AND_CLEAN_RESTART.md`

- **Governance is now exactly one set:** `00_governance/` contains only `CURRENT_PROTOCOLS_2026-12-23/`.
  All superseded packs and the 3 Dec `STANDING_ORDERS.md` (which described a three-project structure that no
  longer exists) were retired to `_archive_2026-12-23/protocols_retired_2026-12-23/`. Nothing in the governing
  pack references them.
- **Duplicates removed on proof only:** 116 duplicate groups / 189 MB were found by hash scan; 27 files
  (93.8 MB) were deleted because a byte-identical canonical twin exists outside quarantine. **12 orphan files
  (12.2 MB) were deliberately kept** — including MED-RX-05 review material in
  `02_memory/sources/downloads_migration_quarantine/`, which has no twin anywhere and must be promoted by
  L1-MED to a canonical project path.
- **Legacy retired (moved aside, never `rm`):** `VINAY_EMAIL_PACKAGE/`, `SEND_TO_VINAY/`, two root zips,
  `_staging_2026-12-07/`, `_autonomy/`, `03_call_ingestion/`, and the `_superseded_2026-12-13` source variant.
- **Canon unchanged and byte-verified:** `02_RAW_CALL_TRANSCRIPTS.md` `4d1ef16c…`, `03_RAW_REFINED_CALL_TRANSCRIPTS.md`
  `bf6c604e…`, `raw.md` `b18a59d1…`, `raw_refined.md` `a472d8c1…`. OI-1 stays closed — the pack copy differs by
  one line (442, 44 bytes) and the control-plane copy is canonical.
- **Kept deliberately:** `_originals_received_2026-12-03/` (canonical audio for 11 calls, referenced by the
  governing pack) and `00_raw_collection/` per-project owner-input archives (distinct scopes, not copies).
- **Not L2's to touch:** contract-OCR PDF duplication between `zee_contract_ocr/` and `project_reference/` is
  Theme A project source — L1-A / L0-A own it.
- Control plane 841 MB → 745 MB.

---

## 1. Canonical files (read these, not variants)

| Purpose | Canonical path | State |
|---|---|---|
| Governing protocols (14 files) | `00_governance/CURRENT_PROTOCOLS_2026-12-23/` | ACTIVE |
| Raw call transcripts (26 records) | `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` (root `raw_call_transcripts.md` is now a pointer stub) | CANONICAL |
| Raw-refined call transcripts (26 records) | `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md` (root `raw_call_transcripts_refined.md` is now a pointer stub) | CANONICAL — **see open item OI-1** |
| **Date-organized call vault (hybrid MD per call)** | `00_SOURCE_VAULT/calls/00_CALLS_INDEX.md` → `calls/<NN>_<YYYY-MM-DD>_<HHMM>_<counterparty>/CALL_HYBRID.md` + `ATTACHMENTS.md` | CANONICAL READING ENTRY (built 20:55 IST; manifest `calls/CALL_VAULT_MANIFEST.json`) |
| **Chat vault (hybrid MD per thread, dated through last message)** | `00_SOURCE_VAULT/chats/CHATS_INDEX.md` → `chats/<last-date>_<thread>/CHAT_HYBRID.md` + `ATTACHMENTS.md` | CANONICAL READING ENTRY (built 21:00 IST; manifest `chats/CHAT_VAULT_MANIFEST.json`) |
| **Attachments index** | `00_SOURCE_VAULT/attachments/00_ATTACHMENTS_INDEX.md` | CANONICAL POINTER SHEET (built 21:00 IST) |
| Owner input archive (verbatim concerns) | `raw.md` | CANONICAL |
| Owner concern refinement index | `raw_refined.md` | CANONICAL |
| **Owner directives (verbatim, dated)** | `02_memory/sources/owner_directives/` — newest `2026-12-24_0114_OWNER_FULL_RESTART_CONCERN_VERBATIM.md` | CANONICAL — owner voice, never paraphrased |
| Project registry | `01_portfolio/project_registry.yaml` (vault copy: `00_SOURCE_VAULT/05_PROJECT_REGISTRY.yaml`) | CANONICAL |
| Call transcript index | `02_memory/sources/transcripts/_canonical/CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` | CANONICAL |
| Original recordings (audio) | `02_memory/sources/recordings/<date>/` | IMMUTABLE ORIGINALS |
| WhatsApp / chat exports | `02_memory/sources/whatsapp/<date>/` | IMMUTABLE ORIGINALS |
| L2 active order | `01_portfolio/L2_ACTIVE_ORDER.md` | ACTIVE |

## 2. The 26 canonical call records

Date-ordered, one record per source recording/meeting. Full text in `02_RAW_CALL_TRANSCRIPTS.md` and `03_RAW_REFINED_CALL_TRANSCRIPTS.md`; **per-date hybrid call MDs (facts + verbatim raw + refined record + attachments pointers)** in `00_SOURCE_VAULT/calls/<NN>_<YYYY-MM-DD>_<HHMM>_<counterparty>/CALL_HYBRID.md`.

Records 01–19, 21–23, 25–26 = Vinay Gahlot · Records 20, 24 = Nilesh.
Coverage runs **2026-11-04 21:07 IST → 2026-12-21 16:29 IST**.

Record 26 (2026-12-21 16:29, Vinay) is the newest call in canon. **No 22 or 23 Dec call exists in canon.**

## 3. Project map (verified 2026-12-23)

| Project | Root | Workspace | State |
|---|---|---|---|
| ZEE Theme A — Contract OCR | `/Users/srujansai/Desktop/ZEE` | `wks_b6bb33db51071719` | ACTIVE → complete to sellable |
| ZEE Theme B — Video RAG | `/Users/srujansai/Desktop/ZEE` | `wks_b6bb33db51071719` | ACTIVE → complete to sellable |
| Medical Dataset (+ MED-RX-05, 5 prescriptions) | `/Users/srujansai/Desktop/Med Dataset` | `wks_72b93b7cd9670028` | ACTIVE → close cleanly |
| MediaCell (P04) | `/Users/srujansai/Desktop/mediaCell` | `wks_d90968e3bafc9f67` | ACTIVE → close cleanly |
| Media Second Brain (P05) | `/Users/srujansai/Desktop/Media Second Brain` | `wks_5409725ac8987ef6` | ACTIVE → evolve |
| South / Vault Vision / Vajrastra | `/Users/srujansai/Desktop/South` | `wks_180bacfc49ead9a3` | **HOLD** — preserve, no swarm |
| RAG-RL | `/Users/srujansai/Desktop/RAGRL` | `wks_fc22703d75b68f93` | **HOLD** — preserve, no swarm |

MediaCell (P04) and Media Second Brain (P05) are **different projects**. Do not merge.
ZEE is the parent contract of Theme A and Theme B; the themes stay separate products.

## 4. Open items requiring L1 verification

- **OI-1 — RESOLVED 2026-12-23 20:15 IST (L2 evidence diff).** Verified by byte diff: the two files differ on **exactly one line** (line 442, 44 bytes of source-pointer text). All 26 records and all transcript bodies are identical.
  - Control-plane copy `raw_call_transcripts_refined.md` (139,181 bytes, SHA-256 `bf6c604e0c6b501be0cbdb2e96f0d24d42351e255a3ca580399913ddb21e8d64`, same as vault copy) points Record 14 to `02_memory/sources/transcripts/provided/2026-12-09/sync_setup_evals_bank_transcript.md` — **this file exists on disk** (58,627 bytes).
  - Owner pack copy `SOURCE_RAW_REFINED_CALL_TRANSCRIPTS_26_RECORDS.md` (139,137 bytes, SHA-256 `375388b752db4a95e2544dbc8571c02c1955eb7c07bcf56bd64a47bd558be948`) points to `meetings_vinay/dec9_meeting_transcript.md` — **not found on disk**.
  - Decision: the control-plane / vault copy is **canonical** (its provenance pointer resolves). The owner pack copy stays preserved untouched as source history in Downloads. No byte overlap lost; nothing overwritten.
- **OI-2 — RESOLVED 2026-12-23 20:20 IST.** `01_portfolio/project_registry.yaml` rewritten from verified live state
  (5 active projects each with own L1/L0 where created, 2 held — RAG-RL and Vault Vision preserved, no swarm;
  P05 separated from ZEE; current live agent ids from `list_agents` 20:18 IST). Vault copy
  `00_SOURCE_VAULT/05_PROJECT_REGISTRY.yaml` synced byte-identical. Previous registry preserved at
  `_archive_2026-12-23/project_registry_pre_2026-12-23.yaml` (SHA-256 `ac6ee21d2b9ba6478341a6ddac3a0a57f9bfe6d108f2dbbe3f1e537b917a54ba`).
- **OI-3 — RESOLVED 2026-12-23 20:10 IST.** Both newer chat exports were ingested as immutable originals from `~/Downloads` (copies left in Downloads untouched):
  - `02_memory/sources/whatsapp/2026-12-23/owner_ingest_2008/vinay/WhatsApp Chat with Vinay Gahlot_2026-12-23_1431.zip` (7,876,461 bytes, SHA-256 `da834adbe0073f5e55364fb1396f58e9c6e9af755d1ea48a7db2bfaaed5c47cb`; extracted 38 files incl. chat txt + attachments) — chat runs through 23 Dec 14:31, includes owner's 14:16–14:31 send of both live URLs + access keys to Vinay.
  - `02_memory/sources/whatsapp/2026-12-23/owner_ingest_2008/nilesh/WhatsApp Chat with Nilesh_2026-12-23_1528.zip` (10,675 bytes, SHA-256 `70a8759aafb91484028de7c0aa5bf5bb839fb260fa13861a26f6fff8bb88f39d`; extracted 4 files incl. chat txt, `VINAY_TEST_GUIDE.md`, `TESTER_GUIDE.md`) — chat runs 3 Dec → 23 Dec 14:58, includes Nilesh feedback already transcribed at `02_memory/sources/whatsapp/2026-12-23/nilesh_feedback_1449_1457_ist/NILESH_FEEDBACK_VERBATIM.md`.
  - `SHA256SUMS.txt` + provenance in that folder. Earlier exports not rewritten.
- **OI-4 — five prescription items.** Canonical list is the 5 MED-RX-05 source images
  `IMG-20261215-WA0002` … `WA0006`, defined in `AI_REVIEW_PACKAGE_MEDICAL_PRESCRIPTIONS.md`.
  L1-MED must confirm scope/status of each before execution.

## 4.1 Owner full-portfolio restart order applied — 2026-12-23 20:45 IST

Binding text: `04_dispatch/outbox/L2-OWNER-RESTART-ORDER-2026-12-23.md`; appended to
`01_portfolio/L2_ACTIVE_ORDER.md` §0 20:43 IST. Role map: L2 = mentor/monitor/vault only;
each L1 owns product outcome, architecture, commercialization, contracts, evaluation; each L0 owns
all execution, worker routing, model/token allocation, integration, tests, deployment, project-folder
cleanup. L0 worker-swarm target: ≥5 genuinely useful real workers per active project.

**Fleet verified via `paseo agent ls` at 20:44–20:47 IST** — all 10 L1/L0 agents running:
- Control plane (`wks_5ea7ef57c382815c`): L2 `2a3aa31c…`; L1-A `5a63a4ab…`; L1-B `1e8cc17e…`;
  L1-MC `1daba984…`; L1-MED `23cd346f…`; L1-SB `e0aedde9…`.
- ZEE (`wks_b6bb33db51071719`): L0-A `bdf8fe12…`; **L0-B created 20:43 IST `9e872623-1065-482e-b560-a9428d036dbe`**.
- mediaCell (`wks_d90968e3bafc9f67`): L0-MC `c1587e1c…`.
- Med Dataset (`wks_72b93b7cd9670028`): L0-MED `437ba90f…` (single; duplicate `321890ce…` archived 20:42 IST).
- Media Second Brain (`wks_5409725ac8987ef6`): L0-SB `937cd0ea…`.
- Preserved exceptions (out of workflow): Grok `d2b0e11f…`; old Med L0 `43329fe5…`.
- Held: South/Vault Vision, RAG-RL — no agents.

**Restart steers dispatched 20:44 IST** (`04_dispatch/outbox/L2-RESTART-*.md`) to all 9 L1/L0 agents.

**Closure status — NOT accepted as final (L2 live verification 20:39–20:45 IST):**
- **MediaCell:** live `MANIFEST.sha256` 247,016 B `c17b6add…` 1484/1484 OK; docs stale
  (`PROJECT_FILE_STRUCTURE_MANIFEST.md` 3,263 B `8b813e70…`; `CLOSURE_CONTRACT.md` 1,924 B `94c83e70…`);
  `.bak` `a7ea87c0…` is pre-clean snapshot, NOT byte-identical. Stray CP-root `MANIFEST.sha256`
  archived 20:45 IST to `_archive_2026-12-23/control_plane_stray_MANIFEST_2026-12-23/`.
- **Medical Dataset:** writes landed 20:40–20:43 IST; inventory (19:59:47, `dc855fcc…`) and manifest
  (20:27:59, `cd3e5092…`) predate them; `CLOSURE_CONTRACT.md` (`c6139485…`) lines 21–24 hold four
  wrong WAV hashes; archive copies and originals coexist. Live WAV hashes verified by L2:
  dp_S1 `45e0f05a…306fde`; dp_S2 `2e6994b9…72f1f`; tc_S1 `4b028fa1…dad14`; tc_S2 `f7f6c74d…133e92`.
  OI-4 and competing-canonical conflict remain OPEN.
- **Theme A:** `ZEE/PROJECT_FILE_STRUCTURE_MANIFEST.md` (16,237 B `6692979f…`, mtime 20:35:29)
  header claims "Generated 2026-12-23 20:45 IST" (future-dated) — correction requested.
  Canonical URL `8f0c-…` vs earlier-sent `afe7-…` under verification. TA-V1.4 gold-set direction issued.
- **Theme B:** live TB-V1.2 URL `ddf9-…` per `outputs/l1b/tb_v1.2/CURRENT_URL.txt`; L1-B report
  wrongly cited `8f0c-…`; TB-V1.3 branch `tb-v1.3` HEAD `629809c`; cut-over paused; L0-B created and
  contract `L1B-L0B-TB-V1.3-FINAL-2026-12-23` handed to it.
- **Media Second Brain (P05):** closure not accepted as final; `VERIFIER_V2` warnings listed in
  `REORGANIZATION_COMPLETE.md` must be separated from verified claims; L0-SB woken to finalize.
- **Worker swarm:** count 0 verified workers at 20:45 IST; L0s directed to create ≥5 real workers each.
- **Source discovery:** newest protocol pack remains `CURRENT_PROTOCOLS_2026-12-23/`; two Downloads
  WhatsApp zips hash-verified as already ingested at 20:08 IST; no newer call/transcript on disk.
- **Execution report:** `06_reports/2026-12-23_2051_RESTART_EXECUTION_REPORT.md` (fleet cleanup, steers,
  provider repair, worker counts, closure gates, next checks).

## 5. What was archived on 2026-12-23 (and why)

Moved out of the active tree, bytes preserved, no deletion of source or evidence:

- `00_governance/CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/` → `00_governance/ARCHIVE/PROTOCOLS_2026-12-22_UNIFIED_FINAL_RETIRED_2026-12-23/` (superseded by the 23 Dec pack; see `RETIRED.md` there)
- `02_memory/sources/owner_directives/2026-12-11 … 2026-12-21/` → `_archive_2026-12-23/root_cleanup_2026-12-23/` (superseded protocol variants)
- root strays `raw_v1_backup_2026-12-10.md`, `kimi-export-session_-20261206-070837.md` → same archive
- CP-root duplicate call-transcript pair `raw_call_transcripts.md` + `raw_call_transcripts_refined.md` → `_archive_2026-12-23/source_variants_2026-12-23/` (byte-identical to `00_SOURCE_VAULT/02_`/`03_`; root paths now hold pointer stubs; see `POINTER.md` + `SHA256SUMS.txt` there)

## 6. Source vault layers built 2026-12-23 20:55–21:00 IST (L2)

- **Calls:** 26/26 date-ordered call folders `00_SOURCE_VAULT/calls/01_2026-11-04_2107_vinay-gahlot/` … `26_2026-12-21_1629_vinay-gahlot/`. Each `CALL_HYBRID.md` = facts/provenance + exact raw record + exact refined record (both verified byte-exact substrings of the two canon files; 0 failures) + `ATTACHMENTS.md` dated pointers. Built by `00_SOURCE_VAULT/tools/build_call_vault_2026-12-23.py`. Index sha256 `f4ed41a74688d4f1b84d8fc2e1ed14427fd53a57c839a0b24b42ea390991a875` (5,377 B); manifest sha256 `b8d9e2cd6e7d512a66dc38f3065d5f359af8a08c6876211e610fcb70569316eb` (39,011 B). 24/26 have audio on disk; 25/26 transcript pointers on disk; Record 14 is the 9 Dec meeting transcript-only record (manifest pointer `meetings_vinay/dec9_meeting_transcript.md` not on disk; verified on-disk copy `02_memory/sources/transcripts/provided/2026-12-09/sync_setup_evals_bank_transcript.md` noted in its `ATTACHMENTS.md`).
- **Chats:** 5 threads in `00_SOURCE_VAULT/chats/`: `2026-12-23_vinay-gahlot-1to1` (primary export 1,297 msgs, 2026-09-08 → 2026-12-23; 12 older variants merged; 134 variant-only lines preserved incl. 117 same-timestamp alt/edited lines), `2026-12-23_nilesh-1to1` (163 msgs, 2026-12-03 → 2026-12-23; 4 variants; 1 variant-only), `2026-12-07_general-group` (26 msgs; 2 variants + zip member; 2 variant-only), `2026-12-07_medical-dataset-group` (30 msgs), `2026-12-09_rag-rl-group` (28 msgs). Source exports untouched; primary export copied verbatim in §2; variant-only lines in §3 with source attribution. Index sha256 `97d18a0b9b42b7f4d2501fc13db6dd6b75fcada71645304170fcf9de2f42df0f`; manifest sha256 `a3e71f0a5eb04239f603c7fb041340d2c75cd1dfabde9bd2c14b2001a5049e5d`. Built by `00_SOURCE_VAULT/tools/build_chat_vault_2026-12-23.py`.
- **Attachments:** `00_SOURCE_VAULT/attachments/00_ATTACHMENTS_INDEX.md` (sha256 `1440e17864166cebdb13f2af7e11c3c9ffed3976af213e2fb1748bf29012ad61`) — per-call attachment sheets, per-chat primary folders, and dated folder totals for `project_reference/<date>/`, `whatsapp/<date>/`, `recordings/<date>/`.
- **Not moved:** project-level `raw.md`/`raw_refined.md` (ZEE, Med Dataset, mediaCell, Media Second Brain) and `00_raw_collection/` are per-project session-input reconstructions with distinct scopes/hashes, not duplicates of the call canon; left in place.

**Never delete:** raw audio, chat exports, transcripts, project code, datasets, test results,
deployment evidence, long-chat exception sessions.
