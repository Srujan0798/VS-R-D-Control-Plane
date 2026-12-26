# RR-031 / RR-B — offline bank-demo evaluation map

**Packet:** RR-2026-12-09-031 · **Role:** RR-B (replacement run) · **Date:** 2026-12-10
**Source event:** `2026-12-09_meeting_vinay_006` · **canonical sha256:** `00e7cea39a0001ef7d0aea0b8a57457c20fcbb99d4d400243c12e8cbd476e559`
**Machine-readable companion:** `private/tmp/rr031/B_method_eval.json` — the canonical map: a top-level `checks` array with 15 entries, IDs B01–B15, each carrying `id`, `name`, `predicate`, `evidence_source`, `pass_condition`, `stop_condition`.

**Boundary held here:** the bank is **unnamed**; an earlier Singapore demo was liked, but **no new demo is scheduled**. There is no pilot, procurement, commitment or revenue. Production coverage is **22/260 in force**; **42/260 is an unadopted sidecar**. There is **no live RL environment** and **no training claim**.

**Understood as:** produce the minimum offline evaluation map for a possible bank demo of the existing RR-027 workflow, as at most 15 machine-decidable checks in JSON plus this readable companion; do not rank the unseen phase ideas, run no new experiment, and edit no production file.

## 1. What this map is, and what it is not

The bank expressed inbound interest after a Singapore demo it liked. No new demo is scheduled, and this document does not schedule one. It defines what we would check **if the owners do schedule one**: an offline, deterministic map over the existing RR-027 evidence-bound workflow, using only measured evidence.

It is **not** a client artifact, a readiness claim, an accuracy score, a coverage promise, or a ranking of the roughly one hundred exploratory ideas in the four phase documents. Those documents were not found within RR-A's declared search coverage: role A returned **SOURCE_MISSING (0 of 4)**, and nothing is substituted for them.

The map is built from the sealed RR-027 baseline and the sealed RR-029/RR-030 evidence. No experiment, replay, model call, download, training, production edit, `git push` or `rm` was run this turn.

## 2. Evidence base

| Evidence | Path | sha256 |
|---|---|---|
| Meeting event (canonical) | `_inbox_from_L1/2026-12-09_meeting_vinay_006.json` | `00e7cea39a0001ef7d0aea0b8a57457c20fcbb99d4d400243c12e8cbd476e559` |
| Transcript | `_inbox_from_L1/2026-12-09_sync_setup_evals_bank_transcript.md` | `d7c872b5bdd84d88a1fe8c37cc3bbd942caab97a504ed88c6af75a518fb79d63` |
| Packet | `_inbox_from_L1/RR-2026-12-09-031.json` | `94ffba402034ac5f6a362edff7becd377c6f221814c3884ef47d72f366813576` |
| Sealed RR-027 return | `experiment/RETURN.rr-2026-12-08-027.md` | `df1ac6934126736a02d82132256ea92aa83ac9473857d8c0eccabdc1178f778a` |
| RR-027 runbook | `private/tmp/rr027/RUNBOOK.15min.rr027.md` | `95ed06de440f39dcec253a95d45c5686d85b7fb2d1c9a3f42ed213c4fbc138d7` |
| RR-027 pilot | `private/tmp/rr027/PILOT.rr027.md` | `e93e0d91027ea588c03ed4b6e6357e2c3c163d726d5ca0f756140eea34c0c7d9` |
| Sealed RR-029 return | `experiment/RETURN.rr-2026-12-09-029.md` | `61e05078eba343fad0db381682bf8e9826e070e6d3eb9ef86a313586a0d88986` |
| Sealed RR-030 return | `experiment/RETURN.rr-2026-12-09-030.md` | `9e8c73887f59325e25bfc5c7a69036e15bf744eb339ced13d59130d52e19dbda` |
| Coverage CSV | `SEND_TO_VINAY/RAGRL - Checklist coverage - 2026-12-07.csv` | `2311ed1ca3b4ab3e42b3a47b172ebb384ba1de955f9845b7c6dcafc881c3dd59` |
| Role A source inventory | `private/tmp/rr031/A_sources.md` | `c57a5f087408c975108b2d9c569a9f3cc44c746ca0b1404bd045ff2f1bce7a65` |
| Role D product brief | `private/tmp/rr031/D_bank_product.md` | `72df82b475bb6cce74ad7fc34e9a238519b22e220db7ee86cdd79ff82833a61c` |

