# Source File Map — 24 Dec 2026 (Complete Re-Foundation Edition)

Verified end-to-end across 16 read-only subagents on 2026-12-24 (23:00–23:10 IST). Every file named in Srujan's 24 Dec re-foundation directive (`02_memory/sources/owner_directives/2026-12-24_1948_OWNER_L2_REFOUNDATION_VERBATIM.md`) is mapped below with exact resolved path, byte size, SHA-256, and integrity/caveat status. **No secret values and no PHI are included.**

## 1. The 6-File Root Raw / Refined Family (Resolved Pointer Chains)

| # | Original root name | Status (24 Dec) | Canonical / Current Path(s) | Bytes | Lines | SHA-256 (full or 16-hex) | Verified Continuity / Notes |
|---|---|---|---|---:|---:|---|---|
| 1 | `raw.md` | LIVE | `raw.md` | 7,553,796 | 91,192 | `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595` | 1,152 `O-` (`O-0001..O-1152`, 0 gaps) + 1,098 `A-` + 18 `S-` = 2,268 entries. Preamble L8 stale (says 2,148 / `O-1032`). **SECURITY:** unredacted `nvapi-*` key at **L77768 & L77978** (value redacted; propagated to 4 more files — owner rotation required). |
| 2 | `raw_refined.md` | LIVE | `raw_refined.md` | 334,535 | 1,313 | `a472d8c1dee790f2afa5089da2acf2c7836f913449ab4ddcd6fbc405f52bb482` | 0 live API keys (4 `[API_KEY_REDACTED]` markers at L541–546). **Caveat:** L1268 omits `O-1121`/`O-1133` mentorship mandate; L187–325 splice corruption; ends at `O-1152` (23–24 Dec directives not yet appended). |
| 3 | `raw_call_transcripts.md` | POINTER STUB → VAULT | Stub: `raw_call_transcripts.md` (`766` B, `7e57b2a2…`) · Canon: `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` · Archive twin: `_archive_2026-12-23/source_variants_2026-12-23/raw_call_transcripts.md` | 367,839 | 4,090 | `4d1ef16cba60be7e375af699a744fbad1b4dd3db5bccecd2ae0066d1644cf7ca` | VERBATIM canonical, 26 records (22 Vinay audio + 2 Nilesh audio + 2 transcript-only meetings), 26/26 body hashes match. Only R25–R26 acoustically diarized (medium conf); R14 has Fathom speaker inversions. |
| 4 | `raw_call_transcripts_refined.md` | POINTER STUB → VAULT | Stub: `raw_call_transcripts_refined.md` (`758` B, `d601f5a1…`) · Canon: `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md` · Archive twin: `_archive_2026-12-23/source_variants_2026-12-23/raw_call_transcripts_refined.md` | 139,181 | 960 | `bf6c604e0c6b501be0cbdb2e96f0d24d42351e255a3ca580399913ddb21e8d64` | DERIVED canonical, 26/26 records, 184/184 exact quotes. Record 14 L442 points to existing `02_memory/sources/transcripts/provided/2026-12-09/sync_setup_evals_bank_transcript.md` (58,627 B). See §5 errata. |
| 5 | `raw_v1_backup_2026-12-10.md` | ARCHIVED | `_archive_2026-12-23/root_cleanup_2026-12-23/raw_v1_backup_2026-12-10.md` | 1,837,562 | 28,508 | `4bc93ef650ab836748cecdc9775b0b581b3d678f953e0257d089079ddcc11112` | `O-0001..O-0181` (181) + `A-0001..A-0606` + `S-0001..S-0006`. Content continuity in live `raw.md`: **181/181** (169 in Part I `O-`, 10 reclassified to Part II `A-`, 2 to Part III `S-`). |
| 6 | `raw_refined_v1_backup_2026-12-10.md` | **MISSING** (absent from root & archive) | None found on CP, `~/Desktop` (depth 4), or `~/Downloads` (depth 3) | (was 61,407) | (was 249) | (was `9d6a2748651d56911b0901732ae5141e0c9c746fe031f75abaf16e45c4e679b9`) | Last seen `2026-12-23 00:21 IST` (`2026-12-23_SOURCE_INVENTORY_RECONCILIATION.md` L50). Unaccounted for in 23 Dec archive/consolidation reports. **Honest integrity gap — owner check of Trash/external backups advised.** |

