# LEDGER_STATUS — Medical Dataset (rows MD-L01..L03)

VS-MEDICAL-DATA-LEAD, refreshed 2026-12-03 10:4x. Paths are relative to `/Users/srujansai/Desktop/Med Dataset` unless absolute. Statuses are measured on disk; aggregates only, no patient content.

| row | Vinay item | status | evidence (path) | gap / next |
|---|---|---|---|---|
| MD-L01 | 29 Oct: air-gapped model deployment on CPU for healthcare | IN-PROGRESS (as a design constraint) | `harness/DEID_DESIGN.md` §6: offline, pinned, CPU-friendly. Model and VAD run in a network-denied sandbox (`harness/safe_run.sh`); faster-whisper-large-v3 pinned + hashed (`harness/evidence/G-DL/`) | GAP: target model type unknown (question in the update draft). G-TRAIN closed |
| MD-L02 | 29 Nov: remove PII by blanking before fine-tuning; datasets for frontier companies; CPU fine-tune idea | IN-PROGRESS | Audio blanking (`blank.py`, L1) VERIFIED; ffmpeg cross-check VERIFIED; text redaction (`redact_text.py`, L2): on the gated detector (`sha 4b06953d…`) the core six dev sets are all zero-leak with PHONE/ID/CONTACT recall 1.0; independently written held-out v2 (120 lines) shows **0 leaks** and **pred 135** | **W3.6a gate PASSED 6 Dec 15:03 on registered attempt 1 of 2** (holdout_v2 leaks 0, pred 135 against the 135 ceiling — **zero margin**). Pure FPs 9 → 4; the 4 survivors each sit in a leak-bearing rule and were deliberately left. `--allow-net` hardening PASS. **W3.3 `test_l3.py` measured `RESULT=FAIL`** 6 Dec 15:19: `gold_recognised` 16/16 clears the ≥ 15 bar for the first time, but 7 in-blank NAME_P residuals, `blank_qc_bad` on 15 of 26 files, 1 partial DATE and 1 AGE90 detector miss remain — all blanking-side, not recognition-side. Next: `MD-2026-12-06-005` W3.3 blanking-side fix pass. Virgin `holdout_v3` still unscored and reserved for the final verdict. CPU fine-tune: NOT-STARTED (G-TRAIN) |
| MD-L03 | 1 Dec: make the Drive samples ready for model training; check the pre-processing | IN-PROGRESS | Drive vs disk 4/4 MATCH (`harness/evidence/MD-2026-12-03-004/drive_match.csv`); QC + 16 kHz conversion VERIFIED; manifest + splits on synthetic VERIFIED (8/8 defects rejected, 0 recordings across splits, FLAC lossless 54/54) | Next: VAD segmentation on real files comes with W3.3/W3.4. Speaker labels need gated pyannote (B18, owner decision) |

Gates: G-DL OPEN (Srujan 3 Dec ~04:00). G-PHI CLOSED. G-TRAIN CLOSED. Nothing counts as de-identified until held-out v2 passes (recall ≥ 0.98 PHONE/ID/CONTACT, 0 leaks) and a human check is signed. Backlog: `harness/BACKLOG.md`.

## Change log

