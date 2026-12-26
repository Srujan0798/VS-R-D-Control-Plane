# Final Source Coverage and Requirement Ledger — ZEE Theme A & Theme B

**Snapshot timestamp (IST):** `2026-12-21T14:08:52+05:30`  
**Worker:** S-W1 (Shared Source Worker, reporting directly to `VS-L2-ORCHESTRATOR`)  
**Dispatch packet:** `04_dispatch/outbox/L2-SOURCE-SW1-2026-12-21-FINAL.json` (`sha256: 9f7556a0f40fe879d4479f679fdc105634d012a1365a2ad83d1394b0dc635b55`)  
**Governing protocol pack:** `02_memory/sources/owner_directives/2026-12-21/theme_a_theme_b_final_protocols/` (Files 00–04, `MANIFEST_SHA256.json` verified)  
**Status:** `COMPLETE — hash-verified against live disk; zero fabricated hashes/paths; zero patient PHI inspected`

> [!IMPORTANT]
> **Three factual corrections over stale protocol / prior ledger text:**
> 1. **20 Dec Vinay call (`Vinay Gahlot(00917976828201)_20261220200429.mp3`):** A full local transcript **exists on disk** (`vinay_20261220_2004_transcript.txt`, 6,748 B, + `vinay_20261220_2004_transcript_segments.json`, 12,985 B, **110 segments**, `0.53s`–`588.18s` of `591.192s`, `engine: faster-whisper large-v3 int8 cpu`, `transcribed_utc: 2026-12-20T20:40:34Z`). Its recorded `audio_sha256` matches both the CP copy and `~/Downloads/` copy identically (`4f6e8835de29811a3a29152b04dfb148425ae08065cf8b054adf25e90a209268`). No Descript retry is needed.
> 2. **Nilesh 14 Dec UI/locator message:** **IS present in the raw WhatsApp export** on disk (`02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Nilesh.txt` lines 24–26, `14/12/26, 1:04–1:05 pm`, `sha256: dbc24b52072358bdd804efe619677c4a7e32512b73c4786ebc0aa21701b14deb`). The earlier `2026-12-21_SOURCE_TO_REQUIREMENT_LEDGER.md` incorrectly labelled it "owner-attested only". By contrast, **Nilesh's 20 Dec 20:23 hosting message IS NOT in any raw export on disk** and remains **owner-attested only**.
> 3. **Nilesh's 14-attribute `List of attributes.docx`:** **EXISTS on disk in three identical copies** (7,349 B, `sha256: 9faefc2e4145e1dcff34918689bdf1a1d8ff9bb098912ee56cefe53599c75e2a`): inside `contract ocr-20261211T083400Z-1-001.zip` (38,644,302 B) and extracted at `ZEE/contract_ocr/samples/List of attributes.docx` and `ZEE/contract_ocr/verification_tmp/samples/List of attributes.docx`.

---

## 1. Seven Team A/B Audio Recordings — Hash & Transcript Reconciliation (Check 1)

All seven recordings listed in File 04 §1.1 exist in `02_memory/sources/recordings/`, have been duration-probed with `ffprobe`, match their quarantine/backup/Downloads duplicates **100% by SHA-256**, and have existing transcripts on disk.

