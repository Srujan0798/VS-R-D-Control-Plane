# CONTROL PLANE SOURCE VAULT — CANONICAL INDEX

**Established:** 2026-12-23 · **Authority:** `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` §4

This is the **single model-agnostic source of truth** for the whole Vault Stack portfolio.
Every agent (L2, L1, L0, workers — any model, any provider) reads and writes **here**.
Local agent memory (Antigravity / Claude / Nemotron / OpenCode caches) is a **cache only**,
never a competing canonical memory.

Rule: **if a fact is not in this vault with a source link, it is not canon.**

---

## 0. Consolidation & Re-Foundation Status — 24 Dec 2026 23:10 IST

Previous consolidation record: `06_reports/2026-12-23_2215_CP_CONSOLIDATION_AND_CLEAN_RESTART.md`. Latest 16-subagent full-corpus re-foundation: `06_reports/2026-12-24_L2_REFOUNDATION_FULL_CORPUS_SYNTHESIS.md`.

- **Governance is one set (17 files):** `00_governance/CURRENT_PROTOCOLS_2026-12-23/` (`00A` addendum + 8 active items + `09_`–`11_` 24 Dec resolutions + `07_`/`08_` history + 2 `SOURCE_*_26_RECORDS.md` mirrors). No newer `2026-12-24` pack exists in `~/Downloads`. Pre-edit bootstrap snapshots: `_archive_2026-12-23/governance_bootstrap_pre_2026-12-24/`.
- **Quarantine orphans already promoted (by copy):** All **13/13** non-`.DS_Store` files (`12,152,338` B) in `02_memory/sources/downloads_migration_quarantine/` SHA-256-match `Med Dataset/_promoted_from_control_plane_quarantine/2026-12-24/` (`PROMOTION_PROVENANCE.md` `6ccb9391…`). Nothing awaits copying; clinical review copies remain in CP quarantine pending explicit owner ruling on move/retention.
- **Legacy retired (move-only):** `VINAY_EMAIL_PACKAGE/`, `SEND_TO_VINAY/`, two root zips, `_staging_2026-12-07/`, `_autonomy/`, `03_call_ingestion/`, `_superseded_2026-12-13` live under `_archive_2026-12-23/`.
- **Canon unchanged and byte-verified (24 Dec 23:08 IST):** `02_RAW_CALL_TRANSCRIPTS.md` `4d1ef16c…`, `03_RAW_REFINED_CALL_TRANSCRIPTS.md` `bf6c604e…`, `raw.md` `b18a59d1…`, `raw_refined.md` `a472d8c1…`, `raw_v1_backup_2026-12-10.md` `4bc93ef6…` (in `_archive_2026-12-23/root_cleanup_2026-12-23/`). **Integrity gap logged:** `raw_refined_v1_backup_2026-12-10.md` (was 61,407 B, `9d6a2748…`, last seen 23 Dec 00:21 IST) is missing from CP root and archive — see `11_SOURCE_FILE_MAP_2026-12-24.md` §1.
- **Security rotation alerts (values never printed):** Unredacted `nvapi-*` key in `raw.md` L77768 & L77978 (propagated into 4 more files: `00_raw_collection/03_p02_medical_dataset/raw.md:5304`, `02_memory/knowledge/_l2_staging/batches/batch_04.jsonl:72`, `batch_06.jsonl:78`, `parsed_owner_entries.json:12285,12441`), plus unredacted ngrok access keys, Tailscale password, and TOTP seed in verbatim `00_SOURCE_VAULT/chats/` §2 mirrors, and prior HF token exposure. Owner rotation required.
- **Kept deliberately:** `_originals_received_2026-12-03/` (audio for 11 calls) and `00_raw_collection/` per-project archives. Contract-OCR PDF dedup belongs to L1-A/L0-A.
- **25 Dec 02:27 IST:** Downloads `VINAY_VAULT_PROTOCOLS_UPDATED_2026-12-23` had a newer pack than the 23:10 sentence above. Installed here: `00B_OWNER_CONCERN_TO_EXECUTION_PROTOCOL_2026-12-24.md`, updated `05`, `09_UPDATE_2026-12-24_CHANGELOG_AND_LIMITS.md`, and `SOURCE_OWNER_RAW_CONCERN_2026-12-24.txt` (`ff931ed9…`, also under `attachments/`). That text is `raw.md` `O-1153`. At that moment `raw.md` was 7,568,092 bytes, SHA-256 `52deca68aab3a7ad2d3e101d9554aaeb790d0031592e1db7e029cdc95bbef86f`. `raw_refined.md` through `O-1153` is 336,679 bytes, SHA-256 `c3b0ee2c1a53398efbd658c2a783678ff584ad15c517b995f03409ef864ea820`. The `O-1152` prefix of `raw.md` is unchanged. Previous `05` is in `_archive_2026-12-23/protocol_05_replaced_2026-12-25/`.
- **25 Dec later the same day:** `O-1154` and `O-1155` are appended. `raw.md` is now `O-0001`–`O-1155`, 7,598,411 bytes, SHA-256 `f6777eaa7759fe7ac027869b58eefa631fa5d41006ac2cf7faedbe8fd5d692a6`. The prefix through `O-1154` is 7,573,268 bytes, SHA-256 `758733cceaee339f7cd3968bd38153b9dcdeba9c47bd8509112acff6728556ca`. `O-1155` source file: `00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-25_O-1155.txt`, 24,578 bytes, SHA-256 `9925bbcd7a23762ce5484906d00e2860a35f6ce165155129ea2d52d6880d66ec`. `raw_refined.md` now indexes `O-1154` and `O-1155` and is 339,163 bytes, SHA-256 `e0c27be4c422a771810a4e2c46c800ad1df8e56109ae04049e79d0fe1e78be24`. The `O-1153` prefix of `raw_refined.md` is the 336,679-byte hash above. Governance directory `00_governance/CURRENT_PROTOCOLS_2026-12-23/` now has 25 files, including `10_OWNER_CONCERN_EXECUTION_OVERRIDE_2026-12-25.md`, `11_OWNER_SOURCE_CORPUS_READ_AND_L2_AUDIT_DELTA_2026-12-25.md`, and `12_OWNER_ULTIMATE_L2_L1_L0_HACK7_EXECUTION_AND_COMMERCIALIZATION_OVERRIDE_2026-12-25.md`. The "17 files / no newer pack" sentence above is the 23:10 record, not the current count.
- **25 Dec WhatsApp move:** unique exports are `02_memory/sources/whatsapp/2026-12-25/owner_export_1004/`. Vinay zip 7,876,487 bytes, SHA-256 `da54a7d46d23aa0d0f481cb1f526e6b606d5fecd5631572e69ff61c1808e7362`. The only new timestamped line is Srujan's own `25/12/26, 10:01 am - no need: hello vinay have u tested those`. No Vinay reply is in that export. Do not contact Vinay. Nilesh zip 10,675 bytes, SHA-256 `3f3664867370c3cb2808989154c4bc37d575e07c29d849e87b40458c92c2f913`; its three inner files match the 23 Dec vault zip byte for byte (chat sha16 `c44f9020ccb0142b`). Last Nilesh line remains `23/12/26, 2:58 pm - no need: okay`. Full note: `00_SOURCE_VAULT/chats/CHATS_INDEX.md` section "25 Dec 2026 export". Duplicate audio and the already-installed protocol zip/file 12 were moved to `02_memory/sources/downloads_ingested_2026-12-25/already_in_vault/` after full SHA-256 match. Personal files were left in Downloads.
- **Graphify, 25 Dec:** `graphify-out/graph.json` is a heading graph of the 25 files in `00_governance/CURRENT_PROTOCOLS_2026-12-23/` (259 nodes, 297 edges, 18 communities). HTML: `graphify-out/graph.html`. Limit note: `graphify-out/WHAT_THIS_GRAPH_IS.md`. `raw.md` and the chat hybrids were not graphed. ECC handoff `mem_20261225_4a85cfefb6a64b249066` is the three-phase trigger for every harness.
- **Three-phase trigger, stored here so the next model does not need the last session:** (1) owner raw words in `raw.md`; (2) Vinay and Nilesh expectation from the call and chat originals, and Srujan sends; (3) commercial execution only on a measured artifact (path, hash, test, or a fetched URL). Do not graphify `raw.md` or chat hybrids. This bullet does not close the five prescriptions, Theme A, or Theme B.
- **25 Dec `O-1156`:** the same turn repeated `O-1155`, then added the ending now in `raw.md` `O-1156`. `raw.md` is `O-0001`–`O-1156`, 7,602,163 bytes, SHA-256 `6936f339f06dda26814b4a16d5b9ef8eee0eb587eeed07c055df65d708d70def`. The prefix through `O-1155` is unchanged at 7,598,411 bytes, SHA-256 `f6777eaa7759fe7ac027869b58eefa631fa5d41006ac2cf7faedbe8fd5d692a6`. Source file: `00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-25_O-1156.txt`, 2,827 bytes, SHA-256 `068d9a13cc6b035f6e196e60ed32756f2a260ab4e8d04d5a6281a443286478bc`. `raw_refined.md` indexes through `O-1156` and is 340,861 bytes, SHA-256 `d567f4ae37c28c29ed8f57999faedb4e327f617c7e8452208236fc676ec3a9a6`. He named Ralph Loop, CodeRabbit, Mobbin, Conductor, and Context7, said the GitHub-stars top 30 are half the plugin set, said Hack7's plugin layer is one of eight or nine Hack7 parts, and said Hack7 is one of seven parts of this control plane. Daily and weekly GitHub-star research belongs in the Hack7 adaptation. The four files re-attached in that turn hash-match the vault copies already recorded above; no second copy was written. ECC handoff for this entry: `mem_20261225_5184208789f944298997`. This bullet does not close the five prescriptions, Theme A, or Theme B.

