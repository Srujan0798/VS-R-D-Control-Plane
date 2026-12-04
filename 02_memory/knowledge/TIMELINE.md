# TIMELINE (merge K9, written 4 Dec 2026)

One line per dated event, oldest first. Format: date | event | ids. Dates are as recorded by the extraction workers; call times are in the source names. Id ranges never include an object dropped at merge.

## September 2026
- 2026-09-08 | Vinay: offer letter being prepared and may be released in a few days; asks to connect on Wednesday; will share onboarding resources; work must follow IIT G guidelines. Srujan: Wednesday 4 to 5 pm or after 6 pm works. | K1-001 to K1-005
- 2026-09-08 | Vinay shares the meeting invite. | K1-006
- 2026-09-09 | Srujan is ready to start and asks for updates; Vinay shares the overall strategy document; Aryan from IIT B is also on the project; team call within 1 to 2 days. | K1-007 to K1-010
- 2026-09-09 | Vinay: first focus is how to label the dataset already held; he will share the data and the whole dataset, starting with a hundred samples and twenty for experiments. | K1-011, K1-013, K1-019, K7-015, K7-016
- 2026-09-09 | Srujan: labelling only applies to proprietary government and exam scans; asks born-digital or photographed; asks for 20 to 30 sample pages; labelling workflow already prepped (schema, conventions, QA). | K1-016 to K1-020
- 2026-09-09 | Vinay: the dataset will be with Srujan that night around 11:30. | K1-021
- 2026-09-10 | Dataset upload hit an issue; Srujan suggests mail or any other way and asks for the meeting recording and notes. | K1-022 to K1-024
- 2026-09-16 | Srujan asks what stage the project is at and what his position is; Vinay was on a project delivery in Delhi and says Srujan is going in the right direction. | K1-025 to K1-027
- 2026-09-16 | David is reviewing Srujan's work; Srujan shares the vajrAstra repository; no offer letter yet; Srujan wants a chance to collaborate in the startup. | K1-028 to K1-032
- 2026-09-17 | Vinay: offer letter by the weekend; collaboration is definitely possible. Srujan free from the evening of the 22nd. | K1-031, K1-033, K1-034
- 2026-09-24 | Srujan has completed his exams; Vinay: 10 days to build for the hackathon. | K1-035, K1-036
- 2026-09-25 | Vinay sends the Consensus app link after Srujan reports no invite. | K1-037, K1-135
- 2026-09-26 | Vinay asks Srujan to skim two papers (tokenizer expansion; RL impact on Indic languages) and shares an accuracy-target post: "We will beat this accuracy." | K1-038 to K1-041, K1-130, K1-131
- 2026-09-28 | Vinay asks about the draft plan; Srujan is working on it. | K1-042, K1-043
- 2026-09-29 | Srujan lists new methods to integrate and commits to the final plan by the next day; Vinay: looks good, will brainstorm and finalise. | K1-044 to K1-046
- 2026-09-29 | Srujan's live research note: Sarvam Vision 2.1 at 87.39 on its own Indic bench; tactics (small split first, per-language table, Laya over Jev, LoRA main path) and rejected methods. | K8-125 to K8-145
- 2026-09-29 | Vinay's process asks (as recorded in the direction paper): walk him through the process, flowchart, benchmark with 5 or 10 samples per language, 15 to 20 minute cross-question, deliverable is a draft research plan. | K7-019 to K7-024
- 2026-09-30 | Srujan sends the Plan v2 versus PPT plan PDF and a shared updates link; asks about GPUs, the Bhashini deadline and registration. | K1-048 to K1-051, K1-133
- 2026-09-30 | Vinay: SSH access to a 24 GB VRAM GPU; no clear communication from Bhashini, expect 10 days; Vaultstack is a registered company; cross-question call the next morning. | K1-053 to K1-056
- 2026-09-30 | Jev versus Laya for the classifier; Vinay describes the classifier layer. | K1-057 to K1-060
- 2026-09-30 | Plan v2: nothing built that beats competitors yet; Sarvam 87.39, Bodhan 84.94, surya 69.96; five-day, five-gate schedule; seven decisions requested from Vinay. | K8-001 to K8-036

