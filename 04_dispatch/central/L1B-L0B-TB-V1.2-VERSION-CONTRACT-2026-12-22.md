# TB-V1.2 — THEME B (VIDEO FINDER) VERSION CONTRACT — "Manual-test release, closed"

**Contract ID:** `L1B-L0B-TB-V1.2-2026-12-22` · **Version line:** Theme B = `TB-V1.2` (app version string `theme-b-hosting/1.2 (2026-12-22)`, git tag `tb-v1.2`)
**From:** L1-B, Theme B product owner (control plane) · **To:** L0-B, Theme B execution lead
**Written:** 2026-12-22 (IST evening). Every "verified" fact in §2 was re-checked by L1-B with its own commands on 22 Dec between 20:05 and 20:30 IST.
**Governing docs (they win over this file if they conflict — say so in your report):** `00_governance/CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/{GOVERNING_FINAL_OPERATING_CONTRACT.md, L1_L0_WORKER_EXECUTION_AND_COMMUNICATION.md, THEME_B_VIDEO_RAG_COMPLETE_PRODUCT_CONTRACT.md}` and `04_dispatch/central/L1_STANDING_ORDER_UNIFIED_2026-12-22.md`.
**Why this version exists:** `04_dispatch/central/theme_b_L1/TB_SOURCE_AND_REQUIREMENTS_LEDGER.md` (read it — 5 minutes).

---

## 0. Read first

1. This whole file.
2. `04_dispatch/central/theme_b_L1/TB_SOURCE_AND_REQUIREMENTS_LEDGER.md` — what Vinay and Nilesh actually asked for.
3. `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_b_hosting/baseline/BASELINE_PIN.json` — the sealed baseline identity.
4. `/Users/srujansai/Desktop/ZEE/video_finder/NEXT_HYPOTHESIS.txt` — what is BLOCKED in the research lane (you must not run it).

---

## 1. Outcome — what must be true when you report

A tester (Vinay) opens **one URL** from his own machine, anywhere, with **Srujan's laptop switched off**, and can: pass the access step, type a scene description in plain words, see a ranked list where each result shows the video name, rank, **approximate** timestamp, evidence (caption / dialogue line) and a play action, click it and **see the described moment inside the played window**, and get an honest answer — "No matching scene in this library" or "This build cannot do that" — when the answer does not exist. Every claim is proven by a command and its raw output.

Stakeholder basis (exact quotes, see ledger): Vinay 21 Dec 16:29 — "try to close one thing, please", "can you host it on server and set it up for me so that I can see it", "the video extraction part is the first one priority from my side", "you need to focus on improving the code quality … build production level code, how to structure the code". Nilesh 20 Dec 20:23 — "Please host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually".

**One sentence:** close Theme B's manual-test release completely on the VaultStack PC. No retrieval research in this version.

---

## 2. Verified starting state (re-verify cheaply; do not trust blindly)

