# CROSS-PROJECT: how VV, RR and MD relate

Merge K9, 4 Dec 2026. Shared frame, shared harness, shared rules, shared people and compute, and the dependencies between the three projects, citing ids. Statements from outside the extraction are marked "portfolio memory".

## 1. Shared frame
- Three workstreams were set on 29 Nov: the RAG-RL intern work, medical-data de-identification, and Vault Vision OCR. K6-012.
- Vinay planned three separate chats for the two of them (Vault Vision, Medical Dataset, RAG-RL). K6-022. Target: build something good out of the three within one to two months, then formalise the arrangement. K6-024.
- Working mode: remote only, quality over hours (K6-068, K6-031); Vinay takes the commercial part of whatever becomes commercial (K6-023).
- On 3 Dec all three were running, driven by parallel agents through one control plane Srujan built on 2 Dec; Vinay answered "Good". K10-014 to K10-018.
- Sequencing seen in the sources: OCR first, then air-gapped CPU deployment for healthcare (K2-109); OCR updates paused on 13 Nov so Srujan could focus on the RAG-RL paper and the Singapore demos (K4-170, K4-210); RAG-RL was the project demonstrated in Singapore (K6-025).
- The widening came from Vinay: on 11 Nov he asked Srujan to put his hand into agentic and other projects besides OCR (K4-037, K7-069).

## 2. Shared harness and tooling
- The first recorded reuse: Srujan told his agent to use his previous harness, the one used for South (Vault Vision), to research how to use the RAG-RL paper. K5-010, K5-011.
- The control plane manages the three projects from one place. K10-016, K10-017.
- Tools named across projects: Claude Code, Hermes and OpenCode for planning (K1-113); Vinay asked to use OpenCode to plan the VV experiments (K1-109); OpenCode Muse 1.3 free and unlimited (K1-115); Grok CLI as the top open-source harness (K5-021); Kimi's council-of-agents research architecture worth studying (K4-133, K4-134, K4-137); MiroFish as the reference system (K4-121, K4-214); an omni router for free API tokens (K4-198, K4-199); free NVIDIA API keys giving 7 to 8 parallel sessions (K4-200 to K4-204).
- Assets built in VV that the direction paper lists as reusable regardless of the reader: the measuring harness, the failure taxonomy of eight modes, the PDF writer and the dispatcher seam. K7-012, K7-092.
- Portfolio memory (outside the extraction): South, that is Vault Vision, is the canonical source for the Hack7 upgrade and is upgraded first; RAG-RL and Medical Dataset adopt the verified reusable core only after South passes its completion gate, and the Medical work keeps a strict separate privacy and provider boundary.

## 3. Shared rules
- Commercial filter: nothing is built that cannot be sold; a licence that blocks commercialisation is ruled out. K7-035, K7-049, K4-029, K4-045.
- Permission-clean models: for VV a base whose licence file passes (K7-080, K7-060); for RAG-RL at least one non-Chinese model because clients refuse Chinese models (K4-060 to K4-063).
- Own understanding, not AI-written text: have a mental model and explain in your own words (K5-057, K5-063); always read before sending and build a checking system (K4-093); a non-Claude reviewer and a human spot check sign off before anything reaches Vinay (K8-014).
- No public number until an independent check confirms it: in VV a held-out test set (K8-116, K8-062); in RAG-RL the intern's result is to be tested for reproducibility (K6-006).
- Boundaries: Vault Stack data and access are not for outside work (K5-131); medical data must be de-identified first (K6-011); the transcript of the 11 Nov call must not be committed to a public repository (K7-038).
- Reporting: a weekly 30-minute conversation (K4-206); short text updates and links in the chat (K2-075, K4-079, K5-084); results asked for in three words with no project named (K10-013).

