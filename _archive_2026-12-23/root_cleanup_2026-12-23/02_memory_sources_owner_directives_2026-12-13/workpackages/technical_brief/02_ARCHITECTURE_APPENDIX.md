# Architecture appendix — detail behind the proposal

**Companion to:** `01_TECHNICAL_PROPOSAL.md`
**Status:** design detail for the first slice. No vendor, model, GPU, cloud or price is selected here.
**Rule of this appendix:** if a statement is not reproducible from a file on disk or a command in §12, it is labelled `INFERENCE` or `UNKNOWN`.

---

## 1. Scope of the design

**In scope:** the logical architecture for a governed memory that answers creative questions with cited evidence, the first slice that proves it (Scene Lab + Show Memory + Ask + learning ledger), the deterministic/ML/LLM/human boundaries, storage and retrieval choices, evaluation and gate design, privacy envelope, failure semantics, and the evolution triggers that would justify more machinery later.

**Out of scope:** provider selection, framework selection, model choice, GPU sizing, deployment topology, pricing, pilot commitment and production use.

**Design principle that drives everything else:** every additional store, index or model must close a named requirement that the simpler path cannot. Complexity is admitted by evidence, not by taste.

## 2. Component map and trust boundaries

```
[Local browser workbench]   [CLI / replay]
            \                   /
             \                 /
        [Application boundary]
        - request validation (types, enums, lengths, unknown fields rejected)
        - role and scope resolution (never inferred from query text)
        - workflow + as_of selection
        - error-to-outcome mapping
                    |
   +----------------+-----------------+
   |                |                 |
[Source registry] [Scene alignment] [Show Memory + ledger]
 - identity        - timecode joins   - scoped claims
 - hash/version    - unresolved       - status machine
 - locator         - defect records   - propose / review / feedback
 - rights/class    - replay digest
   |                |                 |
   +----------------+-----------------+
                    |
        [Permission-aware retrieval]
         - filter before search
         - exact / lexical
         - scope + time filters
         - expiry / conflict evaluation
                    |
        [Deterministic answer assembler]
         - citation resolution against registry
         - support / counter-evidence
         - unknowns / missing joins
         - abstention + human gate
                    |
        +-----------+------------+
        |                        |
[Optional bounded wording]  [Audit / replay record]
 - no canonical writes       - hashes, inputs, outputs, role
 - citation-checked          - no external call
 - abstains on mismatch
```

**Trust boundaries.** Each is a place where untrusted content crosses into a trusted decision, so each needs a named control rather than a convention.

| Boundary | Untrusted side | Control |
|---|---|---|
| User → application | Query text and every user-supplied field | Validate types/enums/lengths; reject unknown fields; permission never inferred from query |
| Application → source registry | File bytes and extracted values | Hash on intake; schema validation; source/version/effective date attached at write |
| Application → relational stores | Ambiguous aliases, duplicate keys, malformed times | Deterministic validation; duplicate resolution rules; unresolved buckets instead of silent merges |
| Stores → retrieval | Restricted rows, side-channel counts | Filter before search and ranking; withhold restricted existence entirely |
| Evidence → answer assembler | Generated wording | Schema validation; citation existence check; forbidden-language scan; abstain on failure |
| Model adapter → application | Model output | Permission-filtered input; no write authority; model/prompt hash logged; citation verification; human gate |
| Runtime → audit | Log content | Identifiers, hashes, roles and outcomes only; no unnecessary source text or secrets |
| Product runtime → control plane | Orchestration state | Separate processes; control-plane state is never a product dependency |

`SUPPORTED_SYNTHESIS` from `B1-REQ §3.2`, consistent with `003A.instructions[6]` on the on-prem/no-third-party envelope.

## 3. Canonical identifiers

| Entity | Shape | Rule |
|---|---|---|
| Source | `SRC-<STABLE_ID>` | Stable across versions |
| Source version | `SRC-<STABLE_ID>@<VERSION>` | Version is mandatory in every citation |
| Source span | `SPAN-<STABLE_ID>` | Locator + version immutable |
| Show | `SHOW-<STABLE_ID>` | Stable across episodes |
| Episode | `EP-<SHOW>-<EPISODE>` | Unique inside show |
| Scene | `SCN-<SHOW>-<EPISODE>-<SCENE>` | Missing ID becomes an unresolved sentinel, never a generated identity |
| Learning claim | `LM-<STABLE_ID>@<VERSION>` | Version is part of the citation |
| Decision | `DEC-<STABLE_ID>@<VERSION>` | Human decision, append-only revision |
| Feedback | `FB-<STABLE_ID>` | Pending until a human resolves it |
| Alignment run | `ALIGN-<DATASET>-<CONTENT_HASH>` | Same content + config must reproduce the digest |