### Preserved Companion Raw/Refined Historical Snapshots (CP-lane, NOT Medical-lane)
| Path | Bytes | Lines | SHA-256 | Role |
|---|---:|---:|---|---|
| `research_notes/intention_review/baseline_before_2026-12-11_refresh/raw_refined.md` | 218,511 | 626 | `5e263859af8052f403719025842e8bc4e84c1aa912f084fc6b764ffe0348353d` | CP 2026-12-10 pre-refresh refined index (`O-0001..O-0557`). Corrects `2026-12-17_MEMORY_RECONCILE.md` L18 which mislabeled this hash as a Med-lane backup (caused by MD-034 overwrite incident). |
| `_archive_2026-12-23/root_cleanup_2026-12-23/02_memory_sources_owner_directives_2026-12-15/raw_refined.md` | 32,162 | 680 | `e25baefb2cb6a4d479a5410e437b9e700bbf115964a139921819b293f8cc72a5` | Archived prose architectural spec (`VS-RDCP — Refined Control-Plane Specification v1.0`), synthesized from 568-`O` archive below. |
| `_archive_2026-12-23/root_cleanup_2026-12-23/02_memory_sources_owner_directives_2026-12-15/raw_source_archive_2026-12-10.md` | 5,262,066 | 64,037 | `436024773cac3e1088e6d96213cdfa585979c13e3f6e81925311c934b74d8513` | 568 `O-` / 1,098 `A-` / 18 `S-` archive (previously flagged missing in 17 Dec reconcile report; confirmed present). |

---

## 2. WhatsApp Chat Export ZIP Pairs (14 Dec & 23 Dec) + Merged Chat Vault

All four ZIPs passed both `zipfile.testzip()` (`None`) and `unzip -t` (exit `0`). **G-PHI:** Prescription photos (`IMG-20261215-WA0002..0006.jpg`, `IMG-20261218-WA0004..0008.jpg`) and `DOC-20261216-WA0001..0005.txt` inside the 23 Dec Vinay zip were **NOT opened**.

| Export | Path | Zip Bytes | Zip SHA-256 | Members | Chat `.txt` Bytes / Chars | Lines (`\n` / `splitlines`) | Parsed Msgs & Date Span |
|---|---|---:|---|---:|---|---|---|
| Vinay 14 Dec | `02_memory/sources/whatsapp/2026-12-14/overnight_ingest/vinay_original.zip` | 4,550,267 | `2729360cc6ad9c5fc5c3cf4d2c09d3237c85d9b9ec51baeeb73c9ed4ee64948a` | 20 | 116,093 B / 113,461 ch | 1,506 / 1,550 | 1,169 msgs (`08/09/26 11:00 am` → `14/12/26 11:23 pm`) |
| Vinay 23 Dec (newest) | `02_memory/sources/whatsapp/2026-12-23/owner_ingest_2008/vinay/WhatsApp Chat with Vinay Gahlot_2026-12-23_1431.zip` | 7,876,461 | `da834adbe0073f5e55364fb1396f58e9c6e9af755d1ea48a7db2bfaaed5c47cb` | 37 | 126,373 B / 123,463 ch | 1,653 / 1,697 | 1,297 msgs (`08/09/26 11:00 am` → `23/12/26 2:21 pm`) |
| Nilesh 14 Dec | `02_memory/sources/whatsapp/2026-12-14/overnight_ingest/nilesh_original.zip` | 3,071 | `dab3c143efc7d5bb50193a4fa4c829ca06460b8c2dba59002e224f057688b8c9` | 1 | 7,668 B / 7,480 ch | 106 / 106 | 77 msgs (`03/12/26 6:50 pm` → `14/12/26 11:38 pm`) |
| Nilesh 23 Dec (newest) | `02_memory/sources/whatsapp/2026-12-23/owner_ingest_2008/nilesh/WhatsApp Chat with Nilesh_2026-12-23_1528.zip` | 10,675 | `70a8759aafb91484028de7c0aa5bf5bb839fb260fa13861a26f6fff8bb88f39d` | 3 | 17,431 B / 17,037 ch | 224 / 224 | 163 msgs (`03/12/26 6:50 pm` → `23/12/26 2:58 pm`) |

