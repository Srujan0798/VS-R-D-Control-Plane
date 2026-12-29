# 22 — WORKSPACE ELITE PROTOCOL (WEP) v1 — 2026-12-29

Status: GOVERNING for hierarchy, versioning and message discipline. Issued by L2 (`VS-L2-ORCHESTRATOR`, Orca bot
`vs-R&D control plane`) from owner concern **O-1254** (`00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt`,
sha256 `d224d3729f799aadba47cd71d07b792a4d66697cb925346b9c1eff84f89eaf9b`). Earlier protocols 00–21 stay in force where
they don't conflict. Registry: `01_portfolio/WORKSPACE_ELITE_REGISTRY.yaml`.

## 1. Names (owner: "keep it as Workspace Elite … make a name for these")

| Term | Meaning |
|---|---|
| **Workspace Elite (WE)** | One unit of work: its workspace(s) + worktrees + workflows + pipelines + one L1 + one L0 + 5–10 workers + a version ladder + an evidence ledger. |
| **Project Elite** | A WE that ships a product into one project workspace (e.g. ZEE Theme B). |
| **Capability Elite** | A cross-cutting WE that lives in the control plane and improves every Project Elite (e.g. model routing, commercialization). |
| **Workspace Elite Control Plane (WECP)** | `VS R&D CP` — the home of L2 and every L1, the Source Vault, the registry, and all contracts/returns. |
| **Workspace Elite Protocol (WEP)** | This document. |

## 2. Hierarchy and where each level lives (owner must SEE all of them in Orca)

```mermaid
flowchart TD
  L2["L2 — WECP (VS R&D CP): evolves the control plane and all WEs"] -->|"one full project pack, once"| L1["L1 per WE — lives in VS R&D CP"]
  L1 -->|"version contract vN"| L0["L0 per WE — lives in the project workspace"]
  L0 -->|"bounded lane specs"| W["5–10 workers — project workspace"]
  W -->|"worker_done + evidence"| L0
  L0 -->|"once, when vN is whole"| L1
  L1 -->|"once, when vN return is written"| L2
```

- **L2** gives each L1 the entire project pack **once**, then spends its time on the WECP and the WE portfolio. L2 does
  not read project detail on L1's behalf and does not write project code.
- **L1** lives in the CP beside L2. It owns the WE's intellect: it grinds every concern, call, chat and official source
  for its WE in a loop, issues **vN** to L0, monitors that L0 really dispatched, and writes **vN+1** while vN runs.
- **L0** lives in the project workspace. It turns vN into 5–10 bounded worker lanes, starts them as visible Orca
  workers, keeps reading project files, kills weak work, and returns to L1 only when vN is whole.
- **Workers** live in the project workspace, own one lane and one output directory each, and report to L0 only.

## 3. Version ladder (the recursive loop)

1. L1 issues `L0-<WE>-CONTRACT-V<n>-<date>.md` (version-level detail, acceptance criteria, evidence rules, skills).
2. L0 swarms; workers deliver; red-team lane attacks; L0 integrates.
3. **While (2) runs**, L1 re-reads the corpus and market and drafts `…-V<n+1>-…`.
4. L0 returns vN once → L1 verifies with commands → L1 writes `05_returns/<lane>/L1-<WE>-RETURN-V<n>-<date>.md` →
   L1 sends vN+1 to L0 at once → L1 messages L2 once.
5. Repeat. There is no "done" — only the next version (O-1253: never claim completion).

## 4. Message discipline (owner: "it should not continuously message and deviate it")

- Upward messages happen only at version boundaries or on a genuine blocker that the sender cannot decide.
- No progress streams, no acknowledgements, no reassurance pings. Status lives in files (`05_returns/`, project
  `outputs/`), not in chat.
- L2 reads state from files and `orca worktree ps` / `orca orchestration worker-show`, not by asking.

## 5. COMMANDMENT — bet-your-life rule (core rule, owner verbatim: "they could bet their life for us. They will kill it. They will make another variant … If it came unnecessary, it will die")

1. Every deliverable must be one its author would bet its life on: a reproducible command, path, hash or measured number —
   otherwise `NOT MEASURED`.
2. L0 kills weak, fabricated or unnecessary output and spawns a **variant** worker on that lane.
3. A lane that proves unnecessary is stopped. No zombie workers, no busywork, no padded counts.
4. The same rule binds L1→L0 and L2→L1.

## 6. Skills each level names and uses (L0 writes them into every worker spec)

ECC pack (`~/.config/opencode/skills/`, `~/.qwen/.agents/skills/everything-claude-code`), Agent-Reach
(`github.com/Panniantong/Agent-Reach`), last30days (`github.com/mvanhorn/last30days-skill`), Karpathy skills
(`github.com/benfngu/karpathy-claude-skills`), gbrain (Garry Tan; upstream to locate), Hack7 harness
(`09_hack7_adaptation/`), graphify, re0-loop, factchk, mandela. Third-party skills not on disk are cloned into the
project's `_shared/tools/`, never into the CP; a worker reports path + commit before claiming use.

