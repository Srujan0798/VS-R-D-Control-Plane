# ADDENDUM 4 Dec 2026 IST — core 0.1.2 sealed; gate 16/16 (third consecutive full pass)

**Core 0.1.2** carries the five fixes from blocks G1 (lead-verified 3 Dec 15:45) and G2 (lead-verified 4 Dec: `BLOCK_G2.verify` re-run from the repo root, then the diff against the 0.1.1 tarball read line by line):
1. task_suite quotes `{ROOT}` with shlex and refuses pre-quoted placeholders;
2. two_key substitutes the artifact into one argv element, `shell=False` (no shell string);
3. data_boundary resolves relative globs against `--project-root`, with `**` zero-level variants and WARN on never-matching globs;
4. `heavy_guard.py` now watches free memory WHILE the job runs: own process group (`start_new_session`), SIGSTOP below `--pause-below` (20), SIGCONT at `--resume-at` (30), CONT→TERM→grace→KILL below `--kill-below` (12) returning 137, `--kind {job,probe,smoke}`, `--log PATH`, `PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.5` (never overrides a lower caller value), test hooks `HEAVY_FAKE_FREE` / `HEAVY_FAKE_FREE_FILE` / `HEAVY_NO_LOCKF`; exit code 3 (never enough memory) and 2 (bad usage) unchanged;
5. `check_core_purity.py` skips only the root `core.sha256` (realpath-relative compare); a nested `sub/core.sha256` is scanned like any file (`test_purity_nested.sh` proves it).

- core tree hash (0.1.2, 54 files): `TREE 81d11e25f98261c6900b8ce7769ad2a4e510c19d0cef7c50ef6d2e46ca104f7f` (`core/core.sha256` last line)
- tarball `harness/hack7/dist/hack7-core-0.1.2.tar.gz` sha256 `d12825a7fa95f3b49e66f1fc66019a7c226a1f448cef93af1e2968937bf87e5e` (sidecar beside it; 0.1.0 and 0.1.1 tarballs kept, unchanged)
- adapter tree sha256 (0.1.2 pin): `220bafa0a0e82acbdb2e5a49ee9d3f01176e44e4d23586d091f3eb48b248d9f3`
- versions: `core/VERSION` and `harness/hack7/VERSION` = 0.1.2; `adapters/vault_vision/adapter.json` `core_version_tested` = 0.1.2; `ARCHITECTURE.md` lines 3 and 63 updated
- all 25 core test scripts pass (incl. `test_heavy_watch.sh` a–f and `test_purity_nested.sh`); purity OK (9 words, 54 files); seal `--verify` OK
- gate re-run 4 Dec: **16 of 16 PASS**, per-item JSON inspected (no FAIL, no error output; `harness/hack7/evidence/gate_run.json`, `GATE_EVIDENCE.md`). G16 shows the 0.1.2 TREE above.
- one gate repair by the lead, recorded honestly: G02 failed once on 4 Dec because the pinned sha256 of `harness/BOSS_NOW.txt` was stale — rulings 15 and 16 were appended by the boss on 3 Dec (both logged in `harness/STATUS.log`). Rulings 7–11 are unchanged at the recorded lines 9–13; the pin was refreshed to sha256 `c4424880ed23…` with `"rulings": "7 to 16"` and an audit note in `adapter.json`. No ruling text was edited.