## October 2026
- 2026-10-01 | Vinay: first build step is a really good layout and language detection model. Srujan: the test set is 5,344 Bengali words; Bodhan is used for full documents; focus is a Bengali handwriting recogniser; asks four questions on the layout model. | K1-061 to K1-068
- 2026-10-01 | The dataset is 2 lakh pages, one image per page: raw scans, PDFs and handwritten, on Vault Stack's server; the team can decide how much to use. | K1-069, K1-079, K1-080, K1-090
- 2026-10-01 | Vinay's pipeline: DocLayout-YOLO localisation, crop, AI4Bharat IndicLID; Srujan: IndicLID works on text, so layout, script detection, OCR, then IndicLID; AGPL concern on DocLayout-YOLO; trocr-indic question. | K1-071 to K1-078
- 2026-10-01 | Vinay shares a ChatGPT plan, a classifier-layer idea, font alignment, a Google Doc and a second link with the updated approach. | K1-081 to K1-085, K1-132
- 2026-10-01 | Srujan proposes a data-use plan (1,000 pages profiled, 300-page test set) and a no-training gate (92% and 85%, 6 GPU-hours); asks for jury criteria. | K1-086 to K1-089
- 2026-10-01 | Vinay: client POC work mostly done by tomorrow; GPU access in 1 to 2 days. | K1-091, K1-092
- 2026-10-02 | Vinay shares an X post that might help get more data. | K1-093
- 2026-10-06 | Vinay asks how things are going and to message him to brainstorm; asks about the deterministic classification and mapping approach. | K1-094 to K1-096, K1-101
- 2026-10-06 | Srujan's deep research: Sarvam Vision 2.1 launched 25 Sep with RLVR and 22 languages, so the plan matches rather than beats it; proposes agentic verifier OCR, test-time compute scaling and a degraded-document moat. | K1-097 to K1-100
- 2026-10-06 | Vinay: start with two languages (Hindi, English); run the little experiment first; Srujan can take the lead and will run three variants; use OpenCode to plan. | K1-102 to K1-109
- 2026-10-06 | No clarity on the Bhashini deadline; earlier the better; call in a couple of days; Srujan uses Claude Code, Hermes and OpenCode. | K1-110 to K1-113
- 2026-10-06 | Vinay shares the LlamaIndex agentic OCR blog and notes OpenCode Muse 1.3 is free and unlimited. | K1-114, K1-115
- 2026-10-08 to 10 | Vinay shares a LinkedIn post and X posts by LightOnIO and VikParuchuri. | K1-116 to K1-118
- 2026-10-12 | Vinay asks for OCR progress; Srujan: laptop too slow, needs SSH access; Vinay asks for SSH access details. | K1-119, K1-120, K1-122
- 2026-10-13 | Srujan sends the SSH details; Vinay confirms the keys are configured; Tailscale setup with a company-domain account; one-mail-account issue. | K1-123 to K1-129
- 2026-10-14 | Tailscale SSH steps for Vinay; login to Vinay's RTX 5090 box works; box has 4.8 GB free of 1.2 TB and 12 GB of GPU held by a gpt-oss server; Srujan asks for 80 GB, PyTorch install and night use. | K2-001 to K2-012
- 2026-10-14 | Best system reads 76.10% of the 5,344 Bengali words exactly, Bodhan alone 62.84%. | K2-013
- 2026-10-14 | Vinay: use nvtop; asks which users use the GPU; stops the gpt-oss-20b process. | K2-014 to K2-017
- 2026-10-15 | Vinay asks for a 10 to 15 minute call; invite for 5:15 pm; shares a Google Doc with the methodology. | K2-018, K2-020 to K2-022
- 2026-10-16 | Vinay shares a Google Drive file with changes to his architecture. | K2-023
- 2026-10-17 | Vinay asks for a quick connect; Srujan has no update and is working on two documents. | K2-024, K2-025
- 2026-10-18 | The Vault Stack server rejects Srujan's SSH key; the box is unusable with a full disk. | K2-026
- 2026-10-20 | Two Consensus literature reports are copied into the project (layout, post-correction, evaluation, restoration before OCR). | K8-155 to K8-198
- 2026-10-22 | Srujan is unwell; the plan to visit the office is replaced by an update the next day; Vinay proposes a Google Meet; Srujan has a headache; Vinay will connect the next night. | K2-027, K2-028, K2-030 to K2-035
- 2026-10-26 | Vinay is at the IIT campus in the evening by 6:30 pm; they meet outside the sports complex. | K2-036, K2-037, K2-039, K2-040
- 2026-10-26 | Vinay sends an image at 7:04 pm (content not in the export). | K10-001
- 2026-10-27 | Vinay: OCR results to be presented to the jury tomorrow; asks for a PPT; Srujan sends the results pack zip; Vinay asks for structured results and methodology and which PDFs to read. | K2-041 to K2-044, K2-046 to K2-052
- 2026-10-27 | Srujan: testers need Hugging Face access before 8 AM; final results to follow after the runs; Vinay will check the pack at 11 pm. | K2-048, K2-050, K2-053
- 2026-10-28 | Naming: Srujan kept Vajrastra; Vinay names the product vaultvision 1.0; two models vaultvision 1 and 2; m2 is VisionAlpha. | K2-054, K2-055, K2-058 to K2-062
- 2026-10-28 | Test kit sent by email, then put on Google Drive for Vinay's team; test steps in text. | K2-065 to K2-075, K2-077
- 2026-10-28 | Jury deck sent as PDF (18 pages) and PPTX (14 slides); story: small scale, aim to beat Sarvam. | K2-078 to K2-080
- 2026-10-28 | Evaluation at 2 pm: meet link, team sequence, Srujan starts with the intro; jury asks only how the data was obtained and annotated. | K2-083 to K2-088, K2-090
- 2026-10-28 | Training labels are synthetic (Wikipedia in Noto fonts, 13,000 lines per language); three label tiers; annotation plan (two passes, 98% agreement, about 491 annotator-hours). | K2-094 to K2-097
- 2026-10-28 | Vinay will write an email to the jury; Srujan asks for the data explanation with proof to be included. | K2-098 to K2-102
- 2026-10-28 | Vinay sends an image at 2:31 pm (content not in the export). | K10-002
- 2026-10-29 | YC problem statement discussed; no update from government organisations; Vault Stack has an experienced team and air-gapped enterprise pilots. | K2-103 to K2-108
- 2026-10-29 | Vinay: after the OCR work, air-gapped CPU model deployment for healthcare (first MD mention). | K2-109
- 2026-10-29 | Srujan sends an image at 6:45 am (content not in the export). | K10-003

