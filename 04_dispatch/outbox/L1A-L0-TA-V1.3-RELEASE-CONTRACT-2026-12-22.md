# ZEE THEME A — L0 VERSION CONTRACT `TA-V1.2-RELEASE` (continuation, supersedes TA-V1.2 dispatch of 00:35 IST)

**From:** THEME-A-L1 (control plane, `/Users/srujansai/Desktop/VS R&D CP`)
**To:** L0-A (workspace `wks_b6bb33db51071719`, cwd `/Users/srujansai/Desktop/ZEE`)
**Written:** 2026-12-22 01:05 IST · **Priority:** P0 · **Release version tag stays `TA-V1.2`** (the running server, `/api/health`, `tools/l0_clean_setup.sh` and `tools/gate_checks.py` all assert that exact tag — do **not** bump it)
**Supersedes:** `L1A-L0-TA-V1.2-RELEASE-CONTRACT-2026-12-22.md` (00:35 IST, whose L0 died on a dead route before integration finished), and every earlier Theme A L0 contract (L2-THEME-A-2026-12-21-FINAL / 003 / 002, NILESH_CONTROL).
**Protocol basis:** `00_governance/CURRENT_PROTOCOLS_2026-12-21/` files 00, 01, 02, 03 (Theme A version contract = **binding acceptance gates**), 07.

---

## 0. SITUATION — read this first, it changes how you work

A previous L0-A was dispatched at 00:35 IST on 22 Dec with essentially this contract. It spawned four workers (W-A backend, W-B frontend, W-C release+evidence, W-D browser E2E) on provider `opencode/zai-coding-plan/glm-5.4`. **That route hit its 5-hour limit and the L0 died mid-integration.** Its workers finished and their artifacts are on disk.

**You are NOT starting from zero. You are finishing an interrupted integration.** Most of the backend, the test suite, the tools and half the evidence already exist and are correct. Re-verify, do not redo, do not rewrite what already passes.

Your route is `minimax-code` / `m:minimax:MiniMax-M3:v:` (fallbacks in §9). Your workers must use a **live** route — the dead ones are listed in §9.

### 0.1 Verified state on disk at 01:00 IST 22 Dec (I verified each of these myself; re-verify, do not trust me)

| Item | Path | Verified state |
|---|---|---|
| Engine | `outputs/l2_1423/theme_a_product/product/contract_extractor/*.py` | `ENGINE_VERSION 1.1.0`, `SCHEMA_VERSION zee.theme_a.field_schema.v1`, 14 fields, 5 states, deterministic run ids |
| Backend | `product/server/{app,__main__,security,runs,errors}.py` | **Boots.** `PYTHONPATH=product python3 -m server --host 127.0.0.1 --port 8791` → `GET /api/health` 200 → `{"ok":true,"release_version":"TA-V1.2","frontend_mounted":false,...,"runs_on_disk":12}` |
| Immutable runs | `runs/TA-*` | **12 dirs**, all `SHA256SUMS` verify, all `validation.ok`, all `source_cross_check.ok`. **Never write here.** |
| Tests | `tests/` | 7 files / 431 lines. Defined: `test_health`, `test_extract_text_layer`, `test_extract_scanned`, `test_failure_cases`, `test_geometry`, `test_review` (+5 sub-tests). **Missing: `test_regression`, `test_security`, `test_spa`, `test_ocr_failure`** |
| Tools | `tools/` | `run_corpus.py`, `failure_cases.py`, `l0_verify.py`, `dump_page.py`, `baseline_hashes.py`, `gate_checks.py`, `l0_clean_setup.sh`, `locator_accuracy.py`. **Missing: `build_release.py`** |
| Evidence | `evidence/` | Present: `baseline_sha256_before.json`, `corpus_real.json`, `corpus_synthetic.json`, `locator_accuracy.json` (231 KB), `failure_cases.json`, `regression_expected.json`, `gate_checks.json`, `worker_logs/`, `runs/`. **Missing: `pytest.log`, `vitest.log`, `build.log`, `typecheck.log`, `clean_setup.log`, `l0_clean_setup.log`, `review_worksheet.csv`, `baseline_sha256_after.json`, `e2e_browser/`, `l0_verification/`** |
| Frontend | `frontend/` | Stub + `node_modules` symlink → installed tree. `src/` has **only** `types/engine.ts`, `api/engineClient.ts`, `api/engineClientTypes.ts`, `adapters/engineResult.ts`. **NO components, NO `App.tsx`, NO `main.tsx`, NO `dist/`** |
| E2E harness | `e2e/ta_e2e/` | `config.py`, `servers.py`, `report.py` exist. **Missing `browser.py`, `steps.py`, runner** |
| Docs | `docs/` | `SCHEMA_AND_STATE_CONTRACT.md` (read §3.2 before touching the UI), `INTERFACE_TA-V1.2.md` |
| **Release tree** | `release/` | **DOES NOT EXIST. This is the single biggest gap.** |
| Source UI | `contract_ocr/frontend/src/` | React 19.3.1, TS 7, Vite 6.4.6, pdfjs-dist 6.5.438, vitest 5. Full components present (`PdfViewer.tsx`, `AttributeTable.tsx`, `StatusBadge.tsx`, `UploadPanel.tsx`, `ErrorNotice.tsx`, `ProvenanceBar.tsx`, `SearchEvidencePanel.tsx`, `pdf/coordinates.ts`, `pdf/pdfSource.ts`, `pdf/pdfjsSource.ts`, `styles.css`, `test/{setup.ts,minimalPdf.ts,fakePdfSource.ts,pdfjs-legacy.d.ts}`). **Copy from it; never edit it.** |
| Real contracts | `contract_ocr/samples/*.pdf` | 14 files / 12 unique (text-layer, mixed, scanned). `List of attributes.docx` sha `9faefc2e…` = the authoritative 14-field list |

