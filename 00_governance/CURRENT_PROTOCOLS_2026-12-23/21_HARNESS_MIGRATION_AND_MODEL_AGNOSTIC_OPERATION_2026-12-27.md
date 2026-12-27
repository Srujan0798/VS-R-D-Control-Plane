# 21 — HARNESS MIGRATION, MODEL-AGNOSTIC OPERATION AND FLEET STAND-UP

**Date:** 2026-12-27 | **Authority:** owner's 27 Dec directive (verbatim intent preserved below) + `AGENTS.md`
+ `15_OWNER_ULTIMATE_EXECUTION_AND_CONTINUOUS_EVOLUTION_DIRECTIVE_2026-12-27.md`.
**Status:** current operational protocol. Where it conflicts with an older file, this one wins; older files
stay as history.

## 0. Owner's instruction, unsoftened

The owner is abandoning Paseo and will delete it. Everything Paseo held — sessions, programs, settings,
background tasks, memory — must live in the project folder so that **any** model or agent runtime can pick
it up. He will not be operating the agents by hand: the fleet must keep running, must know when to trigger
itself and when to speak, and must not stop. He restated the shape: L2 is the boss of bosses; the L1s sit
beside L2 in the control plane, one per project; each project's L0 opens **in the project folder**, not in
the control plane; and each L0 runs a real swarm of 5–10 agents beside it. He also directed that the
portfolio order is: South first, RAG-RL on hold, Medical Dataset (official track plus the five-prescription
work he is irritated about), and ZEE Theme A + Theme B with Media Second Brain also live.

## 1. What was migrated, and where

| Paseo / Orca state | Destination | Notes |
|---|---|---|
| All 1,661 agent definitions | `02_memory/paseo_export_2026-12-27/fleet/` | JSON + CSV index, metadata only |
| 2,009 conversation scopes | `02_memory/paseo_export_2026-12-27/fleet/scope_index.json` | first prompt + last assistant message per scope |
| 122 canonical transcripts | `02_memory/paseo_export_2026-12-27/transcripts/` | messages, reasoning and agent prompts verbatim; tool payloads summarised |
| Medical-lane transcripts | `/Users/srujansai/Desktop/Med Dataset/_paseo_export_medical_transcripts_2026-12-27/` | G-PHI: relocated strictly out of `VS R&D CP` (`12/12 OK`); CP quarantine keeps only `MANIFEST.sha256` + `POINTER.md` |
| Hermes memories, persona, rules, redacted config, cron summary | `02_memory/hermes_export_2026-12-27/` | 131 files hashed, 122 rules files, 6 redactions applied, 0 secret hits |
| 8 schedules (all completed) | `02_memory/paseo_export_2026-12-27/schedules/` | no active Paseo schedule existed at export time |
| Workspace/project definitions | `02_memory/paseo_export_2026-12-27/projects/` | |
| Agent-creation snapshots | `02_memory/paseo_export_2026-12-27/creations/` | carries the original creation prompts |
| Paseo config | `02_memory/paseo_export_2026-12-27/config/paseo_config.redacted.json` | secrets redacted by key name and value shape |
| Orca/antigravity L2 session + 13 child conversations | `02_memory/orca_export_2026-12-27/` | heuristic UTF-8 extraction from protobuf blobs — readable archive, **not** a lossless decode |
| Paseo DB, attachments, uploads, agent-requests, local-speech models, daemon logs, metadata | `/Users/srujansai/Desktop/_paseo_binary_backup_2026-12-27/` | outside the control plane on purpose: 4,028 files hashed, synced through 14:00 `paseo.db*` |
| Live harness state | `01_portfolio/orca_fleet.json` (this control plane) | 6 visible L1 + 5 visible L0 Orca windows + 30m daemon monitor + Orca UI daily automation `9908e5c1…` (supersedes paused headless `opencode` fleet) |

Every exported tree carries `MANIFEST.sha256`. Nothing was deleted from Paseo; the backup exists so the
owner can delete Paseo without losing the raw record.

## 2. Deliberate non-migration

- **No credentials** were copied. Redaction is by key name and value shape.
- **No binary attachments** entered the control plane (G-PHI + unknown content). They are preserved only in
  the Desktop backup with a manifest.
- **No clinical content** entered the control plane.

## 3. Model-agnostic rules (binding on every session)

1. The project folder is the memory. Session context is cache; anything not written to a file does not
   survive a session.
2. Canon, registry, returns, events and the Source Vault are plain files. No meaning may depend on a
   harness-specific session id — ids are recorded for traceability only.
