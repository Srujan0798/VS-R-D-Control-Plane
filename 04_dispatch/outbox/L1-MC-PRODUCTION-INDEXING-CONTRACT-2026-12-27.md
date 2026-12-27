# L1-MC Complete Version Contract — P04 Production Evidence Index

**Date:** 2026-12-27  
**Lane:** MediaCell (P04), strictly separate from P05  
**Requested outcome:** establish a reproducible, queryable index over the complete P04 owner and session history, using authoritative portfolio and cell-registry facets.  
**Execution status:** contract issued; implementation is not started. L2 must establish/resume the P04 L0 under the owner’s reactivation request. L1-MC does not execute project code or spawn workers.

## 1. Product outcome

Create a production evidence index that lets a reviewer retrieve every eligible P04 source entry by authoritative project state and source-memory facets, while retaining traceability to immutable originals. The index must make the accepted owner gates visible on every relevant result and must not promote demonstration data, agent claims, or historical estimates into production evidence.

“Production” here means a deterministic, complete, reproducible local index artifact. It does not mean a deployed service, external handoff, rights clearance, or permission to send anything.

## 2. Source of truth and scope

1. **P04 memory corpus:** `/Users/srujansai/Desktop/mediaCell/raw.md`, `raw_refined.md`, `02_memory/intention_review/RAW_INPUTS_EVIDENCE_2026-12-11.json`, and the immutable snapshots referenced by that evidence manifest. The current manifest reports **1,088 entries** and watermark `2026-12-23T14:12:03.621000+00:00`; current completeness is not accepted until the live-source gap checks pass.
2. **Portfolio registry facets:** `/Users/srujansai/Desktop/VS R&D CP/01_portfolio/project_registry.yaml`, the `mediacell` entry. This is authoritative for `P04`, lane status, workspace, P05 separation, and owner gates.
3. **Cell execution facets:** `/Users/srujansai/Desktop/mediaCell/work/mc007/CELL_REGISTRY.json`, including `cell`, `gates`, `sequence`, agents, iteration log, and recovery history. Treat it as execution/lineage evidence, not as a replacement for the portfolio registry.
4. **Portfolio ledger:** `/Users/srujansai/Desktop/VS R&D CP/00_governance/MASTER_LEDGER.json` is a container of **84 source-document records**, not a 1,000-row message table. Reconcile only P04-relevant records and explicitly identified P04 excerpts. Keep each source locator and hash. Do not ingest other-lane bodies, especially the medical/PII-erasure concern or clinical material. Cross-project transcript context may be represented only by a safe locator and P04 excerpt boundary.

## 3. Required facets

Every indexed source entry must carry the stable source identity/provenance fields available in the evidence manifest: `id`, `source_path`, `source_row_sha256`, `text_sha256`, `origin`, `actor`, `rule_id`, `theme`, `session`, `time`, and `turn`. Add registry facets: `portfolio_id=P04`, `project_id=mediacell`, `lane_status`, `source_scope`, `owner_gate_tags`, `P05_boundary`, and `evidence_class`.

Evidence classes must distinguish at least owner-typed input, agent/harness input, summary metadata, registry fact, verified artifact fact, inference, and unresolved item. Never infer owner agreement from silence or agent text. Preserve existing source classification and uncertainty labels.

Owner gates that remain visible and binding:

- external send is `DO_NOT_SEND` and owner-only;
- rights dimensions `10/10` remain missing/owner-gated;
- S7 gaps V1–V8 and Vinay’s promised company list remain owner-gated;
- P05 Media Second Brain is a separate product and is excluded from P04 content indexing.

## 4. Demonstration and baseline handling

Do not use demo-sized datasets, demo outputs, prior demo scores, or synthetic examples as production evidence or as an acceptance baseline. Mark them `demo/reference` and exclude them from production metrics and retrieval claims. Preserve their source bytes and existing historical baseline records; do not delete, overwrite, or silently reclassify accepted canonical files. A proposed baseline change requires a separately documented owner decision and an auditable before/after record.

## 5. Acceptance checks

L0 returns a complete artifact set and exact commands/results for:

1. deterministic build: two clean builds produce byte-identical index and manifest;
2. completeness: every eligible entry through the declared source watermark maps to exactly one index record, with explicit gap records for unavailable/pruned rows;
3. provenance: every index record resolves to a source path and source-row hash; source text hashes verify against the immutable snapshots;
4. facet integrity: counts by `origin`, `actor`, `rule_id`, `theme`, `session`, and evidence class reconcile to the source manifest; P04 registry/gate facets match current registry values;
5. boundary tests: zero P05 bodies, zero medical/clinical bodies, zero demo records in production evidence, zero owner-gate loss, and no external action;
6. query checks: representative queries by project/status, owner gate, time, source origin, evidence class, and unresolved condition return explainable results with provenance;
7. independent validation: a verifier separate from the index builder checks count, hashes, facet totals, exclusions, and deterministic output; return exact exit codes and limitations.

Do not claim production accuracy or commercial readiness from index completeness alone. Keep any downstream retrieval/evaluation metrics `NOT MEASURED` until independently grounded test queries and labels exist.

## 6. Current blocker and required first action

The MediaCell local memory guard currently fails closed. On 2026-12-27:

- `python3 work/build_raw_mediacell.py all` aborted before rendering: the frozen baseline expects `variant_C_expansion/E4_expansion_verification.md` (missing) and `MANIFEST.sha256` SHA-256 `1ce280fb38c32a90b2386347658244ce9fc000f0756a1608ccc158e68165089a`, while live disk has `df9271ed94fdd90ace4594a4cf470ef4e89abf9d02a81a9cf155757b9e618e29`;
- `python3 work/verify_raw_mediacell.py` returned **exit 1**, **64/72 passed**. Failures cover the manifest and missing file, five owner/agent boundary embeds, three owner entries with P05 content, five agent P05 tokens outside its allow-list, five selected live sessions lacking snapshots, and the builder render check.

First reconcile these failures without deleting, overwriting, or relaxing evidence rules. Produce a discrepancy ledger and a proposed remediation map; preserve all current bytes. If correcting frozen-baseline checks or expanding the builder’s source selection is required, document old/new hash and scope and obtain the appropriate owner/L2 review before changing those checks. Do not start production index generation from an unverified source corpus.

## 7. Reporting and gates

L0 reports back to L1 with artifact paths, before/after hashes, exact commands, exit codes, source coverage, count reconciliation, excluded scope, and known gaps. L1 then independently reproduces the acceptance checks.

No external outreach, rights claim, data sale, send, production deployment, `git push`, deletion, or P05 merge is authorized by this contract. Owner gates stay intact.
