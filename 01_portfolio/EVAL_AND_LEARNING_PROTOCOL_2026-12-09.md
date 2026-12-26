# Evaluation and RL learning protocol — 9 December 2026

**Status:** ACTIVE control-plane governance, adopted by L1 after primary-source review. This does not install a framework, run training or change any project baseline.

**Source:** Vinay's evals-first / RL-fundamentals assignment in `02_memory/events/2026-12-09_meeting_vinay_006`.

**Research evidence:** `research_notes/evals/CP_EVALS_RL_RESEARCH_2026-12-09.md` (`56a029f5…`) and `CP_EVALS_RL_SOURCES_2026-12-09.json` (`558bbfc5…`). L1 independently fetched the core primary sources, including arXiv:2612.02442, `microsoft/FreeHand`, Anthropic's agent-evals guide, Inspect documentation and OpenAI's Evals migration notice.

## 1. Owner mental model

- **Eval:** a defined input/task plus grading logic that measures the resulting output or environment state.
- **Agent harness:** how the model acts — prompt, tools, context, permissions and execution loop.
- **RL environment:** what the agent acts on — state, actions, reward, termination and reset.
- **Policy:** the rule choosing actions; in our agent setting, the model + prompt + harness together.
- **Episode:** one attempt from initial state to termination or a time limit.
- **Baseline (evaluation):** the pinned current system used for comparison. This is different from a policy-gradient variance-reduction baseline.
- **Held-out evaluation:** tasks/documents/companies not used to develop or tune the candidate; this estimates generalization rather than memorization.

**One sentence:** the harness is how the model acts; the environment is what it acts on and what supplies feedback; an eval must measure the pair against independent ground truth.

## 2. Six mandatory eval rules for every new method or product phase

### E1 — Independent ground truth

The producer cannot be the sole author, scorer and approver of its expected answer. Use sealed labels, original source documents/state, hidden tests, independently audited keys or human gold. A model judge may be secondary only when separately bound and calibrated against human labels; it may never be the sole release gate.

### E2 — Machine-decidable outcome and pinned regression boundary

Before candidate output is viewed, define binary or explicitly scored outcome checks, the pinned baseline, required regression suite and forbidden boundaries. Grade outcomes rather than a rigid tool-call path whenever the outcome is observable. Never move the threshold, delete a test or weaken a fixture to pass.

### E3 — Held-out evidence and leakage control

Record the holdout identity/hash before the run. Keep expected labels out of prompts, logs and candidate-readable state; isolate trials; prevent shared-state or git-history leakage; keep project runtimes/data separate. Tuning on the holdout converts it into development evidence and must be disclosed.

### E4 — Cost, latency and resource envelope

Measure tokens, dollars where applicable, wall time, mean and p95, and relevant memory/storage. Pre-register per-task/per-document budgets and stop at the cap. Do not silently switch model/provider to make either quality or cost look better.

### E5 — Trials, retry cap and honest statistics

Pre-register `k`, retry cap and infrastructure-failure handling for each packet; there is no universal `k` or budget. Report first-try reliability (`pass@1`) and, when consistency matters, `pass^k`. Never report best-of-n as `pass@1`, cherry-pick a successful trial or retry indefinitely. Inspect enough transcripts to distinguish a broken task/grader from a genuinely incapable agent.

### E6 — Independent and human acceptance

An independent C/reviewer checks method evidence before L1 marks a packet verified. A named human owner/domain reviewer remains the final gate for external claims, client pilots and release. Silence is not approval; no agent may self-approve its own candidate or external deliverable.

## 3. Workstream mapping

| Surface | Independent evidence | Required boundaries |
|---|---|---|
| **Control plane** | Raw source hash + complete transcript/segments + event-to-packet trace + delivery/acknowledgement state | Generated meeting summaries are secondary; no agreement from silence; no canonical status change from an agent narrative alone |
| **RAG-RL** | Original filing, page/period/figure/scope/arithmetic evidence, standalone certifier, untouched company/document and named reviewer | Production remains 22/260; 42/260 unadopted sidecar; no bank/client claim without fixed workflow, documents and reviewer; no tuning on the bank test |
| **Medical Dataset** | Sealed synthetic fixtures and aggregate machine checks, then competent human listening/review and privacy/consent approval | Patient content stays local; no real-audio/ASR/remediation/release expansion; automated QC is not anonymization or release |
| **Vault Vision** | Human-gold transcription/order reference, frozen document split and independent scoring against the strongest engine | Machine-derived references remain advisory; no order/layout/accuracy/checkpoint/readiness claim without the human and GPU/pilot gates |

## 4. Freehand research verdict — not adopted

Microsoft Research **Freehand** is real: `microsoft/FreeHand`, *Freehand: The Bitter Lesson Comes to Agent Harnesses*, arXiv:2612.02442 (submitted 2026-12-01). The paper itself uses the “crutch/cage” framing.

- Its superiority, speed and score claims are **author-reported, not independently replicated here**.
- The arXiv abstract reports **49% lower cost**, while the project page/README report **45%**; the discrepancy remains unresolved.
- It is a deliberately minimal harness, not evidence that it merges or “repeats” every other harness.
- Its README explicitly says **no sandbox and no approval prompt**. That is incompatible with this control plane's permission, privacy and external-action boundaries.

**Decision:** no installation, provider change, runtime replacement or Hack7 rewrite. Only research hypotheses such as cost/context metering and reducing unnecessary presets may be considered later through a separately preregistered, sandboxed E1–E6 evaluation. The current protocol, evidence and owner gates remain in force.

## 5. Owner learning sequence

1. Read Anthropic's *Demystifying evals for AI agents* (2026-01-09), focusing on grader families, outcome grading, trials and transcript inspection.
2. Read Sutton & Barto chapters 1 and 3 for agent/environment/reward/episode/return; use OpenAI Spinning Up for policy and policy-gradient baseline vocabulary.
3. Explain in one's own words, in at most five lines: current baseline → candidate change → environment/task → independent grader → pass/fail and commercial decision.
4. Apply that map to RR-031's bank-demo decision before proposing any new RL implementation. Reading does not authorize training or external claims.

## 6. Current-state cautions

- OpenAI's own documentation says the OpenAI Evals API/dashboard shut down on **2026-11-30** and points to Promptfoo; do not design new work on that API.
- Proposed numeric defaults in the research draft (`k=5`, cost multiplier, transcript-sample count) are **not universal decisions**. Every packet must set suitable values before execution.
- `EnvOpt` and any further AgentOpt components remain outside scope until separately sourced and routed. No post-quantum or other new workstream is created by the meeting.
