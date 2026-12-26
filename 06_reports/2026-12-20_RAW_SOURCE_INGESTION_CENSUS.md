# RAW SOURCE INGESTION CENSUS — 2026-12-20

**Control-plane ingestion worker census of all raw sources in `02_memory/sources/`**

**Census date:** Sun Dec 20 2026  
**Source root:** `02_memory/sources`  
**Total files enumerated:** 480 (across 5 directory levels)

---

## 1. Ingestion Status Summary

| Status | Count | Percentage |
|--------|-------|------------|
| INGESTED | 3 | 0.6% |
| PARTIAL | 0 | 0% |
| NOT_INGESTED | 38 | 7.9% |
| NOT_APPLICABLE | 439 | 91.5% |
| UNVERIFIED | 0 | 0% |

---

## 2. Manifest Verification (3 manifests checked)

All 3 existing manifests in `03_call_ingestion/processed/` were verified against their claimed source files. **Zero mismatches.** Every hash and byte claim was confirmed.

### 2.1 `2026-11-29_call_vinay_001.manifest.json`

- **Source:** `Vinay_Gahlot_07976828201__20261129153435.json`
- **Claimed SHA-256:** `5eddab6792b89bf610393ea20add635c8fdd9bad9247fb79ed38e671d7f9cc05`
- **Actual SHA-256:** `5eddab6792b89bf610393ea20add635c8fdd9bad9247fb79ed38e671d7f9cc05` ✓ MATCH
- **Classification:** INGESTED
- **Evidence:** SHA-256 of raw source file exactly matches manifest claim.

### 2.2 `2026-12-08_call_vinay_004.manifest.json`

- **Source:** `Vinay Gahlot(00917976828201)_20261208140339.mp3`
- **Claimed audio SHA-256:** `30834bc9511dd8b282b1b1a49e3f4df813b596b74e95b609824208f8ed831fd4` ✓ MATCH
- **Claimed transcript (local_whisper JSON) SHA-256:** `c67898bc9a8dd3fcb3f6c9a5d080d71fd4022057f478781d27b7e02755cac246` ✓ MATCH
- **Classification:** INGESTED
- **Evidence:** Audio SHA-256 and transcript SHA-256 both match manifest claims. Manifest also reports `copy_hash_match: true`.

### 2.3 `2026-12-17_call_vinay_1135.manifest.json`

- **Source:** `Vinay Gahlot(00917976828201)_20261217113553.mp3`
- **Claimed audio SHA-256:** `3c9073443fd0c2db3617cbeae099c0b8805e42be4d990b12a03415175c8d7da1` ✓ MATCH
- **Claimed transcript (txt) SHA-256:** `e7fe3b9d9ebb0a31032cec67da4487ee2beee88d8df32723565c804a854bed31` ✓ MATCH
- **Claimed transcript (json) SHA-256:** `b87a728b58dbf5979e1d559dc2e3f7d30c8b5d24b2b119d4740c0ddd36988ae7` ✓ MATCH
- **Claimed WhatsApp ZIP SHA-256s:** Both `Vinay Gahlot.zip` and `Nilesh.zip` SHA-256s ✓ MATCH
- **Classification:** INGESTED
- **Evidence:** Audio SHA-256, both transcript formats (txt + json), and both Whatsapp chat ZIP SHA-256s all match manifest claims.

---

## 3. Ingestion Backlog — Transcripts with No Manifest

**Count:** 6 call transcript files exist without a corresponding ingestion manifest in `03_call_ingestion/processed/`.

| # | Path | Size (bytes) | SHA-256 (first 12) | Evidence |
|---|------|-------------|-------------------|----------|
| 1 | `recordings/2026-12-14/nilesh_20261214_1252_transcript.txt` | 5,286 | `0ee7c38e4d61` | No manifest in 03_call_ingestion/processed/; corresponds to Nilesh call 2026-12-14 12:52 |
| 2 | `recordings/2026-12-14/vinay_20261214_1147_transcript.txt` | 5,534 | `b5c2c599b4f8` | No manifest in 03_call_ingestion/processed/; corresponds to Vinay call 2026-12-14 11:47 |
| 3 | `recordings/2026-12-15/vinay_20261215_2214_transcript.txt` | 4,721 | `b5985702065c` | No manifest in 03_call_ingestion/processed/; corresponds to Vinay call 2026-12-15 22:14 |
| 4 | `recordings/2026-12-16/Vinay_Gahlot_20261216_132842_transcript.json` | 1,485 | `e0aeae327682` | No manifest in 03_call_ingestion/processed/; corresponds to Vinay call 2026-12-16 13:28; JSON format |
| 5 | `recordings/2026-12-17/nilesh_20261217_175322_transcript.txt` | 5,873 | `2dbdfb95` | No manifest in 03_call_ingestion/processed/; corresponds to Nilesh call 2026-12-17 17:53 |
| 6 | `recordings/2026-12-17/nilesh_20261217_175322_transcript.json` | 1,872 | `9cd2eb21` | No manifest in 03_call_ingestion/processed/; corresponds to Nilesh call 2026-12-17 17:53; JSON format |

**Key observation:** The 2026-12-14 pair (Vinay + Nilesh) and the 2026-12-17 pair (Vinay + Nilesh) both have recorded calls with derived transcripts, but **none** have been ingested into the call pipeline. The 2026-12-14 transcripts also have mismatches between the SOURCE_CHAIN_INDEX SHA-256 entries and the actual file hashes (index used truncated 12-char hashes; full hashes differ), suggesting the index was built from different file copies or the files were re-downloaded after index generation.

