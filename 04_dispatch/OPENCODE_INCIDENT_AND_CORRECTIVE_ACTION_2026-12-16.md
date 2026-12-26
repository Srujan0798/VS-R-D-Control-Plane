# OpenCode incident and corrective action — 2026-12-16

## Verified incident evidence

- Paseo daemon log `~/.paseo/20261216-0807-01-daemon.log` records `ECONNREFUSED 127.0.0.1:49374` and multiple agent transport failures at **2026-12-15 21:21:47 UTC / 2026-12-16 02:51:47 IST**.
- `~/.paseo/daemon.log` records another shared-service refusal at **2026-12-16 02:38:14 UTC / 08:08:14 IST**. A replacement manual process appears at **08:08:19 IST**; Paseo logs `Using existing OpenCode v2 server` at 08:08:26.
- The manual process was `/opt/homebrew/Cellar/opencode-v2/2.5.1/bin/opencode serve --service`, PID 41984, parented to an interactive `opencode` process. This was not the owned Paseo lifecycle.
- The process/listener was live during the later audit. Four separate Paseo-owned `opencode serve --hostname 127.0.0.1 --port 0` processes were also live on dynamic ports 52077, 60038, 61690 and 61691.
- Disk free space during the audit was approximately 58 GiB; no evidence supports an out-of-memory or port-conflict explanation for the recorded 08:08 refusal. The precise prior process exit reason is **not present in the inspected logs** and is therefore recorded as unknown, not invented.

## Root design fault

Multiple agents shared one manually managed/discovered service at a fixed port. A single connection refusal propagated into a portfolio-wide red/error cascade. The error was a **local harness transport failure**, not proof that every model/provider or every task failed.

## Corrective action executed

1. `~/.paseo/config.json` gives both `opencode` and isolated `nvidia-nim` non-empty provider environments, which Paseo's `selectOpenCodeService()` maps to `kind: "owned"` instead of discovered service mode.
2. Paseo's actual `V2Runtime.start` implementation was inspected: it starts `opencode serve --hostname 127.0.0.1 --port 0`, imposes a 30-second startup bound, generates an isolated password, and performs authenticated `client.server.info` readiness before use.
3. Failed owned generations are removed from the live generation set; the next `acquire()` creates a fresh dynamic-port server. Existing task/session checkpoints remain on disk. This is on-demand controlled recovery, not an infinite restart loop.
4. The recurring L2 schedule `31f1c2d9` now runs on isolated `nvidia-nim`, not OpenCode. Its current assigned model is `nvidia/minimaxai/minimax-m3.1-flash`, which passed real inference at 0.63 seconds. L2 therefore remains able to recover the hierarchy during an OpenCode outage.
5. `scripts/runtime_health_check.py` records process identity, listeners, independent L2 state and an append-only event log. Three consecutive unhealthy checks open a circuit breaker for new OpenCode dispatch rather than marking all agents failed.
6. The legacy fixed-port process is not killed underneath older active sessions. It is marked `new_dispatch_allowed=false` and left only to drain existing work. New owned sessions no longer require it.
7. Failed/duplicate scheduled bosses and workspaces were archived under `04_dispatch/AGENT_HYGIENE_MANIFEST_2026-12-16.json`; active cells were resumed from checkpoints.

## Current verification

`04_dispatch/RUNTIME_HEALTH_DASHBOARD.json` reports `HEALTHY`, circuit breaker `CLOSED`, four owned dynamic listeners, and the independent NVIDIA-NIM L2 running. The configuration, readiness path and recovery behavior were verified against actual Paseo source and live processes—not inferred from the absence of an error message.
