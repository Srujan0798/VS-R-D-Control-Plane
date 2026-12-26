# Media's Second Brain — how I would build it

Vinay,

This is the build, from me to you. It is the order I would actually run: what is already measured, what the first slice is, and what stays a proposal until we both open it. Create and Invest stay a proposal. There is no price and no date in here.


---

## 1. Current Implementation State (What Exists Today)

### 1.1 Built and Verified Components

| Component | Location | Tests | Status |
|---|---|---|---|
| **Show Memory module** | `05_prototype/v2/show_memory/` | 33 unit tests PASS | Built, tested, frozen |
| **Browser workbench (UI)** | `05_prototype/v2/ui/` | 17 tests PASS + browser QA | Built, tested, frozen |
| **Scene Lab module** | `05_prototype/v2/scene_lab/` | 0 unit tests (defect recorded) | Built, mid-refactor, no unit tests |
| **Integrated slice** | `05_prototype/v2/integration/` | 22 integration tests PASS | Built, tested, frozen |
| **Frozen v2 evaluation** | `06_eval/v2/` | 17/17 cases PASS (graded by lead) | Graded, replay-verified |
| **Source ledger** | `02_evidence/P05_SOURCE_LEDGER.json` | 79-check verifier | RECONCILED_79_79_PASS on settled bytes |
| **Vinay quote record** | `02_evidence/workpackages/vinay/` | 19/19 exact match | Verified |
| **Stakeholder rules v3** | `02_evidence/workpackages/stakeholders/` | 27 rules, 6 sources, 84 exact matches | Verified PASS, not sealed |

### 1.2 Key Artifacts and Their Hashes (Frozen v2)

| Artifact | Path | SHA-256 (from freeze-check) |
|---|---|---|
| Frozen evaluation cases | `06_eval/v2/frozen_eval_v2.json` | `d315bb72afca3eaf173648a0259b1af1ca2e22516a4faa8d284d173c9c68a599` |
| Replay contract | `06_eval/v2/REPLAY_CONTRACT.md` | (tracked in freeze-check) |
| 16 sealed P05-002 baseline files | various | (verified unchanged by freeze-check) |
| Scene Lab adapter (lead) | `05_prototype/v2/integration/scene_lab_adapter.py` | (tracked in freeze-check) |
| Integrated adapter | `05_prototype/v2/integration/integrated_adapter.py` | (tracked in freeze-check) |
| Show Memory adapter | `05_prototype/v2/show_memory/eval_adapter.py` | (tracked in freeze-check) |
| UI replay adapter | `05_prototype/v2/ui/replay_adapter.py` | (tracked in freeze-check) |

### 1.3 What Is NOT Done

- No real client data ingested
- No model calls (local or remote)
- No deployment (local, cloud, or on-prem)
- No external contact or client validation
- No pricing or commercial terms
- Scene Lab unit test suite
- Fresh independent C review on final frozen bytes

---

## 2. Execution Phases and Gates

### Phase 0 — Foundations (Blocker Resolution)

**Objective:** Establish the legal, technical and organisational preconditions for real-data ingestion.

| Gate | Evidence Required | Owner |
|---|---|---|
| **G0.1 — Rights & Consent** | Signed data rights, consent, retention, residency per source class | Vinay / Client |
| **G0.2 — First User & Acceptance Owner** | Named individual, role, recurring decision they will use | Vinay / Client |
| **G0.3 — Source Inventory** | Scripts/video with episode/scene IDs + timecodes; episode to broadcast-date mapping | Client |
| **G0.4 — Taxonomy Workshop** | "emotion", "trope", "track", "high point" mean same thing to system and creative team | Srujan + Creative Lead |
| **G0.5 — On-Prem Envelope** | Hardware spec, operator, network topology | Client IT |

**Dependencies:** None — these are pure blocker resolution.  
**Duration:** Not time-bound — evidence-gated only.

---

### Phase 1 — Run Slice (Scene-Aligned Show Memory)

**Objective:** For a named episode set, every minute aligned or explicitly unalignable; creative reviewer accepts cited answers; replay byte-identical.

