# Call, access and delivery workflow — 8 December 2026

Owner instruction understood as: preserve and fully ingest each new recording and the existing chat/access instructions; convert explicit asks into prepared, verified next-step artefacts; keep the method and rules in durable memory; give Srujan short send-ready outputs; never contact Vinay from an agent.

## 1. Recording ingestion

1. Locate the actual newest recording; never infer content from its filename.
2. Record source path, recording time, size, duration and SHA-256. Preserve original bytes and make a no-overwrite immutable copy under `02_memory/sources/recordings/`.
3. Check the source hash against processed manifests before ingestion. Re-analysis must be labelled, not treated as a new call.
4. Transcribe locally with the cached `mlx-community/whisper-large-v3-turbo` model and offline environment flags. Do not download a model or send audio to a hosted service.
5. Preserve the complete JSON, including every segment ID/start/end/text, source hash, model and duration. Read the entire transcript, including the tail.
6. Whisper here does not provide reliable speaker diarization. Mark speaker attribution as role-inferred and exact quotation as provisional until human audio verification. Do not turn unclear ASR numbers into metrics.
7. Separate facts, decisions, requests, assignments, status, hypotheses, inferences, ambiguities and open questions. Every item gets a segment/time pointer and confidence.
8. Compare with existing events and current evidence. Preserve conflicts; never let a spoken status claim silently close a measured release gate.
9. Append a normalized event and processed manifest. Update current projections only with provenance and a change-log row.

## 2. Chat and access instructions

- Read the preserved WhatsApp source for access details before declaring access broken. On 8 December the earlier failed SSH attempt used the wrong default identity; the preserved chat specified the RSA 4096 identity for user `srujan` on the Tailscale GPU host.
- The approved existing identity file is referenced internally as `~/.ssh/vinay_ocr_rsa`. Never print, copy or store private keys, passwords, authenticator seeds, session tokens or credential-bearing URLs in memory, reports or worker prompts.
- Use BatchMode and bounded read-only SSH checks. Authentication success is not GPU readiness.
- Fresh 8 December evidence: SSH works with the archived RSA key. The loaded NVIDIA kernel module is 595.99.02 while the installed module/user-space library is 595.112.07/595.112, producing `Failed to initialize NVML: Driver/library version mismatch`. Root storage is 98% full with about 23 GB free. Python has torch, but transformers/datasets/accelerate/trl/peft/flash_attn were not importable in the checked interpreter.
- Therefore no GPU/training/checkpoint claim is permitted. A server admin must resolve the driver mismatch (likely driver reload/reboot after update, at admin discretion) and provide sufficient storage. After that, rerun `nvidia-smi` and read-only dependency/storage checks before any pilot authorization. No process kill, reboot, install, cleanup or training by L1.

## 3. Converting a call into work

1. Cross-cutting governance stays at L1. Route only genuine project work to the appropriate project lead: RAG-RL, Medical or Vault Vision; otherwise `NO_CHANGE`. Unknown destinations remain `UNROUTED`.
2. Write separate, precise packet files before messaging a lead. Include evidence pointers, exact task, acceptance criteria, priority, dependencies, exclusions and confidence. Do not invent deadlines.
3. Preserve project-inbox packets as frozen execution artefacts. Use CP outbox plus append-only delivery history for later corrections/status; a scope correction gets a new addendum packet.
4. Record acknowledgement and delivery honestly. A queued/running worker is not a completed return. Independently verify final artefacts, hashes and copies before calling them ready.
5. Preserve raw sources, experiments and prior returns. Any mistaken staging is quarantined reversibly with before/after hashes, never deleted or left looking upload-ready.

## 4. Drive/delivery rule — do not boomerang source material

