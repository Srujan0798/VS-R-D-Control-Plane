# Source Vault Consolidation + Live Swarm Check — 2026-12-23 21:02 IST

**Actor:** VS-L2-ORCHESTRATOR (`2a3aa31c-bfa3-4bac-8c7e-f7277890d696`)
**Authority:** Owner full-portfolio restart order 23 Dec ~20:30 IST (`04_dispatch/outbox/L2-OWNER-RESTART-ORDER-2026-12-23.md`) — one canonical model-agnostic source in the control plane for calls, chats, raw/refined transcripts and attachments organized by date; merge duplicate/variant content into hybrid MDs; move duplicates aside, never `rm`.
**Event record:** `02_memory/events/2026-12-23_source_vault_consolidation_and_swarm_check.json`

## 1. What was built (all verified)

### 1.1 Date-organized call vault — `00_SOURCE_VAULT/calls/` (26 records)
- 26 folders `NN_<YYYY-MM-DD>_<HHMM>_<counterparty>/` from `01_2026-11-04_2107_vinay-gahlot` through `26_2026-12-21_1629_vinay-gahlot`.
- Each has `CALL_HYBRID.md` (facts/provenance + raw record verbatim + refined record verbatim inside code fences + provenance hashes) and `ATTACHMENTS.md` (dated pointers to audio/transcript/event/recordings/whatsapp/project_reference/provided files).
- **Verification:** for all 26, both embedded blocks are byte-exact substrings of `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` and `03_RAW_REFINED_CALL_TRANSCRIPTS.md`; each per-record verbatim body sha256 matches the manifest; per-file hashes match. **0 failures.**
- 24/26 audio originals on disk; 25/26 transcript pointers on disk. Record 14 (2026-12-09 meeting) is transcript-only; manifest pointer `meetings_vinay/dec9_meeting_transcript.md` is not on disk; the verified on-disk canonical copy `02_memory/sources/transcripts/provided/2026-12-09/sync_setup_evals_bank_transcript.md` is recorded in its `ATTACHMENTS.md`.
- Index `00_SOURCE_VAULT/calls/00_CALLS_INDEX.md` sha256 `f4ed41a74688d4f1b84d8fc2e1ed14427fd53a57c839a0b24b42ea390991a875` (5,377 B).
- Manifest `00_SOURCE_VAULT/calls/CALL_VAULT_MANIFEST.json` sha256 `b8d9e2cd6e7d512a66dc38f3065d5f359af8a08c6876211e610fcb70569316eb` (39,011 B).
- Builder script: `00_SOURCE_VAULT/tools/build_call_vault_2026-12-23.py`.

### 1.2 Thread/date-organized chat vault — `00_SOURCE_VAULT/chats/` (5 threads)
Source WhatsApp exports under `02_memory/sources/whatsapp/` untouched. Each thread folder has `CHAT_HYBRID.md` (provenance/variant table + primary newest export verbatim + deduplicated variant-only lines preserved from earlier exports + attachment table) and `ATTACHMENTS.md`.

| Thread | Folder | Coverage | Primary msgs | Variants merged | Variant-only preserved | `CHAT_HYBRID.md` sha256 (16) |
|---|---|---|---|---|---|---|
| Vinay Gahlot ↔ Srujan (1:1) | `2026-12-23_vinay-gahlot-1to1/` | 2026-09-08 → 2026-12-23 (export through 14:31 IST) | 1,297 | 12 | 134 (117 alt) | `adaedd8012cb76ba` |
| Nilesh ↔ Srujan (1:1) | `2026-12-23_nilesh-1to1/` | 2026-12-03 → 2026-12-23 (through 14:58) | 163 | 4 | 1 (1 alt) | `600416d9bdb9a784` |
| Vault Stack — General group | `2026-12-07_general-group/` | 2026-11-30 → 2026-12-07 | 26 | 2 (+ zip member) | 2 (2 alt) | `e8d2e6e717bded06` |
| Vault Stack — Medical Dataset group | `2026-12-07_medical-dataset-group/` | 2026-11-30 → 2026-12-07 | 30 | 0 | 0 | `02e63f473c191922` |
| Vault Stack — RAG RL group | `2026-12-09_rag-rl-group/` | 2026-11-30 → 2026-12-09 | 28 | 0 | 0 | `12b4d9325ea96b8b` |

- **Verification:** primary export block in §2 equals the source export text (rstrip trailing newline) for all 5 threads; file hashes match manifest. **0 failures.**
- Variant-only lines are what earlier exports contain that the latest export does not (WhatsApp edits/deletes or format differences); they are preserved with source attribution, not discarded.
- Index `00_SOURCE_VAULT/chats/CHATS_INDEX.md` sha256 `97d18a0b9b42b7f4d2501fc13db6dd6b75fcada71645304170fcf9de2f42df0f` (2,494 B).
- Manifest `00_SOURCE_VAULT/chats/CHAT_VAULT_MANIFEST.json` sha256 `a3e71f0a5eb04239f603c7fb041340d2c75cd1dfabde9bd2c14b2001a5049e5d`.
- Builder script: `00_SOURCE_VAULT/tools/build_chat_vault_2026-12-23.py`.

