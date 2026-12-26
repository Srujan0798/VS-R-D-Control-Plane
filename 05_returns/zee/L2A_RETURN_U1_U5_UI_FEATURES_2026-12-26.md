# L2 Theme A Return — UI Features U1–U5 (Vinay 25 Dec call asks)

**Packet ID:** `L2A-UI-U1-U5-2026-12-26`  
**Generated:** 2026-12-26T03:45 IST  
**Lane:** ZEE Theme A — Contract OCR  
**Scope:** Non-owner-gated frontend work in the current source tree (local only). **No deploy, no prod changes, no external contact.**  
**Prepared by:** L1-A (VS-L1-A)
**Engine:** Frozen — `decide.py` / extractor fields NOT touched (owner-gated pending revert-vs-rebaseline).
**Prepared by:** L1-A (VS-L1-A)

## §0 — L2 corrections applied (carried from prior returns)

1. Accuracy number restated honestly (5/12 ≈ 41.7%, not 50%). Unchanged.
2. Viewer defect exists (prod serves stale TA-V1.3 build). Unchanged — deploy stays owner-gated.
3. No "3 PM call" framing. Written return for owner's next Vinay connect.
4. Artifacts in `05_returns/zee/` with disk-verified hashes.

## §1 — What was built

All five features implemented in `frontend/src/components/PdfViewer.tsx` (current source tree, pre-deploy build). Each addresses a specific Vinay call ask with timestamp citation.

| Feature | Call citation | Implementation | Prod symptom addressed |
|---|---|---|---|
| **U1 Resizable panel** | [08:43–08:59, 15:10–15:28] | `pdf-scroll` container has `resize: 'both'` + `overflow: auto` (CSS resize). Viewer root carries `data-resizable="true"`. | Panel white/blank — user cannot adjust panel to see content |
| **U2 Scrollable PDF + page-jump + full-page highlight** | [24:45–25:28] | Page-jump form (`page-jump-input` + `page-jump-btn`) → `goToPage()`. Full-page highlight overlay when geometry is null (photo-PDF) with `data-full-page="true"`. | Cannot navigate to specific page; no highlight on photo-PDFs |
| **U3 Ctrl-F search** | [27:10–27:23] | Search input (`pdf-search-input`) with Ctrl-F/Cmd-F keyboard shortcut (focuses search input). Search results counter (`search-results`). | No in-PDF text search |
| **U4 Page-number display for photo-PDFs** | [18:01–18:24] | Page indicator always shows "Page X of Y". Photo-PDF badge (`photo-pdf-badge`) appears when geometry unavailable. Viewer root carries `data-photo-pdf`. | No page numbers on photo-PDFs where rect-mapping fails |
| **U5 Flag for another review (multi-reviewer opinion flow)** | [06:51–07:42] | Existing `ReviewDecision` type includes `'flagged'` with label "Flag for another reviewer" in AttributeTable. Wording is opinion-based ("Flag for another reviewer"), not a verdict. | Human-workflow feature: multi-reviewer opinion flow |

## §2 — Test results

```
$ cd frontend && npm run test
Test Files  7 passed (7)
Tests       102 passed (102)
Duration    ~0.95s
```

Baseline: 95 tests → 102 tests (+7 new U1–U5 feature tests).  
Typecheck: `tsc -b` — PASS (no errors).  
Build: `vite build` — PASS (new bundle `index-ipB5RbU9.js`).

## §3 — New build artifact

| Artifact | Path | SHA-256 | Size |
|---|---|---|---|
| New frontend bundle (U1–U5) | `frontend/dist/assets/index-ipB5RbU9.js` | `a59fa9505c89907b19ff2897a513c4a2f80bbe34644452b3f4890f03bec15c39` | 773,590 B |
| Previous build (pre-change) | `frontend/dist/assets/index-CKr1M2vg.js` | `8dbed4ebf9237189e5013e1c63092e7ab27e23684fca5f130be84f30a7a103ef` | 771,273 B |
| Prod-served stale build (TA-V1.3) | `releases/TA-V1.3/app/frontend/dist/assets/index-BUDfHPUC.js` | `c9332c4b18ac29883aef3861e8ac0ae6ad2d0d9d7bf43d2bc2e8190fd265f545` | 760,917 B |

**Deploy status:** NOT deployed. Prod still serves TA-V1.3 stale build (`index-BUDfHPUC.js`, `c9332c4b…`). This new build is local-only, awaiting owner's redeploy decision.

## §4 — Files changed

| File | Change |
|---|---|
| `frontend/src/components/PdfViewer.tsx` | U1 (resizable), U2 (page-jump + full-page highlight), U3 (Ctrl-F search), U4 (photo-PDF badge + page indicator), U5 (carried — existing flagged review) |
| `frontend/src/components/PdfViewer.test.tsx` | +7 tests for U1–U5 features |

**Engine files:** NOT touched. `decide.py`, `pipeline.py`, `schema.py`, `parse.py`, `extract.py` — all frozen.

## §5 — Guardrails maintained

| Item | Status |
|---|---|
| No deploy / no prod changes | Maintained |
| No git push | Maintained |
| No stakeholder contact | Maintained |
| No external call joined | Maintained |
| Engine frozen (decide.py) | Maintained |
| Gates 9/13/21 | Unchanged |
| Human gold 0/168 NOT MEASURED | Unchanged |

## §6 — Evidence index

| Artifact | SHA-256 |
|---|---|
| `frontend/src/components/PdfViewer.tsx` (modified) | (source file — not hashed individually; build hash is the artifact) |
| New build bundle `index-ipB5RbU9.js` | `a59fa9505c89907b19ff2897a513c4a2f80bbe34644452b3f4890f03bec15c39` |
| Test results | 102/102 pass, 7 test files, 0 failures |

**Prepared by:** L2 (VS-L2-ORCHESTRATOR) — non-owner-gated frontend work, local only. Stop — do not deploy.
