# MD-2026-12-11-034 - RECONCILED PROJECT SESSION RAW/REFINED RECONSTRUCTION RETURN (INCIDENT DISCLOSURE)

**Date:** 2026-12-11  
**Role:** VS-MEDICAL-DATA-LEAD (Resuming packet `_inbox_from_L1/MD-2026-12-11-034.json`)  
**Verdict:** **PASS** for project-root `raw.md` / `raw_refined.md` multi-source session reconstruction using the local snapshot, complete evidentiary metadata, and 21/21 independent verifier checks passed.

---

## 0. Mandatory Incident Disclosure

1. **Path and Overwrite Incident:**  
   - During initial MD-034 reconstruction execution, the reference builder script used absolute paths targeting `/Users/srujansai/Desktop/VS R&D CP/`, which inadvertently overwritten CP's original `raw.md`, `raw_refined.md`, and evidence metadata with Medical test artifacts.
2. **Restoration and Rebuilding:**  
   - L1 and local procedures preserved and restored CP's original raw artifacts to their exact evidentiary hashes (`466d5da8…` and `5e263859…`), rebuilt CP evidence (`02d286fd…`, passing 21/21), and corrected all four reference builder/verifier script paths to resolve locally to the project root (`/Users/srujansai/Desktop/Med Dataset/`).
3. **Local Medical Verification:**  
   - With the missing project-local OpenCode snapshot (124 files, 696 source user messages) present, local verification executes successfully and passes **21/21 checks** (`verify_raw_owner_inputs_2026-12-10.py` exits with code 0).

---

## 1. Inventory & Evidentiary Metadata (G-PHI Compliant)

- **Evidence Path (Local):** `research_notes/intention_review/RAW_INPUTS_EVIDENCE_2026-12-10.json`
- **`raw.md`:**  
  - Bytes: `5,043,902`  
  - SHA-256: `466d5da831fffccc52d76f6d3391728ffa0e6e3ac42f17dab10bb2e589ce9c1e`
- **`raw_refined.md`:**  
  - Bytes: `218,511`  
  - SHA-256: `5e263859af8052f403719025842e8bc4e84c1aa912f084fc6b764ffe0348353d`
- **Verifier Status:** `21/21 checks passed` (`verify_raw_owner_inputs_2026-12-10.py` exited with code 0).

---

## 2. Privacy, Gates & Idle-Restart Status
- **G-PHI Compliance:** Strict compliance maintained. No patient audio, patient text, or raw session message content is exposed in prompts, tool results, or CP returns.
- **Gates:** Live detector (`dea4fa66`), MD-031 experimental sidecar, holdouts, and all sealed returns remain untouched and fully preserved.

---

## 3. Artifacts and Delivery
- Project-Root Artifacts: `raw.md`, `raw_refined.md`
- Evidence Metadata: `research_notes/intention_review/RAW_INPUTS_EVIDENCE_2026-12-10.json`
- Integrated Return & CP Copy:
  - Workspace: `05_returns/medical_dataset/MD-2026-12-11-034_return.md`
  - CP Target: `/Users/srujansai/Desktop/VS R&D CP/05_returns/medical_dataset/MD-2026-12-11-034_return.md` (verified via `cmp`)
- **Return SHA-256 Hash:** `3fa4978be6c340916e788bc59e120f269a84b065a2d67a9cf518f8e79b8a3e74`
- Status Log: Appended in `harness/STATUS.log`.
