# Theme A — L2 lineage reconciliation, 2026-12-16

**State:** frozen candidate acceptance retained with a narrowed claim; not a blanket fully-independent semantic verification claim over all changed Direct slots.

## Mechanically reproduced lineage

- Direct v4 canonical: `contract_ocr/recovery_002/direct_text_recovery_results_v4.json`, SHA-256 `b831ab56c2a40309491844fbdb183f3bff4e68e972bd91d20201bfa6cb30f53f`.
- v4 `derived_from` points to sealed v3 SHA-256 `3fdf63ef5fb89a7e3070ce6e502de930f4d73f46d6f9351017dc2c32e4a36f5d`.
- v3 `derived_from` points to backend v2 SHA-256 **`7aa0e695a2c28fa656d326394691b41c5db2f0b72d511af59f70551754a1dda5`**.
- Current live backend v2 has a different SHA-256: **`49a97a90d80b2a450cac49be7b2f608582f7a40e74c46486770767d89638a19a`**.

Thus the accepted v4 candidate is anchored to the OLD v2 lineage. The NEW v2 is post-freeze drift and must not silently replace the accepted bytes or the UI pin.

## Claim boundary

- The consolidated package exists and its reported SHA-256 values were reproduced.
- Strict independently ground-truthed semantic accuracy remains **42/42 on the Scanned graded subset**, as the package itself caveats.
- The 12 slots changed by NEW v2 are not independently semantically ground-truthed through the same OLD-lineage acceptance chain. They must not be represented as such.
- The 168-slot package can remain frozen for the bounded demo/owner-review gate, but any claim of complete independent semantic verification across every Direct slot is rejected.
- No re-derivation, broad rerun or external send is implied. Future adoption of NEW v2 requires separate 12-slot PDF adjudication and a fresh hash-pinned review.
