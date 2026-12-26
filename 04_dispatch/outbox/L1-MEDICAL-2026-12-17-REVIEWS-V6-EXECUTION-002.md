# Dispatch Packet — L1-MEDICAL-2026-12-17-REVIEWS-V6-EXECUTION-002

- **Task ID:** `MED-RX-V6-REVIEWS-02`
- **From:** `VS-L2-ORCHESTRATOR`
- **To:** `L1-MEDICAL-BOSS` (`282772da-8e20-4dfb-9a1a-3551f28aea1b`)
- **Hierarchy:** `L2 → L1 → L0 → W1/W2/W3/W4`; L1 owns recovery and integrated return
- **Priority:** `URGENT / OWNER CURRENT FOCUS`
- **Confidence:** `high` on source coverage and assignment; no clinical-accuracy claim
- **Execution type:** implementation + deterministic synthetic tests + independent verification, **not another review, closure audit, alignment note or plan-only return**

## 1. Owner instruction being executed

Srujan explicitly instructed that the Gemini/GPT, Claude and Kimi review material in Downloads must all be inspected, reconciled, used to update the work, and converted into improvements/evolution through the agents. The prior Medical packets did not adequately translate those reviews into implementation work.

## 2. Canonical assignment — read this exact file first

`/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/MED_RX_V6_REVIEW_SYNTHESIS_AND_EXECUTION_PROTOCOL_2026-12-17.md`

That file is the sole active V6 execution contract for this task. It contains:

- all four migrated review sources and hashes;
- F01–F15 combined finding coverage;
- TRACE + SCRIBE-GATE architecture;
- exact new files, synthetic tests, acceptance commands, role boundaries and return schema;
- the clear separation between immediately executable synthetic/non-clinical work and real-RX owner gates.

## 3. Source evidence and Downloads migration

All four owner-supplied files were moved without deletion into:

`/Users/srujansai/Desktop/Med Dataset/_inbox_from_L1/reviews_2026-12-17/`

Before/after hashes matched. Migration manifest:

`/Users/srujansai/Desktop/VS R&D CP/02_memory/sources/DOWNLOADS_MEDICAL_REVIEW_MIGRATION_2026-12-17.json`

Sources included:

1. `MED-RX-05_REVIEW_RESPONSE_v2.md` — `06a16402…`
2. `REVIEW_REPORT_v5.1.md` — `944c9922…`
3. `REVIEW_GUIDE_v2.md` — `e596cd80…`
4. `gemini_gpt_review.md` — `30d4cb16…`

**Privacy rule:** do not open raw reviews S1–S4, real prescriptions or clinical extractions in a hosted agent context. Execute from the sanitized V6 synthesis, source code, synthetic fixtures, hashes and aggregate results only.

## 4. Precise L1 action now

1. Acknowledge by back-briefing the actual work: TRACE implementation, SCRIBE/schema implementation, independent verifier, evidence/product integration. A bare “acknowledged” is insufficient.
2. Direct the Medical L0 to create the four bounded roles defined in the V6 protocol. Do not ask L0 to merely review `NEXT_ROUND_TEMPLATE_STRIP_PLAN.json` again.
3. Implement all Section 5 deliverables on synthetic fixtures now. Existing OpenCV may be used if already installed; no dependency install/removal. A missing optional dependency triggers the documented fallback, not a full stop.
4. Keep existing canonical/frozen/quarantined artifacts immutable. Do not integrate V6 into the real five-image pipeline in this round.
5. Stop all builders, freeze bytes, then run independent W3 verification on the exact hashes.
6. Reconcile every F01–F15 finding and produce the integrated owner-safe return. Do not omit Gemini/GPT-only findings such as derivative lineage, orphan/nested uncertainty IDs, field-level spatial provenance and recognition/interpretation separation.

## 5. Acceptance criteria

The bounded task is complete only when:

- the exact new TRACE/SCRIBE/schema/verifier/selftest files specified in the protocol exist;
- all mandatory synthetic tests T-A1–T-A6, T-B1–T-B8 and T-G1–T-G2 have explicit results;
- all three protocol acceptance commands exit `0` for a `SYNTHETIC_V6_PASS`, or failures are reported with exact exit codes/stderr and no false PASS;
- W3 independently verifies frozen artifacts and is not a builder;
- no real RX content, network call, hosted inference, dependency change or model download occurred;
- the F01–F15 matrix and actual changed-file/hash list are present;
- the return distinguishes synthetic mechanics from real-RX privacy/clinical/release status.

Maximum three focused repair rounds per failed test. Builders may not weaken/delete acceptance tests or thresholds.

## 6. Excluded scope / genuine gates

Do not process the five real prescriptions, run real local VLM inference, approve real ROIs/date policy, designate a human reviewer, adopt a clinic convention table, download models/lexicons, alter dependencies, resolve the hosted-route incident, rotate credentials, send externally or declare release/commercial readiness.

These gates do **not** block the synthetic implementation, schema, test harness, provenance validator, reviewer-queue schema or public-evidence-only product design in the V6 protocol.

## 7. Required return

`/Users/srujansai/Desktop/VS R&D CP/05_returns/medical/L1_MEDICAL_V6_SYNTHETIC_EXECUTION_RETURN_2026-12-17.md`

Return only after writing the actual file and computing its SHA-256. Use one bounded verdict:

- `SYNTHETIC_V6_PASS`
- `SYNTHETIC_V6_FAIL`
- `BLOCKED_WITH_PARTIAL_EVIDENCE`

Include exact commands, exit codes, artifact hashes, independent verdict, F01–F15 disposition, remaining gates, next method level and next product/commercial action. No clinical values or unsupported improvement/closure claim.