## 7. Visibility check (L2 runs it each tick)

- **Mandatory `--keep-open`:** every `orca orchestration worker-start` call (L1 starting L0 and L0 starting its 5–10 workers) MUST include `--keep-open` so finished worker tabs remain visible in the workspace tab bar (`orca agent list --json`) instead of auto-closing.
- `scripts/wep_control_plane_probe.py` — checks `orca worktree ps --json` and `orca agent list --json` (secret-safe) for L0 + ≥5 visible worker tabs on an active Project Elite, and flags any `failed`/`error` tab for immediate failover.
- Fewer than 5 workers on an active Project Elite, or an L0 idle without a returned version, is an L2 finding.

## 8. Hard limits (unchanged; "bypass access" in O-1254 does not lift them)

G-PHI; no external contact with Vinay/Nilesh/Harshil (drafts only); no `git push`; no credential printing; no
destructive action on raw originals; no privilege escalation on hosts or other people's files.

## 9. Verified Operational Resolutions & Guardrails (added 2026-12-29)

1. **Corpus-resolved owner dictation terms (`06_reports/2026-12-29_L2_FULL_HISTORY_CONCERN_AND_BACKUP_AUDIT.md`):**
   - `"Hack 1?"` → **Hack7 Harness OS** (`raw.md:91245`, `"hacks on harness"`, `WE-01`).
   - `"Arc 11, Arc, Arc L2"` → **Orca L1 / Orca / Orca L2 Supervision Topology** (`raw.md:91245`, `"ARC L2 process"`, `WE-02`; cross-noted with YC RFS #11 `"Own Your Intelligence"` in `AirG.A.P`).
   - Earliest ZEE Video-RAG concern anchor in `raw.md`: **`O-0568`** (`raw.md:28473`).
2. **Verified skill recipe paths (`01_portfolio/SKILL_CAPABILITY_REGISTRY_2026-12-29.json`):**
   - `Agent-Reach`, `Last 30 Days`, `Karpathy Skills`, and Garry Tan `gstack` exist read-only as Hack7 recipes under `/Users/srujansai/Desktop/South/harness/kb/recipes/w1-{agent-reach,real-agent-reach,last-30-days,karpathy-skills,real-karpathy-discipline-applied,gstack,real-gstack}`. Standalone `gbrain` repo is `NOT_FOUND_ON_DISK` locally.
   - Live installed packs: `~/.agents/skills/` (79 dirs), `~/.codex/plugins/cache/ecc/ecc/2.2.3/skills/` (329 dirs), `~/.config/opencode/skills/` (217 dirs), and `09_hack7_adaptation/` (7 files).
3. **Mandatory G-PHI WhatsApp-ZIP rule:**
   - `WhatsApp Chat with Vinay Gahlot.zip` contains 5 `MED-RX-05` clinical prescription images (`IMG-20261215-WA0002.jpg` through `IMG-20261215-WA0006.jpg`). Agents must NEVER extract, copy, open, or inspect those members outside `/Users/srujansai/Desktop/Med Dataset`. Only approved text/non-clinical members may be extracted.
4. **Mandatory secret-safe roster inspection rule:**
   - Never run unfiltered `orca worktree ps` (unrelated session prompts may carry credential-shaped text, as observed in escalation `msg_b3ac0430cbf6`). Always run `scripts/wep_control_plane_probe.py` or `orca worktree ps --json` while dropping `prompt`, `lastAsked`, `lastSaid`, `lastAssistantMessage`, `toolInput`, `preview`, and `comment`.
5. **Mandatory `--keep-open` tab visibility & automatic model failover (added 2026-12-29 after owner Item 7 directive `e48`; updated 14:55 IST after live `codex` quota exhaustion):**
   - Pass `--keep-open` on every `orca orchestration worker-start` so owner always sees L0 + 5–10 worker tabs in the project workspace tab bar.
   - **Live runtime failover (2026-12-29 14:52 IST):** All saved `codex` accounts hit monthly usage limit (`resetsAt: 2027-01-27T05:08:22Z`). Primary worker runtime automatically failed over to **`--agent opencode`** spread across:
     - `nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b` (~5.7s, main key)
     - `nvds/nvidia/nemotron-3.5-super-vl-120b-a12b` (~5.8s, Account 2 key)
     - `freellmapi/auto` (local router across 327 models)
     - `nvidia/thinkingmachines/inkling-2-mini` (~7.4s) & `nvds/thinkingmachines/inkling-2-mini` (~8.6s)
     - `nvidia|nvds/qwen/qwen4-35b-a3b` (batch/reasoning only)
   - **Forbidden routes:** `codex` (exhausted until 2027-01-27), `claude` (429), CLI `antigravity` (license error), `openrouter/*` (0 credits), NVIDIA `kimi-k3.1-pro` / `minimax-m3.1-flash` / `nemotron-3-ultra-550b-a55b` (504/404).
