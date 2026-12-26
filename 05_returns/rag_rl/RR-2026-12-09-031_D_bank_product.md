# RR-031 — internal bank-demo decision brief

**Internal only; no send, no approval, no commitment.**

## 1. One-line position

We can honestly discuss an owner-gated evaluation of our existing evidence-bound diligence workflow with an unnamed large bank, but inbound interest and a liked Singapore demo establish no pilot, procurement, commitment, schedule or revenue.

## 2. The commercial boundary, held exactly

The bank is **unnamed**. The primary transcript says:

> “when I went to Singapore, I got an inbound interest from a large bank.” (line 345)  
> “And so talks are there, no demo has been scheduled and all.” (line 348)  
> “So we have one demo. I showed them in Singapore.” (line 367)  
> “They liked it.” (line 370)

Source: `_inbox_from_L1/2026-12-09_sync_setup_evals_bank_transcript.md`; sha256 `d7c872b5bdd84d88a1fe8c37cc3bbd942caab97a504ed88c6af75a518fb79d63`.

`C14-F04` holds the boundary verbatim: “The bank is unnamed. Interest and a liked earlier demo are not a scheduled pilot, procurement, client commitment or revenue.” **No new demo is scheduled.** Source: `_inbox_from_L1/2026-12-09_meeting_vinay_006.json`; sha256 `00e7cea39a0001ef7d0aea0b8a57457c20fcbb99d4d400243c12e8cbd476e559`.

## 3. The blocker, precisely

Role A's verdict is **“SOURCE_MISSING (0 of 4). No local bytes of phase documents 1–4 were found within RR-A's declared search coverage. We do not substitute, reconstruct, or rank anything.”** The missing artefacts are the four exploratory phase documents and their Google Docs links; no local link points to them. Source: `private/tmp/rr031/A_sources.md`; sha256 `c57a5f087408c975108b2d9c569a9f3cc44c746ca0b1404bd045ff2f1bce7a65` (same verdict in `private/tmp/rr031/A_sources.json`; sha256 `e08abd727042ffc25d976382203a3c6e279861ec587cf32ccb7e71ae147b3efe`).

The negative is bounded by what role A declared it swept: the RAGRL tree, the VS R&D CP tree, other Desktop folders, two `mdfind` passes, the `.claude` / `.codex` / `.gemini` / `.cursor` / `.agentsroom` session stores and the 7 December community-chat export. Role A states the bounds it did **not** sweep — the CP `.playwright-mcp` page captures from 7 December were not opened individually, `.agentsroom` deep logs were not swept, and remote cloud spaces were not reachable. The practical result stands: 0 of 4 located, so we rank nothing. Source for the declared bounds: `private/tmp/rr031/A_sources.md` (“Coverage bounds (declared, not hidden)”); sha256 `c57a5f087408c975108b2d9c569a9f3cc44c746ca0b1404bd045ff2f1bce7a65`.

A person must supply, **for each of phases 1–4**, keeping A's requirements:

1. **Phase label (1–4) and document title** exactly as shared in the community.
2. **Author and completion date**.
3. The **Google Docs share link**, or, preferred for our records, an **exported Markdown or PDF**.
4. The export at `/Users/srujansai/Desktop/RAGRL/_inbox_from_L1/sources/phases/phase<N>_<short-title>.<md|pdf>`; the folder is created only on receipt and does not exist now.
5. If a phase exists only in the Gemini/Antigravity online lane, **Srujan must export it**; only Srujan can export a web-only conversation.
6. Optionally, the community post containing the links, as an exported chat or screenshot.

Source for this list and landing path: `private/tmp/rr031/A_sources.md`; sha256 `c57a5f087408c975108b2d9c569a9f3cc44c746ca0b1404bd045ff2f1bce7a65`.

**What unblocks it:** Srujan pastes the Google Docs links or exports; RR-A then re-inventories the actual bytes, hashing and mapping each document from its own content, and changes the verdict to `FOUND (n of 4)`. Receipt/preview happens on Srujan's side; no one on our side opens a Google link. Until then, no ranking and no substitution from older research notes. Source: `private/tmp/rr031/A_sources.md`; sha256 `c57a5f087408c975108b2d9c569a9f3cc44c746ca0b1404bd045ff2f1bce7a65`.

## 4. What is demonstrable now

The existing RR-027 workflow is **filing → page/period evidence → filled 20-point checklist → refusals shown first**. Every answered row carries its figure, filing/page, period, scope and reproducible arithmetic; unanswered evidence becomes an explicit status and gap, not a guess. Sources: `private/tmp/rr027/RUNBOOK.15min.rr027.md`; sha256 `95ed06de440f39dcec253a95d45c5686d85b7fb2d1c9a3f42ed213c4fbc138d7`; `private/tmp/rr027/PILOT.rr027.md`; sha256 `e93e0d91027ea588c03ed4b6e6357e2c3c163d726d5ca0f756140eea34c0c7d9`.