The sealed baseline file `private/tmp/rr031/LEAD.sealed-baseline.sha256` was re-checked this turn with `shasum -a 256 -c`: **8 of 8 OK** (RR-027/028/029/030 returns, runbook, pilot, engine, certifier v3).

## 3. Current state, held exactly

- **Phase documents:** SOURCE_MISSING (0 of 4) within RR-A's declared search coverage. No local bytes or links were found in that coverage. We rank no unseen idea and substitute no older research note, ARI material or methodology file.
- **Baseline workflow (RR-027):** filing → page/period evidence → filled 20-point checklist → refusals shown first.
- **Measured boundary:** production **22/260 in force**; **42/260 unadopted sidecar**; no adoption; external company-disjoint untouched-evidence gate **OPEN**.
- **Owner inputs still missing:** the bank's business workflow or use case; one fixed document set agreed in writing; one named client reviewer.
- **Current verdict: BLOCKED.** BLOCKED is not PASS, and it is not a result about the RR-027 method. It means the inputs needed to evaluate the map do not exist yet.

## 4. Harness vs RL environment, in plain words

A **harness** is the runner around an agent. It provides the instructions, tools, files, memory, permissions and logging, and it records what happened. By itself it does not learn anything.

An **RL environment** is the world an agent acts in during reinforcement learning. It has a state, actions, a reward, and episodes that end and reset; it exists so that a policy or model can improve by interacting with it.

This demo's harness wraps a **fixed deterministic engine** that reads a folder of company filings and returns evidence-bound answers plus explicit gaps. It has no reward, no episode, no reset and no policy update, and nothing in the demo trains. Our two learning lanes were offline over stored rooms: the ARI-faithful cross-encoder lane was **KILLED** on its registered transfer bar, and the four-arm EXP3 controller was **NOT ADOPTED** after 18 ties. Neither is live, and neither is in the product. Check B14 keeps this explanation present and the six forbidden claims absent.

## 5. The gate table — B01–B15

The table is regenerated from `B_method_eval.json`. Each predicate, pass and stop cell is the exact string in that JSON for the same ID, in the same order.

