# V8 — PROVIDER RESILIENCE, EXECUTION CONTINUITY & AGENT HYGIENE

**DOMAIN:** Runtime reliability and multi-agent orchestration  
**TASK:** Provider resilience, agent recovery, routing and execution continuity  
**GOAL:** Prevent single-point failures, preserve agent continuity, and keep eligible work progressing.

## OPERATIONAL DIRECTIVE

Apply this protocol. Do not merely store it, summarize it, or acknowledge it.

On startup, L2 must load this protocol, inspect the live runtime and provider configuration, reconcile the agent registry with actual processes, and execute the recovery or maintenance actions currently required.

A configuration change is not complete until its actual state, test result, and evidence are available.

**Priority order:**
1. Prevent another orchestration-wide outage.
2. Establish an independent model/provider route.
3. Make agent recovery automatic through the hierarchy.
4. Restore reliable provider health and usage visibility.
5. Use the existing harness and swarm to accelerate work.
6. Clean only genuinely disposable agents and files.
7. Complete the Medical image/model subtask without creating a new project.

## 1. OWNER CONCERNS — UNDERSTAND THE CONSEQUENCE

### 1.1 Repeated overnight failure

The owner has repeatedly lost substantial overnight work time because the local OpenCode v2 service became unreachable.

Reported errors:

- `ECONNREFUSED 127.0.0.1:49374`
- `Cannot reach OpenCode v2 server`
- `Transport error`
- `fetch failed`
- `OpenCode server stopped accepting connections`

The reported consequence was a cascade in which multiple agents errored together.

The concern is not merely one failed localhost request. One local server, harness, model, or session must not become a single point of failure that wastes an entire unattended work period.

Do not answer this with generic recovery advice or unverified claims that agents are running. Diagnose the actual cause, create independent routes, instrument the failure, and prove that work resumes.

### 1.2 Continuity, not full restarts

A connection failure must not automatically invalidate every agent, task, or project. Preserve task state and classify the failure before taking action.

A failed connection does not prove that the worker's work is lost. A provider limit does not prove that an agent is defective. A temporary quota exhaustion is not a reason to delete a provider.

### 1.3 Reuse existing capabilities

Inspect and reuse relevant methods from Hack7, the existing harness, South and RAG-RL execution methods, skills, tools, plugins, instrumentation, and swarm workflows.

Do not leave existing capabilities idle and then take days to complete work that can be decomposed and executed in parallel.

### 1.4 Maintain a clean and truthful environment

Distinguish between permanent removal, preservation, paused agents, quota waiting, runtime failure, active execution, and verified completion.

Do not delete reusable agents or temporarily rate-limited providers. Do not retain unwanted trial clutter indefinitely.

## 2. OPENCODE MUST NOT BE A SINGLE POINT OF FAILURE

### 2.1 Diagnose the actual error

`ECONNREFUSED 127.0.0.1:49374` means the local TCP connection was refused at that address and port. It does not, by itself, establish whether the server crashed, never started, exited, bound to another port, encountered a port conflict, or experienced another local process issue.

Inspect process state, listening sockets, service logs, startup configuration, exit codes, port binding, and resource availability. Do not misclassify a local harness failure as a model-provider failure without evidence.

### 2.2 Remove the single-harness dependency

Maintain independently testable layers:

1. **Orchestration layer:** L2/L1/L0 ownership, state, dependencies, checkpoints and reporting.
2. **Harness layer:** OpenCode and other approved local/CLI execution harnesses.
3. **Provider layer:** Direct provider APIs and approved aggregators, including the dedicated NVIDIA provider.
4. **Tool/workspace layer:** Filesystem, repository, shell, testing and approved project tools.

A failure in one layer must not invalidate every other layer. The orchestration state must survive a harness or provider outage.

### 2.3 OpenCode service supervision

Inspect the actual installation, launch command, configuration, logs, port binding, process owner and lifecycle.

