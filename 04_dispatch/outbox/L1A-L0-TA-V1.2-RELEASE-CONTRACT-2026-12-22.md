# ZEE THEME A — L0 VERSION CONTRACT `TA-V1.2-RELEASE`

**From:** THEME-A-L1 (control plane, `/Users/srujansai/Desktop/VS R&D CP`)
**To:** L0-A (workspace `wks_b6bb33db51071719`, cwd `/Users/srujansai/Desktop/ZEE`)
**Written:** 2026-12-22 00:35 IST · **Priority:** P0 · **Target:** core demo path verified by 02:00 IST, full contract by 04:00 IST 22 Dec
**Supersedes:** every earlier Theme A L0 contract (L2-THEME-A-2026-12-21-FINAL / 003 / 002, NILESH_CONTROL).
**Protocol basis:** `00_governance/CURRENT_PROTOCOLS_2026-12-21/` files 00, 01, 02, 03 (Theme A version contract = binding acceptance gates), 07.

---

## 0. Why this exists (stakeholder evidence — verified words, single-stream ASR, speaker inferred)

- **Nilesh, WhatsApp 14 Dec 13:04–13:05** (raw export verified): *"dont focus on ui part because we will do it later"* / *"once contract is uploaded we should see the attributes and its values extracted"* / *"from where it is extracted like it should point to the exact location of pdf on right side of screen"*.
- **Vinay, call 20 Dec 20:04** (transcript sha `f4ee1f39…`, seg 103–107): *"get into a proper table or a proper structure … with the yes no button where and the reference also so that one can easily verify like these are the terms and condition on which the contract was signed"*; OpenContracts-style tool: *"see how it's working and … some of its ideas we can take"*.
- **Vinay, call 21 Dec 16:29** (audio sha `ddac5b02…`, 375.6 s, transcript on disk): Srujan reports *"for the ocr thing only i'm getting problem … the server problem i'm unable to connect"* (seg 34–49 s). Vinay: *"how to build production level code, how to structure the code"* (157–166 s), *"ask these agents to build it, they will put up a very rubbish code"* (259–262 s), *"can you show me anything that is like full completed"* (200–207 s), *"try to close one thing, please"* (296–301 s), *"can you host it on server and set it up for me so that I can see it"* (350–358 s, repo referent unclear — hosting is an owner decision, not yours), OCR is *"second"* priority after video (331–341 s) while the owner orders both completed tonight.
- **Field list:** `List of attributes.docx` (sha `9faefc2e…`, `contract_ocr/samples/`) — 14 attributes, reproduced verbatim in `product/contract_extractor/schema.py`. Never invent a field.

**L1 finding (re-verified 00:16 IST):** the documented launch command `python -m server` **fails** (`No module named server.__main__`). The backend has never been started end-to-end. That is the "server problem". The engine itself is sound: L1 re-ran `contract_extractor.cli summary` on *Executed Contract_Parimala & Co_Karuppu.pdf* in 0.6 s → `TA-0E53DC8506A8ADD5`, validation ok, deterministic id identical to the immutable run.

## 1. Outcome (the whole version — you own all of it)

A reviewer runs **one command**, opens **one URL**, uploads a real contract PDF, sees a **14-row structured table** (attribute · Yes/No/Needs-verification indicator · typed value · 5-state badge · source reference), clicks a row and the **right-side PDF viewer jumps to the cited page and highlights the exact cited words**, can mark each row verified yes/no, and downloads **JSON + CSV with full provenance**. All of it verified on real contracts with reproducible evidence. No documents in place of a working product.

## 2. Verified baseline (trust but re-verify; do not rewrite)

