# FIRST PRIORITY — RUN THIS PROTOCOL FIRST

**Date:** Monday, 21 December 2026 (IST)  
**Execution focus:** ZEE Theme A — Contract OCR; ZEE Theme B — Video RAG / Video Finder  
**Purpose:** Turn the current stakeholder requirements and inherited implementation into two working, testable, manually demonstrable releases.

## 1. Command to the L2 orchestrator

Start with this file. Then read `01_L2_MASTER_EXECUTION_CONTRACT_THEME_A_THEME_B_2026-12-21.md`, `02_SPAN_EXECUTION_PROTOCOL_THEME_A_THEME_B_2026-12-21.md`, `03_THEME_A_THEME_B_ACCEPTANCE_AND_DEMO_GATES_2026-12-21.md`, and `04_SOURCE_AND_STATUS_LEDGER_2026-12-21.md`.

Immediately create two independent execution trees:

- **Theme A:** one L1 → one L0 → six specialist workers.
- **Theme B:** one L1 → one L0 → six specialist workers.
- **Shared source lead:** one worker reporting to L2, focused only on source inventory, transcript coverage, and requirement-to-evidence traceability.
- **L2:** one portfolio orchestrator, not a third implementation team.

This establishes **18 planned active roles**: 1 L2 + 2 L1 + 2 L0 + 12 theme workers + 1 shared source worker. Each L0 may scale from 6 to 8–10 workers only when each extra worker has a separate deliverable and there is enough runtime/resource capacity. Minimum required is five per L0; default is six.

## 2. What is urgent and what is not

The owner's raw concern is that stakeholder requirements have been repeatedly lost, partial work has been reported as completion, agents have spent cycles planning instead of producing executable outputs, and failures have been returned to the owner instead of being diagnosed. The owner is carrying serious concern about the consequences of a failed handoff. Do not answer that concern with reassurance or inflated status. Answer it with source-backed requirements, working software, exact evidence, early defect disclosure and a testable handoff.

**Today’s only active delivery priorities are Theme A and Theme B.** Keep ZEE Second Brain as the parent domain, not a third execution lane. Do not divert this sprint into Medical RX-05, Medical Cell, MediaCell, RAG-RL, Vault Vision, or general memory/control-plane redesign. Those remain separate historical workstreams and are not today's dispatch targets.

Do not stop Theme B. Do not wait for Nilesh's repository before doing our independent work. Keep the independent code, tests and artifacts; compatibility review comes after our own outputs are runnable.

## 3. Source-first, without serial blocking

The L2 source worker must inventory and reconcile all accessible Theme A/B material since those themes began, including the seven currently attached calls listed in the Source and Status Ledger, the full Vinay and Nilesh WhatsApp exports, previous verified transcripts, meeting records, charts, source ZIPs, project repositories, prior baselines, and latest generated handoff files.

For calls, first find whether a complete timestamped transcript already exists and verify its filename/hash against the audio. Reuse a verified transcript. The prior 20 December protocol record reports an automatic transcript recovered to about 9:47 of the 9:51 Vinay call; use its qualified digest in §3A while locating and hash-verifying the complete transcript in the project runtime. This chat's fresh Descript retry was rejected for insufficient remaining media minutes; no new transcript was produced in this turn. Do not retry against the same quota. For other calls, transcribe only those whose transcript is missing, partial, or unverified, using the approved local MLX Whisper/Hack7 route in the actual project runtime. Keep coding from already verified requirements while source verification proceeds; do not serialize the whole project behind transcription.

Do not attribute unclear phrases to Vinay as verbatim requirements. The qualified 20 December digest in §3A can guide work, but the source lead must attach exact timestamps and the audio/transcript hash before any disputed detail is accepted. Do not treat older 15 December prescription images as new Theme A/B charts. If updated charts are present in the project runtime, inspect them; if not, record the exact missing source and continue from the available evidence.

## 4. Dispatch requirements

### Theme A L1 → Theme A L0 → six workers

| Worker | Primary lane | Required result in first work cycle |
|---|---|---|
| A-W1 | Stakeholder/schema reconstruction | Exact field list and status semantics, with source references; identify unresolved schema conflicts without inventing fields. |
| A-W2 | PDF ingestion and extraction pipeline | Reproducible direct-text and scanned-PDF upload/parse/OCR run, with source files and logs. |
| A-W3 | Typed extraction and validation | Structured JSON for the agreed fields; correct `FOUND`/`NOT_PRESENT`/`AMBIGUOUS`/review/error handling; no invented values. |
| A-W4 | Provenance and PDF viewer | Click a field and open the exact PDF page/region in the right-side panel; verify coordinate-to-page alignment and highlight. |
| A-W5 | Evaluation and adversarial QA | Frozen test set, baseline reproduction, per-field results, missing/ambiguous/hard cases and defect ledger. |
| A-W6 | Integration, API/export and release | Integrated upload-to-result path, JSON/CSV export, run instructions, version/hash and a runnable release candidate. |