| # | Date | Canonical Audio Path (relative to CP) | Bytes | Duration (s) | Audio SHA-256 | Duplicate Resolution (SHA-256 Verified) | Transcript / JSON Path(s) & Bytes / SHA-256 |
|---|---|---|---:|---:|---|---|---|
| 1 | 2026-12-14 | `02_memory/sources/recordings/2026-12-14/Vinay Gahlot(00917976828201)_20261214114756.mp3` | 3,402,816 | 850.704 | `bb213ee56ddeeec586009e3f618dff45f09030fc8dc9e502f3f2da68b73d5140` | EXACT_MATCH: `downloads_migration_quarantine/2026-12-18_1423/calls/Vinay Gahlot(00917976828201)_20261214114756.mp3` | `vinay_20261214_1147_transcript.txt` (9,599 B, `b5c2c599b4f8e6749c87c4b9526d4f7d4b3029de22123941debe1cfedc09f1ae`) |
| 2 | 2026-12-14 | `02_memory/sources/recordings/2026-12-14/Nilesh(08290290059)_20261214125211.mp3` | 2,338,560 | 584.640 | `8b0ab80337e52753d824d177e844ffdedd78ba2ff3071953df166a7aa5d04a86` | EXACT_MATCH: `downloads_migration_quarantine/2026-12-18_1423/calls/Nilesh(08290290059)_20261214125211.mp3` | `nilesh_20261214_1252_transcript.txt` (7,995 B, `0ee7c38e4d6161aa024a24a8f6437a52a06ef517cf4c3d69207ebff8eaacb01c`) |
| 3 | 2026-12-15 | `02_memory/sources/recordings/2026-12-15/Vinay Gahlot(07976828201)_20261215221425.mp3` | 2,094,528 | 523.632 | `b5985702065cf77ecc7fd6c60bfcb7d620bf0e1d3555361d3eaa0e22cb191618` | EXACT_MATCH: `downloads_migration_quarantine/2026-12-18_1423/calls/Vinay Gahlot(07976828201)_20261215221425.mp3` | `vinay_20261215_2214_transcript.txt` (13,632 B, `acd82057e82acb4b8158216264470549ddd3765f0a322800a6833174ad5432be`); canonical copy `transcripts/_canonical/Vinay_Gahlot_07976828201__20261215221425.txt` (byte-identical) |
| 4 | 2026-12-16 | `02_memory/sources/recordings/2026-12-16/Vinay_Gahlot_20261216_132842.mp3` | 469,920 | 117.480 | `9cd2eb21245cf63dadc38e910d1228f5b6ea80e7db4eaf3c971f702dbefafa51` | EXACT_MATCH: `.mp3.backup` (same dir) + `downloads_migration_quarantine/2026-12-18_1423/calls/Vinay Gahlot(00917976828201)_20261216132842.mp3` | `Vinay_Gahlot_20261216_132842_transcript.json` (27,213 B, `e0aeae327682772c92997f42772416f241cba7f66029a17d486075cc6f936a52`) |
| 5 | 2026-12-17 | `02_memory/sources/recordings/2026-12-17/Vinay Gahlot(00917976828201)_20261217113553.mp3` | 962,496 | 240.624 | `3c9073443fd0c2db3617cbeae099c0b8805e42be4d990b12a03415175c8d7da1` | EXACT_MATCH: `downloads_migration_quarantine/2026-12-18_1423/calls/Vinay Gahlot(00917976828201)_20261217113553.mp3` | `vinay_20261217_1135_transcript.txt` (4,362 B, `e7fe3b9d9ebb0a31032cec67da4487ee2beee88d8df32723565c804a854bed31`); `vinay_20261217_1135_transcript.json` (9,153 B, `b87a728b58dbf5979e1d559dc2e3f7d30c8b5d24b2b119d4740c0ddd36988ae7`) |
| 6 | 2026-12-17 | `02_memory/sources/recordings/2026-12-17/Nilesh(00918290290059)_20261217175322.mp3` | 729,696 | 182.424 | `2dbdfb956aaaa7516d9e28b8523d47964a3b8a297339efe92f103a26197c5e1b` | EXACT_MATCH: `downloads_migration_quarantine/2026-12-18_1423/calls/Nilesh(00918290290059)_20261217175322 (1).mp3` | `nilesh_20261217_175322_transcript.txt` (4,412 B, `c0764ce28344a74ad173aa2220530731a70a6fd0ba969a6d30b0b29fcbe4765c`); `nilesh_20261217_175322_transcript.json` (11,177 B, `e875fb08bc62d309c86301258c39886d739a6e8247c95964e560ace3cf380711`) |
| 7 | 2026-12-20 | `02_memory/sources/recordings/2026-12-20/Vinay Gahlot(00917976828201)_20261220200429.mp3` | 2,364,768 | 591.192 | `4f6e8835de29811a3a29152b04dfb148425ae08065cf8b054adf25e90a209268` | EXACT_MATCH: `/Users/srujansai/Downloads/Vinay Gahlot(00917976828201)_20261220200429.mp3` | `vinay_20261220_2004_transcript.txt` (6,748 B, `f4ee1f39b33b8a5b5dcf28b4757dbdb3a35847af53b101e9bf657b4c261e05cf`); `vinay_20261220_2004_transcript_segments.json` (12,985 B, `d4023afbc16aabd93c6226c90e1420030c00df1317efd2d59becfe50d0c28e1a`, **110 segments**, `0.53s–588.18s` / `591.192s`) |

