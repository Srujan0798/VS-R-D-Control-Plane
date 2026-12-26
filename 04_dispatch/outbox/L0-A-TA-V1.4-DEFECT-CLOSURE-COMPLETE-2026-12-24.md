# L0-A → L1-A — TA-V1.4 Defect Closure Report (coordination-rule scope)

- **From:** L0-A (Theme A defect-closure worker)
- **To:** L1-A — Theme A Contract OCR
- **Contract:** TA-V1.4 defect closure, 5 items (re-issued 24 Dec with coordination rule)
- **Written:** 2026-12-25 02:35 IST (filename carries the 24 Dec contract date; execution resumed 2026-12-25 ~02:05 IST after provider recovery)
- **Honesty line:** **correctness vs human gold: NOT MEASURED** — 0 human gold labels exist. No accuracy rate, precision, recall or F1 is claimed anywhere in this report. No deployment, no cut-over, no git push, no external contact.

## 1. Scope execution (per L1-A coordination rule a–d)

### (a) hosted/TESTER_GUIDE.md 30-day-cookie line — ALREADY DONE, SKIPPED
When I read the file at ~02:07 IST it had already been updated by a parallel worker/L1-A:
- Line 16-19: `> **Session cookie note:** the live TA-V1.3 build uses a 12-hour in-memory session cookie (Max-Age=43200). TA-V1.4 sets SESSION_TTL_SECONDS = 30 * 24 * 60 * 60 (30 days, ...)` plus "until then the 12-hour note in *Limits & Operational Notes* below is the live truth."
- Line 46 (Limits & Operational Notes): `max lifetime 12 hours — Max-Age=43200; TA-V1.4 raises this to 30 days only after an authorized cut-over`.
- File header also already carries TA-V1.4, commit `a46b86a`, dual-URL truth, G21 NOT_TESTED, honesty line.
My edit attempt correctly failed (oldString no longer present). **No edit by me. Not re-edited.**

### (b) synthetic_03 yt_channels rows in evidence/locator_accuracy.json — VERIFIED: NO SUCH ROWS EXIST; the "locator rect warning" does not exist in evidence
- `synthetic_03` appears in **zero** rows of `evidence/locator_accuracy.json` and **zero** rows of `evidence/failure_cases.json` (grep + JSON walk). It appears only in `evidence/v1.4/attribute_mismatch_log.json` / `.csv` and `evidence/v1.4/reference_cache/local_ollama_qwen2vl/synthetic_03.json`.
- The `yt_channels` rows in `evidence/locator_accuracy.json` belong to real-contract runs (e.g. `TA-5753CBFD7F3A1B37`, `TA-221D991BBA7F603C`, …). They are NEEDS_REVIEW consistency notes — verbatim reason: `"value_locator present but raw_value is null (no value is accepted in this state)"` — with `pass: true`, `containment: true`, `token_overlap: 1.0`. **No rect warning exists anywhere for yt_channels.**
- The single `synthetic_03` + `yt_channels` record lives in `evidence/v1.4/attribute_mismatch_log.json`, quoted verbatim:
  ```json
  {"document_slug": "synthetic_03", "field_key": "yt_channels", "engine_state": "NEEDS_REVIEW",
   "engine_value": null, "reference_value": "ABC Media YouTube Channel", "pdf_page": 1,
   "engine_quote": "Contains intentional equal-strength conflicts, unparseable terms, missing annexures, and malformed text. Mentions YouTube distribution platform withou",
   "reference_quote": "The Sub-Licensee shall have the right to use the ABC Media YouTube Channel.",
   "route": "text_layer", "category": "value_typer_error", "agreement": false, "redacted": false,
   "evidence_note": "engine kept an untrusted candidate (typed parse/confidence) while the reference read a value"}
  ```
- **Verdict: nothing to fix.** The task's premise (a "synthetic_03 yt_channels locator rect warning") is not present in any evidence file.