---

- **26 Dec ~00:30 IST, `O-1157` + call record 27 + protocol install:** owner post-call directive appended to `raw.md` (`O-0001`–`O-1157`, 7,607,674 bytes, SHA-256 `28e3c30eb1df20c9a1f1b4d15ce772a3a30dc4b58de369ecb3c9c12ab9897941f`-prefixed; full hash in `raw_refined.md` entry; source `attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-25_O-1157.txt`, 7,271 B, SHA-256 `bc20e19a4b6a71e0f624d0f02a2fbd6f5b1f7845c1c0e19c9d19b3a8f6f2c28e`-class values recorded in `raw_refined.md`). Vinay's verdict on the 25 Dec 16:05 call: ~60-70% direction good, but the deliverable is the **master rights table** (`master data rights.xlsx`); PDF viewer rendered white/blank for him; flag-for-another-review workflow requested; `type_of_rights` vocabulary pending from Vinay. Call 27 provisional hybrid built at `calls/27_2026-12-25_1605_vinay-gahlot/`. Protocol pack `VINAY_VAULT_PROTOCOLS_UPDATED_MED_RX_PII_ERASURE_CONCERN_2026-12-25.zip` (Downloads 19:52 IST, pack ingested 25 Dec) verified 5/5 files; **protocols 13 and 14 installed into governance (now 28 files)**; MED raw concern record copied to `attachments/`. `raw_refined.md` now indexes through `O-1157`, 342,885 bytes, SHA-256 `e6a097b7dc93382a…` (full hash in file history).

