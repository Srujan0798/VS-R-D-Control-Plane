# Autonomous project-L1 supervision protocol — 2026-12-15

Purpose: prevent provider/session/token failure in the main L2 conversation from stopping project execution. Scheduled project-L1 runs own inspection and recovery; L2 remains integration/verification authority, not a single point of execution failure.

## Every scheduled L1 run must

1. Read the current packet, latest project checkpoint and actual artifact inventory. Do not start from summaries or restart completed work.
2. Inspect current L0/worker state and remote/local process evidence before creating anything. A provider error is not proof that a remote process stopped. Never duplicate a healthy worker, boss, GPU run, hosting service or candidate writer.
3. Resume from the last verified checkpoint using a live provider. Replace only the failed role. Preserve all prior artifacts, hashes and failed outputs.
4. Give L0 a narrow next execution task with exact inputs, outputs, acceptance checks and privacy/resource boundaries. L1 supervises and reviews; L0 executes. Do not turn L1 into another unbounded coding loop.
5. Resolve safe pending permissions within the assigned packet where the tools allow. Never bypass patient/privacy, external-send, deletion, public-deployment or owner gates. If a permission is outside scope, record it precisely instead of waiting silently.
6. Require actual files, command output, hashes and independent verification before acceptance. A run log, agent claim or MD report alone is not completion.
7. Before ending, write a short project-local checkpoint under `_autonomy/` with: inspected evidence, files/hashes changed, exact worker IDs/processes, completed gate, remaining gate, next action and any pending permission. Do not rewrite CP canonical state; L2 integrates verified checkpoints.
8. Continue the highest-value unfinished gate. Do not create research/document loops, new variants, or agents for a count.

## Hard boundaries

- RAG-RL and Vault Vision remain stopped.
- No agent messages Vinay or Nilesh; no external send.
- G-PHI closed: no patient audio/transcript/ASR text to hosted providers. Medical receives paths, counts, hashes and aggregate evidence only.
- No `rm`, no `git push`, no public service exposure, no touching Nilesh/shared processes, no unsupported completion/accuracy/anonymization claim.
- Theme B service on 127.0.0.1:8101 stays alive/read-only/CPU-only.
- Stop candidate writers before independent review. Original sources and rejected candidates remain preserved.
