# Next

As of 3 Dec 2026, 18:02, the live list is `BACKLOG.md` and the handoff is `HANDOFF.md`. The citation-id change named further down landed as engine v10. Do not start it again. The twelve-company filings are on disk and the answer keys are not frozen. The only files meant to leave are the three Word copies named in `reports/README.md`. They are still the 18 November text, and they have not been regenerated. The markdown drafts do not leave.

Everything raised so far, stacked up, with where it stands. The order is what matters now, not the order it came in. The sections below are the record as it stood when they were written.

| # | what was raised | where it stands |
|---|---|---|
| 1 | Clear out every detail belonging to the other project, keep the research paper and the harness mechanics only | done. The repo carries no state from any other project. `AGENTS.md` says so in one line so it does not come back. The gate list, the pre-registration, the board file and the second-pass check were re-written in our words. |
| 2 | Know what the checklist call wants, and answer the two things it asked for: updates on the result, and our summary and observations | done. `reports/vinay-update-draft.md` is written for a peer to read, in our voice, with no third-person framing. It is not sent. |
| 3 | Run the three-way comparison on the real zip: the paper's method, a simple RAG, deterministic parsing, with sources | done. Pre-registered first in `experiment/PREREG.md`, run, written up in `experiment/RESULTS.md`. The paper's method lost by 36 points of evidence recall@20. |
| 4 | Use the papers, the last 30 days and the research reach to find the opportunity, not just the paper | done. Five research lanes plus the market and methods lanes, all sourced and dated. The wedge is in `reports/Agentic retrieval startup opportunity.md`. |
| 5 | Run a council on the wedges and settle on one | done, inside the brief. Four readings held apart, no external model contacted because there was no consent to send anything to another provider. |
| 6 | Start the experiments and find the method that actually works, then make it executable | done for the method question, which came back negative. The engine that won it now runs: `engine/run_checklist.py`. |
| 7 | Adapt the harness from the other project, and pick the real skills out of the long list | done. `harness/SKILL_GATE.md`, `harness/EXPERIMENTS.md`, `scripts/skill_gate.py`, gate G6. 26 always-on skills, all resolving on this machine, with the substitutions recorded. |
| 8 | Build the smallest thing that can be shown, so it can be funded | partly. The engine runs and the output is in `reports/sample-run.md`. Five questions answered end to end with page, period and proof, 2 partial, 5 threshold comparisons that could not be tested, 1 not extractable, and 7 not in the folder. |
| 9 | Fix the notes: team voice, no third-person separation, no approval framing, no typos, no name at the end | done this pass. 43 edits across the notes, the harness, the brief and the research lanes. The law stays in `AGENTS.md` and `VOICE.md`; it no longer repeats itself in every note. |
| 10 | Treat the checklist run as a parallel run, not the roadmap | done. `DISCUSSED.md` carries the recording, and the brief keeps the opportunity work as the main line. |
| 11 | Stack up the concerns and do all of them | this table. |
| 12 | Understand the research group's way of working, not just this one paper | done. `research_notes/Amortized Reasoning Index/lane-author-and-institution.md`. Their evaluation discipline is the transferable part: judge different from teacher, tolerance fixed in advance, a metric a degenerate answer cannot pass. |
| 13 | Figure out how this becomes a funded company | done. `research_notes/Agentic retrieval startup opportunity/lane-funding-plan.md`. Raise of ₹25 crore in two tranches, the comparable rounds, the buyer ceiling, and two India-native competitors who already claim citation plus absence. |
| 14 | Settle the final architecture and build plan | done. `research_notes/Agentic retrieval startup opportunity/lane-product-architecture.md`. The pipeline, the failure modes, and a three-phase plan with exit tests. |
| 15 | Get the reading checked by a second session | done. `paper/READING_CHECK.md`. Verdict is no: 5 claims are labelled with a page that does not carry them, plus 1 absence claim the source does not make, and 10 material things were left out. The correction was rechecked on 2026-11-16: `paper/READING_CHECK2.md`, 16 of 16 items right, 0 still wrong, 0 new unsupported claims. |

## The denominator we have not settled

The repository says both "two additional issuer folders, three issuers total" for the booth-scoped proof, and "three unseen issuers" for the final company gate. Those are different gates and we have not silently picked one. The two additional folders are the immediate booth-scoped work. The final gate asks Srujan to settle whether the company gate means three issuers total or three additional unseen issuers, before any change to the product, the funding case or the go and no-go. Until it is settled, both readings are carried.

