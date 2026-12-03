# Where the checklist run got to, and what we think

Date: 2026-11-16.

## What we ran

The comparison you described, on the sample folder you shared: the method from the paper against a simple RAG against deterministic parsing, over the 20-point checklist, with sources.

We did not use Kimi. No weight was downloaded and no paid API was called. The judge in the loop was `qwen2.5:3b`, the Ollama tag already on our machine, so nothing about the result depends on a model you have to subscribe to. We also did not have ARI's code, because there is no public repository for it, so we re-implemented the shape of the loop from the blog: BM25 pool, the model ranks the candidates, a RankNet step updates a small scorer that we start from zero, then the folder is searched again. The numbers for the learning rate, the pool size and the rounds are our settings. The paper does not state them.

## The results

Retrieval, seven answerable questions out of the twenty, over 166 pages:

| approach | evidence recall@20 | questions where the evidence is in the top 20 |
|---|---|---|
| simple RAG, BM25 only | 0.571 | 5 of 7 |
| the model ranking the candidates, no learning | 0.714 | 6 of 7 |
| the model plus the learning step, the paper's shape | 0.214 | 3 of 7 |

The learning step made it worse than doing nothing. Not a little worse. 36 points below BM25, and it pulled pages that have nothing to do with the question into the top five, which is the same failure we saw on our small fixture earlier.

It was also slow. 105 model calls for 7 questions is 15 calls per question. At that rate a 20-point checklist takes about two hours and thirteen minutes of model time per folder.

## The finding we did not expect

We then read the numbers off the pages, which is where the useful part is.

A naive deterministic parse of these filings is wrong on 9 of 14 audited figures. The FY25 audited balance sheet in the sample reports last year's total assets, last year's equity, last year's liabilities and last year's trade receivables, under a header that says 31 March 2025. Those numbers are internally consistent, so assets equal equity plus liabilities to the rupee and every sanity check passes. The current-year column is simply missing from the OCR layer, because every filing in the folder is a scan.

That is the dangerous failure, and it is worse than a wrong number that fails a check, because it passes. On the FY24 audited filing the OCR dropped a single cell instead of a whole column, and that one is caught by arithmetic, because the total assets figure is the prior year's while equity and liabilities are the current year's.

Binding a figure to the period that names it, and checking it against the previous filing, catches both. So we built that, and searched the whole folder for the period asked:

| how we read the figures | correct | wrong | said nothing |
|---|---|---|---|
| naive read of the text layer | 4 of 14 | 9 of 14 | 1 |
| period-bound read on one page | 9 of 14 | 0 of 14 | 5 |
| search every filing in the folder for that period | 12 of 14 | 0 of 14 | 2 |

The last row is the engine working from the text layer alone. Twelve of fourteen, no wrong numbers, two honest silences, no model in the loop, on a laptop. The image fallback below closes both of those silences.

## The engine, running on your folder

The comparison above is the experiment. We also turned it into a tool, because you said the core engine has to work for any company. `engine/run_checklist.py` takes a folder and the checklist and gives back twenty rows. On your sample, right now:

| outcome | rows |
|---|---|
| answered, with figure, page, period, scope and arithmetic | 5 |
| partial, with the missing inputs named | 2 |
| a legal threshold that could not be tested, because the input is not in this folder | 5 |
| present in the filing but unreadable in this folder's OCR layer | 1 |
| not in this folder at all, with the labels we searched and where the disclosure is filed | 7 |

The answered rows are for 31 March 2025. Goodwill and intangibles over total assets is 8.67%, lease liabilities over total debt is 6.34%, current borrowings over total debt is 31.83%, net debt to EBITDA is 1.46 times on our definitions, net debt of 241,028 crore taking only cash and cash equivalents, and EBITDA of 165,444 crore excluding other income. Reliance publishes net debt of 117,083 crore, EBITDA of 183,422 crore and a Net Debt to EBITDA of 0.64 on its own definitions, and the one a deal team reads first is trade receivables, up 33.2% against revenue up 7.2%. Total assets of 1,950,121 equals total equity of 1,009,626 plus total liabilities of 940,495 exactly, and the same figures appear in RIL's published consolidated balance sheet.

Two of those figures are not in the OCR text layer at all. The FY25 audited balance sheet keeps both columns in the page image and only the prior-year column in the text layer, so we read the page and declared every value we took, with its page, in `engine/hand_reads.json`, and every row says its source. In production that reading is a vision model on the page, which we have not downloaded and have not named as a spend.

And on the FY25 audited income statement the text layer pairs the annual columns with the wrong years. It prints revenue from operations as 914,472 under the 31 March 2025 heading, when 980,136 is FY25 and 914,472 is FY24. The wrong figure reconciles to the rupee, so every arithmetic check passes, and only the page image catches it. Income statement and cash flow pages on a scan are now read from the image only.

## Overall summary and our observations

1. The method in the paper does not help on this problem, and it does not cost less. We would not build on it. We ran it properly, against a static baseline and against the model without the learning step, and we wrote down the test and the pass mark before running it, so nobody could move the goalposts afterwards. The write-up and the plan are in the project folder.
2. The hard part of this problem is not finding the right page. It is knowing which year a number belongs to. Every vendor in this space shows a citation. A citation into a page whose text layer lost a column is a citation to the wrong year.
3. Most of the checklist is not in this folder. Seven of the twenty questions have no disclosure here: promoter pledges, auditor fees, CSR spend, board attendance, contingent liabilities, ESOP dates and Form D disclosures. Five more are threshold questions whose inputs are not here, so we report that the threshold could not be tested and name the labels we searched. The right behaviour is to say the folder does not contain it, and to name the labels we searched. A system that answers all twenty has answered at least twelve wrongly, and we think that is the number the industry should be measuring itself against, not an accuracy on the ones that can be answered.
4. The checklist also carries legal thresholds in the question itself, for example KMP remuneration against the Section 197 cap, which is 5% for one managing director and 11% overall, and independent directors against the SEBI minimum, which is one third where the chair is a non-executive director and one half where there is no such chair or the chair is a promoter. So the job is not only retrieval, it is comparison against a rule the reader already knows. We now return a comparison or an explicit "the threshold could not be tested" for those five rows, and never a bare figure.
5. The reusable-engine requirement you named is met. The engine takes a folder and a checklist. There is no per-company code.