A citation is valid only when the ID/version exists, the hash matches the registered version, and the caller may access it. **A source ID without a version is invalid.** `OBSERVED_SOURCE`: `B1-REQ §4.1`.

Existing worker fixtures use their own frozen identifiers (for example `SC-FAB-102@v2`, `LM-FAB-02@v1`). The integration adapter preserves those exactly rather than rewriting them to the shape convention — rewriting a frozen identifier would invalidate a frozen citation.

## 4. Record contracts

### 4.1 Source

```json
{
  "source_id": "SRC-...",
  "version": "v1",
  "sha256": "<64 lowercase hex>",
  "media_type": "application/json",
  "origin": "fabricated",
  "confidentiality": "public_synthetic",
  "status": "current",
  "effective_date": "2026-12-11",
  "rights_id": "RGT-...",
  "locator": {"type": "sheet_cell", "sheet": "...", "cell": "..."}
}
```

`rights_id` is required even for fabricated data, so the contract does not need changing the day real data is approved. `origin` must be `fabricated` in this environment.

### 4.2 Scene

```json
{
  "scene_id": "SCN-...",
  "show_id": "...", "episode_id": "...", "scene_index": 3,
  "start_tc": "00:12:30:00", "end_tc": "00:14:05:00",
  "synopsis": "...", "characters": [], "emotion_tags": [], "trope_tags": [],
  "source_id": "...", "source_version": "v1",
  "mapping_method": "declared|parsed|manual",
  "mapping_confidence": "high|medium|low|none",
  "reviewer": "...", "status": "current"
}
```

`mapping_confidence` is deliberately qualitative. A numeric confidence on a parsed timecode is exactly the false precision §12 of the proposal forbids.

### 4.3 Learning claim

```json
{
  "claim_id": "LM-...", "version": "v1",
  "statement": "...",
  "claim_type": "observation|correlation|causal_hypothesis|craft_judgment|recommendation|model_output",
  "decision_area": "story|track|making",
  "option": "...", "outcome": "worked|not_worked|mixed",
  "scope": {"show_ids": [], "episode_ids": [], "scene_ids": [],
            "market": [], "audience_segment": [], "period": {"from": null, "to": null}},
  "supporting_evidence": [], "counterevidence": [],
  "confidence": {"type": "evidence_coverage", "level": "partial",
                 "basis": "one fabricated observation"},
  "owner": "...", "approver": null,
  "status": "proposed",
  "valid_from": "...", "valid_to": null, "review_date": "...",
  "supersedes": null, "permission": "internal", "required_role": null,
  "revision_history": []
}
```

Rules that are enforced, not documented:

- agent proposals always carry `status: proposed` and `approver: null`;
- confirmation requires an authorised human, a timestamp and a review date;
- **scope is mandatory** — an unscoped claim cannot support a recommendation;
- there is no `probability` field to populate, deliberately;
- support and counter-evidence each resolve to source ID + version + locator;
- past `review_date` yields a review/expired *view*; the stored status is not silently rewritten.

### 4.4 Metric observation and decision

```json
{ "series_id": "...", "show_id": "...", "episode_id": "...",
  "minute_start": 0, "minute_end": 1, "market": "...", "segment": "...",
  "metric_name": "rating", "metric_value": 0.0, "unit": "TVR",
  "source_id": "...", "source_version": "v1" }
```

Metrics are observations, never conclusions. A decision record (`DEC-`) is a human artefact: who decided, what they decided, which claims they were shown, and what happened. That record is what turns a memory into an institution.

### 4.5 Answer