## What the last 30 days changed, and what it does to the moat

BSE mandated XBRL for audited annual accounts on 9 October 2026. The same audited results now exist as a scanned PDF and as tagged facts, and nothing forces the two to agree. That moves the work from reading filings to checking them against each other. VeriFin published the same shape of idea: ground every operand in a fact with its concept, period, unit and context, derive the calculation independently and check it with Z3, 304 accepted against 166 for an LLM judge, false accepts from 87 to zero. OCR on degraded scans is commodity at 0.04 to 16.42 dollars per 1000 pages, so OCR is not a moat. TypeSafe AI raised 870 million dollars at a 7.5 billion valuation on 9 October 2026 for a calibrated evidence checker, so the capability is being funded hard. And India vertical AI funding fell 87 percent while enterprise AI rose 70 percent, which changes the raise calendar. What is left to defend is the certificate and the cross-source check.

The moat moves from reading scans to certifying them: figure, period, scope, arithmetic, and a second source that agrees. Our own run showed why, with three different wrong-period paths, two of them still live.

## The decisions that are yours, not ours

1. The issuer denominator for the final gate: three issuers in total, or three beyond Reliance. We are carrying both readings and have changed no product, funding or go and no-go text on it.
2. The demo gate. `AGENTS.md` says no demo before the trial command is in `STATUS.log`. We appended that command as a factual correction today and we have not treated the append as opening the gate. `engine/demo.py` is an engine print, and it stays that way until the gate reading is confirmed.
3. The subscription count for the model budget, given that the recording says two and lists three. No spend until that is settled and named.

## The four unseen failures, and where each one stands now

ITC, Sun Pharmaceutical, Maruti Suzuki and Asian Paints are the four issuers nobody had seen when the engine met them. Each one failed the first time it was run, on the shape of the page rather than on the arithmetic. All four are now development rooms, so none of them counts as unseen evidence any more.

- **ITC** prints "Balance Sheet" with "CONSOLIDATED" on the next line, so the phrase the engine was looking for never appeared in the title window. It failed at 0 of 3 with 0 wrong.
- **Sun Pharmaceutical** prints a letterhead above "Audited Consolidated Statement of Assets and Liabilities", so the title sits at word 41 and the title window ends at word 16. Its columns print dates as 31.03.2024 and a telephone number in the letterhead bridges the two data columns. It failed at 0 of 3 with 0 wrong.
- **Maruti Suzuki** prints its column headings in a header cell that also carries the words "No." and "Page No.", so the reader that binds a date to a data column cannot tell which column the date belongs to. The page carries the key's own figures, 1,153,508 and 856,360, and the engine read none of them. It failed at 0 of 3 with 0 wrong.
- **Asian Paints** prints its equity total as a bold row with no caption, under lines it names "Equity attributable to owners of the Company" and "Non-Controlling Interests". The key says what that uncaptioned row is, from the audited page: 19,399.81 plus 659.24 is 20,059.05, which is the key's total equity, and 20,059.05 plus total liabilities is the printed TOTAL EQUITY AND LIABILITIES 30,371.37. The engine has no row name to match, so it read no equity at all. It failed at 0 of 3 with 1 wrong.

Three general engine versions have landed since, and the first two rooms now pass:

- **Engine v6** changed the title area, the date shapes a filing prints, the numbers that are not columns of a statement, and the rule that a filing which states a year end as its own current year wins. The rooms we know did not move: Reliance stayed at 20 of 20 rows identical on status, value and period, and HDFC Bank, ITC and TCS all bind 3 of 3 with 0 wrong.
- **Engine v7** changed one thing: a year is read only from a number that stands as a year, so a year printed inside a registration number or a CIN can no longer become a statement's year. Sun Pharmaceutical went from binding nothing to binding all three year ends, with 2 wrong numbers, both at 31 March 2024. The engine gave 854,996.5 for total assets where the key says 854,628.8, and 671,259.4 for total equity where the key says 671,059.7. That wrongness was predicted before it could happen, in the written-down fix below.
- **Engine v8** is that written-down fix, now run. The filing that states a year end as its own current year wins, and the other figure is recorded on the row as a disagreement instead of being discarded. Sun Pharmaceutical goes from 3 of 3 with 2 wrong to 3 of 3 with 0 wrong, and the two 2024-03-31 figures now equal the key, 854,628.8 and 671,059.7. HDFC Bank, TCS and ITC each bind 3 of 3 with 0 wrong. Reliance stays at 20 of 20 rows identical, the shared corpus still reads 1,210 lines, and 7 bindings across the five rooms carry a restated disagreement. MEASURED by re-running the scorer and the regression, not by reading the worker's log.