**Merged Source Vault Reading Entrypoints:**
- `00_SOURCE_VAULT/calls/00_CALLS_INDEX.md` — 5,377 B, `f4ed41a74688d4f1b84d8fc2e1ed14427fd53a57c839a0b24b42ea390991a875` (26 `CALL_HYBRID.md` folders; broken link at L43 fixed 24 Dec: `00_CHATS_INDEX.md` → `CHATS_INDEX.md`).
- `00_SOURCE_VAULT/chats/CHATS_INDEX.md` — 2,494 B, `97d18a0b9b42b7f4d2501fc13db6dd6b75fcada71645304170fcf9de2f42df0f` (5 threads; §2 verbatim == raw 23 Dec `.txt` 5/5, 0 dropped variant-only messages. **SECURITY:** `vinay-gahlot-1to1` §2 contains unredacted ngrok access keys ×2, Tailscale password, TOTP seed, SSH RSA pubkey; `nilesh-1to1` §2 contains ngrok access keys ×2 — owner rotation/2FA reset advised).

---

## 3. Owner Directives (24 Dec 2026, `02_memory/sources/owner_directives/`)

| Path | Bytes | SHA-256 | Provenance / Status |
|---|---:|---|---|
| `2026-12-24_0114_OWNER_FULL_RESTART_CONCERN_VERBATIM.md` | 14,244 | `4a9461be9839eea43056bc0117ad6eeefaea3461cbf7094cdfd75de2669f7cdd` | Verbatim owner voice capture (24 Dec 01:14 IST). Source of record for restart, cleanup, L0-only routing, model-agnostic memory, silence gate. |
| `2026-12-24_1605_OWNER_RESTART_CLEANUP_SCOPE.md` | 4,523 | `8122a28931c51f12aa7993315c82e19f1c87304367a5e471c7a1da91d9817e93` | **L2-normalized summary (NOT verbatim).** Misattributes clauses matching `0114` verbatim as `~15:15 IST`, flips protocol-retirement nuance, and smooths over `South`/`RAG-RL` ambiguity. Always defer to verbatim `0114` + `1948` + `00A`. |
| `2026-12-24_1948_OWNER_L2_REFOUNDATION_VERBATIM.md` | 3,660 | `d7da02cf9e363ccbb5d62a38189b0b8b8ebe199409c33dad3d2720f83f266add` | Verbatim owner voice capture (24 Dec ~19:48 IST). Mandates resolving root pointers, reading all 6 raw/refined MDs + 2 chat zip sets + protocol MDs + official sources/code via 10–20 read subagents, and continuous L2 evolution. |

---

## 4. Governing Protocol Pack (`00_governance/CURRENT_PROTOCOLS_2026-12-23/` — 17 files)

No newer `2026-12-24` owner pack exists in `~/Downloads` (checked 23:08 IST).

