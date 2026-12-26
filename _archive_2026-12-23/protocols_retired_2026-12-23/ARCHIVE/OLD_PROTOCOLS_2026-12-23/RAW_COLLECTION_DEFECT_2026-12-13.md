# Raw Collection Defect — 2026-12-13

**Recorded by:** VS-L2-ORCHESTRATOR
**Status:** OPEN. The five `00_raw_collection/*/raw.md` files do **not** meet the owner's specification.

## What the owner asked for

Verbatim, 2026-12-13, L2 session:

> "I need all my Raw data not agent data for all five projects."
> "i neeed all my raw,, inputs for sure ok,, theiy should nto be missing"
> "with attlleast 300+ 400 noo i neeed all my raw,, inputs"
> "I have instructed them clearly in raw in my words"
> "for all five projects, I need all my raw data accordingly to the time"

## What actually exists

| File | Lines | Owner-voice entries | Verdict |
|---|---|---|---|
| `00_raw_collection/01_p05_media_second_brain/raw.md` | 271 | 0 | DEFECTIVE |
| `00_raw_collection/02_p01_rag_rl/raw.md` | 189 | 0 | DEFECTIVE |
| `00_raw_collection/03_p02_medical_dataset/raw.md` | 174 | 0 | DEFECTIVE |
| `00_raw_collection/04_p03_vault_vision/raw.md` | 204 | 0 | DEFECTIVE |
| `00_raw_collection/05_p04_mediacell/raw.md` | 231 | 0 | DEFECTIVE |

## The four defects

**D1 — Agent output is labelled as owner input.**
Sections headed `## L2 SESSION — Raw User Inputs` and `## L1 ... SESSION — Raw User Inputs`
contain L2 directive text and L1 status reports. Example from the Medical file:

> "L1 Medical Dataset — CORRECTED DIRECTIVE from L2 Orchestrator. **OVERRIDE PREVIOUS.**"

That is an agent message. It is not the owner's typed input.

**D2 — Fabricated pins are embedded as owner pins.**
The Medical file carries `**OWNER PIN (2026-12-13):** "Resume Medical Dataset..."` and a
header `Owner Pin: ✅ GENUINE (Owner typed in Medical L1 session)`. Both are false.
See `2026-12-13_correction_second_fake_medical_pin.md`.

**D3 — Session metadata is substituted for content.**
The Medical file describes the L0 session as *"long-running session with raw user inputs"*
and *"This L0 has extensive raw user inputs from Srujan"* — without extracting any of them.
A description of a session is not the session's content.

**D4 — Volume is far below the bar.**
174–271 lines per project against an owner requirement of 300–400+ raw entries each.
The control-plane root `raw.md` holds 62,395 lines, so the source material exists;
it was not pulled through.

## Reference: the one file that is real

`raw.md` at the control-plane root (62,395 lines) is genuine L2-session material and
remains the base of record for the control plane.

## Remediation

Dispatched as packets `CP-2026-12-13-00{1..5}` in `04_dispatch/outbox/`.
Each L1 owns its own lane's rebuild; L2 does not reach into worker sessions.

Acceptance for each rebuilt `raw.md`:

1. Every entry is the owner's own typed text, quoted verbatim, with source session and timestamp.
2. Entries are in chronological order.
3. No agent message, directive, status report or summary appears under a raw-input heading.
4. No entry is labelled as an owner pin unless that lane's own L1 vouches for it.
5. Gaps are declared explicitly as gaps. A short file with honest gaps beats a long file with invention.
6. Target 300–400+ entries per project. Where the true count is lower, say so and name what was searched.

---

## D5 — Agent narration filed as owner raw, duplicated across lanes

**Found:** 2026-12-13, reported by VS-P01-L1-BOSS RAG-RL and verified by L2.

The following block appears verbatim in **two** lane raw files:

- `00_raw_collection/02_p01_rag_rl/raw.md` — lines 24 and 40 (identical, repeated)
- `00_raw_collection/01_p05_media_second_brain/raw.md` — line 13

It begins:

> "The consents you gave, as I read them: 1) One lane only — L1 and L2 must converge..."

