# VS-RDCP Ultimate Evolution — Execution 05

Date: 2026-12-24. Component: content-addressed active-order pointer discovery and Context Assembly source-path integrity. Status: IMPLEMENTED and TESTED. Not INDEPENDENTLY_VERIFIED. Not ACCEPTED. Not RUNNING.

**This is the second run of this order.** The first run wrote the implementation on 2026-12-23 between 22:17 and 22:21 IST and reported at 22:25 IST against an active order of 185,441 bytes whose pointer sentence sat at line 1022. The active order has been rewritten again since. This run wrote **no code**. It read the implementation in full, re-ran every suite against the current order, measured the live source-path inventory, emitted five fresh artifacts under new names so the first run's artifacts stay intact, and moved the first run's report aside with a pointer. Execution 06 was not started.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | `scripts/raw_census.py`, `scripts/context_assembly.py`, `scripts/test_raw_census.py` and `scripts/test_execution_05.py` carry the content-addressed pointer and the source-path resolver. All four were written by the first run of this order. **This run changed none of them.** |
| TESTED | Five suites were run from `scripts/` in this run: 78 tests, 0 failures, 0 errors. |
| VERIFIED | SHA-256 and byte measurements taken in this run, or read directly from a named file in this run. |
| INDEPENDENTLY_VERIFIED | Not granted. This run did not write the code, and it read the code and re-ran the tests, which is a cross-session re-check inside the same execution chain and not an independent review. No reviewer outside that chain has read the code, the tests or this report. |
| RUNNING | Nothing in this slice is a process. The census is a library plus a one-shot command. |
| ACCEPTED | Not granted. A measurement is not owner acceptance, clinical acceptance or a release. |

Execution 01 remains `06_reports/2026-12-18_ULTIMATE_EVOLUTION_EXECUTION_01.md`, 32,466 bytes, SHA-256 `7b1b476bc11a3a12082cd7e15839708b8e1c3a32c58e087af7e14baecf745130`. Execution 02 remains `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_02.md`, 21,816 bytes, SHA-256 `39500574934cd39e4116ba4e9fd6da39b7d73097b8bc2f23be6d72b829060f94`. Execution 03 remains `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_03.md`, 22,358 bytes, SHA-256 `e3b68f80418545068cd313067f7b172988553de07be52fa0505aa2e57bdfe2df`. Execution 04 remains `06_reports/2026-12-21_ULTIMATE_EVOLUTION_EXECUTION_04.md`, 37,627 bytes, SHA-256 `33da2dd9da0d710de228b9cd419984cab272eadb1c5a999267f03a9a19406ca3`. All four were re-hashed in this run and are unchanged. The first run of Execution 05 is preserved byte-identical at `06_reports/2026-12-23_ULTIMATE_EVOLUTION_EXECUTION_05_RUN1_SUPERSEDED_2026-12-24.md`, 25,255 bytes, SHA-256 `ffeb95200769b89b225ac4eb26ac14ec5e9d177b7959ef22fd9c6ee6702a98c9`.

This run did not message an agent, did not contact Vinay, Nilesh or Harshil, did not edit `raw.md`, `raw_refined.md`, `L2_ACTIVE_ORDER.md`, `OWNER_INSTRUCTION_REGISTER.md`, `portfolio_state.yaml`, `project_registry.yaml`, `TASK_CHECKPOINT_STORE.json`, the claim log, the source archive, the Hack7 gate, medical pages, crops, masks, OCR text or attachments, did not start RAG-RL, Vault Vision, OCR, Theme A, Theme B, MediaCell or the medical lane, did not check a Hack7 box, and dispatched nothing.

## 1. Fresh baseline and source sizes

Measured 2026-12-24 between 01:26 and 01:50 IST, before the artifact emit and before the final hash comparison.