### 0.2 The objective acceptance harness already exists — use it as your definition of done

`/usr/local/bin/python3 tools/gate_checks.py` from the lane root re-verifies everything and rewrites `evidence/gate_checks.json`. **Your version is done when it prints `all_pass=True`** (exit 0). It is currently `all_pass=False`.

Current status (my run at 00:58 IST): gates **2 and 3 PASS**; gate **8 sub-case 8h PASS**; gates 1, 4, 5, 6, 7, 8 (rest), 9, 10, 11 = **NOT_TESTED** (missing artifacts, not failing assertions).

Checks already passing (do not break them): `schema`, `docx`, `no_hallucination`, `provenance`, `locator_accuracy`, `corpus_real`, `corpus_synthetic`, `geometry_parimala`, `partial_extraction`, `failure_cases`.

Checks still failing: `regression`, `claims`, `pytest`, `vitest`, `build`, `e2e`, `clean_setup_worker`, `clean_setup_l0`, `worksheet`, `l0_row_verification`, `l0_timeout`.

**Read `tools/gate_checks.py` before you start.** It states the exact file, column, token and assertion format every check requires. It is the contract's teeth — satisfy it honestly; do not weaken it, and do not edit it to go green.

---

## 1. STAKEHOLDER EVIDENCE (verified words; single-stream ASR, speaker inferred)

- **Vinay, call 21 Dec 16:29** (audio sha `ddac5b02…`, 375.6 s, transcript `02_memory/sources/recordings/2026-12-21/vinay_20261221_1629_transcript.txt`, 160 segments):
  - seg 140–143: *"the video extraction part is the first one priority from my side and the OCR is second."*
  - seg 34–49 (Srujan): *"for the ocr thing only i'm getting problem … the server problem i'm unable to connect"*
  - seg 200–207 (Vinay): *"can you show me anything that is like full completed" / "I haven't completed anything"*
  - seg 296–301 (Vinay): *"try to close one thing, please."*
  - seg 259–262 (Vinay): *"if you ask these agents to build it, they will put up a very rubbish code."*
  - seg 157–166 (Vinay): *"build production level code, how to structure the code."*
- **Vinay, call 20 Dec 20:04** (audio sha `4f6e8835…`): *"get into a proper table or a proper structure … with the yes no button where and the reference also so that one can easily verify"*.
- **Nilesh, WhatsApp 14 Dec 13:04–13:05** (raw export `02_memory/sources/whatsapp/2026-12-17/WhatsApp Chat with Nilesh.txt` L24–L26): *"once contract is uploaded we should see the attributes and its values extracted"* / *"from where it is extracted like it should point to the exact location of pdf on right side of screen"*.
- **Field list:** `List of attributes.docx` sha `9faefc2e…` — 14 attributes reproduced verbatim in `product/contract_extractor/schema.py`. **Never invent a field.**

