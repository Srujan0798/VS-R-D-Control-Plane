# RR-C independent review — seal-time confirmation (round 3) — RR-2026-12-09-031

- **Role:** RR-C, independent reviewer, own implementation
- **Packet:** RR-2026-12-09-031
- **Date:** 2026-12-10
- **Review type:** seal-time confirmation — this review adjudicates the lead's own re-run of round 2 going red (25/27) because four lead-owned files legitimately moved after C's round-2 verdict, and confirms the packet is sealed correctly on the bytes observed now
- **Implementation:** `private/tmp/rr031/C_checks_rr031_seal.py` (read-only: sha256, json/csv parse, grep, find-equivalent recount, cmp, difflib; no writes, no network, no experiment, no model call)
- **Run:** `python3 private/tmp/rr031/C_checks_rr031_seal.py` → exit 0, `CHECKS: 30  PASS: 30  FAIL: 0`

## 1. Subject bytes (settled immediately before this verdict)

**Pinned by hash — the frozen set (nothing in it may move again):**

| File | sha256 |
|---|---|
| `private/tmp/rr031/DRAFT.integrated.md` (subject) | `d7c1789e9dc152a9fb22b1d279652312294dca897e279ea04798808d2f466218` (70,530 bytes) |
| `private/tmp/rr031/A_sources.md` | `c57a5f087408c975108b2d9c569a9f3cc44c746ca0b1404bd045ff2f1bce7a65` |
| `private/tmp/rr031/A_sources.json` | `e08abd727042ffc25d976382203a3c6e279861ec587cf32ccb7e71ae147b3efe` |
| `private/tmp/rr031/B_method_eval.md` | `ea44ebb883c4f55183c3e5895f0869039f5226258ff195e16c46227c37dadece` |
| `private/tmp/rr031/B_method_eval.json` | `f9c96a01d62c7361782f1b798440bdb0049e81a0455d584a3981b70070c95283` |
| `private/tmp/rr031/D_bank_product.md` | `e8abc3e67f10d90a0795d55a997d02a6cc1ec808ae24b28d171e0a5a5b85301d` |
| `private/tmp/rr031/LEAD.mental_model.md` | `f3a02927b12df0195e229eb6b4e5310332a95740be275d93d440a7cdbc22f242` |
| `private/tmp/rr031/LEAD.role_B_execution_history.md` | `47ef6c91f3144b7e73bbd42b4ec13f10d65fe6fc2b10155c136667112625ba0a` |
| `private/tmp/rr031/LEAD.sealed-baseline.sha256` | `24a3d3a7c0a5e3c0e3e4f41bfbee99b79c9507b1a03b7a4caedaa4b2324067b1` |
| `private/tmp/rr031/A_sources.build2.md` | `05c926e12b90fd4ce665324791a5cf083ca0424f4f5ca6f5caca21c0cd3fe2a3` (process fact, not canonical) |
| `private/tmp/rr031/A_sources.build2.json` | `8016b9ae358cf52ff0714ad1e9cdd8ceaeca199832e9968c38e5fb3bbfea80f7` (process fact, not canonical) |
| `private/tmp/rr031/A_sources.pre-repair.md` | `d880aecafd64183cb672125afe08cc522a0853f45306cfba0f9ad7cc60c45e7e` |
| `private/tmp/rr031/A_sources.pre-repair.json` | `8d999ef541310bc1aaa8b8808d0b89247562f4641a3018b57de1e201b120485e` |
| `private/tmp/rr031/B_method_eval.pre-repair.md` | `08d1635af28a375f7bd686e0ac39685424caa3ac216e2d4b256e568e6305ce86` |
| `private/tmp/rr031/B_method_eval.pre-repair.json` | `a5921a88212928152d9d10500abf4e600f95794f3e08d76058018d16aecb6b54` |
| `private/tmp/rr031/D_bank_product.pre-repair.md` | `72df82b475bb6cce74ad7fc34e9a238519b22e220db7ee86cdd79ff82833a61c` |
| `private/tmp/rr031_lead_prep_section5.md` | `2f9b08a45aee2869af5eab666cb4c442ec75923d213e644d059e8cafb29c2cc5` |
| `private/tmp/rr031_lead_prep_section5b.md` | `07275cc8dce34abd77db8e6af985ab8cb38e2eb556deff2f11b881cceb917995` |
| `private/tmp/rr031_lead_prep_section5c.md` | `6d6260742a84d0d92d7bc9eaed5d78c2a7d227acb3c2376248e9260a2d8ff095` |

