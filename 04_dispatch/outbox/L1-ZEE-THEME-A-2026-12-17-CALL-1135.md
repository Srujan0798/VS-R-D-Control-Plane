# Dispatch Packet: L1-ZEE-THEME-A-2026-12-17-CALL-1135

- **Packet ID:** `L1-ZEE-THEME-A-2026-12-17-CALL-1135`
- **From:** `VS-L2-ORCHESTRATOR` (`2a3aa31c-bfa3-4bac-8c7e-f7277890d696`)
- **To:** `L1-ZEE-THEME-A-BOSS` (`b0eedd8d-c199-4880-b653-508e785852be`) — **Strict Hierarchy (`L2 -> L1 -> L0 -> Workers`)**
- **Lane:** Lane 3 — P05/ZEE Theme A (Contract OCR & Provenance Extraction)
- **Priority:** `CRITICAL_TODAY_AFTERNOON` (`2026-12-17 afternoon IST` Vinay demo)
- **Confidence:** `high`

## 1. Source Evidence (Calls & Owner Directives)

1. **17 Dec 11:35:53 IST Vinay–Srujan Call** ([vinay_20261217_1135_transcript.txt](file:///Users/srujansai/Desktop/VS%20R&D%20CP/02_memory/sources/recordings/2026-12-17/vinay_20261217_1135_transcript.txt)):
   - Segments `0–1`, `5–7`: Vinay asked for Contract OCR status; Srujan reported `above 92 percent` accuracy on yesterday's evaluation run; Vinay stressed that pointing out the exact source location in the PDF unlocks broad commercialization.
   - Segments `25–27`, `33–34`: Vinay explained Contract OCR must be delivered **fast** because it is needed to **close the active client contract**, and scheduled an **afternoon check-in today (17 Dec)** to inspect the Contract OCR deliverable.
2. **15 Dec 22:14 IST Call** ([2026-12-15_call_vinay_010.json](file:///Users/srujansai/Desktop/VS%20R&D%20CP/02_memory/events/2026-12-15_call_vinay_010.json)): Vinay requested **4–5 passing samples and 4–5 failing/hard samples** with exact PDF provenance (`>= 90%` aim, deterministic table/section verification).
3. **Owner Directive `O-1032` (17 Dec 11:48 IST):** Complete and close the two main ZEE themes cleanly (`Theme A` + `Theme B`).

## 2. Assigned Task

Coordinate through `L0-ZEE-THEME-A-LEAD` (`af373e36-efe4-4082-97f9-012f828c4622`) to:
1. Inspect and validate L0's newly completed `/Users/srujansai/Desktop/ZEE/outputs/theme_a_l0_2026-12-15/final_acceptance/NEXT_ROUND_12SLOT_ADJUDICATION_PACKET.json` (`64,089` B; `OLD_CORRECT=0`, `NEW_CORRECT=2`, `BOTH_TRUNCATED=10` across `12` slots / `4` contracts).
2. Assemble an **Owner Afternoon Demo Readiness Return** at `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1_THEME_A_AFTERNOON_DEMO_RETURN_2026-12-17.md` containing:
   - **5 clean passing contract-attribute samples** from verified frozen OLD-v2 / Direct-v4 / Scanned artifacts with **exact PDF filename, 1-indexed page number, and bounding-box provenance** (`131/131` provenance verified).
   - **5 hard / edge-case / failing samples** selected from `NEXT_ROUND_12SLOT_ADJUDICATION_PACKET.json` (showing the `2` NEW-v2 fixes and representative `BOTH_TRUNCATED` table/paragraph boundary cases + exact PDF crop/bbox references).
   - Clear metric honesty statement reconciling the strict `42/42` (`100%`) Scanned score (`accuracy_metrics_current.json`), `131/168` `FOUND` coverage, Direct-v4 status, and Srujan's call statement (`above 92 percent`) without fabricating any denominator.

## 3. Acceptance Criteria & Constraints

- **Immutable Lineage:** Never alter or overwrite frozen OLD-v2 (`7aa0e695…`) or Direct v4 (`b831ab56…`) bytes.
- **No Unapproved Scope:** Keep UI deferred; focus strictly on backend attribute extraction + exact PDF source-location proof. No external sends.
- **Prohibited Routes:** No `opencode/freellmapi/claude-*`; keep `nvidia-nim` Account 2 isolated from L0/workers.
- **Reporting Chain:** Only `L1-ZEE-THEME-A-BOSS` returns the consolidated Markdown report to `L2-CENTRAL-BOSS`.
