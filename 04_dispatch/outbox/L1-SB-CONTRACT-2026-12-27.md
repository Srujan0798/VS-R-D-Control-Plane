# SKILLS — ALWAYS ON (boss list 2026-10-13)

`/graphify` · `/catchup` · `/readchk` · `/nba` · `/factchk` · `/mandela` · `/ssotize` · `/laya-gate` · `ecc:deep-research` · `ecc:research-ops` · `ecc:ecc-guide` · `ecc:ecc-recipes` · `ecc:market-research` · `ecc:scientific-thinking-literature-review` · `ecc:eval-harness` · `ecc:benchmark-methodology` · `ecc:pytorch-patterns` · `ecc:mle-workflow` · `ecc:verification-loop` · `ecc:unified-memory` · `ecc:terminal-ops` · `ecc:council-multi-model` · `ecc:living-docs-governance` · `ecc:santa-method` · `ecc:loop-design-check` · `ecc:security-review` · `ecc:product-lens` · `ecc:operator-approval-loop` · `ecc:cost-tracking` · `superpowers:systematic-debugging` · `superpowers:verification-before-completion` · `superpowers:dispatching-parallel-agents` · `workflow-authoring` · `anthropic-skills:docs`.

The project-provided `scripts/skill_catalog_guard.py` is not present in this control-plane workspace; `/laya-gate` and `workflow-authoring` skill files were not found in the installed paths searched. Treat these as catalog/tooling gaps, not as loaded or invoked skills. Use only installed, relevant skills and record actual invocation evidence in the L0 return.

# P05-VC2-COMPLETION — Complete Version Contract

**Issued:** 2026-12-27 IST  
**Owner:** L1-SB, Media Second Brain (P05)  
**Executor:** L0-SB, inside `/Users/srujansai/Desktop/Media Second Brain`  
**Status:** `IMPLEMENTED` in parts, with a verified D4 regression; overall contract remains open until L0 supplies the evidence bundle below.  
**Boundary:** P05 only. MediaCell (P04) is a separate project and must not be merged into this work.

## 1. Product outcome

Deliver an auditable P05 completion slice where D4 and D5 records pass through their real project ingestion/alignment paths, become schema-valid canonical records, and are covered by automated valid and negative tests; archive/alias claims are backed by complete checksummed manifests and readable pointers; and the commercial definition distinguishes owner intent, Vinay's evidenced expectation, and a market hypothesis with unsupported facts marked unknown. Preserve the previously passing verifier and frozen evaluation evidence.

This contract completes and reconciles the prior P05-VC2 work. It does not authorize production deployment, external communication, client-data ingestion, `git push`, or destructive cleanup.

## 2. Baseline independently inspected by L1

Project root: `/Users/srujansai/Desktop/Media Second Brain`.

### D4/D5 bridge

- L0's readiness audit reports `memory.py` exposes `get_canonical_records()` and D5's suite passes 25/25, but canonical projections are not eagerly attached/cached during ingest.
- `align.py` canonicalizes the public alignment result in-place. L0 measured that this strips fields used by downstream P05 code and adds duplicate top-level `record_id` fields after wrapping. `test_records_against_schema.py` crashes with `KeyError: 'kind'`; the D4 suite has 52 failing checks/subchecks and 16 passing.
- The earlier `test_bridge_pytest.py` result (4 passed) is insufficient: its D4 test accepts the broken wrapped output but misses downstream compatibility, globally unique IDs, and outer-wrapper pollution. Existing valid/negative coverage plus `test_negative_additional_properties.py` reports 43 passing integration tests, which does not close the D4 regression.
- The pinned schema remains unchanged at SHA-256 `333dd6425b422de5c010fe9a082b5653b80bc5e38b487b0975d0d5f02aa11477`. The W4 hypothesis that a provenance field is missing is incorrect. Do not edit the schema or frozen eval v2 to accommodate the integration defect.

### Alias and stray-directory evidence

- The three alias files exist at `90_ARCHIVE/p05_retired_aliases/`; recomputed alias hashes are `00a68733…`, `8f1154df…`, and `da214470…`. They byte-match the corresponding canonical files found under `10_DELIVERABLES_AND_HANDOFF/` (the first also matches `01_OFFICIAL_SOURCES/P05_HANDOFF_CANONICAL/`).
- L0 independently confirms no `shasum -a 256 -c`-verifiable `MANIFEST.sha256` exists in the alias folder or either Dec 25/Dec 27 stray-consolidation folders. The existing `MANIFEST_P4d_stray_consolidation.md` hash is `6962c9f4…`; its presence is not a checksummed `MANIFEST.sha256`.
- `90_ARCHIVE/stray_consolidation_P4d_2026-12-27/` is a 29-file mirror of the 29-file Dec 25 tree. The source directories `90_ARCHIVE/superseded/_archive_2026-12-23/Brain/` and `Second/` still exist. The Dec 27 status/pointer claim that consolidation is complete is therefore unsupported as stated.
- L1 inspection was read-only. Do not delete either copy or any source directory to make the report appear clean.