**L1 reading of that evidence (binding for your priorities):**

1. **The server defect was stakeholder-visible.** "Unable to connect" was exactly the missing launch path. The backend now boots, but there is still **no one-command release and no built UI** — so the stakeholder-visible symptom is *not yet closed*. `release/start.sh` + a served SPA is the closure.
2. **The completion bar is one thing fully closed, not three things half-done.** Theme A closes when every gate in §4 passes with command evidence.
3. **Code quality is a named stakeholder requirement.** The UI/backend you ship is judged on structure and quality, not only on function. Typed, modular, no dead code, no debug prints, README that matches behaviour.
4. **Priority:** OCR is second behind video, so do not slow Theme B — but Theme A still must complete tonight, and you are the only lane working it.

---

## 2. OUTCOME — the whole version, you own all of it

A reviewer runs **one command**, opens **one URL**, uploads a real contract PDF, sees a **14-row structured table** (attribute · Yes/No/Needs-verification indicator · typed value · 5-state badge · source reference), clicks a row and the **right-side PDF viewer jumps to the cited page and highlights the exact cited words**, can mark each row verified yes/no, and downloads **JSON + CSV with full provenance**. All of it verified on real contracts with reproducible evidence. **A working product, not documents.**

---

## 3. THE REMAINING WORK (this is the whole job — it is nearly finished)

### 3.1 Frontend — build the SPA (`frontend/`) — **BIGGEST GAP**

`frontend/src/` currently holds 4 files and no components. Finish it:

- **Copy** (do not import across dirs, do not edit the source project) from `contract_ocr/frontend/src/`: `components/PdfViewer.tsx`, `components/ErrorNotice.tsx`, `components/UploadPanel.tsx`, `components/StatusBadge.tsx`, `components/ProvenanceBar.tsx`, `components/SearchEvidencePanel.tsx`, `pdf/coordinates.ts`, `pdf/pdfSource.ts`, `pdf/pdfjsSource.ts`, `pdfjs-legacy.d.ts` → `src/test/pdfjs-legacy.d.ts`, `styles.css` → `src/styles.css`, `test/setup.ts`, `test/minimalPdf.ts`, `test/fakePdfSource.ts`.
- **Keep** the 4 already-written files: `src/types/engine.ts`, `src/api/engineClient.ts`, `src/api/engineClientTypes.ts`, `src/adapters/engineResult.ts`. Read them first — they are the new contract with the old components.
- **Write** `src/App.tsx` and `src/main.tsx` (the source project's `App.tsx` speaks the old 3-state API — adapt, do not copy blindly).
- **Write** `src/components/AttributeTable.tsx`: columns `#` · **Attribute** (display label; `title` = stakeholder verbatim) · **Indicator** chip · **Value** · **State** badge · **Reference** (page + quote snippet + "Show in PDF") · **Review** (✓ confirmed / ✗ rejected / ⚑ flagged). Row click = select → right pane navigates. Header: Export JSON / Export CSV buttons, "Previous runs" from `/api/runs`.
- **Indicator mapping (from `docs/SCHEMA_AND_STATE_CONTRACT.md` §3.2 — read it, it is binding):** `FOUND` → **Yes**; `NOT_PRESENT` / `NOT_FOUND_IN_DOCUMENT` → **No**; `AMBIGUOUS` / `NEEDS_REVIEW` → **Needs verification**. The 5-state badge is always shown separately. Never collapse. Never show a candidate as accepted.
- **`PdfViewer` on selection:** load geometry; convert every rect in `locator.rects[]` to PDF user space **top-left anchored, unrotated**: `ux = x + cropbox[0]`, `uy = cropbox[3] − y`; go to `page`; draw **all** rects through the real pdf.js viewport transform; scroll so the union is centred. `value_locator` gets a stronger second overlay. `AMBIGUOUS`/`NEEDS_REVIEW` rows navigate to the first evidence rect with an amber overlay labelled "candidate — not accepted". Rows without a locator do **not** jump — the right pane shows the search-evidence panel (labels searched, pages searched, unreadable pages, reason, state definition). If geometry is unavailable, show page + quote only and label the locator "partial" — **never draw an approximate highlight**.
- **Layout:** header (filename, run id, sha256 short, pages, route, engine/schema version) · left = table · right = PDF viewer, always visible. Functional CSS only; no polish.
- **Processing UX:** "Extracting… N s" timer with the note *"Scanned PDFs use local OCR and can take about a minute."*
- `vite.config.ts`: build outDir `dist`; dev proxy `/api` → `http://127.0.0.1:8766`; vitest jsdom config as in the source project.
- **Build must succeed offline:** `npm run typecheck && npm run build` → `frontend/dist/index.html` exists. The stub's `node_modules` symlink already points at the installed tree. **Do not run `npm install`.**
- **Vitest** (`frontend/vitest` or `npm test`): adapter — all 5 states → correct indicator, 14-key order, rejects unknown state/extra key; client error mapping; table — 14 rows, badge/indicator/value/reference text; PdfViewer target math from `rects + cropbox_pdf` (reuse `minimalPdf.ts` real-viewport harness; **include a non-zero cropbox case**); review button posts.

### 3.2 Backend tests — add the 4 missing required tests

`tools/gate_checks.py` requires these to exist as **top-level `def test_*`** in `tests/test_*.py`: `test_health` ✓, `test_extract_text_layer` ✓, `test_extract_scanned` ✓, `test_failure_cases` ✓, `test_geometry` ✓, `test_review` ✓, **`test_regression` ✗**, **`test_security` ✗**, **`test_spa` ✗**, **`test_ocr_failure` ✗**.

- `test_regression` — re-run all 12 immutable inputs into a tmp dir → `result_sha256` identical to `runs/TA-*/audit.json`; the 12 dirs' own hashes unchanged before/after. Point `runs_dir` at tmp — **never write into `runs/TA-*`**.
- `test_security` — synthetic 07 (prompt injection) / 08 (XSS metadata) process without executing anything; `/api/*` responses are `application/json`; `/file` sends `nosniff`.
- `test_spa` — `GET /` returns `frontend/dist/index.html`.
- `test_ocr_failure` — the engine yields no text → a defined non-FOUND state, never a fabricated value.
- Keep existing coverage: wrong extension 415; `.pdf` name but non-PDF bytes 415; empty 400; synthetic 06 → 422 `ENCRYPTED_PDF`; synthetic 09 → 422 `INVALID_PDF`; `TOO_MANY_PAGES`; 413; bad run id 400 `BAD_RUN_ID`; unknown run 404 `RUN_NOT_FOUND`; **duplicate upload → same `run_id`, same `result_sha256`**; path traversal rejected.
- `evidence/pytest.log` must contain the pytest summary line (`=== N passed in Xs ===`) and **no** failed/skipped/error counts — `tools/gate_checks.py` parses it.

### 3.3 Browser E2E — finish the harness

`e2e/ta_e2e/` has `config.py`, `servers.py`, `report.py`. **Write `browser.py` and `steps.py` + a runner.** Playwright python with `chromium.launch(channel="chrome")` — **Google Chrome 159 is installed; no browser download.**

Steps (the gate matches on these substrings — use them in the step names):
`upload parimala` · `click territory row` · `page-next navigation` · `upload dubbuzz scanned` · `upload lionsgate mixed` · `click excluded rights not found` · `post review decision` · `download json export` · `synthetic 08 xss metadata` · `synthetic 09 malformed` · `duplicate upload idempotent`

Each step must assert and record: upload → 14 rows; click **Territory** → right pane shows page 1 and an overlay with **non-zero area inside the canvas**; click **Excluded Rights** (`NOT_FOUND_IN_DOCUMENT`) → no navigation + evidence panel shows the reason; review decision posts; JSON download → 200; Dubuzz (scanned) and Lionsgate (mixed) work; synthetic 08 and 09 show the error and **no script executes**.

**Output:** `evidence/e2e_browser/e2e_report.json` — shape defined by `e2e/ta_e2e/report.py` (`steps[]` each with `name`, `status`, `seconds`, `assertions[]`, `page_number`, `overlay`, `screenshot`, console/page/dialog/http error lists; plus top-level `totals`, `mode`, `console_errors`, `page_errors`, `dialogs`) — and one `.png` screenshot per step in `evidence/e2e_browser/`. **Every step must be `PASS`**; `tools/gate_checks.py` fails the whole e2e check if any step is not.

### 3.4 L0's own independent browser verification (`evidence/l0_verification/l0_verification.json`)

Two gates depend on this file and it has **two** distinct shapes:
- `rows[]` — for every row that carries a locator, opening the row lands on the page the engine cited: each row `{"pass": true, "navigated": true, ...}`. Also top-level `console_errors` (must be empty) and `screenshots`.
- `timeout_case` — `{"client_aborted": true, "server_healthy_after_abort": true, "run_completed_server_side": true, "result_sha256_matches_baseline": true}`.

`tools/l0_verify.py` exists — read and use it; extend it if needed.

### 3.5 Release tree — `outputs/l2_1423/theme_a_product/release/` — **write `tools/build_release.py`** (idempotent)

Contents: `app/` (copy of `product/` without `__pycache__`) · `app/frontend/dist/` (the built SPA) · `tools/locator_accuracy.py` · `requirements.txt` (pinned: PyMuPDF 1.27.2.3, FastAPI 0.136.0, uvicorn 0.44.0, python-multipart 0.0.32, pytest 9.0.3, httpx 0.28.1, playwright 1.58.0, rapidocr 3.10.1, onnxruntime 1.26.0) · `start.sh` · `stop.sh` · `run_tests.sh` · `README.md` · `DEFECTS.md` · `demo/` (the 12 real-contract `result.json` + `export.csv`, both corpus reports, `locator_accuracy.json`, `review_worksheet.csv`) · `RELEASE_MANIFEST.json` (sha256 + bytes of every file, `release_version`, `built_utc`, engine/schema versions, source-tree hashes).

- **`start.sh`**: `set -euo pipefail`; `cd "$(dirname "$0")"`; `PYTHON=${PYTHON:-/usr/local/bin/python3}`; `PORT=${PORT:-8766}` (fall forward to the next free port and say so); verify imports (`fitz, fastapi, uvicorn, multipart`); require `app/frontend/dist/index.html`; start `PYTHONPATH=app $PYTHON -m server --host ${HOST:-127.0.0.1} --port $PORT` detached (`nohup`, `.server.pid`, `.server.log`); poll `/api/health` ≤ 30 s; print **`READY http://<host>:<port>  (pid N)`**; on failure print the log tail and exit 1. **Never opens a browser.** Must support `RUNS_DIR=` override (used by the fresh-store proof) and `HOST=0.0.0.0` for LAN (documented as an **owner decision**, never performed by you).
- **`stop.sh`**: graceful kill from the pid file, wait until the port is closed.
- **`run_tests.sh`**: pytest + locator accuracy (+ E2E when `E2E=1`), tee to `evidence/run_<utc>.log`.
- **`README.md`**: what it is · clean-setup launch (3 lines) · demo steps · API table · state definitions · coordinate rule · **what is NOT claimed** · limitations. It **must** contain the exact sentence `correctness vs human gold: NOT MEASURED` and **must not** contain any accuracy/percentage claim matching `(\b\d{2,3}(?:\.\d+)?\s*%\s*(?:accurac|correct|precis|recall|f1)|\b(?:accurac|correct|precis|recall)\w*\D{0,30}\d{2,3}(?:\.\d+)?\s*%|\b100\s*%|\btop[- ]tier\b)`.
- **`DEFECTS.md`**: severity, repro, impact, mitigation, for every known defect.

### 3.6 Clean-setup proofs (both gates)

- **`evidence/clean_setup.log`** — worker-level: copy `release/` to a fresh temp dir, run `./start.sh`, `curl` health, upload one real contract with `curl -F file=@…`, assert 200 + 14 fields, `./stop.sh`. **The log must contain a `READY http` line, the string `TA-0E53DC8506A8ADD5`, and either `"field_count": 14` or `14 fields`.**
- **`evidence/l0_clean_setup.log`** — **run `bash tools/l0_clean_setup.sh`** (already written; it does pass A on the seeded store and pass B on an empty store, and asserts `release_version == "TA-V1.2"` and `frontend_mounted is true`). It writes the log itself. Run it **after** `release/` is built and the SPA is in place.

### 3.7 Evidence pack — `outputs/l2_1423/theme_a_product/evidence/`

`pytest.log` · `vitest.log` · `typecheck.log` · `build.log` (must contain `built in` and no `error`) · `locator_accuracy.json` ✓ · `corpus_real.json` ✓ · `corpus_synthetic.json` ✓ · `e2e_browser/` · `clean_setup.log` · `l0_clean_setup.log` · `failure_cases.json` ✓ · `regression_expected.json` ✓ · `review_worksheet.csv` · `baseline_sha256_after.json` · `gate_checks.json` (regenerated last).

- **`review_worksheet.csv`** — exactly **168 body rows** (12 real contracts × 14 fields), header must contain: `run_id,field_key,state,value,quote,page,correct_value,reviewer_verdict`. The sheet a human uses to build a gold set later.
- **`baseline_sha256_after.json`** — must carry `comparison.engine_unchanged: true`, `comparison.runs_unchanged: true`, `comparison.rewritten_same_bytes` falsy, and `all_runs_sha256sums_ok: true`. It proves the 12 immutable runs and the engine are untouched by your work.

### 3.8 Completion report — `outputs/l2_1423/theme_a_product/L0_COMPLETION_TA-V1.2.json`

`tools/gate_checks.py` scans this exact path for the claims check. It must contain the exact sentence **`correctness vs human gold: NOT MEASURED`** and no banned accuracy pattern. Include: version/baseline · product behavior completed · artifact paths + hashes · environment/dependencies · exact install/run/test commands · test list with pass/fail output · data & evaluation-set description · frontend/backend/API integration evidence · demo script + sample inputs/outputs · known defects/gaps/mitigations · **acceptance checklist: PASS / FAIL / NOT TESTED with evidence for all 11 gates** · recommended next version.

---

## 4. ACCEPTANCE GATES (the 03_ contract, verbatim — each maps to a command + output)

1. Upload-to-results works on supported real PDFs.
2. Attribute schema is explicit and versioned.
3. Values are not hallucinated when absent or unreadable; status distinguishes missing, uncertain and unreadable.
4. Every displayed field has a provenance record or explicit "source not located" state.
5. Clicking evidence opens the correct PDF page.
6. Highlight/region matches the cited source where coordinate evidence exists.
7. Right-side source viewer works on realistic multi-page documents.
8. Failure cases: malformed PDF, scanned-only PDF, OCR failure, unsupported field, duplicate upload, timeout, large file, partial extraction.
9. Regression set and expected outputs are versioned.
10. Quality claims use a human-reviewed gold set and clearly defined metrics; no unsupported "90%/top-tier" assertion.
11. Demo can be run from clean setup by a reviewer without developer-only hidden steps.

Plus the dispatch criteria: functional minimal UI · right-side page + highlight on select · every value carries quote/page/locator/state · field list from `List of attributes.docx` · JSON (full provenance + run metadata) and CSV export · verified end-to-end on representative real contracts with logs, extraction correctness, evidence-match and locator accuracy reported · one-command start + README + defect list + demo steps.

**Gate 10 rule:** there is **no human-reviewed gold set**. You must **not** claim accuracy. Report only machine-verifiable provenance metrics (quote-in-rect rate, validation pass rate, source cross-check rate, state distribution) and state plainly: *"correctness vs human gold: NOT MEASURED — review worksheet provided"*.

---

## 5. HARD RULES (binding — 00_READ_FIRST §4 + the L2 dispatch)

1. **No network downloads, no external model calls.** No `npm install`, no `pip install`, no Playwright browser download, no ngrok/tunnel. Bind `127.0.0.1` by default.
2. **Immutable:** never write into `runs/TA-*`; never edit `product/contract_extractor/*` extraction logic; never edit `contract_ocr/frontend/`, `contract_ocr/backend/`, `contract_ocr/ui_backend/`, `contract_ocr/frozen_evidence/`, `handoff_nilesh_*`, anything `theme_b_*`, `video_finder/`, `~/Desktop/Med Dataset`, or the control plane (read-only for you). The 12 `SHA256SUMS` must verify before and after. **Any engine change bumps `ENGINE_VERSION`, records the diff, re-runs the corpus and is listed in DEFECTS.md.**
3. **No external sends** to Vinay, Nilesh, Harshal or anyone. No git push. No `rm -rf` outside directories you created.
4. **Never fabricate** 100%, accuracy, benchmark, deployment, access or approval. A failing check = **repair and rerun**; never delete or skip a test to go green. Unresolved defects go to `DEFECTS.md` (severity, repro, impact, mitigation).
5. **Code quality is a stakeholder requirement** (Vinay 21 Dec: *"they will put up a very rubbish code … build production level code, structure it"*): typed, modular, no dead code, no debug prints, consistent naming, README matches behaviour. `/usr/local/bin/python3 -m ruff check` clean on changed Python; `npm run typecheck` clean; vitest green.
6. **Provider failure = reroute immediately, never stop.** See §9.
7. **Communication:** workers → you continuously; you → L1 **once**, when the full version is integrated with acceptance evidence. Escalate immediately only for a hard blocker you cannot clear in 20 minutes. No status spam, no premature "done".
8. **Project separation:** do not touch Theme B, Second Brain, Medical, mediaCell, RAG-RL, Vault Vision.
9. **Do not sit idle.** If a worker is slow or a route dies, take the work back or reroute — the deadline is tonight.

---

## 6. RUNTIME FACTS

`/usr/local/bin/python3` 3.14.3 · PyMuPDF 1.27.2.3 · FastAPI 0.136.0 · uvicorn 0.44.0 · python-multipart 0.0.32 · httpx 0.28.1 · pytest 9.0.3 · playwright 1.58.0 · rapidocr 3.10.1 · onnxruntime 1.26.0 · tesseract `/opt/homebrew/bin/tesseract` · node v26.14.0 / npm 11.21.3 · Google Chrome 159 (`/Applications/Google Chrome.app`, Playwright `channel="chrome"`). ZEE is **not** a git repo → baselines are file hashes. Port 8766 is free.

---

## 7. SUGGESTED DECOMPOSITION (your call; disjoint file ownership; you integrate)

- **W-A backend + tests** — owns `product/server/**`, `tests/**`: the 4 missing test modules, review/geometry/export hardening, `pytest.log`.
- **W-B frontend** — owns `frontend/**`: copy components, write `App.tsx`/`main.tsx`/`AttributeTable.tsx`, adapt `PdfViewer` to the new 5-state contract, vitest, typecheck, build → `dist/`.
- **W-C release + evidence** — owns `tools/build_release.py`, `release/**`, `review_worksheet.csv`, `baseline_sha256_after.json`, `clean_setup.log`, README/DEFECTS.
- **W-D browser E2E + L0 verification** — owns `e2e/**`, `evidence/e2e_browser/**`, `evidence/l0_verification/**`.

The A↔B interface is §3.1 + `docs/INTERFACE_TA-V1.2.md` — read it before parallel work starts. Integrate early (the SPA must be served by the server), then iterate. **You own integration and the final gate run** — a worker's "done" is not your "done".

---

## 8. COMPLETION REPORT (one file, to L1)

`outputs/l2_1423/theme_a_product/L0_COMPLETION_TA-V1.2.json` (schema in §3.8) + the gate summary from `/usr/local/bin/python3 tools/gate_checks.py` showing `all_pass=True`. Per the L0 protocol: version/contract ID + baseline · user journey completed · artifact paths/commits/hashes · environment/dependencies · install/run/test commands · test list + pass/fail output · data & evaluation-set description · frontend/backend/API integration evidence · deployment/host status if applicable · demo script + sample inputs/outputs · known defects/gaps/mitigations · acceptance checklist PASS/FAIL/NOT TESTED with evidence · recommended next version. **Do not hide gaps.**

---

## 9. ROUTES (hard constraint from L2)

- **Your route:** `minimax-code` / `m:minimax:MiniMax-M3:v:` (with `auto_accept` on so you do not stall on permission prompts). Spawn workers on the **same** route, or on `opencode/nvidia/z-ai/glm-5.3-flash`, `opencode/nvidia/minimaxai/minimax-m3.1-flash`, `nvidia-nim/nvidia/z-ai/glm-5.3-flash`, or `grok/grok-4.7`.
- **DEAD — do not use:** `opencode/zai-coding-plan/glm-5.4` (5 h limit, resets 07:44 IST 22 Dec — this is what killed the previous L0), `copilot` (monthly quota exceeded), `antigravity` (quota to ~23:45 IST 22 Dec), `codex` (capped 11 Jan), `glm-acp-agent` (no key), `nvidia-nim/nvidia/nemotron-3-ultra-550b` (404).
- **Provider failure = reroute immediately, never stop.** Reuse the dead route only if it has come back.

---

## 10. WHAT I WILL DO WITH YOUR REPORT

I re-verify the artifacts myself — I will re-run `tools/gate_checks.py`, re-run the clean-setup proof, and spot-check the E2E report against the screenshots. A claim I cannot reproduce is not accepted. If it fails, I issue a revised complete contract with the reason; I remain accountable for the outcome either way.
