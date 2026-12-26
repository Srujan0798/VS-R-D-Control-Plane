# P05-B4 — Technical proposal brief (workpackage index)

**Worker:** replacement `P05-B4-TECHNICAL-PROPOSAL` (v2)
**Active packet:** `P05-2026-12-11-003A`
**Expansion packet:** `P05-2026-12-11-004A-EXPANSION` — sha256 `8a62479117f6711a683b9efd2b4d520f2f5b15ab1878387c60aca43a494c830d` (verified on disk)
**Date:** 2026-12-11
**Owner of integration:** P05 lead `0f3ca065-81df-4349-959d-c80e069ce054`
**Status:** proposal content ready for lead review. Nothing here is client-accepted, approved, priced, sent or deployed.

## What this is

Decision-ready technical proposal content in Srujan's voice, built from the Dec 11 meeting and the evidence that exists on disk today. It is written to be lifted into the owner proposal if the lead wants it, and to be defensible if the client's technical reviewer reads it line by line.

Two audiences, one document set:

| File | Reader | Length | Purpose |
|---|---|---|---|
| `00_OWNER_NARRATIVE.md` | Vinay / owner | ~2 pages | Plain-language story: the real problem, what I'd build first, what I'm holding back, what I need. |
| `01_TECHNICAL_PROPOSAL.md` | Vinay, then the client's technical reader | ~8 pages | The high-level technical proposal: architecture, responsibilities, stores, evaluation, phases, privacy, risks. |
| `02_ARCHITECTURE_APPENDIX.md` | A working engineer | ~10 pages | The detail behind every sentence in the proposal: contracts, rules, state machines, evolution triggers, build/buy, rollback. |
| `03_EVIDENCE_REGISTER.md` | Reviewer / independent C | tables | Every claim, its label, its locator and its file hash. |
| `03_EVIDENCE_REGISTER.json` | Machine check | machine-readable | Same register, used by `verify_brief.py`. |
| `RETURN.md` | P05 lead | short | Files + hashes, integration notes, defects found, what the lead must decide. |
| `verify_brief.py` | Anyone | script | Reproduces the hashes, the labels and the forbidden-content scan. |

## Scope boundaries held in this workpackage

- **No** canonical file edited. `07_proposal/P05_OWNER_PROPOSAL_DRAFT.md`, `01_charter/`, `02_evidence/`, `03_research/`, `04_variants/`, `05_prototype/`, `06_eval/`, `STATUS.log` and `05_returns/` are untouched by this lane.
- **No** price, currency figure, cost estimate, commercial term or pricing model.
- **No** claim that a POC is client-required. The meeting says the opposite (`DEC11:37`).
- **No** simulated-audience accuracy claim, star score or bare percentage scorecard.
- **No** claim of client acceptance, production readiness or production deployment.
- **No** real client data, client identity, external contact, model download/training, git push or deletion.
- Every pilot, KPI, target and timeline statement is labelled `PROPOSAL_ONLY` or `INFERENCE`, with its source.

## Verify

```bash
cd "/Users/srujansai/Desktop/Media Second Brain"
python3 07_proposal/workpackages/technical_brief/verify_brief.py
```

The script checks:

1. every source hash in the evidence register against the file on disk;
2. that every registered claim carries an allowed evidence label;
3. that no forbidden content appears (price or currency, star-score totals, simulated-audience accuracy figures, "client requires a POC", client identity, production-readiness claims);
4. that the implementation-status claims in `02_ARCHITECTURE_APPENDIX.md` §12 still match disk state (v1 results, v2 test counts, frozen-but-ungraded eval).

Exit code 0 = all checks pass. It is read-only and writes nothing.

## One-paragraph summary for the lead

The proposal says: build one governed memory, run it first on running shows, and make everything the system says traceable to a source version. Code and relational stores own identity, joins, timecodes, permissions, expiry and citation. ML is admitted only against a named benchmark. LLMs explain and draft, never produce a number, never write canonical memory. Humans own the creative call and confirm every learning. Slice 1 is Show Memory plus Scene Lab on fabricated data, which already exists and is measured where it can be measured; Create and Invest are named as gated later options, not promises. Pricing stays with Vinay.

## Honest state of the implementation at the time of writing

| Item | State | Evidence |
|---|---|---|
| v1 sealed baseline | 10/10 frozen cases pass, mean 0.389 ms, 0 external calls | `06_eval/RESULTS.json` |
| v2 Show Memory module | 33 tests pass | `python3 -m pytest 05_prototype/v2/show_memory -q` |
| v2 Scene Lab determinism | reordered fixture yields identical digest `sha256:1af31a67…1baf8` | command in appendix §12 |
| v2 frozen evaluation | frozen and hash-checked, **not yet graded** (no candidate outputs, no `RESULTS_V2.json`) | `06_eval/v2/verifier_v2.py freeze-check` → PASS |
| v2 UI test suite | 17 tests pass, including the V14 replay/UI contract test | `python3 -m pytest 05_prototype/v2/ui -q` |
| Real-data run, any model call, any deployment | **not run**, blocked by design | `003A.excluded_scope`, `003A.instructions[6]` |

Status is read from disk at verification time. Earlier in this session the UI suite was failing (a missing `ExampleAdapter` export and an unimported `ModuleAdapter`); both were fixed in the UI workstream while this brief was being written, and the brief now records the passing state. `verify_brief.py` re-checks every status claim on each run and reports `STALE` if disk and brief disagree, because a proposal that overstates its own evidence is the exact failure this project exists to fix.