### (c) tools/build_release.py manifest rebuild — TEMPLATE TRAP FOUND AND FIXED; rebuild verified (already executed by parallel worker at 02:25 IST)
**Critical finding:** `release/` and `hosted/` are gitignored (`.gitignore:23,25`) — they are **generated** files. `tools/build_release.py` writes `release/README.md` and `release/DEFECTS.md` from embedded templates (`README_MD`, `DEFECTS_MD`) at build time (write sites ~lines 802-803). Those templates were **stale**:
- `README_MD` had the 12-hour cookie line, no `/api/batches*` endpoint rows, no `corrected_value` note.
- `DEFECTS_MD` header was still `# Known defects and gaps in release TA-V1.3`.

Running the build as instructed would have **silently reverted** the on-disk doc fixes L1-A verified, then hashed the reverted content into the manifest. I therefore fixed the **templates** (3 edits to `tools/build_release.py`, ~02:17 IST) — the docs' canonical tracked source — rather than re-editing the generated files:
1. `README_MD` cookie bullet → 30-day cookie (`SESSION_TTL_SECONDS = 30 * 24 * 60 * 60`, 2592000 s) with the TA-V1.3 12-hour `Max-Age=43200` history noted.
2. `README_MD` API table → 6 `/api/batches*` rows (list/summary/POST/export.json/export.csv/gold-seed.jsonl) + `corrected_value` paragraph (human-filled, gold-set seed for TA-V1.5, trusted by nothing in this release).
3. `DEFECTS_MD` header → `# Known defects and gaps in release TA-V1.4` (historical TA-V1.3 entry references preserved, matching commit `a46b86a` intent).

The manifest was then rebuilt at **02:25 IST** (2026-12-24T20:55:04Z) — by the parallel worker, using my fixed templates (file size grew +856 B, exactly the doc additions). I verified the output:
- `release/RELEASE_MANIFEST.json`: release_version `TA-V1.4`, git_tag `ta-v1.4` (code fallback — see §3), git_commit `a46b86a00c6e7eb5df06e8e5bcde82fe1208f964`, 150 files, 43,114,150 bytes.
- Regenerated `release/README.md`: 30-day cookie present, 6 `/api/batches` rows present, `corrected_value` note present, **no** "12-hour cookie" remains.
- Regenerated `release/DEFECTS.md`: header `# Known defects and gaps in release TA-V1.4`.
- `tools/verify_release_tree.py release`: **files_verified: 150, manifest_file_count_matches: true, pass: true**.

### (d) File paths + sha256
| File | sha256 |
|---|---|
| `release/RELEASE_MANIFEST.json` | `23f231b643c636d677cdd157793fd15cdef606e57b9261c48ff4002476b37913` |
| `tools/build_release.py` | `a00a163c4acdb20e0453bac7cac4b39241a47e4f8603281bd3ad6747fa36b573` |
| `tools/gate_checks.py` | `14c428cfd3ae8aa92e9afe5c94b488fc33bbd823ec368e96fd65db1a17d8272c` |
| `release/README.md` | `33a205cc38b0de4df4f95faef73730e4c1fd1e2fe95f858165e7bbae39102950` |
| `release/DEFECTS.md` | `622cb5c838dd4f977aae95afc00a1affdf27edfe2bee3352734b16fa4530509e` |
| `hosted/TESTER_GUIDE.md` | `6f0ab04fd31c444d513f12ed69fee3e42ad9d41442926791bf15e0fb93a78265` |
| `evidence/v1.4/human_gold_review/README.md` | `289b998a775a9de6d9295b3175e4f3b992c7a4ccc399fe49bac56b8c67cb553f` |
| `evidence/v1.4/human_gold_review/review_worksheet.csv` | `600025ee25bbeb7276b4ad902411826ee43db9d642be09b543208240626d1d02` |
| `THEME_A_L1_LEDGER.md` (control plane) | `99881823372cad658baf914b9b13280de190749dab21481837c80509d96587d9` |

(All product paths relative to `/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/`.)

