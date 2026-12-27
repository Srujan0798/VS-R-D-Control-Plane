# L0-SOUTH H7-V0.2 Return — 2026-12-27

Contract: `L1-SOUTH-H7-V0.2-2026-12-27`  
Execution workspace: `/Users/srujansai/Desktop/South`  
Return status: **PARTIAL; WS-F BLOCKED by G15**. No local commit was made because the unified acceptance gate did not pass. No push occurred.

## Workstream status

- **WS-A — TESTED.** Harness VC policy, 405-entry explicit manifest, guarded checker, local branch, and checker verification are present. `--check-tracked` passes. Contract acceptance `git ls-files harness/ > 0` is not met because no files were staged or committed while the unified gate is blocked.
- **WS-B — TESTED.** Router adapter and launcher profiles/wiring are present. Adapter suite and local-stub launcher smoke passed. Live hosted inference was not run for this workstream.
- **WS-C — TESTED.** Capability schema/CLI, host adapter registry, verifier, and offline stars intake are present. Registry reports `PARTIAL_SOURCE_LIMITED`; source-vault wording and some capability evidence remain unmeasured. Verified coverage: 30/30 catalogue, 15/15 owner-named tools, 25/25 core/adapter tools.
- **WS-D — TESTED.** F8 log/projection, connected M3 chain, and six-page Markdown export verify. The M3 `RETAIN` decision is backed by the preregistered whole-suite Tier-1 result. WS-F is recorded BLOCKED in the append-only task log.
- **WS-E — TESTED.** Checker discrimination, k=3 Tier-1 and baseline comparison, and negative control pass. Tier-2 local-provider quality remains NOT_MEASURED because provider attempts failed, timed out, or were interrupted; valid Tier-2 rows are empty. The initially observed S5 timing regression and invalid S5-only preregistration remain documented.
- **WS-F — BLOCKED.** Seal, package, docs, tests, and 20 of 21 unified gates pass. G15 reports one missing file from the protected hash-only inventory. No protected file was recreated or changed.

## Git and disk evidence

- Branch: `hack7/v0.2-model-agnostic`.
- `main`: `b6b17a667975507deae2ee209542b49cb1fb0bbc` (unchanged).
- Branch commit SHA: **none**; commit withheld because unified gate is 20/21.
- `git ls-files harness/ | wc -l`: `0`.
- `.git` size: baseline `131852 KiB`; final `131860 KiB`; increase `8 KiB`. No staging occurred.
- `df -h /` baseline: 32 GiB available (contract baseline); final: 27 GiB available. The hard abort floor of 20 GiB was not reached. The 5 GiB sampled free-space difference cannot be attributed solely to this task; known new/rewritten H7 artifact payloads are below the 50 MiB cap (bench_v2 is under 1 MiB; manifest allowlist totals 11,130,907 bytes and includes pre-existing files). Exact APFS net-write attribution is unavailable.
- Current porcelain: 256 entries; Phase-0 baseline 241; delta 15 additions and 0 removals. `porcelain_before.txt` is unchanged.
- Five proposal files exist; `experiments/akshara/` exists; all 10 `.started_BLOCK_*` markers exist; all six G02-pinned files exist. `plugins_table.csv` and historical benchmark inputs were not edited.
- The five pre-existing dirty tracked root/level2 paths remain untouched: `.gitignore`, `level2/engines/local/__init__.py`, `level2/engines/test_registry.py`, `level2/run_engine.py`, and deleted `test_file.txt`.

## Unified gate result and exact command evidence

Command:

```sh
python3 -I harness/hack7/core/gates/run_gate.py --items harness/hack7/adapters/vault_vision/gate_items_v0.2.json --root . --out harness/hack7/evidence/v0.2_2026-12-27
```

Exit `1`; stdout: `FAIL gates failed: G15_do_not_touch` and `OK gate items=21 pass=20 fail=1 evidence=/Users/srujansai/Desktop/South/harness/hack7/evidence/v0.2_2026-12-27`.

The gate run artifact below preserves each exact subcommand, exit code, stdout and stderr. Per-gate stdout tail is included here.

### G01_snapshot — PASS (exit 0)