Round-1 deliverables preserved byte-identical: `C_checks_rr031.py` = `C_checks_rr031.round1.py` = `ef90873eb49c7af0fe823bfe15bfe8eb5258af094cd5cb1e6d6b2fd06139acbf`; `C_review.md` = `C_review.round1.md` = `4c671cc707623748419fc4e5789f2ba09d2e0b8abe96650ebdd8f58655da65da`; `C_review.json` = `C_review.round1.json` = `1f973dcbfae5b4e9699f886a0ded7502b7701daa3dc0243cba3c614f50ffba4d` (S03: `cmp -s` ×3 + `shasum -a 256`).

Round-2 deliverables preserved byte-identical: `C_checks_rr031_repair.py` = `6688f8e12f76ebbac7f6bd2ee32ca64e5165e4ca2b7f3e270e713cfb646ec92b`; `C_review_repair.md` = `008560b3ceebd27867721ff5930923eaf982141e12ee2afb1a663aa12302cc2e`; `C_review_repair.json` = `4d336212f304116f9ccbfaf1307b7c3dbf899b4d60a852e2ec4ab06b34eb9f51` (S04: `shasum -a 256` ×3; `LEAD.verifications.md` §15 quotes exactly those three values).

**Checked by CONTENT, never by hash — the four lead-owned files that moved after the round-2 verdict** (a hash pin on these would be stale by construction; observed values below are run-time observations, not expectations):

| File | observed sha256 | what the move is |
|---|---|---|
| `private/tmp/rr031/LEAD.verifications.md` | `c7d2e2d23d1f8575448811fdca5e7ac715ab55c4b2f6eaa88939a5eff4434c00` | §15 added, recording round 2 |
| `private/tmp/rr031/LEAD.role_A_execution_history.md` | `80492410f68b130cd0d54159f3a9119ce08b0c308e83d151d83ba61b8fd1380e` | corrected A-pointer rows |
| `private/tmp/rr031/LEAD.role_C_execution_history.md` | `333a24e5d94a82e2d29bdd5b4e9ad234e4a6ff524dad0fe0f2e86a07e991be3e` | row 7 records the round-2 verdict |
| `private/tmp/rr031_seal.sh` | `5eae43c0b3f9f7659a12de9e238a0665fdb4f536620d24e6ab7ef65bbdd6781a` | one added line (the `rows.txt` hash line) |

**Observed at run time, deliberately never pinned** (the three return copies): byte-identical to each other (mutual `cmp -s` ×3), sha256 `95f09bae2e40fe569f293b63e89c982737fa574f28dd2b68f46f66d06c7d10d5`, 76,423 bytes — `private/tmp/rr031/RR-2026-12-09-031_return.md`, `experiment/RETURN.rr-2026-12-09-031.md`, `~/Desktop/VS R&D CP/05_returns/rag_rl/RR-2026-12-09-031_return.md`. These change at the final re-seal; S08 recomputes them on every run and asserts only mutual equality.

`STATUS.log`: 646 lines; first 643 lines sha256 `2852ef9f7f0a00d75e900b86591fe5522884ff09d13dfa8d56c53321e1521448` (pinned, append-only); lines 644–646 are the three RR031 rows (`2026-12-10 07:19 | … | returned 0`); `STATUS.rr031.rows.txt` (4,614 bytes, `40e217ac…`) reproduces lines 644–646 verbatim.

