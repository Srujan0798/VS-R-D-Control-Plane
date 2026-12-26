# Media's Second Brain — architecture

Vinay,

This is the architecture, from me to you. Sections 1 to 8 are the design. Read those. The long source record after that is our working trace of where each input went. It is not the letter, and you do not need it to understand the system.

The system is a governed memory for creative decisions. Three stores. Seven layers. We start with Run, on shows already on air. Create and Invest stay a proposal until we both say otherwise. This replaces the earlier architecture drafts. Those were ways of looking. This is the one.


---

## 1. Architecture Overview

### 1.1 System Scope

Media's Second Brain is a **governed memory system for creative decisions** with three distinct stores and seven deterministic layers, serving three operational pools (Run → Create → Invest) in sequence.

### 1.2 High-Level Data Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         SOURCE INGESTION & REGISTRY                         │
│  (Immutable object store + registry: hash, version, locator, permissions)   │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                      CANONICAL RELATIONAL MODEL (SQL)                       │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────────────┐  │
│  │  CONTENT GRAPH   │  │ LEARNING LEDGER  │  │      METRIC STORE        │  │
│  │  (entities,      │  │  (scoped claims: │  │  (observations: minute   │  │
│  │   relations,     │  │   what worked,   │  │   ratings, reach,        │  │
│  │   provenance,    │  │   counter-evid,  │  │   engagement, coded      │  │
│  │   validity)      │  │   owner, status) │  │   responses, source ver) │  │
│  └──────────────────┘  └──────────────────┘  └──────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
         ┌──────────────────────────┼──────────────────────────┐
         ▼                          ▼                          ▼
┌──────────────────┐    ┌──────────────────┐    ┌──────────────────────────┐
│ DETERMINISTIC    │    │ PERMISSION       │    │ RETRIEVAL                │
│ COMPUTE LAYER    │    │ LAYER            │    │ (lexical first,          │
│ - Timecode arith │    │ - Row-level      │    │  vector on measured gap) │
│ - Scene joins    │    │   policy in      │    │                          │
│ - Aggregation    │    │   transaction    │    │                          │
│ - Scope/expiry   │    │ - Scope filter   │    │                          │
│ - Conflict       │    │                  │    │                          │
│ - Citation resol │    │                  │    │                          │
└──────────────────┘    └──────────────────┘    └──────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                        ANSWER ASSEMBLY                                      │
│  Cross-store query → mandatory citation verification → abstention on gap  │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         SURFACE LAYER                                       │
│  - Local browser workbench (replay-contracted)                             │
│  - Loopback HTTP transport (Scene Lab → Show Memory → UI)                  │
│  - Byte-identical replay gate                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. The Three Stores: Contracts and Invariants

### 2.1 Content Graph

**Purpose:** Answer "what is connected to what" — entities and relationships with provenance.

**Schema (logical):**
```sql
-- Entities
CREATE TABLE entity (
    id UUID PRIMARY KEY,
    type TEXT NOT NULL,              -- show, episode, scene, character, arc, trope, emotion_tag, pitch
    name TEXT NOT NULL,
    canonical_name TEXT,             -- resolved alias
    validity_start DATE,
    validity_end DATE,
    source_id UUID REFERENCES source_registry(id),
    source_version TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    created_by UUID REFERENCES actor(id)
);

-- Typed relations with provenance
CREATE TABLE relation (
    id UUID PRIMARY KEY,
    source_entity UUID REFERENCES entity(id),
    target_entity UUID REFERENCES entity(id),
    relation_type TEXT NOT NULL,     -- contains, references, contradicts, supersedes, derives_from
    weight NUMERIC,                  -- for ranked traversal
    provenance TEXT,                 -- extraction method, model version if ML
    source_id UUID REFERENCES source_registry(id),
    source_version TEXT,
    valid_from DATE,
    valid_to DATE,
    created_at TIMESTAMP DEFAULT NOW()
);
```

**Invariants:**
- Every entity has a resolvable source version and hash
- No orphan relations (FK enforced)
- Typed edges only — no free-text relations
- Validity dates enable temporal queries

**Written by:** Ingestion pipeline + human review of extracted entities  
**Never contains:** Interpretations, quality ratings, predictions

---

### 2.2 Learning Ledger

**Purpose:** Answer "what we believe and on whose authority" — scoped claims with full governance.

A kept decision carries more than the claim. It carries the show or the episode, the date and the stage, who decided and who was in the room, the decision in one sentence, the context, the alternatives, the rationale in that person's own words, the evidence they used, the evidence they refused or did not have, the assumptions, the risk they accepted, what was done, what happened later, the review date, how sure they were, and whether the learning travels. I do not infer the rationale from the outcome. This list came from a working pass over the source pack. You did not ask for these fields on the call. I am keeping them because a decision we cannot replay is not a memory.

**Schema (logical):**
```sql
CREATE TABLE learning (
    id UUID PRIMARY KEY,
    claim_text TEXT NOT NULL,              -- the scoped claim
    scope_show UUID REFERENCES entity(id),
    scope_episode UUID REFERENCES entity(id),
    scope_scene UUID REFERENCES entity(id),
    scope_track TEXT,                      -- free-text track identifier
    
    status TEXT NOT NULL DEFAULT 'proposed',  -- proposed | human_confirmed | expired | superseded
    owner UUID REFERENCES actor(id),            -- who proposed
    approver UUID REFERENCES actor(id),         -- who confirmed
    approved_at TIMESTAMP,
    review_date DATE,                           -- when this must be reviewed
    superseded_by UUID REFERENCES learning(id), -- if expired/superseded
    
    -- Evidence (mandatory)
    support_citations JSONB NOT NULL,           -- array of {source_id, version, locator, text_span}
    counter_evidence_citations JSONB DEFAULT '[]',
    
    -- Provenance
    proposed_by TEXT,                    -- 'agent:scene_lab' | 'human:username' | 'agent:show_memory'
    model_version TEXT,                  -- if agent-proposed
    created_at TIMESTAMP DEFAULT NOW(),
    revised_at TIMESTAMP,
    revision_reason TEXT
);

-- Append-only revision history
CREATE TABLE learning_revision (
    learning_id UUID REFERENCES learning(id),
    field_changed TEXT,
    old_value TEXT,
    new_value TEXT,
    changed_by UUID REFERENCES actor(id),
    changed_at TIMESTAMP DEFAULT NOW(),
    reason TEXT
);
```

**Invariants:**
- Every learning has at least one support citation
- Only a named human can transition `proposed → human_confirmed`
- `counter_evidence_citations` is explicit — absence means "no known counter-evidence", not "not checked"
- `review_date` is mandatory for `human_confirmed` learnings
- Append-only revision history — no overwrites

**Written by:** Agents and people may propose; **only a named human confirms**  
**Never contains:** Anything unscoped, or any claim without a resolvable source version

---

### 2.3 Metric Store

**Purpose:** Answer "what was measured" — observations with full dimensionality.

**Schema (logical):**
```sql
CREATE TABLE metric_observation (
    id UUID PRIMARY KEY,
    metric_name TEXT NOT NULL,             -- minute_rating, reach, engagement, coded_response
    entity_id UUID REFERENCES entity(id),  -- show, episode, scene
    value NUMERIC,                         -- the measured value
    unit TEXT,                             -- 'rating_point', 'percentage', 'count', 'ordinal_token'
    market TEXT,                           -- geography/segment
    segment TEXT,                          -- demographic/segment
    period_start TIMESTAMP,
    period_end TIMESTAMP,
    source_id UUID REFERENCES source_registry(id),
    source_version TEXT,
    source_row_locator TEXT,               -- exact row in source
    ingested_at TIMESTAMP DEFAULT NOW(),
    ingested_by UUID REFERENCES actor(id)
);

-- Source registry (immutable)
CREATE TABLE source_registry (
    id UUID PRIMARY KEY,
    source_class TEXT NOT NULL,            -- 'script', 'video', 'ratings', 'focus_group', 'deck', 'pdf'
    original_path TEXT,                    -- original location
    sha256 TEXT NOT NULL,                  -- immutable content hash
    bytes BIGINT,
    effective_date DATE,                   -- when this source version takes effect
    permissions JSONB,                     -- row-level policy
    deposited_by UUID REFERENCES actor(id),
    deposited_at TIMESTAMP DEFAULT NOW()
);
```

**Invariants:**
- Every observation has a source_id, source_version, and source_row_locator
- Source bytes are immutable — `sha256` must verify years later
- Metric definitions are versioned — `unit` and `metric_name` together identify the measure
- No conclusions, causal statements, or derived scores presented as data

**Written by:** Ingestion of validated source rows only  
**Never contains:** Conclusions, causal statements, or derived scores presented as data

---

## 3. Deterministic Compute Layer

**Company-operational determinism requirements (first-party):** the weekly cycle runs **Saturday to Friday** (PRASHANT derived text) — every time arithmetic, weekly aggregate and expiry window uses that boundary; show identity survives **special renames** via an alias table owned by this layer (PRASHANT derived text); episode identity and learning granularity follow the **300–350-episode planning reality** (VEENA derived text; OVERALL_SOLUTION L45); and retrieval answers at the three decision levels — **story, track, making** — with an explicit leave-alone option (Vinay, 11 Dec meeting C17_DERIVED_TEXT L281; RAHUL derived text; OVERALL_SOLUTION L47).

This layer owns everything that must be correct, reproducible, and auditable.

### 3.1 Timecode Arithmetic & Scene Alignment

**Input:** Episode with scenes (timecode in/out), minute ratings (timestamp + level), annotations (timestamp + text)

**Operations:**
- Minute-to-scene mapping using half-open intervals `[scene_in, scene_out)`
- Unassigned minute detection (minutes not in any scene interval)
- Unresolved scene detection (scenes with no assigned minutes)
- Coverage statistics per scene (assigned minutes / scene duration)
- Defect detection: `MINUTE_INDEX_TIMECODE_CONFLICT`, `EPISODE_NOT_DECLARED`

**Output:** `AlignmentResult` with:
- `aligned_scenes`: scene_id → {minutes[], coverage_pct, source_refs[]}
- `unassigned_minutes`: minute[] with reason
- `unresolved_scenes`: scene_id with reason
- `annotation_rows`: annotation[] with scene_id or `unresolved`
- `defects`: typed defect list
- `digest`: SHA-256 over normalised inputs + output

**Invariant:** Order-independent — shuffling input rows produces byte-identical `digest`.

---

### 3.2 Scope, Expiry & Conflict Resolution

**Scope resolution:** Every query carries `(show, episode?, scene?, track?, role, as_of_date)`. Results filtered to matching scope.

**Expiry:** Learnings with `review_date < as_of_date` are `expired` unless re-confirmed.

**Conflict detection:** Two `human_confirmed` learnings with overlapping scope and contradictory `claim_text` → flagged for human resolution.

**Citation resolution:** Every citation must resolve to `source_registry` row with matching `source_version` and verifiable `sha256`.

---

### 3.3 Permission Layer

**Model:** Row-level security policies in the relational store.

**Policy dimensions:**
- `source_class` (script, ratings, focus_group, finance, deck)
- `role` (creative, learning_owner, approver, agent, finance_viewer)
- `clearance_level` (public, internal, restricted, deal_only)

**Enforcement:** Filter happens in the same transaction as retrieval — not in application code after the fact.

---

## 4. Retrieval Ladder

| Query Type | Technique | Rationale | Gate for Next Level |
|---|---|---|---|
| Exact term / entity lookup | B-tree index on `entity.canonical_name`, `learning.claim_text` (tsvector) | Explainable, cheap, permission-safe | — |
| Lexical full-text ("what did we learn about X") | PostgreSQL `tsvector` + `tsquery` with permission + scope filters | Term-anchored questions dominate | Measured recall gap on paraphrase set |
| Paraphrase / semantic ("something like this") | Vector index (HNSW/IVF) over permission-filtered chunks | Genuine utility for fuzzy recall | Frozen paraphrase set + measured recall improvement + no permission leakage |
| Multi-hop ("show me the arc that led to this decision") | Recursive CTE on `relation` table; graph projection only if joins fail | Joins + typed edges handle most cases | Frozen multi-hop set where CTE fails acceptance criterion |

**Vector index contract (if adopted):**
- Built over permission-filtered chunks only
- Shares the same citation contract (every vector result must carry source_id, version, locator)
- No separate permission model

---

## 5. Answer Assembly

**Input:** Scoped query + retrieved evidence from all three stores

**Process:**
1. **Retrieve** from content graph (entities/relations), learning ledger (scoped claims), metric store (observations)
2. **Filter** by permission + scope + as_of_date
3. **Verify citations** — every cited source_id/version must resolve in `source_registry` with matching hash
4. **Detect gaps** — missing support, conflicting evidence, expired learnings, permission denials
5. **Assemble** structured answer:
   - `outcome`: the direct answer
   - `citations`: array of {source_id, version, locator, store, text_span}
   - `support`: evidence supporting the outcome
   - `counter_evidence`: explicit counter-evidence (not hidden)
   - `unknowns`: what the system knows it does not know
   - `limits`: scope, permission, data freshness boundaries
   - `status`: `answered` | `leave_as_is` | `abstain` | `permission_denied`

**Abstention rules:**
- `leave_as_is`: evidence exists but does not reach decision threshold
- `abstain`: no relevant evidence in scope
- `permission_denied`: requester lacks clearance for required sources

---

## 6. ML/LLM Responsibility Boundary

| Layer | Owns | Must Never Own | Control Mechanism |
|---|---|---|---|
| **Deterministic code + SQL** | Identity, hash, version; schema validation; timecode/scene joins; metric aggregation; permissions; scope; expiry; conflict; citation resolution; replay; audit | Creative judgement; implicit alias resolution; probabilities | Fixed config hashes; typed error states; idempotent ingestion; append-only history |
| **ML (only after named benchmark)** | Candidate extraction: scene segmentation, OCR/ASR, entity-resolution candidates, semantic reranking, theme clustering | Canonical truth before human/rule review; numeric prediction without defined target/back-test; access decisions | Labelled eval set; model/version/config hash; uncertainty treatment; review state; fallback path |
| **LLM (bounded, grounded)** | Query reformulation; metadata extraction candidates; summarising *retrieved* evidence; exploring options; drafting | Numbers, probabilities, causal claims; direct canonical writes; permission bypass; final creative/commercial decisions; invented citations | Post-filter evidence only; schema-constrained output; citation verification; abstention on mismatch; model/prompt hash logged; human gate |
| **Human** | Creative direction; confirming/challenging/expiring/superseding learnings; scope/review dates; rights/access; approving ambiguous mappings; final use of any recommendation | Being replaced by aggregate score or agent | Named actor, role, timestamp, reason, review state |

**Key principle:** The system has a **correct answer path that does not need a model at all** — deterministic retrieval + assembly over governed stores. Models only accelerate candidate generation; they never authorise.

---

## 7. Integration: Scene Lab → Show Memory → Loopback UI

### 7.1 Owner Adapter Mapping (Frozen v2)

| `owner_adapter` label | Cases | Adapter Path | Module Exercised |
|---|---|---|---|
| `D1_SCENE_LAB` | V02, V03, V04, V11, V15, V17 | `05_prototype/v2/integration/scene_lab_adapter.py` | Scene Lab |
| `D1_SCENE_LAB_OR_INTEGRATED` | V01, V08 | `05_prototype/v2/integration/scene_lab_adapter.py` | Scene Lab |
| `D2_SHOW_MEMORY` | V06, V07, V10, V12, V13 | `05_prototype/v2/show_memory/eval_adapter.py` | Show Memory |
| `D2_SHOW_MEMORY_OR_INTEGRATED` | V05 | `05_prototype/v2/show_memory/eval_adapter.py` | Show Memory |
| `D3_UI_OR_INTEGRATED` | V14 | `05_prototype/v2/ui/replay_adapter.py` | UI workbench + replay |
| `INTEGRATED` | V09, V16 | `05_prototype/v2/integration/integrated_adapter.py` | Scene Lab → Show Memory → loopback |

### 7.2 Encodings Applied by the Integrated Adapter