| What | Path | State at 00:16 IST 22 Dec |
|---|---|---|
| Engine | `outputs/l2_1423/theme_a_product/product/contract_extractor/*.py` | `ENGINE_VERSION 1.1.0`, `SCHEMA_VERSION zee.theme_a.field_schema.v1`, 14 fields, 5 states, deterministic run ids |
| Server | `outputs/l2_1423/theme_a_product/product/server/app.py` | FastAPI; endpoints `/api/health`, `POST /api/extract`, `/api/runs`, `/api/runs/{id}`, `/file`, `/export.json`, `/export.csv`, `/audit`; serves `frontend/dist` at `/`. **No runnable entrypoint** (`server/__main__.py` missing) |
| Immutable runs | `outputs/l2_1423/theme_a_product/runs/TA-*` | **12 dirs** = regression baseline (each has `result.json`, `audit.json` with `result_sha256`, `SHA256SUMS`). 9 text_layer/mixed + 3 OCR; all `validation.ok`, all `source_cross_check.ok` |
| Frontend stub | `outputs/l2_1423/theme_a_product/frontend/` | `index.html`, `package.json`, `tsconfig.json`, `vite.config.ts`, `node_modules` symlink. **No `src/`, no `dist/`** |
| Proven UI components | `contract_ocr/frontend/src/` (React 19.3.1, TS 7, Vite 6.4.6, pdfjs-dist 6.5.438, vitest 5; 119 tests passed 16 Dec) | Speaks the OLD W10 API and a 3-state vocabulary. **Copy from it; do not edit it.** |
| node_modules | `contract_ocr/frontend/node_modules` (111 pkgs) | present — **zero downloads** |
| Synthetic corpus | `outputs/l2_1423/theme_a_product/synthetic_corpus/` + `manifest.json` | 01 direct table, 02 annexure/cropbox, 03 ambiguous/needs-review, 04 clean scan, 05 degraded rotated scan + blank page, 06 encrypted, 07 prompt-injection PDF, 08 XSS-metadata PDF, 09 malformed |
| Corpus runner | `outputs/l2_1423/theme_a_product/tools/run_corpus.py` | works (`PYTHONPATH=product python3 tools/run_corpus.py --samples <dir> --out <dir> --report <json>`) |
| Design doc | `outputs/l2_1423/theme_a_product/docs/SCHEMA_AND_STATE_CONTRACT.md` | §3.2 Yes/No/Needs-verification mapping and cropbox coordinate rule — **follow it** |
| Tests | `outputs/l2_1423/theme_a_product/tests/` | **empty** |
| Real contracts | `contract_ocr/samples/*.pdf` (14 files, 12 unique) | text_layer, mixed and scanned (OCR 38–83 s on 20–32 pages) |

Runtime: `/usr/local/bin/python3` 3.14.3 · PyMuPDF 1.27.2.3 · FastAPI 0.136.0 · uvicorn 0.44.0 · python-multipart 0.0.32 · httpx 0.28.1 · pytest 9.0.3 · playwright 1.58.0 · rapidocr 3.10.1 · onnxruntime 1.26.0 · tesseract at `/opt/homebrew/bin/tesseract` · node v26.14.0 / npm 11.21.3 · Google Chrome 159 at `/Applications/Google Chrome.app` (Playwright: `chromium.launch(channel="chrome")` — no browser download). ZEE is **not** a git repo → baselines are file hashes. Port 8766 is free.

## 3. Architecture (decided by L1 — do not re-litigate)

Single process, single port. FastAPI serves the API **and** the built React SPA (`frontend/dist`) at `/`. The engine is unchanged (no extraction-logic edits — any engine change alters every result hash and invalidates the 12-run baseline; if you truly must fix an engine defect, bump `ENGINE_VERSION`, record the diff, re-run the corpus and list it in DEFECTS.md).

### 3.1 Backend interface (keep existing endpoints; add exactly these)