**Re-transcription verdict:** **0 of 7** calls need re-transcription. Every recording is hash-verified with a complete on-disk transcript.

---

## 2. Post-14-Dec Audio Sweep (Check 2)

Scanned directories:
- `02_memory/sources/recordings/`
- `02_memory/sources/downloads_migration_quarantine/`
- `02_memory/sources/audio/`
- `/Users/srujansai/Downloads/`
- `/Users/srujansai/Desktop/ZEE/` (only test `.wav` fixtures inside `.venvs/`)

**Result:** **ZERO** additional post-14-Dec Team A/B audio recordings beyond the 7 unique hashes listed in §1.

---

## 3. WhatsApp Exports Reconciliation (Check 3)

| Export File (relative to CP) | Bytes | SHA-256 | Lines | Last Message Timestamp | Contains 14 Dec UI/Locator? | Contains 20 Dec 20:23 Host Msg? |
|---|---:|---|---:|---|---|---|
| `02_memory/sources/whatsapp/2026-12-15/WhatsApp Chat with Nilesh.zip` | 4,952 | `c614e98c03420bb527d7e52d2164db4346892d3d38f3dc66d60c778db92f497f` | — | — | (inner `.txt` below) | — |
| `02_memory/sources/whatsapp/2026-12-15/WhatsApp Chat with Nilesh.txt` | 12,741 | `dbc24b52072358bdd804efe619677c4a7e32512b73c4786ebc0aa21701b14deb` | 152 | `15/12/26, 6:10 pm` | **YES** (L24–L26) | **NO** |
| `02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Nilesh.zip` | 4,952 | `002a4abe127b68cd6785687bb448622e64e48a66b1b1c525db334301623573eb` | — | — | (inner `.txt` below) | — |
| `02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Nilesh.txt` | 12,741 | `dbc24b52072358bdd804efe619677c4a7e32512b73c4786ebc0aa21701b14deb` | 152 | `15/12/26, 6:10 pm` | **YES** (L24–L26) | **NO** |
| `02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Nilesh_reupload_1831.zip` | 4,952 | `f92439382ba468c96276d4147538b42e34b354d093045f884afa89fbbb544030` | — | — | (matches quarantine zip) | — |
| `02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Nilesh_reupload_1831.txt` | 12,741 | `dbc24b52072358bdd804efe619677c4a7e32512b73c4786ebc0aa21701b14deb` | 152 | `15/12/26, 6:10 pm` | **YES** (L24–L26) | **NO** |
| `02_memory/sources/whatsapp/2026-12-15/WhatsApp Chat with Vinay Gahlot (1).zip` | 7,065,804 | `40a9f95177ab395cef1cb6b08247d4b77fcd84cf4ab9eca0d8762f7deef65095` | — | — | — | — |
| `02_memory/sources/whatsapp/2026-12-15/WhatsApp Chat with Vinay Gahlot.txt` | 117,249 | `f13ff5177718f72de4c885440a79edc80a069b903bf0274c0514055242598b5f` | 1,567 | `15/12/26, 10:28 pm` | NO | NO |
| `02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Vinay Gahlot.zip` | 7,068,584 | `403e2cf236fbb65143a2a21329f544ca5beb8239e5858ee391b04ead1f735d22` | — | — | — | — |
| `02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Vinay Gahlot.txt` | 119,154 | `b7b1e610cd0901daebc686b5846603be06d8391af255cb1721ae8f876eb72a5a` | 1,599 | `17/12/26, 11:35 am` | NO | NO |
| `02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Vinay Gahlot_reupload_1831.zip` | 7,068,649 | `8a1783dab1ca30532b2af6ccf92e0447b9a5247801e1638edc332a3fede77288` | — | — | (matches quarantine zip) | — |
| `02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Vinay Gahlot_reupload_1831.txt` | 119,427 | `592b9771d6e4c2f0f13575b31d2c4d669cc2580cc67fa7310f3569cd997f267c` | 1,604 | `17/12/26, 6:07 pm` | NO | NO |
| `02_memory/sources/whatsapp/2026-12-18/vinay_reupload_2209/WhatsApp Chat with Vinay Gahlot.zip` | 7,069,022 | `73016840b0f3e756efa30ecf6cb3bde47c52a6dc71408138a6c0e1ca80bd3cd8` | — | — | — | — |
| `02_memory/sources/whatsapp/2026-12-18/vinay_reupload_2209/WhatsApp Chat with Vinay Gahlot.txt` | 120,865 | `a533e40df619d384f6cb0727bc492b8640a2e7dba9772cbac5be1fc55cf964ec` | 1,626 | `18/12/26, 10:05 pm` | NO | NO |

