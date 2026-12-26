# MED-RX-05 — Ink review (17 Dec 2026)

Status: visual check of the five originals against `extractions/RX_STRUCTURED_ALL_5.json`.
Not human gold. Not a GO. Not a score.

Printed text is treated as solid. Blue-ink lines are graded HIGH / MED / LOW.
LOW is not a pass and is not a drug.

Facility on every page: Rural Healthcare Foundation, Unit Kirnahar, Department GP.
The star at the top of the Rx column is a flourish, not a medicine.
A physician signature is present on all five pages. The JSON says `Signature: False` on all five. That is a fail.

## Package, one line

Originals and the TXT/JSON match the protocol hashes. The JSON is bound to five PNGs that are not in the zip. The JPG previews differ from the originals only in three thin header strokes. The body was never template-stripped. Diagnosis arrays are the printed checklist, not ticks.

## What is wrong in every file

| Failure | Where | Rule that kills it |
|---|---|---|
| Printed checklist copied into `diagnosis[]` | RX-01 (4), RX-02 (7), RX-03 (7), RX-04 (6), RX-05 (6) | A diagnosis is legal only if a tick pixel exists in that row |
| Printed lab list copied into `investigations[]` | RX-02, RX-03, RX-05 | Same rule. RX-02 and RX-05 have real handwriting in that box; it is not the printed menu |
| Strength `100` written when the ink says 10 ml, 10 mg, 5 mg, or nothing | most tablet/syrup lines | A number is legal only if it is in that line's transcript |
| `TDS` / `BD` / `20` / `2 weeks` pasted onto lines that say OD, ½ tab, or 2w | RX-01, RX-02, RX-04, RX-05 | Frequency and duration come from that line or they stay null |
| Signature flagged false | all five | Signature is a pixel fact |
| `image_sha256` points at PNGs not in the package | all five | Hash the bytes you actually read |

## Page review

### RX-01 — `IMG-20261215-WA0002` — 11-09-2026

Amir Ali Mirza, M, 60, Jhilu. Alias 30122. Entry KRHR80535. Tickets 1. Header note "4 week".

| Field | Ink | Against JSON |
|---|---|---|
| Complaint | two short marks, about "Fv Fv" (LOW) | "Fever, Joint pain" — joint pain is not in this box |
| Past history | joint pain (MED) | match |
| Vitals | blank | match |
| Tick | Osteoarthritis only | DM and HTN are not ticked |
| Labs | none ticked | match (`[]`) |
| Next review | Bengali, not empty | JSON empty — fail |

| # | Ink | JSON | Call |
|---|---|---|---|
| 1 | Cap Pan-D, OD, after food (MED) | I-cep 2 TDS 2 | fail |
| 2 | Syp, reads Anbud/Ambrod, 10 ml BD × 3d (LOW) | Anbud 100 BD 2 | name only |
| 3 | Syp Liv…, 10 ml BD × 2 (LOW) | Livizin 100 BD 2 | name only |
| 4 | Tab, reads Bi Saurdy / Becosules, 1 tab OD, circle 25 (LOW) | T. Sando 100 BD 2 | fail |
| 5 | T. Pan AP, 1 tab BD PC × 2d (MED) | T. Panap 100 BD 2 | name only; 100 is invented |
| 6 | Syp Alkali/Alleali, 10 ml, ½ cup, BD × 2 (LOW) | Aller 100 BD 2 | name only |
| 7 | T. Pred (5 mg), 1 tab OD × ~5d (MED) | Prid 100 BD 2 | fail |
| 8 | T. Ubant, 1 tab BD, circle ~5d (MED) | T. Ubant 100 BD 2 | name + BD; 100 is invented |
| 9 | T. Tylo (10), 1 tab BD × 2 (MED) | T. Tylo 100 BD 2 | strength is 10, not 100 |
| 10 | Syp, reads Benadryl, 1 tsp (LOW) | missing | not in JSON |
| 11 | T. Torsemide (10), ½ tab OD after food, circle 10 (MED) | Torsemid 10 TDS 2 | drug + 10; frequency fail |
| 12 | Inj Diclo, 1 amp IM after breakfast, circle 10 (MED) | Dichlor 10 TDS 2 | fail |

