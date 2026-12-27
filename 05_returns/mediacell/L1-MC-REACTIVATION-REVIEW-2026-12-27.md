# L1-MC Reactivation Review — P04 Discrepancy Ledger

**Date:** 2026-12-27  
**Reviewed artifact:** `/Users/srujansai/Desktop/mediaCell/P04_DISCREPANCY_LEDGER_2026-12-27.md`  
**Contract:** `04_dispatch/outbox/L1-MC-PRODUCTION-INDEXING-CONTRACT-2026-12-27.md`  
**Verdict:** **PARTIAL — D1/D2 wording and R1 path need correction; production index remains blocked.**

## Independent checks

| Claim | Direct evidence | L1 finding |
|---|---|---|
| D1: root `variant_C_expansion/` is absent | `find /Users/srujansai/Desktop/mediaCell -type d -name variant_C_expansion` finds no project-root directory. | **CONFIRMED as a live-path absence.** |
| D1: expected E4 file is missing/unrecoverable | `/Users/srujansai/Desktop/mediaCell/archive_2026-12-23/variant_C_expansion/E4_expansion_verification.md` exists, 10,773 bytes, SHA-256 `1291562b818ab51677cd0216c6322d295011e905b98a14d386b369c17ebc4d3e`. Current `MANIFEST.sha256` row 1194 records the same digest; current content verification passes. | **PARTIAL.** The file is absent at the frozen root path but preserved in the dated archive. Do not describe it as unrecoverable or absent from the workspace. No restoration is authorized by this review. |
| D2: live manifest differs from frozen expected digest | Live `/Users/srujansai/Desktop/mediaCell/MANIFEST.sha256` SHA-256 is `df9271ed94fdd90ace4594a4cf470ef4e89abf9d02a81a9cf155757b9e618e29`, 167,259 bytes, 1,244 lines. The frozen digest cited in the cell baseline is `1ce280fb38c32a90b2386347658244ce9fc000f0756a1608ccc158e68165089a`. | **CONFIRMED as a frozen-baseline mismatch.** |
| D2: manifest integrity check fails | `shasum -a 256 -c MANIFEST.sha256` from the MediaCell root verifies **1,244/1,244 entries, exit 0**. | **DISPROVEN as phrased.** The frozen-baseline comparison fails; the live manifest's listed file checks pass. Keep these tests distinct. |
| D3: raw-memory verifier is not clean | `python3 work/verify_raw_mediacell.py` reports **64/72 passed, exit 1**, including capture and P04/P05-boundary failures. | **CONFIRMED.** This independently blocks indexing from the present corpus. |
| R1: audit git history/snapshots | `git -C /Users/srujansai/Desktop/mediaCell rev-parse --is-inside-work-tree` reports “not a git repository,” exit 128. | **PARTIAL.** Git history is unavailable here. The dated archive and current manifest provide the positive preservation evidence for E4. |

## Remediation-map review

1. **R1 — revise to an archive/snapshot audit.** The E4 file is already found and hash-matched in the current 1,244-line manifest. The current evidence does not support a claim that the bytes were deleted or unrecoverable. The archive path is sufficient for a historical reference; deciding to restore it into the root path is a separate mutation and requires owner/L2 review.
2. **R2 — keep gated.** No restore or other copy operation was performed. If the frozen root path must be recreated to satisfy an accepted contract, first record the exact source/destination hashes and the resulting manifest impact for owner/L2 review.
3. **R3 — do not invoke as an unrecoverable gap.** A preserved archive copy exists. A gap may still be recorded for the missing root-path location if that path itself is required.
4. **R4 — keep gated.** The live digest differs from the old frozen digest, but this alone does not show corruption. Do not replace the frozen baseline or regenerate the manifest without owner/L2 review.
5. **R5 — required before indexing.** The current verifier still exits 1. Its non-manifest failures must be addressed or explicitly resolved under an approved, evidence-preserving review before production indexing.
6. **R6 — keep scoped and reviewed.** Any builder source-selection expansion requires old/new source coverage and P04/P05 exclusion evidence.

## Current execution boundary

No MediaCell project files were changed in this review. No baseline was rewritten, no archived file restored, and no worker or L0 was dispatched by L1. Production indexing remains **NOT STARTED** while the source verifier fails. Demo/reference records may be excluded from the eventual production index, but their existing bytes and historical checks remain preserved.

Owner gates remain intact: `DO_NOT_SEND`; rights `10/10` missing/owner-gated; S7 gaps V1–V8 and Vinay's company list owner-gated; P05 separate; no external outreach, `git push`, or deletion.