| Step | Description | Verification |
|---|---|---|
| **1.1** | Ingest real source (script + ratings) through deterministic pipeline | `python3 05_prototype/v2/integration/integrated_adapter.py --ingest --source <path> --verify-hash` (proposed future interface — module not yet factorised) |
| **1.2** | Scene Lab alignment on real data | Scene Lab module is mid-refactor; alignment currently exercised via `python3 05_prototype/v2/integration/scene_lab_adapter.py --align <dataset>` (adapter interface) |
| **1.3** | Show Memory learning ledger population | Show Memory module accepts aligned output via its internal API; population exercised via `python3 05_prototype/v2/show_memory/eval_adapter.py --populate --alignment <output>` (adapter interface) |
| **1.4** | Creative reviewer samples answers | `python3 05_prototype/v2/ui/replay_adapter.py --ask "..." --role creative --as-of <date>` |
| **1.5** | Replay verification | `python3 06_eval/v2/verifier_v2.py grade --candidate-dir <abs-path>` |

**Exit Gate (G1):** 
- Every minute in episode set aligned to scene OR explicitly reported as unalignable with reason
- Creative reviewer accepts cited answers on sampled set (documented acceptance)
- Abstention rate acceptable to reviewer
- `freeze-check` PASS; `grade` PASS; replay byte-identical

**Dependencies:** G0.1–G0.5 complete. Scene Lab unit test suite added (recommended before G1).

---

### Phase 2 — Create Options (Precedent & Recommendation)

**Objective:** Design partners rate recommendations specific and useful; audience simulation calibrated; repetition measure accepted.

| Step | Description | Gate |
|---|---|---|
| **2.1** | Extend content graph with pitch/track/arc entities | Graph schema migration + ingestion test |
| **2.2** | Implement precedent retrieval (lexical + semantic) | Measured recall on frozen paraphrase set |
| **2.3** | Add audience simulation (if in scope) | Calibrated against real focus-group findings |
| **2.4** | Repetition detection & measure | Accepted by design partners |
| **2.5** | Integration test with Run slice memory | End-to-end test on combined data |

**Exit Gate (G2):**
- Design partners rate recommendations specific and useful (documented)
- Any audience simulation calibrated against real focus-group findings before use
- Repetition measure accepted
- All Phase 1 gates still pass (no regression)

**Dependencies:** G1 complete. Phase 1 memory serves as training/calibration base.

---

### Phase 3 — Invest Options (Capital Bet Support)

**Objective:** Shadow-mode beside current practice; back-tested error beats human estimate.

| Step | Description | Gate |
|---|---|---|
| **3.1** | Longevity/fit estimation models | Defined target + back-test set |
| **3.2** | Production benchmark integration | Real production data ingested |
| **3.3** | Shadow-mode deployment | Runs beside current practice, no decisions affected |
| **3.4** | Back-test against hit-test set | Error beats current human estimate on agreed set |

**Exit Gate (G3):**
- Shadow-mode period complete beside current practice
- Back-tested error beats current human estimate on agreed hit-test set
- All prior gates still pass

**Dependencies:** G2 complete. Hit-test set (known-outcome shows) required from client.

---

## 3. Technical Dependencies & Build Order

```
PHASE 0: FOUNDATIONS
  G0.1 Rights --┐
  G0.2 First User ├─── All must complete before any Phase 1
  G0.3 Inventory --┤    real-data work
  G0.4 Taxonomy --┤
  G0.5 Hardware --┘

                              |
                              v

PHASE 1: RUN SLICE
  1.1 Real ingestion --┐
  1.2 Scene Lab align --┤
  1.3 Show Memory ------|--> G1: Creative acceptance + replay
  1.4 Review sampling --┤
  1.5 Replay verify ----┘

  Scene Lab unit tests RECOMMENDED before 1.2

                              |
                              v

PHASE 2: CREATE OPTIONS
  2.1 Graph extension --┐
  2.2 Precedent retrieval ├── G2: Partner rating + calibration
  2.3 Audience sim -------┤     (if in scope)
  2.4 Repetition measure -┘
  2.5 Integration test ---┘

                              |
                              v

PHASE 3: INVEST OPTIONS
  3.1 Longevity models --┐
  3.2 Prod benchmarks ----|--> G3: Back-test beats human
  3.3 Shadow mode --------┤
  3.4 Back-test ----------┘
```

---

## 4. Database & Infrastructure Decisions (Phase 0)

**Identity and time requirements from the company's actual data operation (first-party):**