- When Vinay asks what we produced or how we used his data, do not send his own source files back. In particular, `02_Board_Meetings`, `03_Financial_Results` and `04_Company_Updates` are Vinay-supplied and are always excluded from that response.
- The owner-review package may contain only verified generated evaluation/work products, outputs, results and a clear explanation of data use. Uncertain provenance means HOLD.
- Final gate: compare all staged hashes with the complete source inventory; require zero source matches, zero source-folder mirrors/copies, zero source symlinks, and verify final ZIP listing/CRC. README must explain inputs at a category level without including them, our method, generated artefacts and limitations.
- The existing general email ZIP is not a substitute for a specifically requested dataset/work-product folder.
- Srujan alone reviews, uploads, creates the Drive share link and sends it. Agents never create the external share or message Vinay.

## 5. Medical privacy and quality

- Patient audio/text and real derived patient outputs stay local. CP and worker prompts carry only paths, hashes and approved aggregate counts.
- Method discussion and non-patient code inspection do not authorize ASR, listening, remediation, real-audio profiling or a full-dataset run. Those require the existing privacy harness and the specific owner authorization.
- Vinay's 8 December proposal is a method hypothesis to map and test, not proof of quality: timestamped transcript -> personal-data span detection -> word/time mapping -> interval blanking; measure quality and per-stage runtime, peak memory and disk before sequential/parallel scaling.
- Medical remains NOT COMPLETE/NOT RELEASED: independent detector gate 6/206 failed; human review, corrected replacements and full-dataset consent remain open. Never equate the unclear spoken overlap count with 6/206, sample-specific zero residual or human-review flags. No anonymization claim.

## 6. Send-ready owner communication

- Use Srujan's voice, short numbered/WhatsApp-friendly text, exact method and next action. Separate what is ready, what is blocked and what Srujan must do.
- Never expose credentials, patient content, backend telemetry or unsupported claims. Do not say complete, released, trained or GPU-ready without fresh reproducible evidence.
- For a Drive request, final handoff to Srujan must name the exact safe folder/ZIP path, its hash and verification result, then give a message with a clear `<PASTE_DRIVE_LINK>` placeholder. Never invent a link.

## 7. Added after the 8 December raw-PDF failure

1. **Start from the latest recipient ask, not the nearest artefact.** Before packaging, write one line: who will read this, what did they explicitly request, what evidence proves it, and which current instruction supersedes older scope. A technical inventory is not an answer until that line is satisfied.
2. **Original evidence is a hard gate.** When the recipient asks for raw data/originals, provide the actual originals held, with path/hash verification. Derived JSON/text is supporting evidence, never a substitute. If originals are missing, say so and stop rather than converting derived text into a PDF and calling it original.
3. **Do not misstate provenance.** Separate Vinay-supplied files, project-held files collected earlier, and direct downloads by the current lead line. If downloader/date is not proven, say it is unknown. Never call project-held data AI-generated or claim a download that did not happen.
4. **Explain the reason for a format.** JSON/XML can be authentic filed or structured data, but they are usually technical appendices for a CEO. Word/Excel is for narrative/checklists; PDF is for original filings/fixed documents. Do not switch formats merely because the owner is frustrated; explain the choice and preserve the underlying evidence.
5. **Write from Srujan to Vinay.** External documents use Srujan's first-person voice and respond to Vinay directly. Never write third-person AI-report headings such as “What Vinay supplied” or “What Vinay asked” when Vinay is the reader. Use neutral labels like “Source filings”, “My evaluation work”, and “Current results”.
6. **One ask, one current candidate.** Do not create another folder, ZIP or variant without a new explicit owner instruction. Scope control beats speed. A provenance question is a question, not authorization for a new package.
7. **Cold-open the delivery.** Check the recipient can find the start file, open every format, understand company names/counts, and verify a sample against an original. Record duplicate source content honestly; never claim duplicate-free merely because paths differ.
8. **Commercialization is the next workflow, not another pack.** Once evidence is shared, move to a live client workflow and a bounded pilot with target user, input, output, evidence acceptance and reviewer. Do not keep repackaging as a substitute for product/commercial progress.
