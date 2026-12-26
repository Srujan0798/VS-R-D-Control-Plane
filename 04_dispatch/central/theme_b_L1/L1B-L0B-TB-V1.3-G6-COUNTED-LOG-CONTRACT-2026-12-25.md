# L1B → L0B — TB-V1.3 G6 COUNTED-LOG CONTRACT (2026-12-25)

**From:** L1-B (Theme B product owner, `1e8cc17e-fe80-4391-850d-0336dc4969ae`)
**To:** L0-B `27d2e12e-290f-41eb-97b6-16a336888e0b` (reopened per protocol 00B — the Theme B loop does not stop)
**Scope:** ONE bounded non-gated evidence gap only: **G6 (B15 count reproducibility)**. Not a new version. No TB-V1.4 dispatch.

---

## 1. Gap being closed (evidence state 25 Dec 2026)

- G6 status: **DISPUTED / UNRESOLVED** (`L1B_MEASURED_CORRECTNESS_STATUS.md` lines 30 and 54 — both now agree).
- Only counted PASS file on disk: `ZEE/outputs/l1b/tb_v1.3/evidence/B15_prod_hosting_app_check.txt` — **89 PASS / 0 FAIL / 93 lines / 3,257 B** (L1-B recounted 25 Dec: `grep -c "^PASS"` = 89, `grep -c "^FAIL"` = 0, `wc -lc` = 93 lines / 3,257 B).
- The "104/104" figure exists only as a **quotation** inside `B15_REPRODUCIBILITY_CHECK.md` (mtime 24 Dec 03:06 IST, run_id `vaultstackai-8102-20261223T142702Z`). No separately counted 104-PASS log exists on disk — local evidence tree and PC release directory checked 25 Dec (no `check.json` anywhere).

## 2. Task (single, bounded)

Produce ONE archived, counted, machine-readable full log of the TB-V1.3 hosting app check so the 104/104 citation is either independently counted or stands DISPUTED:

**T1.** On the PC (`srujan@100.105.243.101`), from the production release copy `/home/srujan/zee-video-finder/app/releases/tb-v1.3/video_finder/backend/`, READ the script's argparse first, then run the existing check script in its read-only probe mode with the machine-readable output flag, e.g.:

```
python3 hosting_app_check.py \
  --base-url https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app \
  --access-key-file /home/srujan/zee-video-finder/app/secrets/access.key \
  --latency-repeats 1 \
  --out check_<runid>.json
```

(Exact flag names per the script's own argparse — `hosting_app_check.py`, HEAD `629809c`, same on local and PC. Adapt if flags differ. `--latency-repeats 1` keeps within the ngrok 60 req/min limit, per W-STAB-06 precedent.)

**T2.** Archive BOTH artifacts to `ZEE/outputs/l1b/tb_v1.3/evidence/` (local):
- Full stdout capture including the JSON summary footer → `B15_full_rerun_<runid>.txt`
- The `--out` JSON file → `B15_full_rerun_<runid>.json`

(`<runid>` = the run_id the script itself prints. Do not hand-edit either artifact.)

**T3.** In the completion report, for EACH artifact give: exact path, byte size, sha256, and grep-counted `^PASS` / `^FAIL` line counts — each with the command and its exit code shown verbatim.

## 3. Hard limits (unchanged)

- **No restart / cut-over / rollback** of the live host. The check is read-only HTTP GET/HEAD as the script defines; nothing else touches production.
- **No code changes anywhere.** HSTS (G5) stays for a future code-touching version. **A5/A8 stays NOT MEASURED — do NOT run the eval harness.**
- No `git push`, no `rm`, no keys printed (pass the key via file flag only; never echo or quote it).
- No contact with Vinay, Nilesh, or Harshil.
- **No fabricated counts:** every number in the report must come from a command whose output is shown.
- L0-B owns routing and execution shape (run directly in your session or decompose to your own workers; report truthful desired/launched/alive/productive counts per 00B §8 — do not spin busywork workers for a single bounded task).

## 4. Completion report

Write ONE report to `/Users/srujansai/Desktop/ZEE/04_dispatch/outbox/L0B-G6-COUNTED-LOG-COMPLETION-2026-12-25.md` containing (00B §8 shape): contract ID; task graph; outputs (paths / sizes / sha256 / counts with commands + exit codes); failures/retries; exact incomplete work and next step. **Do NOT declare G6 resolved** — L1-B reviews the archived log and decides the status change.

## 5. Bounds

One run of the check script (≈104 probes at ≤60 req/min, ~2 minutes). If the run fails or the script errors, report the failure verbatim with exit code — do not loop retries beyond 2 attempts.