### Commercial brief

- `P05_COMMERCIAL_BRIEF.md` exists and has A/B/C sections. L0 confirms it misattributes P05's local 283-line `raw.md` as CP owner IDs O-0001–O-1249, lacks exact file:line citations and confidence/`NOT MEASURED` labels, and omits a complete testable offer/demo/pricing/pilot/channel/cost/ROI hypothesis. It is a draft, not an accepted commercial definition.
- The P05 worker transcripts show W1 bridge edits and a 4-case pytest run; W2 alias hash checks, a second archive copy, a pointer and a status note, but no `MANIFEST.sha256` or movement/verified consolidation of the remaining `Brain/` and `Second/` sources; W3 drafted the brief; W4 wrote an evidence-loop note and baseline claims but did not close the bridge or hygiene evidence gaps. Worker transcripts are historical evidence, not proof that workers remain active.

## 3. Work package A — native D4/D5 bridge and regression proof

### Required result

1. Fix the D4 regression without changing the pinned schema. Preserve the raw candidate record contract used by `outcome_emotion_engine` (`kind`, `signal_type`, `citation`, `assertion_status`, `claim`, `payload`, and existing callers). Expose canonical schema projections as a distinct field/interface instead of replacing the raw records.
2. Assign stable, globally unique D4 record IDs before canonicalization. Prove canonical projections contain the proper inner IDs and no extra top-level properties. Do not mutate canonical wrappers after validation.
3. Prove D5 fixture ingestion through `AppendOnlyMemory.ingest_source_file()` and its public canonical-record interface returns exactly 16 schema-valid records without changing append-only JSONL/hash-chain behavior. Decide whether eager projection is required for reliable callers and document the chosen interface; do not imply ingest performs work it does not perform.
4. Prove D4 fixture alignment through the public `align_directory()` path returns all 23 raw records with the legacy contract intact plus 23 schema-valid canonical projections through the distinct canonical interface.
5. Expand automated pytest coverage for both valid paths, a missing-required-field negative case, an extra-property rejection case, globally unique ID round-trip, and zero outer-wrapper pollution. Keep the existing `additionalProperties:false` negative cases.
6. Update `test_records_against_schema.py` so it distinguishes raw-input baseline diagnostics from the canonical projections and exits 0 on a correct integration. Do not conceal or relabel expected raw-flat-input failures as canonical-output failures.
7. Preserve frozen eval v2. Do not modify the pinned schema, frozen v2 fixture, verifier, or sealed files. If an existing test or status is inaccurate, correct the implementation/test/status through the normal versioned process and identify changed hashes.

### Acceptance evidence

- `python3 -m pytest 06_IMPLEMENTATION/institutional_memory -v --tb=short` — exit 0, all tests pass.
- `python3 -m pytest 06_IMPLEMENTATION/outcome_emotion_engine -v --tb=short` — exit 0, all tests pass; specifically demonstrate the previously broken D4 fields/callers are restored.
- `python3 -m pytest 06_IMPLEMENTATION/integration_checks/test_bridge_pytest.py 06_IMPLEMENTATION/integration_checks/test_negative_additional_properties.py -v --tb=short` — exit 0, all tests pass.
- `python3 -m pytest 05_ARCHITECTURE/domain_contract_v1.0 -v --tb=short` — exit 0, all tests pass.
- `python3 06_IMPLEMENTATION/integration_checks/test_records_against_schema.py` — exit 0; report raw-input diagnostics and canonical-output pass counts separately. Raw flat-input diagnostics must not be presented as canonical-path failures.
- `python3 10_DELIVERABLES_AND_HANDOFF/VERIFIER_V2.VERIFY.py` — exit 0, 13/13 clean, if that exact path remains present; if the project uses a different current path, report the actual path and reconcile the contract reference rather than silently substituting an unrelated v2 self-test.
- Run frozen eval v3 `selftest`, `freeze-check`, and `grade` with the absolute candidate directory. Require 17/17 on selftest and grade, freeze-check pass, and unchanged sealed v3 hashes. Also prove frozen v2 hashes are unchanged.
- Include exact commands, environment/interpreter and pytest version, exit codes, concise output, changed-file list, and fresh SHA-256 for every changed artifact and frozen manifest member.

## 4. Work package B — aliases, archive and pointer integrity

### Required result