**This Mac (`macs-MacBook-Pro-2`)** — the public path runs through the laptop today:
- ngrok 3.39.16, pid 93418 → `http://127.0.0.1:18102`; public URL `https://5e34-2401-4900-88e1-8a8a-994e-4f1e-40c5-f34c.ngrok-free.app` (HTTP 200 at 20:08 IST). Keeper pid 93389 = `outputs/l2_1423/theme_b_hosting/scripts/public_tunnel.sh __loop` (state files `/tmp/zee-ngrok.*`; sub-command `stop` stops keeper + ngrok + caffeinate).
- SSH tunnel pid 57085: `ssh -f -N -M -S /tmp/zee-tunnel-18102.sock -i ~/.ssh/vinay_ocr_rsa -L 127.0.0.1:18102:127.0.0.1:8102 srujan@100.105.243.101`; keeper pid 69831 re-opens it every 10 s (it did so today at 13:48).
- Local app pid 10105 on `127.0.0.1:8102` (sealed build, loopback only) — leave it alone.
- ngrok config `~/Library/Application Support/ngrok/ngrok.yml` (mode 600, one `authtoken`, no reserved domain configured). **Never print the token.**
- `http://100.105.243.101:8102` from this Mac times out (tailnet ACL allows SSH only). Plain `ssh -i ~/.ssh/vinay_ocr_rsa srujan@100.105.243.101` works — prove it to yourself **before** you depend on it.
- Code: `/Users/srujansai/Desktop/ZEE/video_finder` — **not a git repository** (ZEE root is not either). Mac tree is byte-identical to the PC's sealed build: `backend/hosting_app.py` `bcb21a579efbc6153efae8b33b1f3be1b486493aff6e08291bb049a5e833cf90`, `backend/hosting_ranker.py` `a2d454e499bed8c793a756f9e9e376a3fe6c3c70ae24e23f617390089e3abbf7`, `backend/hosting_app_check.py` `82f2b61f5f54f2191a57e29a455bb914b4b6a4faa0c23c2d28bf2df00f24d77a`, index `data/video_index.sqlite3` `d6b0aa45c75ad764acff36e2841cb19573c46d0e749c1a1b83dece7aae8a6313` (accepted, read-only, never re-index). Frontend `frontend/dist` = PC `frontend_dist` (`index-DG4JCJGK.js` 158 908 B, `index-6ZqGqeVy.css` 13 186 B). Node v26.14.0 / npm 11.21.3 on the Mac.
- Backend = Python stdlib `ThreadingHTTPServer` (`hosting_app.py`); ranker = W3 route fusion over caption-text (MiniLM), visual (SigLIP2) and transcript streams with **per-query min-max normalised** scores (relative ranks, no absolute confidence; raw cosines are exposed per hit as `scores.text/visual/transcript`); `fusion_route == "NO_ROUTE"` returns an empty list. Check suite `backend/hosting_app_check.py`; 7 pytest tests in `tests/test_theme_b.py`. Frontend = React 18 + Vite 5 SPA; states idle / loading / error / empty / backend-down; player window `[start − 2 s, start + 4 s]`; no frontend test runner.
- Corpus: 3 public 60 s clips (`big_buck_bunny`, `sintel`, `tears_of_steel`), 1 fps → 180 captioned frames, 3 transcript rows (tears_of_steel only). Media ≈ 12 MB in `video_finder/data/videos`.

**VaultStack PC (`vaultstackai`, Ubuntu 24.04.3, user `srujan`, HOME `/home/srujan`):**
- App PID 3239419 since 21 Dec 11:43 IST — `nohup`, PPID 1, **unsupervised**: `/home/srujan/zee-video-venv/bin/python -u backend/hosting_app.py --host 127.0.0.1 --host 100.105.243.101 --port 8102 --frontend-dist /home/srujan/zee-video-finder/app/video_finder/frontend_dist`, cwd `/home/srujan/zee-video-finder/app/video_finder`. Both encoders local on CPU, no outbound calls (the app itself does not depend on the Mac — only the ingress does). run_id `vaultstackai-8102-20261221T061351Z-3239419`, version `theme-b-hosting/1.1 (2026-12-21)`.
- Deploy root `/home/srujan/zee-video-finder/app/{scripts,video_finder,logs,outputs}`; `app/video_finder/data` → symlink `/home/srujan/zee-video-finder/data`; log `app/logs/hosting_app_8102.log`; start/stop/healthcheck scripts in `app/scripts/` (source of truth on the Mac: `outputs/l2_1423/theme_b_hosting/deploy_package/app/scripts/`).
- Sealed sha256 on the PC = the four values above.
- Has: outbound internet; `ngrok` 3.34.1 at `/usr/local/bin/ngrok` **with no config/authtoken for `srujan`**; `tailscale` (no serve/funnel config); docker, node, ffmpeg, curl; systemd `--user` running but **`Linger=no`**; **no passwordless sudo**; no crontab. Ports 8103/8104 free. `127.0.0.1:8101` = legacy `hosting_api.py` from 15 Dec — not part of this release, leave it. Many `0.0.0.0` ports (8000, 8010, 8011, 8080, 8081, 8100, 8180, 5000, 5432, 6379, 6333, 2049 …) belong to other people — never touch. Disk ≈ 95 % full (≈ 57 GB free) — write little, rotate logs.
- **Supervision trap:** with `Linger=no`, the user's systemd manager stops when the last `srujan` session ends and kills every **user unit** with it. Do not rely on `systemd --user` units alone.

**Prior evidence you may reuse where valid (do not redo blindly):** `outputs/l2_1423/theme_b_hosting/evidence/` — `browser_e2e/` (42 checks on local HTTP only), `wave3/ranking_regression_deployed_bcb21a57_vs_baseline.json` (14/14 identical), `wave3/latency_deployed_build_2026-12-21.json` (server p50 119.4 ms / p95 194.5 ms; wall p50 358.6 ms / p95 673.7 ms), `wave4/retrieval_quality_public.json` (12 queries: video Hit@1/5/10 = 1.0; its "timestamp" numbers are **invalid** — labels sit at 10 s spacing, so "exact second 0.0" and "mean error 5.08 s" are artefacts of the label spacing). Earlier research-lane result on a consumed holdout (n = 7): timestamp Top1 0.143 / Hit@5 0.714 / MRR@5 0.30 — localisation is a known weak point.

