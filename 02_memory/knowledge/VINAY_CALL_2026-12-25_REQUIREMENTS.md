# VINAY CALL — 25 Dec 2026 — MED-RX / THEME A REQUIREMENTS (SOURCE-BACKED)

**Source:** `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/`
- Audio: `Vinay Gahlot(00917976828201)_20261225160544.mp3`, 6,753,600 B, SHA-256 `994d71669899c9dafb7f0e90917631ec39f3da1f0bf72e18c21e9ac8cd7e7ed4`, 1688.4 s (28:08), mono 48 kHz
- Transcript: `TRANSCRIPT_whisper_large_v3.txt` (332 segments) + `.json`, produced **locally** on whisper large-v3 / MPS. The audio was **never uploaded to a hosted service**.
- Transcribed by L2, 25 Dec 2026. **Not diarized** — speaker attribution below is inferred from content, and is marked where uncertain.

**Companion sources ingested the same night:**
- `contracts/original contracts-20261225T110210Z-1-001.zip`, 31,176,007 B, SHA-256 `40cd88177ea3b771d2c8d847fcc93e380105d0d9b5b9b19717ae4ff1c3672d54`, 15 members, `unzip -t` clean
- `spreadsheet/master data rights.xlsx`, 30,942 B, SHA-256 `f5f01ee2eaba21c10d0c412cde5c84ea1db8cd5e0b5618e00e94017c676c966f`

Downloads originals left intact; vault copies hash-identical.

---

## 1. THE HEADLINE — Vinay's actual verdict

> `[23:32]` "So, but yeah man good start I see like almost 60-70% going in good direction I think some"
> `[27:31]` "but good start uh just do some the verification by yourself and see where we are lagging"
> `[27:52]` "okay cool man but yeah good shot man"

**Vinay rated the product 60–70% in the right direction and called it a good start.** This is materially better than the owner's reading of the call. It is not a 1% outcome and it is not "a slice of paper". The owner should know this before the next conversation.

---

## 2. THE DEFINING REQUIREMENT — the output shape

This is the single most important line in the call:

> `[21:23]` "So, essentially we need to at the end from this agreement create this table."
> `[22:07]` "so at the end we need to create this table like what's the movie name, year of release"
> `[22:16]` "start date end date which territory then the cable satellite terrestrial maybe digital avod fvod which rights if it's there it's yes otherwise no"
> `[22:37]` "then arabic dub all dubbing also there"
> `[22:45]` "from this contract extraction we need to get this type of output like master rights output master data"
> `[23:21]` "after we have downloaded the CSV or JSON file, it should be in such way."
> `[26:27]` "The format of this CSV file, the rights register, master rights. Then I think it will be in good shape."

**Settled: the 47-column `master data rights.xlsx` IS the target output shape.** The exported CSV/JSON must be a master-rights register, not a contract-clause dump. This answers the question L2 put to the owner at 22:12 IST — the answer is in the call, not in the owner's memory.

**Target columns Vinay actually named:** movie name, year of release, start date, end date, territory, Cable, Satellite, Terrestrial, Digital AVOD, Digital FVOD, and per-language dubbing. Rights are binary: **"which rights if it's there it's yes otherwise no"**.

**Columns Vinay explicitly said can be DROPPED from extraction:** `[22:10]` "even like these things are fine we can remove like this year of star cast and all" — so Star Cast, IMDb, Genre, Synopsis, Trailer Links, Negative, Material Availability, VLD are **not** extraction targets.

**Payment terms are excluded from the final table:** `[23:11]` "But at the end, it will come out of it except the payment." The current extraction's payment tranches are allowed to exist as extra data, but they are not part of the master-rights deliverable.

---

## 3. THE SHAPE GAP — measured by L2

| | Vinay's `master data rights.xlsx` | Our `TA-C1A12E9C9D313DD1.export.csv` |
|---|---|---|
| Rows | 100 data rows | 14 data rows |
| Columns | 47 | 28 |
| Unit | **one row per title** | **one row per extracted field** |
| Content | per-title rights matrix | contract-clause fields |

