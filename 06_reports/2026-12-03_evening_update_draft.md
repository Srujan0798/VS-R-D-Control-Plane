# DRAFT FOR SRUJAN — NOT SENT

Hi Vinay, quick update on all three:

**RAG-RL:** We could not reproduce the intern's 96% on our test. Our trained page finder got 41% versus 14% for keyword search, but our questions are different, so this is not a direct comparison. The current engine is holding its regression checks with zero wrong numbers on the measured rows, including 2 of 3 reports on each of the two newer companies. Next is the 12-unseen-company test.

**Medical:** The sample quality checks and offline training-format work are done. The synthetic release, batch and review tests pass, but the independent de-identification test still finds missed identifiers. We are fixing that before any real release; patient data stays on our machine.

**Vault Vision:** The reusable working core passed all 16 checks, with OCR kept as a separate layer and Bodhan out of the default product path. There is no new OCR accuracy score yet; open-base preparation and the OCR backlog are running.

We are managing the three workstreams through one control plane and will keep the updates to measured results rather than assumed numbers.

---

Internal evidence, not part of the message: `RR-2026-12-02-002_return.md`, `RR-2026-12-03-003_return.md`, `MD-2026-12-03-003_return.md`, Medical `STATUS.log` lines 168–218, `VV-2026-12-03-003_gate_return.md`, and `2026-12-03_hack7_gate_verification.md`.
