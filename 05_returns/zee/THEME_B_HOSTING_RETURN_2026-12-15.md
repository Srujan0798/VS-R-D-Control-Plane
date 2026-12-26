# ZEE Theme B — Video Finder Hosting Return

**Packet:** `ZEE-B-2026-12-14-HOSTING-001` (L2 → L1 `b0eedd8d…` → Theme-B hosting L0)
**Hosting L0:** `mavis` (root session `mvs_516c9f3801774a9d83228d6c245fe863`)
**Host:** `vaultstackai` (Tailscale `100.105.243.101`), user `srujan`
**Status:** **HOSTED AND RUNNING.** Service live on `127.0.0.1:8101`, PID `2678357`, verified against the unchanged accepted index. Nilesh was **not** contacted.

---

## 1. Headline facts for L1

| Item | Value |
|---|---|
| **Port (actual)** | **8101** (verified free before launch; bound to `127.0.0.1` only) |
| **PID** | **2678357** (also recorded at `logs/hosting_api_8101.pid`) |
| **Log path** | `/home/srujan/zee-video-finder/logs/hosting_api_8101.log` |
| **Launch command** | see §3 |
| **Bind** | `127.0.0.1:8101` — verified **not** reachable on `100.105.243.101:8101` or `192.168.1.13:8101` |
| **Compute** | CPU-only. `CUDA_VISIBLE_DEVICES=""`; `torch.cuda.is_available() == False`; visual tower on `cpu` |
| **Index state** | **Unchanged.** DB + both FAISS files byte-identical (sha256 verified) |
| **Reindex / new models** | **None.** No download at serve time; `HF_HUB_OFFLINE=1` |
| **Nilesh's 8100** | Untouched. `sceneseek` PID `2350575` alive on 127.0.0.1:8100 |

## 2. SSH tunnel instructions (evidence-backed — executed from the laptop, end to end)

Run on **Nilesh's machine**:

```bash
ssh -i ~/.ssh/vinay_ocr_rsa \
    -o StrictHostKeyChecking=no \
    -o UserKnownHostsFile=/dev/null \
    -o ExitOnForwardFailure=yes \
    -N -L 127.0.0.1:8101:127.0.0.1:8101 \
    srujan@100.105.243.101
```

Then, in a second terminal on Nilesh's machine:

```bash
curl -sS 'http://127.0.0.1:8101/health'
curl -sS --get --data-urlencode 'q=a giant white rabbit in a grassy meadow' --data 'top_k=3' \
     'http://127.0.0.1:8101/search'
```

**Verified:** I opened this exact forward from the laptop (`ssh` PID 10119 listening on local `127.0.0.1:8101`), issued real `/health`, `/search` and emotion-filter requests through it (all HTTP 200, correct video-level hits), then closed the tunnel cleanly. The remote service was unaffected by the tunnel teardown.

## 3. Reproducible launch command

```bash
cd /home/srujan/zee-video-finder/backend
LOG=/home/srujan/zee-video-finder/logs/hosting_api_8101.log
PIDF=/home/srujan/zee-video-finder/logs/hosting_api_8101.pid
CUDA_VISIBLE_DEVICES="" nohup /home/srujan/zee-video-venv/bin/python -u \
    hosting_api.py --host 127.0.0.1 --port 8101 >> "$LOG" 2>&1 &
echo $! > "$PIDF"
```

The process is detached via `nohup` + `&`, so it outlives this agent turn. A `hosting_api.py` guard refuses any non-loopback host.

## 4. What was built (smallest usable test interface)

Only one new file was added, `backend/hosting_api.py` (13.4 KB). It contains **no new retrieval logic and no new models** — it imports the already-accepted code paths unchanged:

* `real_index_eval.load_rows` — reads the accepted SQLite index
* `real_index_eval.TextModel` — `all-MiniLM-L6-v2` text encoder (CPU)
* `real_index_eval.rrf_rank` — the canonical RRF fusion over caption + visual + transcript streams
* `zee_pipeline.visual_encoder` — SigLIP2 text tower (CPU)

