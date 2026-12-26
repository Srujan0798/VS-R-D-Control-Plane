Srujan reads this. It has not been sent. Written 3 Dec 2026, evening; final measured results added 4 Dec. The earlier six lines are withdrawn. The Asian Paints fix they described as still running is done. The note below is the one to read.

1. Vinay asked at 1:35pm on 3 Dec whether there are experiment results. He did not say which of the three pieces comes first. This is the RAG-RL result.

2. Page finding, 16 Nov, one room, seven questions. Keyword search reaches evidence recall at 20 of 0.571. The teacher's own order, with no learning, reaches 0.714. One learning step on that order drops it to 0.214. The learning step is the loss. That run is closed.

3. Page finding, 2 Dec, the same eleven Reliance filings, on our own questions: seven to build the ranker, twenty-two held out. Our learned ranker puts the right page first on 9 of 22 (0.409). Keyword search on those same questions does it on 3 of 22 (0.136). The bar we registered was 0.90. We did not meet it.

4. The written note on the other setup says eleven filings, twenty rules, one hundred twenty-six questions, six filings to build and five held out, fifty-six test questions. It says keyword search puts the right page first 65 percent of the time, and that both the small model trained in 25 seconds and the fine-tuned 1.5B model reach 96 percent. Those fifty-six questions are not our twenty-two. The two rates are not one comparison. We need that question list and that answer key before the columns can sit side by side.

5. Answers, on our twenty-two held-out questions. The engine was right 5 times, wrong 0 times, and refused 17. The note says hand-written rules were right 48 of 56 with 0 wrong, a local model alone about 35 of 56 with 13 wrong, and the combined path (rules, then a second read of damaged rows, then a vision model, then a person) was right 54 of 56 with 0 wrong, the other two going to a person with the page number. Our gap on this set is refusal, not a wrong number. The shape we are holding is the same one: rules first, refuse rather than guess, a person gets the page.

6. Balance sheets, 3 Dec. HDFC Bank, TCS, ITC and Sun Pharma each bind 3 of 3 with 0 wrong. Maruti and Asian Paints each bind 2 of 3 with 0 wrong. The earlier Asian Paints cash figure, 0.34 instead of 829.34, is gone. Maruti and Asian Paints were used while that fix was built, so those two scores are development results. The Reliance checklist is unchanged: 20 of 20 rows, 0 wrong.

7. A table-of-contents first pass, on the filings we already have, ties keyword search. Only 3 of 230 Reliance filings and 0 of 292 TCS filings contain a table of contents.

8. The twelve-unseen-company test is now finished. The frozen engine produced 24 of the 828 key values, or 2.90 percent coverage. All 24 produced values matched the key. Only Dixon passed the per-company rule, with 2 of 3 balance sheets; JSW Steel bound 1 of 3 and the other ten bound 0 of 3. This is a reading-coverage failure. Because only 24 values were produced, below the registered floor of 150, we do not claim a wrong-number rate or accuracy percentage.

9. The faithful test of the paper's student is also finished. On Reliance, transfer evidence recall at 20 was 0.0000 against the registered 0.5000 bar, so the registered kill fires and that student track stops on our corpus. On TCS it was 0.5952 against 0.5476, so it passes on that room. We did not retune the run or move either bar. The result is about our local-teacher/paper-student pair, not a universal claim about the paper.

10. Still open: we need the other team's 56 questions and answer key for a like-for-like comparison. The second extractor on damaged rows and the multi-room timing measurement have not been run. Nothing in this note has been sent by an agent.

