# L1 Theme B Next-Stage Compatibility Contract Return

**Packet:** `L1-ZEE-THEME-B-2026-12-17-CALL-1135` / `ZEE-B-NEXT-01`
**Verification:** L1 independent, bounded, read-only
**Verdict:** **ACCEPT_WITH_DISCLOSURES — 22/24 checks PASS; two R1 documentation issues remain OPEN**
**Scope:** compatibility specification and evaluation design only. **Second Brain main contract remains ON HOLD.** No retrieval-method adoption or new evaluation is authorized.

## 1. Verified artifact

- Contract: `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/NEXT_ROUND_COMPATIBILITY_CONTRACT.json`
- Actual size: **362,556 bytes**
- Actual SHA-256: **`4f3234022837a47930e113954adc4fff6b8ceb954d1382701871b0a614b7ae3c`**
- Status in file: `COMPLETE_PENDING_L1_REVIEW`
- Required top-level sections: **21/21 present and non-empty**
- Embedded worker artifacts: **4/4 paths and declared SHA-256 values match actual files**
  - W1: `a55aaace2eff76eb3c24f39356929d39953c172749c8c7b112ab05f35e011b58`
  - W2: `62abfb60cceeb7aba3bd8378c8b9022a55e70b0f4965ea4f04a5e6e7a44f185b`
  - W3: `c5d4cdad9cd6df617c62eac7702b8b4ee61728f87a06300a83c5c0497ee9cf21`
  - W4: `2955ef8344656d45eb641840f05c636426763ca74f89ac21b10d2da90c58d503`
- L1 machine-readable verification: `/Users/srujansai/Desktop/ZEE/video_finder/next_stage/l1_review/NEXT_ROUND_L1_VERIFICATION.json`
- Verification SHA-256: **`c1724dad79286ebc8a3cf73244b87b201d318159325228cffa7b8db48bb7b7dd`**

## 2. Verified capabilities and metric discipline

The smallest demonstrable vertical slice remains the existing bounded public-clip demo: three 60-second sources, VFR-safe 1 fps sampling, **180 frames and 3 transcript segments**. It is not Zee-library or production evidence.

Verified inventory:

- `qwen2.5vl:3b` whole-frame captions; 7B rejected for empty output/VRAM pressure.
- `ViT-B-16-SigLIP2/webli`, 768-dimensional visual embeddings.
- `all-MiniLM-L6-v2`, 384-dimensional text embeddings on CPU.
- `openai-whisper-small` on CPU; only 3 transcript segments, with ASR limitations preserved.
- `j-hartmann/emotion-english-distilroberta-base`, seven text-derived emotion labels.
- SQLite + FAISS + RRF `k=60`; accepted read-only loopback service `127.0.0.1:8101`.

Independent arithmetic from `accepted_ranks.json` reproduces the authoritative values:

- Video Top1 `.9286`; literal Hit@5 `1.0`; MRR@5 `.9429`.
- Timestamp Top1 `.5714`; literal Hit@5 `.7857`; MRR@5 `.6667`.
- Timestamp Hit@10 `.9286`; MRR@10 `.6871`.

The `.9286/.6871` values are @10 only and are not relabeled @5. Per-clip dimensions are correctly distinguished as `640x360 / 640x272 / 854x356`. ASR `no_speech_prob` values `0.2991 / 0.4403 / 0.76` and threshold-dependent count semantics are explicit.

## 3. Schema compatibility verdict

- There is **no direct Contract↔MediaAsset join key** today. Theme A identifies legal PDFs by contract/source hash; Theme B identifies videos by `video_id` and path. Bundled contracts do not expose individual movie-title keys.
- The defensible bridge is the shared provenance/locator pattern: `source + locator + confidence + method + evidence`. Theme A uses page+bbox; Theme B uses timestamp/frame evidence.
- Theme A retains its 14 attributes with value/status, PDF path/hash, 1-based page, PDF-point bbox, confidence, extraction method and evidence text. `FOUND`, `NOT_PRESENT`, and `UNCERTAIN` remain distinct; `NOT_PRESENT` is not proof of legal absence.
- Theme B geography is **`REQUIRES_NEW_FIELD` and `NOT_IMPLEMENTED`**. Proposed geography/provenance and outcome-by-geography fields are specification only.
- Second Brain remains **ON HOLD**: no integration service, UI, migration, runtime activation, or readiness claim.

## 4. Next-stage evaluation readiness

W4's three hypotheses are concrete but are **ablations, not accepted improvements**: calibrated fusion, voice/visual query routing, and top-k reranking.

The design remains **BLOCKED** until:

1. A genuinely new, non-overlapping holdout with a new manifest/hash exists; and
2. Route-intent labels and suitable real-audio/dialogue evidence exist.

