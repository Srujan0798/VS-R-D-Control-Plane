# ZEE THEME A (Contract OCR) — L0 VERSION CONTRACT `TA-V1.4` "Many Contracts & Attribute Accuracy" (ACTIVE)

> **STATUS: ACTIVE — DISPATCHED 2026-12-23 21:03 IST.**
> Initially drafted 2026-12-23 14:38 IST; **updated 2026-12-23 15:35 IST** to fold in **Nilesh's live test feedback (23 Dec 14:49–14:58 IST, primary export `WhatsApp Chat with Nilesh (1).zip`, sha256 `70a8759a…`)** while TA-V1.3 (`ta-v1.3`, `4f023be`) remains live and untouched under active Vinay/Nilesh testing.
> **Promoted to ACTIVE by L1-A per VS-L2-ORCHESTRATOR full-portfolio restart order (23 Dec 20:30 IST).** Owner decisions resolved: (1) Kickoff now locally on branch `ta-v1.4` without touching live `ta-v1.3`; (2) Local Ollama (`qwen2.5vl:7b` on VaultStack PC) for real local contracts, cloud Gemini ONLY on synthetic/owner-approved non-confidential; (3) Keep VaultStack PC pinned to `ta-v1.3` until L1-A accepts `ta-v1.4` locally; (4) Keep Nilesh's 5 uploaded runs while testing wraps; (5) Extend session cookie to 30-day (Max-Age=2592000), include local diagnostic sample pack.

**From:** L1-A, Theme A product owner (control plane, `/Users/srujansai/Desktop/VS R&D CP`)
**To:** L0-A, Theme A execution lead (workspace `wks_b6bb33db51071719`, cwd `/Users/srujansai/Desktop/ZEE`)
**Baseline:** `ta-v1.3` (`4f023be5205e42a6e746182b0c00edec1b2216d7`, 21/21 gates PASS, accepted 2026-12-23 10:35 IST).
**Deployed baseline engine truth:** Deterministic **PyMuPDF (`1.27.2.3` Mac / `2.2` PC) + RapidOCR `3.10.1` / ONNX Runtime CPU — 0 external model calls** (`ENGINE_VERSION = "1.1.0"`). Local Ollama `qwen2.5vl:7b` on VaultStack PC was an earlier W5 scanned-page experiment only and is NOT part of `TA-V1.3`.
**Protocol basis:** `00_governance/CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/` (`00_GOVERNING_FINAL_OPERATING_CONTRACT.md`, `02_L1_L0_WORKER_EXECUTION_AND_COMMUNICATION.md`, `04_THEME_A_THEME_B_COMPLETE_PRODUCT_CONTRACT.md`) and `04_dispatch/central/L1_STANDING_ORDER_UNIFIED_2026-12-22.md`.

---

## 1. WHY THIS VERSION EXISTS (STAKEHOLDER BASIS)

