# Commercial readiness gap ledger — Vault Stack portfolio

**Written:** 2026-12-27 03:58 IST · **By:** VS-L2-ORCHESTRATOR (`2a3aa31c`) · **Status:** L2 monitoring artifact, not an owner decision
**Answers:** owner directive 27 Dec 2026 — *"complete all the projects… we need to get money and clients, or else what all you are claiming is not completed."*
**Evidence base:** `01_portfolio/project_registry.yaml` (`be0e9136…`), `01_portfolio/L2_ACTIVE_ORDER.md` §0g, `06_reports/FLEET_HEALTH_LATEST.json` (exit 0), L1 return verifications 27 Dec.

**Completion vocabulary** (directive `15_…2026-12-27` §5): `NOT_STARTED` · `SOURCE_RECONSTRUCTED` · `IMPLEMENTED` · `TESTED` · `INDEPENDENTLY_VERIFIED` · `STAKEHOLDER_REVIEW_READY` · `ACCEPTED` · `BLOCKED` · `FAILED` · `SUPERSEDED`.
"Researched", "planned", "delegated" and "ZIP sent" are **not** acceptance states.

---

## 0. The headline, stated plainly

**No lane in this portfolio is sellable today.** Not because the software is missing — most of it exists and production is healthy — but because **the evidence a buyer would require does not exist**, and **no executor is alive to produce it**.

Two facts drive everything below:

1. **The execution layer is dark.** All three project L0s are closed (`L0-A` on error 26 Dec 23:27 IST; `L0-B` and `L0-SB` 25 Dec). `L1-SB` closed 27 Dec 01:42 IST; `L1-B` closed 27 Dec 02:03 IST. Only `L1-A` is even idle-alive. **Zero workers.** Verified 03:57 IST: `list_agents` → `totalCount: 3`.
2. **The blocker is not code, it is proof.** The three highest-value gaps are a missing human-labelled gold set (Theme A), a missing unseen holdout (Theme B), and a missing rights vocabulary (Theme A). None is an engineering problem. Two need human time, one needs a person who is not in this workspace.

