# Nilesh shared-server check — 2026-12-18 01:32 IST

Status: PARTIAL

Owner statement this session: the Nilesh handoff zips were sent by the owner. That handoff is complete. This check does not rebuild them and does not send anything.

Server already on record: `srujan@100.105.243.101`, host `vaultstackai`, key `~/.ssh/vinay_ocr_rsa`. Same server Nilesh uses. Checked read-only over SSH at 2026-12-18 01:32 IST. Nothing was restarted. V5 was not run.

| Port | What | Result |
|---|---|---|
| 8100 | Nilesh SceneSeek, PID 1860954, up 14h31m | HTTP 200, status `degraded`. qdrant true, ollama true, vlm `qwen2.5vl:7b` present. embed_server false. asr_enabled true, asr false, asr model `large-v3` not present. index_version `v1-265c154facf4`. |
| 8101 | Our video host, PID 2678357, up 3d01h | HTTP 200, status `ok`. 180 frames, 3 transcripts. Videos: big_buck_bunny 60, sintel 60, tears_of_steel 60. Transcripts only on tears_of_steel, 3. Index read-only. No reindex. CPU only. |
| 8095 | Nilesh contract-ocr, PID 578525, up 4d | HTTP 200, status `ok`. |
| 8096 | Nilesh contractzee, PID 1884011, up 3d | UI HTTP 200. `/health` 404. |

Nilesh's 17:53 ask, "have you checked mine," is this 8100 check. His video service is up and degraded. That is not a new accuracy score. Theme B stays BLOCKED for any new score. The two holdout files were still absent at 01:28 IST.