- Command: `python3 -I -c "import pathlib,subprocess,sys; p=pathlib.Path('harness/hack7_phase0_2026-12-02/snapshot/porcelain_before.txt'); base=set(p.read_text().splitlines()); cur=set(subprocess.check_output(['git','status','--porcelain=v1'],text=True).splitlines()); added=cur-base; removed=base-cur; ok=len(base)==241 and len(cur)==256 and len(added)==15 and len(removed)==0 and all(x[:2]=='??' for x in added); print('PHASE0 entries=%d current=%d added=%d removed=%d' % (len(base),len(cur),len(added),len(removed))); sys.exit(0 if ok else 1)"`
- Stdout tail: `PHASE0 entries=241 current=256 added=15 removed=0`

### G02_plugin_layer — PASS (exit 0)

- Command: `test $(($(wc -l < harness/hack7/adapters/vault_vision/plugins_table.csv)-1)) -eq 30 && python3 -I -c "import json,hashlib;a=json.load(open('harness/hack7/adapters/vault_vision/adapter.json'));pl=a['plugin_layer'];print('plugin files recorded:',len(pl));bad=[k for k,v in pl.items() if isinstance(v,dict) and 'sha256' in v and hashlib.sha256(open(v['path'],'rb').read()).hexdigest()!=v['sha256']];print('changed:',bad);raise SystemExit(1 if bad else 0)"`
- Stdout tail: `changed: []`

### G03_modes_M1_M7 — PASS (exit 0)

- Command: `python3 -I harness/hack7/adapters/vault_vision/tools/check_modes_map.py .`
- Stdout tail: `elements: 19 problems: 0`

### G04_F8_F9 — PASS (exit 0)

- Command: `for t in f8 f9 claims; do bash harness/hack7/core/tests/test_$t.sh || exit 1; done`
- Stdout tail: `PASS claims`

### G05_A1_A7 — PASS (exit 0)

- Command: `python3 -I -c "import json,re,sys; d=json.load(open('harness/hack7/adapters/vault_vision/a1a7_reference.json')); a=d.get('agents',[]); ok=len(a)==7 and all(x.get('one_to_one_protocol')=='GAP' and x.get('archive_path','').startswith('/Users/') and re.fullmatch('[0-9a-f]{64}',x.get('sha256','')) for x in a); print('A1-A7 reference only:',sum(bool(x.get('sha256')) for x in a),'of',len(a)); sys.exit(0 if ok else 1)"`
- Stdout tail: `A1-A7 reference only: 7 of 7`

### G06_P01_P12 — PASS (exit 0)

- Command: `test $(grep -c '^| P' harness/hack7/lineage/INDEX.md) -eq 12 && grep -q QUARANTINE harness/hack7/lineage/INDEX.md && echo INDEX_OK`
- Stdout tail: `INDEX_OK`

### G07_layers — PASS (exit 0)

- Command: `python3 -I harness/hack7/core/gates/check_layers.py --config harness/hack7/adapters/vault_vision/layers.json --root .`
- Stdout tail: `er.py", "pattern": "docs/campaign", "text": "docs/campaign/checkpoints/W4.md and the [B-F-*] tests that mock the OCR."}, {"detail": "dev write pattern 'docs/campaign' found in a product file", "kind": "dev_write", "line": 7, "lines": [7], "path": "level2/unified/run_bodhan.py", "pattern": "docs/campaign", "text": "gated HF repos + no HF token on this Mac. See docs/campaign/BODHAN_BASELINE.md."}]}`

### G08_core_separate — PASS (exit 0)

- Command: `python3 -I harness/hack7/core/tools/check_core_purity.py harness/hack7/core && python3 -I harness/hack7/core/tools/seal_core.py harness/hack7/core --verify`
- Stdout tail: `verify OK (59 files)`

### G09_contracts — PASS (exit 0)

- Command: `for f in harness/hack7/tasks/contracts/*.json; do python3 -I harness/hack7/core/f9_control/validate_contract.py $f || exit 1; done && python3 -I harness/hack7/core/graph/dag.py order harness/hack7/tasks/contracts`
- Stdout tail: `[["BLOCK_A", "BLOCK_B", "BLOCK_C"], ["INTEGRATE"]]`