### Theme B L1 → Theme B L0 → six workers

| Worker | Primary lane | Required result in first work cycle |
|---|---|---|
| B-W1 | Stakeholder/source requirements | Requirement matrix from Vinay/Nilesh calls, chats and charts; separate verbatim asks from inference. |
| B-W2 | Media ingestion/indexing | Current corpus/index inventory and a reproducible ingestion/index health test. |
| B-W3 | Retrieval and model fusion | Baseline reproduction plus one controlled, evidence-based improvement hypothesis; no unbounded model shopping. |
| B-W4 | Segment/timestamp localization | Reproducible segment/timestamp outputs and measured localization failures; no fabricated precision. |
| B-W5 | Frontend/manual demo | Working frontend connected to backend; query → result → preview/playback path and demo test set. |
| B-W6 | VaultStack deployment and independent QA | Host, port, process, health, frontend/backend link, manual tester access and deployment/recovery evidence. |

### Shared source worker S-W1

Produce a source coverage table: source filename/date/hash, project/theme, transcript or chat state, authoritative statements, timestamp/page/line, resulting requirement, owner, and whether the requirement is implemented/tested. Resolve duplicate recordings by hash; do not transcribe duplicates repeatedly.

## 5. L1/L0 execution cadence and anti-loop rules

- L1s must first read the sources and inherited status, then turn them into work packages. They must not wait for L2 to restate known requirements.
- L0s assign parallel, non-overlapping worker tasks. Each task must carry input paths, output path, acceptance test, owner, dependency and deadline.
- Workers return executable artifacts, code, logs, test results, or exact source findings—not just plans or model lists.
- Every worker must produce a first inspectable artifact in its first bounded cycle. If it cannot, it reports the specific blocker, what it tried, evidence, and fallback.
- L0s integrate worker results continuously; L1s perform architectural and stakeholder alignment; L2 resolves cross-lane dependencies and verifies final claims.
- L1s send L2 a concise evidence update every 15 minutes while the run is active. L0s update L1 when a task completes, fails, or is blocked; workers do not send duplicate portfolio reports.
- When a worker finishes, reaches a tool/context limit, or has no independent task, checkpoint its state and assign the next uncompleted task or replace it. Do not keep idle agents spinning to make a worker-count claim.
- Run independent work in parallel. Serialize only GPU-exclusive workloads, shared-index mutations, release integration, or other true resource conflicts. Preserve a frozen baseline before experiments.
- Use bounded cycles: reproduce → identify failure → hypothesize → change one variable → test on the same frozen set → accept or revert. Every loop must end in a versioned artifact or a concrete failure report.

## 6. Evening release gate

By the owner's evening target, produce a release decision separately for each theme. The target is the strongest complete, runnable and defensible delivery available—not a fabricated “100%” score. A theme can be called **COMPLETED_VERIFIED** only when every applicable acceptance gate in file 03 passes and its evidence is attached. Otherwise report `PARTIAL_DELIVERY_WITH_DISCLOSED_DEFECTS` or `ACTIVE_REPAIR`, name the exact failed gate and keep the recovery task assigned. Do not mark either theme complete because code exists, a local notebook runs, a plan is written, or a host was unreachable.

**First action:** L2 reads this file and immediately dispatches the two L1s and shared source worker. L1s then instantiate their L0s and workers without waiting for another owner message.

## 3A. Vinay's 20 December call — controlling digest

The latest updated execution record says the 9:51 recording had an automatic transcript recovered to approximately 9:47. Some ASR phrases are unclear. Use only the clear/repeated substance below; do not present uncertain wording as verbatim.

- **Theme A / Contract OCR:** Vinay's concern was that the OCR/extraction output should be clearer and properly correspond to the source contract. An approximate “90%” figure was mentioned, but the transcript does not establish the metric, denominator, document set, or evaluation method. Treat it as an unverified stakeholder reference—not as a benchmark already achieved or a guaranteed target. The concrete product gate remains typed attributes/values with exact supporting PDF evidence and a usable source locator.
- **Theme B / Video Finder:** Vinay indicated that the existing Video Finder was working well and wanted to see what had been built. The immediate job is to preserve the actual working baseline, make the complete user path reliably demonstrable, and prepare a clear demo. Do not discard/rewrite the working system merely to appear innovative. Improve only measured defects.
- **Parallel development boundary:** keep separate developer implementations separate while work is independent. Provide update/visibility; do not silently overwrite or merge another developer's implementation. Compare compatibility only after our branch is runnable and reviewable.
- **Prescription redaction:** this is a separate, lower-priority medical task, not Theme A or Theme B. Do not divert either theme's L1/L0/worker capacity into it during this execution window.

The complete 20 December transcript file still needs to be located and hash-matched in the project runtime. The available prior record reports recovery to about 9:47/9:51; the current Descript retry was quota-blocked. This distinction must remain in the source ledger.