**2026-12-06 17:00 IST — L1 verification of MD-2026-12-06-004 (VS-PORTFOLIO-ORCHESTRATOR, read-only).**
Row MD-L02's current-state projection was updated by L1 because it had gone stale: it still read "Gate NOT passed. holdout_v2 predictions are 140 against a ceiling of 135" from the 6 Dec 10:38 blocked state. The gate has since passed.
Provenance for the change: `02_memory/events/2026-12-06_md_004_verified_001.json`; return `05_returns/medical_dataset/MD-2026-12-06-004_return.md` sha256 `02737e2af011c84027828d1588d435ac35301dec083ab77339ab0426c042af74`.
L1 reproduced read-only: detector sha `4b06953d…` on disk and in the registered snapshot; the three pre-existing snapshots untouched at their hashes and mtimes; `find` returns no `_meas_det*` in-repo; `harness/REAL_RUN_OPEN` absent; `work/synth/l2_holdout_v3` mtime still 2026-12-04 22:03; `deid_pipeline.py` `e570e98d…` and `test_net_guard.py` `fc2a668b…`.
L1 did **not** re-run `dev_gate.sh` or `test_l3.py`: the W3.3 run needs the machine-wide heavy lock and 852.3 s of wall time. Those numbers are accepted as the lead's own measurements, consistent with the three `harness/STATUS.log` rows.
Four return defects recorded in the verification event. The one that matters: MD-004 §0 says the registered candidate `4b06953d` is "byte-identical to the pre-edit state, so it doubles as the attempt-1 restore point", which contradicts §2's 73-line four-hunk diff against the pre-edit `d9d7e99f` and §1's own table. The candidate is byte-identical to the live `work/scripts/redact_text.py`, which §9 states correctly. The on-disk snapshots are correct, so no data is at risk, but a reader taking §0 literally could restore the post-edit file believing it was the pre-edit state.
**Carried risk: holdout_v2 pred is exactly 135, the ceiling. Zero margin.** Any future detector change that adds one prediction on that set breaks the W3.6a bar. `MD-2026-12-06-005` therefore requires a full W3.6a re-gate if the detector is touched for the AGE90 miss, and an exact `4b06953d` restore if the bar cannot be held.

## Update 2026-12-06 22:54 IST — L1 verification of MD-2026-12-06-005: PASS WITH DEVIATIONS

Return `05_returns/medical_dataset/MD-2026-12-06-005_return.md`, sha256 `033be397077e7ebf0be8030c960a83ece4305f5aa5e3482ce699c0d623a939eb`. Verification event `02_memory/events/2026-12-06_md_005_verified_001.json`.

**Outcome:** W3.3 RESULT=PASS on final detector `dea4fa66` — detector_found 16/16, miss 0 (AGE90 closed by cue-free word-form leftover rule mirroring the existing bare-digit rule: same 90-119 window/priority, no new literal), residual(audible) 0, blank_qc_bad 0, partial 0. W3.6a re-gate numbers identical to the `4b06953d` baseline on all nine sets (holdout_v2 135/0 at ceiling, pure_fp 4 untrimmed, recalls 1.0; new rule dp=dl=0). Snapshot chain verified by L1: anchor `4b06953d` intact, `ff49c9a7` registered 20:30:42, `dea4fa66` registered 22:00:43 — each before any gate on that candidate. holdout_v3 untouched (mtime Dec 4), REAL_RUN_OPEN absent.

