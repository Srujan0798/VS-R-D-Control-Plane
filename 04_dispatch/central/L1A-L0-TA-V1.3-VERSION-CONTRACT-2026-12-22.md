# ZEE THEME A (Contract OCR) — L0 VERSION CONTRACT `TA-V1.3` "Hosted & Closed"

**From:** L1-A, Theme A product owner (control plane, `/Users/srujansai/Desktop/VS R&D CP`)
**To:** L0-A, Theme A execution lead (workspace `wks_b6bb33db51071719`, cwd `/Users/srujansai/Desktop/ZEE`)
**Written:** 2026-12-22 20:20 IST · **Priority:** P0 · **Release version tag:** `TA-V1.3`
**Protocol basis:** `00_governance/CURRENT_PROTOCOLS_2026-12-22_UNIFIED_FINAL/` — `GOVERNING_FINAL_OPERATING_CONTRACT.md` (sections A, C, D, E, G), `L1_L0_WORKER_EXECUTION_AND_COMMUNICATION.md`, `THEME_A_CONTRACT_OCR_COMPLETE_PRODUCT_CONTRACT.md`, `SOURCE_INVENTORY_AND_TRANSCRIPT_TRUTH.md`; and `04_dispatch/central/L1_STANDING_ORDER_UNIFIED_2026-12-22.md`.
**Supersedes for execution:** every earlier Theme A L0 contract. In particular `04_dispatch/outbox/L1A-L0-TA-V1.3-RELEASE-CONTRACT-2026-12-22.md` and its copies in `ZEE/_inbox_from_L1/2026-12-22_TA-V1.2/` and `.../2026-12-22_TA-V1.3/` are **history, not this version** (that file's own header says it is a TA-V1.2 continuation). Do not execute them. This file is the only active Theme A contract.

---

## 0. HARNESS RULES (apply to you and every worker you spawn)

**0.1 Always-on skill list (owner rule).** Every protocol and dispatch starts with this list: graphify, catchup, readchk, nba, factchk, mandela, ssotize, laya-gate, ecc:deep-research, ecc:research-ops, ecc:ecc-guide, ecc:ecc-recipes, ecc:market-research, ecc:scientific-thinking-literature-review, ecc:eval-harness, ecc:benchmark-methodology, ecc:pytorch-patterns, ecc:mle-workflow, ecc:verification-loop, ecc:unified-memory, ecc:terminal-ops, ecc:council-multi-model, ecc:living-docs-governance, ecc:santa-method, ecc:loop-design-check, ecc:security-review, ecc:product-lens, ecc:operator-approval-loop, ecc:cost-tracking, superpowers:systematic-debugging, superpowers:verification-before-completion, superpowers:dispatching-parallel-agents, workflow-authoring, anthropic-skills:docs.
Load a skill when your current step matches it, and only count it when it produced traceable work (a file, a command output, a commit). The governing contract (section G) forbids "used all skills" claims. Non-negotiable minimum for this version: **verification-before-completion / ecc:verification-loop before any "done"**, **ecc:security-review** on the access gate, **superpowers:systematic-debugging** on any failure, **superpowers:dispatching-parallel-agents** for worker fan-out. If a skill id is not available in your runtime, skip it and say so in the completion report — never pretend.

**0.2 Owner rules that bind you.** Ask before moving, deleting or downloading: in this version that means **no downloads at all, no deletions, no moves** (copy instead). Never claim a result without a command whose output reproduces it.

**0.3 Communication.** Workers talk only to you. You talk to L1 **once**, when the whole version is integrated and the evidence is on disk, by ending your turn with the completion summary (section 9). Escalate early only for an urgent security, access, irrecoverable-blocker or scope-threatening risk — also by ending your turn with the blocker stated plainly. No status spam, no premature "done".

---

## 1. SITUATION — verified by L1-A on 22 Dec 2026 (re-verify; do not trust me)

### 1.1 What is on disk and working

| Item | Path (under `ZEE/outputs/l2_1423/theme_a_product/`) | Verified state |
|---|---|---|
| Lane root | `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product` | 154 MB. **Not a git repository** — neither is `ZEE/` itself |
| Accepted release | `release/` | `TA-V1.2`. 41 MB. `README.md`, `DEFECTS.md` (D1–D9), `start.sh`, `stop.sh`, `run_tests.sh`, `RELEASE_MANIFEST.json`, `app/`, `runs/` (12 real-contract runs **with the source PDFs**), `demo/` |
| Gate harness | `tools/gate_checks.py` | I ran `/usr/local/bin/python3 tools/gate_checks.py` at ~20:08 IST: **11/11 gates PASS, `all_pass=True`** |
| Engine | `product/contract_extractor/*.py` | `ENGINE_VERSION = "1.1.0"`, `SCHEMA_VERSION = "zee.theme_a.field_schema.v1"`, 14 fields, 5 states (`FOUND`, `NOT_PRESENT`, `NOT_FOUND_IN_DOCUMENT`, `AMBIGUOUS`, `NEEDS_REVIEW`) |
| Run identity | `product/contract_extractor/pipeline.py` | `run_id = "TA-" + sha256(pdf_sha256|ENGINE_VERSION|config_hash)[:16]`; `config_hash` hashes `{parse options, SCHEMA_VERSION, ENGINE_VERSION, tau_found}` — **not source bytes** |
| Server | `product/server/{app,__main__,errors,runs,security}.py` | FastAPI. One `threading.Lock` (`STATE["lock"]`) is taken both by `extract()` and by `get_pipeline()`, which `health()` uses |
| Frontend | `frontend/` | React + Vite SPA, built `dist/`, vitest. Table: attribute · indicator · value · state · reference, right-side pdf.js viewer with overlay |
| Immutable runs | `runs/TA-*` | 12 dirs, real third-party executed contracts |
| Real contracts also at | `contract_ocr/samples/*.pdf`, `evidence/runs/*/input/source.pdf` (20+ copies), `release/runs/*/input/source.pdf` | Confidential third-party documents |
| Synthetic fixtures | `synthetic_corpus/01..09_*.pdf` + `build_corpus.py` + `manifest.json` | 01 direct table, 02 multicolumn+annexure, 03 presence/ambiguous/needs-review, 04 clean scan, 05 degraded rotated scan, 06 encrypted, 07 prompt injection, 08 XSS metadata, 09 malformed |

### 1.2 Live infrastructure (verified 20:13 IST — treat as facts to protect)

- **Theme B (Vinay's first priority) is live and must not be disturbed:** ngrok agent pid **93418** (`ngrok http 127.0.0.1:18102 --region in`), ssh forward pid **57085** (loopback `127.0.0.1:18102` → VaultStack PC `srujan@100.105.243.101:8102`), keeper pid **69831**. Its public URL is `https://5e34-2401-4900-88e1-8a8a-994e-4f1e-40c5-f34c.ngrok-free.app` (tunnel name `command_line`), recorded in `ZEE/outputs/l2_1423/theme_b_hosting/demo_pack_2026-12-21/CURRENT_URL.txt`.
- The ngrok local agent API answers at `http://127.0.0.1:4040/api/tunnels` (ngrok **3.39.16**, config `~/Library/Application Support/ngrok/ngrok.yml`). I did **not** test adding a tunnel.
- **No Theme A server is running.** Port **8766** is free.
- This Mac has a tailnet address `100.125.67.18` (for information only — not used in this version).

### 1.3 Why this version exists

TA-V1.2 closed the launch path on the laptop only (`127.0.0.1:8766`). The stakeholder still cannot open the product. `DEFECTS.md` itself records that one pathological PDF can hold the only extraction slot (D1), that the release ships third-party contract bytes (D5), and that the frozen engine carries 34 lint findings (D9).

---

## 2. STAKEHOLDER EVIDENCE (labelled per governing contract section D)

| # | Statement | Source | Label |
|---|---|---|---|
| E1 | "for the ocr thing only i'm getting problem … the server problem i'm unable to connect" | Vinay call 21 Dec 16:29, segments 4–6 (Srujan speaking; audio sha `ddac5b02…`) | exact ASR words; speaker from L2 diarized record |
| E2 | "can you show me anything that is like full completed" / "try to close one thing, please" | same call, seg 77–79, 124–125 (Vinay) | exact ASR words |
| E3 | "the video extraction part is the first one priority from my side and the OCR is second" | same call, seg 140–143 (Vinay) | exact ASR words |
| E4 | "I think you shared some repo also can you host it on server and set it up for me so that I can see it … just message me when you post it" | same call, seg 148–158 (Vinay); Srujan answers "ok I will do it" | exact ASR words. **Which repo is unclear** (it follows the Theme A/B discussion) |
| E5 | "if you ask these agents to build it, they will put up a very rubbish code" / "build production level code, how to structure the code" | same call, seg 105–106, 157–166 (Vinay) | exact ASR words |
| E6 | "contract ocr … it is normal now so we need to make it more clear … the main only thing is it need to match" | Vinay call 20 Dec 20:04 (audio sha `4f6e8835…`, transcript `02_memory/sources/recordings/2026-12-20/vinay_20261220_2004_transcript.txt`) | exact ASR words; single-stream, speaker inferred |
| E7 | "i think open contract or something tool which i shared to you … see how it's working and … some of its ideas we can take and make our thing better so exactly we need to find out what's the clause in the contract" | same call | exact ASR words. **Tool identity unresolved** |
| E8 | "we will be having a lot of this contract and from these contracts i want to make a very structured output such that … get into a proper table or a proper structure … with the yes no button where and the reference also so that one can easily verify" | same call | exact ASR words |
| E9 | After contract upload, show extracted attributes and values and exactly where each came from in the PDF in a right-side viewer; UI polish deprioritized | `THEME_A_CONTRACT_OCR_COMPLETE_PRODUCT_CONTRACT.md` (owner-supplied 22 Dec) | faithful paraphrase of Nilesh's requirement |
| E10 | 14 attributes | `contract_ocr/samples/List of attributes.docx` = `product/contract_extractor/schema.py` `FIELDS` | verified on disk. Never invent a field |
| E11 | "90 percent" | Vinay 20 Dec, informal | **Not a metric.** No human-reviewed gold set exists |

**L1-A reading (binding for your priorities):**

1. **The stakeholder-visible defect is reachability.** A loopback-only demo has not closed "unable to connect". This version must put a gated, verified URL in front of the stakeholder. (E4 applied to Theme A is an **inference, medium confidence**; the L2 standing order to L1 says "deploy".)
2. **Exposing TA-V1.2 as built would leak third-party contracts** (`release/runs/*/input/source.pdf`, D5). Reachability is only acceptable behind an access key and with a hosted store that contains no real contract.
3. **Code quality is a named stakeholder requirement** (E5). D9 is paid in this version, with proof that behaviour did not change.
4. **Theme B outranks Theme A** (E3). Nothing you do may degrade, restart or rotate Theme B.
5. E8 (many contracts → one table) is real and **not in this version**; it is TA-V1.4 (section 12). Do not start it.

---

## 3. OUTCOME — the whole version, you own all of it

A reviewer receives a URL and an access key, opens Theme A from another machine, enters the key once, sees the synthetic demo runs, uploads a contract, gets the 14-row table with its source references, clicks a field and sees the exact cited words highlighted in the right-hand PDF, records a review decision, and downloads JSON and CSV. While a pathological upload is running the service stays responsive and the upload is cut off at a time budget. The same build runs locally with one command. The engine produces **byte-identical** results to the accepted TA-V1.2 on the whole corpus, is lint-clean, and the whole product tree is under version control with a release commit. **A working, reachable, honest product — not documents.**

---

## 4. ORDER OF WORK

Do these in order. After each step is integrated and its gates are green: commit to the branch and append one line to `evidence/v1.3/PROGRESS.md` (what, command, result, commit). If you die, your replacement resumes from that file.

| Step | Work item | Gates |
|---|---|---|
| 0 | Read this file, `release/README.md`, `release/DEFECTS.md`, `docs/INTERFACE_TA-V1.2.md`, `docs/SCHEMA_AND_STATE_CONTRACT.md`, `tools/gate_checks.py` | — |
| 1 | Preserve the baseline; version control (W1) | G12 |
| 2 | Write `docs/INTERFACE_TA-V1.3.md` (the contract between backend and frontend) **before** parallel work | — |
| 3 | Service robustness (W3) + access control (W4) backend, and frontend (W5) — in parallel against the interface | G14, G15, G16, G17 |
| 4 | Engine lint debt with byte-identical proof (W2) — independent, can run in parallel from step 1 | G13 |
| 5 | Hosted deployment (W6) and reachability verification (W7) | G18, G19, G20, G21 |
| 6 | OpenContracts idea review (W8) — bounded side task, never blocks release | — |
| 7 | Release bundle, extended gate harness, completion report (W9) | all |

---

## 5. WORK ITEMS

### W1 — Preserve the known-good baseline and put the product tree under version control

- **Before editing anything**, copy `release/` → `releases/TA-V1.2/`. Re-hash every file listed in `releases/TA-V1.2/RELEASE_MANIFEST.json` and prove the copy matches (record file count and mismatches in `evidence/v1.3/baseline_preservation.json`). Never write into `releases/TA-V1.2/` again. This is the rollback.
- Snapshot sha256 of the whole product tree: `evidence/v1.3/baseline_sha256_before.json` (reuse `tools/baseline_hashes.py`).
- `git init` **at** `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/` (not at `ZEE/`). Repo-local identity only (`git config user.name "zee-theme-a-l0"`, `user.email "zee-theme-a@local"`); **never** touch global git config; **no remote, no push, no hooks**.
- `.gitignore` must keep out: caches (`__pycache__/`, `.pytest_cache/`, `.ruff_cache/`), `node_modules`, `frontend/dist/`, virtualenvs, `runs/`, `release/`, `releases/`, `hosted/`, `evidence/runs/`, and **every PDF/DOCX except the synthetic fixtures in `synthetic_corpus/`**. Tracked = source, tests, tools, docs, e2e harness, `frontend/` sources and config, `hosting/` scripts, `synthetic_corpus/` fixtures + builder + manifest, requirements.
- **Nothing containing real-contract bytes or real-contract extracted content may be tracked.** That includes the 12 PDFs, their filenames, and files that quote their terms (`evidence/corpus_real.json`, `evidence/locator_accuracy.json`, `evidence/review_worksheet.csv`, `release/demo/*`, screenshots of real contracts). Prove it (G12).
- Commit sequence on `main`: (1) baseline commit = exactly the accepted tracked state, tag **`ta-v1.2-accepted`**; then branch **`ta-v1.3`** for all work; (2) frequent work commits; (3) release commit on a clean tree, tag **`ta-v1.3`**.

### W2 — Pay D9 lint debt; prove the engine's behaviour did not change

- `ruff check product` → **0 findings** (today: 34 — parse.py 16, extract.py 4, docmodel.py 4, validate.py 3, result.py 2, one each in typers/schema/pipeline/decide/cli). Also `ruff check tests tools e2e` → 0 (today 0 / 1 / 3). Use the project's existing ruff configuration. **Do not add ignores, per-file-ignores or rule exclusions to get there**, and do not change rule selection after seeing results.
- **Behaviour-preserving only.** No change to schema, field list, labels, regexes, thresholds, parsing or decision logic, output keys, ordering, number formatting. Watch the classic traps: an "unused import" with side effects; an "unused variable" whose right-hand side has a call; `E741` renames of `l` that shadow or miss a use; `E702` splits that change semantics.
- **Capture the before-state first**: before any engine edit, extract every synthetic input (01–09) into `evidence/v1.3/engine_before/` through the unmodified engine.
- **Proof (G13)**: after the cleanup, re-extract the 12 real inputs into a temp dir (never write `runs/TA-*`) and every synthetic input; `result_sha256` and `run_id` must be **identical** to `runs/TA-*/audit.json` (real) and to `evidence/v1.3/engine_before/` (synthetic); inputs 06 and 09 must fail with the same error codes. `ENGINE_VERSION` stays `"1.1.0"`. **Any difference means the change is not behaviour-preserving: revert that change.** Do not bump the version to hide it — this version must not change extraction.
- Report extraction latency before/after on the 12-run corpus (`audit.json` timings): median and max. A regression of more than 25 % in median must be explained or fixed.

### W3 — Service robustness (closes the availability part of D1)

Required behaviour (design is yours, but see the constraints):

- **R1 Health never waits on extraction.** `GET /api/health` must answer in under 1 s at all times, including while an extraction is running and while the engine/OCR models are loading.
- **R2 Server-side time budget.** Default **180 s per extraction** (`EXTRACTION_BUDGET_S` overrides, for tests). On expiry the work is **actually stopped** — the process doing the extraction is terminated, not abandoned — the slot is freed, the client receives a defined error (HTTP **504**, code **`EXTRACTION_TIMEOUT`**), and **no partial run is left looking complete** (nothing in the run store that `/api/runs` would list as a finished run). The service must accept and complete a normal extraction immediately afterwards.
- **R3 Bounded busy.** At most **1** extraction running and at most **2** waiting (`MAX_WAITING`). A further `POST /api/extract` returns HTTP **503**, code **`SERVER_BUSY`**, with a `Retry-After` header, at once — never an unbounded queue.
- **R4 TA-V1.2 semantics that must not change:** duplicate upload → same `run_id`, same `result_sha256`; a client that disconnects **during** an in-flight extraction does not cancel it (it completes, bounded by R2, and the result appears under previous runs); wrong extension 415; `.pdf` name with non-PDF bytes 415; empty 400; synthetic 06 → 422 `ENCRYPTED_PDF`; synthetic 09 → 422 `INVALID_PDF`; `TOO_MANY_PAGES`; 413; bad run id 400 `BAD_RUN_ID`; unknown run 404 `RUN_NOT_FOUND`; path traversal rejected.
- **R5 A job that is still waiting (not started) whose client disconnects is dropped**, not started later.
- **Constraints.** A thread cannot be killed, so "actually stopped" means process isolation or an equivalent you can demonstrate. Keep it portable to Linux (the likely future host) and safe under `spawn`. If model loading moves into a worker process, measure the per-upload cost (see W2 latency report). Do not add third-party dependencies: standard library + what is pinned in `release/requirements.txt`.

### W4 — Access control for hosted mode

- **Gated mode** is on when the server is started with `ACCESS_KEY_FILE=<path>` (file holds one key). In gated mode every route except a minimal `GET /api/health` requires a session. `/api/*` without a session → **401**. Application routes without a session → the access page only. **No document bytes, run list, export or audit is reachable without a session.**
- `POST /api/access` with JSON `{"key": "..."}`: correct key → session cookie and 200. Wrong key → 401 with a generic message. **6 wrong attempts within a minute from one client → 429 for a cooldown.** Compare with `hmac.compare_digest`. `POST /api/access/logout` ends the session.
- Session cookie: random token of at least 32 bytes, **`HttpOnly`**, **`SameSite=Lax`** or `Strict`, expiry ≤ 12 h, `Secure` whenever the request arrived over https. Server-side session store (memory is acceptable; say so in DEFECTS.md).
- **The key never appears in a URL, a log line, a commit, an evidence file or the completion report.** Tests use a throwaway test key. Generate the real key with `secrets.token_urlsafe(32)` into a file with mode `0600`.
- Ungated mode (no `ACCESS_KEY_FILE`) keeps the TA-V1.2 behaviour for local use. The server logs `access=gated` or `access=open` at startup.
- **Independent security review is required** (a worker who did not write the gate): path-normalisation bypass (`//api`, `%2e`, trailing slash, case), `HEAD`/`OPTIONS`, static-mount leaks, direct access to the run store or `release/runs`, cookie flags, session fixation, verbose errors, CORS (no credentialed cross-origin access), and upload limits. Findings and their fixes go in `evidence/v1.3/security_review.md`.

### W5 — Frontend

- Handle 401: show the access page; on a valid key load the app; provide a logout control. Keep it plain — UI polish stays deprioritized (E9).
- **Deep links (closes D8):** the server serves the SPA shell for non-API, non-file GET paths such as `/runs/TA-…`, and the SPA opens that run on load (with a clear "run not found" state otherwise). `tests/test_spa.py` currently asserts the 404 — update it deliberately and record the behaviour change.
- Everything else behaves as in TA-V1.2: 14 rows, the indicator mapping in `docs/SCHEMA_AND_STATE_CONTRACT.md` §3.2, the navigation and overlay rules, review decisions, JSON/CSV export. Handle the new 504 `EXTRACTION_TIMEOUT` and 503 `SERVER_BUSY` with clear messages.
- **No new npm dependencies and no `npm install`.** vitest stays green with new tests for 401 handling, the access form and deep-link load; `npm run typecheck` clean; build succeeds.

### W6 — Hosted deployment (this Mac; loopback + tunnel; gated; synthetic-only store)

Scripts live in git under `hosting/`; runtime state lives in `hosted/` (ignored by git).

- **`hosting/start-hosted.sh`** — idempotent (if already healthy, print status and exit 0 without restarting anything):
  1. Verify `release/`: re-hash every file against `release/RELEASE_MANIFEST.json`; refuse on any mismatch. The hosted service runs exactly the released bytes.
  2. Refuse unless the access-key file exists with mode `0600`; create it if absent and print **its path, never the key**.
  3. `RUNS_DIR=hosted/runs`. On first start, seed the demo runs by running the synthetic fixtures **01–05** through the hosted server itself.
  4. Bind **`127.0.0.1` only** — hard-coded; this script can never bind `0.0.0.0`. Port 8766 by default.
  5. Start the server detached; start the keeper detached. The keeper restarts the server if it dies and holds `caffeinate -i -w <its own pid>` so the laptop does not idle-sleep while hosting is on. It does **not** survive a reboot and installs nothing (no launchd, no system settings).
  6. Add the tunnel to the **running** ngrok agent through `http://127.0.0.1:4040/api/tunnels` (name **`zee_theme_a`**, `https` → `http://127.0.0.1:8766`). Read the ngrok documentation for version 3.39 before the call — do not rely on memory of its API.
  7. Write `hosted/CURRENT_URL.txt`, append `hosted/url_history.log` (timestamp, URL, tunnel name, server pid, release commit), and generate `hosted/TESTER_GUIDE.md` (URL, how the operator reads the key, the steps, the limits, what is not claimed).
- **`hosting/stop-hosted.sh`** — deletes **only** the `zee_theme_a` tunnel through the agent API, then stops keeper, `caffeinate` and server by their pid files.
- **`hosting/status.sh`** — server pid and loopback health; the `zee_theme_a` tunnel URL from the agent API; a read-only check of the Theme B tunnel; the key file path.
- **`hosting/runbook.md`** — start, stop, status, what to do after a reboot, after an ngrok agent restart (URL changes), how to rotate the key, how to roll back to `releases/TA-V1.2/`. Every command in it must have been executed by you.

**Theme B non-disturbance protocol (mandatory, every time you touch the tunnel):**

1. Before: record Theme B's public URL and `GET <that URL>/api/health` status and body → `evidence/v1.3/hosted/theme_b_before_after.json`.
2. Act (add or delete the `zee_theme_a` tunnel only).
3. After: repeat the same check. Theme B's URL must be unchanged and healthy.
4. If anything about Theme B changed or failed: delete the `zee_theme_a` tunnel immediately, re-check, and end your turn with the blocker.

**Never:** kill, restart or reconfigure ngrok pid 93418, ssh pid 57085 or keeper pid 69831; bind ports 18102, 8102 or 4040; edit `~/Library/Application Support/ngrok/ngrok.yml`; print or copy the ngrok authtoken; **start a second ngrok agent process** (I have not verified how v3.39 treats a second agent on the same credentials, and a wrong guess evicts Vinay's first-priority demo) — unless ngrok's official documentation for that version states it cannot affect the running agent's tunnels.

If a second tunnel cannot be added on this plan without touching Theme B: stop at that step, finish and verify everything else, leave the hosted service running on loopback, and end your turn with the exact error. That is an access blocker for L1, not a failure of yours.

### W7 — Reachability and hosted end-to-end verification

Run the whole sequence, then **stop and start once** (cold-start proof), then run the final checks and **leave the service running** — the final recorded URL must be the one that is live when you report.

- Through the **public URL**, from a process that is not the server (`curl`; record command, status, time):
  - `GET /api/runs` without a session → **401**; `GET /` → the access page.
  - Wrong key six times → **429** on the sixth.
  - Valid key (read from the key file inside the script; never echoed) → `GET /api/health` 200 → `POST /api/extract` with `synthetic_corpus/01_direct_table_all14.pdf` → 200 with 14 fields → `GET /api/runs/<id>/file` 200 → `GET /api/runs/<id>/export.csv` 200.
  - A real-contract run id from `release/runs` → **404** on the hosted instance (proof that the real store is not served).
  - Deep link `GET /runs/<id>` with a session → SPA shell.
- **Browser end-to-end through the public URL** (Playwright, `channel="chrome"`, no browser download): access page → enter key → app loads → open a seeded run → click a field → correct page and a non-zero overlay → review decision → JSON and CSV downloads. One screenshot per step in `evidence/v1.3/e2e_hosted/`, plus `e2e_report.json` in the shape of `e2e/ta_e2e/report.py`. The key must not be visible in any screenshot.
- **Recovery:** kill the server pid → `/api/health` 200 again within 30 s through loopback and through the public URL.
- **Local browser E2E** (`e2e/ta_e2e`) stays fully green on the V1.3 build.
- **Never send a real contract through the public URL.** Hosted tests use synthetic fixtures only.

### W8 — OpenContracts idea review (bounded; documents only; never blocks the release)

Vinay asked for this directly (E7) and it has not been answered. One worker, about one hour, read-only.

- The 19 Dec research note lists `https://github.com/Open-Source-Legal/OpenContracts`. Start there; state plainly that the match to "the tool Vinay shared" is **unconfirmed**.
- From the project's own README/docs, pick the **5–8 ideas** that matter for "find the clause in the contract; a structured yes/no-plus-reference table across many contracts". For each: what it does (with a link to the page that says so), what Theme A already has, what it would need, rough effort, the licence name as stated by the project, and a recommendation for TA-V1.4.
- Output `docs/OPENCONTRACTS_IDEA_REVIEW.md`, at most two pages. No code adoption in this version. No claim about the tool that its documentation does not support. If the web is unreachable, write `NOT REVIEWED — <reason>` at the top. Do not use Context7 quota for this after a quota or sign-in error.

### W9 — Release bundle, gate harness, completion report

- Rebuild `release/` as **`TA-V1.3`** with `tools/build_release.py`: `app/`, `app/frontend/dist/`, `runs/` (the 12 seeded real runs — local release only), `demo/`, `tools/locator_accuracy.py`, pinned `requirements.txt` (unchanged), `start.sh`, `stop.sh`, `run_tests.sh`, `hosting/`, `README.md`, `DEFECTS.md`, `RELEASE_MANIFEST.json` (sha256 and bytes of every file, `release_version: "TA-V1.3"`, `git_commit`, `git_tag`, engine/schema versions).
- Every release-tooling assertion of the literal `TA-V1.2` (`server` health, `start.sh`, `tools/l0_clean_setup.sh`, `tools/gate_checks.py`, `tools/l0_verify.py`, `tools/build_completion_report.py`, tests) moves to `TA-V1.3` deliberately; prove with a grep that no stale tag literal remains in an active path. `releases/TA-V1.2/` is the only place the old tag remains.
- **Gate harness:** extend `tools/gate_checks.py`. Gates 1–11 keep their strength (fix only the version literal). Add gates 12–21 from section 6. **Never delete, skip or weaken a check to go green.** If a check is itself wrong, fix the check and name it, with the reason, in the completion report.
- `README.md` — gated mode, time budget, busy behaviour, deep links, a pointer to the hosting runbook; keep the exact sentence `correctness vs human gold: NOT MEASURED`; no accuracy or "top-tier" claim anywhere.
- `DEFECTS.md` — update every entry: D1 (reduced — state the residual: one slot; an in-flight extraction continues after a client disconnect, within the budget), D3, D4, D5 (unchanged for the local release; the hosted store is excluded by G18), D6, D7, D8 (closed), D9 (closed). Add new entries with severity, repro, impact and mitigation for: the tunnel terminates TLS at ngrok (traffic is visible to ngrok), the URL rotates when the agent restarts, hosting depends on the owner's laptop staying awake, no persistence across reboot, the in-memory session store, and anything else you find.
- `docs/LATENCY_AND_COST.md` — per-route extraction time (text layer / mixed / scanned) as min, median and max from the 12-run audits; hosted round-trip for one synthetic upload; the infrastructure in use (free-tier tunnel, the laptop); what a permanent host would need. **No rupee or dollar figure without a cited source.**
- Clean-setup proofs for V1.3: `evidence/v1.3/clean_setup.log` (fresh copy of `release/` to a temp dir, `./start.sh`, upload one **synthetic** contract with `curl -F`, 14 fields, `./stop.sh`) and `evidence/v1.3/l0_clean_setup.log` (`bash tools/l0_clean_setup.sh`).

---

## 6. ACCEPTANCE GATES (each maps to a command and an output)

**TA-V1.2 gates 1–11 must still pass on the V1.3 build** (upload-to-results on real PDFs; explicit versioned schema; no hallucination; provenance for every field; evidence opens the right page; highlight matches; viewer on multi-page documents; failure cases; versioned regression set; honest quality claims; clean-setup demo).

**TA-V1.3 gates:**

| Gate | Requirement | Evidence |
|---|---|---|
| **G12** | Version-controlled baseline | `git -C <lane root>` has tags `ta-v1.2-accepted` and `ta-v1.3`; `git status --porcelain` empty; `git fsck` clean; no remote (`git remote -v` empty); a scan of every tracked path shows none of the 12 real-contract sha256 values, none of their filenames, and no file under the excluded data paths → `evidence/v1.3/git_hygiene.json` |
| **G13** | Engine behaviour unchanged and lint-clean | `ruff check product tests tools e2e` → 0; `result_sha256` and `run_id` identical for 12/12 real and N/N processable synthetic inputs; identical error codes for 06 and 09; `ENGINE_VERSION == "1.1.0"` → `evidence/v1.3/engine_equivalence.json` |
| **G14** | Health independent of extraction | ≥ 10 health polls during a real OCR extraction, every one < 1 s; report max → `evidence/v1.3/health_during_extraction.json` |
| **G15** | Time budget enforced | With a short test budget: 504 `EXTRACTION_TIMEOUT`; no orphan extraction process; no complete-looking partial run; next extraction succeeds |
| **G16** | Bounded busy | Beyond `MAX_WAITING`: 503 `SERVER_BUSY` with `Retry-After`, immediately |
| **G17** | Access control | Unauthenticated `/api/*` → 401 and no document bytes; valid key works; six wrong keys → 429; cookie flags as specified; the key is absent from every log, evidence file and commit (grep proof) |
| **G18** | Hosted store hygiene | No real-contract sha256 anywhere under `hosted/`; only synthetic seeds; a real run id → 404 on the hosted instance; `start-hosted.sh` refuses without a key file |
| **G19** | Remote reachability verified | The section W7 `curl` checks through the public URL, with timestamps and status codes; service left running → `evidence/v1.3/hosted/reachability.json` |
| **G20** | Hosted browser journey | Every step PASS through the public URL, screenshots without the key → `evidence/v1.3/e2e_hosted/e2e_report.json` |
| **G21** | Recovery and runbook | Kill → healthy within 30 s; one stop/start cycle; Theme B URL unchanged and healthy in every before/after record; every runbook command executed |

Also required: pytest, vitest, typecheck, build and the local browser E2E all green; `ruff` clean. The claims rule of gate 10 applies to every new document.

---

## 7. HARD RULES

1. **No installs or downloads.** No `pip install`, no `npm install`, no browser download. No external model calls — the engine stays deterministic and offline. The only outbound piece of infrastructure is the tunnel described in W6.
2. **Immutable:** `runs/TA-*`; `releases/TA-V1.2/`; `contract_ocr/**`; `handoff_nilesh_*`; everything under `video_finder/` and `outputs/l2_1423/theme_b*`; `~/Desktop/Med Dataset`, `~/Desktop/mediaCell` and all other projects; the control plane (`/Users/srujansai/Desktop/VS R&D CP`) is **read-only** for you.
3. **Theme B is untouchable** — see the non-disturbance protocol in W6.
4. **No deletion, no move.** Copy. No `rm -rf` outside directories you created in this version.
5. **No external send.** Nobody messages Vinay, Nilesh, Harshal or anyone else. No git remote, no push. L1 and the owner deliver the URL.
6. **Never expose without the key; never bind `0.0.0.0`; never put a real contract in the hosted store; never send a real contract through the public URL.**
7. **Engine behaviour is frozen** (W2). Do not "improve" extraction, the schema, the labels or the states in this version.
8. **Never fabricate.** A failing check is repaired and re-run; never deleted or skipped. Unresolved defects go to `DEFECTS.md`. A claim I cannot reproduce is rejected.
9. **Code quality is a stakeholder requirement.** Typed, modular, no dead code, no debug prints, README that matches behaviour.
10. **Provider failure means reroute immediately, never stop** (section 10). Commit often so work survives.

---

## 8. RUNTIME FACTS (verify before relying on them)

`/usr/local/bin/python3` 3.14.3 · PyMuPDF 1.27.2.3 · FastAPI 0.136.0 · uvicorn 0.44.0 · python-multipart 0.0.32 · httpx 0.28.1 · pytest 9.0.3 · playwright 1.58.0 · rapidocr 3.10.1 · onnxruntime 1.26.0 · `ruff` via `/usr/local/bin/python3 -m ruff` · node v26.14.0 / npm 11.21.3 · Google Chrome for Playwright `channel="chrome"` · ngrok 3.39.16 at `/opt/homebrew/bin/ngrok`. All of this is already installed — the TA-V1.2 release builds and tests offline.

---

## 9. COMPLETION REPORT (one file, one message, to L1)

`outputs/l2_1423/theme_a_product/L0_COMPLETION_TA-V1.3.json`, produced by `tools/build_completion_report.py`, containing: contract and version ID; baseline (`ta-v1.2-accepted`) and release (`ta-v1.3`) commits; the implemented user journey; artifact paths with hashes; environment and dependencies; exact install, run and test commands; test list with pass/fail output; test data identity; frontend/backend integration evidence; **deployment** — public URL, tunnel name, server and keeper pids, key file path (**not the key**), Theme B before/after result; demo script with sample inputs and outputs; measured latency and cost; known defects, gaps and mitigations; the acceptance checklist for gates 1–21 as PASS / FAIL / NOT TESTED with the evidence path for each; skills actually invoked and what each produced; your recommended next version. It must contain the exact sentence `correctness vs human gold: NOT MEASURED` and no accuracy claim. **Do not hide gaps.**

End your turn with a short summary pointing at that file and at `evidence/v1.3/PROGRESS.md`.

---

## 10. ROUTES

- **You and your workers:** `opencode/zai-coding-plan/glm-5.4`. Fallback: `opencode/nvidia/z-ai/glm-5.3-flash` or `opencode/zai-coding-plan/glm-5.3-flash`.
- **Do not use:** `minimax-code` (quota exhausted per the L2 standing order); the `nvidia-nim` provider (labelled for L2/L1 only); `antigravity`, `codex`, `copilot` (previously capped — not re-verified, so avoid).
- If a route dies, respawn the worker on a live route with the same file-ownership assignment; the work resumes from disk and git.

---

## 11. WHAT L1 WILL DO WITH YOUR REPORT

I re-verify the artifacts myself, in my own session: run `tools/gate_checks.py` and read its exit code directly; run the clean-setup proof; curl the public URL without a key (expect 401) and with the key from the file; re-extract a sample of the corpus and compare hashes; run `ruff`; read the git log and tags; check the Theme B URL; look at your screenshots. Anything I cannot reproduce is not accepted, and I issue a revised complete contract with the reason. I remain accountable for the outcome either way.

---

## 12. OUT OF SCOPE (planned later — do not start)

- **TA-V1.4 "Many contracts"** (E8): batch upload, a cross-contract table (14 attributes × N documents, Yes / No / Needs-verification + value), cell click → source, batch exports, reviewer correction with the corrected value captured.
- **TA-V1.5 "Measured"**: a human-reviewed gold set grown from reviewer decisions, with honestly defined metrics (E11).
- Adopting any OpenContracts idea in code (decided by L1 after W8).
- Binding on the LAN or tailnet, permanent hosting on the VaultStack PC, any system-level service — these are owner decisions.

---

## 13. ADDENDUM — 2026-12-22 20:21 IST (L1-A)

Corrects the E7 label and sharpens W8. **Nothing else changes** — no requirement, gate, rule or route. The hash recorded at dispatch (`2b69cb67…d12`) covers everything above this section.

### 13.1 Source fact (verified by L1-A)

Vinay WhatsApp export `02_memory/sources/whatsapp/2026-12-18/vinay_reupload_2209/WhatsApp Chat with Vinay Gahlot.txt` (file sha256 `a533e40df619d384f6cb0727bc492b8640a2e7dba9772cbac5be1fc55cf964ec`), exact lines:

- `17/12/26, 11:09 pm - Vinay Gahlot: https://github.com/Open-Source-Legal/OpenContracts` — the link alone, three days before the 20 Dec call.
- `18/12/26, 1:13 am - Vinay Gahlot: Schema-based term extraction	ContextGem	Declarative extraction of typed values such as dates, amounts, booleans, and JSON objects, with every fact traced to its source paragraph or page` (he adds the licence, Apache 2.0)
- `18/12/26, 1:13 am - Vinay Gahlot: Classical/legal NLP	LexNLP	Segmentation, heading detection, date/amount extraction, and named entities for legal and regulatory text`
- `18/12/26, 1:13 am - Vinay Gahlot: are you using them as well ?`
- `18/12/26, 3:38 am - Vinay Gahlot: Please share the samples without pii`

### 13.2 Effect on this contract

- **E7 is confirmed, not unresolved:** the stakeholder's own link identifies the tool. In W8 remove the word "unconfirmed" and cite 13.1.
- **W8 grows by one short section, still documents only.** For **ContextGem** and **LexNLP**, from their own documentation, produce the same idea table you produce for OpenContracts: what it does (linked to the page that says so), what Theme A already has, what it would need, rough effort, the licence name as the project states it, and a recommendation. Vinay asked about these two by name; his question is still unanswered and this note is the start of an honest answer.
- **Still forbidden in this version:** installing, downloading or running OpenContracts, ContextGem or LexNLP. The benchmark against them is a later version. W8 still never blocks the release, and an unreachable web still gets `NOT REVIEWED — <reason>`.
- Treat "Please share the samples without pii" as further reason for rule 6: real contracts never enter the hosted store and never travel through the public URL.

---

## 14. ADDENDUM — 2026-12-23 10:15 IST (L1-A — Option 1 Tunnel Decision: VaultStack PC Deployment)

**Authority:** Owner directive relayed via L2 (`VS-L2-ORCHESTRATOR`) and L1-A contract §5 W6 authority. Resolves the TA-V1.3 public tunnel blocker recorded in `L0_COMPLETION_TA-V1.3.json` (`afaaa00`). Supersedes the Mac-only hosting target in §5 W6 and the VaultStack PC exclusion in §12; supersedes §10 routes with `L1_STANDING_ORDER_UNIFIED_2026-12-22.md` §6 (`antigravity/gemini-4-neon`, `full-access`). **All other rules, gates (G1–G21), security boundaries, and Theme B non-disturbance constraints remain in full force.**

### 14.1 Prior integrated state (do not redo W1–W9 core work)

Branch `ta-v1.3` at commit `afaaa00` already passes **17/21 gates** (G1–G11, G13–G18 PASS; G12 clean/0-hits with tag `ta-v1.3` held pending tunnel; Mac loopback hosted G19–G21 verified). Preserve `releases/TA-V1.2/`, `runs/TA-*`, and all existing passing gates.

### 14.2 Option 1 Deployment Architecture (VaultStack PC alongside TB-V1.2)

- **Target host:** VaultStack PC `vaultstackai` (`srujan@100.105.243.101`, SSH key `~/.ssh/vinay_ocr_rsa`, `Linger=yes` already enabled).
- **Directory layout (matches TB-V1.2 pattern):**
  - Release tree: `/home/srujan/zee-theme-a/app/releases/ta-v1.3` (copied from verified `release/` WITHOUT the 12 real-contract PDFs/runs — synthetic-only store!)
  - Active symlink: `/home/srujan/zee-theme-a/app/current -> /home/srujan/zee-theme-a/app/releases/ta-v1.3`
  - Hosted synthetic-only runs store: `/home/srujan/zee-theme-a/app/runs` (seeded via the running gated server using synthetic fixtures `01..05` only; **never copy real contracts or `release/runs/` to VaultStack PC** — G18 applies strictly to the PC store too!)
  - Secrets: `/home/srujan/zee-theme-a/app/secrets/access.key` (mode `0600`, generated via `secrets.token_urlsafe(32)`; **never printed, logged, committed, or included in reports**)
  - Logs & URL state: `/home/srujan/zee-theme-a/app/logs/` (`CURRENT_URL.txt`, `url_history.log`, `server.log`, `watchdog.log`, `TESTER_GUIDE.md`)
  - Scripts: `/home/srujan/zee-theme-a/app/scripts/`
- **Python runtime on VaultStack PC:**
  - **Never modify** `/home/srujan/zee-video-venv` (Theme B) or `/home/srujan/zee-ocr-venv`.
  - Create an isolated `/home/srujan/zee-theme-a/venv` (Python 3.12) on `vaultstackai` with **only** the packages already pinned in `release/requirements.txt` (or verify pure-Python overlay if zero downloads suffice) — Mac remains strictly zero-installs. Prove synthetic extraction (`01..05`) matches expected 14-field outputs on `vaultstackai` (`ENGINE_VERSION = "1.1.0"`).
- **Systemd user units (under `~/.config/systemd/user/` on `vaultstackai`):**
  1. `zee-theme-a.service` — runs the gated TA-V1.3 FastAPI server bound strictly to **`127.0.0.1:8766`** (`ACCESS_KEY_FILE=/home/srujan/zee-theme-a/app/secrets/access.key`, `RUNS_DIR=/home/srujan/zee-theme-a/app/runs`), `Restart=always`, `RestartSec=2`.
  2. **Shared ngrok agent (CRITICAL — Theme B non-disturbance):**
     - `zee-video-finder-ngrok.service` is ALREADY running the single free-tier ngrok agent on `vaultstackai` (`/usr/local/bin/ngrok http 127.0.0.1:8102`, local API `http://127.0.0.1:4040/api/tunnels`, Theme B live URL `https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app`).
     - **NEVER start a second concurrent `ngrok` agent process** (neither on Mac nor on `vaultstackai` — risks `ERR_NGROK_108` and evicting Theme B).
     - **Preferred non-disruptive registration:** Register tunnel `zee_theme_a` dynamically on the live shared ngrok agent via `POST http://127.0.0.1:4040/api/tunnels` (`{"name":"zee_theme_a","proto":"http","addr":"http://127.0.0.1:8766","schemes":["https"],"inspect":false}`). Add a lightweight `zee-theme-a-ngrok.service` (or watchdog script + cron/timer) that ensures `zee_theme_a` is registered against the shared `127.0.0.1:4040` agent (without spawning a second `ngrok` daemon) and keeps `CURRENT_URL.txt` / `url_history.log` updated.
     - **Theme B protection rule:** Run Theme B before/after checks around every tunnel operation (`evidence/v1.3/hosted/theme_b_before_after.json`). **Never stop, restart, or modify `zee-video-finder.service`, `zee-video-finder-ngrok.service`, or `/home/srujan/.config/ngrok/ngrok.yml` in a way that drops or rotates Theme B's URL.**
     - **If ngrok's free-tier account rejects a 2nd concurrent tunnel on `127.0.0.1:4040` (e.g. plan endpoint limit):** Do NOT touch Theme B's ngrok service; leave `zee-theme-a.service` running and verified on `vaultstackai:8766`, record the exact ngrok API HTTP status + error body, verify Theme B is unchanged, and escalate immediately to L1-A.
- **Mac-side cleanup & hosting scripts:**
  - Update `hosting/` scripts & `hosting/runbook.md` (and `DEFECTS.md` / `docs/LATENCY_AND_COST.md` / `README.md`) to accurately reflect the VaultStack PC deployment (retiring laptop-awake dependency D12/D13 while keeping local `./start.sh` working cleanly and Mac loopback stopped or clearly documented).

### 14.3 Closing Gates (G12, G18–G21) and Completion

1. Re-verify **G18** on the VaultStack PC hosted store (`/home/srujan/zee-theme-a/app/runs` — synthetic-only, 0 real sha256/filenames, real run ID → 404 through the public URL, refuses without key file).
2. Run **G19** (`curl` checks from Mac through the live public URL: unauth 401, 6 wrong keys → 429, valid key → health 200, upload `01_direct_table_all14.pdf` → 200 with 14 fields, file 200, export.csv 200, real run id → 404, deep link `/runs/<id>` → SPA shell) → `evidence/v1.3/hosted/reachability.json`.
3. Run **G20** (Chrome Playwright E2E from Mac through the live public URL, 1 screenshot per step with key hidden) → `evidence/v1.3/e2e_hosted/e2e_report.json`.
4. Run **G21** (kill `zee-theme-a.service` worker/server pid on `vaultstackai` → systemd recovers `/api/health` 200 via loopback and public URL within 30 s; one stop/start cycle of `zee-theme-a.service`; Theme B URL unchanged and healthy in every before/after record; every runbook command executed; leave service running on the final recorded public URL).
5. Verify **key absence** across repo, logs, evidence, and screenshots (`tools/key_absence_check.py`).
6. Re-run `ruff check product tests tools e2e`, `tools/gate_checks.py` (all 21/21 gates PASS), rebuild `release/` cleanly, commit cleanly on branch `ta-v1.3`, create git tag **`ta-v1.3`** (**G12** PASS, `git status --porcelain` empty, `git fsck` clean, 0 remotes, 0 real-contract leaks), regenerate `L0_COMPLETION_TA-V1.3.json`, append final line to `evidence/v1.3/PROGRESS.md`, and report once to L1-A.
