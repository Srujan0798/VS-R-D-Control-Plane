Update on the medical audio project (4 Dec 2026) — for Srujan to review before anything is sent.

**Big picture.** We are turning the doctor-patient and follow-up call recordings into a clean, licence-ready Bengali medical speech dataset: every recording is transcribed, all personal information is blanked out, and the result is packaged in the format model companies buy. The whole chain runs offline on our own machine, so no patient audio ever goes to a cloud or to an outside model company — that is the part healthcare clients will pay for.

**What is built and working.**
- One command takes a folder of recordings and produces: cleaned 16 kHz audio, a transcript with personal information blanked, a packaged release with train/validation/test splits, and a written report. It can be stopped and restarted without redoing finished work.
- A personal-information pack for human reviewers: a list of every blanked item to sign off, plus a checker that refuses a pack with a missing item, a wrong label, a wrong file reference or unblacked digits.
- A written deployment plan (which speech models can legally and practically run on a normal CPU, with licence and speed facts) and a delivery-format guide (audio plus one line per recording; single file, Parquet or TAR shards).

**Measured results (each with its comparison).**
- Personal-information blanking on our own made-up test sets: **0 lines left dirty out of 1,700** across five of six sets, against **55, 34, 36 and 47 dirty lines** in the same four sets before today's repair — from "nearly a fifth of lines leaking" to zero. The sixth set still shows something on **5 of 340** lines.
- On a test set written separately by a second pass (120 lines, written to be harder): **22 of 120 lines** still show something, so the rules are **not finished**. The comparison we care about is 0 of 1,700 on our own sets versus 22 of 120 on the independently written set — that gap is exactly what we are closing now, and we are not hiding it.
- Second independently written test set: **150 lines, 0 label errors, 142 of 150 (94.7%) in Bengali**, versus 82 of 120 (68%) in the first one — a better match to real Bengali medical speech. Both sets are frozen with recorded file hashes, so results cannot be quietly changed later.
- Packaging: from 6 test recordings we shipped **26 usable segments and rejected 4 defective ones**, split **17 train / 4 validation / 5 test with zero overlap between splits**; 30 duration and checksum checks passed with 0 failures, and all 15 report sections complete.
- Batch run: **9 of 9 steps skipped on a re-run** and the output was byte-identical, against redoing all 9 from scratch before the resumable step was added.
- Human review pack: **39 items, 39 spans, 39 of 39 rows signed off, 0 missing, 0 blocking**, and all **14 of 14** checks fire on a deliberately broken pack (wrong label wording, missing Bengali text, leftover digit runs, broken manifest) — a broken pack is rejected, not quietly approved.
- CPU deployment: the small MIT-licensed speech model from the Whisper family (OpenAI's model, distributed by Systran, non-Chinese origin) transcribes **13 minutes of audio in 1 minute 42 seconds** on 8 ordinary CPU threads (published figure, about 7.6× faster than real time); the larger MIT-licensed model is ~3.15 GB on disk and better on quality but has **no published CPU speed or memory figure**, so we must measure it ourselves before promising a speed. Best published Bengali read-speech error rates are **10.8%–13.9%**; medical code-mixed dialogue will be worse than read speech, so we treat those as a ceiling, not a forecast.

**What it means commercially.** Air-gapped CPU deployment is what healthcare buyers ask for: the recordings and transcripts never leave the hospital's or our machine, there is no per-minute cloud cost, and it can be licensed on-premises. One caution for the licence chain: the only all-language model big enough is **CC-BY-NC (non-commercial)**, so a paid dataset must be built on MIT/Apache models instead — that is the path we recommend and it does not block us.

**Not done yet, honestly.**
- The blanking rules still miss or mis-handle personal information in Bengali script and some categories — we have the gap measured and the fix in progress. The latest independent gate remains **22 of 120** lines with a miss or wrong split; it does not pass yet.
- No real customer recording has been processed: consent and the delivery target are still unconfirmed, so the real samples stay untouched on our machine.
- No speech model has been fine-tuned yet, and no measured accuracy number exists for our medical audio; the published numbers above are read speech.
- Human sign-off has been tested on made-up data only; no real de-identified output has been reviewed by a person yet.

**Next.** We finish the Bengali-script blanking and re-test against the independently written set, then measure the larger model on our own CPU, then run the real samples through the finished chain with a human sign-off before anything is delivered. Whenever you want to see it rather than read it, we can send a short redacted audio sample with its review pack — nothing patient-related, made-up data only.

**One thing we need from you.** The consent/agreement for these doctor-patient and follow-up recordings, and who we get it from. It is the only thing that stops us from running the real samples, and without it there is no deliverable to sell. Everything else we can keep moving on our side.