# ADDENDUM 3 Dec 13:30 IST — gate now 16/16 on core 0.1.1
- G05 now passes: `check_a1a7.py` accepts the restored copy in the control plane (`02_memory/sources/rwx_a1a7/`) as an alternate location; the recorded sha256 values are unchanged (7 of 7 match). Re-run: `python3 -I harness/hack7/adapters/vault_vision/tools/check_a1a7.py .`
- **Core 0.1.1** (L1 follow-up 2): the tarball now contains `core.sha256` (the packager refuses an unsealed core; `test_package.sh` checks that an extracted tarball verifies against its own seal). 0.1.0 stays valid and unchanged; adopters may move to 0.1.1 whenever they like.
  - core tree hash (0.1.1): `da6b0749d628257fdf1868fce7df5ebc137730002d9b1b7a8b64500101d39bf3`
  - tarball `harness/hack7/dist/hack7-core-0.1.1.tar.gz` sha256 `3369c53e989b72fddcbdf33050bd61f361baff1d3f78a1b6fbf05d5b4c6af63b`
  - adapter tree sha256 (0.1.1 pin): `b5e932ff02274e66a8db6d6bb0fe4cd72587ddbfe37c148d39b9bf922ba1f678`
  - all 21 core test scripts pass; gate re-run 16 of 16 PASS (`harness/hack7/evidence/gate_run.json`).
- OCR pause file moved aside (not deleted): `harness/pre_lv5/program/state/OCR_PAUSED.lifted_2026-12-03`. Vinay draft: Qwen3-VL wording changed as asked; voice gate OK.
- The 0.1.0 sections below show the original run (15/16 with the missing archive); they are kept as history.

# VV-2026-12-03-003 gate return (Hack7 Phase 1) — 3 Dec 2026, 10:50 IST

**Result: 15 of 16 gate items PASS. G05 (A1–A7 reference check) FAILS, and the cause is outside the build: the RWX archives are no longer on this Mac. This needs Srujan (see Blocker).**

## What L1 and the other projects adopt
- Core: `harness/hack7/core`, **VERSION 0.1.0**, 49 files, Python 3 standard library only, no project words (purity check).
- Core tree hash (from `core/core.sha256`, last line): `TREE bc927b68a695b6e3dbfb4969a60746ac5acf9c519bbb5f3ef1147aba40bdc8a1`
- Tarball: `harness/hack7/dist/hack7-core-0.1.0.tar.gz` (59,669 bytes), sha256 `0e0b34387b1b7f9dc2f458562725756452f015a392eaf540e3ae103844ac2b56` (sidecar `.sha256` beside it).
- Adapter `harness/hack7/adapters/vault_vision`: tree sha256 `aa0cf1bb159d38889f308cbd870b1e36b6ecc3c1176c59675f81ff6eb033bb11`. Command: `cd harness/hack7/adapters/vault_vision && find . -type f ! -name '*.pyc' | sort | xargs shasum -a 256 | shasum -a 256`
- Re-run all 16 items: `cd /Users/srujansai/Desktop/South && python3 -I harness/hack7/core/gates/run_gate.py --items harness/hack7/adapters/vault_vision/gate_items.json --root . --out harness/hack7/evidence` (results in `harness/hack7/evidence/gate_run.json` and `GATE_EVIDENCE.md`).
- Adopt in RAG-RL / Medical: untar the tarball, check `shasum -a 256 -c hack7-core-0.1.0.tar.gz.sha256`, run `python3 -I core/tools/seal_core.py --verify core`, and write a thin adapter (copy `adapters/vault_vision` as the pattern; `layers.json`, `gate_items.json`, `modes_map.json` are the only project-specific parts).

## Blocker (G05) — needs Srujan
- `check_a1a7.py` re-hashes the seven A1–A7 archives against the sha256 values recorded in Phase 0 (`adapters/vault_vision/a1a7_reference.json`). It fails with `FileNotFoundError: /Users/srujansai/Desktop/RWX - Blast Radius/research/extracted/BUILDATHON_PHASE1_SUBMISSION/AGENT_A1_PHASE1_FINAL.zip`.
- `ls ~/Desktop` shows no `RWX - Blast Radius` folder now; Trash is empty; `mdfind` and a `find` of Desktop/Documents/Downloads find no `AGENT_A1_PHASE1_FINAL*`; no Time Machine local snapshot. It existed on 2 Dec (Phase 0 audit hashed it; hashes are kept in the reference file). I did not move or delete it (no rm; my only writes are under `harness/hack7/**`).
- I did not weaken the check. The documented GAP and the recorded sha256 are intact. Question for Srujan: where did that folder go (external drive, moved, deleted)? If it is restored to the same path, G05 passes by re-running the one command. If it is gone for good, the gate needs a ruling to accept the recorded hashes as the reference. This is not a worker failure, so no worker was relaunched.

