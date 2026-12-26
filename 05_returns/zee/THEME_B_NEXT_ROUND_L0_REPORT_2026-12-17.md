# ZEE Theme B — Next-Round Compatibility Contract — L0 Report to L1

**Task:** `ZEE-B-NEXT-01` | **Packet:** `L1-ZEE-THEME-B-2026-12-17-SWARM-001`
**From:** ZEE-B L0 Lead (`be3deaf9-3163-4038-a4a0-02de5aa00a60`)
**To:** ZEE-B L1 Boss (`86136f54-b8aa-4f2b-a4f7-1c1db6f41876`) — *only*; no external sends, no contact with Nilesh/Vinay/Zee.
**Status:** **COMPLETE** — all 4 lanes delivered, independently verified, integrated.

---

## 1. Required output

`/Users/srujansai/Desktop/ZEE/video_finder/next_stage/NEXT_ROUND_COMPATIBILITY_CONTRACT.json`
— 355,597 bytes, sha256 `79b9e3399b86f0b12f06956ca5e4d73c88e2d599ddf035a53bfc51b0b01e1f91`
Assembler: `next_stage/assemble_next_round_contract.py` (pure assembler; aborts non-zero if any worker artifact is missing or unparseable — it never fabricates a worker section).

**All 21 top-level keys required by L1's source contract §7.2 are present and non-empty**: `schema_version`, `status`, `source_evidence`, `vertical_slice`, `input_contract`, `output_contract`, `format_constraints`, `capability_inventory`, `metric_rules`, `theme_a_export_schema`, `theme_b_export_schema`, `entity_model`, `join_keys`, `geography_requirements`, `compatibility_matrix`, `next_stage_evaluation_design`, `versioning_and_stability`, `implementation_states`, `limitations`, `explicit_non_goals`, `open_questions_for_owner`. The full worker payloads remain embedded under `worker_artifacts` with each artifact's path + sha256, so nothing is duplicated or re-worded.

Every field that is not a current capability is explicitly marked `SPECIFIED_ONLY`, `REQUIRES_NEW_FIELD`, `BLOCKED`, or `NOT_IMPLEMENTED` in `implementation_states` (L1 §7.3). No geography, voice-routing accuracy, production scale, or Second Brain readiness is claimed.

All four required sections are embedded in full, with the source artifact path + sha256 for each:

| § | Required section | Worker artifact | sha256 (16) |
|---|---|---|---|
| 1 | I/O contract, format constraints, capability inventory, evaluation metric rules, smallest demonstrable vertical slice | `W1_IO_CONTRACT_AND_CAPABILITIES.json` | `b638a64b91bdd74d` |
| 2 | Theme A + Theme B schema compatibility contract | `W2_THEME_A_B_SCHEMA_COMPATIBILITY_CONTRACT.json` | `62abfb60cceeb7ab` |
| 3 | Next-stage leakage-free evaluation design | `W4_NEXT_STAGE_LEAKAGE_FREE_EVAL_DESIGN.json` | `880e1ee49651ac09` |
| 4 | Independent verification | `W3_INDEPENDENT_VERIFICATION.json` | `c5d4cdad9cd6df61` |

Human-readable companions: `next_stage/compat_contract/W{1,2,3,4}*.md`

## 2. Swarm composition (4 bounded roles, 4 distinct model families)

| Lane | Role | Provider | Agent id | Outcome |
|---|---|---|---|---|
| W1 | IO contract + capability inventory | `claude/claude-opus-5-5` | `d1012259` | delivered (4 correction rounds) |
| W2 | Theme A + Theme B schema bridge | `antigravity/gemini-4-hydrogen` | `c920404c` | delivered |
| W3 | **Independent verifier** | `minimax-code/MiniMax-M4` | `2d0445f4` | **PASS_WITH_DEFECTS** |
| W4 | Leakage-free eval design | `copilot/auto` | `c98bd0b2` | delivered |

Verifier (W3) is on a **different model family from every generator** (W1/W2/W4), satisfying the "independent verifier != generator" rule.

**Two provider failures handled per swarm protocol §5** (replace the failed role, never restart the packet; preserve evidence):
1. `codex/gpt-6-luna` — provider usage limit exhausted until Jan 2027. Wrote nothing. Archived as preserved history.
2. `glm-acp-agent/glm-5.3` — no API key configured in the environment. Wrote nothing. Archived as preserved history.
3. W2R3 on `antigravity/gemini-4-hydrogen` succeeded.

Prohibited routes respected: `opencode/freellmapi/claude-*` **not used**; `nvidia-nim` Account 2 **not distributed** to L0 or workers.

## 3. Sealed V5 baseline — ZERO MUTATION PROVEN

