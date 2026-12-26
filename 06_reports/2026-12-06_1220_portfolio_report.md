# Portfolio status — 6 Dec 2026, 12:20 IST

Scope: provider and lead recovery, independent verification of the Medical W3.6a attempt, and refresh of the Vinay draft. No project implementation was performed by L1 and nothing was sent externally.

## Headline

**Medical's de-identification leak is fixed and the gate is still not passed.** On the independently written held-out set the missed-item count is now **0** (was 1 at 10:42, 22 of 120 on 4 Dec). The blocker moved from a privacy failure to a precision one: 140 predicted spans against a ceiling of 135. One bounded narrowing attempt is now running.

## Medical — measured by L1, not read from a log

L1 reran the gate itself at 12:00-12:02 IST rather than trusting the lead's report.

| set | leaks | predictions | gold | PHONE/ID/CONTACT recall |
|---|---|---|---|---|
| l2 / selfcheck / stress / l2_v2 / l2_v3 / l2_v4 | 0 each | 557 / 552 / 549 / 587 / 178 / 457 | — | 1.0 / 1.0 / 1.0 each |
| l2_v5 | 7 | 441 | 378 | 1.0 / 1.0 / 1.0 |
| l2_v6 | 1 | 768 | 634 | 1.0 / 1.0 / 1.0 |
| **l2_holdout_v2** | **0** | **140** | 126 | 1.0 / 1.0 / 1.0 |

Selftest `RESULT=OK`. The detector moved `de2285bc…` → `d9d7e99f…`.

**What the attempt actually achieved.** The guarded residual-OTHER rule fired only on pure-English lines where two adjacent title-case Latin tokens carry no class evidence at all. It closed the single registered leak.

**Why it still fails.** The guard fixed the leak but introduced about three OTHER false positives on the same class of lines it targets (shapes `L2 L3`, `L5 L9`, `L2 L12`), pushing predictions 138 → 140. Per-rule attribution confirms there is no other lever: disabling `_bare_bn_pair_spans` gives 132 predictions but **+12 leaks**; the ladder gives 137 and +1; `_latin_disease_class_spans` gives 139 and +1; four further rules change nothing. Every other candidate rule is load-bearing, so the next attempt narrows the guard itself.

**The probe crash is not a detector defect.** `_probe_w36a.py` aborts in the optional attribution sweep because its stub (`lambda text, _o=orig: []`) cannot accept the `exclude=` keyword that `_id_spans` receives at `redact_text.py:1927`. The **negative probe passes**: `samples=10 failures=0 RESULT=OK`.

**The revert path survives.** The registered restore point `de2285bc…` exists as a byte-exact file copy (the lead snapshotted it; L1 verified the sha and copied both states into `02_memory/sources/medical_snapshots/`). It is **not** reconstructible by editing the current file — three reconstructions gave `12e2faa6…`, `7b6af9ae…`, `15acd4c6…`, none matching — because `work/` is untracked in git. Those two copies must be preserved.

**Open decision, not L1's to take alone.** Criterion 5 asks for an exact revert to `de2285bc…`, but that is the state carrying the leak. Reverting would discard a measured privacy fix. L1 left the candidate on disk unmodified and routed the trade-off to the L0 lead, whose technical call it is.

**Dispatched:** `MD-2026-12-06-003` — one narrowing attempt on the guarded rule only, revert target `d9d7e99f…`, plus the probe-stub fix, plus full gate reporting. Verified running on `nvidia/minimaxai/minimax-m3.1-flash`.

## RAG-RL — the session was destroyed, not mis-routed

The lead's `update_agent` calls silently did nothing because the underlying opencode session was gone (`SessionNotFoundError: ses_db649452cfferDtTpBX8GyGPD2`). A dead session needs a new agent, not a model switch. Recreated `VS-RAGRL-LEAD` as `08b68192-13c1-4288-add2-06d0ef6d305f` in the same workspace on the probed Kimi route, running, first turn scoped to read-only backlog reporting. The old id `f12db56d…` is dead and must not be reused.