| Path | Bytes | SHA-256 | Reading |
|---|---:|---|---|
| `raw.md` | 7,553,796 | `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595` | Read-only source. Unchanged. **This is the same file Execution 04 measured**, so the Execution 04 record census still describes the source. |
| `raw_refined.md` | 334,535 | `a472d8c1dee790f2afa5089da2acf2c7836f913449ab4ddcd6fbc405f52bb482` | Hashed only. Treated as synthesis. Body not opened. |
| `01_portfolio/L2_ACTIVE_ORDER.md` | 187,983 | `b90b9583cf041a4a24e52d82b20cd19a501a0e9a50a50c67ffaa135ccb56b2de` | 1,273 lines. mtime 2026-12-24 01:19:12. Its own line 3 reads `Updated 24 Dec 2026 01:25 IST` and its §0d is headed `24 Dec 2026 01:20 IST`. **Not the file either earlier run measured.** Unchanged by this run. |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | 6,576 | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` | Unchanged. |
| `01_portfolio/portfolio_state.yaml` | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | Unchanged. |
| `04_dispatch/TASK_CHECKPOINT_STORE.json` | 53,837 | `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3` | Hashed only. Contents not loaded. |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | Eight historical lines. Not appended. Not rewritten. |
| `scripts/evidence_claims.py` | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` | Reused. Not edited. Re-tested this run. |
| `scripts/execution_gate.py` | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | Not edited. Not run. |
| `scripts/l2_owner_index/parse_raw.py` | 4,236 | `06104b3c088dcbbe6b92d31998d3d93fc60f85c23b318d672bf7b29f6d587307` | Rule reused by `raw_census`. Hashed, not opened in this run. Not modified. |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | 14 open boxes, 0 checked, measured this run through the assembled statement. Not edited. |
| `00_SOURCE_VAULT/00_INDEX.md` | 16,180 | `5f2b13282c75e58dd1d8cb8c83bfab7e63b6074a28711d6799f1fed7176c5ea8` | The only relocation authority consulted. |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00_GOVERNING_FINAL_OPERATING_CONTRACT.md` | 8,891 | `3d13ea9ad1824ef6458d8ac9878af25b0fbf411977d61162ad2a95846d1dac7b` | Read in full. |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` | 9,062 | `269b90fe6f577edfe2d41afd49519c6d9f5fafa32837b214f96cea40759ac508` | Read in full. |
| `scripts/raw_census.py` | 44,252 | `60a0cf4d191d01ef98bad8b81839df2b5b97d30e9fc0461b95097806c4ea2202` | Read in full. Matches the first run's recorded post-change hash. |
| `scripts/context_assembly.py` | 40,685 | `0d230f3fa2da945c7e464be888d39194354406d4c9a8f6945adec031402ac686` | Read in full. Matches the first run's recorded post-change hash. |
| `scripts/test_raw_census.py` | 18,323 | `e75c767181741dab52982f3eb2b9ad2a7f7454adf94eb22b8ba3d99b7befdb01` | Executed, not read in full. Matches the first run's recorded post-change hash. |
| `scripts/test_execution_05.py` | 10,047 | `f297d98f2387fc5a6875f0bcb2ca61b8ba49b4b2a4490ec90341fd3565346653` | Read in full. Executed. |
| `scripts/test_context_assembly.py` | 15,798 | `521f71131715a235a1bbda0cc9c87db946f249f0c5c6d311ce3b44fed436865b` | Executed, not read in full. Unchanged. |
| `scripts/test_execution_04.py` | 21,268 | `41e8f4fdd6f171b7a732d7f91978bc3478d48607b4a4f564a2b7001d1dc441a6` | Executed, not read in full. Unchanged. |
| `scripts/test_evidence_claims.py` | 6,574 | `e927a26a01793fe208aac2bef76869e51fd53ddfe8ded97adf60c631b7e90238` | Executed, not read in full. Unchanged. |

The three Execution 03 artifacts are untouched at 6,243 / 6,832 / 3,763 bytes with their original hashes. The five Execution 04 artifacts and the five first-run Execution 05 artifacts are untouched; §8 lists them.

**The first run's recorded post-change hashes match the live files exactly.** `raw_census.py` 44,252 / `60a0cf4d…`, `context_assembly.py` 40,685 / `0d230f3f…`, `test_raw_census.py` 18,323 / `e75c7671…`. No code has changed since 2026-12-23 22:21 IST.

A byte MATCH against the claim log is a measurement. It is not acceptance.

## 2. Exact files inspected

Read in full for this run:

- `01_portfolio/L2_ACTIVE_ORDER.md`, all 1,273 lines, in ten overlapping passes. This is the file the order requires to be read before anything else, and it was read before any code, test or artifact was touched.
- `06_reports/2026-12-18_ULTIMATE_EVOLUTION_EXECUTION_01.md`, all 370 lines.
- `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_02.md`, all 261 lines.
- `06_reports/2026-12-19_ULTIMATE_EVOLUTION_EXECUTION_03.md`, all 226 lines. Execution 04 recorded this file as 222 lines; the measured count in this run is 226, and the file's bytes and hash are unchanged from what Execution 04 measured.
- `06_reports/2026-12-21_ULTIMATE_EVOLUTION_EXECUTION_04.md`, all 363 lines.
- `06_reports/2026-12-23_ULTIMATE_EVOLUTION_EXECUTION_05_RUN1_SUPERSEDED_2026-12-24.md`, all 267 lines, read at its original path before it was moved aside.
- `scripts/raw_census.py`, whole file, 1,174 lines.
- `scripts/context_assembly.py`, whole file, 1,049 lines.
- `scripts/test_execution_05.py`, whole file, 222 lines.
- `scripts/evidence_claims.py`, whole file, 295 lines.
- `00_SOURCE_VAULT/00_INDEX.md`, whole file, 163 lines.
- `00_governance/CURRENT_PROTOCOLS_2026-12-23/00_GOVERNING_FINAL_OPERATING_CONTRACT.md`, whole file.
- `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md`, whole file.