- `GET /api/health` — add `release_version: "TA-V1.2"` and `frontend_mounted: bool`.
- `POST /api/extract` (multipart `file`) — unchanged payload (full result.json + `api{wall_seconds,result_sha256,source_cross_check_ok,pdf_url,export_json_url,export_csv_url}`). **Add content sniffing:** reject with `415 NOT_A_PDF` when the bytes do not start with `%PDF-` (not only the extension). Keep 413 `FILE_TOO_LARGE` (80 MB), 400 `EMPTY_FILE`, 422 ParseError codes (`INVALID_PDF`, `ENCRYPTED_PDF`, `EMPTY_PDF`, `TOO_MANY_PAGES`), 500 `INTERNAL_ERROR` — always `{"error":{"code","message","details"}}`.
- `GET /api/runs/{run_id}/file` — must honour HTTP **Range** requests (pdf.js range loading) and send `X-Content-Type-Options: nosniff`.
- **New** `GET /api/runs/{run_id}/geometry` → `{"run_id","coordinate_space":"pdf_points_top_left_unrotated_cropbox_anchored","pages":[{"number":1,"width":612.0,"height":792.0,"rotation":0,"cropbox_pdf":[0,0,612,792]}, …]}` read from the run's `parse/pages.json.gz` (keys already exist per page: `number,width,height,rotation,cropbox_pdf`).
- **New** `POST /api/runs/{run_id}/review` body `{"field_key":"territory","decision":"confirmed"|"rejected"|"flagged","note":"optional"}` → upserts `runs/<id>/review.json` = `{"run_id","result_sha256","reviews":{<field_key>:{"decision","note","reviewed_at_utc"}}}`. Validate `field_key` ∈ the 14 keys; bind to the run's current `result_sha256` (lineage). `GET /api/runs/{run_id}/review` returns it (200 with empty `reviews` when none).
- Exports **include review decisions when present** (JSON under a `review` key; CSV as trailing `review_decision`,`review_note` columns). Mechanism is yours, but the **on-disk `result.json`/`export.csv` written by the pipeline stay byte-identical to the baseline** (generate the merged export at request time).
- **New** `product/server/__main__.py` so `PYTHONPATH=product python3 -m server --host 127.0.0.1 --port 8766` works exactly as the docstring promises.
- Run ids stay regex-guarded (`^TA-[0-9A-F]{16}$`); never join user input into a path.

### 3.2 Frontend (build in `outputs/l2_1423/theme_a_product/frontend/`)

Copy (do not import across dirs, do not edit the source) from `contract_ocr/frontend/src/`: `components/PdfViewer.tsx`, `components/ErrorNotice.tsx`, `components/UploadPanel.tsx`, `components/StatusBadge.tsx`, `components/ProvenanceBar.tsx`, `pdf/coordinates.ts`, `pdf/pdfSource.ts`, `pdf/pdfjsSource.ts`, `pdfjs-legacy.d.ts`, `styles.css`, `test/setup.ts`, `test/minimalPdf.ts`, `test/fakePdfSource.ts`. Then **replace** the old 3-state adapter/client/table with:

