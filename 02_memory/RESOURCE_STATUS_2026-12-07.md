# Link and resource status — verified 7 December 2026

This is the current action/status companion to `LINKS_REGISTER.csv` and `LINKS_RESOLVED.csv`. A URL being mentioned is not evidence that its content was downloaded or reviewed.

## Coverage

- 42 register rows / 39 canonical resources after repost/tracking deduplication.
- All 35 distinct non-sensitive HTTP URLs found in the reviewed WhatsApp/community text sources are represented in the registers. No new URL omission was found.
- Latest direct WhatsApp export adds no URLs or attachments after 4 December.
- Outbound Srujan reports/links are classified separately and are not re-ingested as new Vinay inputs.
- Credential-bearing Tailscale login URLs, passwords, seeds and private key material are excluded from derivative registers and reports.

## Accessible and already local

| Resource | Current evidence | Status/action |
|---|---|---|
| Vinay's Medical sample Drive folder `1a3S9MNqB2R3uW9jRn0v29r7UM2ZiIR__` | Authenticated browser shows `Doctor Patient Bengali` and `Patient Followup Bengali` shared folders owned by team. Four corresponding local recordings were already present and processed locally. | **ACCESSIBLE / DOWNLOADED.** No new download required; no patient content opened in the browser or copied to CP. |
| Reliance diligence Drive folder `1UxVUb5f_llRL4vfwcMaYg5IakfPXz9z8` | Authenticated browser shows `02_Board_Meetings`, `03_Financial_Results`, `04_Company_Updates`, all owned by team and modified 17 Nov. Local archive has 242 PDFs plus checklist. | **ACCESSIBLE / DOWNLOADED.** Do not ingest a duplicate ZIP. No shareholding-pattern folder is visible in this share. |
| Diligence checklist sheet `1Tt9YS-GbJmExsBeOPQ-E7BExDRqn6K3f` | Authenticated browser opens `Diligence-SOP.xlsx` in view-only mode. Current filled workbooks exist locally. | **ACCESSIBLE / EXISTING.** Keep the filled local XLSX as the current deliverable. |
| High-level approach doc `1zaF5ai95SZP1ny5lyJH3coXRAMgUrp1O63GKASUE-70` | Browser currently returns Access Denied for the signed-in IITGN account, but Srujan's 12 Oct capture exists at `South/docs/knowledge/04_CONCERNS_MEETINGS/VINAY_HIGH_LEVEL_PLAN_2026-10-01.md` and the detailed research record exists. | **RESTRICTED / LOCAL CAPTURE EXISTS.** Do not bypass permissions or reconstruct it. |
| NVIDIA Developer / Nemotron / Open Indic links (4) | Existing VV-L28 research card supplies all four targets and analysis; source slide is downloaded. | **EXISTING.** Resolution rows added to `LINKS_RESOLVED.csv`; no re-fetch or gated terms accepted. |
| Srujan's vajrAstra repository | Canonical local workspace is `/Users/srujansai/Desktop/South`. | **EXISTING / OUTBOUND.** Do not download as a new Vinay resource. |

## Restricted or unavailable without bypassing access

| Resource | Current status | Action |
|---|---|---|
| Overall strategy slides `1wNioGhzL20LGu93qbWUOH0lLGcAuT02D` | **ACCESS DENIED** in the authenticated IITGN account. | Use existing project records if required; do not request/claim a new download. |
| Methodology doc `1K-_pUhPKEOj-mSZl4I1Ogb7c3t2kawF90ZO4xcUSWv4` | **ACCESS DENIED.** | Preserve as unavailable; no substitute source may be invented. |
| Architecture file `128PIniTKWsMA9ti1JpRCHA7d-oi6m0qa` | **ACCESS DENIED.** | Preserve as unavailable; do not guess its contents. |
| Compute/plan doc `1y1oh0ITdPik_u9Ivf1V97TSsYD8vxoUrXYqRlYLX3kw` | **ACCESS DENIED.** | Preserve as unavailable; existing GPU history remains separate. |
| Intern's Lab 3 repository, exact configuration, 56-question answer key and run evidence | **UNAVAILABLE — no URL supplied.** Vinay said he would share what she tested and "Need to check her repo" in the RAG community export. | Request one share link plus repository, model/config, 56-question key and run log. Do not substitute the official STAIR repository or accept the reported 96%/54-of-56 as our result. |
| Vinay's Hugging Face/ChatGPT crore sample files | **UNAVAILABLE — no files or URL supplied.** Existing project note explicitly says they have not arrived. | Request the actual samples before running that named experiment; do not replace them with synthetic examples attributed to Vinay. |
| LinkedIn `https://lnkd.in/p/gmdY67QQ` | Registered, but no local target/topic evidence. | Resolve the public redirect later if useful; if login is required, mark unavailable and do not infer its topic. |
| Google payment-processing form `https://forms.gle/aUCLbscrsFHjTWkT8` | No local capture and not technical research. | Srujan confirms administrative status manually; no submission or financial-data capture. |
| Outbound Analytics India short link `https://share.google/yKPfYdqmRNu363vIH` | Outbound historical link; target unrecorded. | Optional bibliography only; no inbound project task or publisher-based guessing. |

## Resource cautions

- `02_memory/knowledge/inputs/whatsapp_chat_redacted.txt` is not fully redacted. Do not treat its filename as proof that credential-like material is safe for prompts or archives.
- The 7 December community text about SSH/GPU/training is outbound status, not Vinay confirmation. Current connectivity evidence is that the correct Vault Stack Tailscale account is active, but the Linux GPU host is absent and SSH times out.
- The 7 December RAG community Phase-2 text is outbound and later superseded by measured results: verifier-RL did not beat BM25, title expansion moved zero points, and no 60+ coverage result is achieved.
- No new link may be created from memory or a phonetic model name. Sarvam naming uses the actual project source records; no Servam/Sarvam guessing.