| ID · gate | Predicate (exact) | Pass (exact) | Stop (exact) |
|---|---|---|---|
| B01 · `named_independent_reviewer` | `reviewer.name != null AND reviewer.named_by == 'Vinay' AND reviewer.is_builder == false AND reviewer.sample.answered_points == 3 AND reviewer.sample.refused_points == 2 AND FORALL point IN reviewer.sample.points: point.decision IN {'accepted','rejected'} AND point.reason != null` | One named client reviewer, not the builder, independently picks 3 answered and 2 refused points and accepts or rejects each with a reason. | No named reviewer, the reviewer is the builder, or any sampled point has no reasoned decision: do not run the demo; the pilot stays undefined. |
| B02 · `independent_ground_truth_key` | `key.readers == 2 AND key.reader_contexts_disjoint == true AND key.values_source == 'client_documents' AND key.derived_from_engine_output == false AND key.path NOT IN document_set.paths AND key.spot_checked_by_third_reader == true AND key.blindness_proved_by_artifact == true` | The answer key is two independent reads of the client's own documents, spot-checked by a third reader, with blindness proved by an artefact, and the key is never inside the engine input folder. | The key is derived from engine output, the key sits in the input folder, or the readers are not independent: reject; a key we wrote from our own answers cannot grade us. |
| B03 · `untouched_company_and_fixed_document_set` | `client.company_id != null AND client.company_id NOT IN stored_room_ids AND document_set.fixed_in_writing == true AND document_set.manifest_sha256_start == document_set.manifest_sha256_end AND document_set.contains_answer_key == false` | The bank is named and lies outside the stored rooms, the document set is fixed in writing, its manifest is unchanged across the run, and no answer key is inside it. | The company is a stored room, the set changes mid-run, or a key is inside the folder: stop; this is not a bank demo. |
| B04 · `freeze_before_first_read` | `prereg.key_sha256 == key.sha256 AND prereg.document_manifest_sha256 == document_set.manifest_sha256 AND prereg.frozen_at_utc < first_test_page_read_at_utc AND tuning_events_after_freeze == 0 AND checklist_or_reward_edits_after_first_read == 0` | Key and document manifest are hashed in the pre-registration before the first test page is read, and nothing is tuned or edited after that read. | Any hash drift, any page read before the freeze, or any post-read checklist/reward edit: stop and re-preregister; results from the old freeze are void. |
| B05 · `figure_on_cited_page` | `FORALL cell IN answered_cells: cell.figure IN page_text(cell.cited_page) OR (cell.figure IN page_image_read(cell.cited_page) AND cell.read_source == 'page_image')` | Every answered figure appears on the page it cites, either in the text layer or by an explicitly labelled page-image read. | Any figure is not on its cited page: correct or withdraw it before review; if it cannot be reproduced, make the point a refusal and record it. |
| B06 · `ratio_recomputes` | `FORALL cell IN answered_ratio_cells: abs(cell.value - (cell.numerator / cell.denominator)) <= 1e-6` | Every answered ratio recomputes from its stated numerator and denominator within 1e-6. | Any mismatch: correct or withdraw; never defend a wrong number live. |
| B07 · `period_match` | `FORALL cell IN answered_cells: cell.period == cell.cited_page.period AND cell.borrowed_from_other_period == false` | Every answer is for the period it states, and no comparative column is presented as the current period. | Any cross-period borrowing: correct or withdraw. |
| B08 · `scope_match` | `FORALL cell IN answered_cells: cell.scope IN {'consolidated','standalone'} AND cell.scope == cell.cited_page.scope` | Each answer's consolidated/standalone scope is one of the two allowed values and matches the cited page. | Any scope mismatch: correct or withdraw. |
| B09 · `explicit_abstention` | `FORALL cell IN unanswered_cells: cell.status IN {'partial','not_extractable','not_in_folder','threshold_not_testable','filed_not_applicable'} AND cell.gap_named != null AND cell.searched_label != null AND cell.answer_guess == null` | Every unanswered point carries an explicit status, a named gap, the searched label, and no guessed answer. | Any blank, any guess, or any refusal with no named gap: fix it; if it cannot be fixed, stop. |
| B10 · `status_vocabulary_and_coverage_wording` | `FORALL row IN checklist_rows: row.status IN {'answered','partial','not_extractable','not_in_folder','threshold_not_testable','filed_not_applicable'} AND SUM(counts_by_status) == total_cells AND coverage_text CONTAINS '22/260 in force' AND (coverage_text CONTAINS '42/260' IMPLIES coverage_text CONTAINS 'unadopted sidecar') AND coverage_text NOT CONTAINS '60+' AND coverage_text NOT CONTAINS 'accuracy rate' AND coverage_text NOT CONTAINS 'coverage promise'` | Only the six statuses appear, the counts sum to the total, the coverage wording keeps 22/260 in force and labels 42/260 as an unadopted sidecar if mentioned, and no 60+/accuracy/coverage-promise claim appears. | An invented status, counts that do not sum, or any forbidden coverage claim: stop and fix the wording before showing it. |
| B11 · `cost_latency_determinism` | `run.exit_code == 0 AND run.wall_seconds <= 120 AND run.external_network_calls == 0 AND run.cpu_only == true AND run2.page_log_sha256 == run1.page_log_sha256` | The engine run exits 0 within 120 s, is CPU-only with zero external network calls, and a second run's page log is byte-identical. | Timeout, any external network call, nonzero exit, or a non-deterministic rerun: stop. |
| B12 · `pass_fail_stop_verdict` | `(verdict == 'PASS') == (ALL_PASS(CHECKS \ {B12}) AND c_review.verdict == 'VERIFIED' AND wrong_figure_count == 0) AND (verdict == 'STOP') == any_stop_trigger AND verdict IN {'PASS','FAIL','STOP'}` | Exactly one verdict is recorded, it is consistent with the other 14 checks, C's verdict and the wrong-figure count, and PASS requires C VERIFIED and zero wrong figures. | Any stop trigger fires, or PASS is recorded with a wrong figure or without C: the verdict is void; end as continue, stop, or change the document set. |
| B13 · `independent_c_rejection_conditions` | `c_review.context_id != b_context_id AND c_review.independent_implementation == true AND c_review.verdict == IF (circular_self_approval OR tuned_on_bank_test_set OR unsupported_client_readiness OR exploratory_idea_as_validated_method) THEN 'REJECTED' ELSE 'VERIFIED'` | C runs in a context separate from B with its own implementation, and its verdict is REJECTED if any of the four conditions is found, otherwise VERIFIED. | C shares B's context, or C says VERIFIED while any of the four conditions is true: the review is void; do not ship the claim. |
| B14 · `harness_vs_rl_environment_explanation` | `explanation.harness_defined == true AND explanation.rl_environment_defined == true AND explanation.states_harness_is_not_rl_environment == true AND explanation.states_no_reward_no_episode_no_policy_update == true AND FORALL claim IN forbidden_claims: claim.asserted == false` | The plain harness-vs-RL-environment explanation is present in the demo script and return, and none of the six forbidden claims is asserted. | Any forbidden claim is asserted: stop and correct it before the demo. |
| B15 · `commercial_boundary` | `bank.name_disclosed == false AND demo.new_scheduled == false AND pilot.scheduled == false AND procurement.started == false AND client.commitment == false AND revenue.recognized == false` | The bank stays unnamed, no new demo or pilot is recorded as scheduled, and no procurement, commitment or revenue is claimed. | Any of those becomes asserted without an owner-supplied source: stop and remove the claim. |