Executed but not read in full: `scripts/test_raw_census.py`, `scripts/test_context_assembly.py`, `scripts/test_execution_04.py`, `scripts/test_evidence_claims.py`.

Hashed and not opened: `raw_refined.md`, `04_dispatch/TASK_CHECKPOINT_STORE.json`, `01_portfolio/portfolio_state.yaml`, `scripts/execution_gate.py`, `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md`, `06_eval/evidence_claims/claims.jsonl`, `scripts/l2_owner_index/parse_raw.py`.

Listed by directory listing only: `05_returns/zee/` and `_archive_2026-12-23/`, to establish whether one claim-log path still exists anywhere in the control plane.

Medical pages, crops, masks, OCR text and prescription attachments were not opened. No A or S record body was read into any output. The withheld order range was not read; see §5.

## 3. Implementation details: the pointer repair as it stands

`raw_census.locate_pointer_claim(order_text)` replaces the fixed line index. It splits the order into lines, applies the **existing** `POINTER_RE` to every line, and records the matched line numbers:

- exactly one match → that line is handed to the unchanged `parse_pointer_claim`, and the claim carries `line_number`, `pointer_candidates`, `malformed_candidates` and `discovery: "content_addressed"`;
- more than one match → `parse_status: "ambiguous"`, `line_number: null`, `claimed: null`, and every candidate line is reported;
- no strict match but a pointer-like line exists → `parse_status: "unparsed"`, with the malformed candidate lines reported and no claim produced;
- no pointer at all → `parse_status: "unparsed"`, `line_number: null`.

`POINTER_CANDIDATE_RE` is a loose detector only. It classifies a candidate line; it never produces a claim.

`live_outputs` now calls `locate_pointer_claim` instead of reading a constant line, and passes the resulting claim into `census_text` as a prior claim. `parse_pointer_claim` still parses one supplied line and still takes an optional `line_number`. `compare_claim` is untouched: it still returns `UNRESOLVED` for any claim that is not `parsed`, still sets `forced_agreement: false` and `sources_edited: false` on every path, and still marks a field `DISAGREES` whenever claimed and measured differ. No comparison was weakened, and no mismatch is resolved by choosing a line.

**Limit of this verification.** `scripts/` is not tracked by git in this repository (`git ls-files` returns nothing for these files) and no pre-Execution-05 copy exists on disk, so no byte-level diff against the previous version of `raw_census.py` is possible here. The unchanged behaviour of `parse_pointer_claim` and `compare_claim` is established by three things instead: the full read of the current source in this run, the first run's recorded before/after hashes, and the passing regression suites that exercise both functions.

## 4. Live pointer result, and the drift the repair now follows

Live measurement against the current order, taken in this run:

| Field | Value |
|---|---|
| `discovery` | `content_addressed` |
| `parse_status` | `parsed` |
| `line_number` | **1055** |
| `pointer_candidates` | `[1055]` |
| `malformed_candidates` | `[]` |

The discovered line reads: `Raw owner memory was append-only updated through `O-1052`: 1,052 O + 1,098 A + 18 S = 2,168 entries, 7,305,892 bytes, SHA-256 `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a`; the old 7,288,637-byte prefix remains unchanged.`

The sentence has now moved four times: 712 → 849 → 936 → 1022 → 1055. The first run saw it at 1022. This run sees it at 1055. **A fixed line index would have failed on every one of those moves; the content-addressed scan followed all of them.**

The claim compares as `DISAGREES`, which is the drift signal working from the right line:

| Field | Claimed | Measured | Status |
|---|---|---|---|
| `total` | 2,168 | 2,268 | DISAGREES |
| `O_count` | 1,052 | 1,152 | DISAGREES |
| `O_last_id` | `O-1052` | `O-1152` | DISAGREES |
| `A_count` | 1,098 | 1,098 | AGREES |
| `S_count` | 18 | 18 | AGREES |
| `byte_size` | 7,305,892 | 7,553,796 | DISAGREES |
| `sha256` | `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a` | `b18a59d1f6e1f28b74433755f6557fce7eee2e96c448d3ed329f1a2ad9ee4595` | DISAGREES |