| # | Stakeholder Requirement | Source | Observed Gap in TA-V1.3 | Target in TA-V1.4 |
|---|---|---|---|---|
| **E15 (NEW — HIGH PRIORITY)** | *"And in contract one it seems good but we have to do more and more testing by putting contracts and checking are we getting exact attributes"* / *"As for some it is still not getting correct while for most it is giving correct ones"* / *"put contracts on gemini etc , anything and ask that to extract attributes and then upload same contract here and test each attributes value and try to debug where they went wrong"* | Nilesh WhatsApp 23 Dec 2026 14:52–14:57 IST (exact, `WhatsApp Chat with Nilesh (1).zip` lines 207–223) | Observed live during Nilesh's 5-contract test on `TA-V1.3` (70 attribute slots: `32 FOUND`, `11 NEEDS_REVIEW`, `2 AMBIGUOUS`, `22 NOT_FOUND_IN_DOCUMENT`, `3 NOT_PRESENT`, 0 HTTP errors). No structured attribute-by-attribute reference diff or mismatch root-cause log exists yet | **Closed:** Larger contract test harness + privacy-guarded attribute-by-attribute reference comparison + per-field mismatch log (page, quote, root cause) + targeted deterministic parser/OCR fixes for recurring misses + before/after measured denominator report (still `correctness vs human gold: NOT MEASURED`) |
| **E8** | *"we will be having a lot of this contract and from these contracts i want to make a very structured output such that … get into a proper table or a proper structure … with the yes no button where and the reference also so that one can easily verify"* | Vinay call 20 Dec 2026 (R25, exact ASR words) | Single-contract 14-row table only; no cross-contract view | **Closed:** N-document × 14-attribute structured comparison grid with Yes/No/Needs-verification indicator, value, failure/state reason, and one-click source deep link |
| **E7** | Study OpenContracts (`github.com/Open-Source-Legal/OpenContracts`, Vinay WhatsApp 17 Dec 23:09) and borrow its best ideas natively | Vinay call 20 Dec (R25) + W8 `docs/OPENCONTRACTS_IDEA_REVIEW.md` | Docs-only review complete in V1.3 | **Adopted natively (zero new deps):** (1) documents × attributes grid, (2) per-cell `corrected_value` review model, (3) cell → source deep link, (4) explicit empty/failed-cell reasons, (5) safe bulk multi-PDF/ZIP upload |
| **E6 / D2** | *"need to make it more clear … it need to match"* + build path to real human-reviewed gold set (R21 / D2) | Vinay call 20 Dec (R25) + 15 Dec (R21) + `DEFECTS.md` D2 | Reviewer can only mark verdict + note; no `corrected_value`; no gold-set export | **Unlocks TA-V1.5:** capture structured `corrected_value` per cell + export reviewer-adjudicated JSONL/CSV seed for human gold set |
| **Ops** | Operational polish from TA-V1.3 acceptance | `L1_THEME_A_TA_V1_3_ACCEPTANCE_2026-12-23.json` | `DEFECTS.md` D12/D13 still reflect Mac laptop hosting; PC service uses `zee-ocr-venv` + `pydeps` | Update `DEFECTS.md` to VaultStack PC truth; optional switch to pinned `/home/srujan/zee-theme-a/venv` (`PyMuPDF==1.27.2.3`) with zero downtime / zero Theme B impact |

---

## 2. OUTCOME — WHAT "DONE" MEANS

1. **Attribute-Accuracy Debugging & Measurable Improvement (E15):**
   - Run the baseline `TA-V1.3` extractor (`ENGINE_VERSION = "1.1.0"`) over an expanded test corpus (the 12 local contracts + 5 Nilesh-tested contracts if owner approves local evaluation + 9 synthetic fixtures — all real contracts kept strictly **local, untracked, and unhosted**).
   - Compare every contract × 14 attributes against a reference extraction using the **Hard Privacy Guard (§3)**, producing a machine-readable & human-readable **per-field mismatch log** (`evidence/v1.4/attribute_mismatch_log.{json,csv}`) with contract slug, attribute key, engine state/value, reference value, PDF page, verbatim evidence quote, and classified root cause (`ocr_noise`, `table_layout`, `label_alias_missing`, `clause_boundary`, `value_typer_error`, `genuinely_absent`, `reference_hallucination`).
   - Fix recurring deterministic extraction misses cleanly (bumping `ENGINE_VERSION` to `"1.2.0"` if engine code changes — preserving `1.1.0` rollback in `releases/TA-V1.3/`), and prove via an automated **before/after ablation matrix** (`evidence/v1.4/accuracy_ablation_v1_3_vs_v1_4.json`) that recurring misses decrease with **zero regressions** on previously verified fields and explicit denominators (e.g., `matched / total_slots` + breakdown by state and document route).
   - **Honesty lock:** Every report states explicitly that LLM/reference agreement is a **debugging proxy, not independent legal truth**, and carries the verbatim line **`correctness vs human gold: NOT MEASURED`** until a human reviewer adjudicates a gold set (TA-V1.5).
2. **Many-Contracts Cross-Document Grid (E8):**
   - Upload multiple PDFs or a safe ZIP archive as one **Batch**, inspect an **N × 14 cross-contract comparison grid** (Yes / No / Needs-verification + normalized/corrected value + explicit empty-cell reason), click any cell to deep-link to `/runs/<run_id>?field=<field_key>` with exact PDF highlight, save per-cell `corrected_value` (without mutating immutable `result.json`), and export batch CSV + JSON matrices + `gold-seed.jsonl`.

**Non-negotiable invariants:**
- **Production protection:** Live VaultStack PC `ta-v1.3` stays completely untouched while Vinay & Nilesh test; all TA-V1.4 development and tests run locally on branch `ta-v1.4` until cutover is explicitly authorized.
- **Zero new pip/npm downloads, zero AGPL/third-party code copied, deterministic offline product runtime** (zero runtime LLM/API calls inside the product server/extractor!).
- **Strict data hygiene (G12, G18):** zero real ZEE contracts, filenames, or extracted terms in git, in code ZIPs, or in the public hosted store.
- **Theme B untouchable (G21):** zero restarts, zero tunnel drops, zero URL rotation of `zee-video-finder*`.