## Evidence, one block per gate item
(Output shown is the tail of the real run; full output is in `harness/hack7/evidence/gate_run.json`.)

- **G01_snapshot** — Recoverable snapshot and exact revision recorded and intact
  - command: `bash harness/hack7/adapters/vault_vision/tools/check_snapshot.sh .`
  - output (tail): `harness/hack7_phase0_2026-12-02/snapshot/south_HEAD_b6b17a66.bundle: OK harness/hack7_phase0_2026-12-02/snapshot/south_worktree_2026-12-02.tgz: OK porcelain identical to Phase 0 (241 entries) snapshot intact`
  - result: **PASS**
- **G02_plugin_layer** — 30-plugin layer retained; reference table has 30 rows; plugin source files unchanged
  - command: `test $(($(wc -l < harness/hack7/adapters/vault_vision/plugins_table.csv)-1)) -eq 30 && python3 -I -c "import json,hashlib;a=json.load(open('harness/hack7/adapters/vault_vision/adapter.json'));pl=a['plugin_layer'];print('plugin files recorded:',len(pl));bad=[k for k,v in pl.items() if isinstance(v,dict) and 'sha256' in v and hashlib.sha256(open(v['path'],'rb').read()).hexdigest()!=v['sha256']];print('changed:',bad);raise SystemExit(1 if bad else 0)"`
  - output (tail): `plugin files recorded: 5 changed: []`
  - result: **PASS**
- **G03_modes_M1_M7** — M1-M7 and F8/F9 mapped to real components
  - command: `python3 -I harness/hack7/adapters/vault_vision/tools/check_modes_map.py .`
  - output (tail): `elements: 19 problems: 0`
  - result: **PASS**
- **G04_F8_F9** — F8 event log and F9 task state machine work (replay, tamper, illegal move, claims)
  - command: `for t in f8 f9 claims; do bash harness/hack7/core/tests/test_$t.sh || exit 1; done`
  - output (tail): `PASS f8 PASS f9 PASS claims`
  - result: **PASS**
- **G05_A1_A7** — A1-A7 kept as a documented GAP with RWX path and sha256
  - command: `python3 -I harness/hack7/adapters/vault_vision/tools/check_a1a7.py .`
  - output (tail): `, in <module> with open(a["archive_path"], "rb") as f: ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^ FileNotFoundError: [Errno 2] No such file or directory: '/Users/srujansai/Desktop/RWX - Blast Radius/research/extracted/BUILDATHON_PHASE1_SUBMISSION/AGENT_A1_PHASE1_FINAL.zip'`
  - result: **FAIL**
- **G06_P01_P12** — P01-P12 indexed; RWX-only content quarantined
  - command: `test $(grep -c '^| P' harness/hack7/lineage/INDEX.md) -eq 12 && grep -q QUARANTINE harness/hack7/lineage/INDEX.md && echo INDEX_OK`
  - output (tail): `INDEX_OK`
  - result: **PASS**
- **G07_layers** — Development-time and product-time layers separated; no dev harness inside product/
  - command: `python3 -I harness/hack7/core/gates/check_layers.py --config harness/hack7/adapters/vault_vision/layers.json --root .`
  - output (tail): `ite pattern 'docs/campaign' found in a product file", "kind": "dev_write", "line": 7, "lines": [7], "path": "level2/unified/run_bodhan.py", "pattern": "docs/campaign", "text": "gated HF repos + no HF token on this Mac. See docs/campaign/BODHAN_BASELINE.md."}]}`
  - result: **PASS**