```json
{
  "outcome": "evidence_worked|evidence_not_worked|evidence_mixed|leave_as_is|pending_review|abstain_review_due|abstain_conflicting_evidence|abstain_no_evidence|permission_denied",
  "citations": ["SRC-...@v1"],
  "support": [], "counterevidence": [], "unknowns": [], "missing_joins": [],
  "recommendation": null,
  "human_decision_required": true,
  "rationale": "...",
  "limits": "...",
  "provenance": {"input_hashes": {}, "config_hash": "...", "replay_digest": "..."},
  "external_calls": 0
}
```

`recommendation` may be descriptive or `leave_as_is`. It is never a probability, never a score, never a final creative action. `human_decision_required` is explicit for any creative change, learning confirmation, rights decision or consequential use.

## 5. Scene alignment rules

The hardest engineering in this project is alignment, and the source material says so directly (`SOL:116`). The rules are therefore written as testable statements.

1. Minute offset = `observed_at − broadcast_at`, both carrying an explicit timezone/offset.
2. Scene interval is half-open `[start, end)`. A minute belongs to a scene only if its **start** falls inside the interval.
3. `boundary_status: open_end` means minutes at or after `start` are **unassigned** with a reported join gap. They are never attached to the previous scene or to episode end.
4. Overlapping scenes produce one aligned entry per matching scene, flagged `overlap: true`. If a caller requires a single scene, the result becomes an unresolved join rather than a guess.
5. Missing `episode_id`, missing `broadcast_at`, naive timestamp or unknown timezone → unresolved join. Never imputed.
6. Adjacent minutes are not merged into a scene because they are next to it.
7. Duplicate keys resolve by a declared rule and the shadowed row stays visible.
8. The output digest covers normalized inputs, config and output, so a shuffled equivalent input yields identical bytes.

`MEASURED_RESULT`: the fabricated defect fixture yields `coverage.scenes_input: 8`, `scenes_aligned: 2`, `scenes_abstained: 6`, with named defect codes including `EPISODE_NOT_DECLARED`, `EPISODE_WINDOW_INFERRED` and `MINUTE_INDEX_TIMECODE_CONFLICT`. The aligner abstaining on three quarters of a defective fixture is the correct outcome; a system that silently "filled" those scenes would be producing fiction.

## 6. Retrieval ladder and abstention

Retrieval climbs a ladder and stops at the first rung that satisfies the frozen requirement:

1. **Exact key lookup** — by source, show, episode, scene, claim ID.
2. **Structured filter** — scope, market, period, decision area, role, `as_of`.
3. **Lexical full-text** — over permission-filtered candidates, with scope and time filters applied first.
4. **Vector/semantic** — only if a frozen paraphrase set shows a measured recall gap at rung 3.
5. **Graph traversal** — only if a frozen multi-hop set shows relational joins fail the acceptance criterion.
6. **Bounded model summarisation** — only over evidence already retrieved at rungs 1–4, with citation verification.

Abstention is a first-class outcome, not an error path. The mapping from failure to outcome is fixed:

| Situation | Outcome | Must not happen |
|---|---|---|
| No authorised evidence | `abstain_no_evidence` / `permission_denied` | A confident sentence with no source |
| Missing scene/episode join | unresolved + named missing join | A fabricated identity |
| Ambiguous request | clarification | Silent assumption of intent |
| Expired / review-due learning | `abstain_review_due` / expired view | Stale claim presented as current |
| Conflicting current evidence | `abstain_conflicting_evidence` | A silent winner chosen by ranking |
| Proposed-only learning | `pending_review` | Proposal presented as confirmed |
| No validated probability model | state that none exists | Any number that looks like a probability |
| Invalid or unresolvable citation | fail closed | A synthesised citation |

## 7. Evolution triggers and kill criteria

A component is added only when all of the following hold. This is the mechanism that keeps the architecture honest after the proposal is signed.

**Vector retrieval** — (a) the frozen set contains genuinely paraphrase-heavy questions; (b) exact + lexical miss a preregistered recall threshold; (c) the vector candidate improves recall on the same set with **zero** permission leakage; (d) storage, indexing, latency and operational cost are measured.

**Entity/event graph** — (a) a frozen multi-hop set requires temporal relationship traversal; (b) relational joins are compared on the same cases; (c) the graph materially improves the stated metric inside the latency and ops budget; (d) lineage, alias review and temporal validity survive.