Preregistered requirements retained: n≥14 with ≥7 dialogue-intent and ≥7 visual-intent cases, primary timestamp MRR@5, minimum absolute improvement `.0714285714`, no regression in timestamp Hit@5 / video Hit@5 / video MRR@5, exactly one future frozen invocation. Null result means `BLOCKED / NO_ADOPTION`.

No accepted-14, V4/V5 rows, query paraphrases, model-derived pseudo-gold, or tuning on consumed data is permitted. Current visual-only data cannot validate voice routing.

## 5. Sealed V5 baseline

- Verdict SHA-256 remains **`1e9f4047d192343ace21f915274b0fd202e7a13ac29e329f341ebc6609abcf54`**.
- Verdict log SHA-256 remains `3b34bca8a1cd16f166050801824c9ac4005bd746792f344b0f5d270f901b1d28`.
- **15/15 integrity checks PASS; release decision remains `NO-GO — preserve baseline`.**
- V5 output SHA-256 remains `ae47f23f107a8da2bec66c221c4949c93687c422bceebc06b798a42d70693ea7`.
- Result summary SHA-256 remains `661f48342a1dd7e7235535858b0e3ac663bfd84abad1cd2836619fc5a8525eb1`.

No frozen V5 evaluation was rerun.

## 6. VaultStack read-only evidence

L1's read-only VaultStack checks confirm:

- Accepted DB SHA-256 `d6b0aa45c75ad764acff36e2841cb19573c46d0e749c1a1b83dece7aae8a6313` unchanged.
- Caption FAISS `97832fa7b545757c43155cc99a250d15066b1c649e23a89e9b15466a54309a0f` and visual FAISS `47073d7e78835b75255539be20f97850e38ddc8f582e8673bd90afe5970c9b72` unchanged.
- WAL size `0` and content SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` unchanged.
- SHM size `32768` and content SHA `fd4c9fda9cd3f9ae7c962b0ddf37232294d55580e1aa165aa06129b8549389eb` unchanged.
- Journal absent; service PID `2678357`, bind `127.0.0.1:8101`, read-only file descriptor preserved.

**Boundary on this claim:** SHM mtime is now `2026-12-17 11:49:45 +05:30`, not the sealed Dec-15 baseline. Therefore the evidence supports **content/size integrity only**, not strict zero-mtime mutation.

## 7. Required and unresolved disclosures

1. **MEDIUM — registry hash drift.** Current contract SHA is `4f323402…ae3c`; `04_dispatch/EXECUTION_EVIDENCE_REGISTRY.json` still expects `79b9e3399b86f0b12f06956ca5e4d73c88e2d599ddf035a53bfc51b0b01e1f91`. An authorized registry re-pin is required; L1 did not alter the registry.
2. **LOW — L0 report documentation drift.** L0's report cites older W4 hash `880e1ee…` and earlier W1 hash `b638a64b…`. The final contract correctly embeds corrected W4 `2955ef83…` and current W1 `a55aaace…`; actual files match.
3. **LOW — SHM metadata drift.** SHM content hash and size are unchanged, but its mtime changed. Strict zero-mtime mutation is not claimed.
4. **MEDIUM / OPEN — R1 supersession markers are absent on disk.** L0 claimed append-only supersession markers on `next_stage/hosting_verification/eval_theme_b_180_remote.json` and `video_finder/docs/THEME_B_RETURN_FINAL_draft_wip.md`. Direct L1 inspection found neither marker. R1 is therefore **not closed**. No repair was attempted under the read-only constraint; the original artifact values remain present and must not be used for metric naming.
5. **INFO — L0 provider error after delivery.** L0 hit a MiniMax token-plan error after producing the final artifact. No replacement was created; L1 completed verification from current evidence.

## 8. Owner-routing questions

1. Contract-to-specific-scenes versus contract-to-asset linkage?
2. Geography per frame versus per asset, and is outcome-by-geography a separate required field?
3. Is independent human adjudication of SILVER labels authorized?
4. Who owns the new non-overlapping holdout and route-intent label supplement, and is owner input required?

## 9. Final boundary and closeout

- **Bounded verdict:** the compatibility contract is accepted as a **specification/design with disclosures**, not as a validated bridge or adopted retrieval method.
- Second Brain remains ON HOLD.
- No V5 rerun, model invocation, reindex, 8101 restart/mutation, 8100 probe, external send, worker/L0 replacement, `rm`, or git push occurred.
- L0's four workers used distinct model families; independent W3 was not the generator. No `opencode/freellmapi/claude-*` route and no NVIDIA Account-2 distribution occurred.

**L1 receipt of L2 packet and watchdog recovery order acknowledged.**