**These are not the same product.** We extract *what a contract says*; Vinay needs *a per-title rights grid*. Only ~3 of our 14 fields map onto his columns.

Fields we currently produce: `term_of_agreement, territory, excluded_territory, permitted_languages, license_fees_payment_tranches, dubbing_rights, subtitling_rights, exclusivity, holdback, excluded_rights, specific_restrictions, kind_of_licensed_rights, name_of_sub_licensee, yt_channels`.

Export quality measured by L2: 14 rows, **8 FOUND / 6 NEEDS_REVIEW**, engine `ta-engine-1.1.0`, all OCR via RapidOCR. **bbox / quote / page / confidence populated on only 11 of 14 rows — 3 rows carry no provenance at all.** Methods: `label_row:table_cell/ocr:rapidocr` ×9, `sentence_pattern:reserved_rights/ocr:rapidocr` ×1, `url_rows/ocr:rapidocr` ×1, blank ×3.

---

## 4. THE PDF VIEWER IS BROKEN — confirmed five times

> `[06:18]` "the only thing is the pdf is not loading properly"
> `[14:19]` "no not properly" / `[14:26]` "I am getting white"
> `[14:46]` "the PDF is not visible clearly"
> `[15:52]` "the pdf viewing is problem"
> `[16:03]` "you can see a small box above that you can see what it actually has"

**~~Root cause established by L2, independent of the call: `Dubuzz Event - REV_Executed (2).pdf` is 100% scanned — 0 of 22 pages have a text layer, 22 embedded images. Not encrypted. There is no text to render. A viewer built for text shows white.~~**

> **SUPERSEDED 2026-12-26 ~15:45 IST by L2 — the diagnosis above is WRONG and must not be used to steer the build.** The scanned-ness facts are true; the causal claim is false. Retained struck-through as history only.

**VERIFIED ROOT CAUSE (L2, 26 Dec 2026, on-disk evidence):** the viewer is **pdf.js canvas**, which rasterises scanned pages correctly. `contract_ocr/frontend/package.json` depends on `pdfjs-dist ^6.5.438`; `contract_ocr/frontend/src/pdf/pdfjsSource.ts` renders via `page.render({ canvas, canvasContext, viewport })`. The worker is present and served: prod `GET /assets/pdf.worker.min-CIqJB0yW.mjs` → **HTTP 200, 1,271,915 bytes**. Nothing is missing from the render path.

The actual defect is that **the source PDF is never fetched unless the user first clicks a navigable row**:

- `contract_ocr/frontend/src/App.tsx:45-77` — `needsPdf` is `sourceAvailability(selection, result.pages).navigable`; the PDF is loaded lazily, only after such a click.
- `contract_ocr/frontend/src/domain/source.ts` — `navigable` is false unless the row is `FOUND` **and** carries a valid `page` + `bbox` + `coordinateSpace`. `OPEN` and `NOT_PRESENT` are never navigable.
- `contract_ocr/frontend/src/components/PdfViewer.tsx` — with `source === null` the `.pdf-page` container is literally `width: 0, height: 0` plus a one-line placeholder, *"Select a FOUND attribute with a valid source region to load the PDF."* In a large empty pane that reads as **a white panel with a small box of text** — precisely Vinay's `[14:26]` "I am getting white" and `[16:03]` "you can see a small box above".

