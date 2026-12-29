# L0-B Contract V3 — locally runnable pilot over the 4 authorized local MP4s

**Prepared by L1-B; revised 2026-12-29 so V3 does NOT block on owner-supplied Hindi TV episodes.** Dispatch only after V2 is returned and L1 verifies it. V3 runs 100% locally right now over the four authorized local fixtures (`big_buck_bunny`, `sintel`, `tears_of_steel`, `rwx_dan_manges`.mp4 in `ZEE/video_finder/data/videos/`), never port `8102`, no GPU on `vaultstackai`, no hosted inference, no acquisition, no production cutover.

## Client Hindi-serial metrics (O-1253)

Full-film Hindi serial metrics remain explicitly `NOT MEASURED`: Recall@10, temporal IoU ≥0.7, emotion agreement vs human IAA, indexing cost/source-hour, editor task time, language quality. No independent gold set, no authorized evaluated episodes, no approved budget/thresholds. A missing measurement is `NOT MEASURED`, never pass. The four local MP4s are labeled pipeline fixtures, not Hindi-TV evidence; no Hindi/serial retrieval quality claim is made.

## Preconditions (all satisfiable locally now)

1. V2 return complete, red-team accepted, reproducible; all fixture hashes, commands, exit codes and `NOT MEASURED` gaps recorded.
2. No owner-supplied episode is required. V3 operates only on the four authorized local fixtures. If the owner later clears a Hindi TV episode cut, a separate contract authorizes it.
3. Model routes run via `--agent opencode --keep-open` with `--model` spread across `nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b`, `nvds/nvidia/nemotron-3.5-super-vl-120b-a12b`, `freellmapi/auto`, `nvidia/thinkingmachines/inkling-2-mini`, `nvds/thinkingmachines/inkling-2-mini` so rate limits do not collide. Never `--agent codex`, `--agent claude`, or CLI `antigravity`; `openrouter/*` excluded (0 credits); NVIDIA `kimi-k3.1-pro`, `minimax-m3.1-flash`, `nemotron-3-ultra-550b-a55b` excluded (504/404).

## Six visible `--keep-open --agent opencode` workers in ZEE

Each owns only its matching `outputs/l1b/v3_2026-12-29/V3-<lane>/` and a per-worker spec at `ZEE/04_dispatch/v3_2026-12-29/V3-<lane>.md`. All six launch with `--environment local --keep-open --agent opencode`, models spread across the verified routes. Record every returned dispatch/task/terminal ID.

### Lane 1 — V3-audio-speech-layer: local audio stream probe + speech/music/silence segmentation
- CPU-local audio stream probe via ffprobe (codec, sample rate, channels, time base, duration).
- Energy/VAD speech-music-silence segmentation aligned to PTS-safe shots from the V2 shared SQLite evidence store (no time from frame index / nominal FPS).
- Offline local ASR only if a local tool exists without hosted API calls; otherwise segmentation-only, labeled as such.
- Outputs per-shot audio segments with PTS intervals, method/model version, config hash, confidence/uncertainty, review state.

### Lane 2 — V3-visual-cue-extractor: deterministic OpenCV per-shot visual cues
- Per-shot dominant color palette, brightness/contrast/motion intensity, aspect/framing heuristics, keyframe hashes.
- Stored as precomputed filterable facets in the shared SQLite evidence store.
- Deterministic: same shot + same source hash → same cues; keyframe hashes reproducible.

### Lane 3 — V3-multihop-narrative-graph: multi-shot scene grouping & temporal adjacency/entity co-occurrence
- Multi-shot scene grouping and temporal adjacency/entity co-occurrence graph queries in SQLite.
- Clubbed filters: e.g., high-motion + dark/city palette + audio peak within adjacent shots.
- Deterministic correction invalidation: an identity correction invalidates/recomputes appearances, graph events/relationships, search filters, synopsis claims and emotion timelines; no mixed versions across projections.

### Lane 4 — V3-synopsis-200-fix-and-otio: synopsis 200-char fix + editor-ready export
- Fix the V2 200-char base-citation overflow into the canonical synopsis engine so exact 200, 400, and 500 Unicode code-point outputs all pass cleanly with PTS citations under one documented rule (Python `len(str)` = code points; padding = single U+00B7 code point).
- Every factual clause cites evidence record/source PTS interval/time base; unsupported plot claims abstain/review.
- Export matched shot results to an editor-ready JSON / EDL / OpenTimelineIO-compatible cut list with PTS-safe timestamps (never frame/index ÷ nominal FPS).
- Command asserts exact 200/400/500 code-point lengths and exit 0.

### Lane 5 — V3-unified-bench-and-cli: single runnable CLI + pytest regression suite
- Single runnable `tb_v3_cli.py` with subcommands: `index`, `query`, `synopsis`, `export-edl`, `bench`.
- Automated `pytest` regression suite measuring cold/warm p50/p95 filter+graph query latency; p95 target <800 ms, claimed only if command output reproduces it.
- Reports warm/cold p50/p95, sample count, failures, machine/runtime details, per-channel/fused results, query/run/index/config hashes, no-match/abstention path.
- Retrieval quality `NOT MEASURED` without independent gold labels; no fixture benchmark presented as full-film quality.

### Lane 6 — V3-red-team: independent adversarial verification
- Independent adversarial verification of all V2→V3 fixes: command exit codes, SHA-256 manifests, `NOT MEASURED` client-metric boundaries.
- Reproduce every V1 red-team fix trace (T-1, G-1, I-1, E-1, S-1, M-1, T-2) and every V2 command at exit 0.
- Refresh `FINAL_REVIEW.md` + `SHA256SUMS` after V3 changes; record SHA-256 checksums.
- No missing gate closed by this review; blocking gaps reported open.

## Worker settle template (put into every future V2/V3 OpenCode worker spec)

When a lane's code/tests finish, its worker sends exactly:

```sh
/Applications/Orca.app/Contents/Resources/bin/orca orchestration send --environment local --type worker_done --task-id <lane-task-id> --dispatch-id <lane-dispatch-id> --outcome succeeded --subject '<lane>: lane complete' --body 'Lane artifacts written; tests exit 0; hashes recorded.'
```

If a lane stalls or fails, fail it over across `nvds/nvidia/nemotron-3.5-super-vl-120b-a12b`, `freellmapi/auto`, `nvidia/thinkingmachines/inkling-2-mini`, `nvds/thinkingmachines/inkling-2-mini` preserving `--keep-open --agent opencode`.

## Zero-pause V2 -> V3 transition

Once V2's 4 workers + refreshed `V2-red-team` settle and `V2_PACKAGE.md` is updated (`ctx_859fc6fc1a0c`), L1 verifies V2 on disk, writes `05_returns/zee/L1-B-RETURN-V2-2026-12-29.md` (mirror into `ZEE/05_returns/zee/`), immediately starts a fresh `--keep-open --agent opencode` `L0-B v3` in `ZEE` to spawn the 6 visible `--keep-open` V3 workers above, and notifies L2 via `worker_done` once V3 is verified. Owner silence until evening; do not touch Items 6/7.

## Stop conditions

Stop before media access on rights/G-PHI ambiguity, before expensive compute without approved budget, and before release when any hard integrity gate fails. Preserve V1/V2 and historical evaluation artifacts; new versioned store and manifests only. L0 returns one package with commands, exits, hashes, metrics and explicit blockers; L1 verifies before any later contract or rollout decision.