### G10_loops — PASS (exit 0)

- Command: `bash harness/hack7/core/tests/test_loop.sh`
- Stdout tail: `PASS loop`

### G11_research_register — PASS (exit 0)

- Command: `python3 -I harness/hack7/core/modes/m3_register.py check harness/hack7/adapters/vault_vision/demos/vv002_register.jsonl && python3 -I harness/hack7/core/modes/m3_register.py chain harness/hack7/adapters/vault_vision/demos/vv002_register.jsonl D-H1`
- Stdout tail: `OK chain D-H1 records=5`

### G12_graph_justified — PASS (exit 0)

- Command: `python3 -I harness/hack7/core/graph/dag.py measure --queue harness/pre_lv5/program/queue.txt`
- Stdout tail: `{"tasks": 47, "with_deps": 35, "levels": 11, "max_width": 12, "critical_path_len": 11, "verdict": "dag_justified"}`

### G13_smoke_e2e — PASS (exit 0)

- Command: `bash harness/hack7/adapters/vault_vision/tests/test_e2e.sh`
- Stdout tail: `PASS e2e (dag, contracts, claims, loop retry+recovery, event log, council, register, gate)`

### G14_council — PASS (exit 0)

- Command: `bash harness/hack7/core/tests/test_council.sh`
- Stdout tail: `PASS test_council`

### G15_do_not_touch — FAIL (exit 1)

- Command: `python3 -I harness/hack7/adapters/vault_vision/tools/check_donottouch.py .`
- Stdout tail: `do-not-touch files intact: 137, changed or missing: 1, skipped: 1`

### G16_docs_hash — PASS (exit 0)

- Command: `test -s harness/hack7/ARCHITECTURE.md && test -s harness/hack7/LIMITATIONS.md && cat harness/hack7/core/VERSION && tail -1 harness/hack7/core/core.sha256`
- Stdout tail: `TREE 50390611bb68eb39187b2222be4a9345ae9f51947458890b3cec12466929e238`

### G17_harness_vc — PASS (exit 0)

- Command: `python3 -I harness/hack7/adapters/vault_vision/tools/check_harness_vc.py --check-tracked`
- Stdout tail: `PASS: staged_paths=0 staged_blobs_scanned=0 manifest_files_checked=406`

### G18_adapter_launchers_stub — PASS (exit 0)

- Command: `bash harness/hack7/core/tests/test_harness_adapter.sh && python3 -I -c "from pathlib import Path; w=Path('harness/hack7/run_worker.sh').read_text(); b=Path('harness/hack7/run_block.sh').read_text(); q=Path('harness/hack7/queue_runner.sh').read_text(); assert 'core/router/harness_adapter.py' in w and 'core/router/harness_adapter.py' in b and 'run_block.sh' in q; print('PASS launcher references run_worker run_block queue_runner')" && python3 - <<'PYSMOKE'
import json, subprocess, tempfile
from pathlib import Path
with tempfile.TemporaryDirectory(prefix='hack7-local-stub-') as td:
    root=Path(td); config=root/'providers.json'
    config.write_text(json.dumps({'providers':[{'id':'local_stub','cmd':"printf 'LOCAL_STUB_OK\\n'",'max_concurrent':1,'budget_calls':1,'fallback_to':None}],'hang_seconds':10,'cooldown_s':1}))
    p=subprocess.run(['python3','harness/hack7/core/router/harness_adapter.py','--config',str(config),'--state',str(root/'state.json'),'--prompt','smoke','--workdir',str(Path.cwd()),'--event-log',str(root/'events.jsonl')],text=True,capture_output=True)
    assert p.returncode==0 and 'LOCAL_STUB_OK' in p.stdout, (p.returncode,p.stdout,p.stderr)
    print('PASS local_stub isolated /tmp smoke')
PYSMOKE`
- Stdout tail: `PASS local_stub isolated /tmp smoke`

### G19_capability_intake — PASS (exit 0)

- Command: `python3 -I harness/hack7/adapters/vault_vision/tools/verify_capability_registry.py && python3 -I harness/hack7/core/intake/intake_register.py check harness/hack7/state/intake_register.jsonl`
- Stdout tail: `OK 20 records`

