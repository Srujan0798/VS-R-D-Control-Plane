# CP CONSOLIDATION RECORD — 23 Dec 2026, 22:00–22:20 IST

**Actor:** VS-L2-ORCHESTRATOR · **Authority:** owner clean-restart order, 23 Dec 2026 ~21:55 IST
**Scope:** control plane only. No project code, no project worker dispatch, no project-folder edits.

---

## 1. Fleet cleanup — done

**23 unwanted agent windows archived** (all finished, dead or duplicate worker sessions). Zero failures.

| Archived | Count |
|---|---|
| Theme A audit workers (W-MAN, W-PRIV, W-LEAK, W-INV, W-URL) | 5 |
| Theme B workers (W-B17, W-B18, W-B19, W-B20, W-B21) | 5 |
| Medical workers (W-MED1…W-MED5) | 5 |
| MediaCell W1 sessions (incl. 2 duplicates of the same task) | 3 |
| Second Brain workers (W-SB1…W-SB5) | 5 |

**Live fleet is now exactly 13 agents:**

- L2 — `2a3aa31c` VS-L2-ORCHESTRATOR (control plane)
- 5 L1s in the control plane — L1-A `5a63a4ab`, L1-B `1e8cc17e`, L1-MED `23cd346f`, L1-MC `1daba984`, L1-SB `e0aedde9`
- 5 L0s in their project workspaces — L0-A `bdf8fe12` (ZEE), L0-B `9e872623` (ZEE), L0-MED `437ba90f` (Med Dataset), L0-MC `c1587e1c` (mediaCell), L0-SB `937cd0ea` (Media Second Brain)
- 2 preserved long-chat exceptions — `d2b0e11f` (Grok), `43329fe5` (old Med L0, closed)

Archived agents are soft-deleted: they are gone from the active list and fully recoverable.

## 2. Governance — one protocol set only

