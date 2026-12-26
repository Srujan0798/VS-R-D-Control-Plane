# OWNER TRAINING SESSION — 2026-12-23

**Format (protocol 05):** DOMAIN | TASK | GOAL | PILLAR STATUS
**Teacher:** L2 mentor · **Learner:** owner (Srujan) · **Mode:** teach-back without notes

| Field | Value |
|---|---|
| **DOMAIN** | Deployment and verification: proving a hosted product works from another machine |
| **TASK** | Given Theme B's TB-V1.2 hosting gate, derive how you would *prove* (not claim) that the app is reachable by Vinay on the VaultStack PC, and what you would accept as evidence |
| **GOAL** | Distinguish a local-only demo / copied code / open port from a verified external deployment; design the minimum evidence bundle that makes hosting true |
| **PILLAR STATUS** | Tier: deployment/security/observability — IN PROGRESS (Theme B W6/W7, Theme A W6/W7 executing now). Prior pillars: OS/Linux, networking baselines, architecture, data lineage, distributed systems, control plane, orchestration, evaluation — covered in sessions up to 21 Dec. Current gap: verification evidence design + failure-path testing. |

## 1. Fundamentals — what 'hosted' actually means

A service is hosted only when **five independent facts** hold. Each has a failure mode:

| Fact | Meaning | Typical lie / failure | Minimal proof |
|---|---|---|---|
| Process alive | server is running | started in a shell that died | `systemctl`/keepalive status + PID uptime |
| Local bind | listening on an interface | bound `127.0.0.1` only | `ss -ltnp` shows the port; local `curl` 200 |
| External route | a path from outside hits it | ngrok/port-forward expired | tunnel/route listing + request from a *second* machine/network |
| Application health | endpoint answers on real data | health returns static 200 without touching index | health JSON incl. index hash + version |
| Recovery | survives restart/crash | manual start only, dies overnight | stop → restart script → health again (bounded time) |

Invariant: **verification must originate from a different network vantage point than the server loopback.** Testing localhost on the same machine proves facts 1–2 only, never 3.

## 2. Worked example from today's real evidence on disk

- TB-V1.2 contract `W6` requires: VaultStack host, running services, frontend route, backend connectivity, corpus availability, health endpoint, external/manual access. `W7` requires tester guide + operator runbook + restart instructions.
- Disk evidence already produced:
  - Theme A `tools/gate_checks.py` / `hosting/start-hosted.sh|keeper.sh|stop-hosted.sh|status.sh|runbook.md` (commit `71f2829`) — scripts define how the service starts, stays alive, reports status and stops.
  - Theme A W5 frontend built and tested: 89/89 vitest pass, typecheck clean, build clean (`2e31df5`).
  - Theme B sealed evaluation ran against the live service at `http://127.0.0.1:18102` (108/108 queries, 0 failed) — this proves the **index+retrieval** path, and the log records service version/run ID and index SHA-256; it does *not* by itself prove external reachability.
- What the gate still demands before we may say 'hosted': G18–G21 for Theme A and the remote-reachability/restart checks for Theme B, executed against the VaultStack host and, for reachability, from outside the laptop.

## 3. Architect's derivation — why order matters

1. **Determinism first:** version/commit + hash of index/corpus. Without identity you cannot compare two runs or roll back.
2. **Local proof second:** service health, one full query with correct answer, one failure query (no-match/unsupported). Fail closed on errors rather than returning a fake result.
3. **Route third:** the external URL/tunnel is just another hop; verify it independently.
4. **Recovery fourth:** restart from documented commands only; if it doesn't come back, the deployment is a person not a system.
5. **Access/security fifth:** gated access; never put real contracts or patient content on a public route; no environment file committed.

## 4. Design / debug exercise (do before next session, ~20 min)

A colleague says: *'The Video RAG is hosted — I ran curl on the PC and got 200 ok.'* Two hours later Vinay opens the link and sees a blank page. List, in order, the six cheapest checks you would run, and for each name the layer (process/local bind/route/app/frontend/access) and the one command or artifact you need. Which one would you have demanded *before* accepting 'hosted'?

## 5. Teach-back requirement (no notes)

In your own words, 2 minutes, answer all four:
1. Why does a `200 ok` from loopback fail as proof of hosting?
2. What two fields in a health response make a success reproducible?
3. If results are wrong but latency is fast, which metric lied and which two metrics do you require instead?
4. What is the difference between 'service is hosted' and 'requirement is accepted' in our protocol?

Evaluator note: expected answers — (1) route hop + external vantage missing; (2) version/commit + index/corpus SHA; (3) latency alone; require retrieval quality on a frozen labelled set and honest failure-path results; (4) hosted = runtime/deployment evidence, accepted = L1 independent review of the whole version contract gates.

## 6. Next session

Owner training is L2's primary job under the 22 Dec protocol, but the immediate bottleneck is delivery: Theme A TA-V1.3 and Theme B TB-V1.2 are in flight. Training continues alongside, after the next completed L1 review.