- **G08_core_separate** — Generic core is separate from the OCR adapter (purity check) and sealed
  - command: `python3 -I harness/hack7/core/tools/check_core_purity.py harness/hack7/core && python3 -I harness/hack7/core/tools/seal_core.py harness/hack7/core --verify`
  - output (tail): `purity OK (9 words, 49 files) verify OK (49 files)`
  - result: **PASS**
- **G09_contracts** — Worker task contracts, ownership and dependencies validated
  - command: `for f in harness/hack7/tasks/contracts/*.json; do python3 -I harness/hack7/core/f9_control/validate_contract.py $f || exit 1; done && python3 -I harness/hack7/core/graph/dag.py order harness/hack7/tasks/contracts`
  - output (tail): `OK BLOCK_A OK BLOCK_B OK BLOCK_C OK INTEGRATE [["BLOCK_A", "BLOCK_B", "BLOCK_C"], ["INTEGRATE"]]`
  - result: **PASS**
- **G10_loops** — Loops, logs, retry, timeout, recovery, output checks demonstrated
  - command: `bash harness/hack7/core/tests/test_loop.sh`
  - output (tail): `PROPOSED->CLAIMED seq=13 MOVED t2 CLAIMED->RUNNING seq=14 MOVED t2 RUNNING->VERIFYING seq=15 MOVED t2 VERIFYING->FAILED seq=17 MOVED t2 FAILED->CLAIMED seq=18 MOVED t2 CLAIMED->RUNNING seq=19 MOVED t2 RUNNING->VERIFYING seq=20 MOVED t2 VERIFYING->FAILED seq=22`
  - result: **PASS**
- **G11_research_register** — Research mode registers source, hypothesis, experiment, measurement, decision (demo, NOT RUN)
  - command: `python3 -I harness/hack7/core/modes/m3_register.py check harness/hack7/adapters/vault_vision/demos/vv002_register.jsonl && python3 -I harness/hack7/core/modes/m3_register.py chain harness/hack7/adapters/vault_vision/demos/vv002_register.jsonl D-H1`
  - output (tail): `9835a0a31fef26aa7ebcd83f353ae DECISION D-H1 | status=NOT_RUN | reason=Gated: licence decision, training approval, frozen disjoint test manifest and local disk are not all in place; thresholds not yet set by the owner. | measurement_ids= OK chain D-H1 records=5`
  - result: **PASS**
- **G12_graph_justified** — Graph mode justified by a measurement on the real queue (or ruled unnecessary)
  - command: `python3 -I harness/hack7/core/graph/dag.py measure --queue harness/pre_lv5/program/queue.txt`
  - output (tail): `{"tasks": 47, "with_deps": 35, "levels": 11, "max_width": 12, "critical_path_len": 11, "verdict": "dag_justified"}`
  - result: **PASS**
- **G13_smoke_e2e** — Smoke test and one bounded end-to-end run (deterministic) reproducible
  - command: `bash harness/hack7/adapters/vault_vision/tests/test_e2e.sh`
  - output (tail): `ED t2 CLAIMED->RUNNING seq=14 MOVED t2 RUNNING->VERIFYING seq=15 MOVED t2 VERIFYING->DONE seq=17 MOVED t3 NEW->PROPOSED seq=18 MOVED t3 PROPOSED->CLAIMED seq=19 MOVED t3 CLAIMED->RUNNING seq=20 MOVED t3 RUNNING->VERIFYING seq=21 MOVED t3 VERIFYING->DONE seq=23`
  - result: **PASS**
- **G14_council** — M1 council keeps answers independent (hashes logged before synthesis)
  - command: `bash harness/hack7/core/tests/test_council.sh`
  - output (tail): `PASS test_council`
  - result: **PASS**
- **G15_do_not_touch** — The 138 untracked binaries (do-not-touch list) are unchanged
  - command: `python3 -I harness/hack7/adapters/vault_vision/tools/check_donottouch.py .`
  - output (tail): `do-not-touch files intact: 138, changed or missing: 0, skipped: 1`
  - result: **PASS**