**On the revenue target:** the honest near-term shape is a **paid pilot or contract engagement** with the existing stakeholders (Vinay / Nilesh's organisation), not a licence business. The fastest path to money is *evidence*, not features — and evidence is cheap compared to a rebuild. I would rather tell you this than let a "billions" framing drive the next six weeks into building things nobody has verified.

---

## 1. Lane-by-lane gap ledger

### 1.1 ZEE Theme A — Contract OCR · *highest revenue leverage*

| Item | State | Evidence |
|---|---|---|
| Production service | **LIVE, healthy** | `200 / 200 / 401`, `release_version TA-V1.3`, engine 1.1.0 (probe 03:57 IST) |
| Next version | `IMPLEMENTED` + `TESTED`, **not deployed** | `TA-V1.4` manifest 150/150 OK; cut-over owner-gated |
| Accuracy vs human gold | **`NOT_STARTED`** | human-gold worksheet: `correct_value` **0/168**, `reviewer_verdict` **0/168** |
| Provenance integrity | **`FAILED` (claim is false)** | scorecard claims 100% provenance; draft has unsupported spans at rows **85** (Kshatriya) and **139** (Baal Shiv) |
| Rights classification | **`BLOCKED` on Vinay** | `type_of_rights` absent from `master data rights.xlsx` (`f5f01ee2…`, 47 headers / 100 rows, not in 324 shared strings); draft CSV empty **211/211** |
| Extraction scorecard | `INDEPENDENTLY_VERIFIED` | 9 contracts / 126 slots / 101 found / **80.2%**; all 14 per-attribute rates confirmed by L2 |
| Stakeholder expectation | **mismatch, unresolved** | Nilesh told "i am using qwen"; actual engine is deterministic PyMuPDF + RapidOCR 1.1.0 |
| Vinay 18 Dec question | **unanswered** | OpenContracts / ContextGem / LexNLP — `"are you using them as well ?"` |

**Why a client would not buy today:** you cannot state an accuracy number, and the one integrity metric you *can* state is currently wrong. A contract-OCR product sold on an unverified 80.2% with a false provenance claim is a liability, not a product.

**To reach `STAKEHOLDER_REVIEW_READY`:**
1. **Human gold labels** for the 168-row worksheet — *human time, owner-side*. This is the single highest-leverage item in the entire portfolio.
2. **Vinay's `type_of_rights` vocabulary** — *external, owner-only contact*.
3. **Correct the provenance claim** in the scorecard and re-run coverage vs correctness as separate metrics — *executor task*.
4. `TA-V1.4` cut-over approval — *owner gate*.

### 1.2 ZEE Theme B — Video RAG

| Item | State | Evidence |
|---|---|---|
| Production service | **LIVE, healthy** | `200 / 200 / 401`, `uptime_sec 288009.9`, drift 1.2 s, **zero restarts** |
| G6 reproducibility | `ACCEPTED` | 104/104 PASS, JSON `all_passed: true` |
| A5 / A8 retrieval eval | **`NOT_STARTED` — but runnable** | `run_tb_v13_eval.py` **exists** (`7056df4f…`, 28,829 B) with 80-query frozen set, judged labels, corpus dump. `L1-B`'s "does not exist" claim was **false**. |
| Unseen holdout | **`FAILED` — it is empty** | `negatives.unseen_holdout.n = 0` despite a declared `cosmos_laundromat` holdout |
| Ranking quality | **inflated** | raw ranking **44% near-duplicates** vs 0.0 collapsed |
| Judged labels | **5 errata, unresolved** | verified by L2 |
| 3-clip metrics | **do not describe production** | index sha `d6b0aa45…` matches the **local** instance only |
| Sample size | **unconfirmed** | cited `n=108`; sampled counts give **106** |
| Emotion feature | **not sellable** | blind accuracy **36.7%** (n=30, **p=0.344** — indistinguishable from baseline) |
| Security posture | gap | HSTS absent (G5); `VINAY_TEST_GUIDE_V1.3_DRAFT.md` still DRAFT |

**Why a client would not buy today:** with `n=0` in the unseen holdout, there is no out-of-sample evidence of retrieval quality, and 44% near-duplicates inflates whatever in-sample number you quote. **No Theme B retrieval-quality figure is currently defensible.**

**To reach `STAKEHOLDER_REVIEW_READY`:**
1. **Rebuild a real unseen holdout** and re-measure — *executor task, currently impossible*.
2. **Run A5/A8** (gate **G3**, owner authorisation) — *executor task*.
3. Clear the 5 label errata and reconcile `n=108` vs 106 — *executor task*.
4. Drop or explicitly disclaim the emotion feature — *L1 contract decision*.
5. G1 cut-over ratification, G2 restart proof, D2 ngrok — *owner gates*.

### 1.3 Media Second Brain (P05)

| Item | State | Evidence |
|---|---|---|
| Verifier | **`INDEPENDENTLY_VERIFIED` — CLEAN PASS** | L2 ran `VERIFIER_V2.VERIFY.py` 27 Dec: **exit 0, 13 passed, 0 warnings** (corrects the 25 Dec canon claim) |
| Canonicalizers | present | `d4_canonicalize.py`, `d5_canonicalize.py`; ledger complete at 190 lines |
| Schema validation | pass | D5 raw 0/16 → canonical 16/16; D4 raw 0/23 → canonical 23/23 |
| Executor | **none** | `L0-SB` closed 25 Dec; `L1-SB` closed 27 Dec 01:42 IST |
| Open non-gated work | outstanding | alias retirement (3 duplicate doc pairs); `Brain/` + `Second/` consolidation not started |
| Monitoring | **blind spot** | P05 returns land in the **project** workspace, not CP `05_returns/` |

**Commercial read:** the most technically *tidy* lane and the least commercially *defined*. The verifier passing is necessary, not sufficient — there is no stated buyer or product shape. Needs an L1 to define the offer before an executor is worth reviving.

### 1.4 Medical Dataset (MED-RX-05) · *not sellable in current state*

- Track 1 (Bengali audio) **`ACCEPTED`** — closed, 4/4 WAV hashes verified.
- Track 2 **`BLOCKED`** — owner-gated: `pages_pass 3/5`, `approved_boxes 0`, `second_reader null`.
- **`MEDICAL_REVIEW_FINAL` G-PHI incident is NOT CLOSED** (owner ruling pending). CP quarantine still holds copy-retained clinical review files.
- **Commercial read: do not pursue revenue on this lane until the privacy ruling lands.** A health-data product with an open PHI incident is a legal exposure, not a revenue line.

### 1.5 MediaCell (P04)

- Deliverable **`INDEPENDENTLY_VERIFIED`**: `MANIFEST.sha256` **1,244/1,244 OK**; `MEDIACELL_DELIVERABLE_2026-12-17.zip` passes `unzip -t`.
- **`BLOCKED` on rights:** **10/10 rights dimensions MISSING** — a real rights-cleared media asset is required.
- External send to Vinay is **owner-only** (`DO_NOT_SEND`).
- **Commercial read:** the work is done and provable, but you cannot legally ship it. This is the closest lane to revenue and the blocker is a **rights asset**, not code. Worth an owner decision precisely because so little stands between it and a send.

### 1.6 Vault Vision (South) and RAG-RL · **HOLD**

Intact and preserved. `South` `core.sha256` 54/54 OK; `RAGRL` 34 backups untouched. No swarm, no upgrades. Not part of any revenue path until the owner lifts the hold.

---

## 2. The binding constraint

**Zero executors.** Every gap marked *executor task* above is currently impossible, and L2 is forbidden from reviving, spawning or dispatching one.

The root cause is **not** model capacity. It is that **nothing wakes a finished executor**:

- `list_schedules` returns **0** while the v7 monitor demonstrably fires.
- The L2 tick wakes only L2.
- A finished L0 therefore stays dead indefinitely.

This is the **third recurrence** of the same defect (24 Dec 01:14, 24 Dec 14:15, 26–27 Dec). The backend itself is fine: `FreeLLMAP` pid 35117 on `127.0.0.1:31415` returns **401** to an unauthenticated `/v1/models` (correct — L2 sent no credential). `L0-A`'s death was a **point-in-time** route exhaustion with a *"soonest reset ~39s"* estimate — permanent incapacity is **not** established, and whether routes are healthy now is **UNVERIFIED** because verifying needs a credential L2 will not handle.

**Consequence:** without a keep-alive, reviving the executors buys hours, not weeks. Reviving them *without* fixing the wake mechanism will produce a fourth collapse.

---

## 3. Owner decision queue — ordered by revenue leverage

| # | Decision | Unblocks | Cost |
|---|---|---|---|
| 1 | **Revive `L0-A` / `L0-B` / `L0-SB`?** | every executor task in §1 | one decision |
| 2 | **Executor keep-alive** | prevents a 4th collapse; makes #1 durable | one decision |
| 3 | **Human gold labels for Theme A** (168 rows) | the accuracy claim — biggest single sales blocker | human time |
| 4 | **`type_of_rights` vocabulary from Vinay** | Theme A rights dimension | one external message (owner-only) |
| 5 | **Gate G3** — authorise live 5-clip A5/A8 | Theme B retrieval evidence | one decision |
| 6 | **Theme B priority arbitration** — directive §2 P0 vs Nilesh 23/12/26 2:50 pm *"don't focus on video rag much for now"* | which lane gets scarce executor time | one ruling; L2 escalated rather than inventing one |
| 7 | **MediaCell rights-cleared asset** | the nearest-to-revenue deliverable | procurement |
| 8 | **`TA-V1.3 → TA-V1.4` cut-over** | ships verified work | owner gate |
| 9 | **`MEDICAL_REVIEW_FINAL` G-PHI ruling** | whether Medical is ever sellable | owner ruling |

**If you do only #1, #2 and #3**, the portfolio moves from *unprovable* to *provable* — which is the actual precondition for a paid pilot. Everything else is sequencing.

---

## 4. What L2 did and did not do

**Did:** verified three L1 returns against disk and corrected four false claims (P05 verifier state, `L1-A` manifest/provenance counts, `L1-B` "eval script does not exist", Theme B `n=108`); distributed 92 protocol copies across 4 projects with verified manifests; re-based the registry and active order; repaired a registry that had been **invalid YAML since at least 25 Dec**; re-synced a Source Vault mirror that had been stale for three days while claiming byte-identity; wrote and ran a read-only fleet health probe.

**Did not:** dispatch, revive or spawn any agent; route any model; write project code; run `run_tb_v13_eval.py` or `test_records_against_schema.py` (L0 domain); print any credential; contact Vinay, Nilesh or Harshil; push anything; change anything in production.

**Known limits of this ledger:** it is built from L2's own read-only verification plus L1 returns. It cannot see work that exists only in an agent's context, and it cannot price the human-time items in §3. Route health is `UNVERIFIED`. The Theme B priority conflict is unresolved by design.