### G20_state_decision_graph — PASS (exit 0)

- Command: `python3 -I harness/hack7/core/f8_state/event_log.py verify harness/hack7/state/event_log.jsonl && python3 -I -c "import json,subprocess; actual=json.loads(subprocess.check_output(['python3','-I','harness/hack7/core/f8_state/event_log.py','project','harness/hack7/state/event_log.jsonl'],text=True)); expected=json.load(open('harness/hack7/state/projection.json')); assert actual==expected; print('PASS projection consistency')" && python3 -I harness/hack7/core/modes/m3_register.py check harness/hack7/state/m3_decision_graph.jsonl && python3 -I harness/hack7/core/modes/m3_register.py chain harness/hack7/state/m3_decision_graph.jsonl ws-e-core-0.2.0-retain && python3 -I harness/hack7/adapters/vault_vision/tools/export_decision_graph_md.py --check`
- Stdout tail: `OK 6 deterministic Markdown pages`

### G21_bench_discrimination — PASS (exit 0)

- Command: `python3 - <<'PYBENCH'
import json, os, shutil, subprocess, tempfile
from pathlib import Path
repo=Path.cwd()
with tempfile.TemporaryDirectory(prefix='hack7-g21-') as td:
    root=Path(td); bench=root/'harness/hack7/bench_v2'; bench.mkdir(parents=True)
    source=repo/'harness/hack7/bench_v2'
    for name in ('checker.py','checker_fixtures.json','check_discrimination.py','checker_case_matrix.py','run_model_bench.py'):
        shutil.copy2(source/name,bench/name)
    checks=root/'harness/bench/check'; cases=checks/'cases'; cases.mkdir(parents=True)
    shutil.copytree(repo/'harness/bench/check/cases',cases,dirs_exist_ok=True)
    for name in ('_lib.sh',*[f'T{i}.sh' for i in range(1,11)]): shutil.copy2(repo/'harness/bench/check'/name,checks/name)
    os.symlink(repo/'harness/bench/fixtures',root/'harness/bench/fixtures',target_is_directory=True)
    (bench/'results').mkdir(); (bench/'results_valid.jsonl').write_bytes(b'')
    for command in ([ 'python3',str(bench/'check_discrimination.py') ],[ 'python3',str(bench/'checker_case_matrix.py') ],[ 'python3',str(bench/'run_model_bench.py'),'--negative-control' ]):
        result=subprocess.run(command,cwd=root,text=True,capture_output=True)
        print(result.stdout.strip().splitlines()[0] if result.stdout.strip() else '')
        if result.returncode: raise SystemExit(result.returncode)
    matrix=json.loads((bench/'results/checker_case_matrix.json').read_text())
    invalid=(bench/'results_invalid.jsonl').read_text()
    assert matrix['pass_count']==20 and matrix['fail_count']==0 and matrix['expected_good_passes']==10 and matrix['expected_bad_rejections']==10
    assert (bench/'results_valid.jsonl').read_bytes()==b'' and 'synthetic_429' in invalid and 'INVALID' in invalid
    print('PASS negative control valid_unchanged=true synthetic_invalid=true')
run=subprocess.run(['python3','-I','harness/hack7/core/suite/task_suite.py','compare','--old','harness/hack7/bench_v2/results/tier1_v012.json','--new','harness/hack7/bench_v2/results/core_suite_v0.2_k3.json'],cwd=repo,text=True,capture_output=True)
print(run.stdout.strip())
assert run.returncode==0 and 'regressions=0' in run.stdout
record=json.loads((repo/'harness/hack7/bench_v2/results/core_suite_v0.2_k3.json').read_text())
assert record['core_version']=='0.2.0' and record['pass_pow_k_all'] is True
print('PASS Tier-1 core_version=0.2.0 pass_pow_k_all=true')
PYBENCH`
- Stdout tail: `PASS Tier-1 core_version=0.2.0 pass_pow_k_all=true`