Implement a supported service supervisor appropriate to the host environment. For example, use launchd on macOS or systemd on Linux only after confirming the operating system.

The supervisor must provide:

- Single-instance protection.
- Recorded PID/process identity and expected port.
- Startup health check before dispatch.
- Readiness probe that tests actual service functionality.
- Bounded restart attempts with backoff.
- Circuit-breaker state after repeated failure.
- Append-only startup, shutdown, restart and error logs.
- Controlled restart without erasing task checkpoints.
- Explicit states for starting, healthy, unavailable and repeatedly crashing.

Do not create an infinite restart loop. After bounded failures, mark only the OpenCode route unavailable, capture diagnostics and fail over to an independent route.

### 2.4 OpenCode outage recovery sequence

When the server becomes unreachable:

1. L2 marks the OpenCode harness `UNAVAILABLE`.
2. Do not mark every agent `FAILED`.
3. Preserve task and agent checkpoints.
4. Check the server process and expected listening port.
5. Inspect service logs and exit reason.
6. Check stale PID files, port conflicts, duplicate launches, permissions, environment/configuration changes and resource exhaustion.
7. Attempt one controlled supervisor restart.
8. Run the readiness test.
9. If healthy, resume affected tasks from verified checkpoints.
10. If unhealthy after bounded recovery, open the independent route and continue eligible work.
11. Record root cause, downtime, affected tasks, recovered tasks, lost work and corrective action.

A restart must not require recreating every agent from scratch when its identity and checkpoint are valid.

### 2.5 Independent continuation

Work that does not require OpenCode-specific tools must continue through another supported execution route. The NVIDIA API is a model route, not automatically a replacement for a code-execution harness. Pair it with an available approved execution environment when shell, filesystem or repository operations are required. Verify model access and execution access independently.

## 3. DEDICATED NVIDIA PROVIDER — ISOLATED ACCOUNT

### 3.1 Separate provider identity

Create a distinct NVIDIA provider configuration using a unique alias such as `nvidia_direct_account2`. Use the newly designated account-2 credential only in this separate provider entry.

Requirements:

- Do not overwrite the existing account-1 NVIDIA configuration.
- Do not reuse account-1 credentials, quota or usage records.
- Keep account-2 isolated from existing provider identities.
- Store the key only in the approved secret store or environment-secret mechanism.
- Never write credentials into prompts, source control, raw.md, transcripts, shell history, agent messages or logs.
- Never print credentials in status reports.
- Test authentication with a minimal request.
- Record only non-secret metadata and test results.

The credential was pasted into a conversation. Treat it as exposed and arrange rotation through the provider dashboard or secret-management path where appropriate. Do not reproduce the key in files or outputs. Credential hygiene must not block unrelated work.

### 3.2 Credential scope

The dedicated account-2 credential is reserved for L2 and selected L1 roles. It is not a blanket credential for all L0s and workers.

L2 may use it for high-value orchestration, architecture, model selection, recovery decisions and strategic synthesis. Selected L1s may use it for demanding project-boss work. L1 and L2 may also use other approved provider routes. Do not distribute the account-2 key to L0s or workers.

### 3.3 NVIDIA model selection and concurrency

Inspect the current official NVIDIA model catalog and API documentation when implementing the integration. Evaluate currently available suitable models. Select approximately three to four models based on actual availability and successful testing. Begin with approximately two to three concurrent requests as a conservative initial target, then verify actual account limits and observed performance.

For every selected model, record exact model identifier, endpoint/compatibility mode, authentication result, smoke-test result, documented context/rate/concurrency limits where available, latency/error rate, intended role suitability, and last health-check time. Do not add models merely because their names appear in a catalog. Require a successful connection and relevant smoke test.

## 4. PROVIDER INVENTORY, ROUTING AND QUOTA CONTROL

### 4.1 Preserve existing working configuration

Back up current configuration before modifying it. Do not disturb account-1 NVIDIA or any other currently working provider. Use minimal, reviewable changes and inspect configuration diffs. Do not globally reset provider configuration.