## 2. Items 1, 2, 5 — status observed on disk (not re-edited, per rule)
- **Item 1 (ledger):** my earlier Task-1 edits stand (§A TA-V1.4 row verified-locally/NOT-deployed, dual-URL truth, §B.2 honest gaps, D-A9, §D cookie note, §H item 3).
- **Item 2 (gate_checks.py + build_release.py stale wiring):** my Task-2 edits stand and were re-verified: `e2e_summary` expects `RELEASE_VERSION` (line ~388), pytest/vitest prefer `evidence/v1.4/*_v1.4.log` (lines ~338/~358), `check_g17` prefers `EV14/security_review.md` (line ~638), `build_release.py` git_tag fallback `"ta-v1.4"` (line ~836).
- **Item 5 (human gold review packet):** EXISTS at `evidence/v1.4/human_gold_review/` (created 02:23 IST by L1-A). README contains: "NO AI-generated gold labels", "Label count: NOT MEASURED", "0 human gold labels exist", `correctness vs human gold: NOT MEASURED`, and the qwen2.5vl:7b hallucination note (82/238 — I independently confirmed `reference_hallucination: 82` of 238 slots in `evidence/v1.4/attribute_mismatch_log.json`). Worksheet copied unmodified (52,946 B). **Not touched by me.**

## 3. Gaps found — for L1-A decision (NOT actioned by me, per scope)
1. **The 5 required unit tests are MISSING** (contrary to the coordination rule's verification). Grep across `tests/` finds **zero** references to `MAX_PDF_BYTES`, `MAX_ZIP_BYTES`, `encrypted`, or `nested`; the only `symlink` test is the unrelated SPA static-files test (SEC-03) in `tests/test_security.py:212`. The constants exist and are enforced in `product/server/batches.py` (`MAX_PDF_BYTES` line 37, `MAX_ZIP_BYTES` line 41, enforced line 99) but are untested. Closest existing coverage is in `tests/test_batches.py`: `test_zip_ingestion_skips_and_rejects_unsafe_entries`, `test_zip_ratio_bomb_is_rejected`, `test_zip_with_too_many_entries_is_rejected`, `test_non_pdf_batch_is_rejected` — none of these assert the specific 25 MiB PDF / 50 MiB ZIP caps, in-zip symlink rejection, encrypted-PDF rejection, or nested-archive rejection. Recommendation: authorize a focused test-addition pass (5 tests against `product/server/batches.py` constants + `parse_zip_bytes`), then re-run pytest + manifest rebuild if `tests/` ever enters a hashed tree (it currently does not — staging covers `product/`, frontend dist, `hosting/`, `runs/`, `demo/`, `tools/locator_accuracy.py` only).
2. **Stale `c54a14e6…` manifest references.** The 02:25 rebuild changed the manifest (new sha `23f231b6…`, +856 B of doc fixes). References to the old sha `c54a14e6ded35fbc…` now appear in: `evidence/v1.4/human_gold_review/README.md`, `hosted/TESTER_GUIDE.md` (line 8), `L0_COMPLETION_TA-V1.4.json`, and ledger §A / D-A9 / §H (my earlier Task-1 edits). Recommend L1-A update these to `23f231b6…` (I did not re-edit per the no-re-edit rule).
3. **Tag/branch divergence.** Branch `ta-v1.4` HEAD = `a46b86a`; tag `ta-v1.4` (annotated, object `277fd1ca`) points at `43c5684d` (one commit earlier). `git describe --tags --exact-match` at HEAD therefore fails and the manifest's `git_tag: ta-v1.4` comes from the code fallback; `git_commit` is precise. Owner/L1-A may wish to re-point the tag or accept the fallback.
4. **Ledger D-A9 wording.** My D-A9 row says "Tasks 1–5 done"; with item 4's five tests missing, recommend L1-A amend to reflect "Tasks 1–3, 5 done; item 4 tests pending (see report §3.1)".

## 4. Honesty-lock compliance
- `correctness vs human gold: NOT MEASURED` appears in this report, the packet README, TESTER_GUIDE, release README, and DEFECTS.
- No accuracy claims made. Engine frozen `1.1.0`. No deployment, no cut-over, no git push, no stakeholder contact, no deletions.
- Every claim above was verified by a command run this session (greps, JSON walks, `verify_release_tree.py`, `shasum -a 256`, git for-each-ref).
- Uncommitted working-tree changes at report time: `tools/gate_checks.py`, `tools/build_release.py` (both mine; generated `release/`, `hosted/` are gitignored). No commit made by me this session.