### RX-02 — `IMG-20261215-WA0003` — 11-10-2026

SK Tufan, M, 45, Palishgram. Alias 30558. Entry KRHR88439. Tickets 1. Header note "4 week".

Complaint is a short scribble, not the word Hypertension. Past history blank. No diagnosis tick. Next review Bengali. Signature present.

Labs: handwritten **PPBS 165** plus a circled token in the investigations box (MED). No printed lab row is ticked. JSON copied the printed lab menu. Fail.

| # | Ink | JSON | Call |
|---|---|---|---|
| 1 | Cap, reads Raficu, 1 cap (LOW) | Cap Ratiocin 500 mg TID × 4 weeks | fail — 500, TID, and 4 weeks are not on this line |
| 2 | T. (Sita + Met) **(50+500)**, circles BBF / AL / ADN (MED) | T. (Sip + Met) **110 mg** TDS × 2 weeks | fail — 50+500 is on the page |
| 3 | T. Atorva (10), 1 tab OD (MED) | nearest token Allevin 100 | fail |
| 4 | T. Pan AP, ~1 tab BD × 3d (LOW) | Pancreal 100 mg BD × 2 weeks | fail |
| 5 | T. Uabent/Tabant, ~½–1 tab BD × 2 (LOW) | Tabant 40 mg BD × 2 weeks | name only; 40 mg not seen |
| 6 | Syp Antacid, 10 ml BD (MED) | Syp Antacid 100 mg BD × 2 weeks | 10 ml, not 100 mg |
| 7 | Syp BM, after food (LOW) | Syp BM BD × 2 weeks | name only |

### RX-03 — `IMG-20261215-WA0004` — 22-09-2026

SK Samad, M, 60, Palishgram. Alias 35420. Entry KRHR83408. Tickets 1.

| Field | Ink | Against JSON |
|---|---|---|
| Complaint | short scribble, not clearly "both UTI and BP" (LOW) | unverified |
| Past history | short token, not clearly "KBP" (LOW) | unverified |
| BP | **100/80 mmHg** (HIGH) | match |
| Ticks / labs | none | JSON copied the printed list — fail |

| # | Ink | JSON | Call |
|---|---|---|---|
| 1 | T. Aspirin, circle **75**, ~1 tab OD (MED) | Aspin TID × 10 | name only; 75 missing; TID not seen |
| 2 | T. Atorva/Flora, circle **10** (LOW) | Flora TID × 10 | weak |
| 3 | T. Ubant, 1 tab OD (LOW) | not the Acm MR slot | mismatch |
| 4 | T. Tylo (10), ~1 tab OD × 2d (LOW) | not mapped | — |
| 5 | line reads Acm MR (LOW) | Acm MR TID × 10 | name only |
| 6 | Cap Rab… DSR, 1 cap (LOW) | Rab TID × 10 | name only |
| 7 | T. Calm/Calun, OD × ~2d (LOW) | Calm TID × 10 | name only |
| 8 | Cap, reads Gaba or Gluco (LOW) | Gluco TID × 10 | unresolved |

### RX-04 — `IMG-20261215-WA0005` — 11-10-2026

Amirunesha Begum, F, 38, Palishgram. Alias 30123. Entry KRHR88435. Tickets 1. Header note "4 week".

Complaint token **P2** matches. Meaning (para-2 vs pain) is not on the page. Past history blank.
Ticks: Osteoarthritis circled, a mark at RTI/UTI. DM, HTN, GERD, thyroid not ticked. No lab ticks.
JSON duration `20` is the circled 20 / "total 20" / 2 weeks, pasted onto every line.