| File | Bytes | SHA-256 (16) | Role |
|---|---:|---|---|
| `00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` | 9,062 | `269b90fe6f577edf` | Governing addendum (amends `00`–`05`) |
| `00_GOVERNING_FINAL_OPERATING_CONTRACT.md` | 8,891 | `3d13ea9ad1824ef6` | Active #1 |
| `01_SOURCE_INVENTORY_AND_TRANSCRIPT_TRUTH.md` | 5,580 | `0c4502eb37a04d09` | Active #2 (rules active; L5/L21–24 status counts stale — see §5) |
| `02_L1_L0_WORKER_EXECUTION_AND_COMMUNICATION.md` | 3,802 | `344484425b0c21b6` | Active #3 |
| `03_PROTOCOL_UPDATE_AND_SOURCE_RECONCILIATION.md` | 3,781 | `8b10382517202575` | Active #4 (rules active; L21 `/mnt/data` historical) |
| `04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md` | 5,456 | `5c73fc1c1ddc0300` | Active #5 |
| `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` | 1,443 | `efe595d1a4d5a474` | Active #6 |
| `06_INSTALL_AND_CLEANUP_MANIFEST.md` | 2,984 | `f61e7ee2174fdfb5` | Active manifest (omits `00A` and `SOURCE_*`) |
| `07_CHANGELOG_AND_WORK_STATUS_2026-12-23.md` | 2,302 | `38681c365f5d41b3` | History |
| `08_CHANGELOG_AND_VERIFICATION_2026-12-23.md` | 1,996 | `e289122fc28d5566` | History |
| `09_TRANSCRIPT_SOURCE_CANONICAL_2026-12-24.md` | 2,874 | `13dd47cfac258ad8` | Active resolution (24 Dec) |
| `10_OPERATIVE_PROTOCOL_SET_2026-12-24.md` | ~4,900 | *(updated 24 Dec)* | Active resolution (24 Dec; updated to reference `11_`) |
| `11_SOURCE_FILE_MAP_2026-12-24.md` | this file | *(measure after write)* | Active canonical map (24 Dec) |
| `RAW_CALL_TRANSCRIPTS.md` | 3,077 | `fbedf178be303e60` | Active #7 (index/contract; status lines superseded by `09_`) |
| `RAW_REFINED_CALL_TRANSCRIPTS.md` | 4,299 | `38a4cfa10f7916a0` | Active #8 (index/contract; status lines superseded by `09_`) |
| `SOURCE_RAW_CALL_TRANSCRIPTS_26_RECORDS.md` | 367,839 | `4d1ef16cba60be7e` | Mirror of `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` |
| `SOURCE_RAW_REFINED_CALL_TRANSCRIPTS_26_RECORDS.md` | 139,137 | `375388b752db4a95` | Pack mirror; L442 points to missing `meetings_vinay/dec9_meeting_transcript.md` (resolved to `00_SOURCE_VAULT/03_` in `09_`) |

---

## 5. Verified Errata Logged Without Editing Immutable Sources

1. **`01_SOURCE_INVENTORY_AND_TRANSCRIPT_TRUTH.md` L21–22:** Claims Vinay zip = `~116.7k chars / 1,604 lines` and Nilesh zip = `~12.5k chars / 152 lines`. Actual verified figures are in §2 above.
2. **`00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md` roll-up section:** Immutable copy left untouched; errata recorded here:
   - L956 claims Record 17 got the trailing-newline separator — false; **Records 10, 14, 19, and 20** received the separator newline (`02_RAW` L15, L85).
   - L900 dates R13 as `13 Dec` (actual: `9 Dec`) and R06 as `17 Dec` (actual: `17 Nov`).
   - L906 attributes medical de-id to `R20/R21` (actual: `R19` mentions 2nd variant) and dates `R11/R12` as `8–9 Dec` (actual: `7–8 Dec`).
   - L919 cites `R24` for MediaCell (actual: only `R23` mentions external OCR commercialization).
   - L857 treats root `raw_call_transcripts*.md` and `raw_*_v1_backup_2026-12-10.md` as live root files (see §1).
3. **`02_memory/sources/whatsapp/2026-12-23/nilesh_feedback_1449_1457_ist/NILESH_FEEDBACK_VERBATIM.md`:** Omits 11 lines from the raw 15:28 export's 14:49–14:58 IST exchange (incl. Srujan saying `"i am using qwen"` — contradicting TA-V1.3's deterministic PyMuPDF + RapidOCR engine — and `"free models from nvdia NIM n also keys from freeLLMAPI"`).
4. **Where `ContextGem` and `LexNLP` came from:** Neither appears in call transcripts R16–R26; both appear in **Vinay 1:1 WhatsApp, `18/12/26, 1:13 am`** (`"are you using them as well ?"` — still unanswered).
5. **Bootstrap files:** Root `00_START_HERE.md`, `AGENTS.md`, `CLAUDE.md`, `README.md`, `01_portfolio/project_registry.yaml`, `00_SOURCE_VAULT/05_PROJECT_REGISTRY.yaml`, `00_SOURCE_VAULT/00_INDEX.md`, `00_SOURCE_VAULT/calls/00_CALLS_INDEX.md`, `01_portfolio/L2_ACTIVE_ORDER.md`, and `01_portfolio/CURRENT_LIVE_STATE.md` were all updated on 2026-12-24 (pre-edit backups in `_archive_2026-12-23/governance_bootstrap_pre_2026-12-24/`).