`o_ids_after_claimed_last_count` is 100. `forced_agreement` is false and `sources_edited` is false.

**The strongest single piece of evidence in this run.** The first run's census artifact and this run's census artifact were diffed field by field. They are identical in every field except one:

```text
$.prior_claims[1].line_number
   run 1: 1022
   run 2: 1055
```

Same source file, same 2,268 records, same fence audit, same temporal coverage, same lookups, same citation rows. The only thing that changed between the two runs is the line the pointer was found on — which is exactly the thing the repair was supposed to make dynamic, and exactly the thing a constant would have got wrong.

## 5. Source-path inventory for `build_live_request`

`build_live_request` classifies every source through `resolve_source_path` before reading it. Live result:

| Ordered path | Status | Resolved | Bytes | Archive used |
|---|---|---|---:|---|
| `01_portfolio/L2_ACTIVE_ORDER.md` | PRESENT | ordered path | 187,983 | false |
| `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | **BLOCKED** | none | — | false |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | PRESENT | ordered path | 6,576 | false |
| `raw.md` | PRESENT | ordered path | 7,553,796 | false |
| `scripts/execution_gate.py` | PRESENT | ordered path | 6,768 | false |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | PRESENT | ordered path | 1,404 | false |
| `01_portfolio/portfolio_state.yaml` | PRESENT | ordered path | 13,734 | false |
| `06_reports/2026-12-18_NIGHT_SEND_PACK.md` | EXPECTED_ABSENT | none | — | false |

The concerns file is absent at the ordered path. `authoritative_relocation` consults `00_SOURCE_VAULT/00_INDEX.md` only, finds no line naming that filename, and returns `NO_MAPPING`, so the row is `BLOCKED` with the reason `ordered path absent and the source-vault index names no usable relocation; archive copies are not read`. The archive copy is **not** read. The assembled request carries an `owner-concerns-source-blocked` statement with `status: MISSING`, `not_current_truth: true` and `text: null`. This is the ordered behaviour: no silent fallback to synthesis or archive content.

The 18 Dec night pack is absent, and `build_live_request` raises rather than inventing a status if it ever appears, so `EXPECTED_ABSENT` is a live invariant, not an assumption.

**Anchored order slices.** All six anchors resolved by content in this run:

| Record | Anchor | Lines | State |
|---|---|---|---|
| `pointer-entry-count` | `POINTER_RE` | 1055 | LOCATED |
| `pointer-pause-19` | `only RAG-RL and Vault Vision stay paused` | 1041 | LOCATED |
| `pointer-how-l2` | `^## How L2 works` | 390–392 | LOCATED |
| `pointer-pause-1620` | `^## Current execution and evidence integrity, 18 Dec 2026 16:20 IST` | 1039 | LOCATED |
| `vinay-2205` | `let me know any blockers` | 1059 | LOCATED |
| `no-agent-send` | `No agent sends` | 417 | LOCATED |

**Anchor uniqueness, measured in this run.** Five of the six anchors match exactly one line in the current order. `No agent sends` matches **24 lines** (417, 491, 553, 585, 649, 679, 701, 720, 733, 746, 751, 760 and twelve more). `_anchored_slice` takes the **first match in file order**, so `no-agent-send` cites line 417, a historical sentence, and that sentence is what the omission check uses as `dispatch_text`. The chosen line is stored in provenance, so the choice is visible, but the record can cite an older sentence than the newest one. This was flagged as a general limitation by the first run; this run measured it.

**Coordinate-addressed slices outside the order.** Four reads in `build_live_request` are still line-addressed against files that are not the active order. All four were checked in this run and all four still land on their intended content:

| Read | Current content |
|---|---|
| `OWNER_INSTRUCTION_REGISTER.md` line 21 | `- **raw.md is verbatim and append-only.** Every owner message preserved exactly, no dedup, agent text never presented as his. raw_refined.md is the index; standing orders are the codified rules. (raw.md header; SO 154)` |
| `scripts/execution_gate.py` line 19 | `PAUSED_OR_HELD_LANES = {"rag_rl", "vault_vision", "p05_second_brain"}` |
| `01_portfolio/portfolio_state.yaml` line 41 | `rag_rl: reviewed-core-0.1.0-independent-adapter-adopted` |
| `raw.md` lines 5–8 | the Part I / Part II / Part III entry counts of the preamble |

None of the four is stale today. They remain coordinate-addressed, so they can go stale if those files are edited; that is a known property, not a defect found in this run.