The trap is confirmed on his own document: `TA-C1A12E9C9D313DD1.export.csv` (SHA-256 `0109d5f5f01f3c62a0751ea25f134f654e9586fe5df22d1ba47cf877561653db` — L2 verified this is **byte-identical to `Dubuzz Event - REV_Executed (2).pdf`**, so the CSV is genuinely that PDF's output) carries 14 rows, 8 FOUND / 6 NEEDS_REVIEW, with bbox/quote/page/confidence populated on only **11 of 14** rows. Click a non-provenanced or NEEDS_REVIEW row and the PDF never loads at all.

**Corpus correction:** only **4 of 14** PDFs are scanned (Dubuzz (2) 22p, Dubuzz (3) 22p, Etisalat (2) 32p, Etisalat (3) 32p — 0 text chars). The other **10 have real text layers** (8,652–66,526 chars). "Scanned" is not the common case and was never the cause.

**The fix that ends Vinay's white screen:** fetch the source and render page 1 immediately on run completion, independent of row selection; keep bbox navigation as an enhancement on top. Vinay's own `[18:06]` "this is something like a photo taken as PDF" is an accurate description of the document, not a diagnosis of the viewer.

> **TREE CORRECTION — 26 Dec ~16:00 IST (L2).** The `contract_ocr/frontend/src/...` paths cited above are a **STALE DUPLICATE TREE**, not the shipping path. Those files are untouched since 16 Dec and its dist (`index-9XI9p8e2.js`, `739a0cb1…`) is not what prod serves. **The live working tree is `outputs/l2_1423/theme_a_product/frontend/src/`; prod's release is `outputs/l2_1423/theme_a_product/releases/TA-V1.3/`.** The diagnosis above is substantively correct and the fix landed in the live tree — do not build against `contract_ocr/frontend/src/`.

**FIX VERIFIED LANDING — 26 Dec ~16:00 IST (L2, on disk):**
- `outputs/l2_1423/theme_a_product/frontend/src/App.tsx:296-307` — `applyResult` now calls `void loadSource(id)` unconditionally alongside `loadReview`/`loadGeometry`, with no selection gate.
- `outputs/l2_1423/theme_a_product/frontend/src/components/PdfViewer.tsx:158-170` — the render effect calls `source.getPage(page, scale)` then `handle.render(canvasRef.current)` whenever `source` is non-null, with no dependency on `selection`.

So on run completion the source is fetched and page 1 renders immediately. **Vinay's white screen is closed in code.** Built as `outputs/l2_1423/theme_a_product/frontend/dist/assets/index-Ccf75Pgk.js`, 774,364 B, SHA-256 `8c37dc3c31a6be5308d7f6acfd5a7873825938cee840b312b63b6e6f939ba71e`. **Local only — not deployed.** Prod still serves the stale `TA-V1.3` bundle `c9332c4b…`.

---

## 5. UI REQUIREMENTS — Vinay's exact asks

| # | Requirement | Source |
|---|---|---|
| U1 | **PDF window must be resizable** — "that window is right now fixed so you can make it flexible" | `[08:43]`, `[15:06]`, `[15:10]` |
| U2 | **Click a field → PDF jumps to it**, AND the user can still scroll up/down for context | `[15:23]`, `[15:28]` |
| U3 | **Full PDF must be scrollable so Ctrl+F works** — "if we make it fully scrollable we can do control f also and we can do the search really fast as well instead of just looking at each page" | `[27:17]` |
| U4 | **Highlight the selected page** — "for that selected page we can highlight that page" | `[25:21]` |
| U5 | **Flag for another review + comments** — "put a flag also. So flag for another review. So maybe put a comment also" | `[06:57]`, `[07:01]` |
| U6 | Multi-reviewer, not single-person — "we can't take a single person flag for another opinion… both persons are doing the review… everyone will do the review" | `[07:24]`, `[07:36]`, `[07:39]` |
| U7 | **Previous runs must remain accessible** below the export JSON/CSV | `[23:53]`, `[24:00]` |
| U8 | Demo is key-protected; Vinay copied the key and got in | `[02:08]`, `[02:15]` |

---

## 6. NEW FIELD REQUIRED — "type of rights"

> `[19:37]` "I think there could be the type of rights also somewhere mentioned. If not mentioned, we need to include it"
> `[19:48]` "in terms of agreement or somewhere we need to add one column of rights which rights"
> `[19:54]` "like this is exclusive abod rights and hbod for purdu for netflix yeah and youtube so this is very important"
> `[20:04]` "so after exclusivity maybe we add another column of which type of rights"
> `[20:14]` "i can share you a list of all possible rights yeah and you just select which of which"

**Action:** a new `type_of_rights` column after `exclusivity`, enumerating AVOD / FVOD / SVOD / TVOD / HBOD etc. Vinay will supply the full rights list. He flagged it as **"very important"**.

---

## 7. OPEN QUESTIONS VINAY RAISED

| # | Issue | Source |
|---|---|---|
| Q1 | **Terms of agreement** needs the legal team — "we need to check with the legal team what exactly they mean by terms of agreement" | `[18:52]`, `[25:55]` |
| Q2 | **Subtitling rights** — extracted "English at license cost"; Vinay asked "why it's not included English here" | `[19:13]`, `[19:20]` |
| Q3 | **YouTube channels** — "it's shown some YouTube channel but it needs verification in sub license… YouTube and Facebook also channels are there" | `[17:15]`, `[17:25]` |
| Q4 | **License & payment tranches** — Vinay could not confirm; opened the schedule to check | `[24:37]`, `[26:48]`, `[26:55]` |
| Q5 | **Excluded territory** — "nothing mentioned" | `[18:58]` |
| Q6 | Extraction precision generally — "mostly it's regarding how exact terms are getting into it" | `[11:40]` |

---

## 8. DEPLOYMENT

> `[01:12]` "can you set it up on my machine i have kept it"
> `[01:30]` "just give me the on which port you have made it running i will be able to express it"
> `[01:53]` "you have set up it with the ngrok okay so it is working right now yes it is working"

**Vinay wants it running on his own machine**, not only via ngrok. He asked for the port. The ngrok link worked and the demo key gate worked.

---

## 9. DATA TO USE

> `[11:32]` "Just check those documents. I feel like there are some scope of improvement here."

The zip contains **13 additional executed contracts** under `other docs/` — Alpha Pictures, Lionsgate × ZIPR, Etisalat, Mediacorp, Rajshri, Kable One, Siddharth Broadcasting, FilmKaravan, RDC Media, Parimala & Co, Saina Play, plus a duplicate Dubuzz. **Vinay explicitly said these will help and improve the system.** They are additional training/evaluation data, not the two items discussed in the call.

The two items discussed in the call are: (a) the main PDF `Dubuzz Event - REV_Executed (2).pdf` with its output `TA-C1A12E9C9D313DD1.export.csv`, and (b) `master data rights.xlsx`.

---

## 10. COMMITMENTS MADE ON THE CALL

| Who | Commitment | Source |
|---|---|---|
| Vinay | Will share the full list of possible rights types | `[20:14]` |
| Vinay | Will share a PDF on how they maintain rights | `[20:31]` |
| Vinay | Will send the master data rights file (delivered) | `[20:45]` |
| Owner | Will fix the PDF viewer | `[14:50]`, `[16:03]` |
| Owner | Will show a UI already built for page highlight / resizable viewer | `[25:28]`, `[27:23]` |
| Owner | Will self-verify and report where it is lagging | `[27:31]` |
| Both | **Reconnect after dinner** | `[27:39]` |

---

## 11. WHAT THIS CHANGES

1. **The product target is now explicit and source-backed.** The deliverable is a master-rights register in Vinay's 47-column shape, one row per title, rights as yes/no. Everything before this was inferred.
2. **The PDF viewer is a P0 defect**, not a polish item. It is the reason Vinay "took it as a slice of paper" — he could not see the evidence behind any extracted value.
3. **The current 14-field contract-clause output is the wrong shape.** It is not wasted — payment terms and clause-level fields are permitted extras — but it is not the deliverable.
4. **Three of fourteen export rows have zero provenance** and cannot be traced to a page. That directly undermines the review workflow Vinay asked for.
5. **Vinay's own assessment is 60–70%, "good start".** The gap to close is the output shape and the viewer, not the OCR.

---

## 12. NOT ESTABLISHED

- Speaker attribution is **not diarized**. "Vinay" vs "Srujan" above is inferred from content and context.
- The transcript is machine-generated (whisper large-v3). Proper nouns, product names and Indian names are likely mis-transcribed. **Verify any quoted figure against the audio before relying on it externally.**
- Whether the 13 `other docs/` PDFs have text layers was not measured.
- No accuracy claim is made anywhere in this document. Human gold remains 0/168.