- **Week boundary is Saturday to Friday** — not Monday–Sunday (Prashant interview, PRASHANT derived text). Every weekly aggregate, gate and report uses this boundary.
- **Show rows are not stable: specials get renamed**, so a straight name match fails (PRASHANT derived text). Show identity requires an alias/renames table resolved before any join; the deterministic layer owns it.
- **Episode planning runs 300–350 episodes with a ~200 break-even** (VEENA derived text; OVERALL_SOLUTION L45) — episode-level identity and learning granularity, not season-level.
- **Garden filter gate**: a pre-greenlight checklist runs before any pitch is written up (VEENA derived text; C17_DERIVED_TEXT L261) — the Create-phase gate must execute it with cited evidence before generating pitch material.
- **FGD/CATI (thousands of rows) is permission-bound and proposal-only**: shape and pointers only until explicit rights exist (OVERALL_SOLUTION L30; PRASHANT derived text; APARNA derived text).

No vendor selected yet. Selection criteria per capability:

| Capability | Required | Selection Gate |
|---|---|---|
| **Immutable object store** | versioning + hash verification; *reference implementation candidates* (not a vendor selection): S3-compatible APIs | G0.1 |
| **Relational store (SQL)** | row-level security, recursive CTEs; *reference implementation candidates* (not a vendor selection): PostgreSQL-family engines | G0.1 |
| **Full-text search** | Built-in `tsvector`/`tsquery` or OpenSearch | After G1 lexical baseline |
| **Vector index (if needed)** | HNSW/IVF, permission-filtered chunks, citation contract | After measured recall gap |
| **Loopback HTTP transport** | Existing (Python `http.server` + workbench) | Already built |
| **Browser workbench** | Local static + WASM or Electron | Already built |

**Decision process:** Requirements -> Measured baseline on synthetic -> Vendor evaluation -> Phase 0 gate.

---

## 5. Evaluation & Acceptance Gates (Per Phase)

### Permanent Gates (Every Phase)

| Gate | Check | Command / Verification |
|---|---|---|
| **Zero permission leakage** | No answer cites source requester cannot access | Deterministic verifier (to be implemented) over sampled answers; no standalone `verify_permissions.py` exists |
| **No probability in answers** | No `probability`, `confidence`, `P=` in output | `grep -r "probability\|confidence\|P=" output/` |
| **No single-spike causality** | No causal claim tied to one rating movement | Deterministic verifier (to be implemented) over all answers; no standalone `verify_causality.py` exists |
| **Citation resolvability** | Every citation -> source_registry with matching hash | Deterministic verifier (to be implemented); no standalone `verify_citations.py` exists |
| **Zero external calls** | No network egress from local slice | Deterministic verifier (to be implemented); no standalone `verify_network.py` exists |
| **Human decision right** | Every answer has `status` in {answered, leave_as_is, abstain, permission_denied} | Schema validation in answer assembly |

**Note:** The seven verification scripts listed in prior drafts (`verify_permissions.py`, `verify_causality.py`, `verify_citations.py`, `verify_network.py`, `ingest.py`, `align_dataset.py`, `populate.py`) **do not exist**. They are marked here as **proposed future interfaces** to be factorised from the existing adapter and module code once Phase 1 real-data work begins. The current working interfaces are the adapters listed in §7.1 of the Architecture document.

### Phase-Specific Gates

| Phase | Gate | Metric |
|---|---|---|
| **1 — Run** | Minute alignment coverage | every minute aligned **or explicitly reported unalignable**; no numeric coverage gate is invented — the actual gate is documented creative acceptance of sampled answers plus a reported abstention rate |
| **1 — Run** | Creative acceptance | Documented sign-off on sampled answers |
| **1 — Run** | Replay identity | `freeze-check` PASS + `grade` PASS byte-identical |
| **2 — Create** | Recommendation utility | Design partner rating >= threshold on specificity/usefulness (threshold to be agreed with partners) |
| **2 — Create** | Audience sim calibration | RMSE vs focus-group <= threshold (threshold to be agreed) |
| **3 — Invest** | Back-test error | MAE/RMSE beats human estimate on hit-test set |

---

## 6. Known Technical Debt & Required Fixes

### 6.1 Before Phase 1 Can Start (Blocking)

| Item | Description | Owner | Status |
|---|---|---|---|
| **Scene Lab unit test suite** | Module has 0 unit tests; defect: annotation row not in episode nor unresolved | Scene Lab lead | Not started |
| **Deterministic final-consolidation verifier** | New requirement: verify register self-exclusion, A/B/C classification completeness, integration summary accuracy | Integration lead | Not started |