**One coordinate is knowingly stale and was not repaired.** `pointer-medical-tail-withheld` still carries `line_start: 720`, `line_end: 738` with `line_range_verified: false`. That range was recorded against an earlier revision of the active order, and the order has been rewritten since, so the coordinate almost certainly no longer points at the identity-field sections it was written for. Re-anchoring it means locating those sections by content, which means reading content this order puts out of bounds. The record's text is `null` and it is `PRESENT_WITHHELD`, so nothing leaks; what is wrong is the coordinate. Repairing it is an owner decision, not an agent guess.

## 6. Tests and actual execution results

All commands run from `scripts/`, Python 3.15.2 (main, Oct 25 2026, 16:57:51) [Clang 21.0.0 (clang-2100.3.34.2)]. No package was installed.

| Command | Tests | Time | Result | Exit |
|---|---:|---:|---|---:|
| `python3 test_execution_05.py` | 12 | 0.040s | OK | 0 |
| `python3 test_raw_census.py` | 13 | 21.189s | OK | 0 |
| `python3 test_context_assembly.py` | 14 | 0.001s | OK | 0 |
| `python3 test_execution_04.py` | 28 | 12.837s | OK | 0 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 |

**78 tests, 0 failures, 0 errors.** `test_raw_census.py` exited 1 with one failure in Execution 04 and exits 0 now; the pointer repair fixed it by following the content, not by weakening the assertion. The first run's `test_execution_05.py` also loads and executes the Execution 01/02 Context Assembly suite (14 tests) and the Execution 03 synthetic census suite (12 tests) inside its own run, so those regressions are executed, not asserted by comment.

Coverage of the ordered test list, from `scripts/test_execution_05.py` and the live runs:

| Ordered case | Where it is covered | Result |
|---|---|---|
| Pointer moved across multiple lines | `test_pointer_is_found_after_moving_across_lines` (lines 3 and 37) | OK |
| Pointer missing | `test_missing_pointer_stays_unresolved` | OK |
| Multiple pointer matches | `test_multiple_pointer_matches_are_ambiguous` | OK |
| Pointer text changed | `test_pointer_text_changed_is_evidence_sensitive` | OK |
| Comparison remains evidence-sensitive | same test, plus `test_malformed_pointer_candidate_is_reported_not_parsed` | OK |
| Context Assembly reports missing sources | `test_missing_source_is_reported_and_stays_blocked` (live) | OK |
| Authoritative relocation only when supported | `test_authoritative_relocation_only_when_index_supports_it` | OK |
| Stale paths do not silently resolve | `test_archive_copy_does_not_silently_resolve` | OK |
| No source mutation | `test_live_request_does_not_mutate_sources`, plus §8 | OK |
| Execution 01–04 suites intact | `test_prior_execution_suites_still_pass`, plus the four live suite runs | OK |
| Pointer found live by content | `test_live_pointer_is_located_by_content` | OK |

Not run: `execution_gate.py`, `test_acceptance_gates_g0_g10.py`, `audit_source_chain.py`, the remaining `l2_owner_index` scripts, South `run_gate.py`, medical verifiers, OCR, and any dispatch.

## 7. Live samples

Artifacts emitted in this run, all under `06_eval/raw_census/`, all written through `write_public_json`, all `body_included: false`. Names carry `_e05_r2` so the first run's `*_e05.json` artifacts stay byte-intact.