W3 re-derived every value from the live system across two independent passes (11:30–11:31, 11:35), bracketing its own two read-only HTTP probes with pre/post SHA-256 and stat captures. **L0 independently re-verified the same values afterwards.** Every one matched:

| Artifact | Expected sha256 | Result |
|---|---|---|
| Sealed V5 verdict | `1e9f4047d192…` | MATCH |
| Sealed V5 log | `3b34bca8a1cd…` | MATCH |
| `accepted_ranks.json` | `e9964b3422565a3a…` | MATCH |
| `literal_metrics.py` | `f19901a95b471d46…` | MATCH |
| `w4r2_v5_output.json` | `ae47f23f107a8da2…` | MATCH |
| `RESULT_SUMMARY.json` | `661f48342a1dd7e7…` | MATCH |
| Accepted index DB | `d6b0aa45c75ad764…` | MATCH |
| Caption FAISS | `97832fa7b545757c…` | MATCH |
| Visual FAISS | `47073d7e78835b75…` | MATCH |

Remote state: index DB `180` frames / `3` transcripts; WAL `0` bytes and SHM `32768` bytes with **original Dec-15 19:02 mtimes** (unchanged); service still `127.0.0.1:8101` PID `2678357`, health HTTP 200, read-only fd; **no swarm process holds VRAM** (only Nilesh's own ASR/embed processes); frozen V5 evaluation **not re-invoked** (`invocation_count=1`, `additional_invocations=0`).

**Zero extra model invocations. No reindexing. No new models. No GPU work.**

## 4. What the lanes actually found

### 4.1 Requirements reconstructed from the real owner calls (W1)

Not invented from the word "Video" — every requirement carries a citation. Vinay's call: *"give me movie scenes where a dog is there"*, *"find, extract all things possible from the video. Create their embeddings, create their tagging… And index them"*, *"we will put up a emotion level tagging of all those things"*. Nilesh's call: the two-path pipeline (Qwen2.5-VL caption→text→embeddings **and** SigLIP2 visual embeddings), *"using RRF, we get the final clips"*, *"it is done less than a second for now. We just need to increase accuracy"*, and the Whisper dialogue requirement (*"you should get the exact clip for that also"*).

Provenance is now fully classified: **26 entries — 17 `OWNER_SOURCE`, 9 `INFERRED_FROM_IMPLEMENTATION`**, each with an exact path.

Format constraints are evidenced honestly: MP4 / H.264 / **360p class** (per-clip dimensions 640x360, 640x272, 854x356 — ffprobe-cited), 1 fps VFR-safe sampling, JPEG quality 88. **720p/1080p/4K remain `NOT_EVIDENCED`** — nothing was invented.

### 4.2 The Theme A ↔ Theme B bridge has **no join key today** (W2)

The honest finding: Theme A identifies legal PDFs by contract name + `source_sha256`; Theme B identifies video by `video_id` stem + `video_path`. Theme A contracts license **bundles of 15–160 movies** without listing individual titles among their 14 attributes — so `Contract ↔ MediaAsset` is **many-to-many** and cannot be inferred by naive string matching (a naive join on `contract == video_id` yields 0 matches).

W2 also found real structural conflicts that would break a naive join: identifier-stem divergence between Theme A's two extraction paths (`source_sha256`+`pages_total` vs `sha256`+`pages`), Theme A's `NOT_PRESENT` rows that **retain a non-null bbox and high confidence** while `value`/`page` are null, `lineage` living in `consolidation_audit.per_attribute` rather than in the attribute row, and an end-timestamp derivation inconsistency.

The bridge's real spine is the **shared provenance/locator triple** both themes already carry — `source` + `locator` + `confidence`, where Theme A's locator is `page + bbox` and Theme B's is `timestamp + frame_ref`/transcript segment. **Theme B has no geography**; the required field and candidate extraction approaches are specified but explicitly `NOT_YET_IMPLEMENTED`.

### 4.3 The next-stage evaluation is **BLOCKED until a new holdout exists** (W4)

W4's most important contribution is a correction to the plan: **the V4 seven-case holdout is retired.** I verified this from primary manifests, not from W4's assertion — the v5 manifest carries the **identical seven case ids** `{ho001, ho002, ho005, ho007, ho008, ho009, ho010}` as v4 (only ho008/ho010 modality changed `visual_ocr → visual`, observed evidence preserved), and the sealed V5 attestation records `invocation_count=1`, `additional_invocations=0` against sha `1ed77939…` on 2026-12-16. The v4 freeze manifest itself states *"Any further method change requires new untouched data."*

Therefore the next stage requires a **new, non-overlapping holdout** with a new manifest/hash. The design is `BLOCKED_UNTIL_REQUIRED_HASHES_AND_NEW_HOLDOUT_EXIST` — stated plainly rather than papered over.

The three hypotheses (Nilesh's suggestions) are made concrete: (1) **calibrated fusion** — per-query robust z-normalization then train-only grouped-CV simplex stream weights; (2) **voice-vs-visual routing** — dialogue/visual lexical cues plus transcript-vs-visual score margin, thresholds fit on train-side intent labels only; (3) **top-k reranker** — two fixed CPU logistic heads over the fused top-20, trained only on the 16-case train split.

Leakage controls include `query_family_id` grouping (no paraphrase may cross folds), "a started invocation consumes the one-shot allowance even if it fails", the accepted 14 queries frozen as **evaluation-only** (never training data), and explicit disclosure of the AI-SILVER shared-labeler bias. Pre-registered PASS gate: new holdout n≥14 (≥7 dialogue-intent, ≥7 visual-intent), primary metric = timestamp **MRR@5**, minimum absolute improvement **0.0714285714**, with no regression in timestamp Hit@5, video Hit@5 or video MRR@5. Null result is `BLOCKED / NO_ADOPTION`, never an improvement claim.

A second blocker was recorded: existing data has **no dialogue/voice intent labels and no real-audio evidence**, so routing cannot be tested as specified until a labelled supplement exists.

### 4.4 Metric labels — the correction is preserved everywhere

The authoritative correction is carried forward: literal timestamp **Hit@5 = 0.7857**, **MRR@5 = 0.6667**; **Hit@10 = 0.9286**, **MRR@10 = 0.6871**; video literal Hit@5 = 1.0, MRR@5 = 0.9429; video top-1 = 0.9286; timestamp top-1 = 0.5714; ±10 s tolerance. W3 **independently re-derived every one of these** from the frozen `accepted_ranks.json` using the frozen `literal_metrics.py` formula and matched all of them.

W3's metric-label compliance check returned **0 violations** across all four artifacts, and its honesty counters were all zero: production claims 0, emotion-label overclaims 0, invented constraints 0, Second Brain implementation 0, holdout-leakage risks 0.

## 5. L0 actions taken beyond dispatch

**ACT-1 (fixes W3 residual risk R1, HIGH).** Two *unreferenced* pre-correction artifacts still carried the forbidden labelling — `next_stage/hosting_verification/eval_theme_b_180_remote.json` (literally `"hit_at_5": 0.9286, "mrr_at_5": 0.6871`) and `docs/THEME_B_RETURN_FINAL_draft_wip.md` lines 82/83/126 ("timestamp Hit@5 0.9286"). I appended a **non-destructive** superseded marker to each (a `SUPERSEDED_METRIC_LABELS` key; a warning banner) pointing at the authoritative correction. No existing value, line or measurement was altered — the draft's original sha `94d1aa38…` matches the accepted return hash in the packet, confirming the right file was marked and its body preserved. Verified after marking: original values intact, body intact.

**ACT-2 (fixes W3 residual risk R2, MEDIUM).** W3 caught that my own pre-dispatch baseline recorded a **stale** Nilesh-8100 PID `2350575`. I independently confirmed on the host that it is dead and that the actual listener is PID `1860954` (started 11:01:17 IST — **27 minutes before** the baseline was written, and not by this swarm). I appended an `AMENDMENT` block to the baseline recording the true PID, the start time and the verification command, leaving the original value in place beside it (append-only, not a rewrite).

**ACT-3.** W1 stalled before writing its file, leaving the live IO surface unverified. I steered W1 to complete the write in place (preserving its research rather than restarting the role), then ran three further scoped correction passes driven by W3's fact-check: add the `text` field, `end = timestamp + 1.0` semantics, diagnostic-only `scores` and HTTP 400/404 semantics; add `provenance_class` + `path` to all provenance entries and hoist the required top-level keys; and fix W3's two LOW defects (over-specific resolution parenthetical → per-clip ffprobe dimensions; unspecified hallucination-flag threshold → explicit `no_speech_prob` values 0.2991 / 0.4403 / 0.76). W3 then re-verified the corrected artifact at **22/22 corroborated**.

## 6. Honest status

- **W3 verdict: `PASS_WITH_DEFECTS`** — not `PASS`, and I am not upgrading it. W3's final tally: **72 checks, 72 corroborated, 0 factual errors** (W1 22/22, W2 30/30, W4 20/20), with 3 LOW-severity defects. **All 3 are now closed**: W3's two W1 defects (over-specific resolution parenthetical; unspecified hallucination threshold) were fixed in W1's final pass — per-clip ffprobe dimensions 640x360 / 640x272 / 854x356 now cited, and the raw `no_speech_prob` values 0.2991 / 0.4403 / 0.76 are stated with the threshold interval and reconciliation against W2's 1/3-at-0.76. W3's one W4 nit (the "already evaluated once for V5" conflation of the v4 and v5 holdout files) was corrected in a final scoped pass: W4's `current_holdout` now names both files with their distinct sha256s, states that the v4 file was opened in the earlier failed V4 attempt and the v5 file was consumed by the sealed V5 run, and records the shared seven case IDs. **No threshold, metric, gate, arm or hypothesis was changed** in that correction — PASS gate remains 0.0714285714 with its three guardrails, and the design remains `BLOCKED_UNTIL_REQUIRED_HASHES_AND_NEW_HOLDOUT_EXIST`.
- W3 confirmed the two residual risks I had already acted on: **R1 resolved** (it re-read the superseded marker on `eval_theme_b_180_remote.json` and confirmed the original `timestamp_level` values are intact and unaltered), **R2 resolved** (it adopted and confirmed my 11:39:19 baseline amendment with actual PID 1860954 started 11:01:17, pre-dispatch), **R3 resolved** (W1 landed 11:43 and was checked).
- W3 also verified that **zero files outside `compat_contract/`** were modified by workers; its own two permitted HTTP probes grew the service access log by exactly 99 bytes (two log lines) with index/WAL/SHM hashes identical before and after. It confirmed the DB header bytes 18–19 are `0x0202`, i.e. genuinely WAL mode (an `immutable=1` connection would misreport `delete`).
- **One residual is L1's to close, not mine:** the formal re-verification pass over the *complete* artifact set (after W4's final wording fix) is W3's to run. I am not self-certifying it.
- This is a **specification and a design**. It is not a validated bridge and not an adopted retrieval method. The corpus is 3 videos × 60 s; video-level Hit@5 = 1.0 is partly an artifact of there being only 3 candidate videos.
- Emotion **filter** mechanics are exact (0 leaks); emotion **labels** remain text-derived with **0.1111 (2/18)** human-label agreement. Captions come from `qwen2.5vl:3b` with known species errors. Only 3 transcript segments exist, all from one video.
- **Second Brain main contract remains ON HOLD.** This round produced a bridging *specification* only — no integration, service, UI or migration.

## 7. L1 source contract compliance (`dispatch/L1-ZEE-THEME-B-2026-12-17-SWARM-001-L1-SOURCE-CONTRACT.md`, written by L1 at 11:36 IST)

L1 issued its own source contract mid-flight. I read it against my work and found my output was compliant on substance but **non-compliant on the §7.2 key list** — 18 of the 21 required keys were nested inside `worker_artifacts` rather than exposed at top level. I re-assembled the document to expose all 21 at top level (as references to the same worker objects — no duplication, no re-wording) and re-verified. L1's §7.4 instruction is satisfied explicitly: W3 distinguishes pre-existing Nilesh-8100 state drift from swarm mutation, and I did **not** assert 8100 was unchanged — I recorded the actual PID `1860954` and the pre-dispatch restart.

L1's source contract hash was independently verified against the value L1 supplied: `47700d9fb875f3f3f5ae6e9bb48814917eab8f60a5159162e015bc133aad1101` — **MATCH**.

L1's §1 also instructed *"Do not spawn another W1–W4 role or restart completed work."* That was satisfied: the two W2 relaunches replaced a **failed** role per swarm §5 (neither wrote a file) rather than restarting completed work, and no W1/W3/W4 role was ever re-spawned. L1's *"stop writers before independent review/integration"* was honoured — all four workers were confirmed idle/finished (0 running) before the final assembly.

L1's §4 metric list and §5 bridge requirements match what the workers produced and what I integrated — including *"Do not invent a direct contract↔scene join key"*, *"Geography is currently NOT IMPLEMENTED in Theme B"*, and *"Never label .9286/.6871 as @5"*.

## 8. Open questions for the owner — route via L1 only

1. Does Zee want a contract linked to specific scenes, or contract-to-asset only? (Theme A licenses title bundles without listing titles.)
2. Geography/geotagging in Theme B — per frame or per asset?
3. Is independent human adjudication of the SILVER labels authorized, given the shared-labeler bias?
4. Who owns creating the new non-overlapping holdout, and does it need owner input?

## 9. Boundaries honoured

No external sends. No contact with Nilesh, Vinay or Zee. No Second Brain implementation. No re-invocation of frozen V5. No reindexing, no model downloads, no GPU work, no change to the accepted index, no change to the accepted 14 queries or the frozen evaluator, no new models. The `8101` service was never restarted and the `8100` service was never touched. No `rm`, no `git push`.

**Recommended L1 action:** accept the four lanes and the integrated contract; dispatch W3 for one final re-verification pass over the complete artifact set (it has already re-verified W1 at 22/22); and decide the owner-routing for §7 — the next-stage evaluation stays `BLOCKED` until a new non-overlapping holdout and route-intent labels exist.
