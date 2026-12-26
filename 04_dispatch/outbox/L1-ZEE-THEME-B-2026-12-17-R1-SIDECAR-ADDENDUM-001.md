# Dispatch Packet — L1-ZEE-THEME-B-2026-12-17-R1-SIDECAR-ADDENDUM-001

- **Task:** `ZEE-B-R1-SIDECAR-ADDENDUM-01`
- **To:** existing ZEE L1 `b0eedd8d-c199-4880-b653-508e785852be`
- **Hierarchy:** L2 → existing ZEE L1 → appropriate Theme-B L0/verifier; no direct L2 worker task
- **Priority:** HIGH / bounded documentation closeout
- **Confidence:** high — all cited artifacts and hashes were freshly inspected by L2

## Verified issue

The L1 return `05_returns/zee/L1_THEME_B_NEXT_STAGE_CONTRACT_RETURN_2026-12-17.md` correctly records **22/24 PASS** and leaves R1 OPEN because no supersession marker was found directly inside two older artifacts.

A separate sidecar now exists and explicitly supersedes those artifacts **for external metric naming only**, while preserving their bytes:

`/Users/srujansai/Desktop/ZEE/video_finder/next_stage/ZEE_B_PRE_CORRECTION_SUPERSESSION_SIDECAR_2026-12-17.json`

Sidecar SHA-256: `716b703cf32e8a883586377309935dc58d065c0bea12c8a4281d461987b1e52b`

## Exact assignment

1. Read and independently verify the sidecar, the authoritative metric correction, both original artifacts, and the existing L1 verification JSON.
2. Reproduce these exact facts without editing any of them:
   - sidecar SHA `716b703cf32e8a883586377309935dc58d065c0bea12c8a4281d461987b1e52b`;
   - authoritative correction `05_returns/zee/THEME_B_METRIC_CORRECTION_2026-12-15.json` SHA `abe87d74becfb6275e5fce858ad07c60a2b28f72c3fad9e9c2c1577595854c86`;
   - `next_stage/hosting_verification/eval_theme_b_180_remote.json` SHA `1a23b88d59bcf7f01954cd8eb9133ad1e6c9dd3ad9ae3cf72db2f9b0cf09a26c`;
   - `docs/THEME_B_RETURN_FINAL_draft_wip.md` SHA `94d1aa389b64cc88bb7e5508d734a002fc8c9423a1b8aa4bdb3b0086842ed613`;
   - existing machine verification `next_stage/l1_review/NEXT_ROUND_L1_VERIFICATION.json` SHA `c1724dad79286ebc8a3cf73244b87b201d318159325228cffa7b8db48bb7b7dd`.
3. Verify the corrected names in the sidecar: timestamp literal Hit@5 `.7857`, MRR@5 `.6667`, Hit@10 `.9286`, MRR@10 `.6871`; video literal Hit@5 `1.0`, MRR@5 `.9429`. The old `.9286/.6871` values must not be called Hit@5/MRR@5.
4. If every check passes, close **only R1** as `CLOSED_BY_INDEPENDENT_SUPERSESSION_SIDECAR`; do not silently widen this to method adoption or Second Brain activation.
5. Preserve the original 22/24 return and original artifacts. Create an append-only addendum and a new machine verdict rather than rewriting the old verdict.

## Required outputs

- `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1_THEME_B_R1_SUPERSESSION_ADDENDUM_2026-12-17.md`
- `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/l1_review/NEXT_ROUND_L1_VERIFICATION_R1_ADDENDUM.json`

The addendum must include actual commands/checks, all five hashes above, the addendum/output hashes, an independent non-builder verdict, and the resulting bounded state: **R1 closed; registry re-pin and any method/holdout/Second Brain work remain separate.**

## Hard boundaries

- Do not edit the two superseded artifacts, the sidecar, the old L1 return, or the old verification JSON.
- No V5/V4 invocation, reindex, model call, service restart/mutation, 8100 probe, external send, registry re-pin, `rm`, or `git push`.
- Sealed V5 `15/15 PASS / NO-GO — preserve baseline` and Second Brain `ON HOLD` remain unchanged.
- If any hash/content check fails, leave R1 OPEN and return the exact failure; do not force a 24/24 claim.
