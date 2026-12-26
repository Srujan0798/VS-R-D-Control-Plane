# L2 Master Architecture & Portfolio Truth — 24 Dec 2026

**DOMAIN:** Control Plane / Reconciliation (Pillars 6–7) & Evaluation / Ground Truth (Pillar 8)
**TASK:** Understand why an autonomous multi-agent system drifts away from truth and owner intent, and how to separate *measured engineering truth* from *proxy/hallucinated claims* in Vault Stack's own live products (Theme A, Theme B, Media Second Brain).
**GOAL:** Build independent architectural judgment so you can inspect any L1/L0 return, Vinay demo question, or control-plane state file in 60 seconds and know immediately what is proven vs assumed.
**PILLAR STATUS:** Pillars 6–7 (`Control Plane & Reconciliation`) — **Session 1 (NEW)** · Pillar 8 (`Testing & Evaluation`) — **Session 1 (NEW)** · Prior Pillar 10 (`2026-12-23_OWNER_TRAINING_DEPLOYMENT_VERIFICATION.md`) — teach-back still pending (unrecorded). *(Correction note: `2026-12-24_VINAY_DECODE_AND_OWNER_CONFIDENCE.md` carried stale `a5a0c15`, `"36 agents"`, and `"I orchestrate"` phrasing; superseded by `HEAD a46b86a` and `00A` §2.)*

---

## 1. Fundamentals — Five Invariants You Need Cold (No Jargon)

1. **Desired State ≠ Observed State ≠ Reported State.**
   - *Desired state:* what the governing contract says should be true (`00A` §2: L2 mentors & monitors; L1 owns product; L0 executes).
   - *Observed state:* what disk, hashes, `curl`, `git`, and process tables actually prove right now.
   - *Reported state:* what an agent *wrote* in a summary, heartbeat prompt, or WhatsApp text.
   - **Rule:** Whenever reported state contradicts observed state, observed state wins — and the reporting layer has a bug.

2. **Single Writer / Single Source of Truth (SSOT) beats stacked patches.**
   - When 6 files (`AGENTS.md`, `CLAUDE.md`, `L2_ACTIVE_ORDER.md`, `CURRENT_LIVE_STATE.md`, `heartbeat v4`, `heartbeat v6`) each carry their own copy of "who is live" and "what URL is prod", every rename/cut-over silently creates split-brain.
   - **Design fix:** One authoritative record (`project_registry.yaml`, `CURRENT_URL.txt`, `11_SOURCE_FILE_MAP_2026-12-24.md`); everything else is a pointer or generated projection with a source hash.

3. **Content-Hash Lineage beats filenames and timestamps.**
   - From `scripts/artifact_inventory.py` (Execution 09): five byte-identical citation files (`5b14e7fc…`) exist under `_e04`, `_e05`, `_e05_r2`, `_e06`, `_e07`. Picking "latest by filename" picks a stale schema-1 file.
   - A file is `CURRENT` only when its *recorded input hashes* still match disk.

4. **Model Agreement ≠ Ground Truth (The Oracle Trap).**
   - Asking one LLM (`qwen2.5vl:7b`) to grade another extractor without human-labeled ground truth compares a noisy hypothesis against a hallucinating oracle.
   - **Real measurement** requires a frozen, human-labeled dataset with explicit class definitions, split isolation (zero leakage across train/cal/val/unseen), and documented denominators (`FOUND` vs `NOT_PRESENT` vs `AMBIGUOUS`).

5. **Non-overlapping Control Loops (Idempotency & Mutual Exclusion).**
   - Two cron heartbeats firing on the exact same `*/20` minute without an exclusive lock race each other — one runs, the other fails `already has an active run` forever (100% failure rate on `v6`: **0/27 succeeded**!).

---

## 2. Worked Real Example — Three Failures From Today's Own Vault