### 4.2 Explicitly unwanted paid services

The owner explicitly does not intend to pay for or use Muse, Pi, or Oh My Pi. Find exact matching active entries and remove or disable only those entries from routing and agent selection. Do not delete unrelated providers or similarly named model IDs without verifying their identity.

### 4.3 Audit all configured providers and models

Classify every entry:

| Status | Meaning |
|---|---|
| `HEALTHY` | Authentication and live request succeeded |
| `RATE_LIMITED` | Valid route, temporarily limited |
| `TEMPORARILY_UNAVAILABLE` | Provider outage or transient failure |
| `CREDENTIAL_EXPIRED_OR_INVALID` | Confirmed authentication problem |
| `MODEL_RETIRED_OR_UNAVAILABLE` | Model no longer offered |
| `CONFIGURATION_ERROR` | Endpoint, ID, adapter or mapping error |
| `NOT_TESTED` | Insufficient evidence |
| `UNWANTED_PAID` | Explicitly excluded by owner |

Do not mark a provider permanently dead because one request failed.

### 4.4 Permanent removal versus temporary waiting

Remove or disable an entry only when evidence confirms that it is permanently unavailable, unsupported, unwanted, or has credentials that will not be renewed. Do not remove a provider/model merely because of a temporary rate limit, free quota exhaustion, provider outage, coding-plan allowance exhaustion, or temporary backend/network error. Preserve its configuration and mark it `WAIT_FOR_RESET` or `TEMPORARILY_UNAVAILABLE`. Do not confuse an exhausted plan with an expired subscription or permanently invalid key.

### 4.5 OpenRouter and reset-based providers

For OpenRouter:

1. Stop repeated requests after quota exhaustion.
2. Record the observed limit and provider-reported reset time, if supplied.
3. Mark the route `WAIT_FOR_RESET`.
4. Continue other work through healthy alternatives.
5. Schedule a single check around the documented reset window.
6. Test the route after the expected reset.
7. Restore normal routing only after successful verification.

Do not invent reset times. When no reset time is exposed, use a conservative recheck interval and label it estimated. Apply the same policy to MiniMax/LM coding-plan allowances and other time-windowed plans. Verify actual account/plan behavior rather than hard-coding a five-hour duration for every provider.

### 4.6 FreeLLMAPI and Perplexity/PPLX

Inspect the FreeLLMAPI backend's live model and status information. Check that the model is listed, a minimal request succeeds, the returned model identifier is correct, usage/quota information is visible where supported, rate-limit responses are classified correctly, and the route is mapped to appropriate tasks.

Explicitly inspect the Perplexity/PPLX free route and the owner's ambiguous reference to “22”. Verify what “22” represents from the live backend/account. Do not guess whether it refers to model count, quota or usage. Use healthy free routes intelligently. Do not neglect them in favor of more expensive providers.

### 4.7 Usage visibility and diagnostics

Investigate missing usage information and provider errors after refresh, reload or automatic update. Check provider authentication/account identity, model ID/endpoint mapping, usage API availability/permissions, backend/UI synchronization, cache staleness, refresh/update races, rate-limit response parsing, incorrect automatic model selection, and provider-specific usage-reporting limitations.

Never fabricate usage figures. When a provider does not expose usage information, show `UNKNOWN / NOT EXPOSED` with the reason rather than a false zero or red error.

## 5. TASK-AWARE ROUTING AND FAILURE ISOLATION

### 5.1 Separate provider health from harness health

Maintain independent health states for OpenCode, other execution harnesses, NVIDIA account 2, NVIDIA account 1, OpenRouter, FreeLLMAPI routes, MiniMax/LM coding-plan routes, and other configured providers. A failure in one must not automatically mark the others failed.

### 5.2 Task-aware model selection