HTTP layer is **Python standard library only** (`http.server.ThreadingHTTPServer`). No package was installed — `uvicorn` is absent from Srujan's venv and installing it was unnecessary.

### Endpoints

| Endpoint | Purpose |
|---|---|
| `GET /health` | liveness, index counts, runtime model/device facts |
| `GET /stats` | index counts + emotion distribution |
| `GET /search?q=…&top_k=…&emotion=…` | hybrid search (caption + visual + transcript, RRF k=60) |
| `GET /frame/<frame_id>` | single frame row |
| `GET /transcript/<id>` | single transcript row |

### Response schema (`/search`, HTTP 200)

```jsonc
{
  "query": "a giant white rabbit in a grassy meadow",
  "top_k": 10,
  "emotion_filter": null,
  "result_count": 10,
  "results": [
    {
      "id": "big_buck_bunny:000056",
      "row_type": "frame",              // or "transcript"
      "video_id": "big_buck_bunny",
      "video_path": "...",
      "start": 56.0,                   // frame timestamp, or transcript start
      "end": 57.0,                     // frame timestamp + 1.0
      "caption": "A white rabbit stands in a grassy field ...",
      "frame_path": "...",
      "dominant": "disgust",           // frames only
      "emotion": {"anger":0.0, ...},   // frames only, 7 labels
      "scores": {"caption_sim": 0.41, "visual_sim": 0.33}
    }
  ],
  "timing_ms": { "encode": 20.1, "rank": 0.46, "total": 20.55 },
  "http_latency_ms": 20.66
}
```

Transcript rows carry `text` instead of `caption`/`dominant`/`emotion`. Errors return HTTP 400 with `{"error": "…"}`.

## 5. Test evidence — real HTTP searches

### 5.1 Index counts reproduced exactly

| Metric | Served value | Accepted baseline | Match |
|---|---|---|---|
| frame rows | 180 | 180 | ✅ |
| transcript rows | 3 | 3 | ✅ |
| frames per video | BBB 60 / sintel 60 / ToS 60 | same | ✅ |
| transcripts per video | ToS 3 | same | ✅ |
| dominant distribution | joy 9, disgust 115, neutral 24, fear 27, surprise 2, anger 1, sadness 2 | same | ✅ |

### 5.2 Per-query cross-check against the accepted baseline — **14/14 exact**

The exact 14 accepted ground-truth queries (`backend/ground_truth_eval.json`) were issued to the live HTTP service and the API's rank of the correct video compared with the rank recorded in `logs/eval_theme_b_180.json`.

| id | query | video rank (accepted → API) | ts rank (accepted → API) | |
|---|---|---|---|---|
| q13d | robots memory synced and locked | 1 → 1 | 7 → 7 | ✅ |
| q14d | this is pretty freaky | 5 → 5 | None → None | ✅ |
| q01 | a giant white rabbit in a grassy meadow | 1 → 1 | 1 → 1 | ✅ |
| q02 | a rabbit sleeping inside a dark burrow | 1 → 1 | 1 → 1 | ✅ |
| q03 | butterflies flying over a flower meadow | 1 → 1 | 1 → 1 | ✅ |
| q04 | a burrow entrance under a large tree | 1 → 1 | 1 → 1 | ✅ |
| q05 | two people struggling over a staff in the snow | 1 → 1 | 2 → 2 | ✅ |
| q06 | a young woman with red hair collapsed on the snow | 1 → 1 | 1 → 1 | ✅ |
| q07 | a lone traveler walking through a snowstorm | 1 → 1 | 3 → 3 | ✅ |
| q08 | a warm light glowing in a frozen mountain landscape | 1 → 1 | 1 → 1 | ✅ |
| q09 | a scientist working with holographic screens in a lab | 1 → 1 | 1 → 1 | ✅ |
| q10 | a large robot fighting in a ruined city at night | 1 → 1 | 7 → 7 | ✅ |
| q11 | a soldier aiming a futuristic sniper rifle | 1 → 1 | 2 → 2 | ✅ |
| q12 | people resting inside an industrial machine pod | 1 → 1 | 1 → 1 | ✅ |

