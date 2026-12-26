# Route and evidence addendum — 18 Dec 2026 14:23 execution

ALWAYS-ON SKILLS: graphify, catchup, readchk, nba, factchk, mandela, ssotize, laya-gate, ecc:deep-research, ecc:research-ops, ecc:ecc-guide, ecc:ecc-recipes, ecc:market-research, ecc:scientific-thinking-literature-review, ecc:eval-harness, ecc:benchmark-methodology, ecc:verification-loop, ecc:unified-memory, ecc:terminal-ops, ecc:council-multi-model, ecc:living-docs-governance, ecc:santa-method, ecc:loop-design-check, ecc:security-review, ecc:product-lens, ecc:cost-tracking, superpowers:systematic-debugging, superpowers:verification-before-completion, superpowers:dispatching-parallel-agents, workflow-authoring.

Live failure evidence during this execution:
- Second Brain L0 `460c0251-4f29-438d-b86b-4b8742d989f8` and early workers `ef80487e-f9d3-4b35-8c29-319278da8422` / `76f459f6-1986-4004-b0f7-154177b75533` errored on `codex/gpt-6-luna`.
- Theme B L0 `c2c9b926-8f2a-464a-a1a8-06f081ec3e80` errored on the same route.
- Medical Cell's Groq route failed on 8k TPM; Medical Audio's Cloudflare route timed out. Both L1s were failed over without changing their packets.

Do not assign new L0/worker roles to any Codex route. `codex/gpt-6-luna` failed in Second Brain and Theme B; mediaCell L0 `9e4a7e51` then failed on `codex/gpt-4-turbo` with the same account usage-limit family. Treat the whole Codex family as unavailable until a fresh route-specific inference probe passes. Preserve failed roles and checkpoints; replace only the failed role on a working non-nvidia-nim route. Do not use MiniMax-M4 while its plan has no active subscription. Do not change provider configuration.

Additional live failure evidence: Second Brain Claude L0 `52dda151-7bdc-4e9f-963c-f0ed3ecffcbf` and corrected Claude L0 `d4e49433-18c6-45c7-8f59-6ea6c68ed76a` both errored with `ECONNREFUSED` / Claude `unrecognized_model: auto`; Theme B also hit Claude connection refusal before recovery. Do not assign new critical roles to `claude/claude-sonnet-5-5` until a fresh route probe passes. Use a working OpenCode route instead; provider `available` alone is not a successful inference probe.

Copilot monthly-quota evidence: Theme B L1 `668388cd-7239-4744-8c11-a4093ae1916a` and Second Brain replacement L1 `6d695b4e-4f84-4451-827d-39ad45cfd10b` both returned `You have exceeded your monthly quota`. Their accepted prior disk artifacts remain evidence, but new Copilot turns are not a working continuation route. Do not create new L0/worker roles on Copilot until a fresh successful probe. Recover each affected role individually on a proven OpenCode route without rerunning accepted work or duplicating healthy agents.

Evidence correction:
- A prose list of worker names is not a live roster. Returns must include actual Paseo agent IDs, operational parent IDs, provider/model, status and timestamps.
- `Independent-C-Replica`, a lead-written boolean, or the same writer reviewing its own output is not independent QA. Use a separate agent/context/provider after candidate writers stop.
- Every artifact needs bytes/SHA-256 and every test needs exact command, exit code and reproducible output. ISO timestamps must include the correct timezone and must not be in the future.
- A local fallback may preserve execution, but it cannot erase failed workers or inflate the roster. Record failures honestly and recover the five real packet roles.
