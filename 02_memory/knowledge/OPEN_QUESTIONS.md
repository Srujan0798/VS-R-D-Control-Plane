# OPEN QUESTIONS (merge K9, written 4 Dec 2026)

Every question-type object that survived the merge, plus the requests that are still waiting on an answer. Format: id | date | project | question | state. "Open" means no later object answers it.

## VV (Vault Vision): questions from Srujan to Vinay
- K1-017 | 2026-09-09 | VV | Are the proprietary scans born-digital PDFs or photographed images? | open; asked with K1-018 (20 to 30 sample pages before the call).
- K1-050 | 2026-09-30 | VV | What is the next Bhashini deadline and what do they want submitted: hosted API, Docker, or model files? | open; no clarity from the Bhashini team (K1-054, K1-110, K8-034).
- K1-051 | 2026-09-30 | VV | Is the Vaultstack registration and NOC paperwork done for the final submission? | open; K1-055 confirms only that it is a registered company.
- K1-065 | 2026-10-01 | VV | Is "layout plus language detection first" for the test submission or for the product demo, and does the final evaluation use full pages or forms? | open.
- K1-066 | 2026-10-01 | VV | What would count as a really good layout model: which dataset and metric; does Vinay have a specific model in mind? | open.
- K1-067 | 2026-10-01 | VV | Is language detection needed per page, per block or per word, and must same-script languages be separated? | open; the literature calls this the weakest evidence area (K8-176, K8-159).
- K1-074 | 2026-10-01 | VV | What are the 2 lakh images: pages, lines or words; printed or handwritten; which languages; what labels; can they be trained on; are the 5,344 test images separate? | partly answered: 2 lakh pages, one image per page (K1-079); raw scans, PDFs and handwritten (K1-090); 24 languages catalogued (K8-044). Labels and separation not answered.
- K1-075 | 2026-10-01 | VV | Will the final evaluation use full documents rather than the 5,344 word images? | open.
- K1-078 | 2026-10-01 | VV | trocr-indic: is its training data or accuracy known? | open.
- K1-086 | 2026-10-01 | VV | Do the 2 lakh pages have labels (text, layout boxes, language) or are they raw scans; which document types; must they stay only on Vinay's server? | partly answered: raw scans (K1-090); labels and the server rule not answered.
- K1-127 | 2026-10-13 | VV | What is the company-domain Tailscale account and can SSH be obtained through it? | answered in practice: login worked on 14 Oct (K2-007), then broke on 18 Oct (K2-026).
- K1-088 | 2026-10-01 | VV | Will Vinay approve the no-training gate (92% and 85%, 6 GPU-hours)? | open; no approval object exists.
- K8-026 | 2026-09-30 | VV | Backbone: Qwen2.5-VL-3B (the locked choice) or GLM-OCR 0.9B? | overtaken: the candidates discussed on 12 Nov are a TrOCR-style model, Qwen 3.5 VL and PaddleOCR-VL 1.6; none is chosen (K7-029, K7-101, K7-006).
- K8-027 | 2026-09-30 | VV | Ship surya under its 5 million dollar funding or revenue cap, or plan fallback engines per language? | open; on 12 Nov Surya is only a reader to compare against (K7-036).
- K8-028 | 2026-09-30 | VV | The Ol Chiki and Meetei Mayek models state no licence: accept benchmark-only use or wait for the authors? | open.
- K8-029 | 2026-09-30 | VV | The official submission date and metric are not public; who confirms with the organisers? | open (K8-034).
- K8-030 | 2026-09-30 | VV | Bring handwriting into scope only if the test-set profile shows a real share of handwritten pages? | open.

## VV: questions from Vinay
- K4-058 | 2026-11-13 | VV | Which languages and types do the datasets cover: typed text or only images? | open (answered only in general terms, K4-059).
- K4-076 | 2026-11-13 | VV | Would servers be bought locally or over the network? | open.
- K4-116 | 2026-11-13 | PF | If we go to Singapore, what can we pitch there? | open; the RAG-RL product was later demonstrated there (K6-025).
- K2-087, K2-054, K4-009, K4-089 | 2026-10-28 to 11-13 | VV | Slide and naming questions. | answered in the calls and chat.

## VV: open research questions from the literature
- K8-176 | 2026-10-20 | VV | Can OCR pipelines reliably distinguish Hindi, Marathi, Sanskrit, Nepali, Bengali and Assamese directly from noisy page images? | open.
- K8-177 | 2026-10-20 | VV | When does multi-engine fusion outperform the best single OCR model after calibration and post-correction? | open.
- K8-198 | 2026-10-20 | VV | Can comparable low-CER results be achieved on truly low-resource scripts and real degraded pages? | open.

