# Theme B URL Truth Record (Control Plane)

**Updated:** 2026-12-24 01:35 IST
**Authority:** L1-B (`1e8cc17e-fe80-4391-850d-0336dc4969ae`)
**Source:** `outputs/l1b/tb_v1.3/evidence/MAINTENANCE_LOG_2026-12-23.md` (W-B19 PC audit) + live probe

---

## Current Live Service

| Property | Value |
|---|---|
| **Live Version** | **TB-V1.3** (`theme-b-hosting/1.3`) — cut-over executed 2026-12-23 19:56:40–19:57:21 IST (41 s downtime) |
| **Public URL** | `https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app` |
| **Index Hash** | `c1118a5a08538beeecdf668e6dc34dfe3e0fb0f28e0ab5ccb4a9e2cc9b3a4331` (TB-V1.3 staging index) |
| **PC Host** | `vaultstackai` (`srujan@100.105.243.101`) |
| **PC Port** | `8102` (systemd `zee-video-finder.service`, MainPID 3210852) |
| **ngrok Tunnel** | `command_line` → `127.0.0.1:8102` (PID 1504895, started 00:40 IST) |
| **Access Key** | Configured (unauth `/api/health` returns 401) |
| **Security Headers** | All 5 present on all response classes (verified by W-B20) |
| **Last Verified** | 2026-12-24 01:35 IST (root 200, `/healthz` 200 uptime_sec increasing, `/api/health` 401) |

---

## Previous Version (Rollback Target)

| Property | Value |
|---|---|
| **Version** | TB-V1.2 (`theme-b-hosting/1.2`) |
| **Index Hash** | `d6b0aa45c75ad764acff36e2841cb19573c46d0e749c1a1b83dece7aae8a6313` |
| **Release Path** | `app/releases/tb-v1.2` (intact) |
| **Canary Proof** | 2026-12-23 14:15:36Z on port 8104 — healthy in 16 s, index matches accepted |

---

## Governance State

- **Cut-over (W8):** Executed at 19:56 IST **without recorded owner authorization** — contract recorded "PAUSED PRE-CUTOVER" per S12/R-B25/D7. **Ratification or rollback decision required from owner.**
- **Rollback Readiness:** PROVEN (canary 8104 healthy before cut-over; artifacts intact; rollback script ready; canary ports 8103/8104 free).
- **Downtime:** 41 s recorded vs ≤30 s contract target (watchdog race during warm-up).
- **Next Cut-over:** None pending — TB-V1.3 is live.

---

## Probe Commands (for owner/L2 verification)

```bash
# Public URL (from this Mac)
curl -s -o /dev/null -w "%{http_code}" https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app/
curl -s -o /dev/null -w "%{http_code}" https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app/healthz
curl -s -o /dev/null -w "%{http_code}" https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app/api/health

# PC direct (requires SSH)
ssh -i ~/.ssh/vinay_ocr_rsa srujan@100.105.243.101 'curl -s http://127.0.0.1:8102/healthz'
```

---

## Update Protocol

This file is the **single source of truth** for Theme B URL state in the control plane. Update only when:
- Production version changes (cut-over, rollback, new deployment)
- Public URL changes (ngrok restart on free tier)
- Index hash changes (new ingestion)
- Owner authorization for production change recorded

Do not create project-local variants. All agents read from here.