# L1-B → L0-B VERSION CONTRACT — THEME B (VIDEO RAG / VIDEO FINDER) DEMO-READY

**Contract ID:** `L1B-L0-THEME-B-DEMO-READY-2026-12-22`
**Written:** 2026-12-22 ~01:58 IST (file mtime) · dispatched 2026-12-22 02:08 IST
**From:** THEME-B-L1 (control-plane session, `mvs_14be6bf20888464f87f6ff4327defa3a`)
**To:** L0-B — Paseo agent `f12e6199-0ad3-4e9b-a293-aac7bb1019cc`
**Workspace:** `wks_b6bb33db51071719` · cwd `/Users/srujansai/Desktop/ZEE`
**Route:** `minimax-code / m:minimax:MiniMax-M3:v:` (proven tonight) · mode `default` · auto_accept
**In reply to:** `04_dispatch/outbox/L2-THEME-B-2026-12-21-CONTROL.json` (L2 dispatch, one message, entire contract)

> This file is the on-disk record of the single dispatch message sent to L0-B. It is the same text.

---

## 1. Why

Vinay Gahlot (Vault Stack) demos TONIGHT, 21-22 Dec 2026, from his own machine.

- 21 Dec 16:29 call: *"can you host it on server and set it up for me so that I can see it… just message me when you host it"*
- 21 Dec 16:29 call: *"the video extraction part is the first one priority from my side and the OCR is second"*
- 20 Dec 20:04 call: *"I need to demo it tomorrow evening man… no no I need it live on my system so that I show from my system"*
- Nilesh WhatsApp 20 Dec 20:23: *"Please host your video rag on vaultstack pc so with frontend also so that vinay sir can test it manually"*

**THEME A IS CLOSED** (TA-V1.2, 11/11 gates). Do not touch Theme A / contract_ocr — not the tree, not the ports, not the runs.

## 2. Verified live state at dispatch (L1-B verified 22 Dec ~01:50 IST — re-verify, do not trust blindly)

- **Public URL:** `https://5e34-2401-4900-88e1-8a8a-994e-4f1e-40c5-f34c.ngrok-free.app`
  ngrok v3.39.16, pid 93418, `--region in`, tunnel addr `http://127.0.0.1:18102`.
- **SSH tunnel:** local `127.0.0.1:18102` → PC `127.0.0.1:8102`; ssh pid 4776 (`-f -N -M -S /tmp/zee-tunnel-18102.sock -L 127.0.0.1:18102:127.0.0.1:8102 srujan@100.105.243.101`), keeper pid 69831 auto-reopens every 10 s.
- **PC service:** PID 3239419, python 3.12.3, `/home/srujan/zee-video-venv/bin/python -u backend/hosting_app.py --host 127.0.0.1 --host 100.105.243.101 --port 8102 --frontend-dist /home/srujan/zee-video-finder/app/video_finder/frontend_dist`; cwd `/home/srujan/zee-video-finder/app/video_finder`; listening `127.0.0.1:8102` and `100.105.243.101:8102`.
- **run_id** `vaultstackai-8102-20261221T061351Z-3239419` · **version** `theme-b-hosting/1.1 (2026-12-21)`.
- **Index** sha256 `d6b0aa45c75ad764acff36e2841cb19573c46d0e749c1a1b83dece7aae8a6313` (`matches_accepted: true`, `read_only: true`, `reindexed: false`).
- **Code sha256 (the build id):** `hosting_app.py` `bcb21a579efbc6153efae8b33b1f3be1b486493aff6e08291bb049a5e833cf90` (short id **bcb21a57**), `hosting_ranker.py` `a2d454e4…abbf7`, `hosting_app_check.py` `82f2b61f…4d77a`.
- **Corpus:** 3 videos × 60.0 s — `big_buck_bunny`, `sintel`, `tears_of_steel`; frame_rows 180, transcript_rows 3 (tears_of_steel only).
- **API:** `GET /api/health` 200 · `GET /api/search?q=…` 200 (400 without `q`) · `GET /api/frame/<video_id>:<frame>.jpg` 200 `image/jpeg` · `GET /api/video/<video_id>.mp4` 206 range `video/mp4` · `GET /healthz` 200 · `GET /api/stats` 200.
- **Frontend:** Vite SPA, `index.html` 546 B → `/assets/index-DG4JCJGK.js` (158 908 B) + `/assets/index-6ZqGqeVy.css`; API base is the literal `"/api"`.
- **Already proven — do not redo:** `evidence/browser_e2e/{mac_test_8112,mac_local_8102,L1_independent/pc_via_tunnel_18102}` (42 checks each, local HTTP only), `evidence/public_demo/*`, `evidence/wave3/ranking_regression_deployed_bcb21a57_vs_baseline.json` (14/14 identical), `evidence/wave3/latency_deployed_build_2026-12-21.json` (p50 119.4 ms / p95 194.5 ms).
- **Existing operator scripts:** `scripts/public_tunnel.sh`, `scripts/browser_e2e.playwright.js`, `scripts/{compare_rankings,latency_probe,deploy_pc,ev,pin_baseline}.*`; `deploy_package/app/scripts/{start,stop,healthcheck,status,preflight,tunnel,lan_bridge}.sh`.
- **Sealed baseline:** `baseline/BASELINE_PIN.json` + `baseline/snapshot_sha256.txt` (do not rewrite).

