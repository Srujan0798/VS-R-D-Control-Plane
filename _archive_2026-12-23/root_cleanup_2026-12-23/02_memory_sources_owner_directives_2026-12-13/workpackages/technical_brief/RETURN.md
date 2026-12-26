# RETURN — P05-B4 technical proposal brief (v2)

**Worker:** replacement `P05-B4-TECHNICAL-PROPOSAL` (v2)
**Active packet:** `P05-2026-12-11-003A`
**Expansion packet:** `P05-2026-12-11-004A-EXPANSION` — sha256 `8a62479117f6711a683b9efd2b4d520f2f5b15ab1878387c60aca43a494c830d` (verified against disk before work started)
**Target:** P05 lead `0f3ca065-81df-4349-959d-c80e069ce054`
**Status:** content complete, self-verified. Not client-accepted, not priced, not sent, not deployed. No canonical file touched.

---

## 1. Output files and hashes

All paths relative to `07_proposal/workpackages/technical_brief/`. Hashes computed on disk at 2026-12-11 after final edits.

| File | SHA-256 | Role |
|---|---|---|
| `README.md` | `10c9de6b7800263a780763ae6352b945b531cc7f210c8ee9a0fa1a4e7c72efe9` | index, scope boundary, honest implementation state |
| `00_OWNER_NARRATIVE.md` | `56a16cd3178abf17346b7111a772ee6622d6635b2d1315666095b27f4a215103` | plain-language owner narrative, Srujan voice, no tables |
| `01_TECHNICAL_PROPOSAL.md` | `a197da1fa121342b01ffc453d76786d982107485dd51951bbba88983af5d12cc` | the high-level technical proposal (labelled, citation-bearing) |
| `02_ARCHITECTURE_APPENDIX.md` | `f005bf472f6c4ecc6ef69552b61ba3661bbce2fd84d9f50c06b7871d4f7bfeab` | contracts, identifier rules, retrieval ladder, state machines, evolution triggers, RUN/NOT RUN table |
| `03_EVIDENCE_REGISTER.json` | `48d3094814c193af09c1563e450a5d0b81987d8b323a588b64a925d2f71b146c` | machine-readable claim register (source of truth for the `.md`) |
| `03_EVIDENCE_REGISTER.md` | `2ecd2f02456000acd9bbbe971c2dd489a48e4b6e3d02076dd67d2fa6e8098fd2` | rendered register: 43 claims, 21 sources, 7 withdrawn claims, 2 defects |
| `render_register.py` | `97a6f04b208b71b49745f44d8a49c8b3eb2a1bbdc2d4ebe7c19e1cec85e9dab3` | deterministic renderer for the register markdown |
| `verify_brief.py` | `7dd39418a5e07cb35f30e285dd813e6a8fe3a603723fe6cfb40d783bfe1284af` | reproduction script for every coordinate above |

`RETURN.md` (this file) is the only file in the directory whose hash is not listed, because a file cannot contain its own hash.

## 2. Reproduction

```bash
cd "/Users/srujansai/Desktop/Media Second Brain"
python3 07_proposal/workpackages/technical_brief/verify_brief.py
```

Last run: **335 checks, 335 passed, 0 failed, 0 warnings — VERIFICATION: PASS** (the exact count moves if the register gains a claim, so read the printed total rather than this sentence).

The script re-reads disk, so it will report `STALE` rather than pass if the workspace drifts from what the brief claims. Canonical documents that other lanes are still editing (`E-A1`, `E-A2`, `E-CH`, `E-CANON`) are marked `volatility: live`: their recorded hash is the authoring-time value, and drift is reported as `[WARN]` with both hashes so the reviewer re-reads them instead of trusting a stale byte. Frozen evidence must hash-match exactly or the run fails.

## 3. What the lead can lift directly

- **§1–§3 of `00_OWNER_NARRATIVE.md`** are the owner-voice problem statement and the "what deterministic actually means" paragraph. Safe to lift into the canonical proposal verbatim.
- **§7 of `01_TECHNICAL_PROPOSAL.md`** is the deterministic/ML/LLM/human responsibility table — this is the direct answer to Vinay's ask for "how do you guarantee determinism" (`DEC11:341-347`).
- **§8 of `01_TECHNICAL_PROPOSAL.md`** is the database/retrieval answer, written provider-neutral with admission gates. It deliberately names no vendor.
- **§12 of `02_ARCHITECTURE_APPENDIX.md`** is the RUN/NOT RUN table. Use this, not prose, whenever a claim's strength is questioned.
- **`03_EVIDENCE_REGISTER.*`** is the audit trail. Every substantive sentence in the proposal maps to a claim ID and a source hash.