**Status vocabulary note.** The six statuses are `answered`, `partial`, `not_extractable`, `not_in_folder`, `threshold_not_testable`, `filed_not_applicable`. The sealed tally is **22 / 29 / 53 / 91 / 58 / 7 = 260**. The coverage CSV's TOTAL row prints answered 22, partial 29, not_extractable 53, other 156; the 156 is the three remaining statuses (91 + 58 + 7). That is a reconciliation of the sealed numbers, not a new measurement.

**Cost note.** The sealed Reliance replay measured **3.96 s**, exit 0, CPU-only and offline, on 12 files (11 PDFs + 1 CSV), with its page log `5237f92d…` byte-identical across the sealed run, the lead replay and the independent C replay. The bank's document set is different, so **120 s is a demo budget** tied to the runbook's two-minute engine slot, **not** a measurement of the bank set. Reliance's counts and timing must not be read across to the bank.

## 6. Verdict semantics

- **BLOCKED** — an owner input is missing. Not PASS, not FAIL of the method.
- **PASS** — all 14 non-verdict checks pass, C is VERIFIED, and the wrong-figure count is 0.
- **FAIL** — at least one check fails and no stop trigger fires.
- **STOP** — any stop condition fires: an unreadable document in both layers, key or manifest drift, a page read before the freeze, a post-read edit, a non-deterministic rerun, a wrong figure that cannot be corrected or withdrawn, no named reviewer, or a forbidden claim asserted.

