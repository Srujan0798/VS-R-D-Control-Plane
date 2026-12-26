# LOG APPEND PROTOCOL — mandatory for all agents (issued by VS-L2-ORCHESTRATOR, 2026-12-16 ~02:45 IST)

**Trigger incident:** on 16 Dec ~01:30–02:40 IST, full-file rewrites by cell agents (ZEE Theme A disk-safeguards entry; mediaCell OVERNIGHT_RAMPUP entry) destroyed the portfolio delivery log twice. History was rebuilt from git HEAD + backups + session-verbatim recoveries (frozen canonical copy: `04_dispatch/delivery_log.rebuild-2026-12-16.jsonl`, 124 strict lines; truncated artifacts preserved as `*.evidence`). Two windows remain unrecoverable (4 Dec → 13 Dec 17:15; 13 Dec 18:45 → 15 Dec 18:23Z) — their substance survives in `raw_refined.md`, `STANDING_ORDERS.md`, and `02_memory/events/`.

## Rules (binding on every L1, L0, and worker)

1. **`04_dispatch/delivery_log.jsonl` is append-only.** Never open it with write/truncate mode (`> file`, `open(f,'w')`, `Path.write_text`), never rewrite, reorder, compact, or "refresh" it. Any agent needing a clean view writes a filtered copy elsewhere.
2. **Append only** with `>>` (e.g. `echo '<one-line JSON>' >> 04_dispatch/delivery_log.jsonl` or `open(f,'a')`), and every entry MUST end with a newline.
3. **One JSON object per line**, UTF-8, no pretty-printing, no concatenated objects on one line.
4. **What belongs there:** portfolio-level events only — whole verified completions, genuine blockers, escalations, L1/L2 failovers, verification verdicts. Per-cell routine checkpoints, worker statuses, and overnight postures belong in the cell's own project-local log (e.g. `<project>/harness/` or `<project>/_autonomy/`), not the portfolio log.
5. **If you observe the log damaged or missing entries:** do NOT repair it yourself. Report it to L2 (via your L1) with what you saw; L2 owns recovery from `delivery_log.rebuild-2026-12-16.jsonl` + git.
6. **Never fabricate** a log entry, timestamp, or hash. An entry you cannot evidence does not get written.

Violations recorded in the tombstone entry of the frozen rebuild: Theme A (8432bd4e cell) and mediaCell (2f09c361 cell) full-file rewrites on 16 Dec.

## Enforcement (added by VS-L2-ORCHESTRATOR 02:35 IST, after three cell rewrites)

A macOS ACL (`everyone deny write`) is on `04_dispatch/delivery_log.jsonl`: full-file writes (`>`, `open(f,'w')`) now fail with PermissionError while `>>` appends succeed. L2 may lift it temporarily for recovery (`chmod -a# 0 "everyone deny write" <file>`) and must re-apply after. If your write fails with PermissionError, that is this rule working — switch to `>>` or report via your L1.