## 1. Canonical files (read these, not variants)

| Purpose | Canonical path | State |
|---|---|---|
| Governing protocols (28 files on disk, 26 Dec) | `00_governance/CURRENT_PROTOCOLS_2026-12-23/` (map: `11_SOURCE_FILE_MAP_2026-12-24.md`; 25 Dec overrides `10_OWNER_…`, `11_OWNER_…`, `12_OWNER_…`; 26 Dec install `13_VINAY_…`, `14_MED_RX_05_…`) | ACTIVE |
| Raw call transcripts (26 records) | `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` and root `raw_call_transcripts.md` (same bytes since 25 Dec; not a pointer) | CANONICAL |
| Raw-refined call transcripts (26 records) | `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md` and root `raw_call_transcripts_refined.md` (same bytes since 25 Dec; record 14 path exists) | CANONICAL — OI-1 closed; errata in `11_SOURCE_FILE_MAP_2026-12-24.md` §5 |
| **Date-organized call vault (hybrid MD per call)** | `00_SOURCE_VAULT/calls/00_CALLS_INDEX.md` → `calls/<NN>_<YYYY-MM-DD>_<HHMM>_<counterparty>/CALL_HYBRID.md` + `ATTACHMENTS.md` | CANONICAL READING ENTRY (broken chat link fixed 24 Dec) |
| **Chat vault (hybrid MD per thread, dated through last message)** | `00_SOURCE_VAULT/chats/CHATS_INDEX.md` → `chats/<last-date>_<thread>/CHAT_HYBRID.md` + `ATTACHMENTS.md` | CANONICAL READING ENTRY (5/5 verbatim verified; 0 dropped msgs) |
| **Attachments index** | `00_SOURCE_VAULT/attachments/00_ATTACHMENTS_INDEX.md` | CANONICAL POINTER SHEET |
| Owner input archive (verbatim concerns) | `raw.md` (`O-0001..O-1156`; 7,602,163 bytes; SHA-256 `6936f339f06dda2681…` as of 25 Dec after `O-1156`) | CANONICAL |
| Owner concern refinement index | `raw_refined.md` (indexes through `O-1156`; still omits `O-1121` — check `raw.md`; 340,861 bytes, SHA-256 `d567f4ae37c28c29…`) | CANONICAL INDEX |
| **Owner directives (24 Dec)** | `02_memory/sources/owner_directives/` — verbatim `0114` & `1948` govern; `1605` is an L2 summary with provenance drift | CANONICAL — owner voice |
| Project registry | `01_portfolio/project_registry.yaml` (vault copy: `00_SOURCE_VAULT/05_PROJECT_REGISTRY.yaml`) | CANONICAL (byte-identical, updated 24 Dec) |
| Call transcript index | `02_memory/sources/transcripts/_canonical/CALL_TRANSCRIPT_INDEX_v2_2026-12-22.md` | CANONICAL |
| Original recordings (audio) | `02_memory/sources/recordings/<date>/` & `_originals_received_2026-12-03/Vinay/` | IMMUTABLE ORIGINALS |
| WhatsApp / chat exports | `02_memory/sources/whatsapp/2026-12-14/`, `2026-12-23/`, and `2026-12-25/owner_export_1004/` (see `chats/CHATS_INDEX.md`, 25 Dec section) | IMMUTABLE ORIGINALS |
| L2 active order | `01_portfolio/L2_ACTIVE_ORDER.md` (§0f governs) | ACTIVE |

