# Portfolio Call Report — 7 December 2026 (Call 11)

**Event ID:** `2026-12-07_call_vinay_003`
**Sources:** `Vinay Gahlot(07976828201)_20261207122532.mp3` (recorded tail 4m 24s, `02_memory/sources/transcripts/local_whisper/Vinay_Gahlot_07976828201__20261207122532.txt`) + Srujan's expanded account of the unrecorded first 16 minutes (`02_memory/sources/transcripts/provided/2026-12-07_1225_unrecorded_16min_srujan_account.txt`).

---

## 1. What happened (short, source-grounded)
A ~20-minute call with Vinay Gahlot (only the final 4m 24s recorded; first 16 minutes reconstructed from Srujan's immediate post-call accounts):
- **Laptop:** Resolved with no remaining technical issue.
- **RAG-RL (10–12 min of the first 16 min):** Srujan cited internal telemetry (`"version 18"`, `"9 checks in 2025 and 2023"`, `"959k / 1 lakh"`, and `"we are not doing RL / RL is not working"`). Vinay pushed back strongly: standard RAG/rules anyone can do; the MIT professor (who wrote early JEV work before JEV took off) wrote a RAG+RL paper the market hasn't adopted yet; Vinay asked what new RL method we are running, how Qwen compares to Kimi, where the Reliance data came from, and how experiments turn into an executable commercial product to show clients and earn revenue. Asked directly about RL fundamentals, Srujan answered: `"I haven't done any core rl"` (tail `02:15–02:30`).
- **Vault Vision (first 16 min):** Vinay scolded Srujan for stopping Vault Vision after Bodhan's licence drop rather than requesting the Vaultstack GPU server directly and resuming fine-tuning on the post-Bodhan open-source variants to beat Sarvam and finish the product.
- **Medical Dataset (tail `00:11–01:46`):** Vinay rejected a written report and asked directly for the PII-removed audio samples from the exact recordings he shared (`"I need to listen to those audio samples"`).
- **Communication / Ownership:** Srujan directed L1 (`VS-PORTFOLIO-ORCHESTRATOR`) to stop feeding even him back-end harness logs and act strictly as his R&D Owner replica.

## 2. Decisions / commitments (exact speaker and evidence)
- **Vinay Gahlot (tail `02:30–03:42`):** Srujan must spend focused time this week reading RL fundamentals deeply and running clean RL experiments so he can stand behind commercial results beyond AI-agent suggestions; Vinay will read RL in parallel and discuss.
- **Vinay Gahlot (tail `03:26–03:32`):** Pause heavy extra medical effort once the PII-removed audio samples are delivered (`"we not put much effort on it... once the basics are clear"`).
- **Srujan (tail `01:42–01:46`):** `"Those we have completed Vinay... I will send those"` (now actively finishing across the 4 Drive WAVs on his Mac so they can be sent today).
- **Srujan (Control-Plane Rule `PF-L14`):** L1 shields both Srujan and Vinay from back-end harness jargon (`VINAY_CEO_INTENT_AND_OWNERSHIP_PLAYBOOK.md`) while dispatching technical execution directly to the L0 leads.

## 3. Relationship / organisational context changes
- Relationship remains intact post-28/29 Nov resolution, **but Vinay is frustrated by stalled productization and technical jargon**.
- **Credibility risks flagged privately:** (a) promising Medical audio `"completed"` before running the blanker on the 4 real recordings; (b) saying `"no I'm not recording"` (`03:52–04:08`) while the 4m tail audio was active; (c) stale draft claim that the 2-lakh pages were missing locally (corrected).

## 4. RAG-RL
- **Dispatched (`delivered`):** `04_dispatch/outbox/RR-2026-12-07-021.json` → `VS-RAGRL-LEAD` (`712f033a-8291-4fef-8a11-8dc04e35be3b`, `codex/gpt-6-luna`).
- **Scope:** Keep frozen v18 (9/9) untouched; run Phase-2 Verifier-Rewarded RL retrieval experiment (exact arithmetic/scope verifier reward vs unverified online RL collapse) + sidecar non-bank corporate title expansion (`22/260` → `60+` path) + verify the 5 client/professor deliverables in `reports/`.

## 5. Medical Dataset
- **Dispatched (`delivered`):** `04_dispatch/outbox/MD-2026-12-07-018.json` → `VS-MEDICAL-DATA-LEAD` (`2c59440a-55d5-4248-9d7a-84afce93d725`, `opencode/tinsel-alpha-free`).
- **Status:** `dp_S1.blank.wav` (3.94 MB, 14 spans blanked, `blank_qc_bad=0`) is already generated; `pid 91393` stopped right after `dp_S1.blank.wav` because `deid_pipeline.py:729` doubled relative `outdir` paths. Lead is fixing line 729 + line 1006, running the remaining 3 Drive WAVs (`dp_S2`, `tc_S1`, `tc_S2`) offline, staging all 4 `.blank.wav` files in `Med Dataset/SEND_TO_VINAY/`, and pausing extra medical loops per `MD-L05`.

## 6. Vault Vision
- **Dispatched (`delivered`):** `04_dispatch/outbox/VV-2026-12-07-028.json` → `VS-VAULT-VISION-LEAD` (`35adcf29-05bc-4c2c-9ca2-d971ebe1c69c`, `opencode/opencode/subq-savant-1.4-free`).
- **GPU Access Verified:** Vinay already provided Linux GPU SSH access (`~/.ssh/vinay_ocr_rsa` → `srujan@100.105.243.101` over Tailscale); only local Tailscale login (`https://login.tailscale.com/a/g7694d5cd3e4344c9`) is needed on this Mac to connect. Lead is wiring `profile_1000_slice.csv` + 400 South labelled pages into `pilot_train.py`, building `run_6h_pilot_now.sh`, and staging the Vinay kit in `South/SEND_TO_VINAY/` (and mirrored in `VS R&D CP/SEND_TO_VINAY/`).

## 7. Risks, dependencies and ambiguities
- Rotate shared password and authenticator seed from WhatsApp lines 337–344.
- Unrecorded 16 min rests on Srujan's contemporaneous post-call account (`medium` confidence for exact phrasing).
- Medical `work/deid/` files still need Srujan's ear check before sending to Vinay.

## 8. Dispatch acknowledgements and pending items
- All 3 L0 project leads (`712f033a`, `2c59440a`, `35adcf29`) launched cleanly and running asynchronously (`notifyOnFinish: true`).

## 9. Exact next actions for Srujan
1. Wait for your running Medical audio job to finish all 4 files, listen to check zero leaked names/numbers, and send the 4 `.blank.wav` files to Vinay.
2. Send Vinay the upgraded `Portfolio note for Vinay - 2026-12-07.docx`, the 4 ready RAG-RL files, and the Vault Vision intern kit + direct GPU server request (`~40 GB` free).
3. Focus this week on core RL fundamentals + discussing the Phase-2 Verifier-Rewarded RL results with Vinay.