**ML component** — (a) a named task, a non-ML baseline and a labelled set exist; (b) value exceeds the added latency, cost and review burden; (c) model/version/config is logged and replayable; (d) output cannot become canonical without review.

**Agent / autonomy** — (a) one fixed workflow is insufficient for a repeated bounded task; (b) tools, write authority, budget and stop condition are explicit; (c) a deterministic evaluator can reject it; (d) a human approves consequential actions.

**Kill / hold conditions** — any of these stops the work: real-data rights, residency or permission approval missing; first user and acceptance owner unknown; the deterministic or hybrid path cannot beat the current manual workflow on the agreed task; added components cost more than the measured improvement; the design requires rebuilding the orchestration/control plane instead of reusing the existing one.

## 8. State machines

**Source lifecycle**

```
INGESTED -> VALIDATED -> REGISTERED -> CURRENT
              |             |
              v             v
           REJECTED     SUPERSEDED / WITHDRAWN
```

Corrections create a new version. Withdrawal does not erase history. A failed ingestion creates a defect record; it never partially registers a source.

**Learning lifecycle**

```
PROPOSED -> HUMAN_CONFIRMED -> SUPERSEDED
    |             |
    v             v
CHALLENGED      EXPIRED
    |
    v
 REJECTED
```

- `PROPOSED → HUMAN_CONFIRMED`: authorised human, timestamp, approver, review date.
- `→ CHALLENGED` / `→ REJECTED`: authorised human, reason required.
- `HUMAN_CONFIRMED → EXPIRED`: authorised human, or a read-time expiry view; stored state stays auditable.
- `HUMAN_CONFIRMED → SUPERSEDED`: requires a replacement claim and a two-way link.

Agent and feedback transitions can only create proposals and feedback. **They cannot reach `HUMAN_CONFIRMED`.** `MEASURED_RESULT`: the Show Memory module's tests include an agent-attempted approval that must be refused and leave the claim `proposed`; that test passes.

## 9. Permission model

- Roles are explicit inputs from an authoritative local identity layer. Query text cannot elevate a role.
- Filtering happens **before** retrieval and before any existence-sensitive count.
- `permission_denied` is distinct from `not_found`, and the denial message must not identify the restricted record, its title, excerpt, hash, locator or count.
- No model adapter receives rows the caller cannot see. Prompts are built from the post-filter candidate set.
- Future real-data levels, rights, retention, residency and export controls require approval and are not inherited from the synthetic slice.

## 10. Evaluation design

**Freeze discipline.** Ground truth and pass rules are written and hashed before any candidate output exists. A verifier refuses to grade if any frozen or sealed hash has changed. The mutating v1 evaluation command is deliberately not re-run, because it rewrites its results file.

**Dimension coverage (17 cases, all must pass):** source fidelity; date/time alignment; out-of-order rows; citation and version resolution; scope limitation; expiry and review; permissions; conflicting evidence; no causal claim from a single rating movement; no LLM-generated probability; unresolved scene joins (two cases); proposed versus human-confirmed; `leave_as_is`; UI/replay contract; an integrated scene-aligned slice; and a second date/time alignment case.

**Derived checks are recomputed from the fixture, never trusted from the candidate.** For example the expected canonical row order, the out-of-scope claim set, the expired claim set, the resolved conflict group and the probability-leak token list are all recomputed by the verifier at grade time.

**Threshold policy.** A threshold can come from a measured baseline or from a declared risk tolerance. It cannot come from a round number chosen for presentation. `UNKNOWN` is not a pass, and `HOLD` is not a pass.

**Why this matters commercially.** The earlier vendor's failure was not that it used AI; it was that nobody had pre-agreed what correct looked like, so a market-wide hit could be scored as a likely failure and still be delivered. A frozen, hashed case set is the contractual form of "we agreed in advance what right means".

## 11. Build, buy, partner

