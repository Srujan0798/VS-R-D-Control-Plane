# Role C round 1 — record by reference, not the bytes

**Status: the three round-1 files were overwritten on disk by role C's own round-2 run. Their
bytes are not recoverable. This file records what is known about them and says plainly that it is
not a copy.**

## What round 1 was

Role C ran its first independent pass over the frozen A/B/D outputs, the lead-owned verification
record and the integrated draft, and returned:

- **Verdict: `REJECTED`**
- **26 checks run — 24 met, 2 failed**
- Both failures were in **lead-owned** files; no frozen role byte was implicated.
- Its final line was `VERDICT: REJECTED`.

## The three round-1 files, as reported at the time

| File | sha256 as reported in round 1 | Bytes on disk now |
|---|---|---|
| `private/tmp/rr032/C_checks_rr032.py` | `3e5ea321e08a18efd1c1b5d72d290e8cd7140b2213fabfd650a9bed790883508` | overwritten by round 2 |
| `private/tmp/rr032/C_review.json` | `530cb53bfa4f2b3ad2ccb722bddb01b6d787dc938eea970eea2d158ddb24a8a2` | overwritten by round 2 |
| `private/tmp/rr032/C_review.md` | `67c25a7388d59a599e543f19d395427d736b3107017a17a2471f6e94f329b296` | overwritten by round 2 |

These hashes are quoted, not re-derived. **No file on this machine now hashes to any of them.**

## The two failures, as round 2 records them

Round 2's `C_review.json` carries the round-1 findings in its `defect_history`, which is the
surviving authoritative statement of what round 1 objected to:

**D1 — `private/tmp/rr032/LEAD.verifications.md`, §4.2** (round-1 file hash `fe8aca95…`). The
section was headed *"Five rows break the eight-field shape"* and listed
`[(19,382,411,11),(25,492,504,15),(50,661,673,15),(75,915,938,15),(100,1089,1463,311)]`, attributing
rows 025/050/075 to *"a mechanism that wraps with embedded tabs"*. C measured those rows' content at
exactly 8 fields each, found the 15s came from the span rule absorbing the repeated 7-tab header
lines L504/L673/L938, and found the 311 came from row 100's span running into the diagnostics and
session logs at L1093–1463.

**D2 — `private/tmp/rr032/DRAFT.integrated.md`, §4 lines 154–157** (round-1 file hash `658770c6…`).
The sentence *"Rows 025, 050, 075 and 100 also break the eight-field shape through multi-line
vertical layout, which the lead's own independent parse confirmed before any role ran"* claimed
something the roles did not deliver, contradicted C's own measurement, and failed mandated check 13.

Both were repaired by the lead, in lead-owned files only, and C's round 2 confirmed both repaired
(27/27, 0 open defects).

## The one round-1 artefact that does survive, verbatim

`private/tmp/rr032/C_round1_run_output.txt` — **18,092 bytes, sha256
`9fa22d28c7179c2fae0fac5031ffbc1860cd522f5676cf0a078ae6c0a28760d6`** — is C's own console output
from the round-1 run, recovered from `/private/tmp/C_checks_final.txt` (mtime 2026-12-10 14:39,
identical bytes, `cmp` clean). It shows the two failures in C's own words at its line 148 (D2) and
line 158 (D1), `checks PASS: 24`, `checks FAIL: 2`, and the final line `C CHECKS DONE: 24 pass / 2
fail`. It is a copy of output, not a copy of the script.

## Why the bytes are gone, and the recovery attempts

Role C overwrote its three files in place when it ran round 2 in the same directory. The lead did
not archive the round-1 bytes before re-dispatching C — a process failure on the lead's part, and
the opposite of what RR-031 did, where `C_checks_rr031.round1.py`, `C_review.round1.md` and
`C_review.round1.json` sit beside their successors. The recovery attempts, all read-only:

| Attempt | Result |
|---|---|
| `git log --all -- private/tmp/rr032/` | never committed — `private/` is gitignored (`.gitignore:3`) |
| `git check-ignore -v` | confirms `private/tmp/rr032/` is ignored |
| `tmutil listlocalsnapshots /` | no local snapshots |
| editor local history | no matching entry |
| `__pycache__` | holds only an unrelated `A_extract` bytecode file |
| bounded filesystem search for `*C_checks*` / `*C_review*` | only RR-031 copies and the round-2 files |
| `/private/tmp/C_checks_final.txt`, `C_checks_out.txt` | **found** — round-1 console output, preserved above |

## What this does not change

The round-1 verdict, its two defects, their repairs and the round-2 verification are all recorded
in C's own round-2 artefacts (`C_review.md`, `C_review.json` `defect_history`) and in the return's
§7. Nothing in the return depends on the round-1 file bytes being present. What is lost is the
ability for a later reader to re-run round 1's exact checker; what is kept is its output, its two
findings, and the repaired state C then verified.