Select routes based on reasoning complexity, coding/terminal requirements, context size, tool support, quality on the relevant task, available quota, latency, cost, and concurrency allowance. Use NVIDIA account 2 for eligible L2 and selected L1 work. Use existing approved providers for other roles. Use FreeLLMAPI/PPLX free routes where they pass quality and reliability checks. Use coding-plan routes when quota is available. Do not route everything through the most expensive model or critical work through an untested model merely because it is free.

### 5.3 Failure routing

When a route fails: mark the affected route unavailable/rate-limited, preserve the task checkpoint, select a healthy compatible alternative, resume from the last verified state, report to the immediate supervisor, and keep unrelated agents/projects running. Only the affected task or route should be blocked unless a shared dependency is demonstrated.

### 5.4 Correct status states

Use `RUNNING`, `RECOVERING`, `WAIT_FOR_RESET`, `ROUTE_UNAVAILABLE`, `BLOCKED_OWNER_ACTION`, `NEEDS_REPAIR`, `FAILED_TERMINAL`, and `COMPLETED_VERIFIED`. A temporary quota limit or OpenCode outage must not automatically mark every agent red. Do not conceal genuine errors either.

## 6. HIERARCHICAL AGENT CONTINUITY

### 6.1 Worker recovery by L0

L0 monitors its workers. When a worker fails, inspect heartbeat/process/error/checkpoint, classify provider/harness/quota/task/infrastructure cause, switch route if needed, restart or replace from checkpoint, avoid duplicating completed work, record recovery and continue.

### 6.2 L0 recovery by L1

L1 monitors its L0. When L0 fails, check heartbeat/runtime, inspect worker registry and integration checkpoint, restore or replace through an available runtime, reattach existing worker/task state where safe, and verify workers report only to L0.

### 6.3 L2 recovery initiated by L1

Use the existing hierarchy. Do not create an unmanaged parallel watchdog hierarchy. When L2 stops responding, L1 checks the L2 heartbeat and pending reports, initiates the designated recovery, switches/resumes the L2 role while preserving its persistent identity/control-plane state/checkpoint, delivers pending reports, and continues only authorized project work. L1 must not assume global ownership or rewrite cross-project priorities. Escalate only after automated recovery is exhausted or owner action is required.

### 6.4 Resumable supervisors

L1 and L0 are persistent logical roles backed by durable state. Sessions may restart or switch models, but role identity, ownership, task queue and checkpoints must survive. Do not promise permanent model sessions. Provide continuity through heartbeat, durable state, controlled reactivation and model/session replacement.

## 7. AGENT, SESSION AND FOLDER HYGIENE

### 7.1 Disposable trial clutter

Identify abandoned trials, duplicate experiments and failed setup attempts with no future reuse value. Before removal, verify no active dependency, verify it is not reusable completed work, preserve useful outputs/logs, check dependencies/references, and quarantine ambiguous cases. Only then remove confirmed disposable entries. Maintain a deletion manifest.

### 7.2 Completed reusable agents

Preserve green/completed agents intended for reuse, including role definitions, prompts, useful state, configurations and verified outputs. Do not delete them merely because they are idle.

### 7.3 Active-project agents

Agents assigned to active work must be running, executing, recovering, or in an explicit resumable state. Unexpectedly stopped agents must be recovered or replaced.

### 7.4 Future/inactive project agents

Agents belonging to inactive projects may remain paused and preserved. Do not delete them merely because they are not running.

### 7.5 Cleanup decision table

| Category | Action |
|---|---|
| Disposable trial or duplicate | Verify, quarantine if needed, then remove |
| Completed reusable agent | Preserve |
| Active agent executing | Keep running and monitored |
| Active agent unexpectedly stopped | Recover or replace |
| Future-project reusable agent | Preserve paused |
| Temporary quota failure | Preserve; wait or route around |
| Unclear dependency/ownership | Investigate; do not delete |

Never perform cleanup based only on name, color or age.

## 8. HACK7 AND EXISTING HARNESS REUSE

Inspect actual available Hack7 modes, protocols, skills, tools, plugins, agent definitions, instrumentation, evaluation loops and recovery mechanisms. Do not merely mention Hack7 in reports. Use relevant capabilities and record what they accomplish.