**Zero mismatches.** Metrics re-derived from the API responses:

| Metric set | Hosted API | Accepted baseline | Match |
|---|---|---|---|
| video-level top1 | 0.9286 | 0.9286 | ✅ |
| video-level hit@5 | 1.0000 | 1.0000 | ✅ |
| video-level MRR@5 | 0.9429 | 0.9429 | ✅ |
| timestamp top1 | 0.5714 | 0.5714 | ✅ |
| timestamp hit@5 | 0.9286 | 0.9286 | ✅ |
| timestamp MRR@5 | 0.6871 | 0.6871 | ✅ |

### 5.3 Emotion filter — mechanically exact

The exact 3 accepted filter cases (baseline `top_k=10`):

| emotion | query | API rows | accepted rows | filter leaks | accepted leaks |
|---|---|---|---|---|---|
| sadness | a girl lying exhausted in the snow | 2 | 2 | 0 | 0 |
| joy | a rabbit with butterflies | 9 | 9 | 0 | 0 |
| fear | the snowy battle scene | 10 | 10 | 0 | 0 |

Only rows whose `dominant` equals the filter are ever returned — verified with zero leaks.

### 5.4 Measured latency (hosted service, warm encoders)

| Path | p50 | p95 | p99 | mean | max | samples |
|---|---|---|---|---|---|---|
| end-to-end (encode + rank) | 21.0 ms | 85.2 ms | 94.9 ms | 27.9 ms | 96.7 ms | 50 |
| accepted baseline (for reference) | 15.01 ms | 15.44 ms | 21.67 ms | 15.21 ms | — | 140 |