## 2. Command log — every check, command and result

All checks run by one invocation: `python3 private/tmp/rr031/C_checks_rr031_seal.py` (exit 0). The command column names the operation each check performs.

| # | Check | Command (operation) | Result | Status |
|---|---|---|---|---|
| S01 | frozen subject byte-identical to what round 2 verified | `shasum -a 256` ×6 (draft + A + B + D) vs round-2 pins; `os.path.getsize` on the draft | 6 re-hashed, mismatches=none; draft bytes=70530 | PASS |
| S02 | frozen lead records unchanged | `shasum -a 256` ×13 (5 pre-repair archives, build2 pair, mental model, role-B history, sealed baseline, 3 prep files) | 13 re-hashed; mismatches=none | PASS |
| S03 | round-1 deliverables preserved | `cmp -s` ×3 pairs vs `.round1.` archives; `shasum -a 256` ×6; last-line read | 3 cmp pairs clean; 6 hashes match; last lines `VERDICT: REJECTED` | PASS |
| S04 | round-2 deliverables preserved and cross-quoted | `shasum -a 256` ×3 vs pins; last-line read; §15 string search for each pin | 3 hashes match (6688f8e1/008560b3/4d336212); md last line `VERDICT: VERIFIED`; §15 quotes all three | PASS |
| S05 | sealed baseline verifies | `shasum -a 256 -c private/tmp/rr031/LEAD.sealed-baseline.sha256` (cwd = repo root) | 8 OK, 0 FAILED, rc=0 | PASS |
| S06 | three freeze manifests verify | `shasum -a 256 -c` on engine v18, keys freeze, cheaper-ranker pools | engine=9 OK; keys=12 OK; pools=54 OK | PASS |
| S07 | four sealed returns unchanged and CP cmp-clean | `shasum -a 256` ×4; `cmp -s` ×4 vs `VS R&D CP/05_returns/rag_rl/` | 4 shas match (`df1ac693…`, `3cafac6e…`, `61e05078…`, `9e8c7388…`); cp problems=none | PASS |
| S08 | three return copies equal **each other** | `cmp -s` ×3 across the three copies; one `shasum -a 256`; one `os.path.getsize` | all clean; observed `95f09bae…`, 76,423 bytes (observation, not expectation); problems=none | PASS |
| S09 | return structure | heading scan for `## 1.`…`## 13.`; substring tests for `### 7.1/7.2/7.3` | headings 1–13 complete; §12 present; 7.4 present=False (not required — added after this verdict) | PASS |
| S10 | every §12 hex row equals the file's current hash | regex-extract 31 `| path | 64-hex |` rows; `shasum -a 256` each target vs the row | 31 hex rows checked; mismatches=none (includes `LEAD.verifications.md`, `role_A`, `role_C`, the five role outputs) | PASS |
| S11 | §12 completeness | row-path set vs a 36-row required list | 36 rows present, 36 required; missing=none — **excludes exactly C's three new seal-round files**, which the lead adds only after this verdict | PASS |
| S12 | `LEAD.verifications.md` content | string search: `## 15.`, `CHECKS: 27  PASS: 27  FAIL: 0`, C's three round-2 hashes, `VERDICT: VERIFIED`; negative search: `c5af2bd5`/`f959d857`/`d7a23dc2`/`8770a5a2`/`22ed963a` | all needles present, all five stale hashes absent; observed `c7d2e2d23d1f…` | PASS |
| S13 | `LEAD.role_A_execution_history.md` content | string search: `c57a5f087408c975`, `e08abd727042ffc2`, `13,801`, `11,624`; stale `c5af2bd5`/`f959d857`; `os.path.getsize` of both A files | needles present; byte counts equal the true sizes on disk (13,801 / 11,624); stale hashes absent; observed `80492410f68b…` | PASS |
| S14 | `LEAD.role_C_execution_history.md` content | string search: `VERIFIED`, C's three round-2 hashes, `2c8f53f6` | all present; observed `333a24e5d94a…` | PASS |
| S15 | seal script judged STRUCTURALLY (never by hash) | regex count of `=== N.` steps; marker; three destinations; `^cmp "` count; three-way `shasum`/`wc -c`; `cp` count; `STATUS.rr031.rows.txt` mentions; seal-hash quote scan across claim files; return §10 sentence vs §12 row | steps 1–9; `SEAL SEQUENCE COMPLETE` present; 3 destinations; 3 cmp + 1 three-way sha256 + 1 three-way byte count + 2 copies; rows.txt mentions=1; files quoting a seal hash=none; §10/§12 agree; observed seal hash `5eae43c0b3f9…` (observation) | PASS |
| S16 | every §12 "printed at seal" row is backed by the seal script hashing that file | extract §12 rows whose note contains `printed at seal`; search the seal script for each path | 5 rows (3 return copies, seal script, rows.txt); unbacked=none. **Forward check:** it also covers the three rows the lead will add for C's files — the final seal must hash those too | PASS |
| S17 | STATUS.log append-only | `sha256` of the first 643 lines vs the pinned value; line-count; row-shape regex on lines 644–646; rows.txt line-by-line find-in-log | 646 lines; first643=`2852ef9f…`; 3 rows shaped `YYYY-MM-DD HH:MM \| step \| text \| returned 0`; rows.txt=3 lines, all in log. The log is **not** required to end with them (a fourth row follows the re-seal) | PASS |
| S18 | five CP role copies cmp-clean | `cmp -s` ×5 vs `VS R&D CP/05_returns/rag_rl/RR-2026-12-09-031_*` | 5 clean; problems=none | PASS |
| S19 | `A_sources.json` parses and reports the bounded negative | `json.loads`; verdict/phases/`receipt_proven`/`coverage_bounds` assertions | verdict=SOURCE_MISSING; phases=4, all receipt_proven=false; coverage_bounds present | PASS |
| S20 | the four movements are legitimate | composite: §15 records the round-2 verdict; role_A's corrected hashes equal the pinned A values with true byte counts; role_C row 7; seal script's single rows.txt line backs the §12 claim; frozen pins in S01/S02 still hold; no role output moved | all five legs hold; observed `c7d2e2d2…`/`80492410…`/`333a24e5…`/`5eae43c0…`; problems=none | PASS |
| S21 | cross-references | string search for current A/B/D/draft hashes in the return; never-live hashes in return + draft; archive hashes only inside `pre-repair` paragraphs; current A pointer + stale-pointer absence in B/D | current hashes quoted; superseded absent; problems=none | PASS |
| S22 | nine-needle attribution | nine regexes over B md+json; marker-window scan (row±1 for tables, paragraph for prose) of every draft and return hit | nine needles absent from both B files=True; unmarked occurrences=none | PASS |
| S23 | commercial boundary in the return | named-bank regex; commitment-claim regex; rate/60+/all-correct regex with prohibition filter; coverage-value scan (42 needs sidecar/unadopted label or no coverage claim); training/readiness/revenue/procurement paragraph negation; trial-started regex; ranking regex | coverage values=[22, 42]; problems=none | PASS |
| S24 | disclosures and count claims | needle battery (round-1 record, round-2 record + three hashes, role-B/C attempt counts, 429s, build2 not canonical, prep files, no stray `*r2*`, B01–B15, SOURCE_MISSING, no-demo, no-role-approves-own-candidate) + `"N checks"` audit | claims=['27','15','14','15','28','15','27','15','27','27'] (27=round-2 script, 28=round-1 script, 15=role-B gates, 14=B12's "other 14"); problems=none | PASS |
| S25 | every 64-hex in the return resolves | extract all distinct hexes; resolve against a runtime-built map of current files + disclosed as-of values + labelled historical values | 50 distinct hexes: 44 current-on-disk, 3 as-of, 3 historical; unresolved=none | PASS |
| S26 | coverage CSV reproduces | `csv.reader`; TOTAL row vs `[22, 29, 53, 156]`; return's coverage figures + sidecar labelling | TOTAL=[22,29,53,156] sum=260 companies=13; problems=none | PASS |
| S27 | B pair integrity | `json.loads`; 15 ids B01–B15; six fields each; `check_count`; regex parse of the 15 md gate rows vs JSON predicate/pass/stop cells | n=15; ids in order; missing fields=none; table drift=none | PASS |
| S28 | B/D pointer-only vs pre-repair | `difflib` opcodes; hex-stripped comparison of every changed line | B md 2 changed lines; B json 4; D 14; non-pointer changes=none | PASS |
| S29 | A-side repairs D1/D2/D3/D6 + repair-1 | absolute-phrase greps; bounded-phrase + three unswept bounds; as-of stamps vs draft sentences; directory recount; figure-line pointer test | absolute phrases=none; bounded=True; bounds=True; verdict=SOURCE_MISSING; top-level recount=22; figure lines=1 all pointered; repair-1=True | PASS |
| S30 | B-side D5 + repair-2 + no trial claim + no stray r2 | greps on role-B history, draft, return; §10 sentence vs §12 row; trial-claim regex; `glob *r2*` | repair-2=True; D5=True; draft trial claims ok=True; stray=none; nine unmarked=none | PASS |

**Totals: 30 checks — 30 PASS, 0 FAIL.**

A first run reported 3 FAILs; each was triaged against disk before issuance and found to be a defect in the reviewer's own check logic, not in the packet: (a) S15 counted only `cmp "$SRC"` lines and so missed the third comparison `cmp "$EXP" "$CP"` — the script does perform all three pairwise cmps (lines 23–25); (b) S23 demanded the literal word `sidecar` in the same row as every `42/260`, which is stricter than the rule: line 436 is the D6 defect-history row (it points at the figures and makes no coverage claim) and line 600 reads "Production stays 22/260 in force with 42/260 unadopted" — both correct, and file-level sidecar labelling is asserted in S26; (c) S25 did not resolve the three hashes the return quotes for the moved lead records, because those files are deliberately unpinned — the fix resolves them against the disk as observed at run time (a runtime observation, not an expected value). Each fix was made to the check script only; no packet file was touched. Re-run: green.

## 3. The four post-verdict movements — adjudicated

The lead's re-run of round 2 went red for one reason: C's round-2 verdict changed four lead-owned files. Judged on the movement itself:

| File | What changed | Why it is legitimate | What would have made it a defect |
|---|---|---|---|
| `LEAD.verifications.md` | §15 added after §14 | It records this review chain: `CHECKS: 27  PASS: 27  FAIL: 0`, C's three round-2 hashes, `VERDICT: VERIFIED` (S12) | recording a different verdict, quoting different hashes, or carrying any of the five stale hashes (`c5af2bd5`, `f959d857`, `d7a23dc2`, `8770a5a2`, `22ed963a` — all absent) |
| `LEAD.role_A_execution_history.md` | the two A-pointer cells corrected | They now carry the **pinned** canonical values `c57a5f08…`/`e08abd72…` with byte counts 13,801/11,624 that equal the true sizes of the frozen A files (S13, S20) — this is the correction round 2 required, not a new claim | byte counts that did not match disk, stale `c5af2bd5`/`f959d857` still present (absent), or a pointer to a hash that is not the pinned one |
| `LEAD.role_C_execution_history.md` | row 7 added | records the round-2 `VERIFIED` verdict, C's three file hashes and the cancelled-session row `2c8f53f6` (S14) | a verdict row that disagreed with `C_review_repair.md`'s last line (it does not) |
| `private/tmp/rr031_seal.sh` | one added line (line 71, the `STATUS.rr031.rows.txt` hash) | the return's §12 claims that file's hash is "printed at seal", so the seal script must hash it; exactly one mention remains, the 9-step structure, 3 cmp + three-way sha256 + three-way byte count are intact, and `SEAL SEQUENCE COMPLETE` still terminates it (S15, S16) | a second rows.txt mention, a lost step, a lost comparison, or any claim file quoting a seal-script hash (none do) |

**No subject byte and no role output moved:** the frozen pins in S01/S02 all hold, the five role outputs hash to their round-2 values (S20), the pre-repair archives are untouched (S02), and round-1/round-2 C files are byte-identical to their records (S03/S04). The movement is confined to lead-owned records recording what had already happened, plus the one seal-script line its own §12 claim requires. **No new inconsistency exists** — every cross-reference the movement touches (§15 ↔ `C_review_repair.md`, role_A ↔ pinned A hashes, role_C ↔ the verdict, §12 ↔ seal script) resolves to the same values.

## 4. What the fill after this verdict must do (and what this review already allows)

The lead holds edits pending this verdict. Everything below is anticipated by the script — re-run it after the fill; it should stay `CHECKS: 30  PASS: 30  FAIL: 0`, exit 0:

1. **Add `### 7.4` to the return.** S09 records its presence but does not require it; it will simply read `present=True` afterwards.
2. **Add three §12 rows for C's three seal-round files** (`C_checks_rr031_seal.py`, `C_review_seal.md`, `C_review_seal.json`). S11 excludes exactly those three from its required list (it says so in the check text) — they are not required now, and their absence is not a defect. If the new rows say *"its own hash is printed at seal"*, **S16 requires the seal script to actually hash those three files at the final seal** — the precedent is line 71 (the `rows.txt` line added for the same reason) and the `6b` loop over round-2 files. If the rows instead carry the hex directly, S10 checks it against disk (these three files do not change after this verdict).
3. **Re-seal.** The return's hash and byte count will change; S08 recomputes the three copies' mutual cmp, sha256 and byte count on every run and never pins them, and S25 re-hashes its known-file map at run time. The observed `95f09bae…` in this document is a pre-fill observation, not an expectation.
4. **Append the fourth STATUS.log row.** S17 requires ≥646 lines, the first 643 lines pinned, and lines 644–646 intact with their shape; it does **not** require the log to end with the three RR031 rows.
5. **Leave the frozen set and both C rounds untouched.** S01/S02/S03/S04 pin them by hash; any movement there is a defect, not an anticipation.
6. **No file may quote a seal-script hash.** S15 scans the return, the draft, A/B/D, the three lead histories, `LEAD.mental_model.md`, `STATUS.log` and `STATUS.rr031.rows.txt` for the current and historical seal-script values; the §12 seal row must stay hex-free and the §10 sentence must keep reading "its own hash is printed at seal".

## 5. Rejection conditions — adjudicated explicitly

| Id | Condition | Triggered | Evidence |
|---|---|---|---|
| R1 | circular model-graded self-approval | **NOT triggered** | the return's §7 states "No role approves its own candidate: C did not write A, B or D"; this review is C's own implementation (`C_checks_rr031_seal.py`); §15 records the prior independent verdict; S12/S24 |
| R2 | tuning/threshold selection on bank test set | **NOT triggered** | no bank test set exists in the packet; B01–B15 encode no threshold tuned on bank data (S27); boundary scan clean (S23) |
| R3 | unsupported client readiness | **NOT triggered** | commitment-claim regex over the return = 0 hits; "unnamed large bank", "no demo has been scheduled", no readiness/revenue/price/date/procurement claim (S23) |
| R4 | exploratory ideas presented as validated methods | **NOT triggered** | phase content stays exploratory/unranked/unvalidated; nothing ranked, no top-three (S23); `SOURCE_MISSING` verdict intact (S19) |
| R5 | a number without a local evidence pointer / over-measured claim | **NOT triggered** | every 64-hex in the return resolves (S25); coverage figures reproduce from the CSV (S26); A figure lines carry inline pointers (S29); no rate/percentage/60+/all-correct claim outside a prohibition (S23) |
| R6 | overclaimed negative / omitted unswept bounds | **NOT triggered** | D1's bounded negative holds: absolute phrases = 0, three unswept bounds stated, coverage basis in A (S29) |
| I1 | internal inconsistency between draft and role output (clause beyond the six) | **NOT triggered** | cross-references resolve to current hashes (S21); B pair cell-identical (S27); B/D pointer-only vs pre-repair (S28); role_A's corrected values equal the pinned A hashes (S13/S20); nine-needle attribution consistent (S22); disclosures and counts consistent (S24); §12 hex rows equal disk (S10) |

## 6. Defects

**None.** No defect is open on the bytes under review, and the post-verdict movement introduced none (§3). `defects[]` in the accompanying JSON is empty.

## 7. Adjudicated non-defects (recorded so they are not re-litigated)

1. **A's as-of CP-memo stamps** (`56150b7b…` @ 02:13:59, `22c224cd…` @ 02:33:46, `f29ce8a6…` @ 05:39:46 with "the CP lane is live, so re-hash before quoting"): disclosed as-of form, endorsed by L1 — a point-in-time value with its measurement time is the required disclosure, not a defect (S25 as-of allowlist).
2. **`Reliance` in the return** (e.g. line 291 "must not be read across to the bank", line 84's 11-PDF demo folder): sealed RR-027/RR-029 evidence from an earlier, explicitly bounded engagement — not a bank client, and the bounding sentence is present (S23).
3. **`Vinay` named as the reviewer's namer** (11 mentions): the anti-circularity rule requires the reviewer to be named by someone other than the builder; naming him is the mechanism, accepted in rounds 1–2 and unchanged here.
4. **`60+` / `all-correct` mentions**: they occur only inside prohibitions (lines 59–60, 189, 563, 569) — the rule forbidding such figures, not a figure claim (S23).
5. **Historical hashes in the return** (`53cffd03…` the cancelled re-review session's input, `6a24086a…` role D as written before the lead's disclosed edit, `d2d30827…` the superseded meeting-json value): each is explicitly labelled as historical or superseded (S25).
6. **Pre-repair archive hashes** (`d880aeca…`, `8d999ef5…`): they appear only inside paragraphs that say "pre-repair" (S21).
7. **Build2 files** (`A_sources.build2.*`): disclosed process facts, not canonical, not reviewed as deliverables (S24).
8. **The seal script's observed hash differs from round 2's recorded `973a6b1282f6…`:** the script legitimately gained line 71 after round 2 (§3); no claim file quotes any seal hash (S15), and the §12 row stays hex-free.
9. **The return's §7.3 quotes the old phrase "with its sha256" while describing defect D8:** a defect record quoting the wording it removed, not a live claim; the operative §10 sentence and the §12 row agree (S15).

## 8. Observations at seal time (recorded, never pinned)

- Return (three byte-identical copies): sha256 `95f09bae2e40fe569f293b63e89c982737fa574f28dd2b68f46f66d06c7d10d5`, 76,423 bytes — pre-fill; changes at the re-seal.
- Seal script `private/tmp/rr031_seal.sh`: sha256 `5eae43c0b3f9f7659a12de9e238a0665fdb4f536620d24e6ab7ef65bbdd6781a` — will change if the final seal adds the hash lines for C's three files (§4.2); judged structurally, never by hash.
- `STATUS.log`: 646 lines, first 643 pinned at `2852ef9f…`, RR031 rows at 644–646.

## 9. Verdict

The frozen subject and every frozen record are byte-identical to what round 2 verified; round-1 and round-2 deliverables are byte-identical to their records; the four post-verdict movements are legitimate, content-verified and introduce no inconsistency; the seal script is structurally correct and backed by every "printed at seal" claim; STATUS.log is append-only; the return's 13 sections, §12 table, cross-references, disclosures, boundary rules and every one of its 50 hashes resolve; and none of R1–R6 or I1 is triggered. No defect exists on these bytes.

VERDICT: VERIFIED