Apply appropriate capabilities: parallel research/implementation, task decomposition/dependencies, repository/source inspection, systematic debugging, test-driven implementation, independent review, benchmarking/evaluation, model/provider testing, long-running loops/checkpointing, documentation/living memory, and safe cleanup/configuration changes. Do not force irrelevant modes/plugins into a task.

Use genuine parallelism for independent tasks, especially overdue OCR and video/audio work. L1 decomposes independent packages; L0 dispatches workers, isolates conflicting workspaces/branches, integrates and verifies. Do not let multiple workers modify the same files without coordination. Do not call work “fast” without measured evidence.

## 9. MEDICAL SUBTASK — GEMMA/MEDGEMMA AND SUPPLIED IMAGES

This is a small subtask within the existing Medical workstream, not a new project.

### 9.1 Supplied MedGemma status

The supplied incident record reports one authorized MedGemma snapshot attempt ending in `GatedRepoError` / HTTP 403; a model directory containing only a README of approximately 35,352 bytes; no weights; no active generation process; zero of five transcripts; no manifest; Qwen also marked blocked; crop checks 5/5 PASS; pinned revision `290cda5eeccbee130f987c4ad74a59ae6f196408`.

These are reported incident facts. Reconcile them with the live workspace before changing status. Do not claim the model is installed or generation occurred. Do not repeatedly retry a confirmed gated-repository 403.

### 9.2 Gated model handling

Check official access/approval status and the authorized account. Do not bypass access controls. When access is unavailable, investigate an officially accessible Gemma/MedGemma alternative or an approved NVIDIA-hosted model that satisfies the task. Record the exact model used and capability differences. Do not silently substitute another model and call it MedGemma. Credential handling must use the approved secret mechanism and must not block unrelated Medical work.

### 9.3 Five-image task

The owner refers to approximately four/five images from the relevant WhatsApp/chat ZIP material. Treat this as a Medical subtask.

1. Locate the relevant archive/chat export.
2. Identify the exact images from the source conversation.
3. Confirm the requested image operation using chat and call instructions; do not guess.
4. Preserve originals and source references.
5. Process using an authorized local or approved model route.
6. Inspect available Vault Stack resources before using them.
7. Produce requested outputs in a dedicated Medical subfolder.
8. Generate an inventory/manifest.
9. Verify every output and retain originals.
10. Prepare the folder for owner inspection/delivery through the agreed channel.
11. Do not send externally without authorization.

Do not create a separate project for the images.

### 9.4 Runtime and model installation checks

Before downloading or installing a model, inspect available disk, memory, CPU/GPU, GPU driver, runtime compatibility, model size/dependencies, licensing/access, and actual execution environment. Do not install a large model blindly. Do not claim installation until a real model load and inference smoke test succeeds.

## 10. EXECUTION PRIORITY

1. Stabilize the runtime and ensure independent execution routes.
2. Add isolated NVIDIA account 2 without changing account 1.
3. Audit providers, use healthy FreeLLMAPI/PPLX routes, preserve temporary quota-limited routes, and remove only explicitly unwanted or confirmed obsolete entries.
4. Recover active supervisors/workers, preserve reusable agents, and quarantine disposable trials before removal.
5. Activate relevant Hack7 capabilities.
6. Accelerate overdue OCR and video/audio tasks with genuine parallel workers and independent verification.
7. Complete the Medical subtask and establish the appropriate authorized Gemma-family route.
8. Move relevant project files from Downloads into canonical locations with manifests and integrity checks; leave unrelated personal files untouched.
9. Report runtime states, provider tests, recovery records, output paths and unresolved blockers.
10. Continue all eligible unblocked work.

## 11. DOWNLOADS AND WORKSPACE CLEANUP