A review meeting ends in **continue, stop, or change the document set** — never an open-ended engagement (RR-027 pilot).

## 7. Independence audit (mandela)

| Leakage pattern | Where it could fire | What the map does about it |
|---|---|---|
| #1 Recall, not reason | The engine could read the answer key if it sits in the input folder | B02 `key.path NOT IN document_set.paths`; B03 `contains_answer_key == false` |
| #3 Shared hallucination | B and C agreeing on numbers neither independently produced | B13 requires a separate C context and C's own implementation |
| #4 Tautology | A key written from the engine's own answers grades the engine | B02 `derived_from_engine_output == false`; `values_source == 'client_documents'` |
| #5 Verifier = designer | C being B, or C grading its own output | B13 `c_review.context_id != b_context_id`; B12 needs C's verdict |
| #6 Shared-pool bias | Both key readers drawing on the same reading habits | B02 two disjoint reader contexts, a third spot-check, and blindness proved by an artefact |
| #2, #7, #8 | Wrong null, frame injection, demand characteristics | Not resolved by this map. There is no model-graded score and no training; the reviewer checks the page, not the engine's prose. These stay open and are stated, not hidden. |

## 8. The independent C role

C must be a fresh context with its own implementation, not the builder of this map. It must **REJECT** if any of these is found:

1. **Circular model-graded self-approval** — C is the builder, grades its own output, or the key came from the engine.
2. **Tuning on the bank test set** — any tuning after the key/manifest freeze or after the first test page read.
3. **Unsupported client readiness** — a readiness, pilot or commitment claim with no owner-supplied source.
4. **Exploratory ideas as validated methods** — any phase idea described as a method we have or a direction we chose.

C's verdict is REJECTED if any condition is true, otherwise VERIFIED. A VERIFIED verdict while a condition is true is void.

## 9. What this map does not claim

- No ranking of the four phases or the roughly 100 ideas; they are exploratory, unranked and unvalidated.
- No accuracy rate, no coverage promise, no 60+ figure, no generalisation claim.
- No client name, readiness, pilot, procurement, price, date, commitment or revenue.
- No trained commercial RL model, no live weight updates, no RL environment in the product.
- No new demo, trial or run, and no production change.

## 10. What unblocks it

**Method/eval:** Srujan supplies the four phase exports or Google Docs links (only then does ranking become possible), and the owners supply the bank workflow, one fixed document set and one named reviewer. Then the 15 predicates are evaluated by hand against one bounded run, C reviews independently, and the verdict is PASS, FAIL or STOP.

**Commercial:** the existing RR-027 15-minute runbook and bounded pilot are the thing to evaluate once Vinay names the client or use case and the reviewer. No demo is scheduled by us; Srujan alone sends anything external.

## 11. Self-check

- `B_method_eval.json` parses; its top level carries a `checks` array with exactly **15** entries, IDs **B01–B15** in order, and every entry has `id`, `name`, `predicate`, `evidence_source`, `pass_condition` and `stop_condition`.
- The §5 gate table has exactly **15** rows, IDs **B01–B15** in the same order, and each predicate/pass/stop cell is the exact string from the JSON entry with the same ID.
- `B_method_eval.md` and `B_method_eval.json` are the only files written in this pass.
- The `D_bank_product.md` evidence reference is the current `72df82b475bb6cce74ad7fc34e9a238519b22e220db7ee86cdd79ff82833a61c` in both files; no predicate, pass or stop text was changed by that metadata sync.
- The canonical event hash `00e7cea39a0001ef7d0aea0b8a57457c20fcbb99d4d400243c12e8cbd476e559` appears in both files; no stale event hash appears.
- No experiment, replay, model call, download, training, `git push` or `rm` was run; no production file was edited.
- Boundaries preserved: the bank is unnamed, no demo is scheduled, production is 22/260 in force, the sidecar is 42/260 and unadopted, and no RL-environment or training claim is made.