- `src/types/engine.ts` — typed mirror of `zee.theme_a.extraction_result.v1` (`document`, `summary`, `validation`, `fields[]` with `state,value,raw_value,candidates[],alternates[],quote,page,locator{bbox,rects,char_start,char_end,coordinate_space,page},value_locator,confidence,method,tier,route,reason,notes,evidence[],search_evidence`).
- `src/api/engineClient.ts` — `health`, `extract(file)`, `getRun`, `getPdf` (Range-capable fetch → `Uint8Array`), `getGeometry`, `getReview`, `postReview`, `listRuns`, export URLs; maps `{error:{code,message}}` to human messages (`ENCRYPTED_PDF` → "Password-protected PDF — decrypt it and upload again", `INVALID_PDF` → "Not a readable PDF", `TOO_MANY_PAGES`, `FILE_TOO_LARGE`, …).
- `src/adapters/engineResult.ts` — validates shape (schema string, exactly the 14 keys in schema order, state ∈ 5) and maps each field to a row: `indicator` **per docs/SCHEMA_AND_STATE_CONTRACT.md §3.2**: `FOUND`→**Yes**, `NOT_PRESENT`/`NOT_FOUND_IN_DOCUMENT`→**No**, `AMBIGUOUS`/`NEEDS_REVIEW`→**Needs verification**. The 5-state badge is always shown separately; never collapse, never show a candidate as accepted. `valueDisplay` renders the typed value readably (term → dates + duration; fees → amounts; grant → status; text → raw_value; list → joined items).
- `src/components/AttributeTable.tsx` — columns: `#` · **Attribute** (display label; `title` = stakeholder verbatim) · **Indicator** chip · **Value** · **State** badge · **Reference** (page + quote snippet + "Show in PDF") · **Review** (✓ confirmed / ✗ rejected / ⚑ flagged; posts to the review endpoint; reflects saved state). Row click = select → right pane navigates. Export JSON / Export CSV buttons in the header; "Previous runs" list from `/api/runs`.
- `PdfViewer` — on selection: load geometry, convert every rect in `locator.rects[]` to PDF user space **top-left anchored, unrotated**: `ux = x + cropbox[0]`, `uy = cropbox[3] − y`; go to `page`; draw **all** rects as highlights through the real pdf.js viewport transform; scroll so the union is centred. `value_locator` gets a stronger second overlay. `AMBIGUOUS`/`NEEDS_REVIEW` rows with evidence navigate to the first evidence rect with an amber overlay labelled "candidate — not accepted". Rows without a locator (`NOT_FOUND_IN_DOCUMENT`, `NOT_PRESENT`) do **not** jump; the right pane shows a search-evidence panel (labels searched, pages searched, unreadable pages, reason, state definition). If geometry is unavailable, show page + quote only and label the locator "partial" — never draw an approximate highlight.
- Layout: header (filename, run id, sha256 short, pages, route, engine/schema version) · left = table · right = PDF viewer, always visible. Functional CSS only; no polish work.
- Processing UX: "Extracting… N s" timer with the note "Scanned PDFs use local OCR and can take about a minute."
- `vite.config.ts`: build outDir `dist`, dev proxy `/api` → `http://127.0.0.1:8766`, vitest jsdom config as in the source project.
- Build: `npm run typecheck && npm run build` **must succeed offline** into `frontend/dist/` (the stub's `node_modules` symlink already points at the installed tree). Do not run `npm install`.

## 4. Tests you must deliver (green, with the output saved)

**Backend pytest** in `tests/` (point `runs_dir` at a tmp dir — never write into `runs/TA-*`):
`test_health` · `test_extract_text_layer` (Parimala: 200, 14 fields, `run_id == TA-0E53DC8506A8ADD5`, `result_sha256` equals the immutable run's `audit.json` value) · `test_extract_scanned` (Dubuzz, OCR route, slow but **must run**) · `test_failure_cases` (wrong extension 415; `.pdf` name but non-PDF bytes 415; empty 400; synthetic 06 → 422 `ENCRYPTED_PDF`; synthetic 09 → 422 `INVALID_PDF`; `TOO_MANY_PAGES` via a monkeypatched page limit; 413 via a monkeypatched size limit; bad run id 400 `BAD_RUN_ID`; unknown run 404 `RUN_NOT_FOUND`; **duplicate upload → same `run_id`, same `result_sha256`**; path traversal id rejected) · `test_geometry` · `test_review` (post/get/upsert, invalid key 400, lineage hash) · `test_regression` (re-run all 12 immutable inputs in tmp → `result_sha256` identical; the 12 dirs' own hashes unchanged before/after) · `test_security` (synthetic 07/08 process without executing anything; `/api/*` responses are `application/json`; `/file` sends `nosniff`) · `test_spa` (`GET /` returns `frontend/dist/index.html`).

**Frontend vitest**: adapter (all 5 states → correct indicator, 14-key order, rejects unknown state/extra key), client error mapping, table (14 rows, badge/indicator/value/reference text), PdfViewer target math from `rects + cropbox_pdf` (reuse `minimalPdf.ts` real-viewport harness; include a non-zero cropbox case), review button posts.

**Browser E2E** (`e2e/`, Playwright python + `channel="chrome"`): start the server from the **release** dir on a free port → open `/` → upload Parimala → 14 rows → click **Territory** → right pane shows page 1 and an overlay with non-zero area inside the canvas → click **Excluded Rights** (`NOT_FOUND_IN_DOCUMENT`) → no navigation, evidence panel shows the reason → post a review decision → download JSON (200) → repeat for Dubuzz (scanned) and Lionsgate (mixed) → upload synthetic 08 and synthetic 09 and assert the UI shows the error / no script executes. Save `evidence/e2e_browser/*.png` and `evidence/e2e_browser/e2e_report.json` (per-step assertion, timing, overlay geometry, page number).

**Locator accuracy** (`tools/locator_accuracy.py`): for every run over the 12 real contracts + synthetic 01–05/07/08, for each field with `locator.rects`: union the rects, `page.get_text("text", clip=union)` with PyMuPDF, normalise whitespace/case, and test that the normalised `quote` is contained (or token-overlap ≥ 0.8); same for `value_locator` vs `raw_value`. Write `evidence/locator_accuracy.json` with per-field rows and totals **split by route** (`text_layer` vs `ocr`). Target ≥ 0.95 on text_layer; report the real number for OCR; every miss is listed in DEFECTS.md.

**Corpus run**: `tools/run_corpus.py` over `contract_ocr/samples` and the synthetic corpus into `evidence/runs/` (not `runs/`), reports to `evidence/corpus_real.json` and `evidence/corpus_synthetic.json`.

## 5. Release tree — `outputs/l2_1423/theme_a_product/release/`

Built by `tools/build_release.py` (idempotent), containing: `app/` (copy of `product/` without `__pycache__`), `app/frontend/dist/` (built SPA), `tools/locator_accuracy.py`, `requirements.txt` (pinned to the versions above + `python-multipart`, `pytest`, `httpx`, `playwright`), `start.sh`, `stop.sh`, `run_tests.sh`, `README.md`, `DEFECTS.md`, `demo/` (the 12 real-contract `result.json` + `export.csv` copies, both corpus reports, `locator_accuracy.json`, the review worksheet below), `RELEASE_MANIFEST.json` (sha256 + bytes of every file, `release_version`, `built_utc`, engine/schema versions, source-tree hashes).

- `start.sh`: `set -euo pipefail`; `cd "$(dirname "$0")"`; `PYTHON=${PYTHON:-/usr/local/bin/python3}`; `PORT=${PORT:-8766}` (fall forward to the next free port and say so); verify imports (`fitz, fastapi, uvicorn, multipart`); require `app/frontend/dist/index.html`; start `PYTHONPATH=app $PYTHON -m server --host ${HOST:-127.0.0.1} --port $PORT` detached (`nohup`, `.server.pid`, `.server.log`); poll `/api/health` ≤ 30 s; print `READY http://<host>:<port>  (pid N)`; on failure print the log tail and exit 1. Never opens a browser.
- `stop.sh`: graceful kill from the pid file, wait until the port is closed.
- `run_tests.sh`: pytest + locator accuracy (+ E2E when `E2E=1`), tee to `evidence/run_<utc>.log`.
- `README.md`: what it is · clean-setup launch (3 lines) · demo steps · API table · state definitions · coordinate rule · what is **not** claimed · limitations · `HOST=0.0.0.0` for LAN hosting is documented as an **owner decision**, not performed.
- **Clean-setup proof**: copy `release/` to a fresh temp dir, run `./start.sh` from there, `curl` health, upload one real contract via `curl -F file=@…`, assert 200 + 14 fields, `./stop.sh`; save the full transcript to `evidence/clean_setup.log`.

## 6. Evidence — `outputs/l2_1423/theme_a_product/evidence/`

`baseline_sha256_before.json` (hashes of `product/**` and all 12 `runs/TA-*` — write this **first**) · `baseline_sha256_after.json` (prove the 12 runs unchanged) · `pytest.log` · `vitest.log` · `typecheck.log` · `build.log` · `locator_accuracy.json` · `corpus_real.json` · `corpus_synthetic.json` · `e2e_browser/` · `clean_setup.log` · `failure_cases.json` · `regression_expected.json` (run_id → result_sha256 for the 12, the versioned expected outputs) · `review_worksheet.csv` (contract × 14 fields: value, quote, page, state — the sheet a human uses to build a gold set later).

## 7. Acceptance gates (the 03_ contract, verbatim — each maps to a command + output in your completion report)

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

**Gate 10 rule:** there is **no human-reviewed gold set**. You must **not** claim accuracy. Report only machine-verifiable provenance metrics (quote-in-rect rate, validation pass rate, source cross-check rate, state distribution) and state plainly: "correctness vs human gold: NOT MEASURED — review worksheet provided".

## 8. Hard rules (binding — from 00_READ_FIRST §4 and the L2 dispatch)

1. **No network downloads, no external model calls.** No `npm install`, no `pip install`, no Playwright browser download, no ngrok/tunnel, bind `127.0.0.1` by default.
2. **Immutable:** never write into `runs/TA-*`; never edit `product/contract_extractor/*` extraction logic; never edit `contract_ocr/frontend/`, `contract_ocr/backend/`, `contract_ocr/ui_backend/`, `contract_ocr/frozen_evidence/`, `handoff_nilesh_*`, anything `theme_b_*`, `video_finder/`, `~/Desktop/Med Dataset`, or the control plane (read-only for you). The 12 `SHA256SUMS` must verify before and after.
3. **No external sends** to Vinay, Nilesh, Harshal or anyone. No git push. No `rm -rf` outside directories you created.
4. **Never fabricate** 100%, accuracy, benchmark, deployment, access or approval. A failing check = repair + rerun; never delete or skip a test to go green. Unresolved defects go to `DEFECTS.md` (severity, repro, impact, mitigation).
5. **Code quality is a stakeholder requirement** (Vinay 21 Dec: "agents … put up a very rubbish code … build production level code, structure it"): typed, modular, no dead code, no debug prints, consistent naming, README matches behaviour. `/usr/local/bin/python3 -m ruff check` clean on changed Python; `npm run typecheck` clean; vitest green.
6. **Provider failure = reroute immediately, never stop.** Primary `opencode/zai-coding-plan/glm-5.4`; fallbacks `opencode/nvidia/z-ai/glm-5.3-flash`, `opencode/nvidia/minimaxai/minimax-m3.1-flash`. Do **not** use `antigravity` (quota-dead until ~23:45 IST 22 Dec) or `codex` (capped until 11 Jan).
7. **Communication:** workers → you continuously; you → L1 **once**, when the full version is integrated with acceptance evidence. Escalate immediately only for a hard blocker you cannot clear in 20 minutes, or if the core demo path will not be verifiable by 02:30 IST. No status spam, no premature "done".
8. Project separation: do not touch Theme B, Second Brain, Medical, mediaCell, RAG-RL, Vault Vision.

## 9. Suggested decomposition (your call; disjoint file ownership; you integrate)

- **W-A backend** — owns `product/server/**`, `tests/**`: entrypoint, geometry, review, sniffing, range/nosniff, pytest suite.
- **W-B frontend** — owns `frontend/**`: copy components, types/client/adapter/table/viewer changes, vitest, typecheck, build to `dist/`. Develop against fixtures copied from `runs/TA-*/result.json` while W-A lands.
- **W-C release + evidence** — owns `release/**` (via `tools/build_release.py`), `tools/locator_accuracy.py`, corpus runs, clean-setup proof, README/DEFECTS drafts.
- **W-D browser E2E** — owns `e2e/**`, `evidence/e2e_browser/**`.
Interface between A and B is §3.1/§3.2 — freeze it before parallel work starts. Integrate early (the SPA served by the server), then iterate.

## 10. Completion report — one file

`outputs/l2_1423/theme_a_product/L0_COMPLETION_TA-V1.2.json` per the 02_ schema: version/contract id, baseline hashes, user journey completed, artifact paths + sha256, environment, install/run/test commands, test list with pass/fail output, data/eval-set description, integration evidence, deployment status (local run — **not** deployed; hosting is an owner decision), demo script + sample inputs/outputs, known defects/gaps, **`acceptance[]`: one entry per gate 1–11 and per dispatch criterion with `PASS|FAIL|NOT_TESTED`, the exact command, evidence path and evidence sha256**, recommended next version. Send L1 the path plus a ≤ 25-line summary.