## What we think this is

A diligence evidence engine for exchange filings. Every answer carries the figure, the page, the period, and the arithmetic that proves it, and says so plainly when the folder does not contain the evidence. The buyer is a mid-market private equity fund or the adviser to one, which is also the tier least served by the analyst tools, since those are priced per seat and are built for data rooms rather than for SEBI filings.

We have one issuer, one folder and twenty questions. That is enough to start building and not enough to call it a market.

## The briefing you asked for

**What the paper does.** It updates a small retriever during search, from the rankings a reasoning model gives while it works. On its own held-out set the blog reports large retrieval gains and a serving cost that falls sharply once candidates are cut down first. The mechanism is: retrieve, let the reasoning model rank the candidates, turn that ranking into an update to the retriever's weights, search again.

**What the paper does not do.** It does not ship an implementation or adapted weights. The pages we hold do not link either, and our own search found no repository. So what we ran was our reimplementation of the loop shape, not their code. It also does not transfer to our corpus: on 166 pages of diligence filings the adapted retriever scored 0.214 evidence recall@20 against 0.571 for plain BM25, and it cost 15 model calls per question. The published analogue closest to it reports a 2.1 percent relative gain over a much stronger starting point.

Our reading of the paper needed correcting, and it has been. A second session found five claims labelled with a page that does not carry them, including the pooled and Writing recall numbers behind the 3.2x and 6.7x multipliers, and one absence claim the pages do not make. It also found ten source facts we had left out, among them that each AoPS run starts from pretrained Ettin rather than from the Writing-adapted weights, and that a full-scan evaluation of the whole held-out set costs about 2.6 hours. The reading has been corrected by a different session, the original is kept, and a further separate session has rechecked the corrected version and found it consistent with the held pages, with no new unsupported claims.

**How the work routes now.** The paper is the catalyst, not the product. The product is a period-bound diligence evidence engine: a folder of filings in, a checklist out, every figure with its page, its period, its scope and the arithmetic that proves it, or an explicit statement that the folder does not contain the evidence. The checklist work is the proof track, not the roadmap.

**What is open for you to decide.** Two things. First, the denominator for the test: we are asking for two more issuers for the proof we want before the booth, and we have not settled whether the final test means three issuers in total or three beyond Reliance. Second, the model budget. The recording says two subscriptions and then lists three, Claude, Groq and Minimax, so we have not treated that count as settled. We have not called any paid API and have used no spend, so the current model budget is zero. Kimi was not called in any of this.

## What changed about the company

**Two companies in India already claim the citation-plus-absence position.** CADO launched on 9 October 2026 and says when nothing answers. Vaultrix maps a request list to evidence and flags gaps. So neither "we cite the page" nor "we say when there is nothing" is a moat. What they do not produce is a certificate: the figure, the period it belongs to, the scope, and the arithmetic that proves it. Our own sample shows the failure they will hit, because a stale comparative reconciles perfectly. We should measure ourselves on wrong-number rate and period-binding success, not on citation coverage.

**The corpus is about to get a second copy.** BSE mandated XBRL for audited annual accounts on 9 October 2026, so the same audited results now exist as a scanned PDF and as tagged facts, and nothing forces the two to agree. That moves the work from reading filings to checking them against each other, and it gives us a corroboration source that does not depend on the scan. VeriFin has already published the same shape of idea, grounding every operand in a tagged fact and checking the result independently, which is why the company cannot be the method and has to be the operating proof.

**The plan if this gets funded.** A seed of ₹25 crore in two tranches, ₹12 crore at signature and ₹13 crore at the month-eight mark, at ₹18 lakh a month. The comparable lane is small and specific: DiligenceSquared $5m, F2 $14m seed, Capsa $18m Series A, Operand $31m at a reported $220m valuation. The number we would have to show an investor is 14 of 14 audited figures correct with zero wrong numbers on issuers we have not built a key for, with the key signed by a reviewer outside our team. Today it is 12 of 14 on one issuer, with no outside review.

## What we need from you, in this order

1. Two more folders in the same shape, from issuers we have not built a key for. That is what decides whether this is a product or a service, and it is the only thing standing between us and the raise conversation. If that is harder than it looks, one folder plus your permission for us to pull one issuer's filings straight from the BSE and NSE public archives would do, and that download is ours to name.
2. The threshold rules, confirm or correct. We have encoded all five from the statute and every row now carries its citation, so this is a check rather than a request. Two things to look at. The checklist says the Section 197 cap is 5%, and that is the cap on one managing director or whole-time director, while the overall cap on total managerial remuneration is 11%, so we compare against both and a reader can see which one a number breaches. And related party materiality now points at Schedule XII rather than a flat 10%, so we compare against the schedule where it differs and say which one we applied.
3. The engine, not a description of it. It runs offline on the same machine, takes a folder and the checklist, and returns twenty rows with figure, page, period, scope and proof, or an explicit absence. It refuses to quote a figure whose period it cannot bind, which is the behaviour we would rather have than a wrong number. One command: python3 engine/run_checklist.py --folder "the folder with the filings".

If this holds up on two more folders, the next thing is a company. If it does not, we say so.
