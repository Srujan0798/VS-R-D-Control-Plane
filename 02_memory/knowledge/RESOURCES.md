# RESOURCES (merge K9, written 4 Dec 2026)

Everything Vinay gave or offered (data, links, accesses, people, compute, documents) and where it now lives, if the sources say. Format: id | date | what | where it lives now | source. Links are given as the chat line that holds them rather than copied, so no access token from a share URL is reproduced here. Section H lists where Srujan's deliverables live, for cross-reference only.

## A. Data Vinay gave or offered (VV)

- K1-008 | 2026-09-09 | The overall strategy document; Vinay asked Srujan to go through it. | location not recorded | wa_K1 line 0017.
- K1-013, K1-019, K7-016 | 2026-09-09 | The dataset, "the whole dataset", starting with a hundred samples and twenty samples for working experiments. | not received: upload issue reported on 10 Sep (K1-022); Srujan suggested mail or any other way (K1-023) | wa_K1 lines 0025, 0037; VINAY_DIRECTION para 2.1.
- K1-069, K1-079, K1-090 | 2026-10-01 | The dataset is 2 lakh (2L) pages, one image per page: raw scans, PDFs and handwritten; "it should be on our server" (the Vault Stack server). | Vault Stack server; Srujan asked where the pages are and whether 1,000 can be profiled on the server without copying them off (K2-011, open) | wa_K1 lines 0163, 0184, 0222.
- K8-043, K8-044 | 2026-11-04 | Proprietary corpus: 202,790 pages catalogued in 24 languages plus mixed-language pages, English and Hindi the largest; sources are government portals, school and board exams, and verification documents. | catalogued, none in training yet, first in line for the next round (K6-042, K8-123) | FINAL deck paras 68, 115.
- K4-057 | 2026-11-13 | The hackathon dataset was fully prepared by Vault Stack, so the licence is theirs and it can be used for testing and for publishing scores. | Vault Stack | call_2026-11-13_1615 02:28.
- K6-039 | 2026-11-04 | Public set used: IIIT handwritten word dataset (Devanagari, Telugu, Indic), about 872K word images in 10 Indic scripts; the test set used is only 5,344 Bengali words (K1-062). | public | vinay slides line 41.
- K6-041, K8-003, K8-127 | 2026-09-29 to 11-04 | Public Sarvam Indic OCR Bench: Apache-2.0, freely downloadable, 6,909 blocks, 22 languages plus English. Used as the main scoreboard, never as training text. | public; Srujan asked Vinay to approve the download (K8-024, done) | vinay slides line 60; Plan v2 pdf para 108; DEEP_LIVE_RESEARCH line 24.
- K1-093 | 2026-10-02 | An X post that might be useful for getting more data. | link in chat | wa_K1 line 0230.

## B. Compute and access Vinay gave or offered

