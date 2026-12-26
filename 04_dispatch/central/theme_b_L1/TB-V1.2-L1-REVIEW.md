# TB-V1.2 — L1-B INDEPENDENT VERSION REVIEW

- **Contract reviewed:** `L1B-L0B-TB-V1.2-2026-12-22` (`theme-b-hosting/1.2 (2026-12-22)`)
- **Reviewed by:** L1-B (Theme B product owner, control plane, r4 `88047fab`)
- **L0-B report:** `/Users/srujansai/Desktop/ZEE/outputs/l1b/tb_v1.2/L0_B_TB-V1.2_COMPLETION_REPORT.{json,md}` (by L0-B r4 `51464616`)
- **Review date:** 2026-12-23 ~00:55 IST (`2026-12-22T19:25Z`)
- **Verdict:** **ACCEPTED WITH TWO RECORDED SCOPE-BOUND GAPS (20/22 P0 PASS · 2/22 P0 FAIL: `A5`, `A8` — NOT relaxed, explicitly carried forward as P0 closing targets in TB-V1.3)**

---

## 1. Independent Verification Commands Re-Run by L1-B

Every decisive claim in L0-B's report was independently re-verified by L1-B on 2026-12-23 ~00:50–00:53 IST (`19:20–19:23Z`):

1. **Version & sealed-artifact integrity (`A1`, `A3`):**
   - `git -C /Users/srujansai/Desktop/ZEE/video_finder status --short` → clean working tree.
   - `git log --oneline --decorate -n 10` → baseline `243c727 (main)` → `2370760` (Worker A query freeze) → `eede637` (Worker B label freeze) → `abc285a` (W3–W5 implementation) → `06523f1 (HEAD -> tb-v1.2, tag: tb-v1.2)`. Repo `.git` size = `2.2M` (< 50 MB).
   - `shasum -a 256` on `data/video_index.sqlite3` = `d6b0aa45c75ad764acff36e2841cb19573c46d0e749c1a1b83dece7aae8a6313` (untouched accepted index).
   - `git diff 243c727..06523f1 -- backend/hosting_ranker.py` audited: additive null-safety, honest `locator.precision` strings, `[-6s, +10s]` play-window wiring, and full-stream cosine exposure only; zero ranking/fusion changes. Live `/api/health` confirms `w2_bytes_match: true`, `w3_bytes_match: true`, `live_route_configs_match_authoritative: true`, and accepted encoder weights `53aa5117…` + `d0a51069…`.
   - Independent Python diff of `eval/raw_sealed_pc_8102.json` vs `eval/raw_prod_public.json` across all 52 positive queries: **`positives=52 identical_top50=52 mismatches=[]`**.
2. **Frozen eval set integrity (`A2`):**
   - `shasum -a 256 -c tb_v1.2_frozen_query_set.sha256 tb_v1.2_judged_labels.sha256` → both `OK`.
   - Worker independence confirmed: Worker A (`228bf0a5`), Worker B (`5f524ce5`, visually spot-checked 126/180 frames), Worker C (`c9cff15b`, blinded to validation negatives).
3. **Public URL, security headers, access control, traversal, and all 5 live match states (`A18`, `A19`):**
   - `GET https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app/healthz` → `HTTP/2 200`, `{"status": "ok", "uptime_sec": 621.0}`, all 5 required security headers present (`X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`, SPA `Content-Security-Policy`, `Permissions-Policy`).
   - Unauthenticated `GET /api/health` → `HTTP/2 401` (`{"error": "access key required", "status": 401, "access_required": true}`).
   - Path traversal `GET /../../etc/passwd` (`--path-as-is`) → `HTTP 403`.
   - Authenticated via `POST /api/access` (key fetched over SSH without printing) → `HTTP 200` + cookie; `/api/health` confirmed `version: theme-b-hosting/1.2 (2026-12-22)`, `matches_accepted: true`, `identity.status: ready`.
   - Live public `/api/search` verified across all 5 states:
     - `results` (`"a giant white rabbit in a grassy meadow"`) → `state=results`, `reason=ok`, `n_res=5`, top1 `big_buck_bunny:000056` (`start=56.0`, `play=[50.0, 60.0]`, approximate locator precision).
     - `no_match` (`"a red sports car racing around a crowded asphalt racetrack"`) → `state=no_match`, `reason=below_floor`, `n_res=0`, `n_hints=3`.
     - `unsupported_req` (`"summarize the plot of Sintel"`) → `state=unsupported`, `reason=unsupported_request`, `n_res=0`.
     - `unsupported_lang` (`"bada safed khargosh hara maidan mein ghoom raha hai"`) → `state=unsupported`, `reason=unsupported_language`, `n_res=0`.
     - `emotion_empty` (`"a giant white rabbit in a grassy meadow"`, `emotion=anger`) → `state=no_match`, `reason=emotion_filter_empty`, `n_res=0`, `n_hints=1`.
4. **Mac-independence, PC supervision, secrets & docs (`A16`, `A17`, `A20`, `A21`):**
   - Mac process check: `ps aux | grep -E "ngrok|public_tunnel|zee-tunnel|18102"` → `NONE_RUNNING`.
   - VaultStack PC check: `systemctl --user is-active zee-video-finder.service zee-video-finder-ngrok.service` → `active` / `active`; `Linger=yes`; `http://127.0.0.1:4040/api/tunnels` → `tunnels_count=1` (`https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app` → `http://127.0.0.1:8102` only).
   - Secret leak scan across `outputs/l1b/tb_v1.2/` → `NO_NGROK_TOKEN_LEAK`.
   - `demo_pack_2026-12-21/SUPERSEDED.md` present; `VINAY_TEST_GUIDE.md` & `OPERATOR_RUNBOOK.md` reviewed in full (plain, accurate, real numbers, zero stale `HTTP/1.1` advice).
   - Raw evidence files reviewed for `A16` (11 s app recovery, 6 s ngrok recovery), `A17` (6 min 17 s zero-SSH proof), `A21` (canary 8104 booted sealed `bcb21a57` + index `d6b0aa45`), and `e2e/e2e_report.json` (`24/24` real Chrome checks passed, `0` page errors).
