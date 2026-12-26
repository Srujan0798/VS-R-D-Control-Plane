# TB-V1.3 SCOPE FREEZE — "Library growth" (Video Finder)

**Frozen by:** L1-B · **Date:** 2026-12-22 (late evening IST) · **Status:** scope frozen; the full version contract is written **only after the TB-V1.2 review**, per the version cycle.
**Basis:** `TB_SOURCE_AND_REQUIREMENTS_LEDGER.md` rows R-B01, R-B02, R-B04, R-B05, R-B06, R-B07, R-B21, R-B22 + the TB-V1.2 deferrals (D5) + the 17 Dec Vinay call. This is a scope record, not a protocol bundle; it will be superseded by the actual `L1B-L0B-TB-V1.3-*` contract.

## 1. Goal

Move the product from a 3-clip demo to a **small working library with an add-video path**, so the tester can search content that matters and get "all those particular scenes directly into the list" (Vinay, 14 Dec) — the shape Nilesh already described as the product ("When I upload a video… it will take 5 to 10 minutes to proceed with. Then, I can ask any questions", 14 Dec).

## 2. In scope (draft work packages; final wording lands in the V1.3 contract)

| # | Package | Requirement basis |
|---|---|---|
| P1 | **Ingestion path** — add a video (upload and/or watched folder) → frames (1 fps or adaptive) → captions (Qwen2.5-VL via the PC's existing Ollama models) → SigLIP2 visual embeddings → Whisper transcript → emotion tags → **new index version with a new accepted-index identity** (frozen + hashed, rollback-able to the 3-clip accepted index). Indexing progress/failure visible and honest in the UI. | R-B01, R-B02, R-B07 |
| P2 | **Library UI** — indexed-videos list with counts/status; corpus scope in the tester guide derived from `/api/config`, not hand-written. | R-B01 |
| P3 | **Index-time generalisation on unseen media** (the TB-V1.2 deferral, D5): index ≥ 1 held-out clip outside the dev set; frozen queries over it; retrieval must work on media that was never tuned on. | R-B01, D5 |
| P4 | **Dialogue-first fix** (R-B06 "you should get the exact clip"): when the router labels dialogue intent and a transcript hit exists above threshold, the transcript hit ranks #1. Evaluated on a **new** frozen dialogue set. No research-lane holdout reuse; W2/F3/W3 modules and accepted hashes untouched otherwise. | R-B06, R-B04 |
| P5 | **Near-duplicate collapsing** (V1.2 measures, V1.3 decides): one result per contiguous shot window with "+N more seconds"; underlying frame ranking unchanged (presentation-level); Recall@K reported raw and collapsed. | R-B01 |
| P6 | **Emotion-first experience** (Vinay, 17 Dec: "the video thing … it will find the video emotion"): emotion filter as a first-class control (per-emotion chips with counts), emotion example queries, and an honest statement of emotion-tag validity measured in TB-V1.2. | R-B22, R-B03 |
| P7 | **Timestamp carry-over**: keep the measured accuracy statement; if TB-V1.2 shows play-window containment < 90 % even at the largest window, localisation improvement moves into V1.3 or V1.4 — decided at the review with data. | R-B21, R-B09 |

## 3. Out of scope for V1.3 (deferred, with reason)

- **Retrieval accuracy / model sweep** (R-B05, Nilesh: "we just need to increase accuracy") → **TB-V1.4**, under a fresh leakage-free protocol with a new non-overlapping holdout and independent adjudication. Consumed V4/V5 holdouts stay retired; `NEXT_HYPOTHESIS.txt` stays BLOCKED.
- Multi-user accounts, paid hosting, custom domain → TB-V2.0.
- Anything touching Theme A (Contract OCR), Medical, MediaCell, RAG-RL, Vault Vision.
- Any change that re-uses or re-runs retired research holdouts, or alters the sealed fusion/route weights outside the P4 product rule.

## 4. Constraints carried forward

- Extend Nilesh's pipeline — do not reinvent it (R-B04). React + TypeScript frontend, Python backend, must fit the VaultStack PC (serving is CPU-only today).
- Indexing economics: measure and report indexing time and disk per minute of video vs Nilesh's stated 5–10 min for 10 videos. PC disk is ≈ 95 % full (≈ 57 GB free) — budget before indexing anything.
- New index ⇒ new accepted-index identity; the current 3-clip index (`d6b0aa45…`) remains the rollback target.
- Media licensing/privacy: public demo media (Blender open movies, CC-BY) or owner-approved content only; no Zee proprietary content without owner approval; no medical/personal data anywhere.

## 5. Preconditions before the V1.3 contract is dispatched

1. **TB-V1.2 verdict exists** (accepted, or its gaps explicitly re-scoped into V1.3).
2. **Owner confirmations needed at the TB-V1.2 review** (ask, do not assume):
   - (a) Is the **add-video upload path** in scope for the manual test? R-B07 is an inference from Nilesh's product description, not an explicit ask to Srujan.
   - (b) **Which media** may be indexed for the manual test — public demo clips only, or owner-supplied content?
   - (c) Ratify **D2** (ngrok authtoken on the PC) and decide whether to run the admin `sudo loginctl enable-linger srujan` on the PC.
3. **S9** — check for a 22 Dec Vinay call recording; if present, ingest before freezing V1.3 scope details.
4. PC capacity check (disk, Ollama models present, indexing throughput) recorded as evidence before dispatch.

## 6. Open questions carried into the review

| # | Question | Evidence |
|---|---|---|
| Q1 | Does Vinay test with his own videos, or only the demo clips? | R-B07 (inference) |
| Q2 | Priority if time is short: library growth (P1–P3) or emotion-first experience (P6)? | R-B22 vs R-B01 |
| Q3 | Does the owner want the accuracy attack (V1.4) started with a new holdout in parallel, or strictly after V1.3? | R-B05, `NEXT_HYPOTHESIS.txt` |
| Q4 | **Owner decision item (recorded 22 Dec, unanswered, NOT answered by L1-B):** Vinay's WhatsApp 18 Dec 01:13 — "are you using them as well?" about OpenContracts / ContextGem / LexNLP. Primarily Theme A evidence (ContextGem and LexNLP local-only probes ran 21 Dec per agent history `ZEE-A-CG` / `ZEE-A-LX`); the answer to Vinay is the owner's to give, after checking Theme A evidence. | acceptance matrix R6; Theme A agent history |