- K1-053 | 2026-09-30 | SSH access to a 24 GB VRAM GPU, to be used for a few hours of fine-tuning (K1-049). | promised | wa_K1 line 0127.
- K1-092 | 2026-10-01 | GPU access in 1 to 2 days. | see next lines | wa_K1 line 0225.
- K1-122, K1-123, K1-124 | 2026-10-12 to 13 | SSH onboarding: Vinay asked for a username, email, device OS and a 4096-bit RSA public key (private key stays on Srujan's laptop); Srujan sent them (Mac M4, 24 GB RAM, 516 GB SSD); Vinay confirmed the keys were configured. | configured | wa_K1 lines 0318, 0324, 0332.
- K1-125, K1-126, K1-128, K1-129, K2-002 to K2-005 | 2026-10-13 to 14 | Tailscale access: a new Google profile logged in to Tailscale with an account on the company domain; three steps for Vinay (tag the GPU box, add an SSH access rule for Srujan's user); Tailscale asked to continue with only one mail account. | set up | wa_K1 lines 0334 to 0350; wa_K2 lines 0354 to 0372.
- K2-007 | 2026-10-14 | Tailscale SSH login to Vinay's RTX 5090 GPU box worked. | working on 14 Oct | wa_K2 line 0390.
- K2-008, K2-009, K2-010, K2-012, K2-016, K2-017 | 2026-10-14 | Box limits: only 4.8 GB free on a 1.2 TB disk; 12 GB of GPU memory held by the gpt-oss server; Srujan asked for a work folder of about 80 GB, permission to install PyTorch with CUDA 12.8 in their own folder, and whether the full 24 GB could be used at night; Vinay stopped the gpt-oss-20b process. | process stopped; the other three asks have no recorded answer | wa_K2 lines 0390 to 0394.
- K2-026 | 2026-10-18 | The Vault Stack server rejected Srujan's SSH key (key revoked or server config changed); the box was unusable anyway with the disk full and a lock on install and training. | state after 18 Oct not recorded | wa_K2 line 0422.
- K4-065, K4-066, K4-068, K4-098, K4-099 | 2026-11-13 | Srujan is getting GPU access again; about 100 GB of storage is available and is very new; he needs 100 GB in total, of which the 2 lakh files take 30 to 40 GB; the blocker is the data, not GPU access. | in progress | call_2026-11-13_1615 04:52 to 11:10.
- K4-071, K4-074, K4-076, K4-077, K4-078, K4-079 | 2026-11-13 | Vault Stack plans to buy its own server with good storage; it is on their priority list; the CTO (Vinay's younger brother) knows networking and servers and can build a private data centre; Vinay asked for a two or three line write-up of the plan and whether it would be bought locally or over the network. | planned, not bought; write-up not recorded as sent | call_2026-11-13_1615 06:07 to 07:15.
- K4-070 | 2026-11-13 | Srujan is waiting for a payment so the compute environment can be set up. | open | call_2026-11-13_1615 06:00.
- K4-114 | 2026-11-13 | GIF City (name as heard) is sponsoring Vault Stack's booth at the Singapore FinTech Festival. | event | call_2026-11-13_1615 15:19, 15:23.

## C. People Vinay offered or named

- K1-028 | 2026-09-16 | David (David Babu, AI Advisor per K6-036) is reviewing Srujan's work and will suggest the next steps. | wa_K1 line 0053.
- K1-009 | 2026-09-09 | Aryan from IIT B is also working on the project from the Vault Stack team. | wa_K1 line 0020.
- K4-038, K4-039, K4-083, K7-079 | 2026-11-11 to 13 | Vinay will identify the right people for the OCR work, bring two or three from the winter internship, bring in people for the labelling, and is willing to put people on it if the future is planned. | offered, not yet named.
- K4-072, K4-073, K4-074, K4-077 | 2026-11-13 | The CTO, Vinay's younger brother (Akshay Gahlot per K6-035): reviews the server plan; knows networking and servers. | internal.
- K6-001, K6-002 | 2026-11-29 | An intern (a Madras student, civil or another branch) was given the professor's paper task; she fine-tuned an encoder model to find the right page for each checklist point. | Vinay will send her written work (K6-006).
- K5-095, K5-114 | 2026-11-17 | The professor (author of the ARI paper, MIT per K4-156, K4-157): Vinay wants to share findings with him and open a collaboration. | planned.
- K7-082 | 2026-11-12 | Hire the person who can check a script the current team cannot read. | planned.

## D. Links and documents Vinay shared

- K1-130 | 2026-09-26 | LinkedIn post for Srujan to skim (two papers: tokenizer expansion K1-039; RL impact on Indic languages K1-040). | link in chat | wa_K1 line 0086.
- K1-131 | 2026-09-26 | LinkedIn post with the accuracy target; "We will beat this accuracy" (K1-041). | link in chat | wa_K1 line 0096.
- K1-037 | 2026-09-25 | Consensus app link, sent after Srujan said he had not received the invite (K1-135). | link in chat | wa_K1 line 0085.
- K1-081 | 2026-10-01 | A ChatGPT share link with a plan; Srujan was to start from the txt file in the first chat. | link in chat | wa_K1 line 0190.
- K1-085 | 2026-10-01 | A second ChatGPT share link with the updated approach (font alignment, K1-083). | link in chat | wa_K1 line 0200.
- K1-132 | 2026-10-01 | A Google Doc with the high-level idea of the new approach. | link in chat | wa_K1 line 0220.
- K1-114 | 2026-10-06 | LlamaIndex blog post "OCR Is Dead, Long Live Agentic OCR". | link in chat | wa_K1 line 0231.
- K1-115 | 2026-10-06 | Vinay's note that OpenCode Muse 1.3 is a free and unlimited model. | wa_K1 line 0291.
- K1-116 | 2026-10-08 | A LinkedIn post. | link in chat | wa_K1 line 0299.
- K1-117 | 2026-10-09 | An X post by LightOnIO. | link in chat | wa_K1 line 0300.
- K1-118 | 2026-10-10 | An X post by VikParuchuri. | link in chat | wa_K1 line 0301.
- K2-001 | 2026-10-14 | An X post by Vik Paruchuri, for reference. | link in chat | wa_K2 line 0352.
- K2-022 | 2026-10-15 | A Google Doc; Vinay had added the methodology to it. | link in chat | wa_K2 lines 0407-0408.
- K2-023 | 2026-10-16 | A Google Drive file; Vinay had made a few changes to his architecture. | link in chat | wa_K2 lines 0410-0411.
- K2-083, K2-084 | 2026-10-28 | The Google Meet link for the evaluation, the team sequence, and the rule to join only when called. Lineup: VaultStack AI (Vinay, Akshay, Srujan), ImmverseAI (Himanshu, Pranay), YellowSense Technologies (Bhaskar, Sharanya, Abhimanyu, Talha, Ashish), ICFOSS (Rajeev R R, Navaneeth S, Meharuniza Nazeem), Mwire Labs (Badal Nyalang). | wa_K2 lines 0577 to 0585.
- K3-007 | 2026-11-04 | Vinay's analysis of the Bodhan AI Indic Open Model License v1.0: open-weight with share-alike, hosting restrictions and scale or revenue thresholds. | in chat | wa_K3 lines 0753-0775; read in full in K7-051 to K7-057.
- K4-052 | 2026-11-13 | A summary of five questions, generated by AI (K4-049). | sent to Srujan | call_2026-11-13_1615 00:45.
- K6-060 to K6-067 | 2026-11-13 | The dianetc.com blog post "Amortized Reasoning Index" by Diane Tchuindjo, Devavrat Shah and Omar Khattab (6 Nov 2026): a retriever that updates its own weights during search (ARI). | inputs/docs/vinay_2026-11-13_dianetc_ari.txt.
- K6-013, K6-014 | 2026-11-29 | A pointer to Sarvam's new releases of that morning. | not shared as a link in the sources | call_2026-11-29_1534 04:22, 04:37.
- K10-001 | 2026-10-26 | Image IMG-20261026-WA0004.jpg sent at 7:04 pm. | content not visible in the export; project unknown | wa_K10 line 0471.
- K10-002 | 2026-10-28 | Image IMG-20261028-WA0003.jpg sent at 2:31 pm. | content not visible in the export; project unknown | wa_K10 line 0662.

## E. RAG-RL data and documents (RR)

- K5-033 | 2026-11-14 | A sample RAG dataset with a checklist; Vinay called it a baby project. | shared by 17 Nov | call_2026-11-14_1847 08:47.
- K5-034 | 2026-11-14 | The shared folder contains a checklist from which all 20 items have to be found. | shared folder | call_2026-11-14_1847 09:56.
- K5-076 | 2026-11-17 | Srujan shared all the due-diligence documents, including CSV files and the downloads folder, with Vinay. | shared | call_2026-11-17_0743 04:57.
- K5-082, K5-083 | 2026-11-17 | A folder called "new" inside the shared due-diligence folder holding a new set of datasets; its first sheet is the compliance checklist. | shared due-diligence folder | call_2026-11-17_0743 10:48, 11:01.
- K5-084, K5-111 | 2026-11-17 | The sample data had been sent directly by mail and not in the chat; Srujan agreed to put the link in the chat. | mail, plus chat link | call_2026-11-17_0743 11:30.
- K5-085, K5-086 | 2026-11-17 | The Reliance Industries set: board meetings, financial results, company updates; around 300 documents, maybe around 500. | shared | call_2026-11-17_0743 12:15, 12:22.
- K5-072 | 2026-11-17 | Vinay asked for more folders, including the large Reliance folders, so they can train on them. | open | call_2026-11-17_0743 01:38.
- K5-073, K5-087 | 2026-11-17 | The latest docs with the last three questions (follow-ups of the key question). | in the shared docs | call_2026-11-17_0743 03:33, 12:46.
- K5-028 to K5-031, K5-037, K5-038, K5-041, K5-089, K5-091 | 2026-11-14 to 17 | Vinay's explanation of the task: compliance documents and financials, rules such as advance tax before the 15th of the quarter and a minimum of three directors; the checklist is fixed in most cases and holds all the rules. | call_2026-11-14_1847 07:02 to 11:34; call_2026-11-17_0743 13:57, 14:30.
- K5-044 | 2026-11-14 | The paper also shares code (Srujan saw small code, K5-045). | with the paper | call_2026-11-14_1847 12:28.
- K6-029, K6-006 | 2026-11-29 | Promised: the RAG-RL product details and accuracy part; the intern's exact written work. | not yet received | call_2026-11-29_1534 12:35, 02:16.
- K4-117 to K4-131, K4-213 | 2026-11-13 | Existing assets Srujan described: due-diligence app (checklist and rules in, end-to-end report in a minute, rule-based and deterministic) and the autonomous research search product built on Firecrawl plus other search APIs and browsers; a private equity contact gave 50 to 60 points to check. | Srujan's team | call_2026-11-13_1615 16:03 to 19:13, 40:24.

## F. Medical data (MD)

- K6-007 | 2026-11-29 | Promised: one or two samples of the medical data. | not yet received | call_2026-11-29_1534 02:23.
- K6-010 | 2026-11-29 | A request for the data came via professionals working in the medical field (Srujan's contacts, K6-009, K6-033). | with those professionals | call_2026-11-29_1534 03:15.
- K6-021 | 2026-11-29 | The work is framed as preparing datasets for frontier companies (a name heard as "Mercall"). | call_2026-11-29_1534 08:21.
- K6-011 | 2026-11-29 | Condition on use: personally identifiable information must be removed first. | rule | call_2026-11-29_1534 03:37.

## G. Money and payment (PF)

- K3-009 | 2026-11-06 | Vinay asked Srujan to send bank account details to the Vault Stack team email address for payment processing. No account number appears anywhere in the extraction. | open | wa_K3 lines 0789-0790.
- K3-011 | 2026-11-10 | A payment processing form (link in chat). | open | wa_K3 line 0803.
- K4-070 | 2026-11-13 | Srujan is waiting for a payment so the compute environment can be set up. | open | call_2026-11-13_1615 06:00.
- K5-135 | 2026-11-28 | Vinay: the GPU and all other access provided are not free; provided on the basis that Srujan would be onboarded (K5-137). | call_2026-11-28_2305 05:48, 08:04.
- K6-024 | 2026-11-29 | Arrangement to be formalised after a one to two month target. | open | call_2026-11-29_1534 10:16.

## H. Where Srujan's deliverables live (cross-reference)

- K1-029 | 2026-09-16 | Srujan's vajrAstra GitHub repository (process and specs). | public repository, link in chat | wa_K1 line 0055.
- K1-048 | 2026-09-30 | AksharDrishti Plan v2 versus the current PPT plan (11-page PDF). | inputs/docs/AksharDrishti — Plan v2 vs the current PPT plan.pdf.txt | wa_K1 line 0116.
- K1-133 | 2026-09-30 | A shared link with all updates. | link redacted in the export | wa_K1 line 0118.
- K2-044 | 2026-10-27 | AksharDrishti_Jury_2026-10-28.zip, the OCR results pack. | sent in chat | wa_K2 lines 0479-0480.
- K2-071, K2-073 | 2026-10-28 | AksharDrishti_M2_TestKit_FINAL_2026-10-28.tar.gz, sent by email, then uploaded to a Google Drive folder so Vinay's team can use it (4 folders, K2-077). | Google Drive folder, link in chat | wa_K2 lines 0543 to 0555.
- K2-079, K2-080 | 2026-10-28 | AksharDrishti_Jury_FINAL.pdf (18 pages) and AksharDrishti_Jury_FINAL.pptx (14 slides). | sent in chat | wa_K2 lines 0566-0567.
- K3-001 | 2026-11-03 | AksharDrishti full deck, PDF and PPTX. | inputs/docs/AksharDrishti_FULL_DECK.txt | wa_K3 lines 706-707.
- K3-004 | 2026-11-04 | AksharDrishti_FINAL_for_Vinay_2026-11-04, PPTX and PDF. | inputs/docs/AksharDrishti_FINAL_for_Vinay_2026-11-04.txt and vinay_2026-11-04_slides.txt | wa_K3 lines 724, 726.
- K3-006 | 2026-11-04 | Terminal_ta_01_HD.png and other images, as requested (K3-005). | sent in chat | wa_K3 line 750.
- K3-010 | 2026-11-07 | An Analytics India Magazine link (RR). | link in chat | wa_K3 lines 0798-0799.
- K3-014, K10-004 | 2026-11-12 | VINAY_DIRECTION_2026-11-12.pdf (15 pages), sent at 9:36 am. | inputs/docs/VINAY_DIRECTION_2026-11-12.txt | wa_K3 line 821; wa_K10 line 0884.
- K10-003 | 2026-10-29 | Image IMG-20261029-WA0027.jpg, 6:45 am. | content not in the export; project unknown | wa_K10 line 0727.
- K10-005 | 2026-11-13 | DOC-20261113-WA0002.pdf, 5:05 pm. | content not in the slice; project unknown | wa_K10 line 0945.
- K10-006, K10-007, K10-008 | 2026-11-14 | IMG-20261114-WA0004.jpg (9:31 pm), DOC-20261114-WA0005.docx (9:45 pm), IMG-20261114-WA0006.jpg (11:17 pm). | content not in the slice; project unknown | wa_K10 lines 1000, 1008, 1012.
- K10-009, K10-010, K10-011 | 2026-11-18 | RAG-RL short note for Vinay, findings note for the professor, detailed report for Vinay, all at 3:05 pm. | inputs/docs/RAGRL - Short note for Vinay - 2026-11-18.txt; RAGRL - Findings note for the professor - 2026-11-18.txt; RAGRL - Detailed report for Vinay - 2026-11-18.txt | wa_K10 lines 1072, 1074, 1076.
- K5-082 | 2026-11-17 | The "new" dataset folder and checklist sheet in the shared due-diligence folder. | shared folder | call_2026-11-17_0743 10:48.
- K5-122 | 2026-11-28 | Srujan's proposal and the reason he was selected (promised). | not yet sent | call_2026-11-28_2305 02:03.
- K10-016, K10-017 | 2026-12-02 | The control plane Srujan built to manage the three projects from one place. | Srujan's tooling | wa_K10 lines 1157, 1159.

## Addendum (resources found by the final count check and placed here, because this file is append-only)

- K1-134 | 2026-10-01 | Vinay named QuickHawk, also called trocr-indic: a vision-encoder-decoder that scans text-line images and prefixes the correct language token onto its output stream. | named in chat; Srujan asked for its training data and accuracy (K1-078, open) | wa_K1 line 0171.
- K4-059 | 2026-11-13 | Text of the kind needed for typed samples can be taken from Wikipedia in Noto format. | public source | call_2026-11-13_1615 03:11.
- K4-174 | 2026-11-13 | Srujan saved the videos on whether RAG is still needed and shared the IBM ones. | with Srujan | call_2026-11-13_1615 31:10.
- K8-140 | 2026-09-29 | Free Kashmiri OCR training data, the 600k-ks-ocr dataset (January 2026), CC-BY-4.0, proposed for the training set. | public | DEEP_LIVE_RESEARCH line 341.
- K7-007, K7-051 | 2026-11-12 | On Srujan's machine: the Apache-2.0 licence file of PaddleOCR-VL 1.6 with a copy of its weights, and the Indic Open Model License v1.0 from the IITM Bodhan-AI Foundation, both read. | on disk | VINAY_DIRECTION para 1, para 3.2.
- K7-088, K7-089, K7-092 | 2026-11-12 | Assets of the old Vault Vision system to carry over: page geometry, line finding and strip tiling; the project's own six-head script router checkpoint (about 104 kilobytes, not Bodhan); the eight-mode failure taxonomy, the PDF writer, the dispatcher seam and the harness that runs a recipe and a test. | in the Vault Vision workspace | VINAY_DIRECTION para 5.2.