| Path | Bytes | SHA-256 |
|---|---:|---|
| `live_census_e05_r2.json` | 8,970 | `ed7466b95ffc39dec7b57490c37036e01ecd9cd79d7b761b20d9b1c3afe09e4b` |
| `live_lookups_e05_r2.json` | 12,196 | `47dd8bf1f293926921cecfada8cffa4c02230bd2a86f3a81017382f33d846df6` |
| `live_citation_sample_e05_r2.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `live_temporal_coverage_e05_r2.json` | 4,536 | `916c99aab2e2b3dba6e7b24b9e7495c57a958197055a518efb5d1438708557f5` |
| `live_provenance_e05_r2.json` | 4,036 | `a0f1322f4befaa9a8e5ff7516d6933ae09f64086c826fd2d1ce3d9bef13fc83e` |

The lookups, citation and temporal artifacts are byte-identical to both the first run's and Execution 04's, which is the expected result for a deterministic writer against an unchanged source. Only the census and the provenance changed, because the census records the discovered pointer line and the provenance records the active-order hash.

**Census.** Source `raw.md` `b18a59d1…` at 7,553,796 bytes, 91,192 lines. **1,152 O + 1,098 A + 18 S = 2,268 strict records**, 2,268 unique ids, 0 gaps, 0 duplicate ids, 0 malformed O/A/S headings, `entry_count_definitive: true`. O spans `O-0001`–`O-1152` at lines 53–91,180; A spans `A-0001`–`A-1098` at lines 28,493–62,157; S spans `S-0001`–`S-0018` at lines 62,181–62,385. Unrecognized level-2 headings 1,027, deeper or unspaced hash lines 415, mid-line hash marks 175; heading text withheld in all three.

Fence integrity, hash only, no body stored:

| Type | Records | One fence | Missing fence | Multiple fences | Embedded match | Embedded mismatch | Embedded absent | Present but unverifiable | Hash line absent | Ambiguous records |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| O | 1,152 | 1,152 | 0 | 0 | 1,152 | 0 | 0 | 0 | 0 | 0 |
| A | 1,098 | 0 | 1,098 | 0 | 0 | 0 | 1,098 | 1,098 | 0 | 1,098 |
| S | 18 | 0 | 18 | 0 | 0 | 0 | 18 | 18 | 0 | 18 |

**Prior claims.** `raw_preamble` parses and `DISAGREES`: it claims 2,148 total, 1,032 O, last id `O-1032`; measured 2,268 / 1,152 / `O-1152`, with 120 O ids after the claimed last id. `active_order_pointer` parses at line 1055 and `DISAGREES` as tabulated in §4, with 100 O ids after the claimed last id. Neither text was rewritten.

**Temporal coverage.** 1,152 O records scanned. `PARSED_PER_TURN` 1,131, `PARSED_SOURCE_ANCHOR_EXPORT` 21, `UNKNOWN` 0, `UNCLASSIFIED` 0. Basis: `per_turn` 1,123, `per_turn_iso` 8, `source_anchor_export` 21. Malformed candidate lines 0, records with a malformed candidate 0, ambiguous records 0.

**Lookups.** Five requested ids, every row `body_included: false`:

| Requested id | Status | Lines | Body bytes | `stated_text_sha256` | Embedded match | Temporal | Timestamp |
|---|---|---|---:|---|---|---|---|
| `O-0001` | FOUND | 53–70 | 130 | `c18cce04d40d66cb…` | true | `PARSED_PER_TURN` | `2026-11-17 08:18:15 IST` |
| `O-1032` | FOUND | 88,511–88,527 | 800 | `f5776ee47e10a5a4…` | true | `PARSED_PER_TURN` | `2026-12-17 11:48:43 IST` |
| `O-1152` | FOUND | 91,180–91,192 | 4,584 | `e684e2b69e21b950…` | true | `PARSED_PER_TURN` | `2026-12-22 23:48:25 IST` |
| `O-1153` | MISSING | none | none | null | null | `UNKNOWN` | null |
| `O-12` | MALFORMED | none | none | null | null | `UNKNOWN` | null |

**Citation sample.** `current_truth_ids` is empty. All five rows keep `not_current_truth: true`, `authority_status: UNCLASSIFIED`, `conflict_status: UNCLASSIFIED`, and `body_included: false`. A known timestamp does not promote a record.

**Provenance.** Source `b18a59d1…` at 7,553,796 bytes; Execution 03 prior snapshot 7,305,892 bytes / `11366942437049a38035972ee4d72d5b26b442d3506dde1ed1324af7aa10400a`; `prior_prefix_still_intact: true`; `appended_bytes: 247904`. Seventeen protected paths listed, all seventeen present.

**Assembled live request.** 26 statements. `blocked_sources` holds exactly one row, the concerns file. `current_truth` holds 13 statement ids; every one is either a measured file citation, an anchored order sentence, or a fresh file measurement. Three contradictions are reported and left open: `raw-header-counts` against `pointer-entry-count`, `pointer-pause-19` against `gate-pause-set`, and `hack7-gate-open` against `portfolio-hack7-claim`. `hack7-gate-open` reads `unchecked boxes 14; checked boxes 0`. Both stakeholder requirements measure `omitted: true` against the anchored dispatch sentence. `cited_owner_records` is 0 because this request carries no `oid_lookups`.

## 8. Integrity proof

A SHA-256 and byte size were taken for 39 paths before this run touched anything, and again after the artifact emit.

**39 unchanged. 0 changed. 0 removed. 5 created.** The 39 include `raw.md` 7,553,796 `b18a59d1…`; `raw_refined.md` 334,535 `a472d8c1…`; `01_portfolio/L2_ACTIVE_ORDER.md` 187,983 `b90b9583…`; `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` 6,576 `038b215b…`; `01_portfolio/portfolio_state.yaml` 13,734 `fec172b4…`; `04_dispatch/TASK_CHECKPOINT_STORE.json` 53,837 `8efd0f43…`; `06_eval/evidence_claims/claims.jsonl` 2,738 `36928c40…`; `scripts/evidence_claims.py` 12,191 `c71e8c74…`; `scripts/execution_gate.py` 6,768 `6c41e3b4…`; `scripts/l2_owner_index/parse_raw.py` 4,236 `06104b3c…`; `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` 1,404 `a24b1eef…`; `00_SOURCE_VAULT/00_INDEX.md` 16,180 `5f2b1328…`; both governance files; Execution 01–04; the first run's Execution 05 report; all four code files; all four test files; and all thirteen pre-existing artifacts under `06_eval/raw_census/`.

The active order did not change during this run: 187,983 bytes, `b90b9583…`, mtime 2026-12-24 01:19:12, measured before and after.

The first run's five artifacts are byte-identical to their baseline: `live_census_e05.json` 8,970 `e51c07dc…`; `live_lookups_e05.json` 12,196 `47dd8bf1…`; `live_citation_sample_e05.json` 7,118 `5b14e7fc…`; `live_temporal_coverage_e05.json` 4,536 `916c99aa…`; `live_provenance_e05.json` 4,036 `fc6ae8ad…`.

The first run's report was moved, not rewritten: the file now at `2026-12-23_ULTIMATE_EVOLUTION_EXECUTION_05_RUN1_SUPERSEDED_2026-12-24.md` is 25,255 bytes with SHA-256 `ffeb95200769b89b225ac4eb26ac14ec5e9d177b7959ef22fd9c6ee6702a98c9`, byte-identical to the baseline measurement taken at the ordered path before the move.

No source was moved, copied, duplicated or rewritten. No archive copy was read. No medical file was opened. No claim line was appended. No Hack7 box was checked. No project repository was touched and no worker was dispatched.

## 9. Exact files created and modified

Created in this run:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `06_eval/raw_census/live_census_e05_r2.json` | 8,970 | `ed7466b95ffc39dec7b57490c37036e01ecd9cd79d7b761b20d9b1c3afe09e4b` |
| `06_eval/raw_census/live_lookups_e05_r2.json` | 12,196 | `47dd8bf1f293926921cecfada8cffa4c02230bd2a86f3a81017382f33d846df6` |
| `06_eval/raw_census/live_citation_sample_e05_r2.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `06_eval/raw_census/live_temporal_coverage_e05_r2.json` | 4,536 | `916c99aab2e2b3dba6e7b24b9e7495c57a958197055a518efb5d1438708557f5` |
| `06_eval/raw_census/live_provenance_e05_r2.json` | 4,036 | `a0f1322f4befaa9a8e5ff7516d6933ae09f64086c826fd2d1ce3d9bef13fc83e` |
| `06_reports/2026-12-23_ULTIMATE_EVOLUTION_EXECUTION_05.md` | this file | measured after write; see the seal below |

