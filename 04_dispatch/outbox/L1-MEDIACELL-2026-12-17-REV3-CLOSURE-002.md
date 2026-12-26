# Dispatch Packet — L1-MEDIACELL-2026-12-17-REV3-CLOSURE-002

- **Task:** `MC-REV3-CLOSURE-02`
- **Owner priority:** Daily Control-Plane Execution Protocol Rev 3, `00_governance/DAILY_CONTROL_PLANE_EXECUTION_PROTOCOL_2026-12-17_REV3.md` (`265b66f7…`) — MediaCell closure second after Medical, with no external send.
- **To:** replacement accountable MediaCell L1
- **Hierarchy:** L2 → L1 → existing L0 `7a17527a-f0dd-4d45-8a5c-40db4d77e18f` → four bounded workers
- **Confidence:** high on remaining packaging work; rights/external-release boundaries unchanged

## Current verified baseline

- Canonical structured outputs already exist: 196 canonical contacts, 165 active routes and 31 HOLD; final workbook/CSVs and compact closure bundle exist.
- Sealed `SEND_TO_VINAY/` remains 18 files / 4,949,443 bytes; original CRC 9/9, restore 8/8 and MRR QA 8/8 evidence exists.
- The sealed deterministic battery still reproduces **78 PASS + 1 FAIL / 79**, solely `supporting_hash_refs_match_disk` from the post-seal `STATUS.md` S26 reference drift.
- Staged S26 remediation references current `STATUS.md` SHA `ec62017a…`; staged-only 79/79 claims do not supersede the sealed result.
- No final repaired/re-pinned 2026-12-17 package has been independently verified. No `ONLINE_VARIANTS_MANIFEST.json` or final `MEDIACELL_DELIVERABLE_2026-12-17.zip` is currently verified.

## Owner authorization and boundary

Rev 3 explicitly orders MediaCell closure. Execute the already-defined canonical sequence:

`update the one S26 reference → re-pin → re-authorize → re-ZIP → CRC/restore → fresh independent verdict`

This authorizes canonical packaging mutation only. **No external send/outreach, no waiver of the 10 missing asset-rights dimensions, no rights/revenue claim, no P05/Second Brain mixing, no `rm`, no `git push`.** Preserve the sealed originals and prior package as immutable rollback evidence before any write.

## Required four-role execution

1. **W1 source/custody:** identify and inventory/hash the two actual canonical MediaCell data folders and prior sealed package; verify source-row lineage (196=165 active+31 HOLD), duplicates and exact rollback set.
2. **W2 packaging repair:** apply only the S26 reference remediation to a controlled candidate; re-pin/re-authorize/re-ZIP; produce `outreach.md` and `verification.md` only if required by the existing canonical package contract.
3. **W3 independent verifier:** after W1/W2 writers stop, run the full 79-check battery, CRC, restore, manifest/hash equality and source-row reconciliation on frozen candidate bytes; no self-verification.
4. **W4 rights/final handoff:** finish the P1 rights-readiness table and distinguish package integrity from external rights readiness. Produce the final structured CSV/XLSX handoff inventory and precise remaining external-delivery gate.

## Acceptance criteria

- final candidate reproduces **79/79 PASS**, CRC **9/9**, restore **8/8**, MRR QA **8/8** and fresh independent verdict;
- final structured CSV/XLSX outputs open and reconcile to canonical row counts;
- final ZIP/member manifest and all source/output hashes are recorded;
- sealed originals and rollback evidence are byte-preserved;
- P1 rights result is explicit and does not block mechanical closure falsely, but remains an external-send gate;
- one L1 integrated return names the final path, ZIP hash, independent verdict and any genuine remaining blocker.

## Required return

`/Users/srujansai/Desktop/VS R&D CP/05_returns/mediacell/L1_MEDIACELL_REV3_CLOSURE_RETURN_2026-12-17.md`

Use `COMPLETED_VERIFIED` only for the actual mechanical/structured-package scope independently proven. External delivery remains `BLOCKED_OWNER_ASSET/OWNER_SEND`, never implied by packaging PASS.
