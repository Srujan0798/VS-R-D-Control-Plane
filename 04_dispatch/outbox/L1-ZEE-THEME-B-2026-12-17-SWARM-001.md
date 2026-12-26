# L1 SWARM DISPATCH PACKET — `L1-ZEE-THEME-B-2026-12-17-SWARM-001`

**Destination Lane:** Lane 4 — P05/ZEE Theme B: Video Finder (`/Users/srujansai/Desktop/ZEE/video_finder`)  
**Assigned L1 Boss:** `L1-ZEE-THEME-B-BOSS` (`86136f54-b8aa-4f2b-a4f7-1c1db6f41876`)  
**Assigned L0 Lead:** `L0-ZEE-THEME-B-LEAD` (`be3deaf9-3163-4038-a4a0-02de5aa00a60`)  
**Target Workers (`W1`–`W4`):** `ZEE-B-W1-INDEX`, `ZEE-B-W2-SCHEMA`, `ZEE-B-W3-VERIFIER`, `ZEE-B-W4-HOSTING`  
**Task ID:** `ZEE-B-NEXT-01` | **Priority:** HIGH | **Confidence:** HIGH  

---

## 1. Governing 3-Protocol Mandate (Read Before Acting)

Execute under ALL THREE owner-mandated protocols:
1. **17 December 2026 Master Execution Directive** (`raw.md` `O-1030`, §7 Lane 4): Reconstruct requirements from actual calls, messages, ZIP, and examples; define exact I/O contract, format constraints, capability inventory, evaluation metrics, and smallest demonstrable vertical slice (do NOT invent requirements from the word "Video").
2. **Owner Concerns & Continuous Swarm Protocol** (`00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` `R1–R31` & `01_portfolio/CONTINUOUS_AGENT_SWARM_PROTOCOL.md`): 4 bounded worker roles, independent verifier != generator, 75–85% evolution.
3. **Vigilante V & Updated Memory** (`00_governance/VIGILANTE_V_VS_RDCP_FOUNDATIONAL_PROTOCOL.md`, updated `raw.md` `O-0569`–`O-1031`, updated `raw_refined.md`, `00_raw_collection/06_zee/raw.md`, `/Users/srujansai/Desktop/ZEE/video_finder/raw_refined.md`).

---

## 2. Verified Baseline (Sealed V5 NO-GO Preserved — 0 Extra Model Invocations)

- Bounded demo return: `05_returns/zee/THEME_B_RETURN_2026-12-14.md` (`94d1aa38…`, 180-frame index + 3 transcripts on VaultStack loopback `127.0.0.1:8101`)
- Append-only metric correction: `05_returns/zee/THEME_B_METRIC_CORRECTION_2026-12-15.json` (`abe87d74…`, literal `Hit@5=0.7857`, `MRR@5=0.6667`, `Hit@10=0.9286`)
- Hosting acceptance: `05_returns/zee/THEME_B_HOSTING_L1_ACCEPTANCE_2026-12-15.md` (`d367155c…`)
- Sealed V5 verdict: `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/release_integrity/L1_V5_BOUNDED_INDEPENDENT_VERDICT.json` (`1e9f4047…`, 15/15 arithmetic integrity PASS, **NO-GO — preserve baseline**) & `05_returns/zee/THEME_B_V5_FINAL_RELEASE_DECISION_2026-12-16.md` (`4274f7ee…`)

---

## 3. Precise Assignment (`ZEE-B-NEXT-01`)

- **L1 (`86136f54`):** Reconstruct source requirements from actual Vinay/Nilesh calls, WhatsApp, and `/Users/srujansai/Desktop/ZEE/video_finder/raw.md` + `raw_refined.md`. Instruct `L0-ZEE-THEME-B-LEAD` (`be3deaf9`) to execute the next-round non-invasive contract & architecture work.
- **L0 (`be3deaf9`):** Coordinate 4 bounded workers (`W1–W4`):
  1. Document the complete verified Video Finder I/O contract, supported video/frame/audio format constraints, capability inventory (SigLIP2 + MiniLM + Whisper + emotion classifier), evaluation metric rules (`Hit@5`, `MRR@5`, timestamp vs video-level), and smallest demonstrable vertical slice.
  2. Author the **Theme A + Theme B Schema Compatibility Contract** (bridging Contract OCR provenance entities + Video Finder timestamp/emotion/geography metadata for the deferred Second Brain integration).
  3. Record exact next-stage leakage-free evaluation design addressing Nilesh's 3 technical suggestions (calibrated visual/text fusion, voice-vs-visual query routing, top-k reranker) without touching the sealed 14 queries or rerunning frozen V5.
  4. Independent verifier (`W3`, distinct model) verifies zero mutation of sealed V5 (`1e9f4047…`) and `8101` service state.
- **Output Path:** `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/NEXT_ROUND_COMPATIBILITY_CONTRACT.json`

---

## 4. Acceptance Criteria & Hard Boundaries

- **STRICT HIERARCHY:** `Worker -> L0 -> L1 -> L2 -> Owner`. L0 reports to L1 only; L1 reports to L2 only on whole verified completion or owner blocker.
- **ZERO EXTRA V5 RUNS:** Do NOT re-invoke frozen V5 evaluation or touch `8101` index/WAL/SHM or Nilesh's `8100` processes.
- **SECOND BRAIN MAIN CONTRACT REMAINS ON HOLD.**
- **PROHIBITED ROUTES:** Never use `opencode/freellmapi/claude-*` or distribute `nvidia-nim` Account 2 to L0/workers. No external sends.
