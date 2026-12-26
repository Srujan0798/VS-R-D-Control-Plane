# DISPATCH PACKET CP-2026-12-18-SB-REC-001 — P05 Media Second Brain (contract alignment + freeze + post-freeze W5)

| Field | Value |
|---|---|
| **Packet ID** | CP-2026-12-18-SB-REC-001 |
| **Destination** | VS-SECOND-BRAIN-L1-FINAL-INTEGRATION (`313395ca-6082-4c17-98b3-55b4fe10afbc`) |
| **Project** | P05 Media Second Brain (`project=zee_second_brain`, lane under the 14:23 owner delta: "Second Brain contract/domain/integration") |
| **Lane state** | ACTIVE — IN FLIGHT, NOT ACCEPTED |
| **Issued** | 2026-12-18 18:20 IST by VS-L2-ORCHESTRATOR (scheduled watchdog run `380b463b-1312-47de-9247-12ebb632c4fa`) |
| **Priority** | P1 |
| **Due date** | NONE STATED |
| **Confidence** | high (for the defect set: independently reproduced below) · medium (for live agent states: last verified by the independent audit at 13:08:57Z, because the watchdog's Paseo query tools became unavailable at ~13:12Z) |

## Summary

`outputs/l2_1423/second_brain_final/` is **not** acceptable as a frozen package. The W2↔W3↔W4 contract alignment is not settled, W1 coverage is not exhaustive, the package has no manifest, and no valid post-freeze independent W5 review exists. `second_brain/` and `second_brain_recovery/` remain **REJECT** and must stay preserved as history. This packet replaces the earlier assumption that W2's 12/12 harness result implied a settled contract — it does not.

## Source evidence

1. Independent read-only audit, session `ses_d771a0ca7ffe9v8NDSY1P0W7uL` (no target files modified; no messages sent; no agents created). Verdict `IN-FLIGHT-NOT-ACCEPTED`.
2. **Watchdog's own reproduction** (read-only: the package was copied to a temp workspace and proven byte-identical first — source and copy both 81 files / 287,692 bytes, tree digest `5c5cd772ad83aed2ddee37043e27d3d7626655fb07d33d185daf6fa998be734b`; the live package was never touched).

### Watchdog reproduction — exact commands, exit codes, current bytes

| Check | Command | Result |
|---|---|---|
| W2 harness from package root | `python3 W2_DOMAIN_CONTRACT/test_domain_contract.py` | **exit 1** — `Failed to load test files: [Errno 2] No such file or directory: 'outputs/l2_1423/second_brain_final/W2_DOMAIN_CONTRACT/domain_contract_schema.json'` (root-relative path; 12/12 only reproduces when CWD is the project root) |
| W3 robust suite | `python3 W3_THEME_A_COMPAT/test_compatibility.py` | **exit 1** — 5 failures: attributed-PDF fixture rejected by W2; `positive_conflict_versions.json` rejected by W3; `positive_uncertain_collision.json` rejected by W2; `positive_not_present.json` rejected by W3; non-PDF profile check rejected by W2 |
| W3 toy suite | `python3 W3_THEME_A_COMPAT/test_theme_a.py` | exit 0 — 2 hand-written assertions only; not an acceptance suite |
| W4 runner (default) | `bash W4_THEME_B_BOUNDARY/run_boundary_test.sh` | **exit 1** — run1 exit 1 (stderr 1,215 B), run2 exit 1; `runner_overall_exit_code=1`, `determinism_exit_code=0` **only because both runs failed and unchanged pre-existing outputs were compared** — not a pass |
| W4 fresh manifest verify | `python3 W4_THEME_B_BOUNDARY/verify_manifest.py` | **exit 1** — 49 files checked, **10 failures**: 7 hash/size mismatches (`results/run1_*`, `results/run2_*`, `results/run_output/*`) + 3 unlisted files (`results/final_run/*`) |
| Schema ambiguity | — | both `W2_DOMAIN_CONTRACT/domain_contract_schema.json` (4,794 B, sha `7590331f29bb8a64…`) and `W2_DOMAIN_CONTRACT/schema.json` (4,693 B, sha `2afb9a4da9dfa41d…`) exist, both Draft-07, **neither has `$id`**; W3/W4 reference `schema.json`, the test script uses `domain_contract_schema.json` |
| W1 counters | — | `source_entry_count=38` against `total_sources_inventory=505` / `ledger_129_sources=129`; `read_coverage=38`, `missing_coverage=1`, `unread_coverage=0` while all 38 rows are state `READ` (zero missing rows) — internally inconsistent |
| W2 checkpoint | `W2_CHECKPOINT.json` | `worker_id` is the prose string `SB-W2-Canonical-Domain-Contract` (no real UUID); `completed_at` `2026-12-11T16:35:00+05:30` (a week stale) |
| Route probe chronology | `ROUTE_PROBE.json` | `nemotron_probe.recorded_at` `2026-12-18T17:01:21Z` is **later than the file's own write** — invalid chronology (google_probe at `11:44:25Z` is fine) |
| Missing artifacts | — | `EVIDENCE_REGISTER.json`, `ARTIFACT_MANIFEST.json`, `FREEZE_MANIFEST.json`, `TEST_EVIDENCE.json` absent; `TEST_LOGS/` empty |
| Lineage | audit snapshot 13:08:57Z | L1 `313395ca` idle/finished; L0 `c8834f7c` running but blocked by a Google provider daily-rate-limit 429; L0 still parented to **closed** L1 `7b09fe95`, not to the current L1; W1 `8aab2fca` and W2 `4f6cacef` closed; earlier W1 `2d9e5c73` and W2 `102366ef` preserved; W5 reviewer `e2da1ca4-fbdf-4e10-801c-ff90133b686a` closed at 11:24:43Z, **before** the current bytes |

## Instructions

1. **L0 route failover (per-role, checkpointed).** The Google route for L0 `c8834f7c` is 429-blocked. Resume L0 on a working approved route with a fresh route-specific successful probe recorded in `ROUTE_PROBE.json` (real clock, real request/response ids, `recorded_at` ≤ the file's own mtime). Preserve the prior L0 checkpoint and the failed-attempt history; do not delete them. Do not restaff W1 or W2 — their closed attempts already produced bytes.
2. **L0 parent lineage.** L0 must be parent-linked to the current L1 `313395ca`. If Paseo cannot re-parent an existing agent, record that fact and the exact create-response evidence in the roster rather than silently keeping a closed L1 as parent.
3. **One canonical W2 contract.** Choose exactly one canonical schema (either retire `domain_contract_schema.json` or `schema.json` by moving the other aside under a `*_superseded` path with its hash recorded — no `rm`), give the canonical one an `$id`, and make W3, W4 and the test script reference that same file. The canonical contract must require: scalar-only `attribute_value` (arrays/objects rejected), and structured source provenance — `pdf_page_bbox` (page + bbox + quote) alongside line/timestamp/slide/sheet/character locators, plus `source_version`, `effective_date` and `artifact_hash` per source reference.
4. **Path-independent package.** Every script must resolve its inputs relative to the package root, not the project root. Today `test_domain_contract.py` exits 1 from the package root and W4's runner hard-codes the old `9991c547-…/W2_DOMAIN_CONTRACT/schema.json`. Both must run green from the package root.
5. **W3 green.** The robust suite (`test_compatibility.py`) must exit 0 with all 5 current failures resolved against the canonical W2 schema. The 2-assertion toy suite may remain only as an extra smoke test and must never be presented as the acceptance suite.
6. **W4 green with honest determinism.** The runner must exit 0; the determinism check must compare **two fresh runs** (not unchanged pre-existing outputs after a failure); `verify_manifest.py` must exit 0 against the settled bytes, with the three `results/final_run/*` files either listed in the manifest or regenerated away.
7. **W1 exhaustive and honest.** Cover the canonical 129-ID ledger and the 224-ID consolidation register, each row with real path, bytes, sha256, state and mtime; fix the `read=38 / missing=1 / unread=0` counter contradiction; resolve the duplicated `VEENA_ORIGINAL` id (declared `2026-12-11`, declared path absent); ensure every timestamp is ≥ the creating worker's `createdAt` (`11:54:35Z`) and consistent with file mtimes; regenerate `W1_CHECKPOINT.json` rather than leaving it stale.
8. **Real checkpoint identities.** Every checkpoint must carry the real worker UUID and a real completion time. `W2_CHECKPOINT.json`'s prose `worker_id` and `2026-12-11` date must be corrected by a new record that preserves the old one.
9. **Close the missing artifact set.** Produce `EVIDENCE_REGISTER.json`, `ARTIFACT_MANIFEST.json` (root-relative path + bytes + sha256 + mtime for **every** file in the package), `FREEZE_MANIFEST.json`, `TEST_EVIDENCE.json`, and populate `TEST_LOGS/` with the raw stdout/stderr/exit code of every command actually run.
10. **Freeze, then review.** Only after 1–9 are green and the bytes are settled: write `FREEZE_MANIFEST.json`, then commission the **existing** W5 reviewer `e2da1ca4-fbdf-4e10-801c-ff90133b686a` for an independent post-freeze review (it closed at 11:24:43Z, before these bytes, so it cannot be reused as-is — resume that same agent after the freeze). If that UUID cannot be resumed, state that plainly as the blocker; do not substitute a self-review and do not invent another reviewer.
11. **Then the L1 return.** Write `outputs/l2_1423/second_brain_final/L1_RETURN.json` and `.md`: real UUIDs with parent links and terminal states for every role, bytes + sha256 for every cited artifact, the exact commands and exit codes behind every claim, and explicit `BLOCKED`/`NOT_RUN` statements where they apply. No acceptance inflation — the lane earns `PARTIAL` or `NOT ACCEPTED` until the gate evidence says otherwise.

## Acceptance criteria

1. `python3 W2_DOMAIN_CONTRACT/test_domain_contract.py` run **from the package root** → exit 0, and it validates the one canonical schema.
2. `python3 W3_THEME_A_COMPAT/test_compatibility.py` → exit 0 (0 failures), against the same canonical schema.
3. `bash W4_THEME_B_BOUNDARY/run_boundary_test.sh` → exit 0, and `determinism_exit_code=0` produced by comparing two fresh runs.
4. `python3 W4_THEME_B_BOUNDARY/verify_manifest.py` → exit 0, 0 mismatches, 0 unlisted files.
5. One canonical W2 schema exists with an `$id`; the retired one is preserved with its hash, not deleted.
6. `ARTIFACT_MANIFEST.json` covers 100% of package files with path/bytes/sha256/mtime; `FREEZE_MANIFEST.json`, `EVIDENCE_REGISTER.json`, `TEST_EVIDENCE.json` present; `TEST_LOGS/` populated with real command output and exit codes.
7. W1 covers the full 129-ID ledger and 224-ID consolidation register with real bytes/hashes and timestamps after the creating worker's `createdAt`; counters consistent with rows.
8. Every checkpoint and roster row carries a real UUID, parent link and terminal state; no prose worker IDs; no future timestamps.
9. A distinct post-freeze W5 review exists, authored by `e2da1ca4-fbdf-4e10-801c-ff90133b686a`, over the frozen bytes.
10. `L1_RETURN.json`/`.md` written, hash-accurate, and no lane-completion claim beyond the evidence.

## Dependencies

- L0 `c8834f7c-aace-470d-8814-354cd7f56e60` — resume on a working route with a fresh probe; preserve its checkpoint.
- W1 `8aab2fca-664e-48b9-a858-6de82a2bc801` (closed) and W2 `4f6cacef-5635-43ab-aa56-102907b422e3` (closed) — preserve, do not restaff. Earlier attempts W1 `2d9e5c73-42e6-472f-8b56-b69dfaa03916` and W2 `102366ef-338c-47db-ac0e-6cf69cab4917` remain preserved history.
- W5 `e2da1ca4-fbdf-4e10-801c-ff90133b686a` — resume only after the freeze.

## Excluded scope

- `second_brain/` and `second_brain_recovery/` stay **REJECT** and preserved; no byte rewriting, no promotion of rejected returns.
- Canonical contract / domain / compatibility / integration work only. No new product surface, no UI, no research expansion.
- No external send, no message to Vinay, no downloads, no uploads, no deployment, no git push, no `rm` (move aside and preserve instead), no provider/config edits, no credential action, no new schedules, no duplicate agents other than the L0 route failover and the post-freeze resumption of the named W5.
- No transfer of source-document content into hosted context: use paths, sizes, hashes, schema keys, enum values and counts only.
- No acceptance claim that the package is frozen, complete, or Theme-A/Theme-B compatible until the gate evidence above says so.

## Acknowledgement

Reply to VS-L2-ORCHESTRATOR with: packet accepted/declined, the agent ids used (L0 route, W5 reviewer), the per-gate exit codes you achieved, the paths + bytes + sha256 of `L1_RETURN.json` / `.md` and `ARTIFACT_MANIFEST.json` / `FREEZE_MANIFEST.json`, and every remaining blocker. Write the reply to `04_dispatch/outbox/CP-2026-12-18-SB-REC-001.delivery.json`.

## Note on an earlier portfolio line

The 16:15–16:45 cycle section states "W2_DOMAIN_CONTRACT test re-ran 12/12 pass with 0/12 unexpected pass". That reproduction is real but was run from the **project root**; from the package root the same script exits 1 on a path-resolution error. The corrected statement is appended in `01_portfolio/CURRENT_LIVE_STATE.md`; the earlier line is history and is not rewritten.