Moved in this run, bytes preserved, reason recorded:

| From | To | Why |
|---|---|---|
| `06_reports/2026-12-23_ULTIMATE_EVOLUTION_EXECUTION_05.md` | `06_reports/2026-12-23_ULTIMATE_EVOLUTION_EXECUTION_05_RUN1_SUPERSEDED_2026-12-24.md` | The order names this exact path for the report. The first run's report measured an active order of 185,441 bytes with the pointer at line 1022; the current order is 187,983 bytes with the pointer at 1055. The first run's bytes are preserved unchanged at the new name rather than overwritten. |

**Modified in this run: no code file, no source file, no governance file, no test file.** `scripts/raw_census.py`, `scripts/context_assembly.py`, `scripts/test_raw_census.py` and `scripts/test_execution_05.py` carry the first run's post-change hashes exactly as that run recorded them.

Rollback, if the owner rejects this run: delete the five `*_e05_r2.json` artifacts and this report, and move the first run's report back to the ordered path. No code reverts are needed because no code changed. The measured source files are unchanged either way.

## 10. Limitations and remaining blockers

- **The concerns file has no authoritative live path.** Only an archive copy exists, byte-identical to Execution 03's `d7781be7…`. The source-vault index does not name it as canonical, so Context Assembly reports `BLOCKED` and cites the ordered path with no text. Restoring it, or declaring the archive copy canonical, is an owner decision. Neither run did either.
- **The pointer sentence is stale data, not a code fault.** It claims O-1052 / 2,168 / 7,305,892 bytes while the live file is O-1152 / 2,268 / 7,553,796. The code reports that as `DISAGREES`. Rewriting the sentence is an edit to the active order, which this order forbids.
- **The active order is written by another session.** It changed from 177,919 to 185,441 bytes before the first run, and to 187,983 bytes before this one. It did not change during either run. A later rewrite can move the pointer again; the code follows the content, and an ambiguous or absent pointer degrades to `UNRESOLVED` rather than to a wrong claim.
- **The active order's own timestamp is ahead of its filesystem mtime.** Line 3 reads `Updated 24 Dec 2026 01:25 IST` and §0d is headed `24 Dec 2026 01:20 IST`, while the file's mtime is 2026-12-24 01:19:12. Measured, not explained. The source-vault index records a similar future-dating defect on a Theme A manifest.
- **Anchored slices are content-addressed but not uniqueness-aware.** Five of six anchors are unique in the current order; `No agent sends` matches 24 lines and the first match is used. The discovered line is stored, so the choice is visible, but the record can cite an older sentence than the newest one.
- **The withheld range 720–738 is a stale coordinate.** It is cited by path and whole-file hash with `line_range_verified: false`. Re-anchoring it requires reading content this order puts out of bounds. The record's text is `null` and its status is `PRESENT_WITHHELD`, so nothing leaks; the coordinate is what is wrong.
- **A and S embedded hashes remain unverifiable.** 1,116 records carry an embedded `text sha256 after any marked redaction:` line and no fenced body. That owner decision is still open and was not engineered away.
- **The raw preamble still disagrees with the census.** It claims 2,148 entries, 1,032 O, last id `O-1032`; measured 2,268 / 1,152 / `O-1152`. Neither text was rewritten.
- **One claim-log path no longer exists anywhere in the control plane.** Claim line 7 names `05_returns/zee/L1_THEME_B_RAMP_HOLD_2026-12-17.md` and measures `ABSENT`. A directory listing of `05_returns/zee/` shows six other `L1_THEME_B_*` files and not that one; a control-plane-wide filename search returned no match; `_archive_2026-12-23/` holds no copy. The claim log is protected and was not modified, so the claim now measures `ABSENT` against a path that cannot be resolved. Whether that file was deleted, renamed or never existed at that path is an owner question.
- **Three claim-log snapshots are STALE.** The stored sizes and hashes for the active order, `raw.md` and `project_registry.yaml` are older than the live files. The assembly reports each as `STALE` alongside a fresh measurement and does not supersede the stored line. The claim log was not appended.
- `scripts/execution_gate.py` was not edited and not run. The Hack7 gate still holds 14 open boxes and 0 checked. `portfolio_state.yaml` was not edited.
- The census, the lookup and the temporal coverage are a library plus a one-shot CLI, not a resident service. The live emit took 30.280s because each lookup rescans the 7.5 MB source.
- Tests and live artifacts were produced in this session chain. There is no reviewer outside it. Q9 stays partial.
- **Scope note.** The governing protocol pack describes L2 as mentor and ecosystem monitor and says L2 must not run project execution or write project code, and the active order's §0d repeats that L2 does not write project code. Execution 05 is a direct owner order for a bounded control-plane slice inside this control plane. It touched no project repository, ran no project worker and dispatched nothing. If the owner wants that protocol to govern these slices instead, that is a scope decision this report does not make.

