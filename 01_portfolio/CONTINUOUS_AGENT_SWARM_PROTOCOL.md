# Continuous four-role agent swarm protocol

**Status:** ACTIVE — 2026-12-08  
**Applies to:** RAG-RL, Medical Dataset, Vault Vision, mediaCell and P05 Media's Second Brain  
**Purpose:** keep every project advancing with clear ownership, independent verification, recoverable memory and no replay-only loops.

## 1. Non-negotiable structure

Each project has one lead and four bounded roles. The lead integrates; it does not let workers edit the same authoritative file or promote their own claims.

| Role | Owns | Must not |
|---|---|---|
| **A — Evidence, files & access** | exact paths, source inventory, access checks, duplicate/junk classification, manifests, source recovery from Downloads/chat/calls, quarantine candidates | delete evidence, invent paths, create new variants, let packaging replace research |
| **B — Vinay intent & owner output** | last 3–4 relevant calls, WhatsApp, relationship and expectations, owner voice, next useful deliverable and commercial meaning | generic AI progress reports, third-person “what Vinay said” boilerplate, unsupported intent or commercial claims |
| **C — Independent reality check** | independent provider/context where possible, baseline reproduction, evidence/citation/metric checks, drift detection, privacy and acceptance verdict | build the candidate, approve its own output, hide regressions, change thresholds just to pass |
| **D — Method/product execution** | baseline and candidate method, actual learning/mechanism, implementation, resource use, checkpoints, product/pilot workflow | relabel reranking as RL, manufacture improvement, create a delivery package instead of a method result |

mediaCell uses the same split: A source inventory/dedup, B target intent/outreach fit, C independent contact verification, D company/use-case research and pilot mapping.

## 2. Every phase starts with memory recovery

Before work, each role loads only its required subset:

1. `AGENTS.md` START HERE and `01_portfolio/CURRENT_LIVE_STATE.md`.
2. Current packet/checkpoint and last verified return.
3. Last 3–4 relevant call events and the appropriate WhatsApp sources.
4. Exact project source paths and current baseline hashes.

No repeated full-archive rereads. If a session stops, a replacement reads these same files plus the last checkpoint and resumes from the last verified stage. A missing decision is marked unresolved; the agent does not ask Srujan to restate what is already evidenced.

## 3. Phase lifecycle

`QUEUED → MEMORY_RECOVERY → BASELINE_VERIFIED → PREREGISTERED → EXECUTING → INDEPENDENT_REVIEW → INTEGRATED → NEXT_LEVEL`

- A: baseline inventory and evidence classes are fixed before any move or experiment.
- D: baseline and candidate mechanism are preregistered before candidate outputs are viewed.
- C: independent review happens before the lead may say complete.
- B: final output is checked for Vinay's actual question, owner voice and commercial usefulness.
- The lead writes one integrated return and a byte-identical CP copy where applicable.

## 4. Mandatory 75–85% continuation gate

When a phase is about to stop, the lead must answer:

1. What is actually verified complete, with hashes and independent verdict?
2. What new evidence or defect appeared?
3. What is the next highest-value unresolved problem—not a repeat of the last task?
4. Is the next step a new method level, a product/pilot step, or a precise blocker requiring external action?
5. Which source files and current state changed, and what is the next checkpoint?

Then append the current live state and start the next level. Do not stop because a report is written, a provider failed, or a baseline was replayed.

### Allowed next levels

- new and genuinely different method mechanism;
- broader independent test set or harder failure class;
- live executable product demonstration or bounded client pilot;
- removal of a proven blocker or an external resource request with exact evidence.

### Forbidden next levels

- another ZIP/variant of the same result;
- the same baseline presented as new work;
- cosmetic metric tuning or leakage to force a pass;
- spawning agents for a count without a genuine problem;
- external release, training, patient-data use or commercial commitments beyond authority.

## 5. Failover and anti-deviation

- Preserve evidence before switching providers. Replace only the failed role, never restart the whole packet.
- Use separate live endpoints where practical and an independent reviewer from a different context/provider.
- A reviewer rejection returns the work to the exact defect, not to a new package or a generic restart.
- **Attempt-unique files and stable-C gate:** each replacement/native attempt writes a role-and-attempt-unique artifact. The lead/L1 selects one canonical output, stops every writer for that role, and only then starts independent C. Verified hashes are immutable; late output is preserved under `.buildN` and is not canonical without fresh review. Do not let two replacements share a mutable filename or let C review moving bytes.
- No real patient content, no real medical audio/ASR, no GPU/MPS/training, no unsupported accuracy/checkpoint/coverage/commercial claim, no external messages, no `git push`, no `rm`.
- A null result is `BLOCKED/NO ADOPTION`, never an improvement claim.