1. Create and verify `90_ARCHIVE/p05_retired_aliases/MANIFEST.sha256` covering the three `.alias` files and their canonical counterparts. Add a pointer in that folder explaining why they are retired, where canonical documents live, and the exact verification command.
2. Create and verify `MANIFEST.sha256` files in both `90_ARCHIVE/stray_consolidation_P4d_2026-12-25/` and `..._2026-12-27/`. Include every file represented in each archive tree except the manifest itself. Reconcile the Dec 27 mirror against Dec 25 by hash and state clearly which is the original archive and which is a copied snapshot.
3. Inventory and hash every file and empty directory under `90_ARCHIVE/superseded/_archive_2026-12-23/Brain/` and `Second/`. Preserve originals. Copy or map contents into the dated consolidation only where that creates a clear archival record; identify already duplicated files by hash instead of claiming new consolidation. `Second/` may be empty, but verify and record that fact.
4. Add/repair pointers so source paths, archive paths, date/reason, preservation status, manifest paths, and reproducible verification commands are explicit. Resolve the duplicate root `POINTER_stray_consolidation.md` / `POiNTER_stray_consolidation.md` ambiguity by manifesting both or documenting the canonical pointer while preserving both. Do not delete either without owner authorization.
5. Run `shasum -a 256 -c` for all three manifests, report exact file counts and exits, and show source-to-archive equality for copied files. A Markdown inventory with a hash is not a substitute for `MANIFEST.sha256`.

### Acceptance evidence

- Two independently verifiable `MANIFEST.sha256` files: one for retired aliases and one for the dated stray archive.
- Both pointer documents resolve to actual files and accurately describe preserved originals, duplicate copies, and remaining limitations.
- No unbacked deletion, no data loss, no claim that source directories were removed if they remain.

## 5. Work package C — three-way commercial definition

Repair `P05_COMMERCIAL_BRIEF.md` and its status record into a concise, source-traceable product/commercial hypothesis with three clearly separated sections:

### A. Owner intent

Use the original owner statements and project-local raw record IDs/lines, preserving quote/paraphrase distinctions. State the desired creative-process second brain, sourced answers, continuity/learning and autonomy requirements only to the level the source supports. Map each key requirement to a product artifact or measurable acceptance test. Separate owner directives from agent interpretation.

### B. Vinay's expectation and relationship context

Use primary call/chat records and stable source pointers, with timestamp or record ID and exact file path. Verify each asserted request, scope and context. Clearly label “requirements PDF not found / not received” or other missing evidence as unresolved; do not convert absence into a confirmed stakeholder fact. Keep confidentiality and owner-controlled communications explicit. Do not contact Vinay or any other external party.

### C. Real market/commercial fit

Mark buyer segment, pain, alternatives, channel, deployment/support/privacy/licensing, cost, willingness to pay and ROI as measured facts, sourced claims, or hypotheses. Remove unsupported certainty such as “willingness-to-pay: High.” State unknowns as `NOT MEASURED` or `UNKNOWN`. Propose one testable offer/pilot hypothesis (buyer, problem, demo/proof, pricing/packaging hypothesis, onboarding, success metric and next owner-controlled validation step) without invented customers, revenue, cost savings or market validation.

Keep the work strictly P05; do not borrow MediaCell (P04) buyer, client or acceptance evidence. An internal draft for owner review is acceptable; no outbound communication is part of this contract.

### Acceptance evidence

- Each material sentence or bullet cites a stable source ID and resolvable path/line (or labels it a hypothesis/unknown).
- Primary-source references are checked against the actual record. Resolve the current brief's C16/C17 and R015/R016 ambiguity or remove those references.
- One compact requirement-to-evidence / hypothesis-to-test table; no pricing or willingness-to-pay assertion without evidence.
- Fresh hash and an honest change summary.

## 6. Complete return bundle to L1

Write/update the project return at `05_returns/p05_media_second_brain/L1-SB-RETURN-2026-12-27.md` in the project workspace. Include:

- Contract ID and task-by-task status using the governing vocabulary (`NOT_STARTED`, `IMPLEMENTED`, `TESTED`, `INDEPENDENTLY_VERIFIED`, `STAKEHOLDER_REVIEW_READY`, `ACCEPTED`, `BLOCKED`, `FAILED`, `SUPERSEDED`).
- Exact artifacts, fresh hashes, commands, versions, exits and metrics; before/after state; failures found and corrections made.
- Real L0/worker session IDs and current states only if observed in the active runtime. Label transcript-derived worker IDs as historical. Include Hack7/skill invocation evidence only for capabilities actually invoked and logs actually present.
- Explicit open gaps, who owns the next action, and the next acceptance/commercial step. Do not treat report presence, worker count, copied folders, or prior status text as completion.
- Confirm frozen eval v2 is untouched and P04 remains separate.

## 7. Execution and communication boundary

L0 owns execution, worker decomposition/routing, integration, tests and project folder hygiene. L1 owns this product outcome and evidence acceptance. Do not ask L1 to run project code or tests. Do not send external messages, deploy, push, delete, or remove source directories. Preserve all source records and historical worker transcripts.

Return to L1 only when the complete bundle is integrated, or immediately if a genuine blocker prevents completion. Include the precise blocked check and the evidence needed to unblock it.