Measured facts, not projections:

- The sealed local replay completed in **3.96 s with exit 0**, **CPU-only and offline**, on **12 files: 11 PDFs plus 1 checklist CSV**. Source: `experiment/RETURN.rr-2026-12-08-027.md`; sha256 `df1ac6934126736a02d82132256ea92aa83ac9473857d8c0eccabdc1178f778a`. Our read-only inventory reproduces **12 = 11 + 1** and identifies the PDFs as the Reliance sample and the CSV as `RIL_Due_Diligence_Checklist - Sheet2.csv` (appendix below).
- The sample contains **11 Reliance documents and 166 usable pages**, not the full Reliance record. Source: `private/tmp/rr027/RUNBOOK.15min.rr027.md`; sha256 `95ed06de440f39dcec253a95d45c5686d85b7fb2d1c9a3f42ed213c4fbc138d7`.
- Production is **22 of 260 cells in force**. The CSV TOTAL row is **answered 22, partial 29, not_extractable 53, other 156 = 260**, across **13 companies × 20 checklist points**. Source: `SEND_TO_VINAY/RAGRL - Checklist coverage - 2026-12-07.csv`; sha256 `2311ed1ca3b4ab3e42b3a47b172ebb384ba1de955f9845b7c6dcafc881c3dd59`.
- **42 of 260 is a separate unadopted sidecar measurement**, not production, not a forecast and not an adoption claim. Source: `experiment/RETURN.rr-2026-12-08-027.md`; sha256 `df1ac6934126736a02d82132256ea92aa83ac9473857d8c0eccabdc1178f778a`.

This is an **evidence-bound workflow demonstration on a sample folder**. It is **not an accuracy score** (no checked Reliance answer key), **not a coverage promise**, and **not a readiness claim**. Source: `private/tmp/rr027/RUNBOOK.15min.rr027.md`; sha256 `95ed06de440f39dcec253a95d45c5686d85b7fb2d1c9a3f42ed213c4fbc138d7`.

## 5. What is exploratory

The transcript describes roughly **“some hundred top ideas”** across **four online phases**. It also says phase two is **“a one-tenth or one-fifteenth part”** with **“all these 15 parts”** still to merge, and after phase four: **“there is one last phase I need to complete.”** Later merging is therefore explicitly incomplete and another phase remained. Source: `_inbox_from_L1/2026-12-09_sync_setup_evals_bank_transcript.md`, lines 354, 373 and 385; sha256 `d7c872b5bdd84d88a1fe8c37cc3bbd942caab97a504ed88c6af75a518fb79d63`.

`C14-A03` says the roughly one hundred ideas are **exploratory, not validated methods**; receipt/opening of all four documents is not proven. Source: `_inbox_from_L1/2026-12-09_meeting_vinay_006.json`; sha256 `00e7cea39a0001ef7d0aea0b8a57457c20fcbb99d4d400243c12e8cbd476e559`. They remain **exploratory, unranked and unvalidated**. None is a method we have, a feature we have, or a direction we have chosen.

## 6. What is missing, and who must supply it

- **Vinay:** the bank's business workflow and one target client or internal use case.
- **Vinay, with the client:** one fixed document set, with the exact file list agreed in writing before any run so the input cannot drift.
- **Vinay / the client:** one named human client reviewer with the source filings open; we do not nominate or substitute for that person.
- **Srujan:** the actual phase-document exports or Google Docs links, landed as specified in §3.

Sources for the client/use-case, document-set and reviewer gates: `private/tmp/rr027/PILOT.rr027.md`; sha256 `e93e0d91027ea588c03ed4b6e6357e2c3c163d726d5ca0f756140eea34c0c7d9`; for the phase artefacts: `private/tmp/rr031/A_sources.md`; sha256 `c57a5f087408c975108b2d9c569a9f3cc44c746ca0b1404bd045ff2f1bce7a65`.

**Naming no client is a valid outcome of this packet.** The pilot then stays undefined; the workflow demonstration still stands on its own. Source: `private/tmp/rr027/PILOT.rr027.md`; sha256 `e93e0d91027ea588c03ed4b6e6357e2c3c163d726d5ca0f756140eea34c0c7d9`.

## 7. The next valid RR-027 action

**Owner gate:** Vinay names the client or use case, the fixed document set and the named client reviewer. Only then are the existing **15-minute runbook** (`private/tmp/rr027/RUNBOOK.15min.rr027.md`; sha256 `95ed06de440f39dcec253a95d45c5686d85b7fb2d1c9a3f42ed213c4fbc138d7`) and **bounded pilot** (`private/tmp/rr027/PILOT.rr027.md`; sha256 `e93e0d91027ea588c03ed4b6e6357e2c3c163d726d5ca0f756140eea34c0c7d9`) the workflow to evaluate. No new demo, trial or run is authorised here.