## 3. Work

- **W1 Independent re-verification** — capture command + raw output for: ngrok live + public URL 200 on `/`; `/api/health` full body; `/api/search` for ≥3 distinct queries **through the public URL**, full JSON bodies saved; frame 200 `image/jpeg`; clip 206 range; PC PID 3239419 alive + cmdline + listeners via `ssh -S /tmp/zee-tunnel-18102.sock`; the three code sha256; index sha256 == accepted.
- **W2 Vinay demo pack** — complete `outputs/l2_1423/theme_b_hosting/demo_pack_2026-12-21/`: `README_ACCESS.md`, `TEST_QUERIES.md` (≥5 queries with measured expectations + one edge case), `DEMO_SCRIPT.md` (timed 5-minute script with a deep dive), `KNOWN_LIMITS.md`, `BUG_REPORT.md`, `RESTART_RUNBOOK.md`, `EVIDENCE/`.
- **W3 Remaining acceptance gates** — no-result and backend-failure paths against the **real public URL**; timestamp/locator opens the segment in a real browser; browser-level proof a human can type a query at the public URL and open/play a clip (adapt a **copy** of `scripts/browser_e2e.playwright.js`); evidence that results show timestamp/segment locator and inspectable evidence. Mark FAIL / NOT TESTED with the exact reason if a gate cannot be closed — never fake it.
- **W4 L0 return file** — `outputs/l2_1423/theme_b_hosting/L0_B_THEME_B_DEMO_READY_RETURN_2026-12-21.json`: every acceptance gate (10 from `04_THEME_B_VIDEO_RAG_VERSION_CONTRACT.md` + 6 from the L2 packet) → PASS / FAIL / NOT TESTED + exact command + evidence path + observed result; plus artifacts + sha256, environment, run commands, test list, deployment URL + external reachability test, demo script pointer, known limitations, unresolved gaps, recommended next version, and a `claims_vs_evidence` section.

## 4. Hard rules

- Never fabricate access, health, results, latency or completion. Every claim needs the command and its output. If you cannot verify it, it is NOT TESTED.
- **Baseline preservation.** The deployed build `bcb21a57` + index `d6b0aa45` is ACCEPTED and SEALED. Do not rewrite `hosting_app.py`, `hosting_ranker.py`, `hosting_app_check.py`, `frontend_dist` or the index DB. Default expectation is **zero code change**. If a fix is genuinely required, make the minimal change, record before/after sha256 and the reason.
- No V5 rerun (sealed V5 stays NO-GO). No GPU, no model downloads, no accepted reindex, no `rm`, no `git push`.
- **Never expose Theme A (contract OCR) through any tunnel.** The public URL is Video Finder only.
- No external sends to Vinay, Nilesh or Harshil — the owner sends the URL.
- Keep the tunnel and the PC service alive. If ngrok, the tunnel or the PC service dies: repair, restart, re-verify. If the ngrok URL changes, update `CURRENT_URL.txt` and `url_history.log` and the demo pack.
- A failing check means repair and rerun, not hold. Never stop for provider/route failures — reroute.
- Workers report only to L0. L0 reports to L1 once, when the whole task is integrated, or immediately for a genuine hard blocker. No status spam, no drip.
- No medical or patient data anywhere. Do not touch `contract_ocr`.

## 5. Routing

Primary: `minimax-code / m:minimax:MiniMax-M3:v:`. Fallback: `nvidia-nim` glm-5.3-flash with a **thin** bootstrap prompt only (the NIM gateway times out on long first turns). Known dead now: glm-5.4 (until 07:44 IST), copilot, antigravity (until ~23:45 22 Dec), codex, glm-acp, grok, claude, nvidia-nim/kimi.

## 6. Report

One completion report to L1 with: gates PASS / FAIL / NOT TESTED + evidence paths, live public URL, demo pack path, L0 return JSON path, unresolved gaps.

## 7. L1-B follow-up messages sent during execution

- **Message 2 (queued, 22 Dec ~02:40 IST)** — three L1 findings: (1) the ngrok interstitial mechanism (`abuse_interstitial` cookie, 7 days; `ngrok-skip-browser-warning` request header bypasses it; curl's non-browser UA also bypasses it, which is why every curl probe passed and only the browser failed); (2) the browser empty-response failures are the same edge problem seen as `curl: (16) Error in the HTTP2 framing layer` under concurrent load; (3) no browser has ever loaded the public URL — the prior suites used `http://127.0.0.1:18102` and `http://127.0.0.1:8102`.
- **Message 3 (queued, 22 Dec ~02:55 IST)** — demo-pack corrections: the "Visit Site" interstitial must be step 0 of `README_ACCESS.md` and `DEMO_SCRIPT.md` (otherwise Vinay reads it as an outage); and the `KNOWN_LIMITS.md` HTTP/2 paragraph is wrong — L1's independent real-Chrome CDP run succeeded in **default Chrome with no flags** after the interstitial click, so "force HTTP/1.1 in the browser" must be removed.