## 4. Shared people
- Vinay: business and commercial direction; decides headcount, the first buyer and whether a price is acceptable (K6-023, K7-018); will bring people for the VV labelling (K4-039, K4-083).
- Srujan: technical lead across all three (K6-012).
- Akshay Gahlot, CTO and Vinay's younger brother: server purchase and infrastructure (K6-035, K4-074, K4-077).
- David Babu, AI Advisor: reviewed Srujan's early work (K6-036, K1-028). Aryan from IIT B is on the team (K1-009).
- Interns: one intern, a Madras student, produced the RAG-RL checklist result (K6-001, K6-002); two or three from the winter internship are intended for VV (K4-039, K7-066).
- The professor (MIT): author of the RAG with RL paper; intended collaborator for RAG-RL (K4-157, K5-114); Srujan says he worked at MIT with its professors (K4-156).
- Medical-field professionals known to Srujan brought the medical data request (K6-010, K6-033).
- External: a private equity contact and a media company for the RAG-RL side (K4-123, K4-125); Bhashini as organiser and jury for VV (K1-054, K2-090); GIF City (as heard) as sponsor for Singapore (K4-113, K4-114).

## 5. Shared compute and money
- One Vault Stack GPU box (RTX 5090, about 24 GB) served VV; its disk was nearly full and its access broke twice (K1-053, K2-008, K2-026); on 13 Nov about 100 GB was available and Srujan needed 100 GB (K4-066, K4-068).
- RAG-RL runs on Srujan's own machine with small models (K4-168); the Kimi model needs more SSD than he has (K5-058, K5-100).
- MD is meant to be air-gapped and CPU-based (K2-109).
- A company server purchase is on the priority list, with a write-up requested from Srujan (K4-071, K4-078, K4-079).
- Payment is pending across the portfolio: bank details were requested on 6 Nov, a payment form on 10 Nov, and Srujan was waiting for a payment to set up the compute environment (K3-009, K3-011, K4-070). The offer letter promised for 17 Sep has no recorded delivery (K1-031).
- One client from Singapore would make things easy for the whole arrangement, in Vinay's words (K4-171, K4-179); RAG-RL is the product banks showed interest in (K6-026).

## 6. Dependencies and tensions between the projects
- All three wait on inputs only Vinay can give: the VV base decision (K7-006), the labelled pages' location (K2-011), the labelling people (K4-083); the intern's written work and the product details for RAG-RL (K6-006, K6-029); the medical samples for MD (K6-007).
- Priority is unset: VV was paused for the RAG-RL paper on 13 Nov (K4-210), and Vinay's 3 Dec ask for results named no project; Srujan's request for a priority had no reply in the slice (K10-013, K10-020, K10-022).
- Srujan's job search and outside dataset work were the subject of the 28 Nov disagreement; the three-workstream structure, remote-only working and the one to two month target are the recorded state after the resolution (K5-131, K5-138, K6-012, K6-024, K6-068).
- Data does not cross projects in the sources: the hackathon dataset is Vault Stack's (K4-057), the due-diligence documents are company financials (K5-029), and the medical data carries PII (K6-011). Using Vault Stack access for other work is non-compliance (K5-131).
- A possible overlap only noted: the VV literature review cites a study on Indian medical documents where confidence-weighted fusion suppressed bad outputs but raw OCR confidence was unreliable (K8-158).

## 7. Portfolio-level events
- 28 Nov: disagreement on focus and trust (K5-133 to K5-157). 28 to 29 Nov: resolution in a separate WhatsApp call (portfolio memory; no object). 29 Nov: three focus areas, three chats, target, remote only (K6-012, K6-022, K6-024, K6-068).
- Singapore FinTech Festival: booth sponsored (K4-114); what to pitch was still open (K4-115, K4-116); RAG-RL demonstrated and banks interested (K6-025, K6-026).
- YC as a reference point for direction (K2-103, K2-104, K4-108 to K4-110).
- 2 Dec: control plane built (K10-016). 3 Dec: Vinay asks for experiment results across all three (K10-013).
