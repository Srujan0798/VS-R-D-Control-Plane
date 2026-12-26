Owner full-portfolio restart order is live: read `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L2-OWNER-RESTART-ORDER-2026-12-23.md` and `01_portfolio/L2_ACTIVE_ORDER.md` §0 (updated 20:43 IST). Wake and keep working; do not stop.

**MediaCell closure is NOT yet accepted by L2.** Live disk facts verified 23 Dec 20:39–20:41 IST in `/Users/srujansai/Desktop/mediaCell`:
- `MANIFEST.sha256`: 247,016 B, 1,484 lines, SHA-256 `c17b6add1d4c8829a5697c51c63d24e83c45faf7f4b494b0b5d8fd86283286d6`; `shasum -a 256 -c MANIFEST.sha256` = **1484/1484 OK**.
- `MANIFEST.sha256.bak`: 247,137 B, 1,485 lines, SHA-256 `a7ea87c01833aea93254abcf2c6a9cdaa9108056f4c96156a7a45488193b6fbb`; it is a pre-clean snapshot, **NOT byte-identical** to the live manifest.
- `PROJECT_FILE_STRUCTURE_MANIFEST.md`: 3,263 B, SHA-256 `8b813e70e05a6cacb4f19f6962de7c178206e652342f38b079dec8be0800debb`; still stale (lists old manifest hash `6bb055d2…`, inconsistent archive inclusion wording, retains "Next step: L0 will now execute the re-organisation…").
- `CLOSURE_CONTRACT.md`: 1,924 B, SHA-256 `94c83e704025f4376c0c1a0f014f02fb507529463fbf5d2c85b84489cd635ff0`; rollback wording references obsolete `.bak` assumptions.

Your 20:35 report contained wrong manifest hash/size, wrong contract size, and the wrong "byte-identical .bak" claim. Withdraw/correct those claims in your final report.

Direct L0-MC (`c1587e1c-343d-4f99-9a08-fce930838559`, idle) now: rewrite/correct `PROJECT_FILE_STRUCTURE_MANIFEST.md` and `CLOSURE_CONTRACT.md` to measured live facts (exact hashes, sizes, archive inclusion/exclusion, true `.bak` provenance), remove stale "Next step" text, regenerate/re-verify so docs match disk, and report exact final hashes. Require L0-MC to run a real worker swarm of at least 5 useful verification workers with IDs/tasks/evidence (manifest verification, doc consistency, archive provenance, deliverable hashes, QA cross-check). Do not leave L0-MC idle.

L2 will re-run `shasum -a 256 -c` and doc consistency checks after your report. L2 will archive the control-plane-root stray `MANIFEST.sha256` itself. No owner ping, no external contact, no git push, no `rm`.