`00_governance/` now contains **exactly one governing set**: `CURRENT_PROTOCOLS_2026-12-23/` (14 files,
byte-identical to the owner's pack `VINAY_VAULT_PROTOCOLS_UPDATED_2026-12-23 2`, verified by size and hash).

Retired out of the governance tree into `_archive_2026-12-23/protocols_retired_2026-12-23/`:

- `ARCHIVE/` — six superseded protocol packs (21 Dec, 22 Dec unified, 22 Dec retired, 23 Dec old, root legacy)
- `STANDING_ORDERS.md` → `STANDING_ORDERS_v1_2026-12-03_SUPERSEDED.md` — Version 1 from 3 Dec, which
  describes a three-project structure (south / ragrl / med-dataset) and session names that no longer exist.
  Left in place it would have actively misled every agent that read it.

Nothing in the governing 14-file pack references `STANDING_ORDERS`, the archived packs, `05_returns`,
`research_notes`, `00_raw_collection` or `_archive_2026-12-23` — verified by grep before moving.

## 3. Source canon — one canonical path per source

The vault index `00_SOURCE_VAULT/00_INDEX.md` names exactly one canonical path per source layer. Canon
confirmed unchanged and byte-verified:

| Layer | Canonical path | Bytes | sha256 (16) |
|---|---|---|---|
| Raw call transcripts (26 records) | `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` | 367,839 | `4d1ef16cba60be7e` |
| Raw-refined call transcripts | `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md` | 139,181 | `bf6c604e0c6b501b` |
| Date-organised call vault | `00_SOURCE_VAULT/calls/00_CALLS_INDEX.md` → 26 `CALL_HYBRID.md` | — | — |
| Chat vault | `00_SOURCE_VAULT/chats/CHATS_INDEX.md` → 5 threads | — | — |
| Owner typed inputs | `raw.md` (2,148 entries) + `raw_refined.md` | 7,553,796 / 334,535 | `b18a59d1…` / `a472d8c1…` |
| Original audio | `_originals_received_2026-12-03/Vinay/` + `02_memory/sources/recordings/<date>/` | — | — |

The owner's pack copy `SOURCE_RAW_REFINED_CALL_TRANSCRIPTS_26_RECORDS.md` (139,137 B, `375388b7…`) differs
from the control-plane canon (139,181 B, `bf6c604e…`) by exactly one line — line 442, 44 bytes of
source-pointer text. **OI-1 stays closed**: the control-plane copy is canonical and its pointer target
exists. Do not re-open.

Root `raw_call_transcripts.md` and `raw_call_transcripts_refined.md` remain as explicit **pointer stubs**
(766 B / 758 B) because the governing pack references those filenames; each stub names the canonical path,
its byte size and its sha256, so no agent can mistake it for a source or re-create a duplicate there.

## 4. Duplicates removed — evidence-based, nothing blind

A full hash scan of 1,930 files across every source tree found **116 duplicate groups, 189 MB recoverable**.
Deletion was then gated on proof: a file was only removed if a byte-identical canonical twin existed
**outside** the quarantine trees.

| Action | Files | Bytes |
|---|---|---|
| Deleted — canonical twin proven | 27 | 93,785,554 |
| Deleted — internal duplicates inside quarantine | 8 | (7 `.DS_Store` + 1 `MED_RX_METHOD_V6.md`) |
| **Kept — orphans with no canonical twin** | 12 | 12,163,616 |

**The orphan check is why nothing was lost.** `02_memory/sources/downloads_migration_quarantine/` still
holds 12 unique files (12.2 MB) with no twin anywhere, including MED-RX-05 review material
(`MED_RX_METHOD_V6.md`, `MED_RX_05_REVIEW_AND_IMPROVEMENT_PLAN.md`, `MED-RX-05_REVIEW_RESPONSE_v3_FINAL.md`,
`MED_RX_05_REVIEW_AND_PLAN.zip`, `OWNER_REVIEW_CANDIDATE_NOT_FOR_SEND_2026-12-18.zip`) and migration evidence
(`recon_snapshot_pre_migration_20261217.json`, `executor_20261217.py`).
**L1-MED must promote the MED-RX-05 review material to a canonical project path** — it is currently sitting
in a directory named "quarantine" only because of where it was migrated from.

All deletions used the recoverable trash tool. Nothing was permanently destroyed.

## 5. Legacy trees retired (moved aside, no `rm`)

Into `_archive_2026-12-23/retired_legacy_2026-12-23_2200/`: `VINAY_EMAIL_PACKAGE/`, `SEND_TO_VINAY/`,
`VINAY_EMAIL_PACKAGE_2026-12-07.zip`, `VS-RDCP-OPERATING-2026-12-10.zip`, `_staging_2026-12-07/`,
`_autonomy/`, `03_call_ingestion/`. All are Dec 3–10 era delivery and staging artefacts, referenced by no
current protocol.

Into `_archive_2026-12-23/source_variants_2026-12-23/`:
`00_raw_collection/04_p03_vault_vision/_superseded_2026-12-13/`.

## 6. Junk removed

`.DS_Store`, `__pycache__` (4 dirs), `*.pyc` (27), `.ruff_cache/`, `.playwright-mcp/` (69 files) — all via
recoverable trash.

## 7. Control plane size

**841 MB → 745 MB.** Archive area is now 91 MB and holds every retired byte with its reason.

## 8. Deliberately NOT touched — and why

- **`_originals_received_2026-12-03/`** — canonical audio for 11 of the 26 calls, referenced directly by the
  governing pack's `SOURCE_RAW_CALL_TRANSCRIPTS_26_RECORDS.md`. Moving it would break governance links.
- **`00_raw_collection/` per-project raw inputs** — distinct per-project owner-input archives (different
  hashes and scopes from the CP-level `raw.md`; verified `00_control_plane/raw.md` is 17,495 B, not a copy of
  the 7.5 MB root file). Only the explicitly marked `_superseded_2026-12-13` variant was retired.
- **Contract-OCR PDF duplication** — the scan found the same contract PDFs in both
  `02_memory/sources/zee_contract_ocr/contract ocr/` and `02_memory/sources/project_reference/2026-12-14/contract ocr/`
  (Etisalat alone has 4 copies, 8 MB each). This is **Theme A project source** and L0-A is actively running
  TA-V1.4 against these contracts right now. Deduplication belongs to L1-A / L0-A inside their own lane, not
  to L2 — flagged in the L1-A packet.
- **`05_returns/` (308 files), `06_reports/` (66), old `04_dispatch` registries (16–17 Dec),
  `research_notes/`** — legacy but still structurally referenced by historical records. Retiring them is a
  second pass; doing it while five L1s are mid-turn risks breaking a live read.

## 9. Rules applied

One canonical path per source, named in the vault index. Never `rm` — move aside with a reason and a
pointer, or recoverable trash for proven duplicates and junk. Delete only what a hash proves is duplicated
elsewhere. Never move a path the governing protocol references. Project source belongs to the project's L1/L0.
