# Dispatch Packet — L0-THEME-B-SPAN-NEXT-2026-12-18

- **Task:** `ZEE-B-SPAN-NEXT-01`
- **From:** Theme B L1 → L0
- **Hierarchy:** L2 (Nilesh server check 2026-12-18) → Theme B L1 → L0
- **Priority:** HIGH / bounded protocol, non-mutating at issue
- **Confidence:** high — every fact below is measured and cited from two return files
- **Status at issue: BLOCKED for any new score.**

## Sources (read these; do not restate anything beyond them as new claims)

- `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L2_NILESH_SERVER_CHECK_2026-12-18.md` (2026-12-18 01:32 IST, read-only SSH check; nothing restarted; V5 not run)
- `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1_THEME_B_RAMP_HOLD_2026-12-17.md`

## Measured facts to carry forward (unchanged)

### Nilesh SceneSeek 8100 — degraded

- PID 1860954, up 14h31m, HTTP 200, status `degraded`.
- **embed_server false** — this is the root of the degraded state.
- **asr_enabled true, asr false, asr model `large-v3` not present.**
- qdrant true; ollama true; vlm `qwen2.5vl:7b` present; index_version `v1-265c154facf4`.

### Our 8101 host — ok, read-only

- PID 2678357, up 3d01h, HTTP 200, status `ok`.
- 180 frames: big_buck_bunny 60, sintel 60, tears_of_steel 60. 3 transcripts, only on tears_of_steel.
- Index read-only, no reindex, CPU only.
- This is a read-only host check, **not a held-out score**.

### Adjacent services (context only)

- 8095 Nilesh contract-ocr: PID 578525, up 4d, HTTP 200, status `ok`.
- 8096 Nilesh contractzee: PID 1884011, up 3d, UI HTTP 200, `/health` 404.

### New-holdout files — both absent

- `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/ground_truth_rev3/private_holdout_route_intent_rev3_v1.json` — ABSENT (fresh path check 2026-12-17; still absent at 01:28 IST 2026-12-18).
- `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/ground_truth_rev3/ADJUDICATION_MANIFEST.json` — ABSENT (same checks).
- ZIP SHA-256 unchanged: `8f30a3ce8ab55f1004ab40fea7782a4ce2db9e68fcf2c7de246ccb51473f0fc8`.

### Standing state

- **BLOCKED for any new score.** The 8101 `ok` is not a score. The 8100 `degraded` is not a score. Nilesh's 17:53 ask ("have you checked mine") is answered by the 8100 check itself.

## Next enhancement (next step, NOT a claim of proof)

Gated sequence; each step only after the previous one is measured complete:

1. **Restore embed_server on 8100** so `embed_server` is true and status leaves `degraded` on that axis. Service restoration only — it proves nothing about accuracy.
2. **Restore the ASR path on 8100**: asr model `large-v3` is currently absent and `asr` is false under `asr_enabled true`.
3. **Obtain a new non-overlapping holdout** — both files above present in `ground_truth_rev3` (holdout + `ADJUDICATION_MANIFEST.json`) — before any fusion test.
4. **Only then** may a fusion test be scheduled, on the new non-overlapping holdout, under a separate protocol.

No step above asserts accuracy, closure, or GO. None of them is evidence for fusion. The restore steps on 8100 (server `srujan@100.105.243.101`, host `vaultstackai`, key `~/.ssh/vinay_ocr_rsa`) require explicit owner authorization at execution time; this packet does not grant it.

## Hard boundaries

- No new score, no eval run, no V5 rerun, no run of `NEXT_HYPOTHESIS.txt`.
- No SSH, no service restart, no model pull, no reindex, no mutation of 8100 or 8101 from this packet.
- No new agents, no messages to any party, no rebuild or resend of the Nilesh handoff zips.
- Sealed V5 `15/15 PASS / NO-GO — preserve baseline` remains unchanged.
- If any fact above cannot be reproduced by reading the two source files, return the exact mismatch; do not force a pass.

## Required output

- `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0_THEME_B_SPAN_NEXT_2026-12-18.md` — echo the measured facts with their source files, confirm the gate order 1→4, state BLOCKED for any new score, and stop.