## 4. Defects found, and their state

| ID | Defect | State | Action for lead |
|---|---|---|---|
| `D-B4-01` | v2 UI suite not green: tests imported `ExampleAdapter` that `adapter.py` did not export, and `replay_adapter.py` used `ModuleAdapter` without importing it | **RESOLVED IN SESSION** by the UI workstream at ~17:14; suite now `17 passed, 9 subtests passed` | None. Recorded with history in appendix §12 rather than silently dropped |
| `D-B4-02` | v2 frozen evaluation has no candidate outputs and no `RESULTS_V2.json`; the 17 cases are frozen but ungraded | **OPEN, by design** | Do not let any downstream document quote a v2 pass rate. Grade before any external use |
| `D-B4-03` | Canonical `07_proposal/P05_OWNER_PROPOSAL_DRAFT.md` still carries figures that `MINIMAL_EDITS` E9/E12/E15 withdraw (stale latency, "no hallucination risk", the phase table, the scorecard) | **OPEN, outside this lane** | Reconcile the canonical draft against `E-R1ME` before sending anything. This brief is the corrected version; the canonical draft is not |
| `D-B4-04` | Live canonical docs changed on disk during this session (charter hash `9db1655e…` → `00adb16b…`, Vinay ledger `df3438ea…` → `f3e8ce22…`) | **HANDLED** | These four docs are marked `volatility: live` in the register; the verifier reports drift as a warning, and the reviewer must re-read them before citing |

| `D-B4-05` | Attribution defect found in my own first draft: the human-decides/probabilities principle (`DEC11:238-243`) is Srujan's statement acknowledged by Vinay at `DEC11:241` and recited at `DEC11:292` — it is not Vinay's own instruction, and the on-prem framing at `DEC11:198` is also Srujan's while the no-third-party constraint at `200-201` is Vinay's | **FIXED** | Register entries `C-003` and `C-004` are re-labelled `SUPPORTED_SYNTHESIS` and `OWNER_STATEMENT` with the corrected line locators. Any other lane quoting `C-004` as `VINAY_VERBATIM` is wrong |
| `D-B4-06` | Running the test commands created a `.pytest_cache/` directory at the repo root | **BYPRODUCT** | Cache only, no content. Delete at will; nothing in the brief depends on it |

Nothing was edited outside `07_proposal/workpackages/technical_brief/`. No file was moved, renamed or deleted.

## 5. Decisions the lead must make

1. **Merge or not.** This brief replaces the missing technical-approach section (`MINIMAL_EDITS` E10) and conflicts with the stale canonical figures. Decide whether to merge it into `07_proposal/P05_OWNER_PROPOSAL_DRAFT.md` or keep it as a separate technical annex. I did not touch the canonical file.
2. **Pilot language.** The four-month, two-track, 5–10 show framing is labelled `PROPOSAL_ONLY` from `SOL:4, 118-146`. If Vinay wants it in the owner document, it must be his sentence, not mine, and it still is not a commitment.
3. **Pricing.** Deliberately absent. `01_TECHNICAL_PROPOSAL.md` §14 is a placeholder addressed to Vinay. No figure, currency, rate or day count appears anywhere in this workpackage, and `verify_brief.py` fails the build if one appears.
4. **Grade v2 or ship without it.** The honest position in the brief is "frozen, not graded". If the deadline forces a document today, that sentence stays. If there is time, grade `D-B4-02` first and let the brief quote a real number.
5. **Client identity.** Held as "Project Gut" throughout. The business name that appears in the source transcript is not repeated in this workpackage.

## 6. What is explicitly not claimed

- Not a POC and not client-required as one (`DEC11:37`).
- No client acceptance, validation or sign-off.
- No production readiness, deployment or delivery date.
- No price or commercial term.
- No accuracy figure for simulated audiences or prediction.
- No v2 pass rate; the v2 set is frozen and ungraded.
- No real client row has entered any system in this workpackage.
- No numeric architecture score. The legacy scorecard's displayed totals did not follow its own stated weights and ratings and is withdrawn (`E-B1ADR §11.2`).

## 7. One-line summary for integration

One governed memory, run-first on shows already on air, code owns identity/joins/permissions/citations, ML only against a named benchmark, LLMs only phrase retrieved evidence, humans own every creative call, every answer cited or abstained, and no number appears without a model and a back-test behind it.

**Signed off as:** `P05-B4-TECHNICAL-PROPOSAL` v2, 2026-12-11. Content complete; independent review (role C) still required before anything leaves the workspace.
