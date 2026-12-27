# L2 Owner Training — Harness Migration, Split-Brain Prevention & Supervision Topology (27 Dec 2026)

**DOMAIN:** Control Planes, Distributed Systems & Agent Orchestration
**TASK:** Migrating Paseo + Hermes → Orca Without Losing Memory, Causing Dual-L2 Collisions, or Violating G-PHI
**GOAL:** Understand why headless DB sessions failed visibility, how split-brain crons corrupt canonical files, and how file-backed state lets you delete any agent runtime safely.
**PILLAR STATUS:** Pillars 6 (Control Planes & Reconciliation), 7 (Orchestration & Agent Hierarchies), 10 (Security / Privacy / Observability) — **ACTIVE**

---

## 1. What Happened (Verified Facts)

1. **The first migration (13:54–14:03 IST) exported Paseo data cleanly, yet left the fleet invisible and broken:** it spawned headless `opencode.db` sessions on exhausted/broken routes (`groq` 8k TPM limit vs ~41k context, `nvidia` 404, `MiniMax-M4` quota) and created `opencode.db` automations that Orca cannot display or observe.
2. **A ghost cron kept firing against the wrong L2:** `aut_2b69e9279001kJv14mnCq8kudX` fired at `14:29:35 IST` targeting `ses_d4b305622ffe5UDNNmWfV7Gch7` after ownership had already shifted to Orca (`bda7c648-8a28-497e-be3f-09980d6cc3f6`) — the exact same **split-brain writer** hazard seen earlier with Paseo's three colliding heartbeats.
3. **Three backup/boundary gaps remained before deleting Paseo:** (a) 12 medical-lane transcripts sat inside `VS R&D CP` instead of `Med Dataset`, (b) Hermes memories/rules/redacted config (`~/.hermes`) had not been exported, and (c) the `14:00 IST` Paseo DB delta plus 985 MB `models/local-speech`, daemon logs, and metadata directories were missing from `/Users/srujansai/Desktop/_paseo_binary_backup_2026-12-27/`.

## 2. Three Reusable Systems Principles

### Principle A — Control-Plane Plane vs. UI/Runtime Visibility
An entry in a SQLite database (`opencode.db`) is *not* a managed runtime worker unless your active supervisor (`Orca`) owns, displays, and can restart it. Always verify **live topology through the supervisor's own read API** (`orca agent list`, `orca worktree ps`, `orca automations list`) — never from the script that ran `INSERT`.

### Principle B — Single-Writer Ownership & Split-Brain Cron Fencing
Two schedulers pointing at the same mutable state (`CURRENT_LIVE_STATE.md`, `project_registry.yaml`, `L2_ACTIVE_ORDER.md`) will race, overwrite, and emit contradictory wakes. **Whenever migrating schedulers, fence/pause the old scheduler (`status='paused'`) before declaring the new one authoritative.**

### Principle C — Files as Durable State, Sessions as Disposable Caches
Every session ID (`2a3aa31c`, `ses_d4b3…`, `bda7c648…`) is ephemeral. Because `raw.md` (`O-0001..O-1250`), `00_SOURCE_VAULT/`, `02_memory/{paseo,hermes,orca}_export_2026-12-27/`, `04_dispatch/outbox/`, and `05_returns/` are plain hashed files (with G-PHI clinical transcripts isolated inside `Med Dataset`), you can delete Paseo whenever you want without losing institutional memory.

## 3. Concrete Architecture Now Live

- **L2 (`VS-L2-ORCHESTRATOR`):** `VS R&D CP` (`antigravity`), monitored every 30 min via Orca daemon schedule + daily `09:30 IST` Orca UI automation (`9908e5c1…`).
- **6 visible L1 windows beside L2 (`VS R&D CP`):** `L1-SOUTH`, `L1-B`, `L1-A`, `L1-SB`, `L1-MED`, `L1-MC` — balanced across healthy `antigravity` and `codex` accounts so one quota hit cannot darken the whole fleet.
- **5 visible L0 windows inside their project workspaces:** `South`, `ZEE` (×2: Theme B & Theme A), `Media Second Brain`, `Med Dataset`. (`MediaCell` has no L0; `RAG-RL` has 0 windows on `HOLD`.)

## 4. Teach-Back Question (Answer Without Notes)

If you switched from Orca to a brand-new harness tomorrow, what **three** concrete actions guarantee zero lost memory, zero duplicate cron writers, and zero G-PHI leakage?
