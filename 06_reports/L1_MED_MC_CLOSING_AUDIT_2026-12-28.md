# L1-MED + L1-MC CLOSING AUDIT — 2026-12-28

**Author:** L1-MED/MC closing-audit swarm agent (VS R&D CP, 2026-12-28)
**Scope:** Read-only closing audit of the two CLOSING / OWNER-GATED lanes — Medical Dataset (`MED-RX-05`, `/Users/srujansai/Desktop/Med Dataset`) and MediaCell (`P04`, `/Users/srujansai/Desktop/mediaCell`). Nothing in either workspace was modified; no worker was spawned; no contact was made with any external party.
**Memo roll:** v1 of this file was never written to disk — the authoring agent reported the deliverable without having issued the Write call (agent error, not a permission gate). This v2 is the first on-disk copy; all figures below are re-derived from live disk commands run 2026-12-28.

**Gate facts (recorded per coordinator instruction):**
- **Importers/callers:** VS-L2-ORCHESTRATOR and the owner read this memo; no other consumer.
- **No code/API/schema touched:** this is a report-only markdown file in `06_reports/`; no script, manifest, registry, or evidence file was created or edited.
- **Verbatim instruction:** "Write one combined memo: `06_reports/L1_MED_MC_CLOSING_AUDIT_2026-12-28.md` — verified states, any errata pass needed, what remains owner-gated."
- **One-line rollback:** delete this single file; no other artifact depends on it.

**G-PHI (absolute):** this memo contains zero patient images, zero prescription OCR text, zero clinical terms, and zero patient identifiers. Patient-image filenames are referenced only as counts/directory paths; per-file image hashes are NOT reproduced here — they are pinned in the metadata-only CP receipt cited below. De-identified Track 1 WAV names/hashes (already in the portfolio registry) are reproduced as closure evidence.

---

## 1. LANE 1 — Medical Dataset / MED-RX-05 (`L1-MED`)

### 1.1 Verified status (recomputed from disk, 2026-12-28)

| Check | Command (run in `/Users/srujansai/Desktop/Med Dataset`) | Result |
|---|---|---|
| Track 1 closure — 4 de-identified WAVs | `shasum -a 256 SEND_TO_VINAY_VARIANT2/{dp_S1,dp_S2,tc_S1,tc_S2}.blank.wav` | **4/4 match registry**: `45e0f05a…` / `2e6994b9…` / `4b028fa1…` / `f7f6c74d…` → **Track 1 CLOSED, intact** |
| Closure inventory anchor | `shasum -a 256 _closure_2026-12-23/PROJECT_FILE_STRUCTURE_INVENTORY.json` | `891bc173937e840b9281b96bb907ff6fe97ec106d77025fc6a4776632b7839fd`, 2,482,677 B — **matches gate report & closure return** |
| 5 RX originals in place (existence + hash spot-check only) | `shasum -a 256` on 2 of 5 originals | Both match CP receipt (`0888ff82…`, `ac608224…`); all 5 files present at `_inbox_from_L1/vinay_prescriptions_2026-12-15/` (sizes 423K–533K) — **protected paths untouched** |
| Track 2 mechanical gate chain | hashes recomputed on `work/OCR_GATE_SUMMARY_REV2_2026-12-26.json`, 23 Dec `OCR_GATE_SUMMARY.json`, `W2_TRACE_SUMMARY.json`, `reconstruction_report.json`, TRACE V6 `redacted_v2/RX-01.png` & `RX-05.png`, ocr_v2 `RX-01.txt`, rejected v1 `RX-05.png`, per-box evidence `RX-05` JSON | **All 9 recompute exactly** to the values in CP receipt `MED_RX_05_BUNDLE_RECONCILIATION_2026-12-27.md` |
| Owner review bundle (Addendum 1) | `shasum -a 256 -c MANIFEST.sha256` in `05_returns/medical/owner_review_bundle_2026-12-27/` | **63/63 OK, 0 FAILED**; bundle manifest self-hash `dd49233e4ce9adccb323b06383c75bda59f9b96da8df943f4786a09a5b9d0ad3` (matches L0-MED-ADDENDUM1 receipt) |
| Release gate | read of receipts + index | `release_status = BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`; `MEDICAL_REVIEW_FINAL = NOT CLOSED` — **unchanged, not upgraded** |
| Running processes | `ps aux` scan | **No MED pipeline, OCR, whisper, or ollama process running.** Only harness daemons (Orca app, an unrelated hermes gateway, opencode serve) — nothing that should not be running for a closed/owner-gated lane. Track 2 nothing is in flight. |