### 1.3 Attachments index — `00_SOURCE_VAULT/attachments/00_ATTACHMENTS_INDEX.md`
sha256 `1440e17864166cebdb13f2af7e11c3c9ffed3976af213e2fb1748bf29012ad61` — per-call attachment sheets (26), per-chat primary folders, and dated totals for `project_reference/`, `whatsapp/`, `recordings/`, plus `_originals_received_2026-12-03/` summary.

## 2. Moved-aside duplicates (no deletion)

CP-root `raw_call_transcripts.md` and `raw_call_transcripts_refined.md` were byte-identical to the vault canon (`cmp` passed):
- `raw_call_transcripts.md` → `_archive_2026-12-23/source_variants_2026-12-23/raw_call_transcripts.md` (367,839 B, sha256 `4d1ef16cba60be7e375af699a744fbad1b4dd3db5bccecd2ae0066d1644cf7ca`), identical to `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md`.
- `raw_call_transcripts_refined.md` → `_archive_2026-12-23/source_variants_2026-12-23/raw_call_transcripts_refined.md` (139,181 B, sha256 `bf6c604e0c6b501be0cbdb2e96f0d24d42351e255a3ca580399913ddb21e8d64`), identical to `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md`.
- Both root paths now hold short pointer stubs; archive has `POINTER.md` + `SHA256SUMS.txt`.
- **Not moved:** project `raw.md`/`raw_refined.md` (ZEE, Med Dataset, mediaCell, Media Second Brain) and `00_raw_collection/` — distinct per-project reconstructions with different hashes/scopes, not duplicates of the call canon.
- `00_SOURCE_VAULT/00_INDEX.md` updated (14,091 B, sha256 `0d8e481dd1b78d3775bccb0f930cdc94e188b27a7e004a9fb05c61c7c9c1f20d`) with the new canonical layers, root-stub state and archive note. `01_portfolio/L2_ACTIVE_ORDER.md` updated with this section (sha256 `14811ac21127b468d9b127fc9982fc25fe0cc93301a6785a58bf30cc0fb6e632`).

## 3. Live swarm check at 21:00 IST (`paseo agent ls`)

- **All 5 L1s + all 5 L0s live.** 22–23 live agents including exceptions.
- **Theme B:** L0-B spawned 5 real workers on `ZEE/prompts/pb17…pb21`: W-B17-AUDIT (`831e1d1`, deepseek-v4.1-flash-free), W-B18-EVAL (`4303802`, muse-ember-1.1-free — idle), W-B19-HLTH (`dc623f6`, subq-savant-1.4-free), W-B20-SEC (`46024d3`, flint-v1.1-free), W-B21-RUN (`6e4e314`, mimo-v2.6-flash-free). Evidence already on disk: `worker2_eval_metrics.md` 31,626 B, `worker3_service_health.md` 17,239 B, `worker5_operator_guide.md` 35,687 B; `run_tb_v13_eval.py` compiled.
- **Theme A:** 5 workers verified. W-MAN integrated (14 MATCH / 7 MISMATCH / 4 UNVERIFIABLE — `release/` 148→167 files, bytes 43,071,262→43,489,305, `product/` 19→55, stale header/hash claims); W-INV wrote 101 KB `WORKSPACE_INVENTORY.json` + `CLEANUP_PLAN.md`; W-LEAK scanning; W-PRIV and W-URL idle with outputs. L1-A updated `ZEE/PROJECT_FILE_STRUCTURE_MANIFEST.md` at 20:58:19 (16,312 B, `bba9c1c1…`). TA-V1.4 remains DRAFT/NOT ACTIVE.
- **MediaCell:** closure NOT accepted. L0-MC still reading/planning, 0 workers visible; live manifest 1484/1484 OK; docs still 20:28:46 / 20:28:53 at 21:00.
- **Medical Dataset:** closure NOT accepted. L0-MED rewrote contract at 20:57:48 (3,175 B `1337e0c9…`) with correct WAV hashes and regenerated inventory at 20:58:34 (2,471,654 B `9f13db99…`); manifest still 20:27:59; contract §1 anchors still cite pre-regen inventory/manifest hashes; 0 workers visible.
- **Media Second Brain:** closure NOT accepted. L0-SB planning 5 workers; 0 spawned at 21:00.

## 4. Next L2 checks

1. L0-MC, L0-MED, L0-SB each spawn ≥5 real workers and produce real outputs; re-verify closure docs after rewrites (MediaCell manifest 1484/1484 + docs hashes; Medical manifest+contract anchors matching live inventory and WAV hashes; P05 warnings separated from verified claims and package integrity checked).
2. Theme B: verify remaining workers (W-B17/W-B19/W-B20) outputs and that L0-B holds the cut-over pause (no production restart/cutover/git push) while synthesizing TB-V1.3 evidence.
3. Theme A: verify W-LEAK output + L1-A's corrected root manifest against W-MAN findings; confirm TA-V1.4 contract activation only after L1-A issues it.
4. Keep Hermes gateway alive; re-test PPLX only if owner funds credits; record any route changes.