G15 exact failure: `MISSING docs/canon/_build/EXPERIMENTS/RUN_X04-E13_files/lm_final.pt`; `do-not-touch files intact: 137, changed or missing: 1, skipped: 1`. The hash-only TSV describes it as `heavy_not_copied`; the checker expects a readable file. The old `harness/hack7/evidence/GATE_EVIDENCE.md` records a historical G15 pass, but that does not establish present-day file integrity. Restoring the missing 13,352,915-byte binary would violate the no-touch/no-download boundary, so the failure remains explicit.

## Workstream command evidence

Exact commands and output tails for the unified G01–G21 run are embedded above and in `harness/hack7/evidence/v0.2_2026-12-27/gate_run.json`.

Additional final commands run by L0:

- `python3 -I harness/hack7/adapters/vault_vision/tools/check_harness_vc.py --check-tracked` → exit 0, `PASS: staged_paths=0 staged_blobs_scanned=0 manifest_files_checked=406`.
- `python3 -I harness/hack7/core/tools/check_core_purity.py harness/hack7/core` → exit 0, `purity OK (9 words, 59 files)`.
- `python3 -I harness/hack7/core/tools/seal_core.py --verify harness/hack7/core` → exit 0, `verify OK (59 files)`.
- `python3 -I harness/hack7/core/f8_state/event_log.py verify harness/hack7/state/event_log.jsonl` → exit 0, `OK 53 events`.
- `python3 -I harness/hack7/core/modes/m3_register.py check harness/hack7/state/m3_decision_graph.jsonl` → exit 0, `OK check 7 records`.
- `python3 -I harness/hack7/adapters/vault_vision/tools/export_decision_graph_md.py --check` → exit 0, `OK 6 deterministic Markdown pages`.
- `python3 -I harness/hack7/adapters/vault_vision/tools/check_donottouch.py .` → exit 1, as detailed above.
- `python3 -I harness/hack7/core/tools/package_core.py harness/hack7/core harness/hack7/dist` → exit 0, `packaged hack7-core-0.2.0.tar.gz (60 files) + sidecar`.

Worker-reported WS-A–WS-E implementation/test commands and exact outputs are preserved in the actual worker dispatch records listed below; all workstream artifacts are in the paths listed under Artifacts. A fresh run of all 27+ core shell tests had already completed with `failed=0` before the final documentation/gate-only changes.

## Artifacts and fingerprints

| Artifact | Bytes | SHA-256 / TREE |
|---|---:|---|
| `harness/hack7/dist/hack7-core-0.2.0.tar.gz` | 78,417 | `2cd7395c8cfc2950b4992299055bfbc17bcaf461d9a7b497b9a50dd9286c4002` |
| `harness/hack7/dist/hack7-core-0.2.0.tar.gz.sha256` | 90 | `4eb541cd215f8d8ffc8037fe1f34830005ef109e5aedc487064810d45bed0b4b` |
| `harness/hack7/core/core.sha256` | 5,726 | `45adbae8ab3f5e445112ba06a0f891e3624e627db96d485015f79dd30cdfe4ae`; TREE `50390611bb68eb39187b2222be4a9345ae9f51947458890b3cec12466929e238` |
| `harness/hack7/adapters/vault_vision/capability_registry.json` | 90,085 | `36c0ce06019bf893519c4ecec77db243968bc78ab1b71ffdae5ab89cc1d8c499` |
| `harness/hack7/state/event_log.jsonl` | 17,028 | `a67413857999231e70b9f9c18608ae2c70010ce8e6fbbf211a55219a070d77e5` |
| `harness/hack7/state/m3_decision_graph.jsonl` | 4,175 | `82947ddae7a131abb4e9dd5c69bcacb21e8814b4fd6e5823cf40dabefadfea90` |
| `harness/hack7/bench_v2/BENCHMARK_REPORT_2026-12-27.md` | 6,555 | `5225a4db295c4c4c73e24049827007d5a4d161bb904c0583a9fe0bd8f0a81aed` |
| `harness/hack7/evidence/v0.2_2026-12-27/gate_run.json` | 21,520 | `d6374ff29582acb0abb7fa6d696de57a23d650205e9034cec538b35801223bf2` |
| `harness/hack7/vc/harness_track_manifest.json` | 88,476 | `b01eca72fd4b6cdc8bc2e33cadb5e40ad1e3361e8ae57cae081eedbc216be11c` |