## November 2026
- 2026-11-01 | Vinay asks to connect after 1:30 pm and for the one slide to add to the existing PPT. | K2-110, K2-111
- 2026-11-02 | Vinay asks again for the slide on priority, then just for a prompt; Srujan sends it that night. | K2-112 to K2-115
- 2026-11-03 | Srujan sends the AksharDrishti full deck (PDF and PPTX). | K3-001
- 2026-11-04 | Vinay sets a 10 pm deadline for the PPT: no new values, only experiments that can give them; Srujan sends the final PPTX and PDF and HD screenshots. | K3-002 to K3-006
- 2026-11-04 | Calls 21:07 and 22:08: add the missing model to slide 7; last slide to say what stops progress and the accuracy target; slide 11 heading must carry the message; sample outputs kept in the main deck and must look real. | K4-001 to K4-024
- 2026-11-04 | Deck facts: M1 is one reader (Bodhan IndicOCR 0.8B) plus LoRA adapters; 85.28 to 86.20 valid word accuracy against Sarvam's 87.39; 202,790 proprietary pages catalogued, none in training; the ask (compute, labelled documents, evaluation format, licence). | K6-034 to K6-059; K8-037 to K8-097
- 2026-11-05 | Vinay shares the Bodhan Indic Open Model License analysis and decides to ditch Bodhan for a fully open-source model. | K3-007, K3-008
- 2026-11-06 | Vinay asks for bank account details by email for payment processing. The ARI blog post is published. | K3-009; K6-061 to K6-067
- 2026-11-07 | Srujan shares an Analytics India Magazine link. | K3-010
- 2026-11-10 | Vinay asks Srujan to fill the payment processing form; Srujan reports working on the harness. | K3-011, K3-012
- 2026-11-11 | Vinay proposes connecting the next evening. | K3-013
- 2026-11-11 | Call 23:06: Vinay offers a licence, then decides on open-source models built on top of; the licensed option is discarded; only the model needs to change. | K4-025 to K4-034, K4-039, K7-039, K7-040, K7-048
- 2026-11-11 | Same call: Vinay asks Srujan to also take on agentic and other projects, to report by morning, and asks for people; Srujan: exams the last 10 days, will pull things together; no one available from college. | K4-035 to K4-047
- 2026-11-12 | Srujan sends the direction paper at 9:36 am (15 pages) and six action items starting with picking the base by 14 Nov (PaddleOCR-VL-1.6). | K3-014 to K3-016, K10-004
- 2026-11-12 | Direction paper: discard Bodhan weights and licence; keep everything built on top of a reader; commercial filter; three layers; frozen pipeline; retire Bodhan artifacts; three candidate bases, none chosen. | K7-001 to K7-073, K7-079 to K7-101
- 2026-11-13 | Call 16:15: five questions were from AI; Vinay expects Srujan to read agent output; monitoring AI code is the bottleneck; annoyed at forwarded basic questions. | K4-048 to K4-056
- 2026-11-13 | Same call: hackathon dataset licence is Vault Stack's; clients refuse Chinese models (Mistral, NVIDIA named); GPU box storage; Srujan waits for a payment. | K4-057 to K4-070
- 2026-11-13 | Same call: server purchase is on the priority list (CTO is Vinay's younger brother); Vinay asks for the labelling SOP, samples and a screen recording, and will bring people to scale it. | K4-071 to K4-088
- 2026-11-13 | Same call: read before sending and build a checking system; Srujan will set up the data; blocker is the data, not GPU access. | K4-092 to K4-100
- 2026-11-13 | Same call: where AI is heading (agentic work, security); Vault Stack selected by GIF City (as heard) for the Singapore FinTech Festival; what to pitch. | K4-101 to K4-116
- 2026-11-13 | Same call: the due-diligence app and search product exist; the MIT paper does RAG and RL together; Vinay asks to implement it and integrate it into due diligence; stop fine-tuning for two days. | K4-117 to K4-181
- 2026-11-13 | Same call: Vinay leaves Monday evening for an event from Wednesday; weekly 30-minute conversation; Srujan pauses OCR updates; free NVIDIA keys give 7 to 8 sessions. | K4-182 to K4-215
- 2026-11-13 | Vinay shares the dianetc.com ARI blog post; Srujan sends a PDF at 5:05 pm (content not in the slice). | K6-060; K10-005
- 2026-11-14 | Call 18:47: Srujan's interview went well (RLHF and RL post-training focus); ARI library setup done, paper not fully read; Vinay explains due diligence (retrieve, then check against rules) and offers the sample dataset. | K5-001 to K5-045
- 2026-11-14 | Same call: Vinay wants a comparison of three approaches and will build on it if it works; next connection the following morning. | K5-046 to K5-051
- 2026-11-14 | Srujan sends two images and a Word document between 9:31 pm and 11:17 pm (content not in the slice). | K10-006 to K10-008
- 2026-11-17 | Calls 07:26 and 07:43: the paper's method works without RL (13 to 14% better than normal RAG, as stated); Vinay asks for a simple explanation in Srujan's own words and a mental model. | K5-052 to K5-065, K5-103 to K5-107
- 2026-11-17 | Same calls: ranking is time consuming (about 15 model calls per question); shared due-diligence folder with checklist sheet and Reliance set (about 300 documents); checklist is fixed; deterministic mapping. | K5-066 to K5-094, K5-108 to K5-113
- 2026-11-17 | Same calls: Vinay will share findings with the professor and try an MIT collaboration; sky is the limit; Srujan will check small models and report Qwen rather than Kimi. | K5-095 to K5-102, K5-114 to K5-116
- 2026-11-18 | Srujan sends three RAG-RL documents at 3:05 pm: short note for Vinay, findings note for the professor, detailed report for Vinay. | K10-009 to K10-011
- 2026-11-28 | Call 23:05: Srujan was busy for three days; selected for a college programme presentation; passed a job interview after an earlier rejection; another opening in two weeks. | K5-117 to K5-128
- 2026-11-28 | Same call: Srujan's frontier-model dataset work used the Vault Vision work as a base; Vinay says using Vault Stack access for other work is non-compliance. | K5-129 to K5-131
- 2026-11-28 | Same call: Vinay's concerns about trust, focus and direction; says remote does not mean lenient; asks Srujan to think it through until the next day; says the South (Vault Vision) work has not stopped. The disagreement was resolved in a separate WhatsApp call between 28 and 29 Nov. | K5-133 to K5-159
- 2026-11-29 | Call 15:34: an intern's methods reached about 97 to 98% on the checklist questions; Vinay will send her written work; Vinay will share medical data samples; PII must be removed first. | K6-001 to K6-011
- 2026-11-29 | Same call: three focus areas (RAG-RL intern work, medical-data de-identification, Vault Vision OCR); Sarvam released new work; Bodhan is stopped for licence reasons; candidates are Paddle, GLM, Qwen. | K6-012 to K6-018
- 2026-11-29 | Same call: medical fine-tuning has not started; work is framed as datasets for frontier companies; three separate chats; Vinay takes the commercial part; one to two month target, then formalise. | K6-020 to K6-024, K6-033
- 2026-11-29 | Same call: the RAG-RL product was demonstrated in Singapore and big banks showed interest; make the engine robust on financial accuracy; Vinay will share product details; remote work only; quality over hours. | K6-025 to K6-032, K6-068

## December 2026
- 2026-12-02 | Srujan builds a control plane for running parallel agents across the three projects. | K10-016
- 2026-12-03 | 1:35 pm: Vinay greets Srujan and asks "Any experiment results?" naming no project; Srujan: all three projects are running, with parallel agents and the control plane; Vinay: "Good". | K10-012 to K10-018
- 2026-12-03 | Srujan asks Vinay to say which results he needs and to set the priority, and commits to finish the prioritised experiments earlier; no reply from Vinay by 1:40 pm. | K10-019 to K10-022
