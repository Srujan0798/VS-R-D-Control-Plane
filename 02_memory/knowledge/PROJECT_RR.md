# PROJECT RR: RAG-RL (financial due-diligence retrieval and rule checking)

Merge K9, 4 Dec 2026. Context, constraints, decisions, open asks and the recommended next five actions, citing ids. Note (K9): K6-019 (the 29 Nov naming of the project as "RAG RL") was dropped at merge; the name is carried by K6-012, K6-022, K6-025 and K6-027.

## 1. Context
- The task, in Vinay's words: finance firms collect a company's documents and financials; the work is to check whether the company complies with rules defined by the Government of India for tax filing and the period; two steps, first retrieve the right information, then check it against the rules. K5-037, K5-038, K5-041, K5-042. Rule examples: advance tax payable before the 15th of the quarter ending; a minimum of three directors. K5-030, K5-031. The checklist is fixed in most due-diligence cases and holds all the rules. K5-091, K5-089, K5-113. Big and small CA firms do this today. K5-039, K5-040.
- Existing assets (13 Nov): a full-fledged due-diligence application that takes a checklist and rules and generates the end-to-end report in a minute, mostly rule-based and deterministic; the only gap is the model and setup; it runs completely on-premise. K4-117 to K4-119, K4-167, K4-124. An autonomous research use case for a private equity fund, with a reference to MiroFish. K4-120, K4-121. A search product for a media company, in its final stage, built on Firecrawl plus other search APIs and browsers, usable without Google. K4-125 to K4-131, K4-213. A private equity contact gave 50 to 60 points to check. K4-123.
- Commercial state (29 Nov): the product was demonstrated in Singapore; very big banks have shown interest; Vinay expects to sell it to one or two good clients within a month or two. K6-025, K6-026, K6-028.
- The paper: Srujan's group at MIT published a method that does RAG and reinforcement learning at the same time, very good at extracting from multiple sources. K4-157 to K4-159. Vinay shared the blog post "Amortized Reasoning Index" (ARI): a retriever that updates its own weights during search using relevance judgments from a reasoning model (Kimi-K3); starts from Ettin-0.4B; 20-query batches over three rounds; Recall@100 gains of 3.2x to 7x; about two seconds per query on one H200; no relevance labels needed. K6-060 to K6-067. The paper shares code. K5-044, K5-045.
- Data: a sample RAG dataset whose checklist has 20 items to find (K5-033, K5-034); a shared due-diligence folder with a "new" folder whose first sheet is the compliance checklist, the Reliance Industries set (board meetings, financial results, company updates), around 300 documents, maybe 500; the sample had been sent by mail and the link was then put in the chat. K5-076, K5-082 to K5-086, K5-111. The latest docs carry the last three questions. K5-073, K5-087.
- Srujan's results so far: the ARI library is set up; his agent researched how to use it through his previous harness (the South/Vault Vision harness); the method works without RL, as model ranking of candidates plus the learning step; the ranking step used a Gwen (Qwen) model rather than Kimi because Kimi needs more space; the no-training variant is 13 to 14% better than normal RAG; about 15 model calls per question (five calls over three rounds). K5-006, K5-010, K5-011, K5-052, K5-054, K5-055, K5-058, K5-059, K5-061, K5-069, K5-104, K5-105, K5-110. Finding the page is not the main thing; knowing which year and figure each figure belongs to is; a timeline matters. K5-077, K5-078. He reported three findings. K5-080.
- The intern's parallel result (29 Nov): Vinay assigned the paper task to an intern who fine-tuned an encoder model to find the right page for each checklist point and also used IBM's "stair method" (as heard); combined, accuracy rose to about 97 to 98% on the checklist questions. K6-001 to K6-005. Vinay will send her written work so Srujan can test reproducibility. K6-006.
- Singapore: Vinay wants ready finance examples and good demos to show companies at the Singapore FinTech Festival; one client from there would make things easy. K4-172, K4-173, K4-178, K4-181, K4-179.
- Documents Srujan sent on 18 Nov: a short note for Vinay, a findings note for the professor and a detailed report for Vinay. K10-009 to K10-011.