This is the one result so far where a change written down before the run is what removed the measured wrongness, without disturbing any room that already worked. It is still not a generalisation claim: all four issuers are now companies we have seen.

One fix is still written down and not yet run:

- `experiment/PREREG.citation-id.2026-11-18.md`: every printed page reference resolves to exactly one page. Today 17 of the 35 hand-read citations print a plain page id that is not a key in the corpus, and four files in the room share that file name.

The honest state of the product-or-service question today is unchanged: the engine is a service until it reads a company nobody has seen, and we have now run four unseen companies and not one of them passed. The fifth-company rooms for Maruti Suzuki and Asian Paints are on disk with their keys frozen, and both have been run and both have failed, so the next unseen company is a seventh.

## What the 17 November call set, from his own transcript

1. **Timing at data-room scale.** He asked how long the ranking would take with 10,000 documents and said he needs the number from us. We measure it on the 253-document room we now have, then on a synthetic corpus at 10,000 pages, and we quote the per-page cost and the per-folder cost.
2. **The model-only arm, without the deterministic machinery.** He asked how close the model alone gets, and said the findings should be shared with the professor. This is a new dated pre-registration before any run, and it is the comparison he actually wants.
3. **The Diligence-SOP sheets mapped to our vocabulary.** The rules for the threshold questions live in the checklist he shared, so ask two is answered. We start with the financial statements sheet and the directors report sheet, because those are the ones our machinery already touches.
4. **A plain-language note from us, not from a document.** He asked for the candidate-ranking explanation in our own words rather than something written for him.

## What is left, in the order we should do it

1. **Corroboration, not a better parser.** The period binding now works on the quarterly filings and fails on the annual ones because the scan dropped header years and reversed one cash flow row. The next step is a second source for the same figure, tagged data where it exists, and a rule that a disagreement stops the row. That is also the shape VeriFin published, and it is what the XBRL mandate makes possible.
2. **Fix the reading where the second session disagreed.** Done on 2026-11-16. Five claims were labelled with a page that does not carry them, one absence claim did not hold, and ten material things were missing, including that the AoPS runs start from pretrained Ettin and that a full-scan evaluation costs 2.6 hours. The correction was written against `paper/READING_CHECK.md` by a session that did not write the reading, and the correction was rechecked in `paper/READING_CHECK2.md`: 16 of 16 items right, 0 still wrong, 0 new unsupported claims. Nothing is left in the reading work.
3. **The identity gate is now three-state**, so a page we cannot evaluate no longer reads as a pass, and a cross-filing disagreement takes the newer filing and records the disagreement instead of taking whichever file came first. Both landed today.
4. **The two figures the engine abstains on.** Cash and cash equivalents for 31 March 2025, and total assets for 31 March 2024 on the FY24 filing. Both are on pages where the scan dropped the cell. Reading the page image is the model's job here, and that is the first place we let one in.
5. **Three issuers we have not built a key for.** The gate on product against service. Four have now been run and all four failed, so all four are development rooms and none counts as unseen any more; the third is still needed. The restated-comparative rule has landed as engine v8 and took Sun Pharmaceutical from 2 wrong to 0 wrong. The page reference that resolves to one page is still dated and not yet run. The two causes the fifth and sixth companies found are also general and also dated by the results note: a date that sits in a header cell carrying other words still binds to its column, an uncaptioned bold total row under an equity heading is the equity total, and a cell split at its decimal point is one number. Then a seventh company nobody has seen, under the same rules: engine frozen, answer key from the annual reports, both before the run.
6. **The booth.** Wednesday 18 Nov. The card is written and runs: `python3 engine/demo.py --folder "private/diligence-sample/sample due diligence data"`. It prints one answered question with its certificate, one refusal with the reason, and the honest counts. It has to be the period and the proof, not the paper's method, because the paper's method is now a negative result.
7. **The reading check** is written, the reading has been corrected against it and the correction has been rechecked, so this is closed: `paper/READING_CHECK.md` and `paper/READING_CHECK2.md`.
8. **Pricing.** Per-deal against the $50,000 project anchor and per-seat against the $3,300 and $10,000 tools.

We left on Monday evening, 16 Nov. The event starts Wednesday, 18 Nov.