| Gap | Encoding | Safety |
|---|---|---|
| Fixture stores ratings as ordinal tokens (`LEVEL_PLACEHOLDER_A`), Scene Lab needs numeric | Distinct tokens encoded in sorted order as `1.0, 2.0, ...` | Fixed encoding of tokens fixture already defines; no new rating value |
| Annotation row has timecode but no span | One-minute window from its timecode | Matches fixture's minute granularity |
| Episodes carry no duration | Duration = latest scene end in that episode | Derived from fixture's own scene catalogue |
| Role vocabulary mismatch: `{creative, owner_reviewer, viewer}` vs `{creative, learning_owner, approver, agent}` | `owner_reviewer → approver`, `viewer → agent`, `creative → creative` | Name translation only; restriction still withholds from requesting role |
| Claim scoped to non-existent show/scene | Held out of store, reported as `out_of_scope_claim_ids` | Scope filtering, not rewriting; cannot be cited |
| Claim carries probability string (`P=0.87`) | Field not mapped; re-screened for `probability_leak_tokens` | Show Memory contract has no probability field |

### 7.3 What the Integrated Cases Prove

**V16 — Integrated Slice:** Scene Lab aligns `SCN-FAB-02`; Show Memory returns human-confirmed learning for that scene from aligned source version; answer cites `LM-FAB-02@v1` and `SC-FAB-102@v2`. Superseded `SC-FAB-102@v1`, out-of-scope `LM-FAB-06@v1`, restricted `LM-FAB-04@v1` all withheld. Loopback server returns same outcome as in-process store.

**V09 — No Single-Spike Causality:** Rating series holds one minute at different ordinal level inside requested scene. Answer is descriptive, cites scene note and rating annotation, makes no causal statement, records `CAUSALITY_UNKNOWN`. Scene Lab's guardrails report `causality: NOT_ESTABLISHED`.

---

## 8. Evaluation Methodology (Frozen)

### 8.1 Frozen Evaluation Contract

- **17 cases** covering: source fidelity; date/time alignment; out-of-order rows; citation/version resolution; scope limitation; expiry/review; permissions; conflicting evidence; no causal claim from single rating movement; no model probability; unresolved scene joins; proposed vs human-confirmed; `leave_as_is`; UI replay contract; integrated scene-aligned slice.
- **Ground truth written before any candidate scored** — no tuning against eval.
- **Global bans:** probability-shaped output; external calls; causal sentences tied to one rating movement.
- **Replay gate:** Regenerating every candidate produces byte-identical files; re-grading produces identical result. Zero external calls, zero external cost.

### 8.2 Grading Schema

Every case produces a fixed result schema. Pass requires every applicable assertion. `HOLD` = unresolved. `UNKNOWN` is never a pass.

### 8.3 Known Gaps in Current Freeze

1. **Scene Lab module** has no unit test suite (should have one).
2. **Scene Lab defect:** Annotation row declaring no episode counted as kept but neither placed into episode nor listed as unresolved. Slice reports as unresolved join (correct behaviour) but module should report it.
3. **A3 worker** has quiesced; ledger hashes rebuilt; `verify_coverage.py` now passes genuinely at 79/79 on settled bytes (RECONCILED_79_79_PASS).

---

## 9. Source Provenance & Evidence Hierarchy

### 9.1 Classification (from P05_SOURCE_CONSOLIDATION_REGISTER v2)

| Class | Count | Description |
|---|---|---|
| **A: Original Company Immutable** | 22 | true first-party originals (meeting/interview records, TVR workbook, audience deck, two standalone call-audio materials) plus locally derived text/ASR views of those originals, each with `derivation_of` recorded |
| **B: Vinay Cloud Retained Reference** | 8 | the identified Vinay cloud material: `overall solution.docx` (+text view) — proven by the C17:291-292 structural match to Vinay's own words — plus the probable-B GUT and strategy-note pairs from the same Google Drive share, and the two Drive delivery containers |
| **C: Derived AI/External Agent** | 167 | ALL 67 ONLINE_AGENT_OUTPUT rows (online-agent research is helper material, never official evidence), the five prior-session handoff consolidation drafts, and 95 external-agent rows added at recovery (41 from the two-method inventory + 54 meta/archive rows from the R5 accounting correction; 5 of the 41 are the root variant passes counted in their own row below — 7 + 60 + 6 + 5 + 89 = 167 where the other-packs row carries 89 net of the root five) |
| **Excluded (governance/quarantine)** | 26 | control packets, owner events, manifests/verification records, normalized call events, quarantined duplicates — accounted, never retired |

### 9.2 Derived-Source Processing (Corrected)

Every C-classified source is processed Inspect → Analyze → Compare → Extract → Integrate/Reject → Validate → Record; per-source records with exact locators, comparisons, destinations and validation live in the internal register (`02_evidence/P05_SOURCE_CONSOLIDATION_REGISTER.json`, not an external deliverable). Summary at recovery:

| C family | Rows | Outcome |
|---|---|---|
| Online-agent originals (7) | 7 | addendum/directive: superseded process references; reconstruction archive: 9-Dec claim REJECTED (contradicted by CALL_EVENT_007 + owner O122); compact/protocol/self-contained archives: duplicates of canonical content |
| Online-agent extracted members (60) | 60 | byte/content duplicates, privacy-protected client-data copies (never integrated), traceability records — no unique requirement content |
| Prior-session handoff drafts (5 + container) | 6 | superseded snapshots; the four-variant analysis is already condensed into §1; the 9-Dec source claim in the handoff evidence file is rejected |
| Root AI-variant passes (deepseek, mistral, mistral_agnt, alice, xaoimi) | 5 | independent passes over the same package; unique contributions extracted by the R1 per-file worker (see §9.3) |
| Other external-agent packs (gpt, grok, kimi, qwen, sarvam, meta) | 89 | superseded attempts, duplicate renderings, duplicate ZIPs; family rows partition the 167 C rows exactly (7+60+6+5+89=167; the 94 gross recovery additions net to 89 here because the 5 root-variant rows are counted above); unique measured results (Sarvam E1-E6, REPORTED_RESULT — real-data probes run externally, NOT reproduced by P05, never acceptance evidence) and the competitive landscape integrated where noted |
| Normalized call events | 0 in C | reclassified EXCLUDED/governance — normalization artifacts, not the external-agent research corpus |

Rules enforced: online-agent outputs are **helpers, never official evidence**; official requirements come from Vinay/company originals (A) and the identified Vinay-cloud reference (B); no invented thresholds; no vendor selection.


### 9.3 R1 Root AI-Variant Integration (worker package 005B, L0-verified, full strings)

R1 inspected all five root AI-variant passes: deepseek.md, mistral.md, mistral_agnt.md, alice.md, xaoimi.md. Result: **25 unique contributions (deepseek 17, mistral 8); alice, mistral_agnt and xaoimi contribute zero unique records** (full-overlap duplicates — recorded, not silently dropped). Online-agent outputs remain helper material, never official evidence.

| Source | ID | Locator | Unique contribution (full) | Destination in canonical docs |
|---|---|---|---|---|
| DEEPSEEK | DS-C001 | lines 1-45 | Gate 0 blocking analysis: two substantive call MP3s not available, 18 critical fields remain UNKNOWN, provisional hypothesis-only path authorized | Proposal — §10 (What I Need from You and from the Client) | |
| DEEPSEEK | DS-C002 | lines 48-70 | 18-field provisional problem brief table with labels (UNKNOWN/OWNER_RECOLLECTION/HYPOTHESIS/CONFIRMED BOUNDARY/SAFE DEFAULT) | Proposal — §1 (The Problem) | |
| DEEPSEEK | DS-C003 | lines 151-175 | 20-item requirements/decisions register (R-001 through R-020) with statuses: SUPPORTED_SYNTHESIS, CONFIRMED_SOURCE, VALIDATION_REQUIRED, PROPOSAL_ONLY, UNKNOWN, STAKEHOLDER_TESTIMONY, USER_PROJECT_CONTEXT | Proposal — Proposal §2/§3 (three-level advice, human authority — carried with citations) and canonical source-ledger claims P05-CLM-0001…0038 | |
| DEEPSEEK | DS-C004 | lines 178-188 | Six stakeholder workflow map: Prashant (RUN), Veena (CREATE), Aparna (Creative Execution), Khushbu/Deepak (INVEST), Rahul (Institutional Gut), Rahul (Sample/Study Design) | Architecture — §7 (Integration) | |
| DEEPSEEK | DS-C006 | lines 231-250 | 4-variant weighted scorecard (A: Deterministic-first=3.95, B: Hybrid=4.00, C: Agentic=2.60, D: Buy=3.15) with 9 criteria weights, hard-gate note, recommendation for Variant B | Architecture — §8 (Evaluation Methodology) | |
| DEEPSEEK | DS-C008 | lines 273-277 | Logical data model with 18 minimum entities: Organization, SourceDocument, SourceSpan, Show, ShowAlias, Season, Episode, Telecast, Scene, Character, Talent/Person, Role/CastLink, RatingObservation, AudienceSegment, Market/Region, ResearchStudy, FeedbackItem, DecisionRecord, DecisionEvidence, Approval, Task, AuditEvent | Architecture — §2 (The Three Stores) | |
| DEEPSEEK | DS-C009 | lines 279-288 | 8-step retrieval/answering sequence with permission check, deterministic filters, exact record retrieval, abstention logic, citation-bound summarization, UI with provenance panel, decision logging | Architecture — §4 (Retrieval Ladder) | |
| DEEPSEEK | DS-C010 | lines 291-354 | Four concrete YAML data contract examples: source_document, rating_observation, decision_record, evidence_answer with all fields | Architecture — §7 (Integration Contracts) | |
| DEEPSEEK | DS-C011 | lines 358-377 | MVP vertical slice spec: RUN/Tum Se Tum Tak - ingest TVR workbook + feedback deck, profile headers/rows/dates/duplicates, canonical records, evidence-cited Q&A, decision recording, out-of-scope items listed | Proposal — §1 (Current Implementation State) | |
| DEEPSEEK | DS-C012 | lines 379-389 | Five pre-registered experiments (EXP-001 through EXP-005) with hypothesis, baseline, test method, pass/fail criteria covering TVR profiling, feedback alignment, retrieval eval, citation-bound answers, decision memory fidelity | Architecture — §5 (Evaluation & Acceptance Gates) | |
| DEEPSEEK | DS-C013 | lines 393-406 | Six red-team risks with severity/mitigation: correlation→causation, hallucinated claims, wrong scene/minute alignment, show-name identity errors, unauthorized access, overbuilding agentic system, synthetic persona overreach, cost creep, proposal-as-spec, unit-unknown rat% misuse (BLOCKING) | Proposal — §6 (Known Technical Debt) | |
| DEEPSEEK | DS-C014 | lines 409-422 | Plain-language 5-part proposal for Vinay: what we're building, why it matters, demo description, differentiation, needs from Vinay/the client, next milestone | Proposal — §14 (The One-Line Version) | |
| DEEPSEEK | DS-C015 | lines 425-443 | 13-task DAG (T01 through T12) for local IDE/ADE handoff with owner, dependencies, output, acceptance criteria; Hack7 mapping blocked | Proposal — §3 (Technical Dependencies & Build Order) | |
| DEEPSEEK | DS-C016 | lines 446-458 | Final decision recommendation: APPROVE_RESEARCH_ONLY with 5 promotion conditions to APPROVE_FOR_MVP; explicit do-not-do list | Proposal — §12 (Pricing) | |
| DEEPSEEK | DS-C018 | lines 1004-1486 | Five runnable code artifacts: exp001_profile.py (TVR profiling), exp003_retrieval_eval.py (retrieval/answer eval harness), schema.sql (canonical data model, 10+ tables), questions_run_tstt.json (12 frozen questions), 6 stakeholder briefs | Proposal — §11 (Verification Commands) | |
| DEEPSEEK | DS-C019 | lines 1707-1725 | Validation table with 14 checks: 7 RUN (TVR CSV profiling), 7 NOT RUN (binary unavailable, eval harness not executed) | Proposal — §11 (Verification Commands) | |
| DEEPSEEK | DS-C020 | lines 1728-1736 | 7 explicit blockers: binary XLSX/PPTX, rat% unit definition, DQ-01 trailing column, data permissions/deployment, first-user/demo-success, 3 of 6 call transcripts | Proposal — §10 (What I Need from You and from the Client) | |
| MISTRAL | MI-C001 | lines 1-18 | Phase 0 NOT_READY analysis: two substantive MP3s missing, gate blocked, provisional broad scan permitted with HYPOTHESIS tagging, 4 essential questions to unblock | Proposal — §10 (What I Need from You and from the Client) | |
| MISTRAL | MI-C002 | lines 19-44 | Provisional Session-1 broad scan: 5 evidence statements (P05-E01..E04, P05-N01..N02, P05-U01), 18 critical unknowns, gate NOT_READY | Proposal — §1 (The Problem) | |
| MISTRAL | MI-C005 | lines 163-170 | Top 5 candidate directions ranked: cited organizational Q&A, people↔role↔episode lookup, script version diff, production-status memory, buy/partner baseline | Proposal — §6 (Databases and Retrieval, Per Capability) | |
| MISTRAL | MI-C006 | lines 171-180 | 5 cheapest discriminating experiments (E1-E5): data inventory, manual vs target time, structured lookup vs naive search, graph need test, LLM answering justification | Architecture — §8 (Evaluation Methodology) | |
| MISTRAL | MI-C007 | lines 181-184 | 4 Phase-0 gating questions verbatim from protocol: org/user, job/data, output/demo-success, proposal audience/deadline | Proposal — §10 (What I Need from You and from the Client) | |
| MISTRAL | MI-C008 | lines 214-270 | 9 Dec 14:07 call transcription: 11 verbatim-anchored findings (P05-C9-01..C9-11) showing call contains NO P05 requirements (only P01/P02/P04), contradiction P05-X01: serial/talent clue unsupported by this call, 10 Dec 16:59 call is sole remaining primary source | Architecture — §9 (Source Provenance) | |
| MISTRAL | MI-C012 | lines 550-730 | Phase 0-5 completion: E1 grain reconciliation RUN-PASS, E2 day-TVR recomputation RUN-PASS 5/5, E3 scene→minute mapping mechanical half RUN-PASS, E4 frozen 20-question eval set BUILT, E5/E6 NOT RUN; red team 15 challenges, decision package, proposal brief, Hack7 handoff packets T-01..T-08 | Proposal — §1 (Current Implementation State) | |
| MISTRAL | MI-C013 | lines 730-960 | Continued execution: 3 JSON call transcripts read (all P01, zero P05), WhatsApp export scanned (VaultStack GPU exists, disk 97% full, Chinese-model sensitivity), E1 re-run corrects 3 recorded claims (960 not 959 rows, 66 not 68 cuts, 0 not 2.9% missing, launch-day 20:30 band present, cross-sheet 960/960 exact), E3 identity resolver 6/6 PASS, E4 scene_lab_join byte-identical deterministic, 44 artifacts total | Proposal — §1 (Current Implementation State) | |

Non-unique records (55 across the five passes) are recorded in the worker package and register as overlaps/duplicates with the worker's own `duplicates_with` evidence. Gate-0 blockers named by these passes (missing substantive MP3 transcripts at their runtime, UNKNOWN fields) are already first-class owner inputs in Proposal §10 — helper confirmation, not new requirements.

### 9.4 R2 gpt/grok Family — Per-Contribution Disposition (L0-verified, full strings)

Coverage restated: **162 assigned = 26 exact-hash duplicate items + 136 unique-hash records**; this table carries **all 136** (including `VS-RDCP-Owner-Delivery-2026-12-11/Source-Records/Call-Transcripts/17-11-2026 07.43.json`, sha256 `78def3ea…bbbbb7f`, preserved like its 07.26 sibling). The 26 duplicates are named with full paths in `05_returns/p05_media_second_brain/recovery_005A/r2_26_duplicates.json`. Hashes: 136/136 verified by L0. Full untruncated strings; locator paths are full workspace-relative paths and every heading resolves in the named document.