---

## 3. HARD PRIVACY GUARD FOR REFERENCE EXTRACTION (BINDING)

Nilesh recommended comparing our extractor against Gemini (or similar) attribute-by-attribute. Because client contracts are confidential third-party documents (Vinay E13 `"Please share the samples without pii"`, D-A2, D10):

1. **Cloud Gemini / hosted LLMs:** PERMITTED **ONLY** on **non-confidential, synthetic, or explicitly owner-redacted/owner-approved documents**. Never send unapproved real client contracts to any cloud LLM API or web UI autonomously.
2. **Real client contracts (local corpus / ZEE executed agreements):** Must remain **strictly local** (Mac or VaultStack PC only). Reference cross-checking on real client contracts uses **local Ollama (`qwen2.5vl:7b` or local model on VaultStack PC RTX 5090)** and/or **owner/human manual verification** — zero outbound network transmission of client contract bytes or text.
3. **Traceability:** Every reference-comparison run records `corpus_privacy_class` (`synthetic` | `owner_approved_redacted` | `local_real_offline_only`), `reference_backend` (`local_ollama_qwen2.5vl` | `cloud_gemini_approved_non_confidential` | `manual_review`), exact document hashes, and zero real-contract strings in git-tracked files (`tools/git_hygiene.py` G12 enforced).

---

## 4. SCOPE & WORK ITEMS

| Work Item | Scope | Key Acceptance Gates |
|---|---|---|
| **W1 — Baseline & Branch** | Copy accepted `release/` → immutable `releases/TA-V1.3/` with manifest re-hash proof; branch `ta-v1.4` from tag `ta-v1.3` (`4f023be`). | G12 (git hygiene, 0 real-contract hits, clean tags `ta-v1.2-accepted`, `ta-v1.3`, `ta-v1.4`) |
| **W2 — Interface & Eval Protocol Freeze** | Write `docs/INTERFACE_TA-V1.4.md` (batch data model, endpoints, ZIP safety limits, review `corrected_value`, `?field=<key>` deep link) AND `docs/ATTRIBUTE_DEBUG_PROTOCOL_TA-V1.4.md` (privacy guard, mismatch taxonomy, denominator rules) before parallel work. | Frozen on branch before worker fan-out |
| **W3 — Larger-Corpus Reference Cross-Check & Mismatch Log (E15)** | Build `tools/reference_diff.py` (supports local Ollama on VaultStack PC for real local contracts, and optional cloud Gemini / JSON import for approved non-confidential/synthetic docs). Run baseline `1.1.0` across expanded test set (12 local real contracts + synthetic 01–05 + any owner-added local contracts). Produce `evidence/v1.4/attribute_mismatch_log.{json,csv}` (per contract × 14 fields: engine value/state, reference value, page, quote, root-cause category) plus a summary of top recurring failure modes. | **G26** (privacy-class check: 0 real contracts sent to cloud; 100% slot coverage `N×14` logged with page/quote/root cause; denominator reported honestly) |
| **W4 — Targeted Extraction Fixes & Before/After Ablation (E15)** | Address the top recurring deterministic misses uncovered in W3 (e.g., table-row spans, missing heading/label aliases, multi-line/annexure continuation, date/currency/rights normalization, scanned OCR post-processing) while keeping the engine **100% deterministic, offline, zero-LLM**. Bump `ENGINE_VERSION` to `"1.2.0"` (if extraction logic changes) so new `run_id`s never collide with `1.1.0`. Add unit tests for every fixed failure mode using synthetic reproductions (zero real-contract literals in `tests/`!). Run before (`1.1.0`) vs after (`1.2.0`) ablation across the full corpus. | **G27** (net improvement on recurring misses vs baseline `1.1.0`, 0 unapproved regressions on previously matching fields, 100% deterministic replay, `ruff=0`, honest metrics with denominator + `correctness vs human gold: NOT MEASURED`) |
| **W5 — Batch Engine & Reviewer `corrected_value` API (E8 + E7)** | Add `product/server/batches.py`: `POST /api/batches` (multi-PDF or safe ZIP with file-count cap, per-file size cap, uncompressed/zip-bomb guard, `../` path-traversal guard, non-PDF skip reporting), `GET /api/batches`, `GET /api/batches/{batch_id}` (N×14 grid payload), `GET /api/batches/{batch_id}/export.{csv,json}` (with CSV formula-injection neutralization). Extend `POST /api/runs/{run_id}/review` with optional `corrected_value` persisted atomically without mutating `result.json`, plus `GET /api/batches/{batch_id}/gold-seed.jsonl`. | **G22** (safe bulk/ZIP ingestion + negative security tests), **G23** (batch matrix schema & CSV/JSON parity), **G24** (`corrected_value` persistence + immutable `result.json` sha256) |
| **W6 — Cross-Contract Grid & Deep-Link UI (E8 + E7)** | Batch Upload modal (multi-PDF + ZIP), Batch selector, **N × 14 Comparison Grid** (sticky doc column, filter by status/needs-verification, cell shows Yes/No/Needs-verification + value/corrected badge + explicit empty-cell reason), cell click → `/runs/<run_id>?field=<field_key>` auto-selecting field and highlighting exact PDF bbox; inline `corrected_value` editor; batch CSV/JSON export buttons. Zero new npm deps. | **G25** (Vitest + real Chrome Playwright E2E over multi-contract synthetic batch 01–05: upload batch → 5×14 grid → click cell → PDF highlight → save `corrected_value` → verify grid & CSV export) |
| **W7 — Security Review, Docs & Optional Staged Cutover** | Independent `evidence/v1.4/security_review.md` (ZIP safety, batch rate/size caps, CSV injection, `401` gate on all `/api/batches/*`, key-absence scan). Update `DEFECTS.md` (retire Mac-only D12/D13), `TESTER_GUIDE.md`, `hosting/runbook.md`. **VaultStack PC deployment (`releases/ta-v1.4`) happens ONLY if explicitly authorized in the promoted contract**, keeping `releases/ta-v1.3` rollback intact and Theme B untouched. | G17 extended (`verdict: PASS`, 0 key leaks), G18–G21 (if deployed), G22–G27 PASS, `ruff=0`, `gate_checks.py` all PASS |