### 6.2 Before Phase 2 (Recommended)

| Item | Description | Owner |
|---|---|---|
| **Lexical recall baseline** | Measure recall on frozen paraphrase query set before adding vector | Integration lead |
| **Permission regression suite** | Automated test matrix for all role x source_class combinations | Integration lead |

### 6.3 Ongoing

| Item | Description |
|---|---|
| **Scene Lab defect** | Annotation row declaring no episode counted as kept but neither placed nor unresolved — slice reports correctly but module should |
| **Verifier defect** | `verifier_v2.py commands` prints relative path but `cmd_grade` requires absolute — documented for independent C |

---

## 7. Integration Contracts (Already Built)

### 7.1 Online/Offline Handoff (Canonical)

**Location:** `08_hybrid/ONLINE_OFFLINE_HANDOFF.md` + `MERGE_MANIFEST.json`

**Status:** Promoted to canonical by integration lead v5. Pending independent C review.

**Key contracts adopted:**
- L1: Unexecuted work labelled `NOT RUN`
- L2: Unreadable Hack7/P01-P12 marked `BLOCKED`
- L3: Never claim full inspection from extracted text alone
- L4: Fixed response shape maps to existing H3 contract

**Rejected:** Second output tree, replacement framing, stored prompts, 90% persona claims, byte-lossless claim, confidential external queries, LLM greenlight.

### 7.2 Protocol Adoption (R1)

**Location:** `03_research/workpackages/protocol_adoption/`

**Decisions:** 43 ADOPT_NOW, 17 MERGE, 5 REFERENCE, 3 REJECT, 11 DUPLICATE.

**Key:** No second protocol stack. Existing protocols operationalised.

---

## 8. Source Consolidation Traceability

**Register:** `02_evidence/P05_SOURCE_CONSOLIDATION_REGISTER.json`

| Class | Count | Action |
|---|---|---|
| **A: Original Company Immutable** | 22 | Preserved byte-identical; never moved/renamed/deleted |
| **B: Vinay Cloud Reference** | 8 | Retained in main source collection; independently available; never retired |
| **C: Derived AI/External Agent** | 167 | Helper research: processed Inspect→Analyze→Compare→Extract→Integrate/Reject→Validate→Record; retirement only with L1 approval |
| **Excluded (governance/quarantine)** | 26 | Control packets, owner events, manifests/verification records, normalized call events, quarantined duplicates |
| **Total inventoried sources** | 223 | 129 canonical-ledger rows + 94 external-agent sources found by the two-method inventory and the R5/meta accounting correction (register rows 170 → 223); workspace working artifacts accounted separately in the register |

**Integration summary:**
- All A sources: hashes captured pre-consolidation; proven unchanged at completion
- All B sources: retained independently; approach integrated where useful
- All C sources: sequentially processed through Inspect->Analyze->Compare->Extract->Integrate->Validate->Record->Archive
- Redundant C retirement: staged in register first; L1 verifies coverage and approves exact retirement set before archive move

**Important:** The Source Consolidation Register is an **internal traceability artifact**. It is **not a Vinay deliverable** and is not presented as such. Its hashes are for internal reproducibility only; the register excludes itself from its own hash inventory by design.

---

## 9. Owner/Client Inputs Required (The Real Blockers)

| # | Input | Required For | Status |
|---|---|---|---|
| 1 | Named first user + acceptance owner | Phase 0 (G0.2) | UNKNOWN |
| 2 | Data rights, consent, retention, residency (written) | Phase 0 (G0.1) | UNKNOWN |
| 3 | Source inventory: scripts, video, episode/scene IDs, timecodes, broadcast mapping | Phase 0 (G0.3) | UNKNOWN |
| 4 | Minute-rating history beyond launch month + metric definitions + gaps | Phase 1 evaluation | UNKNOWN |
| 5 | Raw focus-group material + decks | Phase 2 calibration | UNKNOWN |
| 6 | Show DNA docs, arc decks, emotion taxonomy (as documents) | Phase 0 (G0.4) | UNKNOWN |
| 7 | Earlier model's inputs/outputs (esp. wrong judgement) | Phase 1 negative test set | UNKNOWN |
| 8 | Hit-test set (known-outcome shows) | Phase 3 back-test | UNKNOWN |
| 9 | Role map (who sees what, incl. finance/deal) | Phase 0 permissions | UNKNOWN |
| 10 | On-prem hardware envelope + operator | Phase 0 (G0.5) | UNKNOWN |
| 11 | **Commercial terms & pricing** | All phases (Vinay owns) | VINAY |