| # | Ink | JSON | Call |
|---|---|---|---|
| 1 | Cap Pan-D, OD, after food (MED) | OUTA / Pan D / TDS / 20 | Pan-D only; TDS fail |
| 2 | Syp Liv…, 10 ml BD, circle 20, "total 20" (LOW) | Syp … BD 20 | dose pattern only |
| 3 | T. …sul…, 1 tab, circle 20 (LOW) | T / Pone / AP / TDS / 20 | fail |
| 4 | T. Pan AP, circle 20 (MED) | no clean line | Pan AP is real |
| 5 | T. Belm …, 1 tab OD × circle **2w** (LOW) | T Belm Bu **IM** OD | IM not seen |
| 6 | T. Ibu **(200)**, 1 tab **TDS**, circle 2w (MED) | T Ib 200 TDS 20 | **200 + TDS match**; 20 ≠ 2w |
| 7 | T. … (10), 1 tab OD × 2w (LOW) | T Ty 10 BD 20 | 10 only |
| 8 | T. Ty (10) (MED) | another 10-line | strength only |
| 9 | T. Dabany/Gaba…, 1 tab OD (LOW) | T Ab 100 TDS 20 | fail |
| 10 | **Piles Guard LA**, looks OD (MED) | Piles Guard LA **TDS** 20 | name match; TDS fail |
| 11 | Syp BM/Bu, BD (LOW) | Syp Bu BD 20 | weak |
| 12 | **ORS**, circle **10** (MED) | ORS BD **16** | ORS match; circle is 10, not 16 |

### RX-05 — `IMG-20261215-WA0006` — 11-10-2026

Sundor, alias Das, M, 66, Thenga Para. Entry KRHR88506. Tickets 1. Clearest hand.

Complaint and past history are one scribble: **Rt knee** (MED). JSON `RTH` / `GHT` fails.
Fever line has a stroke and no number. BP blank.
Ticks: a mark on chronic pain / osteoarthritis, a mark on osteoarthritis, a stroke on GERD, a stroke across RTI/UTI (tick vs strike, unclear). DM, HTN, thyroid not ticked.
Investigations: the printed lab rows are not ticked. In the box, in ink: **X-ray (Rt) knee**, about **1 lat / AP** (MED). JSON copied the printed lab menu. Fail.
Next-review ink reads 12/10 or 13/10. JSON `12/10` is possible, not clean. Signature present.

| # | Ink | JSON | Call |
|---|---|---|---|
| 1 | **Pan-D, 1 tab, × OD / after food** (MED) | Pan D 1 tab × 10 **BD** | drug + 1 tab; BD fail |
| 2 | short line "ou LA" (LOW) | — | not Cetux |
| 3 | **Cetm, OD** (MED) | Cetux **100 BD** | fail |
| 4 | **Pave AP, BD** (MED) | Pave AP BD | **match** |
| 5 | **Pred (5), × OD after food** (MED) | Pred (5) **BD** | 5 mg match; BD fail |
| 6 | **Gaba JNT, ½ tab** (MED) | Gaba JNT 1 tab × 10 BD | name match; dose fail |
| 7 | Anta/Antac, **10 ml** × BD (LOW) | Alka raw × 10 BD | "Alka raw" fail |
| 8 | **Urm 120**, frequency OD or BD (MED on name+120) | Urm 120 × BD | name + 120; frequency not clean |

## Lines strong enough to keep

1. RX-05 Pave AP BD — match.
2. RX-05 Pred (5) — strength match, frequency on the page is OD / after food, not BD.
3. RX-05 Gaba JNT — ½ tab, not 1 tab BD.
4. RX-05 X-ray (Rt) knee — the real investigation. Not the printed lab list.
5. RX-02 Sita + Met 50+500 — not Sip + Met 110 mg.
6. RX-02 PPBS 165 — the real lab note. Not the printed lab list.
7. RX-04 Ibu 200 TDS — dose and frequency match; circle is 2 weeks, not 20.
8. RX-03 BP 100/80 — match.
9. RX-04 Piles Guard LA — name match; TDS is not supported.
10. RX-04 ORS — present; circled 10, not 16.

Everything else in the JSON is the printed checklist or a wrong dose. Do not score accuracy on it.