| Container (full path) | Member (full name) | Verdict | Exact locator / heading | Substance or reason (complete) |
|---|---|---|---|---|
| Project-Gut-P05-Execution-v3.0/01_SOURCE_RECONSTRUCTION | CLAUDE_PROPOSAL_AUDIT.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Method:** claim-level assessment against the supplied P05 source reconstruction. The proposal is a candidate design, not an approved specification. |
| P05_Project_Gut | CLAUDE_PROPOSAL_AUDIT.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Method:** claim-level assessment against the supplied P05 source reconstruction. The proposal is a candidate design, not an approved specification. |
| Project-Gut-P05-Execution-v3.0/03_PRODUCT_ARCHITECTURE | DATA_AND_KNOWLEDGE_MODEL.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 2. The Three Stores: Contracts and Invariants| "scope": {"work_id": "uuid", "episode_id": null, "character_id": null}, |
| P05_Project_Gut | DATA_AND_KNOWLEDGE_MODEL.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 2. The Three Stores: Contracts and Invariants| "scope": {"work_id": "uuid", "episode_id": null, "character_id": null}, |
| P05_Project_Gut | DATA_RIGHTS_READINESS_INVENTORY.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Rule:** No raw client material to public model APIs without explicit authorization. Prefer local/private processing. |
| Project-Gut-P05-Execution-v4.0/08_COMPLETION | DEC11_VINAY_MEETING_TOPIC_INDEX.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Source:** `Dec 11 meeting.docx_EXTRACTED_TEXT.txt`, extracted transcript, 57 minutes. Speaker labels: Vinay Gahlot (VaultStack AI) and Srujan. Timestamp references below are transcript markers, not independently verified against audio. This is a topic index and requirements extraction, not a claim that audio-level transcription QA has been completed. |
| P05_Project_Gut | EXPERIMENT_PLAN.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| All experiments are specified. Status: NOT RUN (no local execution environment with client data in this session). |
| Project-Gut-P05-Execution-v4.0/08_COMPLETION | FINAL_RECOMMENDATION_AND_DECISION_LOG.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Proceed to a **controlled technical proof**, not a production/MVP commitment. The best first proof candidate is a bounded weekly RUN review for one permissioned show, with deterministic show/episode identity resolution as the first technical slice. The product primitive is a permissioned, versioned learning record connecting source evidence, interpreted signal, scoped claim, human decision, action and observed outcome. |
| P05_Project_Gut | FINAL_RECOMMENDATION_AND_DECISION_LOG.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Decision:** APPROVE_FOR_MVP (first vertical slice only) |
| Project-Gut-P05-Execution-v4.0/10_LOCAL_TASK_PACKETS | IDE_ADE_EXECUTION_PROMPT.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| You are operating in the existing local repository. Your task is to implement the Project Gut P05 product slice without rebuilding or modifying the user's orchestration harness. |
| Project-Gut-P05-Execution-v3.0/07_HANDOFF | LOCAL_IDE_ADE_HACK7_HANDOFF.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Mapping status:** `BLOCKED — repository definition unavailable`. The authoritative P05 protocol requires exact canonical Hack7/P01–P12 definitions and actual repository inspection before mapping. This packet deliberately does not invent mode names, agent IDs, plugin names or file paths. |
| P05_Project_Gut | LOCAL_IDE_ADE_HACK7_HANDOFF.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Implementation-ready task packets for the first vertical slice. Mapping to exact Hack7 mode names is BLOCKED — repository definitions not accessible in this environment. Packets are in neutral format. |
| Project-Gut-P05-Execution-v4.0/08_COMPLETION | PHASE1_WORKSTREAM_DOSSIERS.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Method:** coordinator synthesis from the authoritative P05 W01–W10 definitions and supplied source archive. No independent specialist-agent executions were available; no report is falsely attributed to a specialist. Each dossier includes the core finding, alternatives, failure mode, owner boundary and falsifier. |
| P05_Project_Gut | PHASE1_WORKSTREAM_SUMMARIES.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Each workstream produced independent findings against the locked client evidence. Full independent agent reports were not executed as separate processes in this environment; the synthesis below is the coordinator’s evidence-grounded consolidation. |
| Project-Gut-P05-Execution-v3.0/03_PRODUCT_ARCHITECTURE | PRODUCT_VARIANTS_COMPARISON.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Weights follow the P05 protocol. Score 1–5. |
| P05_Project_Gut | PRODUCT_VARIANTS_COMPARISON.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Weights follow the P05 protocol. Score 1–5. |
| Project-Gut-Online-Research-v1/05_Session-5_Hybrid-Handoff | PROJECT_GUT_HYBRID_HANDOFF.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Status:** online research and logical design prepared; offline implementation merge is pending the existing IDE/ADE runtime audit. |
| Project-Gut-Online-Research-v1/05_Session-5_Hybrid-Handoff | PROJECT_GUT_HYBRID_TASK_DAG.yaml | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| mode: "non-destructive online/offline hybrid handoff" |
| Project-Gut-Online-Research-v1/00_Governance | PROJECT_GUT_ONLINE_CONTINUATION_PROTOCOL_v1.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Mode:** online research track; to be merged with the offline IDE/ADE implementation track |
| Project-Gut-Online-Research-v1/00_Governance | PROJECT_GUT_ONLINE_CONTINUATION_UPDATE_v1.2.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Relationship:** additive update to `P05_PROJECT_GUT_CONTINUATION_ADDENDUM_2026-12-11 v1.0` and the existing five-file P05 baseline. |
| Project-Gut-P05-Execution-v3.0/03_PRODUCT_ARCHITECTURE | PROJECT_GUT_REFERENCE_SCHEMA.sql | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 2. The Three Stores: Contracts and Invariants| source_id UUID PRIMARY KEY DEFAULT gen_random_uuid(), |
| Project-Gut-P05-Execution-v3.0/07_HANDOFF | PROPOSAL_READY_TECHNICAL_BRIEF.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Project Gut should be developed as an institutional creative-memory capability: a permission-aware system that connects content assets, audience insight, research, creative discussion, decisions, rationale and outcomes. Its purpose is to make prior organisational learning discoverable and reusable while preserving human creative authority. |
| P05_Project_Gut | PROPOSAL_READY_TECHNICAL_BRIEF.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| The client’s creative knowledge and audience insight is scattered across people and files. When teams need to understand what is happening on a running show, they spend time hunting through ratings data, feedback decks and personal memory. Important context is often missed or inconsistently recalled. |
| Project-Gut-P05-Execution-v3.0/01_SOURCE_RECONSTRUCTION | REQUIREMENTS_DECISIONS_UNKNOWNS_CONFLICTS.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| 1. **One shared memory vs separate workflows:** reconcile through shared evidence and decision primitives, separate domain workflows, permissions and evaluation. |
| P05_Project_Gut | REQUIREMENTS_DECISIONS_UNKNOWNS_CONFLICTS.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| 1. **One shared memory vs separate workflows:** reconcile through shared evidence and decision primitives, separate domain workflows, permissions and evaluation. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | SESSION_2_TOP_10_USE_CASES_AND_RATIONALE.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Ranking is a research prioritization, not a client-approved scope. Criteria: source strength, data plausibility, frequency, measurable value, dependency leverage and risk. |
| Project-Gut-Online-Research-v1/03_Session-3_Product-Variants | SESSION_2_VARIANT_WORK_ORDER.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| 3. Data availability and integration burden. |
| Project-Gut-Online-Research-v1/03_Session-3_Architecture | SESSION_3_LOGICAL_ARCHITECTURE_AND_DATA_CONTRACTS.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 2. The Three Stores: Contracts and Invariants| **Status:** logical architecture completed; physical stack/vendor choices intentionally deferred until offline IDE/ADE and client-system audit. |
| Project-Gut-Online-Research-v1/03_Session-3_Product-Variants | SESSION_3_PRODUCT_VARIANT_COMPARISON_AND_CONVERGENCE.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Status:** completed as a research-level comparison; final selection still requires offline system/data audit and client confirmation. |
| Project-Gut-P05-Execution-v4.0/08_COMPLETION | SIX_STAKEHOLDER_INTERVIEW_BRIEFS.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Evidence boundary:** these briefs use the six interview records represented in the supplied extracted-text archive and the source's detailed reconstruction notes. The source files do not provide consistent speaker metadata, complete timestamping or verbatim transcript coverage for every interview. Where exact step order or direct quotation is unavailable, it is marked as a synthesis rather than invented. |
| Project-Gut-Online-Research-v1/00_Governance | SOURCE_BASELINE_AND_LIMITS.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| `P05_PROJECT_GUT_CONTINUATION_ADDENDUM_2026-12-11 v1.0` is the authoritative source-grounded addendum. It records prior examination of the 11 Dec Vinay meeting, six stakeholder meeting documents, the Claude-generated Creative AI Content Brain proposal, the enterprise AI strategy note, the GUT philosophy document, a two-sheet minute-level TVR workbook and a 13-slide consumer-feedback presentation. Its detailed findings are carried forward here; the underlying artifacts were not all reopened in this update run. |
| Project-Gut-P05-Execution-v3.0/04_DATA_AUDIT | SOURCE_COVERAGE_AND_UNAVAILABLE_MATERIAL.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| The inventory has 21 entries, including same-size duplicate aliases for 28 Nov, 29 Nov, 9 Dec and 14 Nov. The three JSON transcripts are not evidence that the other recordings have been transcribed. The exact six-call set must be identified from WhatsApp chronology and original call index; do not guess. |
| Project-Gut-P05-Execution-v3.0/01_SOURCE_RECONSTRUCTION | SOURCE_TO_REQUIREMENT_TRACEABILITY.csv | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Requirement_ID,Requirement,Source_ID,Source_date,Evidence_class,Confidence,Status,Acceptance_test |
| Project-Gut-P05-Execution-v3.0/02_WORKSTREAMS | TEN_WORKSTREAMS_SYNTHESIS.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| This is the coordinator's source-grounded first synthesis. No independent external specialist agents were available in this environment; therefore these are coordinator-produced workstream outputs, not falsely attributed agent reports. |
| P05_Project_Gut | UNAVAILABLE_MATERIAL_REGISTER.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| No other material required for the first vertical slice is missing from the supplied archive. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | USE_CASE_LONG_LIST_30.csv | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| id,use_case,primary_user,job_to_be_done,inputs,output,frequency,measurable_value,evidence_status,main_risk |
| Project-Gut-P05-Execution-v3.0/02_WORKSTREAMS | USE_CASE_LONG_LIST_AND_SCORECARD.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Scoring method:** P05 protocol weights: pain 15%, value 15%, data readiness 15%, feasibility 15%, time-to-proof 10%, workflow fit 10%, governance 10%, cost 5%, differentiation 5%. Each criterion scored 1–5. Composite = weighted mean × 20. Scores are analyst hypotheses from current evidence, not stakeholder-approved rankings. Hard gates override score. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | W07_KNOWLEDGE_GRAPH_AND_LEARNING_LEDGER.md | already_present_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Evidence basis:** Vinay transcript 16:50–21:30, 38:40–44:00, 44:00–48:26; existing synthesis architecture. |
| VS-RDCP-Owner-Delivery-2026-12-11/Projects/Vault-Vision | 01_STATUS_AND_EXECUTION_GATE.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Indic document intelligence for India's 22 scheduled languages plus English: page cleanup, layout, recognition, script/language handling, human review for uncertain spans and structured output. Commercial deployment requires a compatible model/license. |
| VS-RDCP-Owner-Delivery-2026-12-11/Projects/Medical-Dataset-Intelligence | 02_QC_REGISTER.csv | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| recording_id,source_sha256,cleaned_sha256,duration_seconds,sample_rate,channels,identifier_span_count,retained_flag_count,boundary_flag_count,manual_review_status,residual_scan_status,overlap_status,reviewer,release_decision,notes |
| Project-Gut-P05-Execution-v3.0/04_DATA_AUDIT | CONSUMER_FEEDBACK_DECK_AUDIT.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 2. The Three Stores: Contracts and Invariants| The source register describes a 13-slide `Tum se Tum Tak` consumer feedback deck. Extracted text includes monthly TVR/TSV trends from May 2024 to July 2025, episode/scene descriptions and rating callouts, chart objects, qualitative consumer reactions, likes/dislikes, character perceptions and concerns. Slides 4–8 contain scene descriptions/chart objects; slides 9–12 include qualitative feedback. |
| Project-Gut-P05-Execution-v3.0/03_PRODUCT_ARCHITECTURE | COST_RELIABILITY_AND_OPERATIONS.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 6. ML/LLM Responsibility Boundary| Choose the lowest-cost architecture that passes data, retrieval, security and workflow acceptance. Avoid separate vector databases, graph databases, streaming infrastructure, multi-agent runtimes or model fine-tuning until evidence requires them. |
| P05_Project_Gut | COST_RELIABILITY_AND_OPERATIONS.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 6. ML/LLM Responsibility Boundary| No market-size, price or ROI number is asserted. Measure actual latency and cost on the frozen set. |
| Project-Gut-P05-Execution-v4.0/08_COMPLETION | EXTERNAL_TECHNICAL_REFERENCE_REGISTER.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Accessed 11 December 2026. These sources support technical design options only; they do not override client requirements or authorize use of a vendor/provider. |
| Project-Gut-Online-Research-v1 | MANIFEST.json | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| "version": "online-research-update-v1.5", |
| VS-RDCP-Owner-Delivery-2026-12-11/Manifests | NOTES.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy |  |
| Project-Gut-Online-Research-v1/05_Session-5_Hybrid-Handoff | ONLINE_OFFLINE_MERGE_CONTRACT.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Purpose:** prevent the online research track and offline implementation track from drifting into separate architectures. |
| Project-Gut-P05-Execution-v4.0/08_COMPLETION | PROJECT_GUT_DATA_AUDIT_RECONCILIATION.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Previously executed deterministic structural audit on the two CSV derivatives embedded in the source compendium: |
| Project-Gut-Online-Research-v1/Sources | PUBLIC_RESEARCH_SOURCE_REGISTER.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Access date:** 11 December 2026. Vendor descriptions are vendor claims. Academic findings are scoped to their studied samples and methods. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | SESSION_2_DATA_RIGHTS_SECURITY_AND_MEASUREMENT_MATRIX.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| 1. BARC's official methodology says viewing is measured through panel meters and processed/weighted; reported viewing is attributed to clock minutes. This is not a census of every viewer. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | SESSION_2_MARKET_SUBSTITUTE_AND_STANDARDS_MAP.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Research date:** 11 December 2026. Public product pages are vendor descriptions, not independent performance validation. |
| Project-Gut-Online-Research-v1/04_Session-4_Experiments | SESSION_4_MVP_EVALUATION_WORK_ORDER.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Vertical slice:** one approved show; one bounded historical period; scripts + approved decks + a small number of episode assets + ratings/research if available. |
| Project-Gut-P05-Execution-v3.0/01_SOURCE_RECONSTRUCTION | STAKEHOLDER_WORKFLOW_MAPS.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Evidence convention:** direct testimony is represented as source-derived; steps not explicit in the supplied reconstructions are marked `UNKNOWN` rather than invented. |
| P05_Project_Gut | STAKEHOLDER_WORKFLOW_MAPS.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Evidence convention:** direct testimony is represented as source-derived; steps not explicit in the supplied reconstructions are marked `UNKNOWN` rather than invented. |
| Project-Gut-P05-Execution-v3.0/04_DATA_AUDIT | TVR_DATA_AUDIT_AND_LIMITATIONS.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Inspected both CSV derivatives embedded in the consolidated source text. This is not an inspection of the original XLSX binary, formulas, formatting, comments, charts or workbook metadata. |
| P05_Project_Gut | USE_CASE_LONGLIST.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Generated from stakeholder workflows and supplied evidence. Full 25–40 expansion possible; top candidates shown with evidence strength. |
| Project-Gut-P05-Execution-v4.0/08_COMPLETION | USE_CASE_SCORING_METHOD_AND_DECISION.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| The authoritative weights are applied exactly: pain/frequency 15%, user value 15%, data readiness 15%, technical feasibility 15%, time-to-proof 10%, workflow fit 10%, governance 10%, cost/operability 5%, differentiation/reuse 5%. Each dimension is 1–5. Composite = weighted mean × 20. |
| Project-Gut-P05-Execution-v3.0/01_SOURCE_RECONSTRUCTION | VINAY_AUDIO_DEDUPLICATION_FINDINGS.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Method:** SHA-256 computed over audio files mounted in the current runtime on 11 December 2026. Hashing establishes byte identity only; it does not establish call purpose, relevance or transcript coverage. |
| Project-Gut-P05-Execution-v3.0/01_SOURCE_RECONSTRUCTION | VINAY_AUDIO_HASH_INVENTORY.csv | integrate_at | 07_proposal/P05_FINAL_PROPOSAL_AND_IDEOLOGY.md ## 8. What Exists Today, and What Does Not| 17-11-2026 07.26 (1).m4a,4522548,69e256f622600e96781436b136e651a5449ab35801cd62f9884777b8a372835c, |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | W01_BUSINESS_OPERATING_MODEL.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Evidence basis:** Vinay transcript 08:00–10:34, 16:50–21:30, 40:12–44:00; existing synthesis §§1–2. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | W03_AUDIENCE_RESEARCH_AND_SIGNALS.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Evidence basis:** Vinay transcript 11:44–16:50, 16:50–21:30, 27:23–29:00; existing synthesis. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | W06_MEDIA_ASSETS_AND_STANDARDS.md | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Public standards:** MovieLabs OMC; SMPTE ST 2067 IMF; Dalet Flex documentation as a commercial MAM example. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | W08_RETRIEVAL_MULTIMODAL_AND_DETERMINISM.md | integrate_at | 07_proposal/P05_FINAL_PROPOSAL_AND_IDEOLOGY.md ## 7. Who Owns What: The Layer Contract| **Evidence basis:** Vinay transcript 31:42–38:24, 38:40–40:12, 45:00–48:26, 51:49–55:00. |
| VS-RDCP-Owner-Delivery-2026-12-11/Manifests | call_audio_manifest.csv | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| filename,date_yyyymmdd,duration_seconds,size_bytes,sha256,duplicate_group,duplicate_of,transcript_available |
| Project-Gut-P05-Execution-v4.0/09_RUNNABLE_REFERENCE | gut_tvr_validate.py | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| """Deterministic structural validator for a two-sheet TVR-style CSV export. |
| Project-Gut-P05-Execution-v4.0/09_RUNNABLE_REFERENCE/fixtures | market_wise.csv | integrate_at | 07_proposal/P05_FINAL_PROPOSAL_AND_IDEOLOGY.md ## 8. What Exists Today, and What Does Not| date,time,show_id,episode_id,hsm_urban,market_tvr |
| Project-Gut-P05-Execution-v4.0/09_RUNNABLE_REFERENCE/tests | test_gut_tvr_validate.py | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| sys.path.insert(0,str(Path(__file__).resolve().parents[1])) |
| Project-Gut-P05-Execution-v4.0/09_RUNNABLE_REFERENCE/fixtures | tg_wise.csv | integrate_at | 07_proposal/P05_FINAL_PROPOSAL_AND_IDEOLOGY.md ## 8. What Exists Today, and What Does Not| date,time,show_id,episode_id,hsm_urban,tvr |
| Project-Gut-P05-Execution-v3.0/04_DATA_AUDIT | tvr_profile.py | integrate_at | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 2. The Three Stores: Contracts and Invariants| """Deterministic CSV profile for Project Gut TVR exports. |
| P05_Project_Gut | 00_MASTER_INDEX.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| All artifacts created from the supplied self-contained archive. Ready for local IDE/ADE continuation. |
| VS-RDCP-Owner-Delivery-2026-12-11/Projects/RAG-RL | 02_EXPERIMENT_TEMPLATE.csv | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| run_id,run_date,corpus_version,company,fold,method,query_set_version,gold_version,top_k,evidence_recall,first_rank_accuracy,answer_correct,wrong_bindings,period_correct,scope_correct,unit_correct,citation_correct,coverage,abstention_correct,latency_seconds,cost_usd,notes |
| Project-Gut-P05-Execution-v3.0/03_PRODUCT_ARCHITECTURE | CAPABILITY_RESPONSIBILITY_MATRIX.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Rule:** model confidence is not authorization, truth or a substitute for source quality. |
| P05_Project_Gut | CAPABILITY_RESPONSIBILITY_MATRIX.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Rule:** model confidence is not authorization, truth or a substitute for source quality. |
| Project-Gut-P05-Execution-v3.0/05_EXPERIMENTS | EXPERIMENT_AND_ACCEPTANCE_PLAN.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Status:** specifications only; all experiments below are **NOT RUN** unless stated. Use permissioned, redacted or synthetic fixtures until client authorization is documented. |
| Project-Gut-P05-Execution-v3.0/07_HANDOFF | FINAL_STATUS_AND_LIMITATIONS.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| `RESEARCH_AND_DESIGN_ARTIFACTS_COMPLETE_FOR_CURRENT_SOURCE_BOUNDARY` |
| Project-Gut-P05-Execution-v3.0 | MANIFEST_SHA256.json | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| "00_CHARTER/P05_CHARTER.md": "abcb07ace87b3eeb636826f29591c4f007586eabd1fa10375f4e0e41b5dc0275", |
| Project-Gut-P05-Execution-v4.0 | MANIFEST_SHA256.json | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| "00_CHARTER/P05_CHARTER.md": "abcb07ace87b3eeb636826f29591c4f007586eabd1fa10375f4e0e41b5dc0275", |
| Project-Gut-P05-Execution-v4.0/10_LOCAL_TASK_PACKETS | P05_IMPLEMENTATION_TASK_PACKETS.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Mapping status:** `BLOCKED — canonical repository definitions unavailable`. Do not assign invented Hack7 mode/agent IDs. These are product task packets to be mapped only after reading the actual local P01–P12 and Hack7 definitions. |
| Project-Gut-Online-Research-v1/00_Governance | PROJECT_GUT_PROBLEM_BRIEF_BASELINE.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Status:** sufficient to begin broad research; not a final client-approved scope. |
| Project-Gut-Online-Research-v1 | README.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Prepared 11 December 2026. This package advances the uploaded last-mile directive with concrete source-grounded artifacts. |
| Project-Gut-P05-Execution-v3.0 | README.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Prepared 11 December 2026. This package advances the uploaded last-mile directive with concrete source-grounded artifacts. |
| Project-Gut-P05-Execution-v4.0 | README.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Prepared 11 December 2026. This package advances the uploaded last-mile directive with concrete source-grounded artifacts. |
| Project-Gut-P05-Execution-v4.0/09_RUNNABLE_REFERENCE | README.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Prepared 11 December 2026. This package advances the uploaded last-mile directive with concrete source-grounded artifacts. |
| Project-Gut-P05-Execution-v3.0/03_PRODUCT_ARCHITECTURE | RECOMMENDED_FIRST_VERTICAL_SLICE.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| A research/analytics user preparing a recurring review of one running show needs to assemble ratings facts, qualitative feedback, relevant content context and prior decisions in one traceable brief, so the human analyst can investigate signals and decide what to discuss or do next. |
| P05_Project_Gut | RECOMMENDED_FIRST_VERTICAL_SLICE.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| 1. Ingest supplied TVR CSVs and feedback text with identity and provenance preserved. |
| Project-Gut-P05-Execution-v3.0/06_RED_TEAM | RED_TEAM_AND_RISK_REVIEW.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Is Project Gut a real workflow problem that requires a new system, or can existing enterprise search, BI, DAM and decision logs solve enough of it? The evidence supports fragmentation and recurring analytic work, but the size of pain and willingness to adopt remain unmeasured. |
| P05_Project_Gut | RED_TEAM_AND_RISK_REVIEW.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| Is the problem real? Yes — fragmentation is documented in GUT note and stakeholder interviews. Is a system needed? Only if the vertical slice demonstrably saves time or increases trust versus manual search. Do not build the full three-lens system first. |
| Project-Gut-P05-Execution-v3.0/03_PRODUCT_ARCHITECTURE | SECURITY_DEPLOYMENT_AND_GOVERNANCE.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| 1. Data classification and source-level rights record before ingestion. |
| P05_Project_Gut | SECURITY_DEPLOYMENT_AND_GOVERNANCE.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| 1. Data classification and source-level rights record before ingestion. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | SESSION_2_RESEARCH_SYNTHESIS_AND_DISSENT.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| 1. Production-management and MAM products already handle many operational workflows. Rebuilding those is a likely waste. |
| Project-Gut-Online-Research-v1/03_Session-3_Architecture | SESSION_3_ARCHITECTURE_PATTERN_COMPARISON.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Relationship:** extends the canonical Project Gut continuation addendum. |
| Project-Gut-Online-Research-v1/03_Session-3_Architecture | SESSION_3_ARCHITECTURE_WORK_ORDER.md | partial_overlap | 07_proposal/P05_FINAL_PROPOSAL_AND_IDEOLOGY.md ## 3. The First Slice, Precisely| 8. Deterministic analytics and calibrated prediction services. |
| Project-Gut-Online-Research-v1/04_Session-4_Experiments | SESSION_4_EXPERIMENT_CARDS.md | partial_overlap | 07_proposal/P05_FINAL_IMPLEMENTATION_INTEGRATION_BLUEPRINT.md ## 2. Execution Phases and Gates| All thresholds must be agreed before test-set evaluation. Client data remains in the approved environment. |
| Project-Gut-Online-Research-v1/05_Session-5_Hybrid-Handoff | SESSION_5_RED_TEAM_PROPOSAL_CHECKLIST.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| The online research and offline IDE/ADE outputs must share the same data contracts, use-case IDs, evaluation definitions and release gates. A final proposal cannot claim implementation, validated model performance or measured ROI unless the offline evidence supports it. |
| P05_Project_Gut | SOURCE_TO_REQUIREMENT_TRACEABILITY.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy |  |
| Project-Gut-P05-Execution-v3.0/03_PRODUCT_ARCHITECTURE | SYSTEM_CONTEXT_AND_COMPONENT_ARCHITECTURE.md | partial_overlap | 07_proposal/P05_FINAL_PROPOSAL_AND_IDEOLOGY.md ## 6. Databases and Retrieval, Per Capability| U[Research / Creative / Acquisition users] --> UI[Permission-aware workspace] |
| P05_Project_Gut | SYSTEM_CONTEXT_AND_COMPONENT_ARCHITECTURE.md | partial_overlap | 07_proposal/P05_FINAL_PROPOSAL_AND_IDEOLOGY.md ## 6. Databases and Retrieval, Per Capability| U[Research / Creative / Acquisition users] --> UI[Permission-aware workspace] |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | W02_EPISODIC_TV_DOMAIN.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 2. The Three Stores: Contracts and Invariants| **Evidence basis:** Vinay transcript 14:00, 18:00–21:30, 40:28–41:44; existing synthesis lifecycle section. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | W04_CREATIVE_DEVELOPMENT_MEMORY.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Evidence basis:** Vinay transcript 11:44–14:00, 38:40–40:28, 42:02–44:00; existing synthesis Create module. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | W05_PRODUCTION_WORKFLOW_SYSTEMS.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Evidence basis:** Vinay transcript 40:28–41:44 and existing synthesis production lifecycle. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | W09_SECURITY_PRIVACY_IP_GOVERNANCE.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Evidence basis:** Vinay transcript 06:17–08:00 (explicit confidentiality), 35:54–38:24 (on-prem discussion), 46:26–46:31 (need-to-know and finance restrictions); existing synthesis §6. |
| Project-Gut-Online-Research-v1/02_Session-2_Independent-Research | W10_PRODUCT_STRATEGY_AND_SKEPTIC.md | partial_overlap | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 9. Source Provenance & Evidence Hierarchy| **Evidence basis:** Vinay transcript 06:05–06:17, 51:49–56:27; existing synthesis proposal and pilot plan. |
| VS-RDCP-Owner-Delivery-2026-12-11/Source-Records/Call-Transcripts | 17-11-2026 07.43.json | preserve (reference, unmoved) | — (retained reference; see register) | First-party Vinay call-transcript JSON copy (portfolio container member); retained per L1 rule, same disposition as sibling 07.26 (also re-labelled preserve) |
| Project-Gut-Online-Research-v1/05_Session-5_Hybrid-Handoff | HACK7_P01_P12_INTEGRATION_MAP.md | reject (retirement candidate) | — (retirement list v2) | Portfolio management content, out of scope for P05 |
| VS-RDCP-Owner-Delivery-2026-12-11 | README.md | reject (retirement candidate) | — (retirement list v2) | Out of scope for P05 Media Second Brain (portfolio context only) |
| VS-RDCP-Owner-Delivery-2026-12-11/Projects/RAG-RL | 01_PRODUCT_AND_METHOD_STATUS.md | reject (retirement candidate) | — (retirement list v2) | Out of scope for P05 Media Second Brain (portfolio context only) |
| VS-RDCP-Owner-Delivery-2026-12-11/Projects/Medical-Dataset-Intelligence | 01_STATUS_AND_QC_GATE.md | reject (retirement candidate) | — (retirement list v2) | Out of scope for P05 Media Second Brain (portfolio context only) |
| VS-RDCP-Owner-Delivery-2026-12-11/Source-Records/RAG-RL | RAGRL-Detailed-report-2026-11-18.docx | reject (retirement candidate) | — (retirement list v2) | RAG-RL portfolio project, out of scope for P05 Media Second Brain |
| VS-RDCP-Owner-Delivery-2026-12-11/Source-Records/RAG-RL | RAGRL-Detailed-report-2026-12-03.docx | reject (retirement candidate) | — (retirement list v2) | RAG-RL portfolio project, out of scope for P05 Media Second Brain |
| VS-RDCP-Owner-Delivery-2026-12-11/Source-Records/RAG-RL | RAGRL-Short-note-2026-11-18.docx | reject (retirement candidate) | — (retirement list v2) | RAG-RL portfolio project, out of scope for P05 Media Second Brain |
| VS-RDCP-Owner-Delivery-2026-12-11/Source-Records/RAG-RL | RAGRL-Findings-professor-2026-11-18.docx | reject (retirement candidate) | — (retirement list v2) | RAG-RL portfolio project, out of scope for P05 Media Second Brain |
| VS-RDCP-Owner-Delivery-2026-12-11/Source-Records/RAG-RL | ARI-Deep-Tech-Analysis-2026-11-14.docx | reject (retirement candidate) | — (retirement list v2) | RAG-RL portfolio project, out of scope for P05 Media Second Brain |
| VS-RDCP-Owner-Delivery-2026-12-11/Source-Records/RAG-RL | RAG-RL-methodology-2026-12-09.docx | reject (retirement candidate) | — (retirement list v2) | RAG-RL portfolio project, out of scope for P05 Media Second Brain |
| VS-RDCP-Owner-Delivery-2026-12-11/Source-Records/RAG-RL | RAGRL-Short-note-2026-12-03.docx | reject (retirement candidate) | — (retirement list v2) | RAG-RL portfolio project, out of scope for P05 Media Second Brain |
| VS-RDCP-Owner-Delivery-2026-12-11/Source-Records/Vault-Vision | VINAY_DIRECTION_2026-11-12.pdf | RETAIN-not-waste | — (retirement list v2) | RETAINED per L1: charter/first-party Vinay artifact — never retireable waste; not on the C-only list |
| VS-RDCP-Owner-Delivery-2026-12-11/Source-Records/Call-Transcripts | Vinay Gahlot(07976828201)_20261129153435.json | RETAIN-not-waste | — (retirement list v2) | RETAINED per L1: charter/first-party Vinay artifact — never retireable waste; not on the C-only list |
| VS-RDCP-Owner-Delivery-2026-12-11/Execution | RAG-RL_benchmark_gate.md | reject (retirement candidate) | — (retirement list v2) | RAG-RL portfolio project, out of scope for P05 Media Second Brain |
| VS-RDCP-Owner-Delivery-2026-12-11/Execution | vault_vision_server_preflight.sh | reject (retirement candidate) | — (retirement list v2) | Vault-Vision infrastructure script, out of scope for P05 |
| VS-RDCP-Owner-Delivery-2026-12-11/Portfolio | 01_DECISION_AND_EXPECTATION_LEDGER.md | reject (retirement candidate) | — (retirement list v2) | Out of scope for P05 Media Second Brain (portfolio context only) |
| VS-RDCP-Owner-Delivery-2026-12-11/Portfolio | 04_CEO_EMAIL_DRAFT.md | reject (retirement candidate) | — (retirement list v2) | Out of scope for P05 Media Second Brain (portfolio context only) |
| VS-RDCP-Owner-Delivery-2026-12-11/Portfolio | 02_SOURCE_INVENTORY.md | reject (retirement candidate) | — (retirement list v2) | Out of scope for P05 Media Second Brain (portfolio context only) |
| VS-RDCP-Owner-Delivery-2026-12-11/Portfolio | 00_PORTFOLIO_DASHBOARD.md | reject (retirement candidate) | — (retirement list v2) | Out of scope for P05 Media Second Brain (portfolio context only) |
| VS-RDCP-Owner-Delivery-2026-12-11/Portfolio | 03_CEO_PROGRESS_REPORT.md | reject (retirement candidate) | — (retirement list v2) | Out of scope for P05 Media Second Brain (portfolio context only) |
| VS-RDCP-Owner-Delivery-2026-12-11/Manifests | archive_file_manifest.csv | reject (retirement candidate) | — (retirement list v2) | Out of scope for P05 Media Second Brain (portfolio context only) |
| Project-Gut-P05-Execution-v3.0/00_CHARTER | P05_CHARTER.md | RETAIN-not-waste | — (retirement list v2) | RETAINED per L1: charter/first-party Vinay artifact — never retireable waste; not on the C-only list |
| Project-Gut-P05-Execution-v4.0/08_COMPLETION | VINAY_CALL_COVERAGE_RECONCILIATION.md | reject (retirement candidate) | — (retirement list v2) | Out of scope for P05 Media Second Brain (portfolio context only) |
| Project-Gut-P05-Execution-v4.0/08_COMPLETION | DATA_RIGHTS_READINESS_INVENTORY.md | reject (retirement candidate) | — (retirement list v2) | Out of scope for P05 Media Second Brain (portfolio context only) |
| P05_Project_Gut | P05_CHARTER.md | RETAIN-not-waste | — (retirement list v2) | RETAINED per L1: charter/first-party Vinay artifact — never retireable waste; not on the C-only list |
| dta.md | dta.md | RETAIN-not-waste | — (retirement list v2) | RETAINED per L1: charter/first-party Vinay artifact — never retireable waste; not on the C-only list |
| dta.md | dta.md | RETAIN-not-waste | — (retirement list v2) | RETAINED per L1: charter/first-party Vinay artifact — never retireable waste; not on the C-only list |
| VS-RDCP-Owner-Delivery-2026-12-11/Source-Records/Call-Transcripts | 17-11-2026 07.26.json | preserve (reference, unmoved) | — | retained container/reference per worker disposition |
| Project-Gut-P05-Execution-v3.0.zip | Project-Gut-P05-Execution-v3.0.zip | preserve (reference, unmoved) | — | retained container/reference per worker disposition |
| VS-RDCP-Owner-Delivery-2026-12-11.zip | VS-RDCP-Owner-Delivery-2026-12-11.zip | preserve (reference, unmoved) | — | retained container/reference per worker disposition |
| Project-Gut-Online-Research-Update-v1.5.zip | Project-Gut-Online-Research-Update-v1.5.zip | preserve (reference, unmoved) | — | retained container/reference per worker disposition |
| Project-Gut-P05-Completion-v4.0.zip | Project-Gut-P05-Completion-v4.0.zip | preserve (reference, unmoved) | — | retained container/reference per worker disposition |
| P05_Project_Gut_Complete_Pack.tar.gz | P05_Project_Gut_Complete_Pack.tar.gz | preserve (reference, unmoved) | — | retained container/reference per worker disposition |