5. **Source check (S9) & PC capacity check for TB-V1.3:**
   - `~/Downloads` at 23 Dec 00:50 IST still has only 20 Dec & 21 Dec MP3s (no 22 Dec Vinay recording).
   - VaultStack PC capacity verified live: `178 GB` free on `/` (`84%` used), `NVIDIA GeForce RTX 5090 Laptop GPU` (`24463 MiB` total / `18075 MiB` free), Ollama models cached (`qwen2.5vl:7b`, `qwen2.5:1.5b`, `qwen3:4b`, `qwen3:8b`, `bge-m3`, etc.), Whisper `small.pt` cached, HF `all-MiniLM-L6-v2`, `ViT-B-16-SigLIP2`, `j-hartmann/emotion-english-distilroberta-base`, `Qwen3-VL-4B-Instruct`, `Qwen3.5-0.8B` cached.

---

## 2. Audit of the Two Failed P0 Gates (`A5`, `A8`) & Why No V1.2 Repair Loop Is Issued

Both failures were audited directly against `eval/worker_c_calibration.json` and `eval/tb_v1.2_metrics.md`:

| Gate | Observed | Target | Root Cause & Audit Conclusion |
|---|---|---|---|
| **A5** (`no_match` validation) | **10/13 (76.9%)** (5/5 nonsense, 5/8 hard_neg; misses `hn_01`, `hn_03`, `hn_10`; cal 13/13 = 100%) | ≥ 90% (≥ 12/13) | **Encoder-capacity Pareto ceiling under TB-V1.2 scope.** Under hard gate A7 (`0/52` false rejections) and frozen MiniLM+SigLIP2 encoders, Worker C proved no monotonic function of raw cosines exceeds **11/13 (84.6%)** because `hn_03` (penguin/iceberg) strictly dominates positive `ps_21` on all 3 streams and `hn_10` (astronaut/orbital station) strictly dominates positive `ps_16` on `(max_text, max_visual)`. No V1.2 threshold repair can pass A5 without breaking A7 or the frozen-encoder boundary. |
| **A8** (validation play-window containment) | **21/25 (84.0%)** top-1 / **22/25 (88.0%)** top-5 on all validation positives; **21/21 (100.0%)** on validation non-dialogue | ≥ 90% on validation positives | **Frozen W3 ranking ceiling under TB-V1.2 scope.** All 4 misses are `positive_dialogue` queries where frozen W3 fusion (required unchanged by gate A3: 52/52 identical top-50) buries all 3 transcript rows below top-50 frames (3 wrong-video, 1 off by 25 s). Visual/scene/emotion/boundary containment is **100%** (42/42 headline, 21/21 validation), and the UI + `locator` + tester guide report the real numbers honestly. No V1.2 window tweak can pass A8 without breaking A3. |

**L1-B Ruling:**
- Neither A5 nor A8 is relaxed or marked PASS; both remain recorded as **FAIL** on TB-V1.2.
- Because both gaps are mathematically provable boundaries of TB-V1.2's frozen-ranking / frozen-encoder constraints rather than execution defects, issuing a TB-V1.2 repair contract would be futile.
- Every manual-test hosting, security, supervision, laptop-independence, regression, E2E, rollback, and documentation goal is **100% closed and live today**.
- Therefore, L1-B **accepts TB-V1.2 as the live manual-test release with two recorded scope-bound gaps**, and **carries both A5 and A8 forward as P0 closing gates in TB-V1.3** (`L1B-L0B-TB-V1.3-VERSION-CONTRACT-2026-12-23.md`), where dialogue-first ranking and a lightweight local borderline relevance verifier are explicitly in scope.

---

## 3. Owner Actions Raised to L2 / Srujan

1. **Ready for Vinay's manual test now:** Send Vinay:
   - Public URL: `https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app`
   - Access key stored at `vaultstackai:/home/srujan/zee-video-finder/app/secrets/access.key`
   - Tester guide: `/Users/srujansai/Desktop/ZEE/outputs/l1b/tb_v1.2/release/tester_pack/VINAY_TEST_GUIDE.md`
2. **Ratify Decision D2:** Confirm (or revoke) placement of the owner's ngrok authtoken at `vaultstackai:/home/srujan/.config/ngrok/ngrok.yml` (mode 600; reversible by deleting the file and rotating the token). No `sudo loginctl enable-linger` needed (`Linger=yes` already active).
3. **Optional URL stability:** Claim a free ngrok static domain (`--url`) so reboots never rotate the URL.
4. **Non-blocking owner confirmations (for V1.3+ media & stakeholder comms):**
   - Should Vinay be able to upload his own videos in the manual test, or should V1.3 stay on public CC-BY demo clips until owner-supplied Zee clips are approved? (TB-V1.3 proceeds safely on public CC-BY clips only.)
   - Unanswered 18 Dec WhatsApp from Vinay ("are you using them as well?" re OpenContracts/ContextGem/LexNLP — owner's reply to give, primarily Theme A).
