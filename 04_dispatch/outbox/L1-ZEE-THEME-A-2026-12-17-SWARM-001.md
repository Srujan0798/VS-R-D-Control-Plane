# L1 SWARM DISPATCH PACKET — `L1-ZEE-THEME-A-2026-12-17-SWARM-001`

**Destination Lane:** Lane 3 — P05/ZEE Theme A: Contract OCR (`/Users/srujansai/Desktop/ZEE/contract_ocr`)  
**Assigned L1 Boss:** `L1-ZEE-THEME-A-BOSS` (`b0eedd8d-c199-4880-b653-508e785852be`)  
**Assigned L0 Lead:** `L0-ZEE-THEME-A-LEAD` (`af373e36-efe4-4082-97f9-012f828c4622`)  
**Target Workers (`W1`–`W4`):** `ZEE-A-W1-REPAIR`, `ZEE-A-W2-ADJUDICATE`, `ZEE-A-W3-VERIFIER`, `ZEE-A-W4-UI`  
**Task ID:** `ZEE-A-NEXT-01` | **Priority:** HIGH | **Confidence:** HIGH  

---

## 1. Governing 3-Protocol Mandate (Read Before Acting)

Execute under ALL THREE owner-mandated protocols:
1. **17 December 2026 Master Execution Directive** (`raw.md` `O-1030`, §7 Lane 3): Prove backend attribute/value extraction and exact PDF page + bounding-box provenance first (UI expansion remains deferred; never confuse with prescription OCR).
2. **Owner Concerns & Continuous Swarm Protocol** (`00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` `R1–R31` & `01_portfolio/CONTINUOUS_AGENT_SWARM_PROTOCOL.md`): 4 bounded roles (`W1` extraction consolidation, `W2` PDF adjudication, `W3` independent verifier on distinct model, `W4` bounded UI checks), 75–85% evolution.
3. **Vigilante V & Updated Memory** (`00_governance/VIGILANTE_V_VS_RDCP_FOUNDATIONAL_PROTOCOL.md`, updated `raw.md` `O-0569`–`O-1031`, updated `raw_refined.md`, `00_raw_collection/06_zee/raw.md`).

---

## 2. Verified Baseline (Frozen Lineage Immutable)

- OLD-v2: `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/direct_text_recovery_results_v2_overlong_denial_intermediate.json` (`7aa0e695…`)
- Direct v4: `/Users/srujansai/Desktop/ZEE/contract_ocr/recovery_002/direct_text_recovery_results_v4.json` (`b831ab56…`)
- Accuracy metrics: `/Users/srujansai/Desktop/ZEE/outputs/theme_a_l0_2026-12-15/final_acceptance/accuracy_metrics_current.json` (`bfbb1d23…`: 168 slots = 131 FOUND / 35 NOT_PRESENT / 2 UNCERTAIN, 131/131 provenance, 42/42 strict Scanned subset)
- Reconciliation: `05_returns/zee/THEME_A_OLD_NEW_V2_SLOT_RECONCILIATION_2026-12-17.json` (`e4df5807…`: 12 changed slots across 4 contracts in NEW-v2 drift)
- Basic UI report: `/Users/srujansai/Desktop/ZEE/contract_ocr/ui_verification/UI_VERIFICATION_REPORT.md` (`3f857140…`)

---

## 3. Precise Assignment (`ZEE-A-NEXT-01`)

- **L1 (`b0eedd8d`):** Review Vinay/Nilesh calls & updated `raw_refined.md` + `00_raw_collection/06_zee/raw.md` (aim ≥90% accuracy on backend provenance; deterministic section/table verification; Python backend + React/TS UI compatibility for VaultStack). Delegate execution to `L0-ZEE-THEME-A-LEAD` (`af373e36`).
- **L0 (`af373e36`):** Coordinate 4 bounded workers (`W1–W4`):
  1. Construct the exact PDF page & bounding-box visual crop verification packet for the **12 NEW-v2 changed slots across 4 contracts** (`05_returns/zee/THEME_A_OLD_NEW_V2_SLOT_RECONCILIATION_2026-12-17.json`) so each changed slot has independent PDF-ground-truth adjudication evidence.
  2. Prepare a backend contract verification summary documenting 168-slot provenance + absence-evidence coverage without inflating FOUND coverage (77.98%) to 90%.
  3. Independent verifier (`W3`, distinct model from `W1/W2`) verifies frozen OLD-v2 (`7aa0e695…`) and Direct v4 (`b831ab56…`) hashes are untouched and checks the 12-slot adjudication packet.
- **Output Path:** `/Users/srujansai/Desktop/ZEE/outputs/theme_a_l0_2026-12-15/final_acceptance/NEXT_ROUND_12SLOT_ADJUDICATION_PACKET.json`

---

## 4. Acceptance Criteria & Hard Boundaries

- **STRICT HIERARCHY:** `Worker -> L0 -> L1 -> L2 -> Owner`. L0 reports to L1 only; L1 reports to L2 only on whole verified completion or owner blocker.
- **DO NOT MUTATE FROZEN BYTES:** Keep OLD-v2 (`7aa0e695…`), Direct v4 (`b831ab56…`), and `accuracy_metrics_current.json` (`bfbb1d23…`) byte-identical.
- **UI DEFERRED / SEPARATE FROM PRESCRIPTION OCR / ZERO EXTERNAL SEND / DO NOT TOUCH NILESH PROCESSES.**
- **PROHIBITED ROUTES:** Never use `opencode/freellmapi/claude-*` or distribute `nvidia-nim` Account 2 to L0/workers.