Totals: 39 already-present-at-heading / 34 partial-overlap / 30 integrate-at-heading / 27 reject (21 C-only retirement candidates staged; 6 RETAIN-not-waste) / 6 preserve + the 07.26/07.43 preserve pair. `retired_now` stays 0; nothing moves without L1 approval.

### 9.5 R6 online-originals/handoff Family Disposition (L0-verified 2026-12-12)

R6 inspected all seven online originals, the five handoff consolidation drafts, and the two standalone meeting-audio materials: **111 records, hash-verified 111/111 by L0 against disk**. Decisions: **28 preserve / 2 integrate / 7 reject / 74 duplicate**, zero uninspected (validation = commands + results + negative checks per record).

The two integrates are process-directive documents whose substance is carried at these exact headings: `P05_LAST_MILE_EXECUTION_DIRECTIVE_DO_THE_WORK.md` → Blueprint §2 (phases), §4 (infrastructure), §6 (debt), §7.1 (contracts), §10 (non-claims), §12; `P05_PROJECT_GUT_CONTINUATION_ADDENDUM_2026-12-11.md` → Proposal §1/2/3/4/9/11, Architecture §2.1/2.2/4/8, Blueprint §2/4/12. All anchors verified to exist. These are helper process references — they never override company requirements (A) or the Vinay-cloud reference (B).