| Layer | Disposition | Rule |
|---|---|---|
| Source registry, alignment, ledger semantics, permissions, answer contract | **Build** | This is the differentiating, client-specific governed layer. It stays behind tests |
| Relational/object storage, lexical search | **Buy or partner, provider-neutral** | Behind an adapter. Licence, on-prem support, backup/restore, access control, export format and total cost are acceptance gates before selection |
| OCR / ASR / scene segmentation | **Partner only after an approved private path and measured need** | No download, upload or training today. Deterministic fixture path is sufficient for slice 1 |
| Vector retrieval, graph, lakehouse | **Defer** | Only on the measured triggers in §7 |
| Model inference | **Optional, deferred, bounded** | Never canonical write, never probability, never final authority |
| Agent orchestration | **Defer** | The existing research harness stays outside the product boundary |
| Current manual workflow | **Keep as the comparison baseline** | Retired only when the same task is faster, equally traceable and accepted by the named user |

No named product from a sibling workpackage is adopted here. Vector stores, model runtimes, encryption modes, redaction middleware and cost scenarios all remain design candidates until approved requirements exist.

## 12. Implementation status — what is RUN and what is NOT RUN

This section exists so that no claim in the proposal can be read as stronger than the evidence.

| # | Claim | Label | Status | Command / artefact | Result on disk |
|---|---|---|---|---|---|
| 1 | Sealed v1 baseline passes its frozen set | `MEASURED_RESULT` | **RUN** | `06_eval/RESULTS.json` | `passed_cases: 10`, `total_cases: 10`, `mean_latency_ms: 0.389`, external calls 0 |
| 2 | Show Memory module behaviour | `MEASURED_RESULT` | **RUN** | `python3 -m pytest 05_prototype/v2/show_memory -q` | `33 passed, 18 subtests passed` |
| 3 | Show Memory answers with citation and human gate | `MEASURED_RESULT` | **RUN** | `python3 05_prototype/v2/show_memory/show_memory.py ask --show SHOW-HARBOR-LEDGER --area story --role creative --as-of 2026-12-11` | outcome `evidence_worked`, citation `SRC-AUD-HL@v1`, `human_decision_required: true`, no score |
| 4 | Alignment is order-independent | `MEASURED_RESULT` | **RUN** | `align_dataset` on `show_alpha_v1.json` and `show_alpha_v1_reordered.json` | identical digest `sha256:1af31a676de0d7e2125efbeb1cf4eeb7dd60277d4e70d3be28f177689f81baf8` |
| 5 | Aligner abstains instead of inventing joins | `MEASURED_RESULT` | **RUN** | same call on the defect fixture | 8 scenes in, 2 aligned, 6 abstained, named defect codes |
| 6 | v2 evaluation is frozen before scoring | `MEASURED_RESULT` | **RUN** | `python3 06_eval/v2/verifier_v2.py freeze-check` | `FREEZE CHECK: PASS`; 16 sealed files unchanged |
| 7 | v2 candidate output graded | — | **NOT RUN** | no `06_eval/v2/candidate_outputs/`, no `RESULTS_V2.json` | no v2 pass rate is claimed anywhere in this brief |
| 8 | UI workbench test suite passes, including replay/UI contract | `MEASURED_RESULT` | **RUN** | `python3 -m pytest 05_prototype/v2/ui -q` | `17 passed, 9 subtests passed` (earlier in the session this suite was failing on a missing `ExampleAdapter` export and an unimported `ModuleAdapter`; both were fixed in the UI workstream, and this row records the state at final verification) |
| 9 | Any real client row ingested | — | **NOT RUN** | blocked | `003A.excluded_scope[0]`; nothing real has entered the system |
| 10 | Any model call, download or training | — | **NOT RUN** | blocked | `003A.excluded_scope[0]` |
| 11 | Any deployment or external send | — | **NOT RUN** | blocked | `003A.excluded_scope[0]` |
| 12 | Currency cost of anything | — | **NOT RUN — NOT ESTIMATED** | withdrawn | earlier figures labelled unsourced assumptions and removed; no cost model reintroduced |

Item 8 is recorded with its history rather than as a clean tick, because the workspace is live: the UI suite was failing at 17:06 with a missing `ExampleAdapter` export and an unimported `ModuleAdapter` in `replay_adapter.py`, and was passing by 17:14 after the UI workstream fixed both. That is a resolved defect, not a capability claim, and the verifier re-checks it on every run.

## 13. Failure and rollback semantics

