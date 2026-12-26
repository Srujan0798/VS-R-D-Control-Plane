# L2 restart execution report — owner 23 Dec ~20:30 IST order applied

- **Recorded:** 2026-12-23 20:51 IST by VS-L2-ORCHESTRATOR (`2a3aa31c-bfa3-4bac-8c7e-f7277890d696`)
- **Authority:** `04_dispatch/outbox/L2-OWNER-RESTART-ORDER-2026-12-23.md`, appended to
  `01_portfolio/L2_ACTIVE_ORDER.md` §0 at 20:43 IST; governing pack `00_governance/CURRENT_PROTOCOLS_2026-12-23/`.
- **Rule:** every claim below was checked live from commands at the stated time. Nothing marked done
  without evidence.

## 1. Fleet cleanup and restart (verified `paseo agent ls` 20:44–20:50 IST)

- **Duplicate archived:** L0-MED duplicate `321890ce-e075-4816-9bf1-b21afa70087a` (idle, sitting in
  the control-plane workspace) archived 20:42 IST. Live agent list no longer shows it.
- **L0-B created:** `9e872623-1065-482e-b560-a9428d036dbe` in ZEE workspace `wks_b6bb33db51071719`
  (cwd `/Users/srujansai/Desktop/ZEE`), 20:43 IST, provider `opencode/freellmapi/claude-sonnet-4-5`.
- **All 5 L1s live in control plane** `/Users/srujansai/Desktop/VS R&D CP` (workspace `wks_5ea7ef57c382815c`):
  - L1-A Theme A `5a63a4ab-fc1d-41cc-91ae-963cd9aea4e3`
  - L1-B Theme B `1e8cc17e-fe80-4391-850d-0336dc4969ae`
  - L1-MC MediaCell `1daba984-44dd-4cbe-b89b-6f67b44ecf0e`
  - L1-MED Medical Dataset `23cd346f-2ca0-4a04-8c2c-93c911a4920b`
  - L1-SB Media Second Brain `e0aedde9-2195-485d-b43a-b8d10bd936c3`
  - L2 `2a3aa31c-bfa3-4bac-8c7e-f7277890d696`
- **All 5 L0s live in their project workspaces:**
  - L0-A Theme A `bdf8fe12-4701-40c7-81c0-895361fe3acf` → ZEE `wks_b6bb33db51071719`
  - L0-B Theme B `9e872623-1065-482e-b560-a9428d036dbe` → ZEE
  - L0-MC MediaCell `c1587e1c-343d-4f99-9a08-fce930838559` → mediaCell `wks_d90968e3bafc9f67`
  - L0-MED Medical Dataset `437ba90f-d8f1-4784-b3b7-e95522175dc5` → Med Dataset `wks_72b93b7cd9670028`
  - L0-SB Media Second Brain `937cd0ea-bcd2-4b03-aa99-ba8e843cbb71` → Media Second Brain `wks_5409725ac8987ef6`
- **Preserved exceptions (out of workflow):** Grok `d2b0e11f-1da6-4649-8781-02e7fd690ffb`;
  old Medical L0 `43329fe5-ff6a-4c02-8597-19dbf9a24935`.
- **Held (no agents):** South / Vault Vision / Vajrastra, RAG-RL.
- **Restart steers dispatched 20:44 IST** to all 9 L1/L0 agents from `04_dispatch/outbox/L2-RESTART-*.md`;
  all idle agents started new turns. Additional corrections sent 20:50 IST: L1-MC must act as L1 and
  direct L0-MC (not spawn verification itself); L0-B must not count L0-A's ZEE workers as its own.

## 2. Worker swarm (real sessions only; never fabricated)

- **Theme A — 5 real workers created by L0-A at 20:48–20:49 IST in ZEE workspace:**
  `8c83d67…` W-LEAK key absence and leak scan (`opencode/flint-v1.1-free`, running);
  `d83816f…` W-MAN ZEE root manifest audit (`opencode/nemotron-3.5-lightning-free`, running);
  `107965f…` W-INV ZEE workspace inventory (`opencode/mimo-v2.6-flash-free`, running);
  `61e15c4…` W-PRIV hosted store privacy dossier (`opencode/subq-savant-1.4-free`, idle after producing
  `outputs/l2_1423/theme_a_product/evidence/restart_2026-12-23/HOSTED_STORE_PRIVACY_DOSSIER.md` + `PRIVACY_NOTICE.json`);
  `3c65fb6…` W-URL Theme A URL truth (`opencode/deepseek-v4.1-flash-free`, idle after producing
  `evidence/restart_2026-12-23/URL_TRUTH.json`).
- **Theme B, MediaCell, Medical Dataset, Media Second Brain:** worker rosters not yet verified at 20:51 IST;
  L0s directed to create ≥5 real workers each. Count will only be recorded from live agent IDs with tasks/outputs.

## 3. Provider repair — owner-authorized, verified

