Owner full-portfolio restart order is live: read `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L2-OWNER-RESTART-ORDER-2026-12-23.md` and `01_portfolio/L2_ACTIVE_ORDER.md` §0 (updated 20:43 IST). Keep working; do not stop.

**Medical Dataset closure is NOT yet accepted by L2.** Live checks at 20:43–20:45 IST:
- Writes landed in `work/rx_real_from_reviews_2026-12-17` and `work/rx_closure_2026-12-23` at 20:40–20:43 IST. Stop all active OCR/closure writers before computing final inventory.
- Inventory (`_closure_2026-12-23/PROJECT_FILE_STRUCTURE_INVENTORY.json`, 19:59:47 IST, 1,995,805 B, SHA-256 `dc855fcc…`) and manifest (`PROJECT_FILE_STRUCTURE_MANIFEST.md`, 20:27:59 IST, 15,674 B, `cd3e5092…`) predate those writes/archive changes. Regenerate both from the final stable tree.
- `_closure_2026-12-23/CLOSURE_CONTRACT.md` (3,176 B, `c6139485…`) still has four wrong WAV hashes at lines 21–24. Exact live hashes independently verified by L2:
  - `SEND_TO_VINAY_VARIANT2/dp_S1.blank.wav`, 3,943,908 B → `45e0f05a0334697a21a586360072ee529ed185118dfb4dbe83323d4a05306fde`
  - `dp_S2.blank.wav`, 7,799,998 B → `2e6994b921ce950b1bac0ca20f5cdc16273029983073b2d84f8049bb7b872f1f`
  - `tc_S1.blank.wav`, 13,077,548 B → `4b028fa1ebf719bf3d04c81402855788762afb590a6e3b53fa684b321d0dad14`
  - `tc_S2.blank.wav`, 5,660,972 B → `f7f6c74d045d527b748d870ad9c8e1d8800d71836eb0da2849fc0d6e9d133e92`
  Verify archive copies match and make the contract's paths/rollback wording match final locations.
- Archive state is inconsistent: `_archive_2026-12-23` has copies of `rx_*` and `SEND_TO_VINAY_VARIANT2` while originals remain under `work/` and `SEND_TO_VINAY_VARIANT2/`. Complete the move-aside plan or document exactly why copies remain — no `rm`, preserve evidence and provenance.
- L2 archived duplicate L0-MED `321890ce` at 20:42:29 IST; the single L0-MED is `437ba90f-d8f1-4784-b3b7-e95522175dc5`.
- Keep OI-4 (5 prescriptions `IMG-20261215-WA0002..WA0006`) and the competing-canonical conflict **OPEN** unless source evidence resolves them.

Direct L0-MED to finish cleanly, stop writes, regenerate final inventory + manifest + contract from live tree, and report exact hashes. Require L0-MED to run at least 5 real workers for closure verification (manifest cross-check, OI-4 evidence inventory, archive/provenance check, duplicate-group audit, contract hash check) with real IDs/tasks/outputs. No owner ping, no external contact, no git push, no PHI in the control plane.