---

## 5. OWNER DECISIONS REQUIRED BEFORE PROMOTING THIS DRAFT TO ACTIVE

1. **Kickoff timing:** Authorize L0-A to start **TA-V1.4 now locally on branch `ta-v1.4`** (without touching live VaultStack PC `ta-v1.3` while Vinay & Nilesh test), OR wait for Vinay's reply first?
2. **E15 Reference Corpus & Privacy Clearance:**
   - Confirm local-only Ollama (`qwen2.5vl:7b` on VaultStack PC) as the reference extractor for the **12 real local contracts** (and optionally the 5 contracts Nilesh uploaded during his test, kept local only).
   - Confirm whether **cloud Gemini** may be used ONLY on the synthetic fixtures (and any owner-redacted/non-confidential sample you explicitly designate), keeping all real client contracts strictly offline.
3. **Production cutover policy:** Keep VaultStack PC pinned to `ta-v1.3` until L1-A accepts `ta-v1.4` locally (recommended), or include VaultStack PC deployment in W7?
4. **Hosted store cleanup (from Nilesh's 14:35–14:57 IST live test):** Keep Nilesh's 5 uploaded real-contract runs on VaultStack PC while Vinay/Nilesh test, or authorize non-destructive archive/removal from the public hosted store once testing wraps?
5. **Minor optional items:** Extend session cookie beyond 12 h (`Max-Age=43200`) to match the "30-day cookie" note in WhatsApp? Include a local-only (unhosted, untracked) R21 4–5 good + 4–5 failing diagnostic sample pack?

---

## 6. ROUTE & GOVERNANCE RULES (WHEN PROMOTED)

- Route: `antigravity/gemini-4-neon` (`full-access`) per `04_dispatch/central/L1_STANDING_ORDER_UNIFIED_2026-12-22.md` §6 (L0 owns internal worker routing per `00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` §2).
- Comms: workers → L0-A only; L0-A → L1-A once at complete version integration (or urgent blocker); L1-A → L2 only at completed version review or urgent blocker.
- Hard bans: no external sends, no git remote/push, no deletions (copy/archive only), no real contracts in git / code ZIPs / cloud LLM / unapproved public stores, no unapproved downloads/installs, no fabricated accuracy claims.