**Deviations for Srujan's decision (nothing reversed unilaterally):** (1) attempt budget exceeded — two candidates consumed vs the packet's budget note; measured cost zero, snapshot discipline held, operative Step 4 was bar-conditioned; restore to `4b06953d` remains available byte-identical (alternative = AGE90 OPEN + W3.3 FAIL on detector_miss, i.e. the 20:10 state). (2) Residual metric corrected mid-pass (geometric -> audible-inside; old count retained as res_overlap=6; like-for-like 20:10-vs-final pair supplied; PASS depends on the correction matching the clause's documented meaning — boss code review already flagged for W3.4). (3) Attempt-2 (ff49) gate evidence absent from STATUS/artefacts (grep empty) — return asserts gated+passed; dea4 chain is fully STATUS-evidenced. test_l3.py has no pre-edit snapshot (disclosed; before-state pinned by MD-004 summary JSON).

Dispatched `MD-2026-12-06-006`: FP-precision diagnosis + key-blind simulation (no detector edit), fresh lead rotated to subq route.

## Update 2026-12-06 23:08 IST — L1 verification of MD-2026-12-06-006: PASS, no defects

Return `05_returns/medical_dataset/MD-2026-12-06-006_return.md`, sha256 `c0047f664be46c2eadb80c0cc42ea25d6462b69385e85a13130d8aa3df5f73d1` (CP + in-checkout copies cmp-clean). Verification event `02_memory/events/2026-12-06_md_006_verified_001.json`. Executed by fresh subq lead `4ab2a2d9`; Step 0 sha matched registered snapshot (packet-brief 1-char hash typo noted by lead, correctly resolved against live=snapshot=return agreement).

All six FPs owned by `_bare_bn_pair_spans` (minus-one-rule sweep); replay of live span_regions+recheck on stored blank.wav reproduced stored quantities exactly. Preregistered variants measured: V1 anchor removes 6/6 FPs but loses 6 gold — NOT VIABLE; V3 long-anchorless cap removes 2/6 loses 4 gold — NOT VIABLE; **V2 no-repeat removes 4/6 (l3_04/18/20/22) with 0 gold lost, 0 new spans — VIABLE (recommendation only)**. All five gate scripts byte-unchanged (L1 shasum), snapshots untouched, holdout_v3 untouched, W3.4 closed. Detector unchanged — applying V2 needs its own snapshot-before-gate packet conditioned on Srujan's MD-005 deviation decision.

Dispatched `MD-2026-12-06-007`: remaining-FP (l3_09/l3_25) diagnosis + preregistered V4 simulation incl. V2+V4 combined; no detector edit.

## Update 2026-12-06 23:26 IST — L1 verification of MD-2026-12-06-007: PASS, no defects

Return `05_returns/medical_dataset/MD-2026-12-06-007_return.md`, sha256 `b4f5c400da86ae0530ba34ee4e9c5e66017f5c82b60985d3365ad6ef6c987cb3` (CP + in-checkout copies cmp-clean). Verification event `02_memory/events/2026-12-06_md_007_verified_001.json`.

L1 read variants_summary.json directly: control reproduces MD-006 exactly (36 spans, gold 16/16, 6 FPs). V4a (numeral-neighbour) removes the remaining 2/2 FPs (l3_09, l3_25) at 0 gold lost — VIABLE; V4b uniform-core 1/2 at 0 lost — VIABLE; V4c next-stopword 2/2 but loses 1 gold NAME_D — NOT VIABLE. **V2+V4a = 6/6 FPs removed, 0 gold lost, 0 new spans, first-pass removals all in NAME_P non-gold spans except the four core FPs** — the complete precision candidate configuration, preregistered before simulation (snapshot 23:01:12 precedes outputs 23:02:52, stat-verified). Two first-pass prediction misses disclosed in return (V4a 3 vs 4 predicted removals; V4b 1 vs 2; V4c gold loss 1 vs 2 predicted). All gate scripts byte-unchanged; detector dea4fa66 untouched.

Dispatched `MD-2026-12-06-008`: V2+V4a robustness simulation over stored l2-family texts (control must reproduce dev-gate pred/leaks per set; no detector edit), fresh subq lead.

## Update 2026-12-06 23:30 IST — L1 verification of MD-2026-12-06-008: PASS, no defects

Return `05_returns/medical_dataset/MD-2026-12-06-008_return.md`, sha256 `41746e2e11ffaeecb789c275673a76c6a48b62672f6cb3f958e08d249fe9dd10` (CP + in-checkout copies cmp-clean). Verification event `02_memory/events/2026-12-06_md_008_verified_001.json`.

L1 read sim_summary.json directly: control reproduces the MD-005 dev-gate table on all nine sets (pred 557/552/549/587/176/449/429/756/135; leaks 0/0/0/0/0/0/7/1/0), and V2 / V4a / V2+V4a are exact no-ops everywhere (removed_by_cat empty, pred_after == pred_before, gold_lost 0, leak_delta 0) — robustness-by-absence-of-trigger, honestly reported as such rather than as suppression efficacy. Preregistration snapshot (23:27:09, sha 4b5721d1...) precedes simulation output (23:28:24). All gate scripts byte-unchanged; holdout_v3 untouched; W3.4 closed.

Dispatched `MD-2026-12-06-009`: AGE-cap census over stored texts (120+ age frequency by surface/band; no detector edit), fresh subq lead.

## Update 2026-12-07 08:50 IST — L1 verification of MD-2026-12-06-009: PASS, no defects. HOURLY REVISION #1 + 24H MODE

Return `05_returns/medical_dataset/MD-2026-12-06-009_return.md`, sha256 `660b4d594f8e601ebf4b79d6c134cdca236a8755b3097025264dfd2b69356ac0` (CP + in-checkout copies cmp-clean). Verification event `02_memory/events/2026-12-06_md_009_verified_001.json`.

Census verified from agecap_summary.json: 319 cue-adjacent age values, ALL in 90-119, ALL digit surface; <90 = 0, 120-199 = 0, 200+ = 0 (both surfaces); word-surface cue-adjacent 0/73. Preregistration (23:38:37, ab0a03fd) precedes counts (23:43:37). Gate scripts byte-unchanged. The 119 cap binds nothing in local stored evidence — decision remains owner's class-definition call for unseen speech.

**24H mode (Srujan directive 08:46 IST):** hourly revision passes installed (heartbeat vs-rdcp-hourly-revision-24h alongside 15-min watchdog). Revision #1: MD-009 verified; RR-015 route death handled (seaglass header-timeout, archived, continuation on tinsel from disk artefacts); VV-026 lead created on subq; junk cleanup executed (/tmp vv018 scratch deleted per owner authorisation); junk census logged (South duplicate-executor fullcov_* 2.5MB + variant scripts queued as VV cleanup packet candidate; 156 __pycache__ dirs regenerable/left; CP git dirty 267 = governance churn, not junk). Sources linked: 03_call_ingestion/{inbox,processed}, kimi-export-session 351KB at CP root registered as linked input (left in place), 02_memory event chain, delivery_log.

Dispatched `MD-2026-12-06-010`: replicate final W3.3 confirming run on dea4fa66 (output-isolated), fresh deepseek lead.

## Update 2026-12-07 08:59 IST — L1 verification of MD-2026-12-06-010: PASS, no defects

Return `05_returns/medical_dataset/MD-2026-12-06-010_return.md`, sha256 `82989b654f19a23839b8190d821505fb602fa6aded85eeb67b6106eb4cb066f3` (CP + in-checkout copies cmp-clean). Verification event `02_memory/events/2026-12-06_md_010_verified_001.json`.

Replication exact: STATUS 08:56 row vs 22:17 baseline — every gate field identical (found 16/16, miss 0, blanked 16, residual 0, qc_bad 0, partial 0, spans 36, keep_ratio 0.2710), gate_flips=0, per-record diff 0 lines outside elapsed/rtf (347.2s->330.2s, 5.102->4.851 timing only). Output isolation proven: L3_OUT_DIR env honoured by unedited test_l3.py (sha 8ea10e28 unchanged), l3_out before/after manifests byte-identical (L1 cmp), test_l3.json still 55fe975c. Lead found packet in CP outbox at start (inbox copy race) and additively copied it byte-identical — packet sha e0472c35 verified identical in all three locations. All gate scripts unchanged; snapshots intact.

Dispatched `MD-2026-12-06-011`: boss-review evidence bundle assembly (read-only; no activation), fresh deepseek lead.

## Update 2026-12-07 09:05 IST — L1 verification of MD-2026-12-06-011: PASS, no defects

Return `05_returns/medical_dataset/MD-2026-12-06-011_return.md`, sha256 `f13f8e72300c185761c204983af5d70a3d65176a434d416faf6b4f3c0b7f7f1d` (CP + in-checkout copies cmp-clean). Verification event `02_memory/events/2026-12-06_md_011_verified_001.json`.

Bundle pages sha-verified by L1 against the return ledger (INDEX eb2dbab4..., EVIDENCE_MAP 193883f0..., DEVIATIONS ea6c78a6... — all MATCH). INDEX carries page-1 disclosures incl. test_l3.py no-pre-edit-snapshot (before-state pinned by MD-004 summary JSON 825a7764...); EVIDENCE_MAP covers seven W3.3 clauses + detector_miss/half_words extras and nine W3.6a sets with MD-010 replicate column and §4.3 caveat; DEVIATIONS page lists attempt-budget exceedance (zero measured cost + restore path), ff49 evidence gap, metric correction, stray probe 465f3159 unrun, duplicate incident pointer, open items, closing non-activation line. Assembly executed zero runs and zero edits; all five gate scripts byte-unchanged (L1 shasum), REAL_RUN_OPEN absent.

Dispatched `MD-2026-12-06-012`: bundle self-sufficiency audit (INDEX-first pointer/sha/value audit, read-only), fresh tinsel lead.

## Update 2026-12-07 09:10 IST — L1 verification of MD-2026-12-06-012: PASS, no defects

Return `05_returns/medical_dataset/MD-2026-12-06-012_return.md`, sha256 `deee93a55242154b618fbc4f48ef9911766b90bbdf2be2dd6d9f7e2774dd40a3` (CP + in-checkout copies cmp-clean). Verification event `02_memory/events/2026-12-06_md_012_verified_001.json`.

Bundle audit verdict SUFFICIENT-WITH-GAPS stands up: 27/27 pointers MATCH, 0 MISMATCH, 0 MISSING (52 sha mentions); value audit clauses 9/9, sets 9/9 + bars 6/6, STATUS index 10/10, §4.3 caveat verbatim-present; deviations D1-D7 + open items O1-O5 CONFIRMED. Gaps GA1-GA7 are presentational only — L1 spot-confirmed GA2 (test_l3.py:137 is words_kept/qc_bad, :138 is half_words) and GA5 (stored 22:17 STATUS line literally ends 'rtf | PASS' — truncated in the source log itself, values JSON-pinned elsewhere). Bundle pages byte-unchanged post-audit (L1 shasum vs MD-011 ledger); five gate scripts unchanged.

Dispatched `MD-2026-12-06-013`: apply GA1-GA7 fixes to bundle pages only (protected verbatim blocks preserved, superseding ledger), fresh deepseek lead.

## Update 2026-12-07 09:12 IST — L1 verification of MD-2026-12-06-013: PASS, no defects

Return `05_returns/medical_dataset/MD-2026-12-06-013_return.md`, sha256 `c0fc5123872a7537469d7db90f2d553b850ed7557a4e223425ce5873e02b4241` (CP + in-checkout copies cmp-clean). Verification event `02_memory/events/2026-12-06_md_013_verified_001.json`.

GA1-GA7 applied to bundle pages only: CP root named at INDEX:5, test_l3 anchor corrected :137->:138 (L1 sed-verified: 137=words_kept/qc_bad line, 138=half_words), ff49 pathname corrected to the actual .git/objects/be/dd22325... object (exists, 85 B, Dec 3), protected §4.3 blockquote (b5554ed7) and closing line (ebe66fd3) excerpt-cmps clean before/after per return. New bundle shas e52a9ca5/8c1a8e77/6005117e supersede MD-011 ledger (MD-011 return f13f8e72 untouched, historical). Five gate scripts byte-unchanged (L1 shasum).

Dispatched `MD-2026-12-06-014`: stored-corpus inventory for future validation design (read-only census), fresh tinsel lead.

## Update 2026-12-07 09:18 IST — L1 verification of MD-2026-12-06-014: PASS, no defects

Return `05_returns/medical_dataset/MD-2026-12-06-014_return.md`, sha256 `de5170b9fa9284d10bac05ae7ca128a9ce82542ff2b0d8a1b9473f70b6562e1a` (CP + in-checkout copies cmp-clean). Verification event `02_memory/events/2026-12-06_md_014_verified_001.json`.

Inventory verified from disk enumeration (43 entries, 1,434 files excl. sealed, 153,341,015 bytes): all nine l2-family sets VALIDATION-READY with per-record spans (l2 340, selfcheck 340, stress 340, l2_v2 340, l2_v3 127, l2_v4 340/60-empty, l2_v5 340/40-empty, l2_v6 600/27-empty, holdout_v2 120 = W4.3 frozen sha 48d8897c as DEVELOPMENT set); l1 container VALIDATION-READY* (12/12 spans+category keys, shape differs); 11 ready / 21 aggregate-only / 10 not-usable / 1 container. L1-flagged discrepancy preserved honestly: l2_v6 board text says 590 lines, disk+MD-008 agree 600 (sha 1fc12391...). holdout_v3 stat-only throughout.

Dispatched `MD-2026-12-06-015`: l2_v5/l2_v6 leaked-gold diagnosis (8 items, attribution replay; no detector edit), fresh tinsel lead.