### 1.2 Receipt / evidence chain on disk (all verified present)

| Artifact | Path | Bytes | SHA-256 (recomputed) |
|---|---|---:|---|
| L1-MED return | `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/L1-MED-RETURN-2026-12-27.md` | 4,261 | `730d43a9e3a16000dc4d110ed810e6bb0dc4cf32c964e09e6d5ff1f2776df9d9` |
| L0 Addendum-1 receipt | `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/L0-MED-ADDENDUM1-RECEIPT-2026-12-27.md` | (see file) | on disk, carries gate banner + 63-file bundle table |
| CP metadata receipt | `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/MED_RX_05_BUNDLE_RECONCILIATION_2026-12-27.md` | (see file) | metadata-only; zero clinical content confirmed on read |
| Owner review index | `/Users/srujansai/Desktop/Med Dataset/05_returns/medical/09_OWNER_VISUAL_AND_CLINICAL_REVIEW_INDEX_MED-RX-05.md` | 34,364 | `b5949f88f318aaaa8f7b75dab6ddf6391feaa8af592d498e649be45d55c27528` |
| Closure return (L2, 24 Dec) | `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/closure_return.md` | (see file) | anchors match recomputed inventory hash |
| Harness last entries | `harness/STATUS.log` tail | — | `ORCA_READINESS_2026-12-27 … REV2 mechanical flags 5/5 PASS` and `ADDENDUM1 … masks 5/5; gate blocked PASS` — consistent with receipts |

### 1.3 Errata / doc pass — findings (read-only; nothing fixed, per mandate)

1. **RESIDUAL STALE ANCHOR (one line):** `_closure_2026-12-23/PROJECT_FILE_STRUCTURE_MANIFEST.md` line 7 and line 194 now correctly pin inventory `891bc173…`, but the line-13 note still reads "up-to-date with the locked final inventory (`9232f011…`, generated 2026-12-24T02:19:20)". This is the last surviving instance of gate-report §7 nit 1 (the others — §11 line count 70,401, §1.1 totals 38,358, `.opencode/node_modules` wording — are RESOLVED in the file). A one-line doc errata would reconcile line 13 to `891bc173…`. **Requires owner/L2 go-ahead before edit** (closure set is frozen; the freeze rule says no further edits unless L1 explicitly unlocks).
2. **STALE INDEX POINTER IN CP RECEIPT:** `MED_RX_05_BUNDLE_RECONCILIATION_2026-12-27.md` pins the 09 owner-review index at 2,552 B / `571ee51b…`; the L0 Addendum-1 receipt pins an intermediate 9,112 B / `9b86a790…`; live disk holds 34,364 B / `b5949f88…` (the index was extended with the bundle layout under Addendum 1 task 6). No corruption — the receipts predate the index growth — but the pointer chain is stale. A dated addendum line in the CP receipt (or a supersession note) would close it. Candidate bytes/hashes for the errata are already in this memo.
3. **OPEN DISPOSITION (owner):** `rx_real_from_reviews_2026-12-17` archive-vs-original divergence (35/172 shared files content-drifted; archive is strict superset) remains OPEN per gate report §6 and closure return §3 — enumeration only, no reconciliation performed.
4. **NOT MEASURED:** human visual review, clinical/pharmacist adjudication, independent human OCR gold — none exist on disk; no benchmark beyond 9 synthetic fixtures. Track 2 quality is unmeasured by design until the owner opens the review gate.

### 1.4 What remains owner-gated (MED)