**Tester pack today:** `outputs/l2_1423/theme_b_hosting/demo_pack_2026-12-21/` holds two overlapping doc sets that contradict each other (`KNOWN_LIMITS.md`, `RESTART_RUNBOOK.md` still say "force HTTP/1.1", which is wrong; `README_ACCESS.md` lacks the first-visit step; the previous L0-B died before writing its return file).

---

## 3. Gaps this version closes (traced to the Theme B contract)

| # | Gap | Contract clause |
|---|---|---|
| G1 | Public path depends on Srujan's laptop (ngrok + SSH tunnel + 2 keepers run on the Mac) | Journey 1 "Host full frontend and backend on VaultStack PC"; Vinay "host it on server" |
| G2 | PC app unsupervised; no recovery after crash/reboot; no log rotation on a 95 %-full disk | Tests "service restart"; §E "recovery basics" |
| G3 | Public URL changes per restart, unauthenticated, first-visit interstitial | Tests "remote reachability and access/security" |
| G4 | No true no-match: any query returns the "nearest" scenes (the app's own idle text: "scores are relative ranks, not confidence") | Journey 5 "no-result" |
| G5 | Unsupported requests (summarise, cast, other videos, chit-chat, non-English) get nearest scenes instead of an honest refusal | Journey 5 "unsupported query" |
| G6 | Timestamp accuracy was never validly measured; UI implies 1 s precision; 6 s play window may miss the moment | Journey 4 "if localization is approximate, represent that honestly"; tests "timestamp/segment localization, boundary timestamps" |
| G7 | No frozen, hash-pinned evaluation set with full-interval labels; metrics incomplete | Tests "frozen evaluation queries and documented metrics (Recall@K, MRR/nDCG, timestamp overlap/error); no fabricated results" |
| G8 | Tester/operator docs contradictory and incomplete | Journey 6 "manual tester URL/access path, sample queries, expected behavior, corpus scope, limitations, feedback path and restart/health instructions" |
| G9 | No version control; deployment identity is a list of hashes | Release bundle "version/commit; reproducible setup" |

---

## 4. Scope

Priorities: **P0** = required for acceptance. **P1** = do if P0 is safe; a miss is recorded as a gap, never hidden. Stop at this scope — do not start V1.3 work.

### W1 — Version integrity (P0, first, before any change)
- `git init` at `/Users/srujansai/Desktop/ZEE/video_finder` **only** (never ZEE root, never `contract_ocr/`). `.gitignore` at least: `data/videos/`, `data/frames/`, `data/faiss/`, `*.sqlite3*`, `__pycache__/`, `*.pyc`, `.pytest_cache/`, `.ruff_cache/`, `frontend/node_modules/`, `frontend/dist/`, `.venv*/`, `*.log`, `.DS_Store`. Repo must stay < 50 MB.
- Commit the untouched tree on `main`: message `baseline: theme-b-hosting/1.1 sealed build bcb21a57 + index d6b0aa45 (pre TB-V1.2)`. This commit is the baseline commit of this version. Work on branch `tb-v1.2`; finish with a clean tree and tag `tb-v1.2`. No remote, no push.
- If a `.git` owned by someone else exists at ZEE root, do not modify it; keep yours scoped to `video_finder/`.

### W2 — Evaluation harness and frozen set (P0, before any behaviour change) — protocol in §6

### W3 — Honest match states (P0)
Backend + frontend; ranking order must not change.
- `/api/search` gains `match` (see §5). Three states: `results` · `no_match` · `unsupported`.
- **Relevance floor** for `no_match`: decide on **absolute** similarity (raw cosines per stream, route-aware), never on the per-query normalised `fused` score. Calibrate per §6. Hard constraint: **zero false rejections** — every positive query in the frozen set must still return `state=results` with ≥ 1 result.
- **Unsupported detection** in front of the ranker, rule-based and explainable: requests the product does not support (summarise / plot / "what happens", cast / actor / metadata / duration questions, "show the whole film", videos that are not in the library, non-search commands such as delete/upload/translate/convert, greetings and chit-chat, URLs/code dumps, whitespace-only), and scripts/languages the encoders were not validated for (non-Latin scripts → `unsupported_language`; Latin-script Hindi/Hinglish only if W2 shows it works — measure, do not guess).
- Frontend: distinct panels for `no_match` ("No matching scene in this library (3 clips)" + optional ≤ 3 hints clearly labelled "closest scenes — probably not what you meant"), `unsupported` (what the build cannot do + a working example), and emotion-filter-empty (with one click "search without the filter"). The empty state must never show before the first search.
- Keep HTTP 200 for `no_match` / `unsupported` (they are valid answers); 400 only for malformed requests. All existing response fields stay unchanged.

### W4 — Timestamp honesty (P0)
- From the interval labels of W2 measure, for top-1 and top-5: inside a relevant interval at tolerance 0 / ±2 / ±5 / ±10 s; distance from the hit start to the nearest relevant interval; **play-window containment** (is the relevant moment inside `[play_start, play_end]`?).
- Size the play window from the **validation** positives so containment ≥ 90 % (symmetric or asymmetric, total ≤ 20 s, clamped to `[0, duration]`). Report before/after.
- UI and API must tell the truth: time badge reads "≈ 0:52"; footer / idle text states the measured accuracy in plain words with the real numbers (e.g. "in testing the top result was within ±N s of the described moment in X of Y queries"); `locator.precision` matches. Do not change the ranking.

### W5 — Security, access, robustness of the app (P0)
- Security headers on **every** response: `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`, a CSP compatible with the SPA, `Permissions-Policy` (disable what is unused).
- No directory listing; path traversal → 403/404; unknown `/api/*` → JSON 404; only indexed frame/video ids are served (verify, do not assume).
- **Access control on the public endpoint:** edge basic auth (ngrok `--basic-auth`) if the account allows it; otherwise an app-level access key (cookie set once via `POST /api/access {key}`; constant-time compare; key ≥ 24 random characters; 401 JSON on `/api/*` except `/healthz`; static shell still served so the page can ask for the key). Credentials live on the PC in a mode-600 file, never in git, redacted in every artifact, and go into the tester guide as step 1.
- Abuse limits: `/api/search` ≤ 60 requests/min per client IP (`X-Forwarded-For` behind ngrok) → 429 with `Retry-After`; query length cap 1 000 characters (400 beyond).
- **Query log** on the PC, JSONL, size-capped with rotation (≤ 10 MB × 3): `ts, type, status, latency_ms, route, match_state, result_count, top1_id, top1_fused, query`. Never log credentials/cookies. Stated in the tester guide.
- Structure: new logic in small modules (e.g. `backend/match_policy.py`, `backend/access.py`, `backend/query_log.py`), typed, commented where non-obvious, unit-tested; `ruff` clean on touched files; `tsc -b` + eslint clean.

### W6 — Deployment on the VaultStack PC, independent of the laptop (P0 outcome; mechanism is yours)
- **Release layout on the PC:** `app/releases/sealed-bcb21a57/` (copy of the files currently deployed, sha256-verified — the rollback source) and `app/releases/tb-v1.2/` (new build); `app/current` symlink; supervisors start from `app/current`. Rollback = re-point `current` + restart.
- **Canary first:** run the new build on `127.0.0.1:8103` on the PC next to the live 8102; run the check suite, the frozen eval and the sealed-vs-new regression there. Live 8102 (sealed) is the regression reference.
- **Ingress on the PC:** an ngrok agent on the PC serving the app. It needs an authtoken for user `srujan` (`~/.config/ngrok/ngrok.yml`, mode 600). Order: (1) a reserved static domain if the owner's account has one (`--domain`, stable URL); (2) else transfer the owner's authtoken from this Mac's ngrok config over SSH — never echo it, redact it as `authtoken: <REDACTED>` in all evidence. **L1 authorises (2) for this version** as part of the already-authorised VaultStack PC deployment (owner's own credential, owner's own account on the host; reversible by deleting the file and rotating the token). If you see a reason it is unsafe, do not do it — escalate. (3) Tailscale Funnel only if already permitted by tailnet policy with zero policy changes; otherwise skip. Mind the free plan's limit on simultaneous agents per account: the PC agent may need the Mac agent stopped first.
- **Supervision without sudo:** fast layer = a supervisor that restarts app and tunnel within seconds (a detached loop per service, or `systemd --user` units **only if** `loginctl enable-linger srujan` succeeds non-interactively); slow layer = a cron watchdog every minute plus `@reboot` that restores anything the fast layer did not (it also covers the "last session ended" case). Verify cron actually runs on the PC before relying on it.
- **Cut-over** (≤ 2 minutes public downtime, timestamps recorded): verify your own plain-SSH path → snapshot sealed release → canary green on 8103 → PC ingress verified against the canary → switch `current` to `tb-v1.2`, restart the app on 8102 (stop **only** PID 3239419 after confirming its command line), point the ingress at 8102 → public check.
- **Retire the laptop path:** only after the PC path is verified, stop the Mac-side ngrok keeper/ngrok (`public_tunnel.sh stop`) and the SSH tunnel keeper/tunnel (pids 69831, 57085 — exact PIDs, never `pkill -f`). Leave local app pid 10105 alone.
- **Mac-independence proof:** with all Mac-side ingress processes stopped and **no SSH session held open for ≥ 5 minutes**, the public URL answers from (a) this Mac and (b) the PC itself, including one real query with results. Exactly one public endpoint may remain.

### W7 — Tester guide and operator runbook (P0, one authoritative set)
- `VINAY_TEST_GUIDE.md` for Vinay, plain words, ≤ 2 pages: step 1 open URL · step 2 access (if any) · what you should see · what this is ("find the moment in a video from a description") · library scope (3 public demo clips of 60 s each, CC-BY Blender Foundation — not Zee content) · a table of ≥ 10 ready queries (query → what you should see → expected time), copied from **real production responses**, including 2 no-match and 1 unsupported example · how results are shown and how to play · what is approximate (timestamp accuracy with real numbers; emotion tags are machine labels) · performance (measured p50/p95 response time) · current limits (dialogue search, English-only or Hinglish status, 3 clips, 1-second granularity) · feedback path (template + message Srujan; queries are logged for follow-up) · what to do if the link is down.
- `OPERATOR_RUNBOOK.md` for Srujan: the final path as a text diagram · pre-demo checklist (≤ 5 commands) · start/stop/restart/health for app and ingress on the PC · log locations · URL procedure · rollback (exact commands) and when to roll back · owner actions that need an admin (e.g. `sudo loginctl enable-linger srujan`) · status of the retired Mac-side processes.
- `FEEDBACK_TEMPLATE.md`. Add one `SUPERSEDED.md` pointer inside `demo_pack_2026-12-21/`; do not edit or delete old files.

### W8 — Full acceptance run, release bundle, completion report (P0) — §7, §9, §10

### P1 (should)
- a Reserved static domain if available (stable URL).
- b Linger / boot survival if achievable without admin.
- c Latin-script Hindi (Hinglish) support measured, then supported or refused honestly.
- d Near-duplicate measurement in top-10 (same clip, |Δt| ≤ 2 s as a higher-ranked hit) — **measure only**; do not change the list.
- e `faststart` remux of the three mp4 files for faster first playback (copies; record before/after sha256; index is untouched).
- f Frontend unit tests (vitest) for the state panels and the API client.

### Out of scope (V1.3+) — do not start
Corpus growth, video upload/ingestion, dialogue-first ranking, near-duplicate collapsing, any change to fusion weights / route weights / W2 router / F3 resolution / W3 fusion modules and their accepted hashes, re-indexing, model downloads, GPU work, the research-lane next hypothesis, user accounts, paid hosting, custom domains.

---

## 5. Interfaces (L0 may refine, not break)

`GET|POST /api/search` — additive change, HTTP 200:
```
"match": {
  "state": "results" | "no_match" | "unsupported",
  "reason_code": "ok" | "below_floor" | "emotion_filter_empty" | "unsupported_request"
               | "unsupported_language" | "no_route",
  "message": "<one sentence shown to the tester>",
  "floor": {"metric": "...", "value": 0.0, "threshold": 0.0} | null
}
```
`no_match` → `results: []` plus optional `hints: [≤ 3 hits]` flagged `"confidence": "low"`. `unsupported` → `results: []`, helpful `message`. Existing fields and their meaning unchanged.

`/api/health` adds `build: {git_commit, tag, dirty}`, `supervisor`, `access: {mode}`, `logging`, `match_policy: {version}`. `/healthz` stays open and data-free.

Access (app-level mode): `POST /api/access {"key": "..."}` → cookie (HttpOnly, SameSite=Lax, 30 days); `/api/*` → 401 JSON without it (except `/healthz`).

Query log: JSONL line `{ts, type, status, latency_ms, route, match_state, result_count, top1_id, top1_fused, query}`.

New frontend states must keep the existing `data-testid` names (`idle-state`, `loading-state`, `results`, `empty-state`, `error-state`, `backend-down`, `health-badge`, `player`) and add `no-match-state`, `unsupported-state`, `access-prompt`.

---

## 6. Evaluation protocol

**Frozen set files (under `outputs/l1b/tb_v1.2/eval/`):** `tb_v1.2_frozen_query_set.json`, `tb_v1.2_frozen_query_set.sha256`, `tb_v1.2_judged_labels.json` (+ `.sha256`), `LABELLING_RULE.md`, `run_tb_eval.py` (stdlib only), raw per-query outputs, `tb_v1.2_metrics.json`, `tb_v1.2_metrics.md`.

**Independence (name the workers/roles in the report):** worker A writes queries; worker B judges labels; worker C tunes the floor. A ≠ B ≠ C. Nobody may look at retrieval output while writing queries or labels. Do not read or reuse `next_stage/ground_truth*` (retired research holdouts). The 12 queries of `deploy_package/app/video_finder/backend/ground_truth.json` may be reused as positives with corrected interval labels.

**Freeze order:** queries written → `shasum -a 256` recorded and committed → labels judged → hashes recorded and committed → only then tuning. After the freeze nothing is edited; a label error goes to an `errata` list and is reported with and without the affected queries.

**Composition (minimums):** `positive_scene` ≥ 24 (incl. ≥ 8 paraphrase pairs and ≥ 6 oblique phrasings that share no object noun with the caption) · `positive_dialogue` ≥ 6 (lines actually in the 3 transcript rows + paraphrases) · `positive_emotion_filtered` ≥ 6 · `boundary` ≥ 4 (first and last 3 s of a clip) · `hard_negative_absent` ≥ 12 (plausible for the style, not present) · `nonsense` ≥ 8 · `unsupported_request` ≥ 10 · `malformed` ≥ 6 (empty, whitespace, 2 000 chars, `top_k=0`, `top_k=abc`, bad emotion) · `non_english` ≥ 6 (Devanagari ×2, Latin Hinglish ×2, Tamil ×1, Telugu ×1).

**Labels:** positives as intervals per video — `{"video_id", "intervals": [[s,e],…], "primary": [s,e]}` — covering **every** qualifying second by scanning the full caption + transcript sheet (dump all 180 frames + 3 transcript rows from the index) and spot-checking frame JPEGs; negatives → `no_match`; others → `unsupported` / `unsupported_language` / `expect_400`. Judging rule in `LABELLING_RULE.md`; uncertain cases in an `uncertain` list, excluded and counted.

**Splits:** negatives (`hard_negative_absent` + `nonsense`) split by `sha256(query_id)` order, alternating into **calibration** and **validation**. Positives are never used to lower the floor, only to prove zero false rejections (all positives, both splits). Tune on calibration only; report validation untouched.

**Metrics (each with n and caveats; a metric that cannot be computed is `null` + reason):**
- Retrieval on positives: video Hit@1/5/10, MRR@10; timestamp Hit@1/5/10 at 0 / ±2 / ±5 / ±10 s; MRR@10 at ±5 s; nDCG@10 (primary = 2, other intervals = 1); distance of the top-1 start to the nearest relevant interval (mean, median); play-window containment before/after W4; near-duplicate share in top-10.
- Match decision: confusion matrix truth × state; correct-`no_match` rate on calibration and on validation; false rejections on positives (**must be 0**); unsupported recall; emotion-filter accuracy.
- Robustness: a single-user sequence of all frozen queries through the production URL — 0 failed requests; latency server-side p50/p95/p99 and public end-to-end p50/p95/p99.
- Regression: for every positive query, top-50 id order new build == sealed build (identical N/N).

---

## 7. Acceptance gates

Acceptance = **every P0 gate PASS with evidence**. A FAIL or NOT TESTED on a P0 gate means L1 rejects the version and issues a repair contract — so fix and rerun instead of explaining. Never loosen a criterion.

| ID | Gate | Pass criterion (measured, on the production path unless stated) | Pri |
|---|---|---|---|
| A1 | Version integrity | git repo at `video_finder/`; baseline commit precedes every change; tag `tb-v1.2`; clean `git status`; sealed sha256s in the baseline commit message | P0 |
| A2 | Frozen evaluation set | files + hashes committed; composition minimums met; labelling rule written; A ≠ B ≠ C | P0 |
| A3 | Retrieval unchanged | top-50 order identical to the sealed build for N/N positive queries | P0 |
| A4 | Quality reported honestly | all retrieval metrics of §6 computed on interval labels, with n and caveats | P0 |
| A5 | No-match state | ≥ 90 % of validation negatives return `no_match` with `results: []`; every miss listed; UI panel proven in E2E | P0 |
| A6 | Unsupported state | ≥ 90 % of `unsupported_request` return `unsupported` with a helpful message; `malformed` → 400 or `unsupported`; UI panel proven in E2E | P0 |
| A7 | Zero false rejections | every positive query (scene, dialogue, emotion-filtered, boundary; both splits) returns `state=results` with ≥ 1 result | P0 |
| A8 | Timestamp honesty | containment ≥ 90 % on validation positives after W4; "≈" badge; accuracy statement with real numbers in UI and `locator` | P0 |
| A9 | Browser E2E on the public URL | real Chromium/Chrome, default flags: access step, idle, loading, results (name, rank, ≈time, evidence, play), clip opens and plays the segment, no-match, unsupported, emotion-filter-empty, backend-down (request interception, stated as simulated), error, recovery; screenshots + JSON report | P0 |
| A10 | API + tests | `match` fields present; old fields unchanged; `hosting_app_check.py` extended (≥ 60 checks) green against production; pytest green (7 existing + ≥ 15 new) | P0 |
| A11 | Duplicates | no repeated `id` in any top-k across the frozen set (N/N); near-duplicate share reported | P0 |
| A12 | Missing metadata | no caption / no frame file / no video file / transcript row without frame → graceful result (placeholder, `clip_available=false`, UI explains), tested on a **copy** of the DB | P0 |
| A13 | Boundary timestamps | hits at t = 0 and t = 59: locator and play window inside `[0, duration]`; `clip_url#t` valid; Range at end of file → correct 206/416 | P0 |
| A14 | Unseen media | query-level: a video not in the library → `unsupported`/`no_match`, never a confident result; unknown `video_id`/frame → 404. Index-time generalisation is **deferred to V1.3** — report as deferred | P0 |
| A15 | Latency | server p50 ≤ 300 ms and p95 ≤ 600 ms; public end-to-end p50 ≤ 1.5 s and p95 ≤ 3.0 s at single-user load (budgets set by L1 from the 21 Dec baseline) | P0 |
| A16 | Service restart | `kill -9` app → healthy again ≤ 90 s; `kill -9` ingress agent → public URL healthy again ≤ 30 s; reboot survival PASS, or the exact admin command recorded as an owner action and the cron path proven | P0 |
| A17 | Laptop independence | ingress and app run on the PC; Mac-side ngrok/tunnel/keepers stopped; no SSH session for ≥ 5 min; URL 200 + real query from the Mac and from the PC; exactly one public endpoint | P0 |
| A18 | Access and security | without credentials → 401; with → 200; security headers on every response; no directory listing; traversal → 403/404; only Video Finder reachable (list the ingress config); secrets redacted everywhere | P0 |
| A19 | Deployment identity | final URL; which host/PID runs what; full `/api/health`; index sha == `d6b0aa45…`; sha256 of every deployed file; run_id; `pip freeze` of the PC venv | P0 |
| A20 | Docs | `VINAY_TEST_GUIDE.md`, `OPERATOR_RUNBOOK.md`, `FEEDBACK_TEMPLATE.md` complete per W7; every guide query verified on production; `SUPERSEDED.md` placed; no "HTTP/1.1"/"disable-http2" advice left in the active pack | P0 |
| A21 | Rollback | rollback executed on canary 8104 → `/api/health` reports the sealed build; runbook step matches | P0 |
| A22 | Completion report | JSON + Markdown with every field of §10; each gate PASS / FAIL / NOT TESTED + command + evidence path | P0 |

---

## 8. Hard rules

1. **Evidence over assertion.** Every claim = exact command + raw output + timestamp + host, saved under `evidence/`. What you cannot verify is NOT TESTED.
2. **Theme separation.** Never touch `contract_ocr/`, Theme A ports/files/processes/tunnels. If an L0-A is active in ZEE, stay out of its way. Your tree: `video_finder/` and `outputs/l1b/tb_v1.2/`. Your ports: Mac 8112–8114; PC 8103/8104 (canaries) and 8102 (production).
3. **Sealed research lane.** No V4/V5 reruns; do not read or copy `next_stage/ground_truth*`; `NEXT_HYPOTHESIS.txt` stays BLOCKED; fusion weights, route weights, W2 router, F3 resolution and W3 fusion modules keep their accepted hashes; index `d6b0aa45…` read-only; no re-index, no model downloads, no GPU.
4. **The live URL may be in use by Vinay.** No experiments on production 8102. Canary first; cut-over ≤ 2 minutes with rollback ready.
5. **PC hygiene.** No sudo. Write only under `/home/srujan/zee-video-finder/app/**`, `~/.config/ngrok/`, `~/.config/systemd/user/`, and your own crontab. No large files. Log rotation. Never touch other services, ports or users; leave legacy 8101 alone.
6. **Secrets.** ngrok authtoken and the access key: mode 600, never printed, never committed, redacted in evidence and in your messages.
7. **No external communication.** Never message Vinay, Nilesh, Harshil or anyone else — the owner sends the URL. No `git push`. No new provider beyond ngrok (already in use) and Tailscale Funnel if already permitted. No paid services.
8. **No destruction.** Never `rm -rf` anything you did not create in this version. Never delete or edit prior evidence (`outputs/l2_1423/**`, `baseline/`, `demo_pack_2026-12-21/`, `handoff_nilesh_2026-12-17/`). Supersede with pointer files.
9. **Kill by exact PID only**, after printing and checking its command line. Never `pkill -f` / `killall`.
10. **Contact rule.** You decompose, assign workers, integrate and test continuously. Workers report only to you. You contact L1 **once** — when the whole version is integrated, tested, deployed and the completion report is written — or immediately for a security/access risk, a destructive risk, an irrecoverable blocker, or a scope-threatening risk. No status updates, no drip.
11. **Routing.** Workers on `opencode/zai-coding-plan/glm-5.4` or `nvidia-nim/z-ai/glm-5.3-flash` (thin prompts for NIM). **Never `minimax-code`.** On a first-turn timeout, re-send the prompt once before respawning.
12. **Failure handling.** A failing gate → fix and rerun. A gate you cannot close → report FAIL or NOT TESTED with the exact reason. Never fabricate, never relax a criterion, never edit frozen files.
13. **Code quality** (Vinay: "production level code … how to structure the code"): small modules, types, tests, ruff/tsc/eslint clean, no dead code, no debug prints.
14. **Skills.** Per governing contract §G: use a technique because the bottleneck needs it; do not bulk-load skill lists. If you use one, note problem → artifact → result in the report.
15. **Budget.** P0 first. If P0 is at risk, drop P1 and report. Do not start V1.3 scope.

---

## 9. Deliverables — release bundle at `/Users/srujansai/Desktop/ZEE/outputs/l1b/tb_v1.2/`

```
L0_B_TB-V1.2_COMPLETION_REPORT.json      machine-readable (§10)
L0_B_TB-V1.2_COMPLETION_REPORT.md        same content, readable
ACCEPTANCE_MATRIX.md                     every gate A1–A22 → PASS/FAIL/NOT TESTED → command → evidence path
release/README.md                        reproducible setup: install / run / test / deploy / rollback
release/RELEASE_MANIFEST.json            commit, tag, sha256 of every deployed file, index sha, model ids, PC pid, run_id, URL, pip freeze
release/tester_pack/VINAY_TEST_GUIDE.md, FEEDBACK_TEMPLATE.md
release/operator/OPERATOR_RUNBOOK.md, deploy_pc.sh, rollback_pc.sh, supervisor + watchdog scripts, unit/cron files
eval/                                    §6 files, raw outputs, metrics
e2e/                                     browser script, screenshots, JSON report
evidence/                                A<nn>_<slug>.txt — command, timestamp, host, raw output, exit code
KNOWN_LIMITATIONS.md                     plain list, each with its evidence
```

## 10. L0 completion report — required fields

Contract/version ID · baseline commit · final commit + tag · implemented end-user journey · files/artifacts (paths + sha256) · install/run/test commands · environment/dependencies (Mac and PC) · test data identity (frozen set + label hashes) · pass/fail output per gate · frontend/backend/data integration statement · deployment and remote reachability evidence (URL, host, PIDs, timestamps) · Mac-independence evidence · access/security posture · measured quality (all §6 metrics) · cost/latency · demo steps (pointer to the guide) · known defects and deferred items · owner actions needed (e.g. send Vinay the new URL; admin linger command; ratify the authtoken placement) · recommended next version · `claims_vs_evidence` table.

Your final message to L1 = a short summary (gates table, URL, bundle path, gaps, owner actions). Everything heavy stays on disk.

## 11. How L1 will review

L1 re-runs the decisive commands itself (health, identity, access, one query per state, Mac-independence, regression file vs sealed sha) and reads the raw evidence. Unverified "done" is rejected. Accept → L1 defines V1.3 (library growth / add-video path / dialogue search). Reject → repair contract.

## 12. Change log

| Date | Change |
|---|---|
| 2026-12-22 | v1 issued by L1-B. |