**No new RAG-RL work was created**, because there is none queued: RR-L17 is complete and L1-verified (10/13 benchmark PASS, 6/6 dev PASS with zero wrong, 81/144 known-key, 0 lost bindings), and the raw-merge audit is complete and L1-verified — `raw.md` sha `ab9d123f…`, 213 turns, matching the lead's recorded value exactly.

**Two ledger rows are stale.** T3 multi-room timing is COMPLETE (`RESULTS.timing3.2026-11-18.md`, 4 Dec: 32.32 min end-to-end, 1.295× the pre-registered prediction, under the 1.5× bar, so the 69-minute figure for 10,000 documents stands) while ledger row RR-L05 still says NOT-STARTED. And `PASTES.md` was removed on 3 Dec by the boss's own cleanup, so the ledger — not that board — is the live work list.

## Vault Vision — no change

`08688782-7509-49d7-a98c-79e31cd10378` remains closed after verified returns (VV-L22(a,b) and VV-L28). No open block. VV-L22(c) exam scope and any corpus or Parse use still need owner authorization; neither was started.

## Provider routes — live probes only

Passing: `nvidia/minimaxai/minimax-m3.1-flash` (exit 0), `nvidia/moonshotai/kimi-k3.1-pro` (ROUTE_OK). Failing: `nvidia/z-ai/glm-5.3-flash` (HTTP 401 — the route RAG-RL was stuck on), `pplx-orch-a/perplexity/glm-5.3-flash` (Model unavailable), `google/gemini-4-neon` (Model unavailable), `minimax-coding-plan/MiniMax-M4` (plan limit 2056).

**Heartbeat correction:** the South agent id in the heartbeat text is wrong (`…79d31cd10378`); the real one is `…79e31cd10378`. The correct registry is now in STANDING_ORDERS section N.

## Vinay package

`05_returns/rag_rl/WHATSAPP_FOR_VINAY_2026-12-06.txt` is refreshed. The Medical paragraph no longer carries the two-returns-stale "22 of 120"; it now states the 22 → 1 → 0 progression, says plainly that the gate is **not** passed because of the 140-against-135 over-flagging, and notes that the final virgin holdout has not been opened.

**Nothing has been sent to Vinay. Srujan remains the sender.**

## Risks and dependencies

1. **Medical precision.** If the narrowing attempt fails, the detector over-flags rather than leaks, which is the safer side to fail on, but the gate will remain unpassed and the final virgin holdout will still be unopened.
2. **Medical revert fragility.** The only exact restore path is the preserved snapshot copy. If `02_memory/sources/medical_snapshots/` is lost, `de2285bc…` cannot be reconstructed from the repo.
3. **Provider churn.** Three of six probed routes failed within one hour. Every assignment must be preceded by a fresh probe; the stored preference lists are worthless.
4. **Session fragility.** RAG-RL's session was destroyed without warning while the agent record still looked alive. Re-verify `get_agent_status` before each dispatch rather than trusting the registry.
5. **Corpus provenance.** The lead's earlier in-session regeneration of `l2_v3` and `l2_v6` stands disclosed and unrecoverable; every l2_v3/l2_v6 number is measured against the regenerated corpora.

## Srujan actions

- **No provider action is needed right now.** Two live routes are confirmed and both active leads are on separate endpoints.
- **Review and send** `05_returns/rag_rl/WHATSAPP_FOR_VINAY_2026-12-06.txt` if satisfied with the Medical wording; agents have sent nothing.
- **Consent for the doctor-patient recordings, and the agreement covering them**, remains the one thing blocking the real medical samples. Exact ask is in the draft.
- **Your preferred way to hand over the filing set**, per the draft.
- Decide **VV-L22(c)'s exam freeze and scope** when ready. Separately authorize any NVIDIA corpus use or Parse evaluation only after reviewing the agreement and source terms.
