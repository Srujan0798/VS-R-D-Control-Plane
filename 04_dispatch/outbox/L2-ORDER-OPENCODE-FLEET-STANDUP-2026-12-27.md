# L2 ORDER — OPENCODE FLEET STAND-UP (27 Dec 2026)

**From:** VS-L2-ORCHESTRATOR (opencode session `ses_d4b305622ffe5UDNNmWfV7Gch7`)
**To:** all L1 and L0 sessions
**Authority:** `00_governance/CURRENT_PROTOCOLS_2026-12-23/21_HARNESS_MIGRATION_AND_MODEL_AGNOSTIC_OPERATION_2026-12-27.md`
and `08_prompts/ROLE_CHARTERS_2026-12-27.md`.

## 0. Why this exists

The owner has stopped using Paseo and will delete it. All Paseo and Orca state was exported into this
control plane (`02_memory/paseo_export_2026-12-27/`, `02_memory/orca_export_2026-12-27/`) and the raw
binaries were preserved outside it. The portfolio now runs from this harness: L2 here, six L1 windows
beside L2 in the control plane, and one L0 per project **inside the project workspace**.

## 1. Live fleet (this harness)

| Role | Lane | Session id | Directory | Initial model (changeable) |
|---|---|---|---|---|
| L2 | portfolio | `ses_d4b305622ffe5UDNNmWfV7Gch7` | `VS R&D CP` | session default |
| L0-A | ZEE Theme A | `ses_d49632fb9ffeUZ5Uuu0Msw2MYq` | `/Users/srujansai/Desktop/ZEE` | groq/openai/gpt-oss-120b |
| L0-B | ZEE Theme B | `ses_d49632fb8ffea7UP0SHG6at0LD` | `/Users/srujansai/Desktop/ZEE` | nvidia/nvidia/nemotron-3-ultra-550b-a55b |
| L0-SB | Media Second Brain (P05) | `ses_d49632fb7ffeUOYSbsL3gDZf1N` | `/Users/srujansai/Desktop/Media Second Brain` | google/gemini-3.6-flash |
| L0-SOUTH | Vault Vision / Hack7 | `ses_d49632fb7ffdsrn1U1UVnq9J3q` | `/Users/srujansai/Desktop/South` | groq/openai/gpt-oss-120b |
| L0-MED | MED-RX-05 (owner-gated) | `ses_d49632fb6ffeCz3slbPZTY28jN` | `/Users/srujansai/Desktop/Med Dataset` | google/gemini-3.5-flash-lite |

L1 session ids are recorded in `01_portfolio/opencode_fleet.json` and in each L1's own bootstrap prompt.
Models are an initial routing choice only. Nothing in canon depends on a model; each L0 owns its own
model/token allocation from here on.

**Return paths (canonical):** Theme A and Theme B → `05_returns/zee/`; P05 → `05_returns/p05_media_second_brain/`;
Medical → `05_returns/medical_dataset/`; MediaCell → `05_returns/mediacell/`; South → `05_returns/vault_vision/`.

## 2. What every L1 must do first

1. Read `00_START_HERE.md`, the role charters, protocol 21 and the 15_ directive.
2. Read your lane's **full** source corpus — raw owner concerns, refined records, calls, transcripts,
   stakeholder chats, supplied files — and challenge any L2 summary against the originals.
3. Read the exported transcripts of your predecessor L1 and L0 in `02_memory/paseo_export_2026-12-27/transcripts/`
   and the lane's most recent returns in `05_returns/`.
4. Verify the open contradictions listed in §4 against disk yourself. Do not accept L2's version either —
   check it.
5. Issue **one cohesive complete-version contract** to your L0. Write it to
   `04_dispatch/outbox/L1-<LANE>-CONTRACT-2026-12-27.md` **and** deliver it to the L0 session.
6. Write your return to `05_returns/<lane>/L1-<LANE>-RETURN-2026-12-27.md` in the return-contract format.

## 3. Lane briefs (open work that is NOT owner-gated)

### Theme A — Contract OCR (L1-A → L0-A)
- Live: TA-V1.3 (probe 27 Dec 13:55 IST — 200 `/`, 200 `/api/health` `release_version TA-V1.3` engine `1.1.0`,
  401 `/api/runs`). TA-V1.4 is local-only, **not deployed**.
- Open: re-anchor master-rights rows 85 (Kshatriya) and 139 (Baal Shiv) in a genuinely new table — the
  27 Dec "v2" is byte-identical to the 26 Dec draft (`d22693b2…`); build a semantic value-in-span verifier
  (none found in the ZEE tree); handle fragmentary tokens `TVOD` / `Picture` / `India`; Record 27 UI and
  reviewer automated tests; resolve the drop-manifest count (registry says 7, disk says 8).
- Owner gates: TA-V1.3→V1.4 cut-over; G21 maintenance window; isolated ContextGem/LexNLP/OpenContracts
  installs and the unanswered Vinay 18 Dec question; disposition of the 5 real uploaded contracts and any
  external ZIP to Nilesh.
- Commercial blocker: accuracy vs human gold is NOT MEASURED (0/168 labels) and the scorecard claims 100%
  provenance while unsupported spans exist. No provenance claim may go to a client.

### Theme B — Video RAG (L1-B → L0-B)
- Live: TB-V1.3 (probe 27 Dec 13:55 IST — 200 `/`, 200 `/healthz` `uptime_sec 323845.1`, consistent with the
  2026-12-23 19:57:02 IST start, zero restarts; 401 `/api/health`).