- **G16_docs_hash** — Architecture, limits, version and hashes documented
  - command: `test -s harness/hack7/ARCHITECTURE.md && test -s harness/hack7/LIMITATIONS.md && cat harness/hack7/core/VERSION && tail -1 harness/hack7/core/core.sha256`
  - output (tail): `0.1.0 TREE bc927b68a695b6e3dbfb4969a60746ac5acf9c519bbb5f3ef1147aba40bdc8a1`
  - result: **PASS**

## Smoke test and one bounded end-to-end run
- G13 above: `bash harness/hack7/adapters/vault_vision/tests/test_e2e.sh` runs tasks through NEW→PROPOSED→CLAIMED→RUNNING→VERIFYING→DONE with the hash-chained log, and passes.
- Component tests, all PASS: `for t in f8 f9 claims loop council heavy intake suite; do bash harness/hack7/core/tests/test_$t.sh; done` (the last two, intake and suite, were re-run by me at 10:41 after the intake licence bug was fixed).
- How it was built: 9 worker blocks (A1, A2, B1, B2, B3, C, D1, D2, D3) on OpenCode, NVIDIA free (`glm-5.3-flash`) and MiniMax (`M3.1-Flash`); every block verified by me, not trusted from the worker; ledger `harness/hack7/tasks/LEDGER.csv`.

## Rules put into code (VV-006)
Heavy-job guard (one heavy job at a time, 10 GB-free floor, memory floor), voice gate for messages to Vinay, data boundary, two-key verify, provider router, worker supervisor, task suite (`core/suite`), intake register (`core/intake`). All in the core, project-word free.

## Limitations (also `harness/hack7/LIMITATIONS.md`, `LIMITATIONS_WORKER_SECURITY.md`)
- A1–A7 stay a documented GAP in South (decision 1): no agent was invented; one-to-one protocols GAP.
- Workers run with a denylist (`worker_opencode.json`), not a sandbox; `adapters/vault_vision/tools/check_scope.sh` is the compensating check.
- G07 reports 32 warnings (not failures) on existing dev-side references in `level2/`; 0 failures, no dev harness inside `product/`.
- G15 checked 138 files, 1 skipped (not a changed file).
- G12 measured the DAG on the old OCR queue (47 tasks, 11 levels): justified there, not proven for other projects.
- A stray `harness/harness/STATUS.log` from a mistaken launch is left in place (excluded in `check_scope.sh`); nothing deleted.
- Only the pasted M3 demo (VV-002 register, H1/E1/D-H1 NOT RUN) was exercised end to end; no real experiment ran.

## For L1 to know (not edited)
- AGENTS.md conflicts, listed only: it says Vinay is a peer and nothing is reported to him (the packets say to write for him); it says no window passes `-m` (the workers do, named only in `windows.conf`); it says `harness/PASTES.md` is the one live order (the packets are the live order now). AGENTS.md text unchanged.
- `harness/BOSS_NOW.txt` ruling 15 records the freeze lift for `harness/hack7/**`; `harness/PASTES.md` has the ACTIVE Phase 1 block.
- Bodhan: `product/recognizers/bodhan_indic_ocr.py` is now a dev-only stub (the only `product/` change); original moved to `harness/hack7/devonly/bodhan_indic_ocr.py`; evidence in `harness/hack7/evidence/bodhan_devonly/`.
- `harness/pre_lv5/program/state/OCR_PAUSED` file still exists although the pause was lifted by packet VV-005; I did not touch it. No OCR job, training, GPU, download or Sarvam call ran.
- 6 pre-existing test failures in the repo (not caused by this work) are diagnosed; the fixes need approval (ledger VV-L27).
- The Vinay draft says Qwen3-VL is "free for us to sell". That rests on Apache-2.0 metadata; the 4B repo has no LICENSE file. Soften if exactness matters. Draft only, nothing sent.
- Snapshot b6b17a66 intact: G01 PASS, porcelain identical to Phase 0 (241 entries).