## RR (RAG-RL): questions
- K5-060 | 2026-11-17 | RR | Vinay: why is the method without training so much better than normal RAG, and why does accuracy fall steeply after training? | open.
- K4-160 | 2026-11-13 | RR | Srujan: does the paper update the model weights while extracting, or train on a new kind of data? | open.
- K4-166 | 2026-11-13 | RR | Srujan: which model should the new RAG with RL method run on, since a base model is needed? | open; small models on Srujan's machine are the working answer (K4-168, K5-102).
- K5-070, K5-071 | 2026-11-17 | RR | Vinay: how long would ranking 10,000 documents take; what is the processing time per page? | partly answered: about 15 model calls per question (K5-069); the index idea is open (K5-068).
- K4-193 | 2026-11-13 | RR | Vinay: is the fall-off of the Chinese models hype only or the actual results? | open.
- K4-142 | 2026-11-13 | PF | Vinay: what are companies in the GCC space doing (low confidence transcript)? | open.
- K4-151 | 2026-11-13 | RR | Vinay: what is the technical moat of a company today, since distribution alone is not a moat? | answered in the call (K4-152, K4-155).
- K5-053, K5-074, K5-098, K4-198 | 2026-11-13 to 17 | RR | Vinay's check questions (approach without RL; the "key" in the docs; what the engine means; omni router). | answered in the calls (K5-054, K5-055, K5-075, K5-112, K5-090, K5-099, K4-199).

## PF (portfolio): questions
- K10-022 | 2026-12-03 | PF | Which experiment results does Vinay want first, and in what priority across VV, RR and MD? | open; no reply from Vinay by 1:40 pm on 3 Dec (K10-013, K10-019, K10-020).
- K2-010 | 2026-10-14 | PF | Can the full 24 GB of GPU be used at night, or stay within 12 GB? | open; Vinay stopped the holding process (K2-017) but no rule was stated.
- K2-012 | 2026-10-14 | PF | May Srujan install PyTorch with CUDA 12.8 in their own folder on the GPU box? | open.
- K2-009 | 2026-10-14 | PF | A work folder with about 80 GB free is needed before anything is installed. | open.
- K2-011 | 2026-10-14 | VV | Where are the 2 lakh pages, and can 1,000 be profiled on the server without copying them off? | open.
- K5-141, K5-156, K5-119 | 2026-11-28 | PF | Vinay's questions on trust, on where his own work is, and on distribution. | history: the disagreement was resolved between 28 and 29 Nov.
- K2-105, K2-015, K2-039, K2-103, K4-048 | 2026-09-29 to 11-13 | PF | Updates from government bodies; GPU users; where to meet; YC; five questions. | answered at the time.

## Requests still waiting on an answer
Vinay is waiting on Srujan (full list in REQUESTS_AND_CONCERNS.md): the labelling SOP package (K4-080, K4-084 to K4-086); the server plan write-up for the CTO (K4-072, K4-073, K4-079); deck items (K4-002, K4-013, K4-022, K4-023); the RAG-RL explanation in his own words and the big picture (K5-056, K5-057, K5-063, K5-036); the last three questions and "send everything" (K5-073, K5-087, K5-081); the search library and MiroFish link (K4-211, K4-122); the payment form (K3-011); experiment results with a priority (K10-013, K10-020).

Srujan is waiting on Vinay: the base decision (K7-006); the location and labels of the 2 lakh pages (K1-074, K1-086, K2-011); the GPU box folder and install permission (K2-009, K2-012); the seven decisions of 30 Sep and the deck's four-part ask (K8-023 to K8-030, K8-092 to K8-095); the intern's written work and the product details (K6-006, K6-029); the medical samples (K6-007); the offer letter (K1-031); the dataset promised since 9 Sep (K1-013, K1-019); whether he is staying, promised for 30 Nov (K6-032); the weekly call (K4-206).

## Gaps the merge found (not in the sources)
- The resolution call of 28 to 29 Nov has no extraction object; its outcome is known only from portfolio memory and from the 29 Nov call.
- Chat lines 22 Nov to 2 Dec were context only in K10 and are not extracted (K10 digest note); nothing after 1:40 pm on 3 Dec.
- No 15 Nov call is recorded after K5-049; the 12 Nov evening call proposed in K3-013 has no recording.
- No recorded outcome for: the three-variant character-mapping experiment (K1-108); the server purchase (K4-071); the payment (K3-011, K4-070); the offer letter (K1-031); the three chats (K6-022); the labelling SOP (K4-084); Vinay's answer due on 30 Nov (K6-032); Vinay's priority on 3 Dec (K10-022).
- Dropped at merge, so not usable as evidence: K1-012, K1-015, K1-121; K2-019, K2-029, K2-038, K2-045, K2-056, K2-057, K2-076, K2-081, K2-089; K6-019, K6-030; K7-074 to K7-078. Among them: the product naming "RAG RL" (K6-019), the variant names (K2-076), and the three-layer descriptions (K7-074 to K7-078).
- Five images and two documents sent in the chat have no visible content: K10-001, K10-002, K10-003, K10-005, K10-006, K10-007, K10-008.