- Every write is idempotent by record ID and version, and safe to replay.
- A failed ingestion produces a rejected/defect record; no partial registration.
- A failed answer assembly returns no answer and a safe reason; never partial citations.
- A failed model helper falls back to the deterministic answer path.
- A failed index rebuild is reconstructed from canonical relational state — **the index is never the truth**.
- Rollback disables the new adapter and reverts to the last known-good artefact set. It never deletes audit history.
- No destructive rollback or source deletion is authorised by this workpackage.

## 14. Control-plane boundary

The research and development harness (multi-worker orchestration, packet dispatch, evaluation runs) is not the product. The product runtime exposes domain contracts only, and must not require orchestration state at runtime. Inspecting imports, configuration and endpoints should show no dependency on the harness. `SUPPORTED_SYNTHESIS` from `B1-REQ §3.3` and the local packet's prohibition on rebuilding the control plane.

This matters because the fastest way to make this unmaintainable is to let the scaffolding become the product. Slice 1 is deliberately a small number of plain modules with explicit contracts.

## 15. What would change my mind

Recorded so the dissent is not lost.

**Argument for graph-first.** Media narrative is genuinely multi-hop and time-varying: character → scene → arc → outcome → next season. A relational model will eventually need projection work that a graph would give for free. **My response:** that argument is correct about the destination and wrong about the first step. Slice 1 needs exact alignment, versioned evidence, scoped retrieval, expiry, conflict and human review. A relational source-span/claim model satisfies all of those *and* leaves a clean projection seam. The graph becomes justified when a frozen multi-hop set shows joins cannot meet the acceptance criterion — not before.

**Argument for model-first.** A capable model over a well-prompted corpus would produce richer answers faster than a schema-first build. **My response:** that is precisely the system that already failed on the client, and it fails in a way that is hard to detect because the output looks good. A model-first build also makes the permission, expiry and citation guarantees impossible to test, because there is no typed record to assert against.

**Argument against the first slice being Run.** Run is unglamorous and Create carries the leadership ambition. **My response:** Run is where the data exists, where errors are survivable, and where the memory that Create needs gets built. Starting with Create means building the memory and the generative layer at the same time, with no way to tell which one is wrong.

**Where I could be wrong.** If the client's real data turns out to have no usable scene identifiers or timecodes, Scene Lab's value collapses and the honest first slice becomes "Show Memory over decks" — a document-grounded memory with weaker alignment. That is a real possibility and it is why source inventory is a hard blocker in the proposal, not a detail.

## 16. Evidence table