- **Hermes — FIXED 20:49 IST.** Root cause: Hermes gateway stopped since 14 Dec; launchd cannot manage it on
  this macOS (`bootstrap failed: 5`). `hermes gateway start` launched detached process pid 7754 (control socket
  `~/.hermes/gateway.sock`). Verified: `paseo provider ls` → `hermes available Enabled`;
  `paseo provider diagnostic hermes` → `Models: 45 / Status: Ready`; `paseo provider models hermes` → 45 models.
  Note: detached gateway does not auto-start at login/restart on crash.
- **freellmapi — VERIFIED LIVE 20:48 IST.** `http://127.0.0.1:31415/v1/models` HTTP 200, 327 models;
  chat completions `auto` and `claude-sonnet-4-5` HTTP 200 (routed to `qwen/qwen3.8-27b`). No config changed.
- **PPLX — STILL DEAD.** Both `perplexity/glm-5.3-flash` and `perplexity/deepseek-v4.1-flash` → HTTP 401
  `insufficient_quota` ("add credits at console.perplexity.ai/project/billing"). Owner-funded credits required;
  route remains unusable until re-tested.
- Recorded in `01_portfolio/L2_ACTIVE_ORDER.md` model-route section and
  `~/.config/opencode/MODEL-PROVIDERS-STATE.md` (2026-12-23 20:50 IST entry).

## 4. Closure gates — NOT accepted (live verification 20:39–20:50 IST)

- **MediaCell:** `MANIFEST.sha256` unchanged 247,016 B `c17b6add…` 1484/1484 OK (20:35:00);
  `PROJECT_FILE_STRUCTURE_MANIFEST.md` still stale 3,263 B `8b813e70…` (20:28:46);
  `CLOSURE_CONTRACT.md` still stale 1,924 B `94c83e70…` (20:28:53); `.bak` `a7ea87c0…` pre-clean snapshot.
  CP-root stray manifest archived 20:45 IST to
  `_archive_2026-12-23/control_plane_stray_MANIFEST_2026-12-23/` (pointer included).
- **Medical Dataset:** `_closure_2026-12-23/CLOSURE_CONTRACT.md` unchanged 3,176 B `c6139485…` (20:28:47,
  four wrong WAV hashes); manifest 15,674 B `cd3e5092…` (20:27:59); inventory 1,995,805 B `dc855fcc…` (19:59:47).
  Live WAV hashes independently verified by L2: dp_S1 `45e0f05a…306fde`; dp_S2 `2e6994b9…72f1f`;
  tc_S1 `4b028fa1…dad14`; tc_S2 `f7f6c74d…133e92`. OI-4 and competing-canonical conflict remain OPEN.
- **Theme A:** `ZEE/PROJECT_FILE_STRUCTURE_MANIFEST.md` (20:35:29, 16,237 B `6692979f…`) corrected or under
  correction for its future-dated header (20:45); L1-A promoting TA-V1.4 contract draft to L0-A. W-URL and
  W-PRIV produced evidence files (see §2).
- **Theme B:** L1-B read the restart order and is sending the authoritative contract to L0-B. Live production
  TB-V1.2 URL `https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app`; TB-V1.3 branch `tb-v1.3`
  HEAD `629809c`; cut-over paused.
- **Media Second Brain:** L1-SB wrote `VERSION_CONTRACT_v2026-12-23.md`; P05 closure still not accepted
  pending final manifest/archive verification and separation of verifier warnings from verified outputs.

## 5. Governance and source state

- `01_portfolio/L2_ACTIVE_ORDER.md` §0 updated 20:43 IST with owner restart order.
- `01_portfolio/project_registry.yaml` rewritten 20:45 IST (SHA-256 `687c341e980db99c9ac416195a2537afffa04c6bbcd306aa6fb39d7fad1a7720`),
  synced byte-identical to `00_SOURCE_VAULT/05_PROJECT_REGISTRY.yaml`; pre-edit copy archived at
  `_archive_2026-12-23/project_registry_pre_2045_2026-12-23.yaml` (`9ca69aed…`).
- `00_SOURCE_VAULT/00_INDEX.md` updated with §4.1 restart-order state.
- **Source discovery:** newest protocol pack remains `00_governance/CURRENT_PROTOCOLS_2026-12-23/`; no newer
  call/transcript on disk. Downloads WhatsApp zips hash-verified as already ingested at 20:08 IST
  (`da834adb…` Vinay, `70a8759a…` Nilesh).

## 6. Next checks for L2 (read-only)

1. Verify MediaCell and Medical Dataset live file mtimes/hashes after L0/L1 complete corrections; re-run
   `shasum -a 256 -c MANIFEST.sha256` for MediaCell and compare docs byte-for-byte claims.
2. Verify each active L0 has ≥5 real Paseo workers (labels/tasks/outputs) — currently only Theme A verified.
3. Verify Theme A TA-V1.4 contract active and ZEE root manifest timestamp corrected; Theme B contract sent to L0-B.
4. Re-check Paseo provider statuses periodically; keep Hermes gateway alive; PPLX remains owner-blocked.