The served figure is modestly higher than the accepted in-process figure because it includes the HTTP layer and the `encode` step measured server-side per request (the accepted artifact's `rank` path was partly pre-encoded). **The accepted demo metrics are unchanged by hosting** — no new accuracy or latency claim is made. Sub-second gate holds with >10× margin.

Cold start (model load) was ~8.5 s at boot and is excluded from the per-request figures, as in the accepted baseline.

### 5.5 Error handling

| Request | Status | Body |
|---|---|---|
| `/search` with no `q` | 400 | `{"error": "missing required query parameter 'q'"}` |
| `/search?q=x&emotion=ecstatic` | 400 | `{"error": "emotion must be one of anger, disgust, fear, joy, neutral, sadness, surprise"}` |

### 5.6 Artifacts

| Path | Contents |
|---|---|
| `/home/srujan/zee-video-finder/backend/hosting_api.py` | the service (new) |
| `/home/srujan/zee-video-finder/backend/hosting_api_check.py` | HTTP verification suite (new) |
| `/home/srujan/zee-video-finder/backend/hosting_api_crosscheck.py` | baseline cross-check (new) |
| `/home/srujan/zee-video-finder/logs/hosting_api_8101.log` | service log + access trail |
| `/home/srujan/zee-video-finder/logs/hosting_api_8101.pid` | PID file (`2678357`) |
| `/home/srujan/zee-video-finder/logs/hosting_api_check.json` | machine-readable check output |
| `/home/srujan/zee-video-finder/logs/hosting_api_baseline_crosscheck.json` | per-query cross-check output |

Local mirrors: `/Users/srujansai/Desktop/ZEE/video_finder/backend/hosting_api{,_check,_crosscheck}.py`

## 6. Safety record (all verified, not asserted)

* **Index unmodified.** `data/video_index.sqlite3` sha256 `d6b0aa45c75ad764acff36e2841cb19573c46d0e749c1a1b83dece7aae8a6313` — identical before and after hosting. Both FAISS files hash-identical. The service holds the DB with a **read-only** fd (`lr-x------` in `/proc/2678357/fd/8`) and no `-wal`/`-shm` files were created in the live index dir.
* **No reindex, no new models.** `reindexed: false`, `models_downloaded_at_serve_time: false` in `/health`. `HF_HUB_OFFLINE=1` / `TRANSFORMERS_OFFLINE=1` set in the process env; the boot log shows the Hub was correctly refused and the cached MiniLM commit used.
* **No GPU work.** `nvidia-smi --query-compute-apps` lists only Nilesh's `asr-venv` (1870 MiB) and `embed-venv` (3748 MiB). Our process contributed zero VRAM; `torch.cuda.is_available() == False`.
* **No public bind.** `ss -ltnp` shows `LISTEN 127.0.0.1:8101`. Probing `100.105.243.101:8101` and `192.168.1.13:8101` from the laptop **timed out** — reachable only through the SSH tunnel.
* **Nilesh's processes untouched.** `sceneseek` (8100), `contractzee1308` (8096), `contract-ocr` (8095), `asr-venv` (11436), `embed-venv` (11435) all alive with unchanged uptime. Nothing was killed; the shared Ollama on 11434 and naresh's 11439 were not touched. The isolated Ollama on 11440 was not used by the hosted service (CPU-only path).
* **No external messaging.** No message to Nilesh, Vinay, or anyone else. The tunnel command in §2 is for Srujan to pass on.
* **No rm, no git push, no system service change, no credential disclosure.**

## 7. Limitations and caveats (honest)

1. **The index was not modified and its accuracy was not improved.** This is a hosting task: the service exposes the accepted 180-frame / 3-transcript index exactly as frozen at 22:08 IST. All baseline weaknesses in §5 of the Theme-B return still stand unchanged — in particular **emotion-label agreement with human visual labels is still 0.1111 (2/18)**. The emotion *filter* is exact, the emotion *labels* are not production-grade. Do not let Nilesh read "emotion filter works" as "emotion tagging is accurate."
2. **The accepted `hit_at_5` fields are really Hit@10 windows.** The accepted baseline computes `first_t < top_k` with `top_k=10`, so the accepted `hit_at_5` numbers use a 10-row window, not 5. My cross-check reproduces the accepted values by using the same semantics. Anyone re-deriving with a literal top-5 slice will see timestamp hit@5 = 0.7857 instead of 0.9286. This is a naming quirk in the accepted artifact, **not** a regression introduced by hosting, and I did not modify the accepted artifact.
3. **Transcript rows do not appear as top hits for the dialogue queries.** q13d ranks the correct *video* 1st and the transcript row lands at rank 7 behind visually similar frames; q14d ranks the video 5th with no timestamp hit. This matches the accepted baseline exactly (same ranks), so it is a property of the accepted index — 3 transcript rows competing against 180 frames — not of the hosting layer.
4. **Tiny corpus.** 3 videos × 60 s. Video-level hit@5 = 1.0 is partly an artifact of there being only 3 candidate videos. Not a production accuracy claim.
5. **Small-index fear count depends on `top_k`.** The index holds **27** fear-dominant frames; the accepted filter case reports 10 because the baseline ran with `top_k=10`. Requesting `top_k=50` returns all 27 with zero leaks.
6. **Single process, no concurrency control.** `ThreadingHTTPServer` with warm shared encoders. The encoders are not internally locked; concurrent heavy traffic could interleave. Fine for Nilesh's test traffic; not hardened for load.
7. **No auth, no rate limit.** Anything able to reach the port can query it. It is loopback-only, which is the intended boundary — keep it that way and do not add a public tunnel.
8. **Model weights are cached on the host.** The service needs `all-MiniLM-L6-v2` and `open_clip` SigLIP2 weights already present in the venv/ HF cache. If that cache is cleared, the service cannot restart offline.
9. **Service lifetime.** It is detached and survives this agent turn, but it is *not* a systemd service and will not survive a host reboot. If it dies, relaunch with the §3 command.
10. **Not a final UI.** No frontend work was done — per scope, Nilesh owns the serving app and React/TS frontend.

## 8. Recommended next step for L1

Srujan can forward §2 to Nilesh directly (the port is **8101**, not Nilesh's 8100). No agent contacted Nilesh.