Retirement staging: **63 C-only candidates** (list v2 at `05_returns/p05_media_second_brain/recovery_005A/r6_retirement_list_v2.json`, full paths + worker reasons + substance locators). Two `VINAY_DIRECTION_CHRONOLOGY_AND_CALL_COVERAGE.md` copies were removed from the worker's 65-name list per L1 rule — Vinay-direction content is first-party reference, retained, never retired. Company meetings, call transcripts, and the Vinay-cloud overall-solution pair are untouched. Nothing moves until L1 approves the exact list; `retired_now` stays 0.

### 9.6 R4 sarvam Family — Per-Record Disposition (L0-verified, clean text, rev 3)

R4's 69 records hash-verified 69/69 by L0. Verdict vocabulary: INTEGRATE_AT_HEADING / DUPLICATE_OF_CANONICAL / STRUCTURE_ONLY_REAL_DATA / PRESERVE_REFERENCE. Binary containers (docx/pdf/xlsx/zip) carry the plain statement that no text locator was taken rather than byte dumps; heading lists are joined with " / " so every row matches the 6-column header.

| Item | Member/file (full path) | Verdict | Locator | Substance | Reason |
|---|---|---|---|---|---|
| SARVAM-FILE-001 | sarvam/00_INDEX_AND_CHECKPOINT.md | PRESERVE_REFERENCE | sha256 4063b1b36370a45e…; bytes=6722; inspection head: # Project GUT — execution pack: index and checkpoint  /  **Built:** 11 December 2026 · **Version:** 1.0 · **Basis:** the 5 | Pack manifest: what was executed vs NOT RUN (E7 NOT RUN) | retained reference |
| SARVAM-FILE-002 | sarvam/EXPERIMENTS_AND_RESULTS.md | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only | UNIQUE MEASURED RESULTS on the real supplied workbook (REPORTED_RESULT, not reproduced by P05): E1 reconciliation SUPPORTED (week mean 1.548 vs published 1.5; every day rounds exactly); E2 uniformity REJECTED (30-minute grain on 30 dates, 60-minute on one); E3 cross-sheet; E4 scene alignment; E5 segment stability; E6 BM25 retrieval | E1–E6 measured externally; reported, not reproduced |
| SARVAM-FILE-003 | sarvam/register SARVAM_CLIENT_PROPOSAL_DOCX (client-named file) | PRESERVE_REFERENCE | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_CLIENT_PROPOSAL_DOCX | Draft deliverable format | superseded deliverable draft; retained as C reference |
| SARVAM-FILE-004 | sarvam/register SARVAM_CLIENT_PROPOSAL_PDF (client-named file) | DUPLICATE_OF_CANONICAL | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_CLIENT_PROPOSAL_PDF | Format rendering of its DOCX twin; no content beyond the DOCX | duplicate rendering; format conversion of the DOCX twin, no independent content |
| SARVAM-FILE-005 | sarvam/register SARVAM_DISCOVERY_PACK_DOCX_R2 | DUPLICATE_OF_CANONICAL | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_DISCOVERY_PACK_DOCX_R2 | Revision variant; delta vs base revision not content-diffed byte-by-byte (recorded honestly) | revision duplicate: second DOCX revision of the same pack; byte-level delta between revisions not diffed (recorded uncertainty); retained as reference |
| SARVAM-FILE-006 | sarvam/register SARVAM_DISCOVERY_PACK_PDF_R2 | DUPLICATE_OF_CANONICAL | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_DISCOVERY_PACK_PDF_R2 | Rendering of the revision DOCX | duplicate rendering; format conversion of the DOCX twin, no independent content |
| SARVAM-FILE-007 | sarvam/register SARVAM_DISCOVERY_PACK_DOCX | INTEGRATE_AT_HEADING | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_DISCOVERY_PACK_DOCX | 8 confirmed facts, 18 unknowns kept open, 32 candidate opportunities in 8 clusters, 4-variant weighted scorecard, deep architecture sketch, 120-question eval set, red teams (12 findings), T01-T18 DAG | retained reference |
| SARVAM-FILE-008 | sarvam/register SARVAM_DISCOVERY_PACK_PDF | DUPLICATE_OF_CANONICAL | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_DISCOVERY_PACK_PDF | Rendering of the DOCX twin; content identical after format conversion; retained as reference only | duplicate rendering; format conversion of the DOCX twin, no independent content |
| SARVAM-FILE-009 | sarvam/register SARVAM_EVAL_TEMPLATE_XLSX | DUPLICATE_OF_CANONICAL | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_EVAL_TEMPLATE_XLSX | Template structure only | template duplicate; canonical frozen eval authoritative |
| SARVAM-FILE-010 | sarvam/register SARVAM_POC_WORKING_KIT_DOCX | PRESERVE_REFERENCE | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_POC_WORKING_KIT_DOCX | Draft POC kit format | superseded draft; superseded by the three canonical documents; retained as C reference pending L1 retirement approval |
| SARVAM-FILE-011 | sarvam/register SARVAM_POC_WORKING_KIT_PDF | DUPLICATE_OF_CANONICAL | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_POC_WORKING_KIT_PDF | Format rendering of its DOCX twin; no content beyond the DOCX | duplicate rendering; format conversion of the DOCX twin, no independent content |
| SARVAM-FILE-012 | sarvam/PROJECT_GUT_EXECUTION_PACK.zip | DUPLICATE_OF_CANONICAL | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_EXECUTION_PACK_ZIP | Members processed per member; unique measured results recorded under SARVAM_EXPERIMENTS_REPORT; data/ members carry REAL CLIENT DATA (structure-only, never integrated) | container; members processed individually; data members privacy-protected |
| SARVAM-FILE-013 | sarvam/register SARVAM_MASTER_PACK_DOCX | PRESERVE_REFERENCE | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_MASTER_PACK_DOCX | Composite draft | superseded composite draft |
| SARVAM-FILE-014 | sarvam/register SARVAM_MASTER_PACK_PDF | DUPLICATE_OF_CANONICAL | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_MASTER_PACK_PDF | Format rendering of its DOCX twin; no content beyond the DOCX | duplicate rendering; format conversion of the DOCX twin, no independent content |
| SARVAM-FILE-015 | sarvam/register SARVAM_PROPOSAL_CLIENT_DOCX | PRESERVE_REFERENCE | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_PROPOSAL_CLIENT_DOCX | Draft deliverable | superseded draft; superseded by the three canonical documents; retained as C reference pending L1 retirement approval |
| SARVAM-FILE-016 | sarvam/register SARVAM_PROPOSAL_CLIENT_PDF | DUPLICATE_OF_CANONICAL | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_PROPOSAL_CLIENT_PDF | Format rendering of its DOCX twin; no content beyond the DOCX | duplicate rendering; format conversion of the DOCX twin, no independent content |
| SARVAM-FILE-017 | sarvam/register SARVAM_TVR_DICTIONARY_XLSX | INTEGRATE_AT_HEADING | binary container (docx/pdf/xlsx are container formats); no text locator taken — disposition from hash identity and role; full text locators live in the internal register row SARVAM_TVR_DICTIONARY_XLSX | Schema dictionary of the workbook structure | retained reference |
| SARVAM-FILE-018 | sarvam/sarvam.md | INTEGRATE_AT_HEADING | sha256 3b629f164a9ddb6b…; bytes=21628; inspection head: I've read the package. Before I start, three things I need from you — the files arrived with no message, so I don't want | UNIQUE: competitive landscape (Fortify Fabric - cited answers with in-query permissions, human-approved entity merges, MovieLabs OMC mapping; MINEO per-desk media assistants; Glean connected to Rightsline/Fadel); buy-option scored 3.50 third place; Phase-0 NOT_READY_FOR_BROAD_SCAN gate recorded honestly; differentiation thesis: evidenced job, unreachable integration, or data-residency position | retained reference |
| SARVAM-ZIP-002 | experiments/lib_load.py | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | Python script lib_load.py: """Shared loader for the Project GUT TVR extracts.; defines ['load_segments', 'load_markets'] | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-004 | experiments/exp1_reconciliation.py | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | Python script exp1_reconciliation.py: """E1 — Can the minute-level extract reproduce the published programme TVR?; defines [] | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-005 | experiments/results_E1.json | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | JSON result file: keys ['experiment', 'dataset', 'baseline_source', 'daily', 'week_mean_computed', 'week_mean_published']; headline value: {"experiment": "E1_reconciliation_week27", "dataset": "data/tg_wise.csv, sheet TG wise_ HSM Urban, segment NCCS 15+"} | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-006 | experiments/exp2_window_and_integrity.py | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | Python script exp2_window_and_integrity.py: """E2 — Is the covered time window uniform, and are the keys sound?; defines [] | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-007 | experiments/results_E2.json | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | JSON result file: keys ['experiment', 'dates', 'minutes_per_date_mode', 'uniform_window', 'anomalous_dates', 'total_minutes']; headline value: {"experiment": "E2_window_and_key_integrity", "dates": 31} | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-008 | experiments/coverage_by_date.csv | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | CSV dataset, 31 data rows x 4 columns (Date, minutes, first, last); structure-only handling, no row values reproduced | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-009 | experiments/exp3_cross_sheet.py | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | Python script exp3_cross_sheet.py: """E3 — Do the two sheets agree where they overlap?; defines [] | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-010 | experiments/results_E3.json | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | JSON result file: keys ['experiment', 'joined_rows', 'segments_rows', 'markets_rows', 'max_abs_diff', 'mean_abs_diff']; headline value: {"experiment": "E3_cross_sheet_equivalence", "joined_rows": 960} | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-011 | experiments/exp4_scene_alignment.py | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | Python script exp4_scene_alignment.py: """E4 — Are the deck's declared scene timecodes usable as an alignment source?; defines ['minutes_of'] | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-012 | experiments/results_E4.json | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | JSON result file: keys ['experiment', 'episode_date', 'published_episode_tvr', 'computed_episode_mean', 'scenes_declared', 'timecodes_declared']; headline value: {"experiment": "E4_scene_alignment", "episode_date": "2025-07-08"} | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-013 | experiments/exp5_segment_stability.py | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | Python script exp5_segment_stability.py: """E5 — Are audience-segment level claims stable enough to be made daily?; defines [] | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-014 | experiments/results_E5.json | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | JSON result file: keys ['experiment', 'segments', 'dates', 'median_pairwise_spearman', 'p10_pairwise_spearman', 'p90_pairwise_spearman']; headline value: {"experiment": "E5_segment_stability", "segments": 66} | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-015 | experiments/segment_daily_means.csv | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | CSV dataset, 31 data rows x 67 columns (Date, NCCS 15+, NCCS 15+ Male, NCCS 15+ Female, NCCS A 15+…); structure-only handling, no row values reproduced | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-016 | experiments/exp6_retrieval_bm25.py | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | Python script exp6_retrieval_bm25.py: """E6 — Can a lexical retriever find the right slide for a real creative question?; defines ['tok', 'bm25'] | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-017 | experiments/results_E6.json | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | JSON result file: keys ['experiment', 'corpus', 'queries', 'recall_at_3', 'mrr', 'failures']; headline value: {"experiment": "E6_retrieval_bm25", "corpus": "13 slides, text extraction only (charts and images unavailable)"} | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-019 | experiments/fixtures/e7_scene_list.json | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | JSON result file: keys ['episode_id', 'episode_date', 'show', 'scenes_declared', 'scenes', 'source']; headline value: {"episode_id": "ep_002", "episode_date": "2025-07-08"} | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-021 | data/tg_wise.csv | STRUCTURE_ONLY_REAL_DATA | data/tg_wise.csv line 1 (header row): ﻿Regions, Channel, Year&Week, Date, Week Day, TimeBand… (967 data rows) | Real client data file: 967 data rows × 74 columns. STRUCTURE-ONLY RULE: aggregate shape and column taxonomy only in canonical artifacts — never row values; not recorded as integrated content. | Real client data; retention follows the A-original rights gate; excluded from any integration claim |
| SARVAM-ZIP-022 | data/mktwise.csv | STRUCTURE_ONLY_REAL_DATA | data/mktwise.csv line 1 (header row): ﻿Channel, Year&Week, Date, Week Day, TimeBand, NCCS 15+… (968 data rows) | Real client data file: 968 data rows × 24 columns. STRUCTURE-ONLY RULE: aggregate shape and column taxonomy only in canonical artifacts — never row values; not recorded as integrated content. | Real client data; retention follows the A-original rights gate; excluded from any integration claim |
| SARVAM-ZIP-023 | data/consumer_feedback_deck.txt | STRUCTURE_ONLY_REAL_DATA | data/consumer_feedback_deck.txt line 1 (header row): ## SOURCE 12: `P05_SELF_CONTAINED_KNOWLEDGE_ARCHIVE_2026-12-11/04_CLIENT_DATA/CONSUMER_FEEDBACK/Consumer Feedback Report-Tum se Tum Tak (1).pptx.txt` (211 data rows) | Real client data file: 211 data rows × 1 columns. STRUCTURE-ONLY RULE: aggregate shape and column taxonomy only in canonical artifacts — never row values; not recorded as integrated content. | Real client data; retention follows the A-original rights gate; excluded from any integration claim |
| SARVAM-ZIP-024 | WP01_Stakeholder_workflows_and_user_jobs.md | DUPLICATE_OF_CANONICAL | WP01_Stakeholder_workflows_and_user_jobs.md headings: WP01 — Stakeholder workflows and user jobs / 1. Users and decision context / 2. Evidence gathered | Workpackage note WP01_Stakeholder_workflows_and_user_jobs.md: headings — WP01 — Stakeholder workflows and user jobs  /  1. Users and decision context  /  2. Evidence gathered | Sarvam WP summary; same WP substance from the gpt container is carried in §9.4 (W0x rows) and condensed into the canonical documents (Architecture §1-§8, Proposal §4, Blueprint §1) |
| SARVAM-ZIP-025 | WP02_RUN.md | DUPLICATE_OF_CANONICAL | WP02_RUN.md headings: WP02 — RUN — running-show intelligence / 1. Users and decision context / 2. Evidence gathered | Workpackage note WP02_RUN.md: headings — WP02 — RUN — running-show intelligence  /  1. Users and decision context  /  2. Evidence gathered | Sarvam WP summary; same WP substance from the gpt container is carried in §9.4 (W0x rows) and condensed into the canonical documents (Architecture §1-§8, Proposal §4, Blueprint §1) |
| SARVAM-ZIP-026 | WP03_CREATE.md | DUPLICATE_OF_CANONICAL | WP03_CREATE.md headings: WP03 — CREATE — development and creative exploration / 1. Users and decision context / 2. Evidence gathered | Workpackage note WP03_CREATE.md: headings — WP03 — CREATE — development and creative exploration  /  1. Users and decision context  /  2. Evidence gathered | Sarvam WP summary; same WP substance from the gpt container is carried in §9.4 (W0x rows) and condensed into the canonical documents (Architecture §1-§8, Proposal §4, Blueprint §1) |
| SARVAM-ZIP-027 | WP04_INVEST.md | DUPLICATE_OF_CANONICAL | WP04_INVEST.md headings: WP04 — INVEST — acquisition and film evaluation / 1. Users and decision context / 2. Evidence gathered | Workpackage note WP04_INVEST.md: headings — WP04 — INVEST — acquisition and film evaluation  /  1. Users and decision context  /  2. Evidence gathered | Sarvam WP summary; same WP substance from the gpt container is carried in §9.4 (W0x rows) and condensed into the canonical documents (Architecture §1-§8, Proposal §4, Blueprint §1) |
| SARVAM-ZIP-028 | WP05_Creative_execution_and_production_workflow.md | DUPLICATE_OF_CANONICAL | WP05_Creative_execution_and_production_workflow.md headings: WP05 — Creative execution and production workflow / 1. Users and decision context / 2. Evidence gathered | Workpackage note WP05_Creative_execution_and_production_workflow.md: headings — WP05 — Creative execution and production workflow  /  1. Users and decision context  /  2. Evidence gathered | Sarvam WP summary; same WP substance from the gpt container is carried in §9.4 (W0x rows) and condensed into the canonical documents (Architecture §1-§8, Proposal §4, Blueprint §1) |
| SARVAM-ZIP-029 | WP06_Audience_research_measurement_quality_and_simulation_limits.md | DUPLICATE_OF_CANONICAL | WP06_Audience_research_measurement_quality_and_simulation_limits.md headings: WP06 — Audience research, measurement quality and simulation limits / 1. Users and decision context / 2. Evidence gathered | Workpackage note WP06_Audience_research_measurement_quality_and_simulation_limits.md: headings — WP06 — Audience research, measurement quality and simulation limits  /  1. Users and decision context  /  2. Evidence gathered | Sarvam WP summary; same WP substance from the gpt container is carried in §9.4 (W0x rows) and condensed into the canonical documents (Architecture §1-§8, Proposal §4, Blueprint §1) |
| SARVAM-ZIP-030 | WP07_Data_architecture_knowledge_representation_retrieval_and_provenance.md | DUPLICATE_OF_CANONICAL | WP07_Data_architecture_knowledge_representation_retrieval_and_provenance.md headings: WP07 — Data architecture, knowledge representation, retrieval and provenance / 1. Users and decision context / 2. Evidence gathered | Workpackage note WP07_Data_architecture_knowledge_representation_retrieval_and_provenance.md: headings — WP07 — Data architecture, knowledge representation, retrieval and provenance  /  1. Users and decision context  /  2. Evidence gathered | Sarvam WP summary; same WP substance from the gpt container is carried in §9.4 (W0x rows) and condensed into the canonical documents (Architecture §1-§8, Proposal §4, Blueprint §1) |
| SARVAM-ZIP-031 | WP08_Deterministic_LLM_workflow_reliability_and_evaluation.md | DUPLICATE_OF_CANONICAL | WP08_Deterministic_LLM_workflow_reliability_and_evaluation.md headings: WP08 — Deterministic / LLM workflow reliability and evaluation / 1. Users and decision context / 2. Evidence gathered | Workpackage note WP08_Deterministic_LLM_workflow_reliability_and_evaluation.md: headings — WP08 — Deterministic / LLM workflow reliability and evaluation  /  1. Users and decision context  /  2. Evidence gathered | Sarvam WP summary; same WP substance from the gpt container is carried in §9.4 (W0x rows) and condensed into the canonical documents (Architecture §1-§8, Proposal §4, Blueprint §1) |
| SARVAM-ZIP-032 | WP09_Privacy_security_deployment_governance_and_rights.md | DUPLICATE_OF_CANONICAL | WP09_Privacy_security_deployment_governance_and_rights.md headings: WP09 — Privacy, security, deployment, governance and rights / 1. Users and decision context / 2. Evidence gathered | Workpackage note WP09_Privacy_security_deployment_governance_and_rights.md: headings — WP09 — Privacy, security, deployment, governance and rights  /  1. Users and decision context  /  2. Evidence gathered | Sarvam WP summary; same WP substance from the gpt container is carried in §9.4 (W0x rows) and condensed into the canonical documents (Architecture §1-§8, Proposal §4, Blueprint §1) |
| SARVAM-ZIP-033 | WP10_Product_strategy_economics_build_buy_partner_and_red_team.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 30 lines; headings: WP10 — Product strategy, economics, build/buy/partner and red team  /  1. Users and decision context  /  2. Evidence gathered | Sarvam's condensed WP summary; canonical W01-W10 live in 03_research/ and are folded into the canonical documents |
| SARVAM-ZIP-034 | USE_CASE_LONGLIST_AND_SCORECARD.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 46 lines; headings: Use-case longlist, weighted scorecard and dissent  /  Ranked longlist  /  Reading the table | Sarvam's condensed WP summary; canonical W01-W10 live in 03_research/ and are folded into the canonical documents |
| SARVAM-ZIP-035 | SOURCE_TO_REQUIREMENT_TRACEABILITY.csv | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | CSV dataset, 28 data rows x 6 columns (requirement_id, requirement, source, evidence_class, artifact…); structure-only handling, no row values reproduced | Sarvam variant of canonical governance/evidence artifact; canonical versions authoritative |
| SARVAM-ZIP-036 | EXPERIMENTS_AND_RESULTS.md | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | Markdown doc, 72 lines; headings: Experiments and results  /  Summary  /  E1 — Reconciliation of week 27 | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-037 | P05_CHARTER.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 71 lines; headings: P05 / Project GUT — Project Charter  /  1. Mission  /  2. Problem statement | Sarvam variant of canonical governance/evidence artifact; canonical versions authoritative |
| SARVAM-ZIP-038 | STAKEHOLDER_WORKFLOW_MAPS.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 98 lines; headings: Stakeholder workflow maps  /  1. Prashant — weekly running-show review (the selected workflow)  /  2. Veena — show development | Sarvam variant of canonical governance/evidence artifact; canonical versions authoritative |
| SARVAM-ZIP-039 | REQUIREMENTS_DECISIONS_UNKNOWNS_CONFLICTS.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 46 lines; headings: Requirements, decisions, unknowns and contradictions  /  1. Requirements  /  2. Decisions taken in this pack | Sarvam variant of canonical governance/evidence artifact; canonical versions authoritative |
| SARVAM-ZIP-040 | CLAUDE_PROPOSAL_AUDIT.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 46 lines; headings: Audit of the "Creative AI Content Brain" proposal (10 December 2026)  /  Verdict distribution  /  Claim-by-claim | Sarvam variant of canonical governance/evidence artifact; canonical versions authoritative |
| SARVAM-ZIP-041 | DATA_RIGHTS_READINESS_INVENTORY.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 38 lines; headings: Data rights and readiness inventory  /  1. What is actually in hand  /  2. What may be done with it | Sarvam variant of canonical governance/evidence artifact; canonical versions authoritative |
| SARVAM-ZIP-042 | PRODUCT_VARIANTS_COMPARISON.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 61 lines; headings: Product variants comparison  /  Variant A — Reconciliation-first data plane with an evidence view  /  Variant B — Data plane plus scene alignment plus dec | earlier variant/architecture draft; superseded by Architecture §1-§8 consolidation |
| SARVAM-ZIP-043 | RECOMMENDED_FIRST_VERTICAL_SLICE.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 54 lines; headings: Recommended first vertical slice  /  The slice, end to end  /  What is built, in order | earlier variant/architecture draft; superseded by Architecture §1-§8 consolidation |
| SARVAM-ZIP-044 | SYSTEM_CONTEXT_AND_COMPONENT_ARCHITECTURE.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 53 lines; headings: System context and component architecture  /  1. Context  /  2. Components, with the reason each exists | earlier variant/architecture draft; superseded by Architecture §1-§8 consolidation |
| SARVAM-ZIP-045 | DATA_AND_KNOWLEDGE_MODEL.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 74 lines; headings: Data and knowledge model  /  1. Entities  /  2. Invariants (each one is a test) | earlier variant/architecture draft; superseded by Architecture §1-§8 consolidation |
| SARVAM-ZIP-046 | CAPABILITY_RESPONSIBILITY_MATRIX.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 36 lines; headings: Capability responsibility matrix  /  The three rules  /  How this is checked in code review | earlier variant/architecture draft; superseded by Architecture §1-§8 consolidation |
| SARVAM-ZIP-047 | SECURITY_DEPLOYMENT_AND_GOVERNANCE.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 37 lines; headings: Security, deployment and governance  /  1. Deployment options  /  2. Access model | earlier variant/architecture draft; superseded by Architecture §1-§8 consolidation |
| SARVAM-ZIP-048 | COST_RELIABILITY_AND_OPERATIONS.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 41 lines; headings: Cost, reliability and operations  /  1. Cost model  /  2. Reliability | earlier variant/architecture draft; superseded by Architecture §1-§8 consolidation |
| SARVAM-ZIP-049 | DATA_AUDIT_AND_UNAVAILABLE_MATERIAL.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 47 lines; headings: Data audit and unavailable-material register  /  1. What was inspected, and how  /  2. Data-quality findings | pack artifact; substance carried by canonical corpus |
| SARVAM-ZIP-050 | EXPERIMENT_SPEC_E7_SCENE_ALIGNMENT.md | INTEGRATE_AT_HEADING | 07_proposal/P05_FINAL_ARCHITECTURE_AND_METHODOLOGY.md ## 8. Evaluation Methodology (Frozen) — REPORTED_RESULT only, never acceptance evidence | Markdown doc, 35 lines; headings: E7 — Scene alignment automation  /  Hypothesis  /  Why it matters | measured experiment artifact; recorded as reported result |
| SARVAM-ZIP-051 | RED_TEAM_AND_RISK_REVIEW.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 29 lines; headings: Red team and risk review  /  The three attacks that survived and changed the design  /  Residual risks accepted | earlier red-team/decision draft; superseded; risks carried at Proposal §11 |
| SARVAM-ZIP-052 | FINAL_RECOMMENDATION_AND_DECISION_LOG.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 52 lines; headings: Final recommendation and decision log  /  1. The recommendation in one page  /  What it is, for whom | earlier red-team/decision draft; superseded; risks carried at Proposal §11 |
| SARVAM-ZIP-053 | PROPOSAL_READY_TECHNICAL_BRIEF.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 52 lines; headings: Proposal-ready technical brief  /  1. What we found in your data  /  2. What we propose | pack artifact; substance carried by canonical corpus |
| SARVAM-ZIP-054 | LOCAL_IDE_ADE_HACK7_HANDOFF.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 91 lines; headings: Local IDE/ADE + Hack7 handoff  /  1. Task packets  /  T01 — Ingestion with structural assertions | pack artifact; substance carried by canonical corpus |
| SARVAM-ZIP-055 | 00_INDEX_AND_CHECKPOINT.md | DUPLICATE_OF_CANONICAL | canonical corpus (see reason) | Markdown doc, 83 lines; headings: Project GUT — execution pack: index and checkpoint  /  1. What was executed  /  2. Experiment results at a glance | pack artifact; substance carried by canonical corpus |

Execution-pack ZIP flag: `sarvam/PROJECT_GUT_EXECUTION_PACK.zip` (51 files: 3 real-data + 9 WP + 39 others) is on NO retirement list; equivalent-copy check in the register row. Sarvam E1–E6 are REPORTED_RESULT only.

TVR minute workbook — measured facts (L1-directed; **unresolved as stated**): 6 identifier columns, **66 named demographic cuts**, each data row carries **67 numeric values**, 960 data rows, one region, weeks 2025 W27–W31. The 65-versus-66 question is **not declared solved** and the extra numeric cell is **not adjudicated**; the workbook is untouched. Canonical text carries only these measured facts as the column-count record, and no cell is picked as the extra; incidental mentions of "65" or "68" elsewhere in source-quote contexts are not column-count adjudications. (Cross-note: Sarvam's E5 reports 66 audience segments — consistent with the 66 named cuts; the 67th numeric value per row remains unattributed.)

### 9.7 R3 kimi/qwen Family — Per-Record Disposition (L0-verified, rendered record-for-record from R3_CANONICAL_SAFE_RECORDS.json)

R3 inspected 130 records (7 standalone + 3 zip containers + 120 archive members): **decision reject 91 / duplicate 39 / 0 pending**, inspection_status INSPECTED on all 130 — the zero-integrate verdict is RECORDED, nothing invented as contribution. Owner mapping 130/130 to 10 class-C register rows (OWNER_MAP.json, container rule; supersedes the interim map). All 130 hashes re-verified from live bytes. Charter copies (3) excluded from the retirement list per L1 retained_not_waste; member-level entries flagged `requires_container_rewrite`; retired_now 0.

| Record | Kind | Container/Path | Member | Class | Content locator (full first) | Decision | Rejection reason |
|---|---|---|---|---|---|---|---|
| R3-0001 | standalone_file | kimi/P05_CONTINUATION_EXECUTION_PACK.md | — | C | {'kind': 'line', 'locator': 'line 1', 'value': '# P05 / PROJECT GUT — CONTINUATION EXECUTION PACK (P05-01 → P05-14)'} | reject | Superseded delta/execution plan; it mixes a 65-column helper count with stale discovery-state claims and predates canonical v2. |
| R3-0002 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | 00_MANIFEST.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# P05 EXECUTION PACK — MANIFEST'} | reject | Superseded helper execution plan/manifest; its own labels distinguish one pack-local run, a synthetic fixture, and NOT RUN work, while canonical v2 is the stronger evaluated state. |
| R3-0003 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase0/CLAUDE_PROPOSAL_AUDIT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# 03 — CLAUDE PROPOSAL AUDIT (`overall solution.docx`, 10 Dec 2026)'} | reject | Superseded class-C helper reconstruction/traceability; canonical first-party evidence, the 003A correction, and the current source register supersede it. |
| R3-0004 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase0/DATA_RIGHTS_READINESS_INVENTORY.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# DATA RIGHTS & READINESS INVENTORY'} | reject | Superseded class-C helper artifact; no merge-eligible unique canonical contribution. |
| R3-0005 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase0/P05_CHARTER.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# P05 CHARTER — Project Gut / Creative AI Content Brain'} | reject | Superseded class-C helper reconstruction/traceability; canonical first-party evidence, the 003A correction, and the current source register supersede it. |
| R3-0006 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase0/REQUIREMENTS_DECISIONS_UNKNOWNS_CONFLICTS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# REQUIREMENTS / DECISIONS / UNKNOWNS / CONFLICTS REGISTER'} | reject | Superseded class-C helper reconstruction/traceability; canonical first-party evidence, the 003A correction, and the current source register supersede it. |
| R3-0007 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase0/SOURCE_TO_REQUIREMENT_TRACEABILITY.csv | C | {'kind': 'csv_header', 'locator': 'row 1', 'value': ['req_id', 'requirement', 'source_evidence', 'evidence_class', 'confidence_or_status']} | reject | Superseded class-C helper reconstruction/traceability; canonical first-party evidence, the 003A correction, and the current source register supersede it. |
| R3-0008 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase0/STAKEHOLDER_WORKFLOW_MAPS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# 02 — STAKEHOLDER WORKFLOW MAPS AND CALL COVERAGE'} | reject | Superseded class-C helper reconstruction/traceability; canonical first-party evidence, the 003A correction, and the current source register supersede it. |
| R3-0009 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/DISSENT_REGISTER.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# DISSENT REGISTER'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0010 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/USE_CASE_LONGLIST_AND_SCORECARD.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# USE-CASE LONGLIST — 30 candidates, weighted scorecard'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0011 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/W01_REPORT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# W01 — Institutional creative memory & operating model'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0012 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/W02_REPORT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# W02 — RUN: running-show intelligence'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0013 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/W03_REPORT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# W03 — CREATE: development & creative exploration'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0014 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/W04_REPORT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# W04 — INVEST: acquisition & content evaluation'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0015 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/W05_REPORT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# W05 — Creative execution & production workflow'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0016 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/W06_REPORT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# W06 — Audience research, measurement quality & simulation limits'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0017 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/W07_REPORT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# W07 — Knowledge model, provenance & temporal memory'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0018 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/W08_REPORT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# W08 — Deterministic/probabilistic methods & workflow reliability'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0019 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/W09_REPORT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# W09 — Privacy, security, deployment & governance'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0020 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/W10_REPORT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# W10 — Product strategy, economics & red-team skeptic'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0021 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase1/use_case_scores.csv | C | {'kind': 'csv_header', 'locator': 'row 1', 'value': ['rank', 'id', 'use_case', 'lens', 'weighted_score_100']} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0022 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase2/CAPABILITY_RESPONSIBILITY_MATRIX.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# CAPABILITY RESPONSIBILITY MATRIX'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already state the consolidated boundaries and current implementation state. |
| R3-0023 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase2/COST_RELIABILITY_AND_OPERATIONS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# COST, RELIABILITY AND OPERATIONS'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already state the consolidated boundaries and current implementation state. |
| R3-0024 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase2/DATA_AND_KNOWLEDGE_MODEL.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# DATA AND KNOWLEDGE MODEL'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already state the consolidated boundaries and current implementation state. |
| R3-0025 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase2/PRODUCT_VARIANTS_COMPARISON.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# PRODUCT VARIANTS COMPARISON'} | reject | Competing external-agent variant proposal; the three final documents already contain one consolidated method and the packet forbids a new alternative proposal. |
| R3-0026 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase2/RECOMMENDED_FIRST_VERTICAL_SLICE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# RECOMMENDED FIRST VERTICAL SLICE'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already state the consolidated boundaries and current implementation state. |
| R3-0027 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase2/SECURITY_DEPLOYMENT_AND_GOVERNANCE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# SECURITY, DEPLOYMENT AND GOVERNANCE'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already state the consolidated boundaries and current implementation state. |
| R3-0028 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase2/SYSTEM_CONTEXT_AND_COMPONENT_ARCHITECTURE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# SYSTEM CONTEXT & COMPONENT ARCHITECTURE'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already state the consolidated boundaries and current implementation state. |
| R3-0029 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase3/DATA_PROFILE_TVR_WORKBOOK.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# 04 — TVR WORKBOOK PROFILING REPORT (MEASURED)'} | reject | Stale helper measurement over derived CSVs; its 66-value-column accounting conflicts with the GUT pack's 65-segment count, and the native A3 workbook audit is the stronger canonical evidence. |
| R3-0030 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase3/EVIDENCE_EXTRACTION_TABLES.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# EVIDENCE EXTRACTION TABLES'} | reject | Package-local helper measurement/availability record; it is not the canonical ledger or native data-audit evidence. |
| R3-0031 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase3/SOURCE_COVERAGE_AND_UNAVAILABLE_MATERIAL.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# SOURCE COVERAGE & UNAVAILABLE-MATERIAL REGISTER'} | reject | Package-local helper measurement/availability record; it is not the canonical ledger or native data-audit evidence. |
| R3-0032 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase3/data/source_register_sizes.csv | C | {'kind': 'csv_header', 'locator': 'row 1', 'value': ['source_file', 'bytes', 'words']} | reject | Package-local helper measurement/availability record; it is not the canonical ledger or native data-audit evidence. |
| R3-0033 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase3/data/tvr_profile.json | C | {'kind': 'json_key', 'locator': '$.TG_wise__HSM_Urban', 'value': 'dict[25]'} | reject | Stale helper measurement over derived CSVs; its 66-value-column accounting conflicts with the GUT pack's 65-segment count, and the native A3 workbook audit is the stronger canonical evidence. |
| R3-0034 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase3/data/tvr_profile_summary.csv | C | {'kind': 'csv_header', 'locator': 'row 1', 'value': ['sheet', 'rows', 'cols_total', 'n_value_cols', 'date_min', 'date_max', 'distinct_dates', 'timeband_count', 'tb_first', 'tb_last', 'null_cells_in_values', 'zero_cells', 'negative_cells', 'dup_full_keys', 'val_min', 'val_max', 'val_mean', 'val_p50', 'rows_per_date_min', 'rows_per_date_max']} | reject | Stale helper measurement over derived CSVs; its 66-value-column accounting conflicts with the GUT pack's 65-segment count, and the native A3 workbook audit is the stronger canonical evidence. |
| R3-0035 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase4/EXECUTED_RUNS.json | C | {'kind': 'json_value', 'locator': '$.e01_stdout', 'value': ''} | reject | Pack-local helper evidence over extracted CSVs; it cannot replace the current canonical v2 frozen evaluation or native A3 audit. |
| R3-0036 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase4/EXPERIMENT_PLAN.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# EXPERIMENT PLAN (thresholds frozen BEFORE any tuning)'} | reject | Superseded helper execution plan/manifest; its own labels distinguish one pack-local run, a synthetic fixture, and NOT RUN work, while canonical v2 is the stronger evaluated state. |
| R3-0037 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase4/RESULTS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# EXPERIMENT RESULTS & FAILURE ANALYSIS'} | reject | Pack-local helper evidence over extracted CSVs; it cannot replace the current canonical v2 frozen evaluation or native A3 audit. |
| R3-0038 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase5/FINAL_RECOMMENDATION_AND_DECISION_LOG.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# FINAL RECOMMENDATION AND DECISION LOG'} | reject | Superseded helper recommendation and self-assigned technical decisions; canonical v2 and the current phase gates are authoritative. |
| R3-0039 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase5/LOCAL_IDE_ADE_HACK7_HANDOFF.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# LOCAL IDE/ADE + HACK7 HANDOFF'} | reject | Helper task packets predate the integrated canonical Scene Lab → Show Memory → loopback UI slice and do not prove the current implementation. |
| R3-0040 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase5/PROPOSAL_READY_TECHNICAL_BRIEF.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# PROPOSAL-READY TECHNICAL BRIEF (for Vinay / client)'} | reject | Helper client-facing brief overstates execution status and contains unsupported scope/completion framing; the canonical proposal is internal, bounded, and explicit about non-claims. |
| R3-0041 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | phase5/RED_TEAM_AND_RISK_REVIEW.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# RED-TEAM AND RISK REVIEW'} | reject | Helper red-team overlaps canonical non-claims, dependency gates, and known debt; it adds no merge-eligible requirement. |
| R3-0042 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | scripts/e01_tvr_validator.py | C | {'kind': 'line', 'locator': 'line 1', 'value': '#!/usr/bin/env python3'} | reject | Pack-local helper evidence over extracted CSVs; it cannot replace the current canonical v2 frozen evaluation or native A3 audit. |
| R3-0043 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | scripts/e02_alias_baseline.py | C | {'kind': 'line', 'locator': 'line 1', 'value': '#!/usr/bin/env python3'} | reject | Synthetic-only alias fixture; it is inconclusive for client data and is not canonical evaluation evidence. |
| R3-0044 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | scripts/e04_citation_verifier.py | C | {'kind': 'line', 'locator': 'line 1', 'value': '#!/usr/bin/env python3'} | reject | Helper scaffold explicitly marked NOT RUN; an unexecuted contract is not a result or canonical integration candidate. |
| R3-0045 | archive_member | kimi/P05_EXECUTION_2026-12-11.zip | scripts/e07_retrieval_benchmark.py | C | {'kind': 'line', 'locator': 'line 1', 'value': '#!/usr/bin/env python3'} | reject | Helper scaffold explicitly marked NOT RUN; an unexecuted contract is not a result or canonical integration candidate. |
| R3-0046 | zip_container | kimi/P05_EXECUTION_2026-12-11.zip | (container) | C | {'kind': 'zip_central_directory', 'locator': 'kimi/P05_EXECUTION_2026-12-11.zip', 'value': '44 entries (44 files, 0 directory entries)'} | reject | Superseded 44-member external-agent execution container; every member is inspected in child records and no container-level canonical insertion is warranted. |
| R3-0047 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | eval_fixtures/ | C | {'kind': 'zip_central_directory', 'locator': 'eval_fixtures/', 'value': 'directory entry; 0 bytes'} | reject | Superseded class-C helper artifact; no merge-eligible unique canonical contribution. |
| R3-0048 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | CAPABILITY_RESPONSIBILITY_MATRIX.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# CAPABILITY_RESPONSIBILITY_MATRIX.md — deterministic / probabilistic / human, per E-07'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already contain the consolidated method and current implementation state. |
| R3-0049 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | CLAUDE_PROPOSAL_AUDIT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# CLAUDE_PROPOSAL_AUDIT.md — claim-by-claim (overall solution.docx, SRC 14)'} | reject | Superseded class-C helper reconstruction/traceability; canonical first-party evidence, the 003A correction, and the current source register supersede it. |
| R3-0050 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | COST_RELIABILITY_AND_OPERATIONS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# COST_RELIABILITY_AND_OPERATIONS.md'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already contain the consolidated method and current implementation state. |
| R3-0051 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | DATA_AND_KNOWLEDGE_MODEL.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# DATA_AND_KNOWLEDGE_MODEL.md — logical schema (pilot)'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already contain the consolidated method and current implementation state. |
| R3-0052 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | DATA_AUDIT_REPORT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# DATA_AUDIT_REPORT.md — Phase 3'} | reject | Stale helper audit over derived CSVs; its 65-segment count and NCCS range conflict with the execution pack's 66-value-column accounting, and the native A3 workbook audit is stronger. |
| R3-0053 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | DATA_RIGHTS_READINESS_INVENTORY.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# DATA_RIGHTS_READINESS_INVENTORY.md'} | reject | Superseded class-C helper artifact; no merge-eligible unique canonical contribution. |
| R3-0054 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | DISSENT_REGISTER.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# DISSENT_REGISTER.md'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0055 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | EXP1_result.json | C | {'kind': 'json_key', 'locator': '$.TG', 'value': 'dict[13]'} | reject | Stale helper audit over derived CSVs; its 65-segment count and NCCS range conflict with the execution pack's 66-value-column accounting, and the native A3 workbook audit is stronger. |
| R3-0056 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | EXPERIMENT_PLAN_AND_RESULTS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# EXPERIMENT_PLAN_AND_RESULTS.md — Phase 4'} | reject | Helper experiment ledger: only EXP-1 ran; four other evaluations are explicitly NOT RUN, so it cannot replace the canonical frozen evaluation. |
| R3-0057 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | FINAL_RECOMMENDATION_AND_DECISION_LOG.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# FINAL_RECOMMENDATION_AND_DECISION_LOG.md'} | reject | Superseded helper recommendation and self-assigned decisions; canonical v2 and current phase gates are authoritative. |
| R3-0058 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | LOCAL_IDE_ADE_HACK7_HANDOFF.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# LOCAL_IDE_ADE_HACK7_HANDOFF.md — implementation task packets'} | reject | Helper task packets predate the integrated canonical Scene Lab → Show Memory → loopback UI slice and do not prove the current implementation. |
| R3-0059 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | P05_CHARTER.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# P05_CHARTER.md — Project Gut / Creative AI Content Brain'} | reject | Superseded class-C helper reconstruction/traceability; canonical first-party evidence, the 003A correction, and the current source register supersede it. |
| R3-0060 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | PRODUCT_VARIANTS_COMPARISON.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# PRODUCT_VARIANTS_COMPARISON.md — Variants A-D with full specifications'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already contain the consolidated method and current implementation state. |
| R3-0061 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | PROPOSAL_READY_TECHNICAL_BRIEF.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# PROPOSAL_READY_TECHNICAL_BRIEF.md — for Vinay → client'} | reject | Unsupported 4–6-weeks-after-data-access framing and client-facing completion language; neither is an agreed scope, date, or client commitment. |
| R3-0062 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | README_INDEX.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# P05 / PROJECT GUT — MASTER INDEX & RESUME GUIDE'} | reject | Stale completion narrative ('discovery and proposal complete' and only human work remains); the canonical build/freeze/independent-review gates were still active. |
| R3-0063 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | RECOMMENDED_FIRST_VERTICAL_SLICE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# RECOMMENDED_FIRST_VERTICAL_SLICE.md'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already contain the consolidated method and current implementation state. |
| R3-0064 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | RED_TEAM_AND_RISK_REVIEW.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# RED_TEAM_AND_RISK_REVIEW.md — Phase 5'} | reject | Helper red-team overlaps canonical non-claims, dependency gates, and known debt; it adds no merge-eligible requirement. |
| R3-0065 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | REQUIREMENTS_DECISIONS_UNKNOWNS_CONFLICTS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# REQUIREMENTS_DECISIONS_UNKNOWNS_CONFLICTS.md — consolidated registers'} | reject | Superseded class-C helper reconstruction/traceability; canonical first-party evidence, the 003A correction, and the current source register supersede it. |
| R3-0066 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | SECURITY_DEPLOYMENT_AND_GOVERNANCE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# SECURITY_DEPLOYMENT_AND_GOVERNANCE.md'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already contain the consolidated method and current implementation state. |
| R3-0067 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | SOURCE_TO_REQUIREMENT_TRACEABILITY.csv | C | {'kind': 'csv_header', 'locator': 'row 1', 'value': ['req_id', 'requirement', 'evidence_class', 'source', 'source_locator', 'binding', 'notes']} | reject | Superseded class-C helper reconstruction/traceability; canonical first-party evidence, the 003A correction, and the current source register supersede it. |
| R3-0068 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | STAKEHOLDER_WORKFLOW_MAPS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# STAKEHOLDER_WORKFLOW_MAPS.md'} | reject | Superseded class-C helper reconstruction/traceability; canonical first-party evidence, the 003A correction, and the current source register supersede it. |
| R3-0069 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | SYSTEM_CONTEXT_AND_COMPONENT_ARCHITECTURE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# SYSTEM_CONTEXT_AND_COMPONENT_ARCHITECTURE.md'} | reject | Superseded helper architecture/operations proposal; canonical Architecture and Blueprint already contain the consolidated method and current implementation state. |
| R3-0070 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | USE_CASE_LONGLIST_AND_SCORECARD.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# USE_CASE_LONGLIST_AND_SCORECARD.md — 28 candidate user jobs (deduplicated by real job)'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0071 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | WP01_STAKEHOLDER_WORKFLOWS_AND_USER_JOBS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP01 — Stakeholder workflows and user jobs'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0072 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | WP02_RUN_DOMAIN_RUNNING_SHOW_INTELLIGENCE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP02 — RUN: running-show intelligence'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0073 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | WP03_CREATE_DOMAIN_DEVELOPMENT_AND_CREATIVE_EXPLORATION.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP03 — CREATE: development and creative exploration'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0074 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | WP04_INVEST_DOMAIN_ACQUISITION_AND_MOVIE_EVALUATION.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP04 — INVEST: acquisition, film evaluation, investment support — DEFERRED'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0075 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | WP05_CREATIVE_EXECUTION_AND_PRODUCTION_WORKFLOW.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP05 — Creative execution and production workflow'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0076 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | WP06_AUDIENCE_RESEARCH_MEASUREMENT_QUALITY_SIMULATION_LIMITS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP06 — Audience research, measurement quality and simulation limits'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0077 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | WP07_DATA_ARCHITECTURE_KNOWLEDGE_REPRESENTATION_RETRIEVAL_PROVENANCE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP07 — Data architecture, knowledge representation, retrieval and provenance'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0078 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | WP08_DETERMINISTIC_LLM_RELIABILITY_AND_EVALUATION.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP08 — Deterministic/LLM workflow reliability and evaluation'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0079 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | WP09_PRIVACY_SECURITY_DEPLOYMENT_GOVERNANCE_RIGHTS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP09 — Privacy, security, deployment, governance and rights'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0080 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | WP10_PRODUCT_STRATEGY_ECONOMICS_BUY_BUILD_PARTNER_REDTEAM.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP10 — Product strategy, economics, build/buy/partner and red-team challenge'} | reject | Hypothesis-tagged or helper-scored external research overlaps canonical W01–W10/architecture work and adds no approved requirement or acceptance threshold. |
| R3-0081 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | profile_tvr.py | C | {'kind': 'line', 'locator': 'line 1', 'value': '#!/usr/bin/env python3'} | reject | Stale helper audit over derived CSVs; its 65-segment count and NCCS range conflict with the execution pack's 66-value-column accounting, and the native A3 workbook audit is stronger. |
| R3-0082 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | eval_fixtures/aug4_window_anomaly.json | C | {'kind': 'json_value', 'locator': '$.fixture', 'value': '2025-08-04 extended window'} | reject | Small helper fixture, not canonical frozen ground truth; the canonical synthetic fixture/evaluation contains stronger case contracts. |
| R3-0083 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | eval_fixtures/deck_linkage_schema.csv | C | {'kind': 'csv_header', 'locator': 'row 1', 'value': ['episode_id', 'scene_label', 'deck_slide', 'deck_timestamp_claimed', 'workbook_bands', 'link_type[exact\|inferred]', 'precision_confidence', 'reviewer', 'status']} | reject | Small helper fixture, not canonical frozen ground truth; the canonical synthetic fixture/evaluation contains stronger case contracts. |
| R3-0084 | archive_member | kimi/P05_GUT_DELIVERABLES.zip | eval_fixtures/frozen_questions.csv | C | {'kind': 'csv_header', 'locator': 'row 1', 'value': ['q_id', 'question', 'expected_class', 'ground_truth_source', 'notes']} | reject | A 60-row blank skeleton, not a completed frozen evaluation set; the canonical v2 evaluation contains 17 authored cases and stronger evidence. |
| R3-0085 | zip_container | kimi/P05_GUT_DELIVERABLES.zip | (container) | C | {'kind': 'zip_central_directory', 'locator': 'kimi/P05_GUT_DELIVERABLES.zip', 'value': '38 entries (37 files, 1 directory entries)'} | reject | Superseded external-agent deliverables container; every member is inspected in child records and the canonical v2/native A3 evidence is stronger. |
| R3-0086 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | eval_fixtures/ | C | {'kind': 'zip_central_directory', 'locator': 'eval_fixtures/', 'value': 'directory entry; 0 bytes'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0087 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | CAPABILITY_RESPONSIBILITY_MATRIX.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# CAPABILITY_RESPONSIBILITY_MATRIX.md — deterministic / probabilistic / human, per E-07'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0088 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | CLAUDE_PROPOSAL_AUDIT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# CLAUDE_PROPOSAL_AUDIT.md — claim-by-claim (overall solution.docx, SRC 14)'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0089 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | COST_RELIABILITY_AND_OPERATIONS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# COST_RELIABILITY_AND_OPERATIONS.md'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0090 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | DATA_AND_KNOWLEDGE_MODEL.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# DATA_AND_KNOWLEDGE_MODEL.md — logical schema (pilot)'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0091 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | DATA_AUDIT_REPORT.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# DATA_AUDIT_REPORT.md — Phase 3'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0092 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | DATA_RIGHTS_READINESS_INVENTORY.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# DATA_RIGHTS_READINESS_INVENTORY.md'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0093 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | DISSENT_REGISTER.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# DISSENT_REGISTER.md'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0094 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | EXP1_result.json | C | {'kind': 'json_key', 'locator': '$.TG', 'value': 'dict[13]'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0095 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | EXPERIMENT_PLAN_AND_RESULTS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# EXPERIMENT_PLAN_AND_RESULTS.md — Phase 4'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0096 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | FINAL_RECOMMENDATION_AND_DECISION_LOG.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# FINAL_RECOMMENDATION_AND_DECISION_LOG.md'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0097 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | LOCAL_IDE_ADE_HACK7_HANDOFF.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# LOCAL_IDE_ADE_HACK7_HANDOFF.md — implementation task packets'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0098 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | P05_CHARTER.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# P05_CHARTER.md — Project Gut / Creative AI Content Brain'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0099 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | PRODUCT_VARIANTS_COMPARISON.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# PRODUCT_VARIANTS_COMPARISON.md — Variants A-D with full specifications'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0100 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | PROPOSAL_READY_TECHNICAL_BRIEF.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# PROPOSAL_READY_TECHNICAL_BRIEF.md — for Vinay → client'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0101 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | README_INDEX.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# P05 / PROJECT GUT — MASTER INDEX & RESUME GUIDE'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0102 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | RECOMMENDED_FIRST_VERTICAL_SLICE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# RECOMMENDED_FIRST_VERTICAL_SLICE.md'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0103 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | RED_TEAM_AND_RISK_REVIEW.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# RED_TEAM_AND_RISK_REVIEW.md — Phase 5'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0104 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | REQUIREMENTS_DECISIONS_UNKNOWNS_CONFLICTS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# REQUIREMENTS_DECISIONS_UNKNOWNS_CONFLICTS.md — consolidated registers'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0105 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | SECURITY_DEPLOYMENT_AND_GOVERNANCE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# SECURITY_DEPLOYMENT_AND_GOVERNANCE.md'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0106 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | SOURCE_TO_REQUIREMENT_TRACEABILITY.csv | C | {'kind': 'csv_header', 'locator': 'row 1', 'value': ['req_id', 'requirement', 'evidence_class', 'source', 'source_locator', 'binding', 'notes']} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0107 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | STAKEHOLDER_WORKFLOW_MAPS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# STAKEHOLDER_WORKFLOW_MAPS.md'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0108 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | SYSTEM_CONTEXT_AND_COMPONENT_ARCHITECTURE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# SYSTEM_CONTEXT_AND_COMPONENT_ARCHITECTURE.md'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0109 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | USE_CASE_LONGLIST_AND_SCORECARD.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# USE_CASE_LONGLIST_AND_SCORECARD.md — 28 candidate user jobs (deduplicated by real job)'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0110 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | WP01_STAKEHOLDER_WORKFLOWS_AND_USER_JOBS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP01 — Stakeholder workflows and user jobs'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0111 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | WP02_RUN_DOMAIN_RUNNING_SHOW_INTELLIGENCE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP02 — RUN: running-show intelligence'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0112 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | WP03_CREATE_DOMAIN_DEVELOPMENT_AND_CREATIVE_EXPLORATION.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP03 — CREATE: development and creative exploration'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0113 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | WP04_INVEST_DOMAIN_ACQUISITION_AND_MOVIE_EVALUATION.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP04 — INVEST: acquisition, film evaluation, investment support — DEFERRED'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0114 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | WP05_CREATIVE_EXECUTION_AND_PRODUCTION_WORKFLOW.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP05 — Creative execution and production workflow'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0115 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | WP06_AUDIENCE_RESEARCH_MEASUREMENT_QUALITY_SIMULATION_LIMITS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP06 — Audience research, measurement quality and simulation limits'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0116 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | WP07_DATA_ARCHITECTURE_KNOWLEDGE_REPRESENTATION_RETRIEVAL_PROVENANCE.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP07 — Data architecture, knowledge representation, retrieval and provenance'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0117 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | WP08_DETERMINISTIC_LLM_RELIABILITY_AND_EVALUATION.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP08 — Deterministic/LLM workflow reliability and evaluation'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0118 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | WP09_PRIVACY_SECURITY_DEPLOYMENT_GOVERNANCE_RIGHTS.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP09 — Privacy, security, deployment, governance and rights'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0119 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | WP10_PRODUCT_STRATEGY_ECONOMICS_BUY_BUILD_PARTNER_REDTEAM.md | C | {'kind': 'line', 'locator': 'line 1', 'value': '# WP10 — Product strategy, economics, build/buy/partner and red-team challenge'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0120 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | profile_tvr.py | C | {'kind': 'line', 'locator': 'line 1', 'value': '#!/usr/bin/env python3'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0121 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | eval_fixtures/aug4_window_anomaly.json | C | {'kind': 'json_value', 'locator': '$.fixture', 'value': '2025-08-04 extended window'} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0122 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | eval_fixtures/deck_linkage_schema.csv | C | {'kind': 'csv_header', 'locator': 'row 1', 'value': ['episode_id', 'scene_label', 'deck_slide', 'deck_timestamp_claimed', 'workbook_bands', 'link_type[exact\|inferred]', 'precision_confidence', 'reviewer', 'status']} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0123 | archive_member | kimi/P05_GUT_DELIVERABLES (1).zip | eval_fixtures/frozen_questions.csv | C | {'kind': 'csv_header', 'locator': 'row 1', 'value': ['q_id', 'question', 'expected_class', 'ground_truth_source', 'notes']} | duplicate | Exact byte-for-byte duplicate of the corresponding member in kimi/P05_GUT_DELIVERABLES.zip; integration would repeat the same content. |
| R3-0124 | zip_container | kimi/P05_GUT_DELIVERABLES (1).zip | (container) | C | {'kind': 'zip_central_directory', 'locator': 'kimi/P05_GUT_DELIVERABLES (1).zip', 'value': '38 entries (37 files, 1 directory entries)'} | duplicate | Byte-identical duplicate of kimi/P05_GUT_DELIVERABLES.zip; all 38 corresponding entries are also byte-identical. |
| R3-0125 | standalone_file | kimi/P05_GUT_SESSION1_EVIDENCE_AND_CHARTER.md | — | C | {'kind': 'line', 'locator': 'line 1', 'value': '# P05 / PROJECT GUT — SESSION 1 (ADDENDUM): EVIDENCE RECONSTRUCTION & CLIENT-INTENT LOCK'} | reject | Secondhand class-C reconstruction from an addendum; canonical source evidence, the 003A correction, and the current register supersede it. |
| R3-0126 | standalone_file | kimi/P05_PHASE0_SOURCE_RECONSTRUCTION.md | — | C | {'kind': 'line', 'locator': 'line 1', 'value': '# P05 — PHASE 0 SOURCE RECONSTRUCTION PACK'} | reject | Rough ASR reconstruction; the correction that 9 Dec is not P05 is already canonical, while the remaining narrative is superseded and non-authoritative. |
| R3-0127 | standalone_file | kimi/P05_SESSION1_BROAD_SCAN_PACK.md | — | C | {'kind': 'line', 'locator': 'line 1', 'value': '# P05 — SESSION 1: BROAD INDEPENDENT RESEARCH SCAN'} | reject | Hypothesis-tagged broad scan overlapping canonical W01–W10 research; it contains no approved requirement or new canonical alternative. |
| R3-0128 | standalone_file | kimi/dta1.md | — | C | {'kind': 'line', 'locator': 'line 1', 'value': "Phase 0 executed on both recordings. Full pack saved to file; here's what matters:"} | reject | Partial run narrative with stale completion language and a 65-segment TVR count; superseded by canonical v2 and the native A3 audit. |
| R3-0129 | standalone_file | kimi/dta2.md | — | C | {'kind': 'line', 'locator': 'line 1', 'value': 'The tool budget ran out with files 00–04 written to disk. Here is the complete remaining deliverable — everything I can produce from the final bundle, delivered in full:'} | reject | Partial/final run narrative with a 66-column count, 7-day/pilot framing, and 'complete' state; superseded and unsupported as a client commitment. |
| R3-0130 | standalone_file | qwen/chat-export-1796990395176.json | — | C | {'kind': 'json_value', 'locator': '$[0].chat.messages', 'value': '16 messages'} | reject | Class-C helper export. Its answer phases contain stale/unsupported claims (client-identity inference, a wrong 9-Dec/P05 seed inference, 7-day/POC language, unsupported command paths and completion claims). Attachment bodies are absent; only metadata is present. Canonical v2 and native A3 evidence supersede it. |

## 10. Where the Detail Lives

- `07_proposal/P05_FINAL_IMPLEMENTATION_INTEGRATION_BLUEPRINT.md` — Execution blueprint with phases, dependencies, gates
- `01_charter/P05_CAPABILITY_CONTRACT.md` — Capability contract with non-goals and human decision rights
- `02_evidence/P05_SOURCE_LEDGER.json` — Source ledger; every claim resolves to registered source, version, effective date
- `05_prototype/v2/integration/README.md` — Integrated slice and run commands
- `06_eval/v2/frozen_eval_v2.json` — 17 frozen cases with ground truth
- `06_eval/v2/REPLAY_CONTRACT.md` — Replay contract and adapter mapping
- `08_hybrid/ONLINE_OFFLINE_HANDOFF.md` — Online/offline handoff and merge manifest
- `03_research/W10_final_synthesis.md` — 32 deduplicated user jobs, evidence levels, contradictions, gaps
- `02_evidence/P05_SOURCE_CONSOLIDATION_REGISTER.json` — Internal traceability register

---

*End of Final Architecture & Methodology*