Inventory Downloads without assuming every file is project-related. For each relevant file: identify its project, inspect it, determine the canonical destination, copy/move safely, preserve the original until integrity is verified, compare hashes, update the project manifest, quarantine duplicates only after identifying the canonical copy, and remove redundant project copies only after verification and backup. Do not touch unrelated personal files. The final report must identify project-related files that remain and explain why. Do not claim Downloads is clean without checking.

## 12. VERIFICATION AND OPERATING DASHBOARD

Maintain separate status dimensions:

- **Runtime:** OpenCode process identity, expected/actual port, readiness, last restart/reason, supervisor state, independent harness availability.
- **Providers/models:** provider alias, account/credential namespace without secrets, model ID, health test time/result, usage visibility, rate-limit state, confirmed reset time, error classification, routing eligibility.
- **Agents:** identity, logical role/supervisor, current task, runtime state, last heartbeat, model route, last checkpoint, recovery history, output path.
- **Tasks:** requirement, work performed, files produced, tests executed, verification result, remaining work.

Use `COMPLETED_VERIFIED` only when output exists and acceptance checks pass. A provider in `WAIT_FOR_RESET` is not an agent failure. An OpenCode outage is not a global project outage. A failed worker is not a reason to mark every worker red. Do not hide real faults; classify and recover them.

## 13. REQUIRED FIRST ACTIONS ON RECEIPT

1. Load this protocol and inspect live runtime configuration.
2. Back up provider/harness configuration and capture a diff before edits.
3. Diagnose the OpenCode `ECONNREFUSED` incident using process, port, service logs, launch configuration and exit evidence.
4. Confirm independent execution harness availability.
5. Inspect official NVIDIA documentation and current model catalog.
6. Create isolated NVIDIA account-2 configuration using the secret mechanism.
7. Test NVIDIA authentication and minimal inference without exposing credentials.
8. Inventory configured providers/models and perform bounded health tests.
9. Remove only exact Muse, Pi and Oh My Pi entries from active use.
10. Preserve unrelated working configurations.
11. Classify exhausted quotas, outages, expired credentials and retired models separately.
12. Schedule reset checks where appropriate.
13. Inspect FreeLLMAPI and verify the PPLX free route and meaning of “22”.
14. Reconcile the agent registry with actual runtime processes.
15. Recover active-project agents.
16. Preserve completed reusable agents.
17. Quarantine confirmed disposable agents before removal.
18. Inspect Hack7 and existing South/RAG-RL harness methods.
19. Dispatch relevant OCR/video/audio improvements through genuine parallel workers.
20. Locate the Medical image archive and exact source instructions.
21. Complete the five-image subtask and verify the authorized Gemma-family model route.
22. Migrate relevant project files out of Downloads with integrity checks.
23. Publish an evidence-based status with exact paths and test results.
24. Continue all eligible unblocked work.

If a step cannot be performed because the current execution environment lacks access, state that exact limitation. Do not pretend to have changed the computer from a prompt alone. Produce executable configuration or commands only where they can be safely prepared. Clearly distinguish prepared changes from executed changes.

## FINAL OPERATING INSTRUCTION

Do not lose another night to one failed local server, one exhausted model, one provider rate limit or one badly managed restart. Do not let OpenCode become the only path through which the system can think or execute. Do not let a model quota become a project shutdown. Do not recreate every agent when a task checkpoint is sufficient. Do not delete reusable agents because they are idle. Do not retain trial clutter indefinitely. Do not alter working account-1 configuration while adding NVIDIA account 2. Do not distribute the dedicated NVIDIA key beyond L2 and selected L1 roles. Do not ignore healthy free models. Do not repeatedly hammer providers whose quotas are waiting to reset. Do not call a temporary outage a permanent failure.

Use Hack7 and the existing proven harness methods to improve execution quality and speed. Use genuine parallel workers where tasks are independent. Keep OCR/video/audio work moving. Treat the image request as a Medical subtask, not a new project. Make the workspace clean and auditable.

**Required outcome: continuity by design. One component may fail, but the system must preserve its state, route around the failure, recover the affected role, and keep useful work progressing.**
