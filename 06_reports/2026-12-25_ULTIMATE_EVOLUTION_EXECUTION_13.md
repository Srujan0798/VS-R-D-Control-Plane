# VS-RDCP Ultimate Evolution — Execution 13

Date of the order: 2026-12-25. Measurements in this file were taken on 2026-12-25. Component: standard producer integration and inventory discovery for context bundles and citation samples. Status: IMPLEMENTED and TESTED. INDEPENDENTLY_VERIFIED is withheld. ACCEPTED is withheld. RUNNING is withheld.

This slice makes the two standard command-line entry points emit the Execution 12 provenance contract, and it places one new pair where the existing inventory globs already look. The selector file was not edited. `assemble()`, `build_citation_sample()`, and `build_citation_from_bundle_file()` stay unstamped. Execution 10, Execution 12, and the historical artifacts keep the bytes measured before this slice.

Status of this document:

| Word | What it means here |
|---|---|
| IMPLEMENTED | `context_assembly.main` calls `emit_traced_bundle` and refuses to overwrite. `raw_census.main` calls `build_traced_citation_from_bundle_file` and refuses to overwrite. The four files in §4 were produced by those commands at 10:05 IST. `scripts/test_execution_13.py` exercises the contract. The selector file was not edited. |
| TESTED | Thirteen suite files were run from `scripts/` on 2026-12-25. Their logs finished between 10:06:28 and 10:08:23 IST. 207 unique test cases, 363 executions including the nested re-runs, 0 failures, 0 errors. See §6. |
| INDEPENDENTLY_VERIFIED | Withheld. The producer edits, the runs, the artifacts, and this report were produced and read inside one session. |
| RUNNING | Withheld. Nothing in this slice is a process. The suites are one-shot commands. No service was started. |
| ACCEPTED | Withheld. `acceptance_granted` is false. `safe_for_acceptance` is false. `require_acceptance_safe=True` raises. Provenance fields are not an acceptance input. CURRENT does not grant acceptance. |

## 0. Authorization basis

The active order was not edited. At the preflight, 2026-12-25 09:56:54 IST, and again at the 10:12:17 IST rehash, `01_portfolio/L2_ACTIVE_ORDER.md` was 198,486 bytes, SHA-256 `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86`, mtime 2026-12-24 23:11:30 IST, 1,364 lines. That is the same file Execution 10 assembled against and Execution 11 and Execution 12 revalidated. The L2 clauses Execution 11 recorded from that hash therefore still sit where Execution 11 recorded them: L77 and L126, L143–144, L225, L264, L395, and L483. This execution did not re-read those lines and did not re-derive them.

The order file has no clause that names this slice. The authority for this slice is the owner's direct Execution 13 order in this session. No project repository was edited, no worker was dispatched, and no other session was contacted.

## 1. Preflight

Baseline: `/tmp/e13_preflight.json`, taken 2026-12-25 09:56:54 IST, before this execution's writes. The table is that baseline. The 10:12:17 IST rehash matched every row that this slice did not edit.