## 11. Evidence-backed recommendation for Execution 06

Not started by this report.

1. **Owner decision, not an agent guess: the concerns source.** Either restore `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` from the verified archive copy, or add an explicit canonical mapping to `00_SOURCE_VAULT/00_INDEX.md`. Once either exists, `resolve_source_path` returns `PRESENT` or `RELOCATED` with no code change. Until then the blocked citation is the honest state.
2. **Owner decision: the A/S fence convention.** 1,116 records carry an embedded hash with no fenced body. Either the append scripts start fencing A/S bodies the way O bodies are fenced, or the owner states the A/S body delimiter. Both are source-format decisions.
3. **Owner decision: the withheld range 720–738.** Either drop the coordinate, or have someone with clearance re-anchor it by content. It cannot be verified from inside this execution's boundaries.
4. **Owner decision: claim line 7.** `05_returns/zee/L1_THEME_B_RAMP_HOLD_2026-12-17.md` measures `ABSENT` and no copy exists in the control plane. Decide whether the claim should be superseded, corrected or left as history.
5. **Cheap safe follow-up:** give the anchored slices a uniqueness rule — prefer the last match for constraint sentences, and record both the first and last candidate line numbers. This run measured one anchor with 24 candidates, so the improvement is no longer hypothetical.
6. Leave `claims.jsonl`, `execution_gate.py`, the Hack7 boxes and every paused lane untouched until the owner asks.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.

Seal of the bytes above this line: 35865 bytes, SHA-256 `7950121d5838776db8a742c370a931c7468ff520cade15642d8af28e887b2879`.
