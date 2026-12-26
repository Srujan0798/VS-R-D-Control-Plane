# MC-2026-12-13-005 — L1 review round 1: CHANGES REQUIRED

Review state: **NOT L1-ACCEPTED**. Repair is limited to the MC-005 P1 delta evidence/cache and the corresponding return/status disclosures. MC-002, MC-003, accepted outputs and raw-memory verification require no repair.

## Independently reproduced PASS items

- Local and CP MC-005 returns are byte-identical at `5d96aae57147a429a12642b5ff7206079b6bbcbffefd1fca00cf198b4d462fd3`.
- Accepted manifest: **6/6 OK**.
- Sealed MC-002 return remains `5120f12d40c06e3c3e4cea27817cd1f4aa598a73a36461e7ca30ee7a2414c34e`.
- MC-003 local/CP returns remain byte-identical at `51ecf27612fd9f3df67d3b3291dfe6df76f2d466063ce0dd9116b4fd4eac58c6`.
- `python3 work/verify_raw_mediacell.py` independently reproduces **61/61 PASS, exit 0**.
- The WhatsApp excerpt payload, after its six-line declared header, exactly matches byte-newline source lines 1247–1293 plus the trailing newline. Python `splitlines()` was not used for the final comparison because it treats additional Unicode characters as line boundaries.

## Defect D1 — non-canonical contact details stored in fetch cache

The MC-005 script masks stored evidence windows but writes each full stripped page to `work/mc005/fetch_cache_2026-12-13/` without equivalent redaction (script line 143). Independent email-set comparison against all four accepted canonical outputs found **six non-canonical email addresses** in `www.snorkel.ai_contact.txt` that are not in the accepted outputs. This violates the packet's no-new-contact-details boundary.

Required correction: redact every non-canonical address-shaped token in the stored MC-005 cache using the MC-003-compatible placeholder. Do not retain a second raw copy containing those addresses. Record before/after hashes and the correction; canonical already-accepted contact strings may remain.

## Defect D2 — Snorkel delta is a redaction artifact, not a page-content delta

Independent test: applying the MC-003 non-canonical-email placeholder to the current Snorkel page text produces **byte-exact equality with the MC-003 baseline text** and the baseline SHA. The reported Snorkel `CHANGED` / `ACCESSIBLE_WITH_MINOR_DYNAMIC_CONTENT_DELTA` is therefore false.

Required correction: apply baseline-equivalent redaction before comparison and regenerate the P1 JSON/summary. Snorkel must be `UNCHANGED` on the comparable text unless a genuine subsequent difference remains. Preserve the original unaccepted return/JSON/script as clearly named round-1 review artifacts; they contain no raw non-canonical addresses. Do not preserve the defective raw cache copy.

## Defect D3 — route-keyword classifier silently excluded long lines

`characterize_change()` restricts route-keyword inspection to lines shorter than 300 characters. Independent uncapped analysis found excluded long changed lines on all five pages marked changed. Character-level inspection shows:

- AudioShake changes are `Speaker Diarization` ordering plus a newsletter/footer removal; no material route/procurement/data-licence/rights change was found.
- Snorkel differences disappear completely after baseline-compatible redaction.

Required correction: implement and disclose a long-line-safe comparison (character/token diff fragments or equivalent), rather than asserting zero route-keyword changes after discarding long lines. Regenerate the evidence so an independent reviewer can reproduce the classification.

## Required repair packaging

1. Keep all work within `work/mc005/` and attempt-unique review/correction paths. No additional agents.
2. Preserve the original unaccepted local and CP return files as round-1 review artifacts; write the corrected local and CP returns byte-identically at the original MC-005 return paths.
3. Redact the defective cache in place without preserving raw non-canonical addresses. Update JSON hashes/dispositions and regenerate the readable summary.
4. Append a correction section to `STATUS.md`; do not alter sealed MC-002/MC-003 history or accepted outputs.
5. Rerun and report: raw verifier 61/61; accepted manifest 6/6; MC-002 sealed hash; MC-003 byte identity; 21 URL/cache records and seven companies; every cache hash matches regenerated JSON; zero non-canonical email tokens in MC-005 artifacts; Snorkel comparable text exactly matches baseline; local/CP corrected return byte identity.
6. Return the new hashes and an explicit exception/correction ledger. Do not claim independent review, freeze, retirement, external readiness or outreach authorization.

L1 acceptance remains pending until these checks are reproduced.