Versions are `harness/hack7/VERSION=0.2.0`, `harness/hack7/core/VERSION=0.2.0`, adapter fields `adapter_version=0.2.0`, `core_version_tested=0.2.0`. Historical integrity checks: invalid benchmark SHA `4a28a31b21eced0d22272195c628d1ee00c41d9d7496429e906efd6b74035311`; historical `results.csv` SHA `f6c0d5c21fff005a44632e0bca943e2b7c90cab7024b9dbc733c1c1528791773`; core archives 0.1.0, 0.1.1, 0.1.2 remain present with SHA-256 `0e0b34387b1b7f9dc2f458562725756452f015a392eaf540e3ae103844ac2b56`, `3369c53e989b72fddcbdf33050bd61f361baff1d3f78a1b6fbf05d5b4c6af63b`, and `d12825a7fa95f3b49e66f1fc66019a7c226a1f448cef93af1e2968937bf87e5e` respectively.

## Worker roster

All listed workers used admitted runtime `codex`, model `gpt-6-luna`. These are real Orca dispatch/task IDs; no synthetic roster entries are included.

| Dispatch | Task | Work | Status / evidence |
|---|---|---|---|
| `ctx_37b4a5a1554e` | `task_6a44b615cfd6` | WS-A VC artifacts | succeeded; `harness/hack7/vc/` and checker |
| `ctx_ed637081c0ce` | `task_d9fa0ade0bec` | WS-A checker correction | succeeded; checker/manifest |
| `ctx_80ee62c6ed13` | `task_620550dda66e` | WS-A manifest allowlist | succeeded; checker |
| `ctx_8c00577a78ec` | `task_b7c4c045d2f3` | WS-B adapter/test | succeeded; adapter and test paths |
| `ctx_9f6c42a212b0` | `task_f7b8d7704772` | WS-B provider profiles/launchers | succeeded; providers and launchers |
| `ctx_fa1a279013fe` | `task_6c60e8e74734` | WS-B temp-path smoke | succeeded; `run_worker.sh` |
| `ctx_89b7c984543f` | `task_c1505eed8b14` | WS-C core registry | succeeded; schema/CLI/test/skill guard |
| `ctx_334e0b082398` | `task_def67fe26b8f` | WS-C stars intake | succeeded; intake/evolution paths |
| `ctx_3d280b201e60` | `task_fd2248f3d0d6` | WS-C adapter registry | succeeded; registry/verifier |
| `ctx_de42ab7245c1` | `task_ff01be823aaa` | WS-C coverage expansion | succeeded; 25 core-adapter tools verified |
| `ctx_bfa485d95ece` | `task_0abbd05962f7` | WS-D event/M3/export | succeeded; event log, M3, graph_md |
| `ctx_aeebd135b908` | `task_2772e6843253` | WS-D preregistered M3 chain | succeeded after usage-limit continuation; M3 chain |
| `ctx_1cb15fddc5d4` | `task_0675fa6a4f5c` | WS-E benchmark v2 | succeeded; bench_v2 |
| `ctx_d9eda2f51d6e` | `task_036fdf8b0cf9` | WS-E valid run/report | succeeded; benchmark report/results |
| `ctx_f1bb9536d828` | `task_d9879743c86a` | WS-F docs/gate definition | succeeded; gate items/docs |

## Known limits and handoff

- G15 has one missing protected binary (`docs/canon/_build/EXPERIMENTS/RUN_X04-E13_files/lm_final.pt`), so `changed or missing` is 1, not 0. This is the sole unified gate failure.
- No `hack7/v0.2-model-agnostic` commit SHA exists; the working tree remains unstaged. `main` is unchanged.
- Tier-2 live provider quality remains NOT_MEASURED. Capability evidence is PARTIAL_SOURCE_LIMITED. G01 records 15 current porcelain additions vs Phase-0 and zero removals. Other documented limits remain in `harness/hack7/LIMITATIONS.md`.
- No external stakeholders were contacted. No push, training, GPU, download, or protected-path mutation occurred.