1. Owner visual review at native resolution + clinical/pharmacist sign-off on the 5 prescriptions (TRACE V6 primary vs LaMa fallback vs rejected v1 black-paint).
2. A-vs-B redaction-method decision and `MEDICAL_REVIEW_FINAL` G-PHI incident ruling (NOT CLOSED pending owner).
3. HF token rotation; competing-canonical zip `39656d06…` designation; 5 RX release gates (`approved_boxes=0`, `second_reader=null`).
4. `opencv-python 5.1.0.95` dependency-incident disposition.
5. CP quarantine copy disposition (12 relocated Paseo transcripts live in `/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27/`, 12/12 OK per fleet canon; CP quarantine holds only `MANIFEST.sha256` + `POINTER.md`).

---

## 2. LANE 2 — MediaCell / P04 (`L1-MC`)

### 2.1 Verified status (recomputed from disk, 2026-12-28)

| Check | Command (run in `/Users/srujansai/Desktop/mediaCell`) | Result |
|---|---|---|
| Manifest file digest | `shasum -a 256 MANIFEST.sha256` | `df9271ed94fdd90ace4594a4cf470ef4e89abf9d02a81a9cf155757b9e618e29`, 167,259 B, 1,244 lines — **matches registry correction + L1-MC return** |
| Manifest content integrity | `shasum -a 256 -c MANIFEST.sha256` | **1,244 OK / 0 FAILED, exit 0** |
| Dec-17 deliverable ZIP | `unzip -t work/mc007/packaging/delivery_backup/MEDIACELL_DELIVERABLE_2026-12-17.zip`; `shasum -a 256`; size | **18 entries, no errors**; `516843ab23d54877b1525a1027147fa12ec1e7c9c7765887dde859e523e55c49`; 1,384,688 B — prior "ZIP does not exist" claim remains DISPROVEN |
| Dec-23 final ZIP | `unzip -t work/mc007/packaging/final_delivery/MEDIACELL_FINAL_DELIVERY_2026-12-23.zip`; `shasum -a 256`; size | **16 entries, no errors**; `845b2ad96ef084f4bdb3a44fd9c334c7a35f57a5b43eb7b24b3745d22e603444`; 632,541 B |
| P04 L0 assignment | `orca_fleet.json` L1-MC entry | **`"l0_address": null` (line 93)** — expected state confirmed; `status: PERMANENT_STAND_DOWN_OWNER_GATED`; no L0 window exists for this lane |
| Registry posture | `project_registry.yaml` `mediacell` entry | `status: closed_for_handoff_stood_down`; `level_0_agent_id: c1587e1c…` is the archived 23 Dec L0, not a live window |
| Running processes | `ps aux` scan | **No MediaCell worker or cell process running.** Nothing violates the stand-down. |

### 2.2 Doc-errata pass — VERIFIED COMPLETE (no further errata needed)

The one-shot doc-errata closure (L2 order `L2-ORDER-L1-MC-2026-12-27.md` → receipt `05_returns/mediacell/L1_MEDIACELL_DOC_ERRATA_CLOSURE_2026-12-27.md`) reported all three tasks already corrected on 26 Dec. Recomputed this audit — all post-correction hashes match the receipt:

| File | Recomputed SHA-256 | Matches receipt "after" |
|---|---|---|
| `mediaCell/PROJECT_FILE_STRUCTURE_MANIFEST.md` (5,361 B) | `55f3b43932c1837acdc19f98bf73cb52338be1f0c5c347ecc30b1e35672a8f28` | YES |
| `mediaCell/CLOSURE_CONTRACT.md` (2,612 B) | `6f91aeac818edc64e525aed07e0b734ae54655b05c6094e08d921d4f5e8a9365` | YES |
| CP mirror `05_returns/mediacell/final_closure_return_2026-12-24.md` (591 B) | `b393b7765f603b9a016b1ecd526358320eee14f8bcbe3b4f09f9253c7aa50ad4` | YES (STAND_DOWN — OWNER_GATED header intact) |
| `mediaCell/MANIFEST.sha256` | `df9271ed…` | YES (unchanged) |