## 2. Constraints
- Clients refuse Chinese models; if a mix of models is used, one should be non-Chinese (Mistral, NVIDIA). K4-060 to K4-063.
- The Kimi model needs more SSD storage than Srujan has; small models are to be checked instead. K5-058, K5-100, K5-102, K5-116.
- Ranking over every page is time consuming; Vinay asked about 10,000 documents and the processing time per page. K5-067, K5-070, K5-071, K5-109.
- The engine must run on their machine and take a folder and a checklist. K5-090, K5-099.
- The retrieval must return the result with the full source. K5-032.
- Vinay wants Srujan's own understanding and explanations in his own words, not written via AI. K5-057, K5-063, K5-106, K5-107.
- Medical data is a different project. K6-008.

## 3. Decisions (current; see DECISIONS.md)
- Implement the MIT paper and integrate the new RAG method into the due-diligence RAG modules. K4-164, K4-165.
- Compare three approaches: the paper's method, simple RAG and a deterministic check; if improvements show, build a lot on top of that method; if the core engine works, the software part can be made quickly for any company. K5-046, K5-047, K5-048.
- Map the needed documents deterministically and answer only from those, instead of asking the model over all documents; Srujan is already building one tool that way, and wanted the paper method as an independent point of view. K5-092, K5-093, K5-094.
- An index or table of contents so the model ranks page numbers instead of reading every page (Vinay's proposal). K5-068.
- Share the findings with the professor and try to open an MIT collaboration, after experimenting on the method. K5-095, K5-114, K5-097.
- Make the RAG-RL engine robust enough to beat any other player on financial accuracy of results. K6-027.
- Parked: smart investing is worth thinking of in about three months. K4-140.
- Stopped for a pause: Vinay asked Srujan to stop fine-tuning for one or two days on 13 Nov and focus on the paper and the demos. K4-170.

## 4. Open asks
From Vinay (details in REQUESTS_AND_CONCERNS.md):
- A robust engine that beats any player on financial accuracy (K6-027); the benchmark to beat is the intern's 97 to 98% on the checklist questions (K6-004), pending her written work (K6-006).
- Answer the last three questions in the latest docs (K5-073, K5-087); send everything, more documents are better (K5-081); more folders including the large Reliance folders so they can train (K5-072, as attributed in the extraction).
- Check the method and text him (K5-064); explain model ranking in very simple terms with an example, in his own words (K5-056, K5-057, K5-106); have his own mental model (K5-063, K5-107); explain the big picture and how to route the work (K5-036).
- The retrieval should return the result with the full source (K5-032); what the engine means apart from a description (K5-098, answered K5-090, K5-099).
- Send the search library (K4-211) and the MiroFish link (K4-122, K4-212); check the Kimi mode (K4-137, K4-138, K4-215); use MiroFish and Kimi Ultra mode for the research work (K4-214).
- Finance-side fine-tuning examples and good demos for Singapore, with the paper explored by tonight (K4-172, K4-178, K4-181).

What Vinay owes: the intern's exact written work (K6-006), the RAG-RL product details and accuracy part (K6-029).

From Srujan to Vinay (no answer recorded): why the no-training variant is so much better and why accuracy falls steeply after training (K5-060); whether the paper updates weights while extracting or trains on new data (K4-160); which base model the method should run on (K4-166).

## 5. Recommended next five actions (recommendation of the merge, not a source statement)
1. Reproduce the intern's result as soon as her written work arrives: same checklist, same Reliance set, report accuracy per item next to her 97 to 98% (K6-006, K6-004, K6-005, K5-085).
2. Finish the three-way comparison Vinay asked for (paper method, simple RAG, deterministic engine) and report it per checklist question with the full source for every answer (K5-046, K5-032, K5-094, K5-087).
3. Write the plain-language note in Srujan's own words: what model ranking is, about 15 model calls per question, why the no-training variant is 13 to 14 points better, and the time cost at 10,000 documents with and without an index (K5-056, K5-057, K5-061, K5-068, K5-069, K5-070).
4. Clear the small sends Vinay is waiting for: the search library, the MiroFish link, everything Srujan has for the folder, and the answers to the last three questions (K4-211, K4-122, K5-081, K5-073).
5. Build the Singapore demo set on the finance side using small models rather than Kimi, and tell the professor that Qwen rather than Kimi was used (K4-172, K4-178, K5-102, K5-116).