| ID | Artefact | sha256 |
|---|---|---|
| `E-003A` | `_inbox_from_L1/P05-2026-12-11-003A.json` | `c9869a8389a72e2e3e51ac863daf7df7c3265ee4c32b8615e35b44c9477c84b2` |
| `E-004A` | `_inbox_from_L1/P05-2026-12-11-004A-EXPANSION.json` | `8a62479117f6711a683b9efd2b4d520f2f5b15ab1878387c60aca43a494c830d` |
| `E-DEC11` | `_inbox_from_L1/sources/2026-12-11/derived_text/Dec 11 meeting.txt` | `9a7015bd73c5fa630bce0c47ed8a60dcb3cf7f7ece61ba0331e2c0a1886dcd9c` |
| `E-SOL` | `_inbox_from_L1/sources/2026-12-11/derived_text/overall solution.txt` | `b3136afed322711b0cea2f02d50bc0d315844a3da5f6fba9030245b13aebcb21` |
| `E-B1ADR` | `04_variants/workpackages/architecture/P05_B1_ARCHITECTURE_DECISION_RECORD.md` | `6469c14df48c8c923c335dae0b81f659efbace5cd958157d7667f57bc4af00cd` |
| `E-B1REQ` | `04_variants/workpackages/architecture/P05_B1_INTEGRATION_REQUIREMENTS.md` | `02d073bedc4f23e66049b4d2f4fa29b8e0e5b18d1627036fbb2aaae4a8b57b72` |
| `E-B2IC` | `04_variants/workpackages/schema/INTEGRATION_CONTRACT.md` | `128126bb0ff33b39cd8f20e9a4a02830c69c555ba905943625ad1942b610a179` |
| `E-D4RC` | `06_eval/v2/REPLAY_CONTRACT.md` | `d315bb72afca3eaf173648a0259b1af1ca2e22516a4faa8d284d173c9c68a599` |
| `E-D4CASE` | `06_eval/v2/frozen_eval_v2.json` | `e72345bd59731699b674650ecce139ea540e09f49a0fb56644336a17a677e036` |
| `E-D4FIX` | `06_eval/v2/fixtures/v2_fixtures.json` | `501b6a679e0bf4c589f2cb34e3404dc01da5797816d00e67b5a3ab7d651b87a1` |
| `E-D4VER` | `06_eval/v2/verifier_v2.py` | `e4e6cc1720f7bad36304a6d05fd2afdafb047f012c29e8c8d09e562874b367cf` |
| `E-RESv1` | `06_eval/RESULTS.json` | `fe38e5e7ea7d6b128553ec5a465dd26e91f1579cc00dc946e94412ff0d5e1f81` |
| `E-R1ME` | `03_research/workpackages/protocol_adoption/MINIMAL_EDITS.md` | `2cf6e4fb4f5b145d1148897d12ed5b5e53c9377d161586622b234f71b00cd817` |
| `E-B3CL` | `04_variants/workpackages/privacy_cost/CORRECTION_LEDGER.md` | `734f2b78b90a1dc9285f1378fe0908cf102c8c1e5140781fcdccd0b737ed6e2a` |
| `E-SM` | `05_prototype/v2/show_memory/fixtures/show_memory_synthetic.json` | `22cd28697cf1d2061bcb3b1c06845a8830f12257f7d6d24be5b421efa0c7321d` |
| `E-SL` | `05_prototype/v2/scene_lab/fixtures/show_alpha_v1.json` | `c6862a42eaaab692750d9cb763be3d99278b2497224b990ee9dc838efb46446b` |
| `E-CANON` | `07_proposal/P05_OWNER_PROPOSAL_DRAFT.md` (read-only, not edited) | `8f2e603d02b3f048c9eebbd26ea3b110a8e0238e2a98edb23d8d2a510064894a` |
| `E-A1` | `02_evidence/workpackages/vinay/vinay_ledger.json` | `f3e8ce222d3fc0d823559efaa260650a3cc2ebc4f284403da6218059b6910c07` |
| `E-A1Q` | `02_evidence/workpackages/vinay/quote_verification.json` (19 quotes, 19 exact matches) | `7ae2418076d83809d41ad5fbfc880966b5a94f78c20be454f6f86ded4d999bc4` |
| `E-A2` | `02_evidence/workpackages/stakeholders/stakeholder_rules.json` — **provisional, under correction; hash not sealed** | `f091ed8d0bf5e9b6b65a89d631c38e59b9614d48a6d7eb2f7d9bf0cc86044078` (authoring-time only) |
| `E-CH` | `01_charter/P05_CHARTER.md` | `9db1655e560bda1c3abd1bdb14790f34c29bdb4e666d756af1094d62d89f97d7` |

All hashes recomputed from disk on 2026-12-11 by `verify_brief.py`.

## 17. Withdrawn claims

Recorded so they do not come back.

- **Star/percentage scorecard withdrawn.** The legacy comparison displayed totals that did not follow its own stated weights and ratings; recomputation from those same inputs gives different values, and the ratings themselves were arbitrary (`E-B1ADR §11.2` records both sets exactly). Architecture selection is by hard gates, not by score.
- **Currency cost estimates withdrawn.** Three currency figures in the earlier cost workpackage were hardcoded scenario assumptions, not measurements. Per `E-B3CL` they are labelled assumption-only and are excluded from this brief; no replacement figure is offered and no cost model is reintroduced.
- **Simulated-audience accuracy figure withdrawn.** The call contains a spoken remark referencing unnamed papers for a high accuracy figure for simulated respondents (`DEC11:95`). No benchmark exists in this project, no paper is cited, and the figure is not used as a design input or a claim. Any future audience simulation is calibrated against real FGD findings before use, with its accuracy measured on held-out data.
- **"Client requires a POC" withdrawn.** The meeting says the opposite: the proposal does not need a POC (`DEC11:37`).
- **Single-rating-move causality withdrawn.** No scene outcome may be attributed to one rating movement; the frozen case set includes a specific failure test for this.
- **Stale latency figure withdrawn.** `0.347 ms` was a stale duplicate; the disk result is `0.389 ms` mean (`E-RESv1`).
