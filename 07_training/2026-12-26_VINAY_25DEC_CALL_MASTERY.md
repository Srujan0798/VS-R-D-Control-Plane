# 2026-12-26 — Vinay 25 Dec call mastery (Record 27)

DOMAIN: Stakeholder call, Vinay Gahlot, 25 Dec 2026 16:05 IST, 28 minutes.
TASK: Know exactly what he asked for, what exists on disk, and what to say next.
GOAL: Srujan can state the deliverable shape without overclaiming, and can name the one thing only Vinay can give.
PILLAR STATUS: Theme A is live and prod serves `index-Ccf75Pgk.js`; the blank PDF panel is fixed and deployed (26 Dec ~17:20 IST). The master-rights table does NOT exist in the shape Vinay asked for. Theme B was mentioned in passing only. Medical and MediaCell were not on this call.

## What actually happened

The opening was personal — Christmas, which festivals are celebrated (Sankranti, Vinayak Chaturthi, Dasara), and that he had been travelling 3-4 days. Then he opened the Contract OCR link himself, used the access key, uploaded a contract and read the fields. He did not watch a demo; he used the product on his own machine.

Verbatim from Record 27 (`raw_call_transcripts.md`, body verified byte-identical to the source transcript):

- `[23:32]` "So, but yeah man good start I see like almost 60-70% going in good direction I think some"
- `[21:23]` "So, essentially we need to at the end from this agreement create this table."
- `[22:26]` "fvod which rights if it's there it's yes otherwise no okay okay then arabic dub all dubbing also"
- `[19:47]` "in terms of agreement or somewhere we need to add one column of rights which rights like"
- `[25:55]` "So also we need to check with the legal team what exactly they mean by terms of agreement."
- `[27:31]` "but good start uh just do some the verification by yourself and see where we are lagging"

## The deliverable shape — this is the whole call

One row per TITLE, in the shape of his `master data rights.xlsx` (47 columns, 100 rows). Columns he named: movie name, year of release, start date, end date, territory, Cable, Satellite, Terrestrial, Digital AVOD / FVOD / SVOD / TVOD, and the per-language dubbing columns. Rights are binary — yes if present, no if absent. Star cast, IMDb, genre and synopsis are explicitly not targets. Payment is not part of the final table.

## What exists, measured on disk 26 Dec

- `05_returns/zee/master_rights_table_FINAL_2026-12-26.csv` — sha256 `212fb370f0fa7dbeb0dbb70d749b98bd1463bf97dd1d671a9bd69fb495da860a`, 9,310 B, 48 columns x 14 rows.
- Every `Product ID` is a PDF filename, so it is one row per CONTRACT DOCUMENT, not per title.
- 588 of 672 cells are `NOT_MEASURED` (87.5%). 36 cells are `yes`, 20 are `no`, 14 are empty (`type_of_rights`).
- The 36 `yes` and 20 `no` cells carry no per-cell provenance (document, page, quoted span) yet.
- The title annexures ("160 Hindi dubbed movies", "15 movies", "73 movies") have never been extracted.
- The viewer fix is live: prod serves `index-Ccf75Pgk.js`, 774,364 B, sha256 `8c37dc3c31a6be5308d7f6acfd5a7873825938cee840b312b63b6e6f939ba71e`, verified from the served asset.

## What he can say to Vinay

- "The blank PDF panel is fixed and live." — true, verified from the served bundle.
- "You were right about the output shape. What we have is one row per contract. What you asked for is one row per title. That is the next build."
- "Roughly half of the 14 fields still come back as needs verification."
- Ask for the one thing only he can give: the `type_of_rights` vocabulary — the enum values behind AVOD / FVOD / SVOD / TVOD / HBOD and the per-language dubbing columns. Until then that column stays empty.

## What he must not say

- No accuracy percentage. None has been measured on this corpus.
- No claim that the master-rights table exists. It does not, in the required shape.
- No claim that title-level extraction is done or scheduled.
- Do not send a second access key; use the one already in the chat.

## The discipline lesson from 26 Dec

Eight false or misattributed hashes were caught across the portfolio in one day, two of them inside L1-A's own return (the corpus CSV and the UI_BUILD return file). The rule that follows: never print a hash you have not just recomputed from the file, and if you cannot recompute it, write "not recomputed". A confident claim without a recomputed hash is the same defect as a confident `no` without a page quote.