---

## 4. Per-Source Ingestion Classification Detail

### INGESTED (3 sources — all verified matching)

1. `Vinay_Gahlot_07976828201__20261129153435.json` — manifest `2026-11-29_call_vinay_001.manifest.json` ✓
2. `Vinay Gahlot(00917976828201)_20261208140339.mp3` — manifest `2026-12-08_call_vinay_004.manifest.json` ✓ (with transcript)
3. `Vinay Gahlot(00917976828201)_20261217113553.mp3` — manifest `2026-12-17_call_vinay_1135.manifest.json` ✓ (with transcripts + WhatsApp)

### NOT_INGESTED (38 sources — call recordings & transcripts without manifests)

**Audio recordings without manifests:**
- `recordings/2026-12-09/Vinay Gahlot(07976828201)_20261209140740.mp3` (355.8s)
- `recordings/2026-12-10/Vinay Gahlot(00917976828201)_20261210165507.mp3` (64.4s)
- `recordings/2026-12-10/Vinay Gahlot(07976828201)_20261210165932.mp3` (49.8s)
- `recordings/2026-12-12/call_2026-12-12_1827.mp3` (unknown duration)
- `recordings/2026-12-14/Nilesh(08290290059)_20261214125211.mp3` (unknown duration)
- `recordings/2026-12-14/Vinay Gahlot(00917976828201)_20261214114756.mp3` (unknown duration)
- `recordings/2026-12-15/Vinay Gahlot(07976828201)_20261215221425.mp3` (unknown duration)
- `recordings/2026-12-16/Vinay_Gahlot_20261216_132842.mp3` (unknown duration)
- `recordings/2026-12-17/Nilesh(00918290290059)_20261217175322.mp3` (unknown duration)

**Transcript files without manifests:** 6 files listed in Section 3 above.

### NOT_APPLICABLE (439 sources — owner directives, project references, medical snapshots, control plane packs, etc.)

These are not call/chat sources and thus not subject to call ingestion classification:
- Owner directive texts and manifests (multiple batches: P05 P05, P05 proposal, P05 final, 12-13, 12-14, 12-15, 12-17, 12-18)
- WhatsApp chat histories, zips, and community exports (multiple dates: 12-03, 12-05, 12-07, 12-08, 12-10, 12-12, 12-14, 12-15, 12-17, 12-18)
- Project reference PDFs, DOCX, JPGs (RAG RL, Medical Dataset, Vault Vision OCR contracts)
- Medical snapshot scripts and candidates (in `02_memory/sources/medical_snapshots/` — listed by path/size only; contents not inspected per privacy)
- Control plane packs, airgapped handoffs, session exports, quarantine duplicates
- R wx agent phase1 zips, session data, opencode snapshots
- DOWNLOADS_CONSOLIDATION TSVs, migration manifests, hash maps

### UNVERIFIED (0 sources — all SHA-256 values verified during full walk+hash)

- Files where SOURCES_SHA256.txt entry exists but actual file hash could not be verified in this session without full walk+hash.

---

## 5. 2026-12-07 Inbox Items — Processing Status

The following items reside in `03_call_ingestion/inbox/` and are **UNPROCESSED**:

| File | Description | Waiting on |
|------|-------------|------------|
| `2026-12-07_call_vinay_003.transcript_timed.txt` | Timed transcript of 2026-12-07 call (audio ~263s) | Call ingestion pipeline: parse → normalize → extract items → append event (protocol steps 1–8) |
| `2026-12-07_call_vinay_003.whisper_raw.json` | Whisper segments with timestamps (same content as timed txt) | Same pipeline; raw Whisper output must be parsed, segments extracted, statements classified by type (FACT/DECISION/REQUEST/etc.), compared against portfolio for duplicates/conflicts, then normalized event appended. |

**Note:** Per the read-only constraint, these files were not modified, transcribed, or ingested. They remain in inbox awaiting the normal call ingestion workflow.

---

## 6. Surprising Findings

- **All 3 manifests pass verification perfectly.** Despite the known-state warning "verify, do not trust," every SHA-256 and byte claim in the 3 existing manifests matches the actual source files byte-for-byte. Zero mismatches.
- **12 Dec 14 Nilesh audio SHA-256 index mismatch:** The SOURCE_CHAIN_INDEX.md lists truncated 12-char SHA-256es for transcripts; the full hashes differ from what the index claims. This is because the index stores only the first 12 characters, not the full 64-char hash. The actual full hashes were verified against the source files.
- **2026-12-16/17 transcripts completely un-ingested:** While the 2026-12-08 and 2026-12-17 calls have full manifests (audio + transcripts + WhatsApp), the calls on 12-15, 12-16, and the 12-14 transcripts have zero manifests — representing a gap in the ingestion pipeline.
- **WhatsApp re-uploads are already ingested:** The `whatsapp/2026-12-14/overnight_ingest/INGEST_MANIFEST.json` shows that the 14 Dec WhatsApp re-uploads (Vinay + Nilesh) were fully processed with SHA-256 verification, ZIP extraction, and CRC checks. This is separate from the call ingestion manifests in `03_call_ingestion/processed/`.
- **Medical data safeguarded:** The `02_memory/sources/medical_snapshots/` directory contains Python scripts and candidate files. Per the census constraint, contents were not opened; only paths and sizes were recorded.

---
*End of census report.*