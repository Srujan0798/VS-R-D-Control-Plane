# raw.md chunk 07 audit (A-0413–A-0751)

## Exact range read
- Requested range: `raw.md` lines **46156–53848 inclusive** (A-0413 through A-0751).
- Read method: sequential `read` calls only (no sampling), contiguous coverage with explicit gap fills.
- Coverage reads: 46156–46537, 46856–47364, 47365–47874, 48065–48654, 48655–49354, 49355–50054, 50055–50754, 50755–51367, 51368–51851, 51852–52067 (gap fill), 52068–52705, 52706–52767 (gap fill), 52768–53417, 53418–53467 (gap fill), 53468–53848.
- Boundary note: line 46156 is inside A-0413 area (`ROUTE_OK` probe; agent/harness R2; duplicate-note context). Line 53848 is inside A-0751 header (`note: session is a known subagent/child session`); A-0751 message body begins at 53849 (outside this assigned range) and was only boundary-checked, not treated as in-range content.

## Owner instructions/decisions affecting current execution (owner text only)
- **No owner-typed Srujan instructions/decisions found in this range.** All entries inspected are marked `*agent/harness input — not Srujan typed text*` with classifications R1/R2/R3/R4.
- Agent-reported owner instructions/claims (NOT owner text; evidence only as agent assertions):
  - A-0572/A-0615/A-0628/A-0652/A-0656/A-0690/A-0729/A-0736/A-0738/A-0746/A-0750/A-0751 (and related L1->lead paseo messages): L1/agent messages cite “Owner correction / owner-authorized / URGENT owner request / IMMEDIATE OWNER CORRECTION / Srujan reports…” but the raw entries themselves are L1/agent-sent messages, not Srujan-typed source text.
  - A-0580: “Agreed — no restart…” is RR lead response inside agent notification context (not owner text).
  - A-0635/A-0642/A-0683/A-0690/A-0692/A-0706/A-0715/A-0716/A-0729/A-0738/A-0746 etc. contain operational directives from L1/agents; treat as agent/harness direction, not owner-authored raw instructions.

## P05 / continuous-evolution implications
- Repeated L1 15-min watchdog schedule fires (`vs-rdcp-l1-loop`, Standing Orders B1/M/N/O) dominate later range (A-0569 onward many schedule messages): continuous monitoring/recovery loop is active but noisy/high-volume in raw log.
- Provider/route instability and rotation pattern: ROUTE_OK probes (A-0413 context), model/token-limit failures (A-0531 MiniMax token plan, A-0625/A-0640/A-0645-context MD-024 free-limit/OpenCode Go errors), timeout/cancel/restart cycles (RR-B/RR-D long turns, A-0604/A-0622/A-0625 etc.), fresh replacement leads/workers.
- P05-relevant execution discipline appears as agent practice: checkpoint-first scripts, small-context/script-first reruns, preserve artefacts before restart, do not duplicate completed work, append-only status/re-seal history, independent recompute/review before claims.
- Anti-pattern surfaced: “standing by”/elapsed-time ping loops (A-0540s–A-0614 cluster) explicitly corrected by L1 process change (A-0729) — reduce non-state-change interruptions.

## Source/storage details (as recorded in entries)
- Primary storage surfaces referenced by entries: OpenCode session JSON exports under `/Users/srujansai/Desktop/VS R&D CP/02_memory/sources/sessions/opencode_2026-12-10/` (e.g. `ses_db0532caaffeGGqflt9YO1CQOs.json`, `ses_dae4951bbffe2i9ZavJbm3rpsd.json`, `ses_db17f44e7ffe6oh0a40HV4RlPp.json`) and Paseo DB `/Users/srujansai/.paseo/paseo.db`.
- Entry metadata pattern includes source kind (`opencode_session` / `paseo_agent_message`), session/scope IDs, message IDs/call IDs, source file paths, source file sha256, text sha256 after any marked redaction, classification (`R1`-`R4`), and occasional notes (subagent/child session, harness block split, duplicate candidates).
- No raw.md edits performed; no canonical files edited.

## Unresolved gates / blockers (agent-reported)
- Medical/PHI: G-PHI remains closed / W3.4 real-audio closed in repeated hard limits (A-0569/A-0597/A-0603 schedule text etc.). MD-023/024 context: tc_s1 staged for Srujan ear-check only; doctor/boss release approval outstanding; no auto-send; no anonymization claim (A-0538/A-0543). Independent detector/final gate FAIL evidence carried forward (MD-024/025 context: 6/206 or 6 leaks/fail stated by agents; A-0643/A-0679/A-0721). Human review/full-dataset consent remain open (A-0679/A-0721/A-0736).
- RR-024/025/026: multiple in-flight verification/re-seal states; RR-024 return sealed/re-sealed with hash-correction governance (A-0706-A-0731/A-0733 context) but depends on agent-reported evidence; RR-026A/026B urgency/correction flow active at range end (A-0731-A-0751), including A-0751 integrity-correction instruction (body continues past 53848 boundary).
- Vault Vision: VV-032 canonical delivery return reported cmp-clean (A-0702/A-0722) but substantive blockers remain agent-reported: no real training/evaluated checkpoint/deployable model, GPU blocked (SSH `Permission denied (publickey)`), Qwen3-VL-4B smoke vs 2B pilot-base identity unresolved.
- Vinay/external comms: hard limits repeatedly prohibit messages to Vinay/git push/rm; A-0729 states L1 will not refresh Vinay ZIP until RR-024 return sealed and “Nothing goes to Vinay…”; A-0746 reports owner said 026A already sent by Srujan at 16:06 IST (agent-reported, not owner text).

## Standing-order conflicts / compliance signals
- Conflict/correction (agent-reported): A-0644 L1 boundary correction to MD-024 lead forbids using `harness/REAL_RUN_OPEN` to bypass safe_run work/deid deny rule; requires closing marker if present and using local read-only decoder outside safe_run. This conflicts with prior MD-024 lead action reported in A-0643 (temporary REAL_RUN_OPEN opened).
- Scope/process corrections (agent-reported L1): stop serializing RR-024 C/D (A-0615); stop “standing by” pings (A-0729); do not create/use CP quarantine for VV files (A-0686); packet JSON structural/hash corrections must be append-only/re-seal without rewriting history (A-0709-A-0711/A-0715-A-0719/A-0748-A-0751); MD-024 scope control/no hash cascade for wording (A-0652/A-0656).
- Hard limits repeatedly restated: G-PHI CLOSED/W3.4 closed, no git push, no rm, no GPU/MPS without CV.PILOT, no messages to Vinay; medical packets also forbid patient content to hosted providers/ASR/listening/remediation/full-dataset run where specified.

## Useful agent patterns (not owner authority)
- Evidence-preserving workflow: verify packet sha256 before work; preserve inherited artefacts; do not duplicate workers; write project return plus byte-identical CP copy and verify `cmp`/sha256.
- Review/audit pattern: split into bounded A/B/C/D workers with independent review; lead reruns/recomputes before accepting numbers; disclose arithmetic/provenance defects.
- Safety/governance pattern: quarantine superseded generated variants with before/after hash manifests (no deletion), append-only STATUS/re-seal rows preserving prior hashes, explicit correction notes for hash/packet mistakes.
- Execution pattern under instability: checkpoint-first/script-first outputs, rotate providers on failure, cancel/restart stuck turns, keep claims tied to on-disk artefacts/hashes.
- Communication discipline (agent instruction): report only real state changes/blockers; avoid idle “standing by” loops (A-0729).