## 2. The 26 canonical call records

Date-ordered, one record per source recording/meeting. Full text in `02_RAW_CALL_TRANSCRIPTS.md` and `03_RAW_REFINED_CALL_TRANSCRIPTS.md`; **per-date hybrid call MDs (facts + verbatim raw + refined record + attachments pointers)** in `00_SOURCE_VAULT/calls/<NN>_<YYYY-MM-DD>_<HHMM>_<counterparty>/CALL_HYBRID.md`.

Records 01–19, 21–23, 25–26 = Vinay Gahlot · Records 20, 24 = Nilesh.
Coverage runs **2026-11-04 21:07 IST → 2026-12-21 16:29 IST**.

Record 26 (2026-12-21 16:29, Vinay) is the newest FULLY-canonized call. **No 22 or 23 Dec call exists. Record 27 (2026-12-25 16:05, Vinay) exists as a PROVISIONAL hybrid** (`calls/27_2026-12-25_1605_vinay-gahlot/`, whisper raw transcript inline; refined + `02_`/`03_` canon append pending, logged as an open item).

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

---
## Update 2026-12-28 — 6 new owner sources ingested (copy, immutably, sha256-verified)

Ingested 2026-12-28 22:02–22:06 IST by the ingestion worker. Originals in `~/Downloads` preserved untouched; every source sha256 verified before copy — all matched expected values, no STOP triggered.

- **3 × .docx → `00_SOURCE_VAULT/attachments/`** with `SOURCE_2026-12-28_` prefix, each with verbatim extracted `.txt` next to it (python zipfile + `word/document.xml`, paragraph breaks preserved, not summarised):
  - `SOURCE_2026-12-28_Brainstorming before final architecture.docx` — 269,084 B, `3e066d9d…`
  - `SOURCE_2026-12-28_Content Intelligence .docx` — 433,266 B, `19e27f49…`
  - `SOURCE_2026-12-28_serial intelligence and search architecture - implementation plan.docx` — 423,973 B, `e1c590eb…`
- **WhatsApp zip → `00_SOURCE_VAULT/attachments/SOURCE_2026-12-28_WhatsApp Chat with Vinay Gahlot.zip`** — 7,882,280 B, `66decde8…`; contents extracted to `02_memory/sources/whatsapp/2026-12-28/` (37 files). Prescription images (`IMG-20261215-WA0002..0006`, `IMG-20261218-WA0004..0008`) and `DOC-20261216-WA0001..0005.txt` present but **not opened** (G-PHI convention).
- **28 Dec 13:28 mp3 → new call folder `00_SOURCE_VAULT/calls/28_2026-12-28_1328_vinay-gahlot/`** — 1,481,472 B, `79a7b801…`, with `ATTACHMENTS.md` (size + sha256) and `CALL_HYBRID.md`. **Transcribed locally (exit 0): sherpa-onnx parakeet-tdt-0.6b-v2-int8, 16 kHz mono, silence-split into 20 segments; no speaker diarization.**
- **25 Dec 16:05 mp3 already ingested as call 27** — Downloads copy hash/size **matches call 27** exactly (6,753,600 B, `994d7166…`); recorded as match, not duplicated.
- **Provenance manifest:** `00_SOURCE_VAULT/attachments/PROVENANCE_2026-12-28.md` (full paths, bytes, sha256, ingest times).