### Verbatim Provenance of the Two Key Nilesh Messages
1. **14 Dec UI/locator message (`NILESH_VERBATIM`, raw export verified):**
   - Source: `02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Nilesh.txt:24-26` (identical in `2026-12-15` and `reupload_1831`)
   - Text:
     - `14/12/26, 1:04 pm - Nilesh: dont focus on ui part because we will do it later.`
     - `14/12/26, 1:05 pm - Nilesh: for now just remembed that once contract is uploaded we should see the attributes and its values extracted`
     - `14/12/26, 1:05 pm - Nilesh: and from where it is extracted like it should point to the exact location of pdf on right side of screen`
2. **20 Dec 20:23 hosting message (`OWNER_DIRECTIVE` / owner-attested only — NOT in raw export):**
   - Source: `02_memory/sources/owner_directives/2026-12-21/theme_a_theme_b_final_protocols/04_SOURCE_AND_STATUS_LEDGER_2026-12-21.md:29`
   - Quoted text: `“Please host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually”`
   - Status: No Nilesh WhatsApp export after `15/12/26, 6:10 pm` exists on disk.

---

## 4. `List of attributes.docx`, Technical ZIPs, and Charts (Check 4)

### 4.1 `List of attributes.docx` — Hash & Exact 14 Stakeholder Labels
- **Archive origin:** `02_memory/sources/project_reference/2026-12-14/contract ocr-20261211T083400Z-1-001.zip` (38,644,302 B, `sha256: d6deca9c1c18fddc8f9d44dd28282ecead0237a58bf4331cab04eb2ef445ff3a`, 15 members: 1 `List of attributes.docx` + 14 PDFs = 12 unique contracts + 2 exact duplicates: `Dubuzz Event - REV_Executed (1).pdf` and `Etisalat _ Final_2-compressed_Final (1).pdf`).
- **Extracted copies (all 3 identical, 7,349 B, `sha256: 9faefc2e4145e1dcff34918689bdf1a1d8ff9bb098912ee56cefe53599c75e2a`):**
  1. Zip member `contract ocr/List of attributes.docx`
  2. `/Users/srujansai/Desktop/ZEE/contract_ocr/samples/List of attributes.docx`
  3. `/Users/srujansai/Desktop/ZEE/contract_ocr/verification_tmp/samples/List of attributes.docx`
- **Verbatim 14 paragraphs inside `word/document.xml`:**
  1. `Term of the Agreement`
  2. `Territory`
  3. `excluded territory`
  4. `Permitted Languages`
  5. `License Fees and Payment Tranches`
  6. `Dubbing Rights`
  7. `Sub-titling Rights`
  8. `Exclusivity`
  9. `Holback` *(sic — stakeholder spelling)*
  10. `Excluded Rights`
  11. `Specific Restrictions`
  12. `Kind of Licensed Rights`
  13. `Name of the Sub-Licensee`
  14. `Name and link of YT Channels incase of YT deals`