At the level of **what the reviewer checks**, the sealed RR-027 shape is:

- **Pass evidence:** A1—each answered figure is on its cited page; A2—each answered ratio recomputes; A3—each refusal names its gap and searched label; A4—no cross-period borrowing; A6—coverage wording keeps **22 of 260 in force** and labels **42 of 260** as unadopted sidecar if mentioned.
- **Independent review:** A5—the reviewer independently selects **3 answered points and 2 refused points** and accepts or rejects each with reasons.
- **Fail/stop:** an A1/A2 failure is corrected or withdrawn before review; a rejected refusal reason is corrected and recorded; documents unreadable in both text layer and page image stop the pilot. The review ends in **continue, stop, or change the document set**, not an open-ended engagement.

Source for A1–A6, the **3 + 2** sample, fail/stop rules and review outcome: `private/tmp/rr027/PILOT.rr027.md`; sha256 `e93e0d91027ea588c03ed4b6e6357e2c3c163d726d5ca0f756140eea34c0c7d9`.

For role B's acceptance-gate names and deterministic predicates, use **`private/tmp/rr031/B_method_eval.md`** and **`private/tmp/rr031/B_method_eval.json`**. Neither file existed when read for this brief, so we assert no gate names or predicates on role B's behalf and do not reproduce its protocol.

## 8. What we will not say

- No client or bank name.
- No readiness, revenue, price, date, schedule, procurement, adoption or commitment claim.
- No accuracy percentage, coverage promise or **`60+` figure**. Source for that prohibition: `private/tmp/rr027/RUNBOOK.15min.rr027.md`; sha256 `95ed06de440f39dcec253a95d45c5686d85b7fb2d1c9a3f42ed213c4fbc138d7`.
- No **“trained commercial RL model”** claim; no learned retriever is in the offering. Source: `experiment/RETURN.rr-2026-12-09-030.md`; sha256 `9e8c73887f59325e25bfc5c7a69036e15bf744eb339ced13d59130d52e19dbda`.
- No exploratory idea described as a validated method, existing feature or chosen direction.
- No claim that an RL environment exists; the learning assignment is not evidence of one. Source: `_inbox_from_L1/2026-12-09_meeting_vinay_006.json`; sha256 `00e7cea39a0001ef7d0aea0b8a57457c20fcbb99d4d400243c12e8cbd476e559`.

## 9. Our recommendation

Our single next action is to collect the missing inputs: Srujan supplies the phase documents and Vinay names the bank's business workflow/use case, fixed document set and human client reviewer **before anything else is built**. Until the actual source bytes land, we do not rank; until the owner gate opens, we do not start a new demo, trial or run. After those inputs exist, we can evaluate the existing RR-027 workflow exactly as bounded, with no commercial commitment attached.

---

<details>
<summary><strong>Verification appendix — exact read-only commands and outputs</strong></summary>

No replay, experiment, training, network access or download was run. Commands were run from `/Users/srujansai/Desktop/RAGRL`.

**Command 1 — evidence hashes:**

```sh
shasum -a 256 private/tmp/rr031/A_sources.md private/tmp/rr031/A_sources.json private/tmp/rr031/LEAD.verifications.md private/tmp/rr031/LEAD.mental_model.md experiment/RETURN.rr-2026-12-08-027.md experiment/RETURN.rr-2026-12-08-028.md experiment/RETURN.rr-2026-12-09-029.md experiment/RETURN.rr-2026-12-09-030.md private/tmp/rr027/RUNBOOK.15min.rr027.md private/tmp/rr027/PILOT.rr027.md 'SEND_TO_VINAY/RAGRL - Checklist coverage - 2026-12-07.csv' _inbox_from_L1/2026-12-09_meeting_vinay_006.json _inbox_from_L1/2026-12-09_sync_setup_evals_bank_transcript.md
```

Output:

```text
c57a5f087408c975108b2d9c569a9f3cc44c746ca0b1404bd045ff2f1bce7a65  private/tmp/rr031/A_sources.md
e08abd727042ffc25d976382203a3c6e279861ec587cf32ccb7e71ae147b3efe  private/tmp/rr031/A_sources.json
fe79f581c952abd95049a27f58795d08ab545b0b8e95895d4ba5f436db19024a  private/tmp/rr031/LEAD.verifications.md
f3a02927b12df0195e229eb6b4e5310332a95740be275d93d440a7cdbc22f242  private/tmp/rr031/LEAD.mental_model.md
df1ac6934126736a02d82132256ea92aa83ac9473857d8c0eccabdc1178f778a  experiment/RETURN.rr-2026-12-08-027.md
3cafac6eb4645805c9131371972d33f9ffeb81dc4be5e469d804d822046ae181  experiment/RETURN.rr-2026-12-08-028.md
61e05078eba343fad0db381682bf8e9826e070e6d3eb9ef86a313586a0d88986  experiment/RETURN.rr-2026-12-09-029.md
9e8c73887f59325e25bfc5c7a69036e15bf744eb339ced13d59130d52e19dbda  experiment/RETURN.rr-2026-12-09-030.md
95ed06de440f39dcec253a95d45c5686d85b7fb2d1c9a3f42ed213c4fbc138d7  private/tmp/rr027/RUNBOOK.15min.rr027.md
e93e0d91027ea588c03ed4b6e6357e2c3c163d726d5ca0f756140eea34c0c7d9  private/tmp/rr027/PILOT.rr027.md
2311ed1ca3b4ab3e42b3a47b172ebb384ba1de955f9845b7c6dcafc881c3dd59  SEND_TO_VINAY/RAGRL - Checklist coverage - 2026-12-07.csv
00e7cea39a0001ef7d0aea0b8a57457c20fcbb99d4d400243c12e8cbd476e559  _inbox_from_L1/2026-12-09_meeting_vinay_006.json
d7c872b5bdd84d88a1fe8c37cc3bbd942caab97a504ed88c6af75a518fb79d63  _inbox_from_L1/2026-12-09_sync_setup_evals_bank_transcript.md
```

**Command 2 — reproduce the CSV totals, sample-folder inventory and the two meeting items:**

```sh
python3 - <<'PY'
import csv, json
from pathlib import Path
root = Path('/Users/srujansai/Desktop/RAGRL')
coverage = root / 'SEND_TO_VINAY/RAGRL - Checklist coverage - 2026-12-07.csv'
with coverage.open(newline='') as f:
    rows = list(csv.reader(f))
total = rows[-1]
print('CSV header tail:', rows[0][-4:])
print('CSV TOTAL label:', total[0])
print('CSV TOTAL answered,partial,not_extractable,other:', ','.join(total[-4:]))
print('CSV TOTAL sum:', sum(map(int, total[-4:])))
print('CSV company rows:', len(rows)-2)
print('CSV checklist columns:', len(rows[0][1:21]))
folder = root / 'private/diligence-sample/sample due diligence data'
files = sorted(p for p in folder.iterdir() if p.is_file())
print('Sample files:', len(files))
print('Sample PDFs:', sum(p.suffix.lower() == '.pdf' for p in files))
print('Sample CSVs:', sum(p.suffix.lower() == '.csv' for p in files))
print('Sample non-PDF names:', [p.name for p in files if p.suffix.lower() != '.pdf'])
event = json.loads((root / '_inbox_from_L1/2026-12-09_meeting_vinay_006.json').read_text())
for item in event['items']:
    if item['id'] in {'C14-F04', 'C14-A03'}:
        print(json.dumps(item, ensure_ascii=False, sort_keys=True))
PY
```

Output:

```text
CSV header tail: ['answered', 'partial', 'not_extractable', 'other']
CSV TOTAL label: TOTAL (13 companies)
CSV TOTAL answered,partial,not_extractable,other: 22,29,53,156
CSV TOTAL sum: 260
CSV company rows: 13
CSV checklist columns: 20
Sample files: 12
Sample PDFs: 11
Sample CSVs: 1
Sample non-PDF names: ['RIL_Due_Diligence_Checklist - Sheet2.csv']
{"confidence": "high", "evidence": {"time": "1:04:09-1:06:55", "transcript_lines": "344-370"}, "evidence_boundary": "The bank is unnamed. Interest and a liked earlier demo are not a scheduled pilot, procurement, client commitment or revenue.", "id": "C14-F04", "impact": "RAG_RL_COMMERCIAL", "speaker": "Vinay Gahlot", "statement": "A large bank expressed inbound interest after the Singapore demonstration; Vinay said an existing demo had been shown and liked, but no new demo was scheduled. He wants a more differentiated offering before the next bank presentation.", "type": "STATUS"}
{"confidence": "high", "due": "No deadline stated", "evidence": {"time": "1:04:59-1:10:05", "transcript_lines": "353-409"}, "evidence_boundary": "The roughly one hundred ideas are exploratory, not one hundred validated methods. The transcript says later merging remains incomplete. Only the first link was explicitly opened during the meeting; receipt/opening of all four is not proven.", "id": "C14-A03", "impact": "RAG_RL_COMMERCIAL", "speaker": "Srujan Sai and Vinay Gahlot", "statement": "Srujan agreed to share four completed online research phases containing roughly one hundred RAG-RL/due-diligence ideas; Vinay agreed to read them, starting with phase one, and help prioritize the strongest direction for the bank.", "type": "ASSIGNMENT"}
```

</details>