---

## 10. What This Blueprint Does Not Claim

- It does not claim a timeline — all phases are evidence-gated, not date-gated
- It does not claim client acceptance or validation of any kind
- It does not claim production readiness or deployment commitment
- It does not claim Scene Lab is production-ready (unit tests missing, defect recorded)
- It does not claim independent C review is complete (pending on final frozen bytes)
- It does not claim any vendor, model, or hardware selection
- It does not claim pricing or commercial terms (Vinay owns)
- It does not claim the seven proposed verification scripts exist — they are interfaces to be factorised

---

## 11. Verification Commands (Reproducible)

```bash
# From /Users/srujansai/Desktop/Media Second Brain

# 1. Frozen evaluation freeze-check
python3 06_eval/v2/verifier_v2.py freeze-check
# Expected: FREEZE CHECK: PASS; 16 sealed P05-002 files, changed/missing: none

# 2. Oracle self-test
python3 06_eval/v2/verifier_v2.py selftest
# Expected: SELFTEST: 17/17 oracle cases passed

# 3. Show Memory unit tests
python3 -m unittest discover -s 05_prototype/v2/show_memory -p 'test_*.py'
# Expected: 33 tests OK

# 4. UI workbench tests
python3 -m unittest discover -s 05_prototype/v2/ui/tests -p 'test_*.py'
# Expected: 17 tests OK

# 5. Integrated slice tests
python3 -m unittest discover -s 05_prototype/v2/integration -p 'test_*.py'
# Expected: 22 tests OK

# 6. Schema examples
python3 04_variants/workpackages/schema/examples/check_examples.py
# Expected: records: 74, invariant checks: 1636, failures: 0, PASS

# 7. Vinay quote verification
python3 02_evidence/workpackages/vinay/verify_quotes.py
# Expected: 19/19 quotes exact-matched

# 8. Stakeholder rules verification
python3 02_evidence/workpackages/stakeholders/verify_rules.py
# Expected: PASS 27 rules, 6 sources, 84 exact quote matches, 0 errors

# 9. Source ledger coverage (RECONCILED on settled bytes)
python3 02_evidence/workpackages/source_ledger/verify_coverage.py
# Expected: 79/79 PASS (RECONCILED_79_79_PASS)

# 10. Integrated adapter run (example V16)
python3 05_prototype/v2/integration/integrated_adapter.py \
    --fixtures 06_eval/v2/fixtures/v2_fixtures.json --case V16
# Expected: Structured answer with citations, status: answered

# 11. Source consolidation register validation
python3 -c "
import json
r = json.load(open('02_evidence/P05_SOURCE_CONSOLIDATION_REGISTER.json'))
print(f'Total sources: {len(r[\"sources\"])}')
print(f'A: {r[\"classification_totals\"][\"A\"]}, B: {r[\"classification_totals\"][\"B\"]}, C: {r[\"classification_totals\"][\"C\"]}')
print(f'Integrated claims: {len(r[\"integration_summary\"][\"integrated_claims\"])}')
print(f'Preserved immutable: {len(r[\"integration_summary\"][\"preserved_immutable\"])}')
print(f'Retained references: {len(r[\"integration_summary\"][\"retained_references\"])}')
"
```

---

## 12. Next Actions (Priority Order)

1. **Implement deterministic final-consolidation verifier** — verifies register self-exclusion, A/B/C classification completeness, integration summary accuracy
2. **Commission fresh independent C review** on final frozen bytes (source/provenance/coverage + proposal/architecture/implementation consistency)
3. **Both reviewers PASS** -> freeze final byte set with hashes
4. **Write P05-2026-12-11-005-FINAL-CONSOLIDATION return** with exact inventory/classification/integration/retirement counts, verifier outputs, final hashes, reviewer identities/verdicts, remaining owner/client gates, NOT SENT status
5. **Present final proposal package to Vinay** (three canonical documents + register)

---

*End of Final Implementation & Integration Blueprint*