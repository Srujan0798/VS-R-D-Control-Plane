# L2 owner-concern mapping spec (draft for L2 verification)

You are mapping owner messages from `raw.md` (read-only) to concern rows. Each input line in your batch is one distinct text shared by one or more owner IDs. The text is the owner's verbatim message (typos preserved). Read the ENTIRE text of each entry before deciding. Do not reduce a long message to a single keyword; the primary concern must describe what the owner is actually trying to get done.

## Hard rules

- Work read-only. Do not edit `raw.md`, `raw_refined.md`, `CURRENT_LIVE_STATE.md` or any canonical ledger. Your only write is your assigned output file.
- Do not invent facts, dates, completion states or project names that the text does not support.
- The concern is what the OWNER is doing with the message (instruct, ask, report, paste a spec for action, correct a prior instruction), not every topic mentioned inside pasted material.
- If the text is ambiguous, truncated in meaning, or could belong to two projects, set `confidence: "low"` and put the exact open question in `next_unblocked_action` as `L2 verify with owner: ...`. Never guess silently.
- Use the owner's own framing where possible. Keep the raw entry as the retrieval target.

## Output schema (one JSON object per input line, same order as the batch)

```json
{
  "text_sha256": "<from batch>",
  "owner_ids": ["O-0001"],
  "primary_concern": "specific 3-12 word description of the main thing the owner wants or reports",
  "concern_family": "<one controlled family from the list below>",
  "secondary_concerns": ["meaningful additional concerns actually present", "at most 4"],
  "affected_projects": ["<controlled project ids>"],
  "status": "active|completed|superseded|unresolved|conflicting",
  "confidence": "high|medium|low",
  "next_unblocked_action": "concrete next action, or 'none - historical record', or 'L2 verify with owner: ...'",
  "evidence_notes": "short reason + a short quoted fragment (<=200 chars) from the text"
}
```

## Concern families (controlled)

- `memory_ingestion` - ingest every source, durable memory, raw/refined records, reconstruction from history
- `harness_hack7` - Hack7, harness architecture, self-evolving agent system, plugins, skills
- `execution_delegation` - continuous execution, delegation, worker/boss structure, orchestration, providers
- `provider_config` - model/provider choice, quotas, usage limits, tool setup
- `rag_rl` - RAG-RL method, financial due diligence, retrieval/ranking
- `medical_dataset` - Medical Dataset Intelligence, de-identification, privacy, human release gates
- `vault_vision` - Vault Vision / South / Vajrastra / Indic OCR
- `media_cell` - mediaCell work
- `p05_zee_theme_a` - P05 / ZEE Theme A OCR/document lane
- `p05_zee_theme_b` - P05 / ZEE Theme B video lane
- `p05_second_brain` - P05 Second Brain parent lane
- `evals_rl` - evals, RL, benchmark, owner learning
- `commercial` - commercial product, clients, pricing, delivery
- `vinay_relationship` - Vinay communication, reporting, relationship context
- `privacy_boundaries` - privacy, permissions, hard boundaries, what must not be shared
- `cleanup_canonical` - cleanup, duplicates, canonical file/path decisions, disk space
- `paseo_orchestration` - Paseo, cross-session messaging, workspace/agent management
- `maya_muni` - MAYA M.U.N.I. personal intelligence project
- `meta_instruction` - how the agent should behave, protocol/ownership instructions
- `ambiguous` - cannot be determined from the text

## Project ids (controlled)

`VS-RDCP`, `RAG-RL`, `MEDICAL`, `VAULT-VISION`, `MEDIACELL`, `P05-ZEE-A`, `P05-ZEE-B`, `P05-SECOND-BRAIN`, `MAYA-MUNI`, `HARNESS-PROVIDERS`, `CROSS-PROJECT`, `UNROUTED`, `PERSONAL`.

Use `UNROUTED` when the destination is genuinely unclear; use `CROSS-PROJECT` when the owner is speaking about the portfolio/harness itself across projects.

## Status rules

- `active` - a standing rule or an ongoing directive that appears still in force (not a one-off).
- `completed` - the entry itself reports a finished result, or it is a pure greeting/acknowledgement with no open ask.
- `superseded` - the text explicitly replaces an earlier instruction ("instead", "new protocol", "don't do X anymore") or is an explicit later revision.
- `unresolved` - a one-off request, question, complaint or ambiguous item with no closure evidence. DEFAULT when unsure.
- `conflicting` - use ONLY when the text visibly contradicts an earlier explicit constraint; note the conflict in evidence_notes.

Never claim a task is done from an agent summary. When in doubt use `unresolved`.

## Self-check before you finish

1. Every input `text_sha256` appears exactly once in your output.
2. `owner_ids` are copied exactly from the batch.
3. `status` is one of the five allowed values; `confidence` is one of three.
4. Low-confidence rows contain a `L2 verify with owner:` action.
5. Write the file to your assigned path. Report only counts and your validation result back.
