# THEME A — L1 ops note (execution recipe + failure modes)

**Written:** 2026-12-22 · **Author:** THEME-A-L1 · **Scope:** dispatching and supervising a
Level-0 execution lead in the ZEE project (`/Users/srujansai/Desktop/ZEE`), workspace `wks_b6bb33db51071719`.

This is a note to the next L1, not a protocol. It records what actually worked and what
actually broke, so the next dispatch does not rediscover them.

---

## 1. Give L0 an objective finish line, not a task list

The single highest-leverage move was identifying an existing **machine-checkable
definition of done** and putting it in the contract as *the* completion criterion:

```
cd <lane> && /usr/local/bin/python3 tools/gate_checks.py   →  all_pass=True, exit 0
```

That harness already encoded the 11 acceptance gates, the exact artefact filenames,
column headers, token strings and JSON shapes each gate required. It turned
"production level" into something countable, and it made L0's own report verifiable
without me re-reading the product.

Two rules made it trustworthy:
- the contract said explicitly: **satisfy it honestly; do not weaken it and do not edit it to go green**;
- L1 must then re-run it independently rather than trust the reported result.

Without an objective gate, L0 reports "done" and L1 has to re-derive everything by hand.

## 2. A failed gate check is a spec, not a bug

Reading `tools/gate_checks.py` before dispatching gave me the exact missing set
before L0 started, and let me write the contract as "here is precisely what is
missing" instead of "here is a vague brief". When L0 later hit a check it could not
pass, it read the checker and discovered the cause each time — a wrong path index,
a stale harness assumption, a null field dropped by a dict update.

**Lesson:** point the L0 at the checker early and tell it the checker is the spec.

## 3. Minimax-code route: never `Read` a large file whole

**Observed:** a full `Read` of a ~1,000-line Python file killed the L0 turn with
`Internal error: MiniMax Code Runtime failed: Request timed out.` The agent went to
`error` status mid-work.

**Fix (worked):** revive the same agent with `send_agent_prompt` and instruct it to
read large files in ~150-line slices via `sed -n '1,160p' FILE`, and to background any
command that may run for minutes (pytest over a corpus, a vite build, a Playwright run,
OCR of a scanned PDF) with output redirected to a log file it then polls.

The revived session kept its context and completed the whole version. **Revive before
re-creating** — a fresh agent loses the state that the dead one had already built.

**Same route, second timeout — this time after completion.** The L0 finished the
D8/D9 documentation follow-up, delivered its final report, and *then* the route timed
out again and the agent went to `error` status. The delivered state was untouched:
the gate still returned `all_pass=True`, the 12 immutable runs still verified, no
zero-byte or partially-written file was left behind, and the L1 return file was still
byte-identical to its ZEE copy.

**Lesson: an `error` status is not evidence of lost work — verify before you react.**
Re-run the gate and diff the artefacts; only revive or re-dispatch if something is
actually missing. Reviving an agent that has nothing left to do is pure churn, and a
`route dead` reflex fired reflexively is how lanes get restarted for no reason.

## 4. Route failures are reroute events, never stop events

A dead provider route must never end a lane. When the route dies: revive the session
once with a narrowed instruction; if it dies again, reroute the remaining work to a
live provider immediately and keep going. Do not wait for an approval to reroute.

**Also:** a previous L0 on a dead route can leave workers whose parent is the dead
agent. Those workers may still be resumable on a live route. Check the agent list by
status (`running` / `initializing`) rather than assuming a title means a dead worker.

## 5. Immutability needs a baseline, and L1 must take its own

The 12 immutable run directories had to prove they were untouched across a multi-agent
session. Two things made that airtight:
- **L1 took its own before/after snapshots** (`l1_immutable_snapshot_after_L0.json`)
  rather than accepting the executor's own claim.
- `runs/TA-*/SHA256SUMS` verified per-directory, so "the tree looks the same" was
  replaced by "every file in every run still hashes to its recorded digest".

**Watch for a real race:** a worker that starts a server with the default runs dir
will write into the immutable store while another worker snapshots it. That produced a
transient 13th run directory and a spurious regression-test failure. Point test
servers at a throwaway dir. Baseline comparison should also record *which* files
differ, so a pre-existing delta is not misattributed to the current session.

## 6. L1 must review code structure, not just function

The stakeholder asked for "production level code, how to structure it" — so function
passing is not sufficient. Cheap, high-signal checks that caught real issues:

- `ruff check` per directory, split by tree: it separated *new* code from *frozen*
  code instantly (new layer clean, frozen engine carrying 34 findings).
- module line counts and a file listing: finds a 900-line god-module and a
  component-directory that is secretly one file.
- `grep` for `print(`, `TODO`, `FIXME`, `HACK`: distinguishes intended output
  (a CLI's own output, a server startup banner) from debug leftovers.
- co-located test files next to the modules they test.

**Do not "fix" frozen code to satisfy a lint bar.** Fixing it would bump the engine
version and invalidate the baseline. Record it as a numbered defect with the
measurement and carry it to the next version. That is the honest outcome.

## 7. Reconcile the shipped artefacts against the reports

The completion report and the shipped files can drift apart. Compare the defect count
in the report with the defect headings actually in the shipped defect list — they
disagreed once (D8 existed only in the report). A shipped file is what a stakeholder
reads; a report is a claim about the shipped file. They must agree.

## 8. What L1 should do with its own verification

Re-derive the central claims **against a fresh copy** of the release tree, using L1's
own script, not the executor's tooling. Copy the tree to a temp dir, launch it there,
exercise the real user journey, then tear it down. This catches "it works in the
working tree" failures, and it is the only way to honestly say *reproducible from a
clean setup*. Keep that script as a durable artefact — it is reusable for the next
version.

---

## Reusable checklist

- [ ] Read the L0 protocol, the version contract, and the executor's prior state before dispatching.
- [ ] Find or build an objective, machine-checkable finish line; put it in the contract as the definition of done.
- [ ] Write the contract to disk, mirror it into the project inbox, hash it, and put the **entire** completion in **one** message.
- [ ] State the verified current state precisely (what exists, what is missing) so L0 continues instead of restarting.
- [ ] Give the live routes and the dead routes explicitly.
- [ ] Brief the L0 on chunked reads, backgrounded long commands, and reroute-on-failure.
- [ ] Take your own immutability snapshot before and after.
- [ ] Re-run the gate yourself; then re-derive the central claims independently from a fresh copy.
- [ ] Review code structure and quality, and report lint debt in frozen code as a numbered defect rather than silently fixing it.
- [ ] Reconcile the completion report against the shipped files.
- [ ] Write the return file mapping every acceptance gate to a command and an output; mirror it byte-identically into the project.
- [ ] Send exactly one milestone report upstream, with what is **not** claimed stated plainly.