3. No charter, order or protocol may name a required model or provider. Roles are defined by
   `08_prompts/ROLE_CHARTERS_2026-12-27.md`.
4. Every new session begins at `00_START_HERE.md` and follows its reading order.
5. Scheduling is harness-local, but the *intent* of every recurring job is written into canon so it can be
   rebuilt in any runtime.

## 4. Fleet architecture now in force

- **L2** — this control plane, one session, owner-facing.
- **Six L1 windows beside L2 in the control plane:** Theme A, Theme B, Media Second Brain, Medical/MED-RX-05,
  MediaCell (closeout), South/Vault Vision + Hack7.
- **L0 per project, opened inside the project workspace** — Theme A and Theme B in `ZEE`, Media Second Brain
  in its own folder, South in `South`, MED-RX-05 in `Med Dataset`. MediaCell has no L0: the lane is closed
  for handoff and its remaining gates are owner-only.
- **Workers:** each active L0 runs 5–10 bounded parallel workers through its runtime's native subagent
  mechanism. Counts are never fabricated.
- **RAG-RL stays on hold** — no L1 window, no L0, no swarm.

## 5. Owner override of the L2 boundary (scoped)

`AGENTS.md` forbids L2 from dispatching project workers or routing project models. The owner has directed
L2 to stand up and maintain the L1/L0 sessions. Therefore:

- L2 **may** create, resume, prompt and monitor L1/L0 sessions and the automations that keep them alive.
- L2 **may not** choose a project's worker tasks, worker counts, models or token budget. That remains the
  L0's authority under its L1's contract.
- L2 still may not write project code, run project experiments, contact stakeholders, `git push`, or
  impersonate the owner.

## 6. Portfolio status changes recorded by this migration

- **South / Vault Vision moves from HOLD to ACTIVE** on the owner's 27 Dec instruction ("the first project
  is South"). Canon previously said HOLD, preserve, no swarm. This is an owner-directive change, not an
  agent inference. The Hack7 harness is the target of the "evolve the harness, make it model-agnostic"
  instruction.
- **RAG-RL remains HOLD** (owner: "on hold").
- **Medical Dataset** has two tracks: the official Track 1 (closed) and MED-RX-05, the five prescriptions.
  MED-RX-05 is blocked on owner visual + clinical review; no agent may mark it complete.
- **MediaCell** is closed for handoff; its remaining items are owner gates.

## 7. Contradictions found during migration — open, not resolved

1. `01_portfolio/project_registry.yaml` fleet truth ("execution layer DARK", all L0s closed, only L1-A
   idle-alive) is stale: 27 Dec returns prove L1-MC/SB/MED woke, and a live Paseo L0-SB with four VC2
   workers was observed running at 05:34 IST before the fleet went quiet again by 13:53 IST.
2. MediaCell: the registry cites manifest sha `e2905a0c…`; disk shows `df9271ed94fdd90a…` (167,259 B,
   1,244 lines). A registry hash inside a section that forbids fabricated hashes must be corrected.
3. MediaCell: the 27 Dec return claims `MEDIACELL_DELIVERABLE_2026-12-17.zip` "does not exist on disk" —
   false; it is at `mediaCell/work/mc007/packaging/delivery_backup/`, sha `516843ab…`, 1,384,688 B.
4. Theme A: the 27 Dec order required a genuinely new v2 master-rights table; the delivered
   `master_rights_table_title_level_v2_2026-12-27.csv` is byte-identical to the 26 Dec draft
   (`d22693b2…`). The re-anchor of rows 85 and 139 was not done.
5. Theme A: the ZEE protocol drop manifest is 7 entries in the registry and in L1-A's return, 8 on disk.
6. Theme B: the ordered return `L1B_TB_V14_EVAL_AND_RETRIEVAL_RETURN_2026-12-27.md` does not exist.
7. P05: the registry says alias retirement is open; the 27 Dec return says aliases were retired 25 Dec
   with no manifest to prove it.

These are L1 verification duties, not L2 edits.

## 8. Self-triggering

The L2 monitor loop runs on a schedule inside Orca (30-min in-session daemon `task 1b0b8195-2e48-49fc-a7bf-12703467a677/task-111` plus visible Orca UI daily evolution automation `9908e5c1-bb8a-46c2-8c89-a5d4c788ce7e`), replacing both the three colliding Paseo heartbeats and the paused headless `opencode.db` automations (`aut_2b69*`). Its standing job:
probe production, read new returns, verify claims against disk, wake nothing that is correctly waiting,
never inflate a roster, update `01_portfolio/CURRENT_LIVE_STATE.md` only on verified change, and stay
silent to the owner on a clean tick.