| Path | Bytes | SHA-256 | mtime |
|---|---:|---|---|
| `01_portfolio/L2_ACTIVE_ORDER.md` | 198,486 | `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86` | 2026-12-24 23:11:30 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00A_OWNER_DIRECTIVE_AND_RESTART_DELTA_2026-12-23.md` | 9,062 | `269b90fe6f577edfe2d41afd49519c6d9f5fafa32837b214f96cea40759ac508` | 2026-12-23 09:08:50 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/00_GOVERNING_FINAL_OPERATING_CONTRACT.md` | 8,891 | `3d13ea9ad1824ef6458d8ac9878af25b0fbf411977d61162ad2a95846d1dac7b` | 2026-12-23 09:08:50 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` | 2,949 | `52fbc209d8bc633650f4cb7dbd3ad2c624314da78c3922ad7555403a70404efb` | 2026-12-24 11:16:46 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/10_OPERATIVE_PROTOCOL_SET_2026-12-24.md` | 7,879 | `b514914ac4d178809fe89606157a9a447b5476b0248e209336c0fa27ac292314` | 2026-12-25 02:28:21 |
| `00_governance/CURRENT_PROTOCOLS_2026-12-23/11_SOURCE_FILE_MAP_2026-12-24.md` | 12,492 | `44ec9f961b3cac251681c30e0ca3003e6ef77624b58f878ab8d8478ffe78d953` | 2026-12-24 23:10:03 |
| `01_portfolio/CURRENT_LIVE_STATE.md` | 435,059 | `55484bfc81782a94e6be8e9deeafb57054801eb6497c29c5235053832a780612` | 2026-12-25 05:36:08 |
| `01_portfolio/project_registry.yaml` | 16,637 | `bfccab3618a38cb6cb3b07c80b603a571aec746ada27cb36567da843d0387936` | 2026-12-25 05:36:08 |
| `01_portfolio/portfolio_state.yaml` | 13,734 | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` | 2026-12-14 15:52:29 |
| `00_SOURCE_VAULT/00_INDEX.md` | 17,799 | `52dfaf0160dc8a63a54f4c4662859168aa16b107b6a82a68a74b650afbc12eaf` | 2026-12-25 02:28:43 |
| `04_dispatch/TASK_CHECKPOINT_STORE.json` | 53,837 | `8efd0f43ba209848a8dc3363742f357967d93df79165c01c405e228ad3a7faf3` | 2026-12-17 17:50:28 |
| `04_dispatch/SWARM_REGISTRY.json` | 15,193 | `81ea150e3d7422147438457f880c7e363f183e123a6d47ce4cd5385d26c4837e` | 2026-12-15 00:48:10 |
| `06_eval/evidence_claims/claims.jsonl` | 2,738 | `36928c409356a28c30d937dfa460e8bc5e4907ef9a1067e868862eb8c8ee50e1` | 2026-12-18 11:39:59 |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | 1,404 | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` | 2026-12-02 10:29:22 |
| `scripts/execution_gate.py` | 6,768 | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` | 2026-12-17 11:23:09 |
| `scripts/artifact_inventory.py` | 17,016 | `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a` | 2026-12-24 16:25:32 |
| `scripts/evidence_claims.py` | 12,191 | `c71e8c74ab5bfa0bc41b98bf5a427e6a8223e05dff87573c56a481b4106658ae` | 2026-12-18 11:35:19 |
| `scripts/context_assembly.py` | 71,407 | `f425227991b38c618c21266ac7b9c2a2cddf03c09a00a4825f2924801ab87f8c` | 2026-12-25 09:27:36 |
| `scripts/raw_census.py` | 56,945 | `e1b333d549be72530a25a89a3385b925da28d254f202f2544f2c803192933c00` | 2026-12-25 09:27:36 |
| `raw.md` | 7,573,268 | `758733cceaee339f7cd3968bd38153b9dcdeba9c47bd8509112acff6728556ca` | 2026-12-25 09:56:02 |
| `06_eval/context_assembly/live_request_e10.json` | 92,661 | `3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00` | 2026-12-24 23:14:25 |
| `06_eval/raw_census/live_citation_sample_e10.json` | 9,018 | `f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003` | 2026-12-24 23:14:25 |
| `06_eval/context_assembly/e12/live_request_e12.json` | 94,359 | `9de37472309526687d04dd997edc328d1041cf716daea9c86d433fdb5781b88a` | 2026-12-25 09:29:36 |
| `06_eval/raw_census/e12_citation_sample.json` | 9,648 | `ce390a684510d0ba37853b8ef59b0a4b40607936a3d73fdfaa3b0a62957d654f` | 2026-12-25 09:29:36 |

`scripts/test_execution_13.py`, the four Execution 13 outputs in §4, and this report did not exist at the preflight. The concerns path `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` was absent. `06_reports/2026-12-18_NIGHT_SEND_PACK.md` was absent. Neither file was opened.

### Source drift already present at 09:56:54 IST

Execution 12 sealed `raw.md` at 7,568,092 bytes, SHA-256 `52deca68aab3a7ad2d3e101d9554aaeb790d0031592e1db7e029cdc95bbef86f`. At this preflight the file was 7,573,268 bytes, SHA-256 `758733cceaee339f7cd3968bd38153b9dcdeba9c47bd8509112acff6728556ca`, mtime 2026-12-25 09:56:02 IST. The delta is 5,176 bytes. This execution did not open `raw.md`, did not print it, and did not revert it. The same hash was still on disk at 10:12:17 IST. No watched source moved during either command in §4.

Because that hash no longer matches the hash recorded inside the Execution 10 bundle and the Execution 12 bundle, explicit inspect at 10:12:17 IST classifies both bundles STALE. Each citation stays bound to its own bundle file and is STALE because its parent is STALE. See §5.

### Inventory before emission

The selector globs are non-recursive. Bundles are `06_eval/context_assembly/*.json`. Citations are `06_eval/raw_census/live_citation_sample*.json`. At emission, before any Execution 13 file existed, `inventory()` returned 12 records and zero CURRENT records.

| Kind | Classification | Path |
|---|---|---|
| bundle | STALE | `06_eval/context_assembly/live_request_e06.json` |
| bundle | STALE | `06_eval/context_assembly/live_request_e07.json` |
| bundle | STALE | `06_eval/context_assembly/live_request_e10.json` |
| bundle | HISTORICAL | `06_eval/context_assembly/live_sample.json` |
| citation | HISTORICAL | `06_eval/raw_census/live_citation_sample.json` |
| citation | HISTORICAL | `06_eval/raw_census/live_citation_sample_e04.json` |
| citation | HISTORICAL | `06_eval/raw_census/live_citation_sample_e05.json` |
| citation | HISTORICAL | `06_eval/raw_census/live_citation_sample_e05_r2.json` |
| citation | HISTORICAL | `06_eval/raw_census/live_citation_sample_e06.json` |
| citation | HISTORICAL | `06_eval/raw_census/live_citation_sample_e07.json` |
| citation | UNKNOWN | `06_eval/raw_census/live_citation_sample_e08.json` |
| citation | STALE | `06_eval/raw_census/live_citation_sample_e10.json` |

The Execution 12 names were absent from both globs. `06_eval/context_assembly/e12/live_request_e12.json` sits in a subdirectory. `06_eval/raw_census/e12_citation_sample.json` does not match `live_citation_sample*.json`.

### Anchor

This execution did not re-run the anchor resolver. The order bytes are the hash in the table above, the same bytes Execution 12 measured. No candidate was selected. `WITHHELD_ORDER_RANGE` stays `(720, 738)`. Lines 720–738 were not printed. The concerns source was not repaired.

`05_L2_OWNER_TRAINING_AND_L1_MONITORING.md` was hashed at 2,949 bytes; its mtime is 2026-12-24 11:16:46. That measurement stands on its own. The protocol-set file's own text was not used as authority for this slice.

## 2. Standard producer integration

The provenance contract is unchanged from Execution 12. Schemas stay `context-assembly-2` and `raw-oid-citation-sample-2`. A stamp records `generated_at`, `produced_by`, `producer_source_path`, `producer_source_sha256`, `artifact_type`, `artifact_schema`, `traceability_is_not_reproducibility` (true), and `input_lineage`. `produced_by` is the emitting function, hardcoded, so a command-line run does not record `__main__`. `producer_source_sha256` is the producer file at stamp time. The stamp is traceability. It does not pin the interpreter, the full closure, or a rebuild recipe. A timestamp is not freshness. A producer hash is not an acceptance input.

Stamps are applied only by `emit_traced_bundle` and `build_traced_citation_from_bundle_file`, after the unstamped builders return. `assemble()`, `build_citation_sample()`, and `build_citation_from_bundle_file()` were not given stamps. The last of those still raises `CensusError` when `generated_at` or `produced_by` is present on the unstamped sample.

`context_assembly.main` already called `emit_traced_bundle` before this slice. This slice adds two existence checks. The destination must be a new `.json` file inside `06_eval/context_assembly`. If that file exists, `main` raises `AssemblyError` before `emit_traced_bundle`. It checks again immediately before the write. The print line is still `wrote {path} statements={count}`.

`raw_census.main` was the unstamped gap. It now resolves the census, lookup, citation, and any optional temporal or provenance destinations through `_public_destination`, refuses a repeated path, and refuses when any destination already exists. Only then does it call `build_traced_citation_from_bundle_file` with `fixture="LIVE"`. `live_outputs` runs after that call. The existence check runs again, and only then does `write_public_json` write. `write_public_json` itself refuses an existing destination before it encodes the payload and again after it creates the parent directory. The public-output rules are unchanged: the parent must be exactly `06_eval/raw_census`, the suffix must be `.json`, and the name must not start with `raw`. A bad bundle or a missing source therefore leaves no new file from this command.

| Path | Before | After |
|---|---|---|
| `scripts/context_assembly.py` | 71,407 bytes, `f425227991b38c618c21266ac7b9c2a2cddf03c09a00a4825f2924801ab87f8c` | 71,597 bytes, 1,785 lines, `08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a`, mtime 2026-12-25 10:02:10 |
| `scripts/raw_census.py` | 56,945 bytes, `e1b333d549be72530a25a89a3385b925da28d254f202f2544f2c803192933c00` | 58,016 bytes, 1,470 lines, `35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28`, mtime 2026-12-25 10:02:10 |

`scripts/artifact_inventory.py` stays 17,016 bytes, `3bd929099998ea4c37d8bbdf382f825d413f74ee5333bcae030bee8af763b47a`. Its docstring was left as it stood. Editing it would have changed the pinned hash.

The two producer hashes inside the Execution 13 artifacts equal these files at 10:12:17 IST. The Execution 12 artifacts still record the earlier producer hashes, `f425227991b38c618c21266ac7b9c2a2cddf03c09a00a4825f2924801ab87f8c` and `e1b333d549be72530a25a89a3385b925da28d254f202f2544f2c803192933c00`. Those files were not rewritten. The recorded hash is the producer file at emission, and a later edit of the producer leaves that record in place.

## 3. Inventory discovery

The globs were not widened. Widening them would have pulled the Execution 12 names into `inventory()` and would have broken the tests that require those names to stay outside it. The narrow change is the output names.

`06_eval/context_assembly/live_request_e13.json` matches the bundle glob. `06_eval/raw_census/live_citation_sample_e13.json` matches the citation glob. `e13_census.json` and `e13_lookups.json` do not match the citation glob. The Execution 12 paths stay outside both globs.

Before the write, the inventory had zero CURRENT records, so emitting one pair did not create a second CURRENT candidate. At 10:05 IST, after the write, `inventory()` returned 14 records. The only CURRENT bundle was `live_request_e13.json`. The only CURRENT citation was `live_citation_sample_e13.json`. `select_current` returns those two paths. Its `freshness_source` is `recorded content and lineage only; no filename, listing or timestamp was used`. `policy_applied` is null. `acceptance_granted` is false. `checks_are_not_acceptance` is true. `require_acceptance_safe=True` raises `SelectionError` for each path, with the text that the path is not safe for acceptance because `safe_for_acceptance` is false.

Provenance fields are recorded on the inventory row. They are not what makes the row CURRENT. A stamped artifact whose recorded source hash does not match disk stays STALE. An empty `source_integrity` stays UNKNOWN. A citation with no `source_bundle_path` stays UNKNOWN. A citation whose recorded bundle hash does not match the file stays STALE. Two CURRENT bundles stay ambiguous unless the caller passes exactly one explicit policy, `expected_path` or `expected_sha256`. A policy selection still has `acceptance_granted` false. A FAIL check with a stamp can be CURRENT and still has `safe_for_acceptance` false.

## 4. New artifacts

Emitted 2026-12-25 from `scripts/`. Log `/tmp/e13_emit.json`. Both destinations were absent. No watched source moved during either command. Both commands returned 0. Execution 10 bytes and Execution 12 bytes were unchanged at the end of the log.

```text
python3 context_assembly.py --root "/Users/srujansai/Desktop/VS R&D CP" --out "/Users/srujansai/Desktop/VS R&D CP/06_eval/context_assembly/live_request_e13.json"
python3 raw_census.py --root "/Users/srujansai/Desktop/VS R&D CP" \
  --bundle-in "/Users/srujansai/Desktop/VS R&D CP/06_eval/context_assembly/live_request_e13.json" \
  --census-out "/Users/srujansai/Desktop/VS R&D CP/06_eval/raw_census/e13_census.json" \
  --lookups-out "/Users/srujansai/Desktop/VS R&D CP/06_eval/raw_census/e13_lookups.json" \
  --citation-out "/Users/srujansai/Desktop/VS R&D CP/06_eval/raw_census/live_citation_sample_e13.json"
```

The bundle command printed `wrote …/live_request_e13.json statements=26`. The citation command printed `census O=1154 A=1098 S=18 recognized=2270 lookups=5`. Stderr was empty. The commands were not run again. A second run against these paths raises, and that refusal is what the live test checks.

| File | Bytes | SHA-256 | mtime | Role |
|---|---:|---|---|---|
| `06_eval/context_assembly/live_request_e13.json` | 94,359 | `5ab1efc9c197d1ad10af87edee034a415eac7776090a52737a5efa528edadeda` | 2026-12-25 10:05:32 | standard bundle, in the bundle glob |
| `06_eval/raw_census/live_citation_sample_e13.json` | 9,640 | `d9716b764ee14d76e632a40c8f805a499b69a66bfab9e1db8ce2f9c6dd0bc34a` | 2026-12-25 10:05:57 | standard citation, in the citation glob |
| `06_eval/raw_census/e13_census.json` | 8,970 | `d352d9287bee1c14b5272d7e585d5a89445bfc0aa70d85037ae035bfafa19188` | 2026-12-25 10:05:57 | census side output, outside the citation glob |
| `06_eval/raw_census/e13_lookups.json` | 11,974 | `e01ab036315e77f185c2d3bd861214b0677772a5a35e555ac346ddb26bed2b50` | 2026-12-25 10:05:57 | lookup side output, outside the citation glob |

The same four sizes and digests were on disk at 10:12:17 IST.

Bundle provenance: `generated_at` `2026-12-25T10:05:32+05:30`, `produced_by` `context_assembly.emit_traced_bundle`, `producer_source_path` `scripts/context_assembly.py`, `producer_source_sha256` `08c639fd6ac53ad22e930a9cc739fbcea660268f688a0a2e2d594a85192bb09a`, `artifact_type` `context-bundle`, `artifact_schema` and `schema` `context-assembly-2`, `traceability_is_not_reproducibility` true. `input_lineage` has eight rows, measured at emission:

| Path | Status | SHA-256 |
|---|---|---|
| `01_portfolio/L2_ACTIVE_ORDER.md` | PRESENT | `6fc02326393c848af425134e90d273f21093f38d150970f9689fcf2a21723d86` |
| `00_governance/OWNER_CONCERNS_AS_RULES_2026-12-13.md` | BLOCKED | null |
| `01_portfolio/OWNER_INSTRUCTION_REGISTER.md` | PRESENT | `038b215b168cfe319237b63a9ceeba660019fa25500e13d81a23831088fab32e` |
| `raw.md` | PRESENT | `758733cceaee339f7cd3968bd38153b9dcdeba9c47bd8509112acff6728556ca` |
| `scripts/execution_gate.py` | PRESENT | `6c41e3b41aec518961fb5257ac36df7e26adda1a85bf1c66e094aed20849b181` |
| `09_hack7_adaptation/SOUTH_HACK7_ACCEPTANCE_GATE.md` | PRESENT | `a24b1eefac8a688487311ce484580edd2f8841ccfdf6d25683d0e69a2b67f7fd` |
| `01_portfolio/portfolio_state.yaml` | PRESENT | `fec172b4e991dfe20c2f77703d6deceb360b1fae24f3371cf497222ed6183b7d` |
| `06_reports/2026-12-18_NIGHT_SEND_PACK.md` | EXPECTED_ABSENT | null |

Explicit inspect at 10:12:17 IST: CURRENT, `reason_count` 0, `safe_for_acceptance` false. Check summary: total 7, pass 2, fail 2, not_run 1, blocked 1, unresolved 1. States: source-path-integrity BLOCKED, anchored-evidence-currency UNRESOLVED, stakeholder-omission NOT_RUN, instruction-reduction PASS, contradiction-detection FAIL, evidence-claim-measurement FAIL, current-truth-promotion PASS. The bundle body contains statement text and is not printed here.

Citation provenance: `generated_at` `2026-12-25T10:05:32+05:30`, `produced_by` `raw_census.build_traced_citation_from_bundle_file`, `producer_source_path` `scripts/raw_census.py`, `producer_source_sha256` `35e59501ed756a3e1550708f6c30674aa8387538ae9830beebc8ce65c11c6e28`, `artifact_type` `citation-sample`, `artifact_schema` and `schema` `raw-oid-citation-sample-2`, `traceability_is_not_reproducibility` true. `source_bundle_path` is `06_eval/context_assembly/live_request_e13.json`. `source_bundle_schema` is `context-assembly-2`. `source_bundle_sha256` equals the bundle file hash above. `input_lineage` is that one row. The citation command calls `build_traced_citation_from_bundle_file` before `live_outputs`, so the recorded stamp is 10:05:32 while the citation file mtime is 10:05:57. Explicit inspect at 10:12:17 IST: CURRENT, `reason_count` 0, `safe_for_acceptance` false. The check summary matches the bundle. The census and lookup bodies are not printed here.

`select_current` at 10:12:17 IST returned `selected_path` `06_eval/context_assembly/live_request_e13.json` for the bundle and `06_eval/raw_census/live_citation_sample_e13.json` for the citation. Both selections have `acceptance_granted` false, `safe_for_acceptance` false, and `checks_are_not_acceptance` true. `require_acceptance_safe=True` raised `SelectionError`: each path "is not safe for acceptance (recorded safe_for_acceptance=False)". That reading is 10:12:17 IST. A later move of `raw.md` is in §8.

## 5. Execution 10, Execution 12, and historical bytes

Reconfirmed at 10:12:17 IST. None of these files was overwritten, deleted, renamed, or relocated. No provenance key was written back onto an unstamped file.

| File | Bytes | SHA-256 | Classification at 10:12:17 IST |
|---|---:|---|---|
| `06_eval/context_assembly/live_request_e10.json` | 92,661 | `3641ef6c2842bd88f972b755634311808c7958cca370588559ad54905807ed00` | STALE. Recorded hash for `raw.md` does not match disk. No `generated_at`, no `produced_by`. `safe_for_acceptance` false. |
| `06_eval/raw_census/live_citation_sample_e10.json` | 9,018 | `f25ac71f580f7d3368b2d7a4e474ff669c94140d92238b1a0361da2bc67d8003` | STALE because the parent bundle is STALE. Recorded bundle hash still equals the Execution 10 bundle file. Schema `raw-oid-citation-sample-2`. No generation stamp. `safe_for_acceptance` false. |
| `06_eval/context_assembly/e12/live_request_e12.json` | 94,359 | `9de37472309526687d04dd997edc328d1041cf716daea9c86d433fdb5781b88a` | STALE by explicit inspect. Recorded `raw.md` hash is the Execution 12 hash, `52deca68aab3a7ad2d3e101d9554aaeb790d0031592e1db7e029cdc95bbef86f`. Outside the bundle glob. `safe_for_acceptance` false. |
| `06_eval/raw_census/e12_citation_sample.json` | 9,648 | `ce390a684510d0ba37853b8ef59b0a4b40607936a3d73fdfaa3b0a62957d654f` | STALE because the parent bundle is STALE. `source_bundle_sha256` still equals the Execution 12 bundle file. Outside the citation glob. `safe_for_acceptance` false. |

Historical files, same bytes at the preflight and at 10:12:17 IST. The Execution 13 live test requires these hashes.

| File | Bytes | SHA-256 |
|---|---:|---|
| `06_eval/context_assembly/live_request_e07.json` | 92,661 | `7f1675618f3974f113ad4d8e0d75806c3aceecfbc575473211e45f2e15aef017` |
| `06_eval/context_assembly/live_request_e06.json` | 85,463 | `f239ca1eb236194b4566d58547d6d375e85538a53b9b10940a70384da5749abe` |
| `06_eval/context_assembly/live_sample.json` | 79,416 | `62a2dd67f7c275431cf1f3d32b5f289ddf280ca223eac9d528736bd8a43890f2` |
| `06_eval/raw_census/live_citation_sample.json` | 3,763 | `1c75e0eb75d284cef9ba2a762a1db8346dc02901f74f68a27ed17bf95cbae754` |
| `live_citation_sample_e04.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `live_citation_sample_e05.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `live_citation_sample_e05_r2.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `live_citation_sample_e06.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `live_citation_sample_e07.json` | 7,118 | `5b14e7fc8f29de0c7f7844a045e0b5bfb0f2e073c6c013c8990038f3be8f6b4a` |
| `06_eval/raw_census/live_citation_sample_e08.json` | 10,788 | `2de62fda6642fa7f997ad6f44ebed870668cc9931a42d8f9d8854eca55b9e7a2` |

The five identical 7,118-byte citations live in `06_eval/raw_census/` under the names in the table. `live_sample.json` remains HISTORICAL. `live_citation_sample_e08.json` remains UNKNOWN. At 10:12:17 IST the in-glob historical citations were still HISTORICAL, `e06` and `e07` bundles were still STALE, and `e08` was still UNKNOWN.

### Assertion updates

Execution 09, Execution 10, and Execution 11 had hardcoded Execution 10 as CURRENT and as the selected path. `raw.md` had already moved, so those assertions failed. They were updated to follow the recorded hashes. When any recorded hashed source mismatches disk, the Execution 10 chain is required to be STALE. When none mismatch, it is required to be CURRENT. `select_current` must return the single CURRENT inventory candidate, or raise when the count is not one. Acceptance stays refused. When Execution 10 is STALE, its path must not be among the CURRENT paths. Execution 12 is inspected explicitly, outside `inventory()`, and is CURRENT only when its recorded lineage matches disk. It must stay absent from the inventory paths. Historical, malformed, UNKNOWN, and ambiguous-rejection assertions were left in place. The selector was not weakened, and Execution 10 was not rebuilt to satisfy the old assertions.

`scripts/test_execution_12.py` pins the Execution 12 producer hashes to the emission hashes in §2. The live file no longer equals those hashes, and the Execution 12 artifacts were not rewritten to chase the edit. The classification branch selects the Execution 12 citation only when its recorded lineage matches disk. Otherwise it expects `SelectionError`. `require_acceptance_safe=True` still raises. The assertions that Execution 12 is outside `inventory(ROOT)` were not changed.

| Path | Before | After |
|---|---|---|
| `scripts/test_execution_09.py` | 25,312 / `c477dd75fe21f9de60da9171b84e78b77c21ecec53e08498d2ed8a1ff2ed969d` | 27,945 bytes, 583 lines, `9dd3c8c34a9e254ee5b06cdbcc4f5074cfe8e206a6df0958fdcb32f72772f742`, mtime 10:03:08 |
| `scripts/test_execution_10.py` | 19,244 / `7f174a4f257346a7c3148966adeef4f5b693779093e44d22c628ea27cb886ae8` | 21,326 bytes, 464 lines, `086b3d4a67f406fa58d255cd99f209c62ea8957a9b0ef1bee75d5692617441dd`, mtime 10:03:08 |
| `scripts/test_execution_11.py` | 17,549 / `f88e60c7bd31524c5f9de04c198f259a48c5a414ae0f2aed227e5d9e5de3560e` | 19,785 bytes, 426 lines, `9d9fdc9fb1c5b3ead7a1595126def90156dea83d3d5e1d18e5b1b93e080d2ed6`, mtime 10:03:14 |
| `scripts/test_execution_12.py` | 27,301 / `6bd29dc33061d3278ea18ffa982908aa6e5a08773586e57cfdb9d650ba1acc67` | 27,655 bytes, 602 lines, `8a651914396337d26056bbf1c12fd10ccfa4f3119dd8e630820327caa646ae54`, mtime 10:02:37 |
| `scripts/test_execution_13.py` | absent | 25,334 bytes, 557 lines, `02241c28d4cf9b2e0ae8c22279c202d3ccf3f6e28e259c7a0c4603fd3b81671a`, mtime 10:04:39 |

`scripts/test_execution_13.py` does not re-run older suites, does not open the concerns file, and does not print statement text or withheld lines. Its eleven tests:

| Test | What it requires |
|---|---|
| `test_bundle_cli_stamps_provenance_and_refuses_overwrite` | In-process bundle command stamps all eight provenance fields, names `context_assembly.emit_traced_bundle`, hashes the current producer file, and a second call raises `AssemblyError` without changing bytes. |
| `test_citation_cli_stamps_the_bundle_lineage_and_refuses_overwrite` | In-process citation command stamps provenance and the exact bundle path, schema, and hash. Inventory discovers the bundle and the citation name, and does not discover the census or lookup names. A second call raises `CensusError`. |
| `test_empty_root_cli_writes_nothing` | Both commands, as subprocesses against an empty root, exit non-zero and write nothing. |
| `test_unstamped_builders_still_omit_provenance` | The three unstamped builders omit the stamp. |
| `test_stale_source_hash_stays_stale_with_a_stamp` | A stamp does not keep a mismatched source hash CURRENT. |
| `test_missing_or_malformed_lineage_is_unknown_or_stale` | Empty source integrity is UNKNOWN. A missing citation path is UNKNOWN. A recorded hash that misses the file is STALE. |
| `test_two_current_candidates_stay_ambiguous_unless_a_policy_is_declared` | Two CURRENT bundles raise unless `expected_path` is set. The policy selection still has `acceptance_granted` false. |
| `test_provenance_cannot_promote_a_failed_check_to_acceptance` | A FAIL check with a stamp stays `safe_for_acceptance` false, can be CURRENT, and `require_acceptance_safe` raises. |
| `test_historical_e10_and_e12_bytes_are_unchanged` | The historical, Execution 10, and Execution 12 hashes in §5, and the selector hash, stay put. |
| `test_inventory_discovers_the_e13_pair_and_does_not_accept_it` | The pair is in the inventory, Execution 12 is not, and acceptance is refused. CURRENT holds only while the recorded source hashes match disk. |
| `test_live_cli_refuses_to_overwrite_the_e13_outputs` | Both live commands refuse the existing Execution 13 destinations. |

## 6. Regression

Python: 3.14.3 (`sys.version` `3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)]`). No package was installed. Working directory: `scripts/`. Logs: `/tmp/e13_tests/`. The shell printed `/Users/srujansai/.profile: line 1: /Users/srujansai/.cargo/env: No such file or directory` before Python started. That line is environment noise. It is not a test result.

There is no `test_execution_01.py`, `test_execution_02.py`, or `test_execution_03.py`. Those names were not invoked. Execution 01 through Execution 03 behavior remains inside the later suites.

| Command | Tests | Time | Result | Exit | Log finished (IST) |
|---|---:|---:|---|---:|---|
| `python3 -m unittest test_execution_13` | 11 | 0.163s | OK | 0 | 10:06:28 |
| `python3 -m unittest test_execution_12` | 13 | 0.062s | OK | 0 | 10:06:28 |
| `python3 -m unittest test_context_assembly` | 14 | 0.001s | OK | 0 | 10:06:28 |
| `python3 -m unittest test_raw_census` | 13 | 21.617s | OK | 0 | 10:06:49 |
| `python3 -m unittest test_execution_04` | 28 | 13.238s | OK | 0 | 10:07:03 |
| `python3 -m unittest test_execution_05` | 12 | 0.045s | OK | 0 | 10:07:03 |
| `python3 -m unittest test_execution_06` | 23 | 0.123s | OK | 0 | 10:07:03 |
| `python3 -m unittest test_execution_07` | 17 | 0.080s | OK | 0 | 10:07:03 |
| `python3 -m unittest test_execution_08` | 26 | 78.952s | OK | 0 | 10:08:22 |
| `python3 -m unittest test_execution_09` | 16 | 0.206s | OK | 0 | 10:08:22 |
| `python3 -m unittest test_execution_10` | 15 | 0.116s | OK | 0 | 10:08:23 |
| `python3 -m unittest test_execution_11` | 8 | 0.069s | OK | 0 | 10:08:23 |
| `python3 test_evidence_claims.py` | 11 | 0.002s | OK | 0 | 10:08:23 |

207 unique test cases; 0 failures; 0 errors.

The unique count is the sum of those thirteen `testsRun` values, each suite file counted once: 11+13+14+13+28+12+23+17+26+16+15+8+11.

Executions versus unique cases. `test_execution_04.py` runs the Context Assembly suite (14) and `SyntheticCensusTests` (12). `test_execution_05.py` through `test_execution_09.py` each run that same pair, 26 per suite. That is 6 × 26 = 156 nested executions. `test_execution_10.py`, `test_execution_11.py`, `test_execution_12.py`, and `test_execution_13.py` do not re-execute older suites. The parent suites that contain the nested runs exited 0, so those 156 nested executions passed. 363 executions of 207 unique cases.

The sealed Execution 12 report counts 144 nested executions. Its formula counts the Context Assembly re-run inside Execution 04 and omits the census re-run in the same method. This report counts both. The Execution 12 report was not rewritten.

An earlier synthetic-only run of eight Execution 13 tests, before the live files existed, is not added. The official Execution 13 count is the eleven tests above, run after emission. Not run: `execution_gate.py`, South `run_gate.py`, medical verifiers, OCR, and any dispatch. Execution 14 was not started.

## 7. Protected-file integrity

Comparison: the 49 paths in `/tmp/e13_preflight.json`, checked after the 10:12:17 IST rehash and before this report existed. 40 paths match the preflight byte for byte. 6 paths changed, and they are the two producers and the four test files in §2 and §5. 3 paths were absent at the preflight and were still absent at the comparison: the concerns file, the night-send pack, and this report.

Created after the preflight, and present before this report: `scripts/test_execution_13.py` and the four outputs in §4. This report is the next file. Its hash is the seal below.

Unchanged from 09:56:54 IST through that comparison: the active order, the operative protocol set, the source-file map, `05_L2_OWNER_TRAINING_AND_L1_MONITORING.md`, `CURRENT_LIVE_STATE.md`, `project_registry.yaml`, `portfolio_state.yaml`, `00_SOURCE_VAULT/00_INDEX.md`, the checkpoint store, `SWARM_REGISTRY.json`, `claims.jsonl`, the Hack7 gate, `execution_gate.py`, `artifact_inventory.py`, `evidence_claims.py`, `test_evidence_claims.py` (6,574 bytes, `e927a26a01793fe208aac2bef76869e51fd53ddfe8ded97adf60c631b7e90238`), the Execution 10 report (`53249358448c86a1fc707ce484380b66e18dbb12d836fbd70717e7abe7cad8c7`), the Execution 11 report (`60ba2a34ca7d742f326817e4f4bbaa5a33d6cf88b797acd67a40841565e2f18e`), the Execution 12 report (`cdc67cdc865372b831866161aae48c92429d70c01293af23c5d3cba458b26c49`), both Execution 10 artifacts, both Execution 12 artifacts, the historical artifacts in §5, and `raw.md` at the 7,573,268-byte hash. No claim line was appended. No Hack7 box was checked. The concerns path was still absent. The night-send pack was still absent. No project repository was touched.

The only concurrent protected change relative to the Execution 12 seal is `raw.md`, and that change was already on disk at 09:56:02 IST, before this preflight. This slice did not make it.

## 8. What remains unresolved

- The owner anchor was not re-measured and was not selected. The order bytes match the Execution 12 measurement. `WITHHELD_ORDER_RANGE` stays `(720, 738)`. Lines 720–738 were not printed.
- The concerns source remains BLOCKED. The path is absent. It was not opened, repaired, or moved.
- The Execution 10 chain is STALE because `raw.md` changed before this slice. The files were not rebuilt.
- The Execution 12 chain is STALE by explicit inspect for the same `raw.md` change. Its files stay outside the inventory globs. They were not rewritten. Their producer hashes remain the emission hashes.
- The Execution 13 pair is CURRENT by lineage and is not accepted. Failed, blocked, unresolved, and not-run checks remain on the bundle. Provenance does not change that. CURRENT does not grant acceptance.
- Inventory discovery was achieved by names that already match the globs. The selector was not edited.
- The unstamped builders stay unstamped. A caller that uses them directly still gets an unstamped artifact. The two standard commands do not.
- Producer hashes are traceability. They are not a reproducible-build identifier. See §2. At 10:12:17 IST the Execution 13 producer hashes equalled the producer files. A later edit of either producer leaves the recorded hash as the emission hash.
- Independent verification is withheld. See the status table.
- Acceptance is withheld. See the status table.
- Nothing is running. See the status table.
- External readers remain unresolved. This session did not contact other sessions.
- The order file has no clause naming this slice. Authority is the direct Execution 13 order.
- The sealed Execution 12 nested-count sentence was left as sealed. This report's count is in §6.
- The census and lookup side files are not citation-inventory members.

### Drift after the pre-report comparison

At 10:17:16 IST, after the 10:12:17 rehash and after the 49-path comparison, `raw.md` was 7,598,411 bytes, SHA-256 `f6777eaa7759fe7ac027869b58eefa631fa5d41006ac2cf7faedbe8fd5d692a6`. That is 25,143 bytes larger than the preflight file. This slice did not open it and did not write it. The Execution 13 artifact bytes are unchanged. Explicit inspect after that mtime classifies `live_request_e13.json` STALE, because the recorded `raw.md` hash does not match disk, and classifies `live_citation_sample_e13.json` STALE because its parent is STALE. `safe_for_acceptance` is false on both. `inventory()` then has four STALE bundles, one HISTORICAL bundle, six HISTORICAL citations, one UNKNOWN citation, and two STALE citations. `select_current` raises `SelectionError` for both kinds because no CURRENT artifact remains. The CURRENT classification in §4 is the classification at 10:12:17 IST. The regression in §6 finished at 10:08:23 IST, while the recorded hash still matched. No suite was re-run after 10:17:16 IST. The Execution 13 live test expects STALE when a recorded hashed source mismatches disk.

## 9. Stop condition

This bounded slice is complete. The standard bundle command and the standard citation command emit the Execution 12 provenance contract and refuse to overwrite an existing destination. At 10:12:17 IST the new pair was the single CURRENT pair inside the existing inventory globs. At 10:17:16 IST `raw.md` moved again, and explicit inspect then classified that pair STALE. Execution 10, Execution 12, and the historical artifacts are byte-identical to the preflight. The selector and the acceptance rule are unchanged. Execution 14 was not started.

This report's own hash is outside the claim log and outside the protected-file proof above. Measure the file after this write.
Seal of the bytes above this line: 36785 bytes, SHA-256 `c5fa4b81f70f938986211fc1627486863f5a35f9199db251f68da15d6c855ce1`.
