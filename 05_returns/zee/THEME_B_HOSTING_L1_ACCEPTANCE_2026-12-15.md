# ZEE Theme B — Hosting L1 Acceptance Review

**Reviewer:** ZEE-L1-BOSS `b0eedd8d-c199-4880-b653-508e785852be` (independent probes, 2026-12-15 ~00:40 IST)
**Reviewed candidate:** Hosting L0 `be3deaf9-3163-4038-a4a0-02de5aa00a60` — `05_returns/zee/THEME_B_HOSTING_RETURN_2026-12-15.md`
**L2 directive:** ZEE-B-2026-12-14-HOSTING-001 + follow-up metric-correction order.

## VERDICT: **HOSTING ACCEPTED.** Metric-naming correction REPRODUCED and now measured independently by L1.

---

## 1. Independent verification performed (no service stopped, no index write)

| Check | Method | Result |
|---|---|---|
| Service liveness | SSH `ps -p 2678357`, `ss -ltn` | **RUNNING** (uptime 31+ min), `LISTEN 127.0.0.1:8101` only |
| Index immutability | `sha256sum video_index.sqlite3` | `d6b0aa45c75ad764acff36e2841cb19573c46d0e749c1a1b83dece7aae8a6313` — identical to hosting return's pre/post value |
| Health via fresh tunnel | L1 opened own tunnel on local port **8199** (not 8101, not the L0's tunnel), `GET /health` | HTTP 200; `frame_rows 180`, `transcript_rows 3`, 60/60/60 per video, emotion distribution matches accepted DB |
| Live rank reproduction | All 14 accepted queries re-issued through L1's own tunnel (`/search?q=…&top_k=10`) | **14/14 per-query video AND timestamp ranks identical to the accepted artifact** (`eval_theme_b_180.json` per_query). Zero mismatches. |
| Metric arithmetic | Recomputed from live ranks AND from accepted artifact ranks (both) | See §2 |
| Tunnel teardown | L1 killed own 8199 forward, re-checked | Remote service unaffected; 8101 still LISTEN |

## 2. Metric-naming correction — REPRODUCED BY L1, CONFIRMED

Root cause verified in evaluator source (`eval_theme_b.py`):
- Line 62: `def evaluate_queries(..., top_k: int = 10)` — default **10**.
- Lines 80–81: `hit5_v = first_v is not None and first_v < top_k` — the `hit_at_5` fields are computed against the **top-10** list.
- `mrr_at_5` likewise uses untruncated reciprocal rank over the top-10 list.

Recomputation from the accepted artifact's own per-query ranks (`timestamp_rank_first = [7, None, 1,1,1,1,2,1,3,1,1,7,2,1]`), and independently from **live API responses through L1's own tunnel**:

| Metric | Accepted label ("hit_at_5") | Literal top-5 | Correct reading |
|---|---|---|---|
| Video Hit@5 | 1.0000 | 14/14 = 1.0000 | label OK (14 ranks all ≤5) |
| Video MRR@5 | 0.9429 | 0.9429 | label OK |
| **Timestamp Hit@5** | **0.9286 (mislabel)** | **11/14 = 0.7857** | accepted number is Hit@**10** |
| **Timestamp MRR@5** | **0.6871 (mislabel)** | **0.6667** | accepted number is MRR@**10** |
| Timestamp top-1 | 0.5714 | 0.5714 | unchanged |
| Video top-1 | 0.9286 | 0.9286 | unchanged |

L1 arithmetic agrees with L2's `THEME_B_METRIC_CORRECTION_2026-12-15.json` (issued 00:21 IST) on every value, including truncated MRR@5 = 0.6667.

**Binding correction for all external statements (incl. the Nilesh draft):**
- Timestamp retrieval on the 180-frame index: **literal Hit@5 = 0.7857, literal MRR@5 = 0.6667**.
- If citing 0.9286 / 0.6871, they must be labeled **Hit@10 / MRR@10**.
- The sealed Theme B return (`THEME_B_RETURN_2026-12-14.md`) remains **preserved unmodified** as history; this correction is append-only. The evaluator code itself is also left untouched — the correction is to *naming in external claims*, not a code rewrite.

## 3. Hosted-service quality gates (all pass)

- 14/14 queries reproduce accepted ranks exactly through the live HTTP path (video rank and timestamp rank).
- Served latency p50 21.0 / p95 85.2 / p99 94.9 ms — sub-second gate holds with >10× margin; accepted baseline metrics unchanged (no new accuracy/latency claim).
- Loopback-only bind confirmed: external probes to `100.105.243.101:8101` and LAN time out.
- CPU-only (`CUDA_VISIBLE_DEVICES=""`, zero VRAM contribution; only Nilesh's two venvs on GPU).
- No reindex, no new models, read-only DB fd, no WAL creation.

## 4. Acceptance decision

1. **Hosting L0 candidate `be3deaf9` — ACCEPTED.** Service stays running (PID 2678357). Port **8101** is the deliverable for Srujan to forward to Nilesh. The tunnel command in the hosting return §2 is evidence-backed (L0 executed it end-to-end; L1 re-verified health + ranks through an independent tunnel).
2. **Metric-label correction — ISSUED.** `THEME_B_METRIC_CORRECTION_2026-12-15.json` (L2) is independently confirmed by L1 live probing. The correction is distinguished from the hosting acceptance: it concerns the *earlier accuracy artifact's naming*, not the hosting work, and does not regress or rewrite the sealed return.
3. **Nilesh communication:** L1 has verified the numbers that may be quoted. The corrected line for any external draft: *"Retrieval: video-level Hit@5 100%, timestamp-level literal Hit@5 78.6% (Hit@10 92.9%); end-to-end query latency p50 ~15 ms, p99 ~22 ms in-process / ~95 ms over HTTP; emotion filter exact (0 leaks) but emotion labels remain weak (0.111 agreement) — filter ≠ tagging accuracy."* The existing draft `NILESH_HOSTING_AND_METRIC_CORRECTION_DRAFT_2026-12-15.txt` already carries the corrected numbers and correct labels.

## 5. Evidence artifacts (L1 probes, this review)

- `/tmp/live_rank_probe2.py` (L1's own probe; also mirrored as `video_finder/backend/verify/live_rank_probe2.py`)
- `/tmp/live_probe_ranks2.json` — 14/14 live ranks, zero mismatch vs accepted artifact
- `/tmp/eval_theme_b_180.json` — copy of accepted artifact fetched read-only from VaultStack
- SSH tunnel: local 8199 → VaultStack 8101, opened and closed by L1 (service untouched)

**No duplicate GPU jobs, no Nilesh processes touched, no external sends, no artifact deletions.**