### 4.2 Handoff / Nilesh-related ZIPs on Disk
- `/Users/srujansai/Desktop/ZEE/handoff_nilesh_2026-12-17/NILESH_SHARE_2026-12-17.zip` (735,230 B, `sha256: a8f7675f0dd2996b74232fe0f472a2216951cc2b92d276a479fd8fa2eb999572`) — **outbound share**, not an inbound Nilesh code ZIP.
- `/Users/srujansai/Desktop/ZEE/handoff_nilesh_2026-12-17/THEME_A_FOR_NILESH_2026-12-17.zip` (29,788 B, `sha256: b1b8de4e4395abb17224edb24f473edf51a1f2aa2a26f1e783e8d4e016a11db8`) — **outbound share**.
- `/Users/srujansai/Desktop/ZEE/handoff_nilesh_2026-12-17/THEME_B_FOR_NILESH_2026-12-17.zip` (704,461 B, `sha256: 8f30a3ce8ab55f1004ab40fea7782a4ce2db9e68fcf2c7de246ccb51473f0fc8`) — **outbound share**.
- `/Users/srujansai/Desktop/VS R&D CP/02_memory/sources/whatsapp/2026-12-14/overnight_ingest/nilesh_original.zip` (3,071 B, `sha256: dab3c143efc7d5bb50193a4fa4c829ca06460b8c2dba59002e224f057688b8c9`) — earlier small Nilesh WhatsApp export.
- **No separate inbound Nilesh technical/source code ZIP** exists in `CP`, `ZEE`, or `~/Downloads/`.

### 4.3 Charts & Screenshots (Privacy Boundary Enforced)
- `IMG-20261215-WA0002.jpg` through `IMG-20261215-WA0006.jpg`: **NOT found** in `CP`, `~/Downloads/`, or `ZEE`. Per hard rule and `06_reports/2026-12-18_DOWNLOADS_MAP.md`, `/Users/srujansai/Desktop/Med Dataset` was **never opened or inspected** and no medical prescription image was opened.
- No post-14-Dec Theme A/B chart set exists on disk beyond the older UI verification screenshot `/Users/srujansai/Desktop/ZEE/contract_ui_verification_patched.png` (568,788 B, `sha256: 819d8110271ccf54c5a8ddea0252ac32e4aea18a045347cd2a4605ab6f2c1986`, mtime `2026-12-16 02:45`).

---

## 5. Source Coverage Table & 9-Tag Requirement Matrix (Check 5)

Tags used strictly per File 04 §5: `VINAY_VERBATIM`, `NILESH_VERBATIM`, `OWNER_DIRECTIVE`, `OBSERVED_ARTIFACT`, `MEASURED_RESULT`, `HISTORICAL_STATUS`, `INFERENCE`, `HYPOTHESIS`, `UNKNOWN`.

