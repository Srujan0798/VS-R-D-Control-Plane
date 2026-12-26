L1-A reply to Vinay (18 Dec 2026 WhatsApp, Theme A):

Re: "are you using them as well ?" — ContextGem and LexNLP.

The deployed TA-V1.3 engine uses deterministic PyMuPDF + RapidOCR 1.1.0 with 0 external model calls. ContextGem and LexNLP were never installed, authorized, or called as part of TA-V1.3.

What was done locally (schema-based probes, documents-only, no external LLM):
- Schema-based term extraction using the field list from contract-extractor (typed values: dates, amounts, booleans, JSON objects) — source traced to specific paragraphs/pages.
- No ContextGem API keys were configured. No LexNLP package was imported. No external LLM calls were made.
- The OpenContracts GitHub repository (https://github.com/Open-Source-Legal/OpenContracts) was shared 17 Dec 23:09 as an idea source only; a documents-only review (W8) was delivered in V1.3 with code adoption deferred.

The acceptance matrix records (21 Dec 2026): contextgem = INSTALLED_NOT_AUTHORIZED_EXTERNAL_LLM; lexnlp = isolated local probe only. This is the source of truth.

You are free to share this clarification. No authority is required to state engine composition facts.

— Srujan (owner)
