# L1 SWARM DISPATCH PACKET — `L1-MEDICAL-2026-12-17-SWARM-001`

**Destination Lane:** Lane 1 — Medical Dataset Intelligence (`medical_dataset`, `/Users/srujansai/Desktop/Med Dataset`)  
**Assigned L1 Boss:** `L1-MEDICAL-BOSS` (`282772da-8e20-4dfb-9a1a-3551f28aea1b`)  
**Assigned L0 Lead:** `L0-MEDICAL-LEAD` (`71d89cd1-4db2-47ae-abd9-92fe4850cdd1`)  
**Target Workers (`W1`–`W4`):** `MED-W1-SOURCE`, `MED-W2-INK-EXEC`, `MED-W3-VERIFIER`, `MED-W4-PACKAGE`  
**Task ID:** `MED-RX-NEXT-01` | **Priority:** HIGH | **Confidence:** HIGH  

---

## 1. Governing 3-Protocol Mandate (Read Before Acting)

You are executing under ALL THREE owner-mandated protocols:
1. **17 December 2026 Master Execution Directive** (`raw.md` `O-1030`): Persistent hierarchy, runtime feature gates (`04_dispatch/RUNTIME_FEATURE_REGISTRY.json`, `scripts/execution_gate.py`, `scripts/task_checkpoint_store.py`), checkpoint recovery, and verified evidence (`04_dispatch/EXECUTION_EVIDENCE_REGISTRY.json`).
2. **Owner Concerns & Continuous Swarm Protocol** (`00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` `R1–R31` & `01_portfolio/CONTINUOUS_AGENT_SWARM_PROTOCOL.md`): 4 bounded worker roles (`A/W1` Source/Lineage, `B/W4` Output/Package, `C/W3` Independent Verifier with different model/context, `D/W2` Method Execution), 75–85% continuous evolution gate, and zero fake workers.
3. **Vigilante V & Updated Memory** (`00_governance/VIGILANTE_V_VS_RDCP_FOUNDATIONAL_PROTOCOL.md`, updated `raw.md` `O-0569`–`O-1031`, updated `raw_refined.md`, `01_portfolio/MEDICAL_PRESCRIPTION_PROCESSING_PROTOCOL.md`).

---

## 2. Verified Baseline & Incident Containment (Do Not Overwrite)

- **Canonical clean-lineage evidence root:** `/Users/srujansai/Desktop/Med Dataset/work/rx_clean_redaction_2026-12-16/`
  - `MECHANICAL_QA.json` (`8fed481dbc9aa523f2d9e2d75f6384b7994a6ffcc88340d559f958ccfb42f701`): PASS 5/5
  - `OCR_QA.json` (`79b1c518357cad5105018d179714fced3adebce44b353b308b74df38e0f45028`): PASS 5/5 (schema/provenance only; `qwen2.5vl:7b` local, never called MedGemma)
  - Official Hack7 gate: `/Users/srujansai/Desktop/Med Dataset/work/rx_theme/evidence/hack7_build_2026-12-16_rerun2_official/gate_run.json` (`2b127d0af719a8defdc6a87085bf94f6b4aca97d130f6df8805f826ba1615098`): 7/7 PASS
- **E0–E5 Incident Containment:** `E0–E5` workers (`3b34e67d`, `90e12466`, `abb7c992`, `9e13cfad`, `57234558`) stopped/idle. Complete 29-file snapshot preserved at `/Users/srujansai/Desktop/Med Dataset/_autonomy/incident_evidence_2026-12-17_MEDICAL_REVIEW_FINAL_snapshot/INCIDENT_SNAPSHOT_SHA256.json`. `/Users/srujansai/Desktop/MEDICAL_REVIEW_FINAL/` cleaned to 19 files (`1` `.md`, `5,780,399`-byte zip) labeled `NON_AUTHORITATIVE / INCIDENT EVIDENCE`, pseudo-gold quarantined. Do NOT merge into canonical clean-lineage or W5/W6 (`08373a3a…`).

---

## 3. Precise Assignment (`MED-RX-NEXT-01`)

- **L1 (`282772da`):** Read `01_portfolio/MEDICAL_PRESCRIPTION_PROCESSING_PROTOCOL.md`, updated `raw_refined.md`, and `/Users/srujansai/Desktop/Med Dataset/raw.md` (`00_raw_collection/03_p02_medical_dataset/raw.md`). Prepare the next-round evolution plan and delegate execution strictly to `L0-MEDICAL-LEAD` (`71d89cd1`). While L0 executes, research commercial/technical readiness (`RxMask + RxDigitize` on-prem architecture, without fabricating clinical validation).
- **L0 (`71d89cd1`):** Decompose `MED-RX-NEXT-01` across bounded local workers (`W1–W4`):
  1. Verify local-only deterministic OpenCV template-header vs handwritten blue-ink segmentation design & unit tests (no PHI printed to stdout or sent to any hosted model).
  2. Prepare a clean schema & comparison harness ready to score future extractions once Srujan designates an independent human pharmacist/clinician and permitted masked representation.
  3. Reconcile checkpoints in `04_dispatch/TASK_CHECKPOINT_STORE.json` (metadata/hashes only).
  4. Independent verifier (`W3`) verifies mechanics/scripts/zero-PHI compliance on a separate non-generator context.
- **Output Path:** `/Users/srujansai/Desktop/Med Dataset/work/rx_clean_redaction_2026-12-16/NEXT_ROUND_TEMPLATE_STRIP_PLAN.json`

---

## 4. Acceptance Criteria & Hard Boundaries

- **STRICT HIERARCHY:** Workers report to L0 only; L0 reports to L1 only; L1 reports to L2 ONLY on whole verified completion or a genuine owner blocker. Never skip levels.
- **G-PHI CLOSED (ZERO EXCEPTIONS):** Never send prescription images, OCR transcripts, patient names, or doctor names to ANY hosted model (`claude`, `opencode/freellmapi/*`, `nvidia-nim`, etc.). Clinical/prescription content inference is strictly local Mac/VaultStack `ollama/qwen2.5vl:7b` or deterministic local OpenCV/Python only.
- **PROHIBITED ROUTES:** Never use `opencode/freellmapi/claude-*` aliases. Never distribute `nvidia-nim` Account 2 to L0 or workers.
- **OWNER-GATED (DO NOT BYPASS):** Identity-field box approval, visual/aesthetic/clinical release approval, independent human gold transcription, HF MedGemma 403 access, and the `opencv-python` dependency decision remain strictly owner-gated.
- **NO EXTERNAL SEND / NO `rm` / NO `git push`.**