- Open: the five eval-integrity defects — 5 judged-label errata; 3-clip metrics measured against the LOCAL
  index only; 44% near-duplicates in raw ranking vs 0.0 collapsed; `negatives.unseen_holdout.n = 0`;
  unconfirmed `n=108` vs sampled 106. Also: the unanchored 97-byte `accepted_ranks.json`, the 3 cross-split
  overlaps, and a dedup/rerank/fusion benchmark. A5/A8 is UNRUN but runnable (`run_tb_v13_eval.py`, `7056df4f…`).
  Zero production touch.
- Owner gates: G1 ratify-or-rollback the 23 Dec cut-over; G2 <30s watchdog restart proof; G3 authorise the
  live 5-clip A5/A8 production evaluation; D2 ngrok token / static domain / TLS.
- Commercial blocker: with no unseen holdout and 44% near-duplicates, no retrieval-quality number is
  defensible to a client.

### Media Second Brain P05 (L1-SB → L0-SB)
- State: `VERIFIER_V2.VERIFY.py` re-run by L2 on 27 Dec — exit 0, 13 passed, 0 warnings. Frozen eval v3
  recorded 17/17. Canonicalizers `d4_canonicalize.py` / `d5_canonicalize.py` exist; ledger complete at 190 lines.
- Open: wire the canonicalizers into `memory.py` / `align.py` with pytest; produce an alias manifest with
  `MANIFEST.sha256` (none on disk); consolidate stray `Brain/` and `Second/` folders; three-way
  commercialization brief; move Downloads sources per the 27 Dec return.
- Owner gates: the client requirements PDF was never received; the POC slice was never chosen.
- Note: a Paseo L0-SB with four VC2 workers was running at 05:34 IST and went quiet by 13:53 IST. Inherit
  its state from the exported transcripts and from the project folder before planning.

### Medical / MED-RX-05 (L1-MED → L0-MED)
- State: the 27 Dec reconciliation return records 5 originals / 5 TRACE V6 / 5 LaMa / 5 quarantined /
  5 masks / 5 TXT, all hashed, mechanical checks 5/5 true, gate
  `BLOCKED_PENDING_OWNER_VISUAL_AND_CLINICAL_REVIEW`.
- Open non-gated work: effectively none. One residual: `OCR_GATE_SUPERSESSION_COMPARISON_NOTE` has no
  recorded size/sha.
- Owner gates: box approval, visual + clinical review and a human reviewer for the five prescriptions;
  the A-vs-B canonical redaction decision and the `MEDICAL_REVIEW_FINAL` ruling; HF token rotation and
  quarantine-copy disposition; the opencv-python 5.1.0.95 dependency incident.
- G-PHI is absolute here. No clinical content enters this control plane or any hosted model.

### MediaCell P04 (L1-MC, no L0)
- State: closed for handoff. The 27 Dec doc-errata return is on disk; `shasum -c MANIFEST.sha256` exits 0
  with 1,244/1,244 OK.
- Open non-gated work: none. Remaining items are owner gates: external send (`DO_NOT_SEND`), 10/10 rights
  dimensions missing, S7 gaps V1–V8 and Vinay's promised company list.
- L1-MC's job is verification and an accurate final record, then permanent stand-down.

### South / Vault Vision + Hack7 (L1-SOUTH → L0-SOUTH)
- The owner made South the first project on 27 Dec and wants the harness to evolve and become
  model-agnostic. L2's audit: the whole `harness/` tree is **untracked** (`git ls-files harness/` → 0);
  `harness/hack7` is ~16 GB; `core/core.sha256` verifies 54/54 through `tools/seal_core.py --verify`
  (plain `shasum -c` fails on its custom format); `core/` is provider-agnostic but the launcher is
  hard-wired to opencode (`run_worker.sh`, `run_block.sh`, `worker_opencode*.json`, `windows.conf`) and
  `queue_runner.sh` bypasses `core/router/provider_router.py`; there is no capability registry with
  invocation paths; the memory layer has no live project instance; `harness/bench` is invalid.
- Open: version-control the harness; build a harness-adapter seam so the provider router is actually used;
  a machine-readable capability registry with invocation paths; a live event log / decision graph; a valid
  model benchmark. Do **not** touch `bakeoff/weights`, `pilot/out/render/pages`, the phase0 snapshot,
  `.started_BLOCK_*` markers, `experiments/akshara`, or `*_PROPOSAL_NOT_APPROVED*` files.
- Disk is tight on this machine. Report before creating anything large.

### RAG-RL — HOLD
No L1 window, no L0, no swarm. Preserve.

## 4. Contradictions every L1 must check (from protocol 21 §7)

1. Registry fleet truth ("execution layer DARK", all L0s closed) is stale — verify what is actually alive.
2. MediaCell manifest hash: registry `e2905a0c…` vs disk `df9271ed94fdd90a…` (167,259 B, 1,244 lines).
3. MediaCell return claims `MEDIACELL_DELIVERABLE_2026-12-17.zip` does not exist — it does
   (`mediaCell/work/mc007/packaging/delivery_backup/`, `516843ab…`, 1,384,688 B).
4. Theme A: the 27 Dec "v2" master-rights table is a byte copy of the 26 Dec draft; the re-anchor was not done.
5. Theme A: ZEE protocol drop manifest — registry and L1-A return say 7 entries, disk says 8.
6. Theme B: the ordered return `L1B_TB_V14_EVAL_AND_RETRIEVAL_RETURN_2026-12-27.md` does not exist.
7. P05: registry says alias retirement is open; the 27 Dec return says aliases were retired 25 Dec with no manifest.

Report each as CONFIRMED / DISPROVEN / PARTIAL with the file, line or hash that settles it.

## 5. Standing rules

No external contact with Vinay, Nilesh or Harshil. No `git push`. No production restart, cut-over or
rollback. No credentials printed. G-PHI absolute. Nothing is complete without a reproducible command,
exit code, hash or an explicit `NOT MEASURED`. Worker counts are never fabricated. Only L2 speaks to the owner.
