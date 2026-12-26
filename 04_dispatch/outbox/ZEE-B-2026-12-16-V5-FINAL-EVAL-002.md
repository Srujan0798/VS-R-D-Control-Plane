# Dispatch Packet — ZEE-B-2026-12-16-V5-FINAL-EVAL-002

- **Parent task:** ZEE-B-2026-12-15-NEXT-STAGE-001
- **Created:** 2026-12-15T20:57:33Z (2026-12-16 02:27 IST)
- **Target:** ZEE Theme B L0 `b877fd25-0622-4930-8389-fff64975eda6`
- **From:** L2-direct restarted Theme B L1 `86136f54-b8aa-4f2b-a4f7-1c1db6f41876`
- **Classification:** ASSIGNMENT / final evaluation and bounded release decision
- **Priority:** P0, overnight continuation
- **Deadline:** none stated
- **Delivery status:** ready
- **Confidence:** high for current L2 instruction and locally reproduced schema/hash validation; medium for generalization because the set is small and v4-derived

## Source evidence

1. Latest L2 continuation message `d31bf114-7b75-492a-9f65-ee8f7b978487`: validated `ground_truth_v5/`; complete one final evaluation and release decision; disk/no-download restrictions active.
2. `ground_truth_v5/private_holdout_silver_final_v5.json`, SHA256 `1ed77939c8eed7fe377f0dceba959280f588da41c4e30850d6ddc4e3782f2a25`.
3. `ground_truth_v5/final_holdout_freeze_manifest_v5.json`, SHA256 `22e356c9ce18510646524f5b76443da052fd0e4109ce08c2b91624be4995016a`.
4. L1 command `python3 video_finder/next_stage/ground_truth_v5/validate_final_holdout_v5.py` exited 0: PASS, 7 cases, 0 errors, 0 warnings. Evidence `l1_review/v5_pre_release_validation.json`, SHA256 `2bcba77ae33e8b09cf272b5bb71717f7c502c5d4df46af1cee748e3c1dc2dd0b`.
5. Independent frozen-method verdict `hosting_verification/method_review/VERDICT.json`, SHA256 `e55cb36eed2337fa37f419c607340136e23c9d31378023474cb4fe9a0b377c74`: PASS; 14/14 validator, 16/16 static, 7/7 external.
6. Binding protocol addendum `FINAL_EVALUATION_PROTOCOL_V5_ADDENDUM.md`, SHA256 `662c14c354a176d903f4fd1c70ae6be51e6c80334d246d4c73e8ecf884d83031`.

## Roster correction and recovery

- Supplied handoff labels are swapped: `ea3e7f56-36c2-400e-b9fc-23ce296b2af4` is **W4R2 Independent Final Verify**; `84d721ea-31f5-4a22-a009-df9a7c49a44b` is **W2R5 New Untouched Holdout**. Actual release-integrity W2R4 is `de956ffb-fa64-49db-bfcb-859cf480680f`.
- L0 and these workers were archived during the cascade close. Resume preserved sessions/artifacts if the runtime permits; do not create duplicate lanes or rerun completed work.
- W2R5 has no further authoring/evaluation task under this packet.

## Precise task

1. L0 reads the v5 addendum and validates the complete pre-release gate without executing the holdout.
2. L0 resumes/assigns W4R2 as sole evaluator and W2R4 as independent integrity verifier. Worker reporting remains Worker → L0 → L1.
3. L0 verifies v5 output/log/attestation targets are absent, remote execution code equals the frozen pins, local unauthorized method drift is excluded, accepted caches/index/service are healthy, and offline/immutable conditions hold.
4. L0 explicitly releases exactly `ground_truth_v5/private_holdout_silver_final_v5.json` at the hash above to W4R2 for **one** frozen-method evaluation under the addendum.
5. W4R2 preserves exact command, attestation, raw logs/output, exit code, hashes and pre/post integrity evidence in a new `hosting_verification/final_holdout_v5/` directory. Any failure ends the attempt; no retry or repair.
6. W2R4 independently recomputes literal metrics from saved rank vectors and verifies exactly-once execution, schema/ranks, hashes, model provenance, index/sidecars/service and no local-drift execution.
7. L0 integrates the measured outcome and returns artifact-backed evidence plus the addendum's pre-registered GO/NO-GO result to L1. L1 independently checks decisive artifacts and issues the final bounded release decision to L2.

## Acceptance criteria

- Exactly one v5 opening attestation and one frozen-method invocation; no second run regardless of success/failure.
- Frozen method `d5c5d0e145264ad9173dc482ea83668f1ca2acdaa92247143bdf55184e5a6e6b`; config `f5ed42593613789442d0413acdf5bed2bc4fc31b8801b6e6c03ee5d54d9ac948`; evaluator `f19901a95b471d46087a73a065e0a16eeec7fa887025332f82faf88798a9468e`; index `d6b0aa45c75ad764acff36e2841cb19573c46d0e749c1a1b83dece7aae8a6313`.
- Offline CPU-only, accepted caches, immutable SQLite; no downloads/install/model pull/GPU/reindex/restart/external send.
- Complete seven-case baseline/method rank output and literal Top1/Hit@5/MRR@5 plus Hit@10/MRR@10, or a preserved single-run failure with no invented metrics.
- Independent W2R4 PASS for integrity and metric recomputation before any GO.
- Release rule is applied exactly as pre-registered in the v5 addendum; accepted demo/baseline remains unchanged.
- Result is labeled v4-derived normalized exploratory evidence, not independent/new holdout or production proof.

## Dependencies

- Availability of preserved L0/W4R2/W2R5 sessions or an explicitly reported runtime recovery blocker.
- Existing VaultStack remote scratch, accepted offline model caches and healthy loopback service.
- No Theme A dependency; no Nilesh search/GPU call.

## Excluded scope

- Method/evaluator/config/holdout/manifest edits; use of quarantined local `allow_visual_ocr` drift.
- Further v5 authoring, v4 reruns, tuning, retuning, calibration, model selection, extra evaluation attempts or metric cherry-picking.
- Accepted-service/code/index changes, production deployment, external communication, downloads, installs, deletion, `rm`, git push, public bind/tunnel.
- Strong statistical/generalization/production/independent-human-GT claims.

## Return requirements

Report task ID, run state, exact artifact paths and SHA256 values, invocation count, validation/reproduction commands and exit codes, primary/diagnostic metrics or exact failure, integrity/service state, limitations, failures/recovery, and the pre-registered release result. Do not claim completion from prose or logs alone.