## 6. Current active phases

- **RAG-RL:** RR-028 genuine retrieval-policy learning experiment; RR-027 commercial demo is sealed. Next gate is independent company-disjoint evidence.
- **Medical:** MD-027 complete with candidate NOT ADOPTED and baseline restored. MD-028 addresses the remaining untouched-test mechanisms with four roles and no patient data.
- **Vault Vision:** VV-033 local CPU method variants and independent scoring; GPU training remains held.
- **mediaCell:** major-lab unsupported routes are held; global/media channels continue with ElevenLabs and Wispr Flow identity verification and independent source checks.

Every phase must end with a measured method result, a usable product/commercial step, or a precise evidence-backed blocker. Anything else is activity, not progress.

## 7. Owner reinforcement — 9 December 2026

Source: `02_memory/events/2026-12-09_owner_dual_track_method_commercial_directive_001.json`.

- **Verification is not the phase goal.** Each phase must attempt a genuinely new method/variant and identify a concrete commercial/product next step in parallel. Do not spend a cycle only rechecking the same models or rotating among completed validations.
- **A blocked adoption gate does not forbid exploratory method work.** Where no valid untouched evaluation exists, a bounded internal variant may run only under an explicit `EXPLORATORY / NON-ADOPTING / NOT COMPANY-DISJOINT` label. The independent reviewer must separate its internal mechanism evidence from the unmet external validation gate. No acquisition or production claim is implied.
- **South's hold is compute-specific.** GPU training stays held, but local CPU method variants and commercial workflow design continue against the strongest available engine. A weak-baseline repair is not a best-engine improvement.
- **Each role owns forward recovery.** A stopped session resumes from its own relevant calls, chats, logs and checkpoint; completed items are crossed out from current work, unresolved items stay visible, and the next level begins at 75–85% rather than after repeated owner prompting.
- **Two next steps are mandatory in every integrated return:** the next method level and the next commercial/product action. A null method result can still produce a precise commercial boundary or an executable discovery step, but never an invented readiness claim.

## 8. Raw/refined restart, source triggers and role coverage — 11 December 2026

Source: `2026-12-11_owner_p05_live_raw_restart_directive_001` plus Srujan's later same-day continuation instructions.

- **Every project owns both `raw.md` and `raw_refined.md`.** Raw preserves the complete included session stream: owner-typed text in Part I, automated/agent/harness messages in a separate Part II, and summary/compaction metadata in Part III. Automated messages are evidence, never silently discarded and never promoted to owner intent. Missing, truncated, excluded and duplicate material is counted and disclosed.
- **Refined is an operational index, not merely a summary.** For every concern it must answer: what the owner asked; where the source is; how to retrieve/replay it; what to check next; current verified state; remaining gap; and the next unblocked action. Include source paths, hashes, relevant call/chat/meeting IDs and exact verifier/restart commands.
- **Stopping is a restart trigger.** Before any stop/idle transition, the lead recognizes the transition, incrementally refreshes raw memory, reloads `raw.md`, `raw_refined.md`, current state/standing orders and the active packet, then restarts the highest-value unblocked method or product task. Provider failure follows checkpoint → probed failover → resume. A real owner/privacy/admin gate is reported, not hidden by invented work.
- **Raw memory never replaces fresh-source triggers.** Every cycle also checks new Downloads/source arrivals, WhatsApp/chats, call recordings/transcripts, Fathom/meeting records and relationship/working-style memory. These sources can override a stale projection; raw/refined is the index back to them, not a substitute for reading new evidence. Relationship growth, meeting cadence, Vinay's mental model and owner communication rules remain execution inputs.
- **Role coverage is structural, not a numeric progress claim.** Each of the five projects uses its lead plus bounded A/B/C/D roles where genuine work exists. The control plane maintains the canonical 10–15 specialist role map with bounded actual deployment and independent review. Do not spawn agents merely to reach 30, and never cite agent count as output or completion.
- **mediaCell may proceed through online/public-source work** under its packet and owner gates. Public procurement/data-licensing evidence, rights-pack preparation and pilot planning are allowed; external outreach, forms, commitments and any medical/patient asset remain blocked.
- **Stable-C and one integration authority remain mandatory.** Stop all writers for the artifact being reviewed, freeze bytes, run independent C, and only then integrate. A PASS over the wrong corpus or a self-written boolean checker is not verification.
