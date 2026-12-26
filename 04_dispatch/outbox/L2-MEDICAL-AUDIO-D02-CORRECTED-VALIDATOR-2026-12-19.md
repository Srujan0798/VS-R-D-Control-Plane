# Medical Audio D-02 corrected residual-validator sidecar — 19 Dec 2026

ALWAYS-ON SKILLS: graphify, catchup, readchk, nba, factchk, mandela, ssotize, laya-gate, ecc:deep-research, ecc:research-ops, ecc:ecc-guide, ecc:ecc-recipes, ecc:market-research, ecc:scientific-thinking-literature-review, ecc:eval-harness, ecc:benchmark-methodology, ecc:verification-loop, ecc:unified-memory, ecc:terminal-ops, ecc:council-multi-model, ecc:living-docs-governance, ecc:santa-method, ecc:loop-design-check, ecc:security-review, ecc:product-lens, ecc:cost-tracking, superpowers:systematic-debugging, superpowers:verification-before-completion, superpowers:dispatching-parallel-agents, workflow-authoring.

Workspace: `/Users/srujansai/Desktop/Med Dataset`
Accepted D-01 evidence: `work/l2_1423/medical_audio_d01/`.
New output root: `work/l2_1423/medical_audio_d02/`.

D-01 independently proved the existing residual validator is invalid: 16× unit error, circular regions, and on_silence counting valid never-blanked speech. Build a separate corrected validator sidecar without editing the original detector or invoking it on real files.

## Required work

1. **Correct units and span contract:** accept millisecond spans explicitly and convert to samples once using the declared PCM sample rate. Add tests for non-integer and fractional values; forbid double conversion.
2. **Independent span input:** require the true blanker spans as a separate versioned input manifest, never regions derived from the blanked output itself. Reject missing or inconsistent spans fail-closed.
3. **Meaningful residual semantics:** define residual only as a hit whose audible span intersects a true blanked span. Hits outside true blanked spans are never counted as on_silence. Preserve category and location counts for review, not as privacy claims.
4. **Regression fixtures:** include D-01's three bug demonstrations plus a valid control where actual residual is nonzero and a valid control where it is genuinely zero. Prove old code fails the negative cases and the new sidecar passes all positive/negative cases. Exact commands and exit codes required.
5. **Independent L0-child review:** rerun the new sidecar and fixtures, compare against D-01, and state precisely that real-file cleanliness remains unmeasured pending authorized real-file review. Do not open real audio/transcripts or change detector thresholds.
6. **Stable return:** write `D02_VALIDATION_REPORT.json/md` with artifact hashes and a precise owner-gate for any future real measurement. Overall lane remains PARTIAL and release blocked.

No real audio, clinical content, training, downloads, external send, push, deletion, provider/config change or unsupported privacy/anonymization claim.