| Source / Date / SHA-256 | Project / Theme | State | Authoritative Statement | Locator (timestamp/page/line) | Resulting Requirement | Owner | Implemented / Tested Status | Tag |
|---|---|---|---|---|---|---|---|---|
| `WhatsApp Chat with Nilesh.txt` (14 Dec 2026, `dbc24b52...`) | Theme A | Raw export verified | Upload contract → show extracted attributes + values + exact PDF location on right side; defer UI polish | L24–L26 (`14/12/26, 1:04–1:05 pm`) | Functional extraction + right-side exact PDF locator; minimal UI only | Nilesh | `IN_PROGRESS` (`A-ENGINE` + `A-UI` active under `theme_a_product/`) | `NILESH_VERBATIM` |
| `contract ocr-20261211T083400Z-1-001.zip` → `List of attributes.docx` (`9faefc2e...`) | Theme A | Verified on disk (3 identical copies) | Exact 14-attribute list (`Term of the Agreement` … `Name and link of YT Channels incase of YT deals`) | `word/document.xml` P1–P14 | Canonical 14-field stakeholder schema | Nilesh | `OBSERVED_ARTIFACT` (`schema.py` reproduces verbatim) | `OBSERVED_ARTIFACT` |
| `vinay_20261220_2004_transcript_segments.json` (`d4023afb...`) | Theme A | Local ASR verified (110 segs) | Structured table with yes/no indicator + supporting reference per row for human verification | `seg103–107` | Verification table with yes/no + per-row reference | Vinay (inferred, single-stream ASR) | `IN_PROGRESS` (mapped to `A-UI` + `A-ENGINE`) | `VINAY_VERBATIM` (speaker inferred) |
| `vinay_20261220_2004_transcript_segments.json` (`d4023afb...`) | Theme A | Local ASR verified | Spoken remark mentioning `"crossed the 90 percent"` / `"making it 95"` | `seg081–085` | **NOT a metric.** Never report as achieved accuracy | Unverified spoken remark | Excluded as accuracy claim | `UNKNOWN` (no denominator/corpus) |
| `WhatsApp Chat with Vinay Gahlot.txt` (18 Dec 2026, `a533e40d...`) | Theme A | Raw export verified | Shared `OpenContracts` GitHub URL + ContextGem/LexNLP descriptions | L1605–L1608 (`17 Dec 11:09 pm`, `18 Dec 1:13 am`) | Reference ideas only; no external LLM call authorized | Vinay | LexNLP local probe done; ContextGem not authorized for external LLM | `VINAY_VERBATIM` |
| Protocol File 04 (`a1fe6c59...`) | Theme B | Owner-attested only (absent from raw WA exports) | Host Video RAG on VaultStack PC with frontend for Vinay's manual test | File 04 §1.2 L29 | VaultStack PC backend + frontend live and health-verified | Nilesh (via owner) | PC process `vaultstackai-8102-20261221T061351Z-3239419` running `theme-b-hosting/1.1` with `frontend.present: true` (`L1_RETURN_2026-12-21.json`); Vinay external access path pending owner decision | `OWNER_DIRECTIVE` |
| `vinay_20261220_2004_transcript_segments.json` (`d4023afb...`) | Theme B | Local ASR verified | Demo target `"tomorrow evening"` (21 Dec evening) on Vinay's system; retrieve speed asked | `seg031`, `seg046–050`, `seg061–070` | 21 Dec evening demo gate; measure p50/p95 latency; preserve working baseline | Vinay (inferred, single-stream ASR) | `IN_PROGRESS` (fresh latency + regression pending in Theme B wave3) | `VINAY_VERBATIM` (speaker inferred) |
| `vinay_20261220_2004_transcript_segments.json` (`d4023afb...`) | Portfolio / A & B | Local ASR verified | Keep separate developer implementations separate; share updates, do not silently overwrite | `seg070–072` | No edits/overwrites to Nilesh-side zips or tracks | Vinay + Srujan (inferred) | Enforced across L2/L1 packets | `INFERENCE` |
| `vinay_20261220_2004_transcript_segments.json` (`d4023afb...`) | MED-RX-05 | Local ASR verified | Prescription task is lower priority than Theme A/B | `seg085–086` | Keep RX-05 paused/separate during A/B sprint | Vinay (inferred) | Enforced | `OWNER_DIRECTIVE` |
| `theme_a_product/L1_RETURN_2026-12-21.json` & `theme_b_hosting/L1_RETURN_2026-12-21.json` | A & B | Live on disk | Historical 16 Dec baseline (`131/168 FOUND`, `42/42` scanned; Theme B `1.0/1.0/1.0` video / `0.1429/0.7143/0.30` timestamp NO-GO) vs 21 Dec live state | File 04 §2; L1 return JSONs | Do not conflate historical 16 Dec pass with 21 Dec live release | L2 / L1 | Theme A `IN_PROGRESS`; Theme B criterion 1 `PASS` (verified via tunnel 13:14 IST) | `HISTORICAL_STATUS` / `MEASURED_RESULT` |

---

## 6. Resolution of File 04 §4 Eight Unknowns (Check 6)