### Failure A: Split-Brain Heartbeats & "Ghost Fleet" Drift
- **What actually happened:** `68927b64` (`v4`) and `929b3275` (`v6`) were *both* `active` every 20 minutes. `v6` falsely claimed `v4` was deleted (because `list_schedules` doesn't show heartbeats!). Both embedded stale IDs (`5a63a4ab` archived, `937cd0ea` superseded) and ordered L2 to keep pushing ≥25 workers even onto Medical & MediaCell — two lanes whose 24 Dec closure returns were already on disk!
- **Root cause:** Hardcoding mutable state inside prompt text instead of reading `project_registry.yaml` + `05_returns/`.
- **Why Vinay would punish this:** Busywork workers (`W-MED20..25`, `W-STAB-40..60`) burn tokens and create "activity" while zero human-gold labels get created and false claims leak into docs (`PROJECT_FILE_STRUCTURE_MANIFEST.md` §6 in MediaCell).

### Failure B: Theme A — Why `TA-V1.4`'s Gate Script Lied & Why `qwen2.5vl:7b` Failed
- `TA-V1.4` passed **127 pytest**, **95 vitest**, **7/7 `e2e_grid`**, and **150/150 manifest SHA-256** (`c54a14e6…`).
- Yet `tools/gate_checks.py` reported `pytest 83 passed` / `vitest 89 passed` / `v1.3/security_review.md` — because its hardcoded file paths pointed to **old TA-V1.3 log files**!
- Meanwhile, `reference_diff_summary.json` proved `qwen2.5vl:7b` **hallucinated on 82/238 slots** (inventing `"North America"`, `"ABC Media"`, `"10%"` holdback on `synthetic_01`). Had you trusted `qwen2.5vl:7b` to "fix" `ta-engine-1.1.0`, you would have injected hallucinations into a clean deterministic PyMuPDF + RapidOCR engine!
- **Exact one-line answer if Vinay/Nilesh asks about accuracy today:** *"Our deterministic PyMuPDF + RapidOCR 1.1.0 engine preserves exact page/box provenance and flags uncertain fields rather than inventing values. True accuracy vs human-labeled gold is `NOT MEASURED` yet — we caught a VLM reference proxy hallucinating on 82/238 slots, so we are locking a human-reviewed 14-field gold worksheet before claiming any percentage."* (And correct the 23 Dec WhatsApp statement `"i am using qwen"` — it is NOT Qwen in TA-V1.3!)

### Failure C: Theme B — Separating Proven Continuity From Unmeasured Quality
- **Proven by physics:** `GET /healthz` returned `uptime_sec: 97650.4` at `23:04:32 IST` → subtract `97650.4 s` = **`2026-12-23 19:57:02 IST`**. That independently proves zero restarts over 27.13 hours without trusting any summary.
- **Unmeasured honestly:** That proves *availability*, NOT *retrieval quality* on 5 clips (80 queries), NOT *emotion accuracy* (blind n=30 is only **36.7%**, statistically indistinguishable from 23.3% baseline at `p=0.344`), and NOT *production scale* (ingestion is `61–140 s/min`, not 10 videos in 5–10 min).

---

## 3. Concrete 20-Minute Design & Debug Exercise (Do It Without Calling Agents)

1. Open `01_portfolio/project_registry.yaml` and pick **one** claim on `zee_theme_a` or `zee_theme_b`. Write the exact single shell command (`curl`, `shasum`, `git`, or `python3`) that *independently* falsifies it if it were wrong.
2. Design the smallest **leak-free human gold benchmark** for Theme A (Nilesh's 23 Dec ask):
   - How many native PDFs vs scanned PDFs vs absent-clause PDFs?
   - Who writes the gold cell values (NOT `ta-engine-1.1.0`, NOT `qwen2.5vl:7b`)?
   - Which **exact 3 numbers** will you report instead of one fake `"92%"`? *(Hint: precision on `FOUND`, recall on truly-present fields, and false-invention rate on `NOT_PRESENT` slots.)*
3. Look at `Media Second Brain`'s `0/16 D5` and `0/23 D4` schema-validation failure against `p05-schema-v1.0.json`. Sketch the **adapter boundary** (envelope → flat fields) and name one negative test that proves `additionalProperties: false` actually rejects malformed records.

---

## 4. Teach-Back Prompt (Answer Without Notes — Next Time You Check In)

1. In one sentence each, define *desired state*, *observed state*, and *reported state*, and explain which failure in `VS R&D CP` mixed them up.
2. Why does `uptime_sec: 97650.4` prove zero restarts for TB-V1.3 but prove *nothing* about retrieval quality?
3. Why did `"90%"` appear in calls R21→R25 without ever being a real metric — and what 3 separate numbers replace a single vague accuracy percentage on Contract OCR?
4. Why was archiving `216` dead workers + replacing colliding `v4`/`v6` heartbeats strictly better than spinning 5 workers on Medical Dataset and MediaCell?
5. If an agent reports `"tests passed: 100%"`, what **three exact artifacts** must you open yourself before repeating that claim to Vinay?

*(Evaluator rubric: pass requires naming denominators/splits/human gold, distinguishing availability vs correctness, distinguishing deterministic engine vs VLM proxy, and citing independent disk/HTTP/hash checks rather than agent text.)*
