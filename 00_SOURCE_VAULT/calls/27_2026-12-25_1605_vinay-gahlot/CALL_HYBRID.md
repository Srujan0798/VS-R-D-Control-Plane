# CALL RECORD 27 — 2026-12-25 16:05 IST — Vinay Gahlot (Contract OCR live test + master rights table)

**Status:** PROVISIONAL — raw whisper large-v3 transcript only (machine transcription, no speaker diarization; attribution caveats apply, e.g. [16:03] "problem I will fix it" is plausibly Srujan). Refined record 27 in `03_RAW_REFINED_CALL_TRANSCRIPTS.md` and canon append in `02_RAW_CALL_TRANSCRIPTS.md` are PENDING and recorded as open items. Audio and transcript preserved in `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/`.

## Provenance
- Audio: `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/Vinay Gahlot(00917976828201)_20261225160544.mp3`, 6,753,600 B, SHA-256 `994d71669899c9dafb7f0e90917631ec39f3da1f0bf72e18c21e9ac8cd7e7ed4`
- Transcript: `02_memory/sources/owner_ingest_2026-12-25_vinay_call_and_contracts/call/TRANSCRIPT_whisper_large_v3.txt`, 17,676 B, SHA-256 `f79db9917943298c1ee4e22465a351d1cf8d074509c5551934a1acfe4698e1f9` (whisper large v3, 332 timestamped lines)
- Downloaded-original match: Downloads copies of audio/zip/xlsx hash-match these vault copies (verified 26 Dec ~00:0x IST).

## Facts (timestamp-cited, from the raw transcript)
1. Vinay joined, accessed the live Contract OCR demo on the ngrok URL with the access key, and tested it himself on his own document [01:24–03:47].
2. **PDF viewer failure (top UI blocker):** the PDF panel showed white/blank for Vinay while the small indicator box displayed the extracted text; data fine, PDF not rendering [06:18–06:32, 14:15–14:50, 15:52–16:03].
3. **Requested UI changes:** make the PDF window flexible/resizable (width/height) [08:43–08:59, 15:10–15:28]; make it scrollable with page-jump and highlight of the whole selected page [24:45–25:28]; enable control-F search [27:10–27:23]; for photo-taken PDFs where coordinates cannot map, show the page number [18:01–18:24].
4. **Requested human-workflow feature:** "flag for another review" — if a reviewer is unsure, flag for another person's opinion; wording as opinion, not review [06:51–07:42].
5. Output quality: "the output is I would say fine like all the 14 categories" [08:15–08:33]; about half the 14 show values, half "needs verification" [13:37–13:52].
6. **New data:** a zip of original contracts reached him via Nilesh; he shared the drive link [04:25–05:01, 10:26–10:46]. Folder structure: main PDF + its OCR output CSV + "other docs" folder of original contracts (movie/series annexures: Black Widow, Sunflower, etc. with name, duration, rights) [10:53–12:35]. The CSV is the OUTPUT of running OCR on the main PDF [10:53–11:16].
7. **type_of_rights column:** add a column after exclusivity for the type of rights (e.g. AVOD/HBO(D)/YouTube, exclusive per territory); Vinay will share a list of all possible rights and a PDF on how they maintain rights [19:36–20:45].
8. **END DELIVERABLE:** from each agreement produce the master rights table per the shared `master data rights.xlsx` — movie name, year of release, start/end date, territory, cable/satellite/terrestrial/digital/AVOD/FVOD yes/no, Arabic/all dubbing; CSV/JSON export should match that format [21:23–23:04, 23:27–23:29, 25:35–26:33].
9. **Verdict:** "good start I see like almost 60-70% going in good direction" [23:32–23:44]. Territory identifies; excluded territory not present; permitted languages present; license-and-payment needs checking; terms_of_agreement not coming — needs the legal team's definition [25:48–26:21].
10. Next connect after dinner the same evening; Vinay to show a UI he has already built [27:27–27:52].

## Attachment pointers
See `ATTACHMENTS.md`.


---

## Status update 2026-12-26 22:00 IST — canon append DONE (was PENDING)

The "PENDING" note earlier in this file is now resolved:

- `raw_call_transcripts.md` → **Record 27 appended**; body verified byte-identical to `TRANSCRIPT_whisper_large_v3.txt` (17,676 bytes, sha256 `f79db9917943298c1ee4e22465a351d1cf8d074509c5551934a1acfe4698e1f9`). File sha256 after append: `d022218646fed6fecf736f3f45b811392e1f6d9c7a7f75937d48eb3d8c95b66d`.
- `raw_call_transcripts_refined.md` → **Record 27 refined record appended** with 23 programmatically verified verbatim quotes and an addendum updating scope, priority rules, project deltas, to-do and provenance. File sha256 after append: `f6c49f30561fc0e41be48b7a9f5682130d826789654fee42dfb80e8393c9803e`.
- Both appends are strictly additive; prefix integrity verified PASS.
- Still **not** done and still owner-gated: nothing in this call authorises an external send, and the master-rights output shape Vinay asked for is an open product requirement, not a completed deliverable.