The L2 order's reference to the Dec-17 zip as canonical was a documentation-reference discrepancy only — both ZIPs verified present and pass `unzip -t`. **MediaCell needs no further errata pass.**

### 2.3 Open items requiring owner/L2 review (NOT errata; gated mutations)

`P04_DISCREPANCY_LEDGER_2026-12-27.md` (in workspace root) records D1–D3 against the production-indexing contract §6 frozen baseline:
- **D1** — `variant_C_expansion/E4_expansion_verification.md` absent at live root; preserved at `archive_2026-12-23/variant_C_expansion/` (10,773 B, `1291562b…`, manifest row 1194 match). Restore-to-root is an owner/L2-reviewed mutation.
- **D2** — frozen-baseline digest `1ce280fb…` vs live `df9271ed…`; live content check passes, so no corruption is demonstrated; baseline re-certification needs owner/L2 review with before/after hash documentation.
- **D3** — `work/verify_raw_mediacell.py` exit 1, 64/72 passed (manifest + missing file per D1/D2, boundary embeds, P05-token classification, session snapshots, render check). Production Evidence Index remains **NOT STARTED** — correctly blocked per contract §6 ("do not start from an unverified source corpus").
- Note the ledger's "L0: ACTIVE (REPAIR fix cycle IN PROGRESS)" line reflects the MC-007 cell-registry era; per `orca_fleet.json` and the registry there is **no live L0 for P04 today** — remediation map R1–R6 waits on owner/L2 review, and any future L0 would be a new owner decision.

### 2.4 What remains owner-gated (MC)

1. External send to Vinay — `DO_NOT_SEND`, owner-only; nothing sent.
2. Rights 10/10 — all 10 dimensions missing; real rights-cleared media asset required.
3. S7 gaps V1–V8 and Vinay's promised company list.
4. P05 boundary — no merge; verified separate.

---

## 3. CROSS-LANE FLEET TRUTH (context for the closing states)

- Both lanes appear in `portfolio_state.closing_owner_gated_projects: [medical_dataset, mediacell]` in `01_portfolio/project_registry.yaml` (updated 2026-12-27 14:40 IST).
- `01_portfolio/orca_fleet.json` (updated 2026-12-28 03:30 IST): L1-MED has L0 address `e3466cfe…` (G-PHI-confined, `Med Dataset`); L1-MC has `l0_address: null` with permanent stand-down; the 2026-12-28 swarm block lists this audit (`L1-MED-MC-audit`, "closing audit, no PHI") as RUNNING — this memo is its deliverable.
- Production (ZEE lanes) untouched by this audit; no deploy, no restart, no `git push` performed.

## 4. VERIFICATION METHOD (reproduce any line)

All figures recomputed 2026-12-28 with: `shasum -a 256 <path>`; `shasum -a 256 -c <manifest>` (counted `: OK` / `FAILED` lines); `unzip -t` and `unzip -Z1 | wc -l` for ZIPs; `wc -l` / `stat -f '%z'` for sizes; `ps aux` grep for process scans; direct `Read` of every receipt cited. Nothing was accepted from narrative alone.

## 5. BOTTOM LINE

- **MED:** Track 1 CLOSED and intact (4/4 WAV hashes re-verified). Track 2 `MED-RX-05` NOT CLOSED and correctly OWNER-GATED — mechanical 5/5 PASS is machine-measured only; human visual + clinical checks were never performed and remain the binding gate. Evidence bundle 63/63 verified. Two small doc errata identified (§1.3 items 1–2), both requiring owner/L2 go-ahead because the closure set is frozen. No process is running that should not be.
- **MC:** Mechanically verified and permanently stood down — manifest 1,244/1,244 OK (exit 0), both delivery ZIPs pass `unzip -t`, `l0_address` is null as expected, doc-errata pass confirmed complete with matching hashes. No further errata pass needed; all remaining items (D1–D3 remediation, send, rights, S7) are owner/L2-gated.
- **NOT MEASURED anywhere in this memo:** any human-review outcome (MED Track 2), any retrieval/eval quality (P04 index — not started), and any claim beyond the hashes and counts above.