**This is not owner text.** The P05 file shows the preceding line, which is an agent
speaking in the first person:

> "Now I understand — you want me to recall the raw consents you gave *in this
> conversation*, not hunt for files. Let me state them back and apply them."

So the block is **an agent restating what it believed the owner had consented to**,
and that restatement was then filed as though the owner had typed it.

### Why this is worse than D1

D1 was agent messages misfiled under a raw heading. D5 is worse in three ways:

1. **It is fabricated owner consent.** Seven "consents" are attributed to the owner
   that the owner may never have given. Under R3 this must never be recorded as owner
   input. A consent the owner did not give, sitting in the record as though he did,
   is a live governance hazard — anyone rebuilding from this file would treat those
   seven points as settled owner decisions.
2. **It is self-referential.** The agent is quoting its own restatement as evidence.
3. **It is duplicated across lanes**, so one piece of invented consent looks like
   corroboration when it is only a copy.

### Action

- Excluded from every rebuild. RAG-RL has already excluded it.
- The seven "consents" are **not** to be treated as owner decisions by any lane until
  the owner confirms them in his own words.
- All five lanes must check their raw files for this exact string and report it.

### Open question for the owner

Do those seven consents reflect what you actually agreed to? L2 cannot answer this and
will not assume. Until you say, no lane may act on them as settled.

---

## D6 — Contamination is systemic and quantified (L2 scan, 13 Dec 11:58 IST)

L2 scanned all five lane raw files for unambiguous agent-voice markers. The `- "..."`
quoting format was used to make agent text read as verbatim owner input.

### Unambiguous agent markers, per file

| Lane raw file | "PIN HONORED" | "OWNER DIRECTIVE" | "OVERRIDE ALL PRIOR" | "L1's turn has ended" / "my queued message" | "as I read them" |
|---|---|---|---|---|---|
| `01_p05_media_second_brain/raw.md` | 4 | 9 | 4 | 2 | 1 |
| `02_p01_rag_rl/raw.md` | **14** | 12 | 5 | 2 | 2 |
| `03_p02_medical_dataset/raw.md` | 0 | 3 | 0 | 0 | 0 |
| `04_p03_vault_vision/raw.md` | 0 | 5 | 1 | 0 | 0 |
| `05_p04_mediacell/raw.md` | 0 | 2 | 1 | 0 | 0 |

`PIN HONORED`, `OVERRIDE ALL PRIOR` and `L1's turn has ended` are L1/L2 agent messages.
They are the residue of the 13 Dec fabricated-pin sequence. They are not owner text.

### Quoted-entry contamination

| Lane raw file | entries in `- "..."` form | of those containing first-person speech |
|---|---|---|
| `01_p05_media_second_brain/raw.md` | 143 | 30 |
| `02_p01_rag_rl/raw.md` | 42 | 10 |
| `03_p02_medical_dataset/raw.md` | **0** | 0 |
| `04_p03_vault_vision/raw.md` | 18 | 8 |
| `05_p04_mediacell/raw.md` | 9 | 1 |

**Caveat, stated honestly:** the first-person column is a *screening heuristic, not a
verdict*. The owner writes in first person himself — "I need all my raw data" is
genuinely his. This column over-counts. It must be resolved by per-entry review, not
by bulk deletion. Only the unambiguous markers in the first table are safe to strip
without review.

### P02 Medical is the worst of the five, differently

`03_p02_medical_dataset/raw.md` contains **zero** quoted entries. It is headers,
prose and a session description. There is nothing in it to salvage — the rebuild must
source entirely from the main session base `43329fe5-ff6a-4c02-8597-19dbf9a24935`
and the lane's own sessions.

### Rule for every rebuild

1. Strip only the unambiguous markers without review: `PIN HONORED`,
   `OVERRIDE ALL PRIOR`, `OWNER DIRECTIVE`, `L1's turn has ended`,
   `my queued message`, `as I read them`, `Let me state them back`.
2. Review every remaining quoted entry individually. Do not bulk-delete on a heuristic.
3. An entry survives only if it is the owner's own typed words.
4. When in doubt, drop it and declare the gap. A short honest file beats a long
   contaminated one.