1. **Verified full transcript for 20 Dec Vinay recording?** **CLOSED — YES.** Located at `02_memory/sources/recordings/2026-12-20/vinay_20261220_2004_transcript.txt` (6,748 B, `sha256: f4ee1f39b33b8a5b5dcf28b4757dbdb3a35847af53b101e9bf657b4c261e05cf`) + `vinay_20261220_2004_transcript_segments.json` (12,985 B, `sha256: d4023afbc16aabd93c6226c90e1420030c00df1317efd2d59becfe50d0c28e1a`, 110 segments, `0.53s–588.18s` of `591.192s`). `audio_sha256` matches both CP and `~/Downloads/` MP3 (`4f6e8835de29811a3a29152b04dfb148425ae08065cf8b054adf25e90a209268`).
2. **Other post-14-Dec Team A/B calls beyond the 7?** **CLOSED — NO.** Zero additional post-14-Dec audio recordings exist in `recordings/`, `downloads_migration_quarantine/`, `audio/`, `~/Downloads/`, or `ZEE/`.
3. **Authoritative Theme A attribute schema version and location?** **CLOSED.** Verbatim 14-attribute stakeholder list is `List of attributes.docx` (`sha256: 9faefc2e4145e1dcff34918689bdf1a1d8ff9bb098912ee56cefe53599c75e2a`, inside `contract ocr-20261211T083400Z-1-001.zip` and `ZEE/contract_ocr/samples/`). Active code schema is `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/product/contract_extractor/schema.py` (frozen `STATES`: `FOUND`, `NOT_PRESENT`, `NOT_FOUND_IN_DOCUMENT`, `AMBIGUOUS`, `NEEDS_REVIEW`).
4. **Does current Theme A build implement exact right-side PDF source location/highlighting in intended runtime?** **OPEN / IN_PROGRESS.** Per `theme_a_product/L1_RETURN_UI_2026-12-21.json` (13:38 IST) and `L1_RETURN_2026-12-21.json` (11:42 IST), `frontend/` and `docs/` are still empty/stubbed and `A-ENGINE` + `A-UI` are actively executing. No local Theme A server process is currently running.
5. **Current Theme B repository commit, media/index state, process, and timestamp benchmark?** **PARTIALLY CLOSED.** `/Users/srujansai/Desktop/ZEE/video_finder` is **NOT a git repo** (`NOT_A_GIT_REPO`). Index hash on PC: `d6b0aa45c75ad764acff36e2841cb19573c46d0e749c1a1b83dece7aae8a6313` (180 frames + 3 transcripts, read-only). PC process `pid 3239419`, `run_id: vaultstackai-8102-20261221T061351Z-3239419`, `version: theme-b-hosting/1.1`, `frontend.present: true`. Fresh regression & timestamp benchmark on deployed build `bcb21a57` are **PENDING** in wave3 (`L1_RETURN_2026-12-21.json` criterion 2 & 6).
6. **Is Video RAG actually deployed on VaultStack PC with frontend/backend and reachable for Vinay's manual test?** **PARTIALLY CLOSED.** Deployed & L2-verified via SSH tunnel at 13:14 IST (`GET /` HTTP 200, 546 B `text/html`, bound `127.0.0.1` + `100.105.243.101`). **Vinay's own-machine access path does NOT exist yet** — reserved owner decision (Tailscale invite vs port open vs LAN bridge).
7. **Are newer Vinay/Nilesh charts available in the working project?** **CLOSED — UNKNOWN / ABSENT.** No post-14-Dec Theme A/B chart set exists on disk (`IMG-20261215-WA0002..6.jpg` not present in CP/Downloads/ZEE; `Med Dataset` untouched/unopened). Only older screenshot `/Users/srujansai/Desktop/ZEE/contract_ui_verification_patched.png` (2026-12-16) exists.
8. **Latest open bugs, owners, and rerun proof?** **ACTIVE.**
   - Theme A: E1–E11 mid-batch reconciliation (`A-ENGINE`), `tests/` empty (`A-ENGINE`), `frontend/` + right-side PDF highlight viewer (`A-UI`), state-vocabulary unification (`A-ENGINE`).
   - Theme B: Fresh regression/latency/ablation against deployed build `bcb21a57` (`Theme B L1`, after eval worker `caf7b4d2` died 12:45 IST); Vinay external access path (Owner decision).

---

## 7. Speaker Attribution & Unverified-Claim Boundaries

- **Single-stream ASR limitation:** `vinay_20261220_2004_transcript_segments.json` (`faster-whisper large-v3 int8 cpu`) has **no speaker diarization**. Every speaker label attributed to Vinay or Srujan in §5 is **inferred** from context, not acoustically verified.
- **Spoken "90 percent" remark (`seg081–085`):** Has no defined corpus, denominator, metric, or grading protocol. **Never** report it as measured accuracy.
- **Privacy boundary:** `/Users/srujansai/Desktop/Med Dataset` and medical prescription images (`IMG-20261215-WA0002..6.jpg`) were **never opened, read, copied, or transcribed**.
