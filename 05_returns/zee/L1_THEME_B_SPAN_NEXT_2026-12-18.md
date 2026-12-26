# L1 Theme B — SPAN NEXT return — 2026-12-18

Status: **BLOCKED for any new score.**

Dispatch written: `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L0-THEME-B-SPAN-NEXT-2026-12-18.md`

Sources (read only; nothing executed, nothing restarted):

- `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L2_NILESH_SERVER_CHECK_2026-12-18.md`
- `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1_THEME_B_RAMP_HOLD_2026-12-17.md`

## Measured health facts carried into the protocol

- **Nilesh SceneSeek 8100** (PID 1860954, up 14h31m): HTTP 200, status `degraded` — **embed_server false**; **asr_enabled true, asr false, asr model `large-v3` not present**; qdrant true, ollama true, vlm `qwen2.5vl:7b` present; index_version `v1-265c154facf4`.
- **Our 8101 host** (PID 2678357, up 3d01h): HTTP 200, status `ok` — 180 frames (big_buck_bunny 60, sintel 60, tears_of_steel 60), 3 transcripts on tears_of_steel; index read-only, no reindex, CPU only. Read-only check, **not a held-out score**.
- 8095 Nilesh contract-ocr (PID 578525, up 4d): HTTP 200, `ok`. 8096 Nilesh contractzee (PID 1884011, up 3d): UI HTTP 200, `/health` 404.
- **Both new-holdout files ABSENT** — fresh path check 2026-12-17 and again 01:28 IST 2026-12-18:
  - `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/ground_truth_rev3/private_holdout_route_intent_rev3_v1.json`
  - `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/ground_truth_rev3/ADJUDICATION_MANIFEST.json`
  - ZIP SHA-256 unchanged: `8f30a3ce8ab55f1004ab40fea7782a4ce2db9e68fcf2c7de246ccb51473f0fc8`.

## Next enhancement recorded in the protocol (not a claim of proof)

1. Restore embed_server on 8100. 2. Restore asr `large-v3` on 8100. 3. Obtain the new non-overlapping holdout (both files above). 4. Only then any fusion test, under a separate protocol.

No score, no run of `NEXT_HYPOTHESIS.txt`, no V5 rerun, no SSH, no service restart, no new agents, no messages, no Nilesh zip rebuild happened in this session. Stopping here.
