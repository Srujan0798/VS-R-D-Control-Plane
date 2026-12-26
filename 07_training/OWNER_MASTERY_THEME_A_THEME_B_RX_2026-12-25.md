# Owner mastery — Theme A, Theme B, prescriptions

**25 Dec 2026.** Written for you to be able to explain all three without notes.
Read it once now, then read the four "say it out loud" blocks again before any call.

Rule for this document: every technical claim below was read from a config file or an artefact today. Where I could not verify something, it says so.

---

# PART 1 — THEME A: Contract OCR

## What it is, in one sentence

You upload a contract PDF; it returns a table of 14 fields, and for every field it shows you the page, the exact sentence it came from, and a box you can click to jump there.

## How a field gets its value and its proof

This is the question that matters. Learn this cold.

**Step 1 — get the text.** Two routes, chosen automatically:
- If the PDF has a real text layer → **PyMuPDF** reads it directly. Exact characters, no guessing.
- If it is a scan → **RapidOCR** reads the pixels. This route is less certain, and the app knows it.

**Step 2 — locate the attribute.** The engine finds the clause that governs the field — the sentence that says what the notice period is, or what the governing law is. It records the page number, the character offsets, and the bounding box.

**Step 3 — extract the value.** From inside that located region, it pulls the value token — "30 days", "Maharashtra", "₹5,00,000".

**Step 4 — attach the proof.** The value is stored *with* its quote and its box. They are not a separate report. They are the same record. That is why the table can show a reference column at all.

**Step 5 — decide the state.** Each field gets a state, and the app is deliberately conservative:
- `FOUND` — value present, located, confident.
- `NEEDS_REVIEW` — candidate found, but not confident enough. The value stays **null** and the candidate text is kept so a human can confirm it in seconds.
- Not found — no value, no guess.

### Say it out loud

> "The app never invents a value. It reads the text layer if there is one, OCR if there is not, finds the clause that governs the field, pulls the value out of that clause, and stores the value together with the quote and the box it came from. If it is not confident, it shows you the candidate and leaves the value empty rather than guessing. That is why every row in the table has a reference — the proof is part of the record, not a separate report."

## Why there is no LLM in it

On 11 December Vinay said it should not be a completely LLM-driven thing. So the extraction path has no model in it. PyMuPDF for text, RapidOCR for scans, deterministic rules for field logic.

The consequence you should be proud of, and say: **there is no model in the path that can hallucinate a clause.** The failure mode is "did not find it", not "found something that is not there".

The cost, and you should know it: it cannot read a clause phrased in a way the rules do not anticipate. It will return not-found where a language model would have guessed. That is a trade we chose on purpose.

## The one defect class

On twelve real contracts there were twelve wrong fields. **Seven of the twelve are the same bug:**

> The engine emits a status like `GRANTED` or `APPLICABLE` when the cited quote does not actually contain the value.

The pointer is honest about where it looked. It is not honest about what it found there.

**The fix:** refuse to emit a status unless the value token is physically inside the cited region. No token in the region, no status.

This is the single highest-leverage change available, and it removes more than half the errors.

### Say it out loud

> "The dominant defect is not a wrong value — it is a confident status attached to a quote that does not contain the value. The fix is a refusal rule: if the value token is not inside the cited region, the engine does not get to emit a status. That one rule removes seven of twelve errors."

## Why there is no accuracy number

This is the answer that makes you look serious. Do not dodge it.

There is **no human-verified gold set**. The engine's answers have never been checked against what a human says the right answer is. So any percentage would be invented.

What *is* measured is **provenance**: does the cited quote contain the value? 195 locator checks across 12 contracts, 1 miss. That proves the pointer is honest. It does not prove the value is legally correct.

The shipped answer is `evidence/review_worksheet.csv` — 168 rows, one per contract per field, engine answer + quote + box pre-filled, `correct_value` and `reviewer_verdict` columns empty. One reviewer, one afternoon, and there is a real number.

### Say it out loud

> "I will not give you an accuracy percentage, because there is no human gold set, and a number without one is invented. What I can tell you is that the provenance is measured — on twelve real contracts the cited quote contained the value 194 times out of 195. That proves the pointer is honest. Whether the value is legally right is exactly what the 168-row worksheet is for, and it needs one human afternoon."

## The other known limits — know these, do not volunteer them

- **One extraction at a time.** Two slow PDFs, the second queues. A fourth upload gets a clean `503`, not a hang.
- **Scanned contracts are bounded by OCR quality.** Low OCR score → `NEEDS_REVIEW`, value null. Deliberate.
- **The demo tunnel is free-tier ngrok.** TLS terminates at ngrok's edge. The hosted store holds **only synthetic fixtures** — real run IDs return 404 there. Never upload a confidential contract through that tunnel.
- **The demo runs on your laptop.** Lid closed, link dies. Not a product.

---

# PART 2 — THEME B: Video Finder

## What it is, in one sentence

You type a question about a video; it returns the ten moments that best answer it, ranked.

## How a query becomes a ranked result

Read from the frozen method config. Learn this cold.

**Step 1 — the query is routed** into one of three modes, based on what kind of question it is:

| Route | Caption weight | Visual weight | Transcript weight |
|---|---|---|---|
| `visual` | 0.45 | 0.45 | 0.10 |
| `text` | 0.20 | 0.20 | 0.60 |
| `hybrid` | 0.35 | 0.35 | 0.30 |

A "show me the part where the red car appears" question goes visual. A "what did he say about pricing" question goes text, because the answer is in the words. Mixed questions go hybrid.

**Step 2 — three retrieval signals are fused** with fixed weights: text 1.0, visual 1.5, transcript 0.5. Visual is weighted highest because it is the hardest signal to fake and the one a text-only system cannot produce.

**Step 3 — the top 20 candidates go to a reranker.** The reranker is **all-MiniLM-L6-v2**, a small sentence-transformer. It reranks 20 down to the requested depth.

**Step 4 — you get the top 10.**

**Integrity:** the index is opened `immutable=1` and pinned to an accepted SHA-256. Nothing can quietly mutate the index underneath a measurement.

### Say it out loud

> "A query gets routed by type — visual, text, or hybrid — and each route weights caption, visual and transcript differently, because 'what did he say' and 'show me the red car' are different questions. Three signals are fused, visual weighted highest. Twenty candidates go to a small reranker, you get ten. The index is pinned by hash and opened read-only, so a measurement cannot be invalidated by the index changing underneath it."

## The limitation you must be able to name

**`use_cross_encoder: false`.** The reranker is a bi-encoder.

A bi-encoder embeds the query and each candidate *separately* and compares vectors. A cross-encoder reads the query and the candidate *together* and scores the pair. Cross-encoders are markedly better at fine distinctions and markedly more expensive.

This is the honest reason borderline queries are weak. It is a deliberate choice — it is fast and it runs on your hardware — and it is the obvious next upgrade if the product needs better precision.

### Say it out loud

> "The reranker is a bi-encoder, not a cross-encoder. It embeds the query and the candidate separately and compares them. A cross-encoder reads them together and is better at fine distinctions but much more expensive. That choice is why borderline queries are the weak spot, and it is the obvious upgrade if precision matters more than speed."

## What is not measured

Two things are open and **not measured**:
- **A5 — borderline verifier.** Behaviour on queries that sit near the decision boundary.
- **A8 — dialogue-first retrieval.** Queries phrased as conversation rather than search.

Both need a live eval run against production with the access key, and that is owner-gated. They are not "failing" — they are **not measured**, and you must say that word, not "failing".

Also not measured today: query latency. Today's measurements are page-load and health-endpoint timings only. If he asks for search latency, say "last measured 23 December" or measure it live in front of him.

---

# PART 3 — THE FIVE PRESCRIPTIONS

## Where it actually stands

Verified on disk today, 25 Dec.

**Real and verified:**
- Five corrected full-page images exist, made today 14:22 IST.
- Five de-identified text files exist, made today 14:39 IST.
- All ten SHA-256 hashes match the reported manifest — I recomputed them myself.
- Page dimensions preserved, no crop.
- Zero pixels changed outside any redaction box.
- All changes confined to the top 20% and bottom 20% bands.
- No black fill used.
- The five originals are untouched, still matching their 15 December hashes.

**Not verified, and this is the whole problem:**
- Every redaction box is `approved: false`, status `PROPOSED_NOT_APPROVED`.
- `visual_review_required: true` and `clinical_preservation_review_required: true` on every file.
- The `handwritten_date` and `handwritten_age` boxes were **hand-placed by typed coordinates** — `detected_line_width: 0`. They are guesses, not detections.
- Nobody — not you, not me, not any model — has looked at a corrected image and answered "can you still read a name?"

## The trap you must not fall into

The QA file says `"status": "PASS"` on all five. **That is a pixel check.** It means the mask did what it was told to do. It says nothing about whether the mask was told to do the right thing.

Similarly `identity_key_hits: 0` is a keyword scan of the **OCR output text**. If OCR misreads a handwritten name, the scan passes and the name is still on the page.

### Say it out loud

> "The five pages are redacted, nothing is cropped, the prescription body is untouched, and the originals are byte-identical. But every identity box is still unapproved, and the two boxes covering handwriting were placed by typed coordinates, not detected. The 'PASS' in the QA file is a pixel check — it proves the mask did what it was told, not that it was told the right thing. Nobody has looked at the output and confirmed a name is unreadable. So it is not releasable."

## Why the 17 December package was wrong

The review document described a package containing `DOCS/` — Vinay's WhatsApp request, the 16 December call transcript, the clinical schema, the acceptance tests, the review protocol — and `MANIFESTS/` with `manifest.json` and `redaction_regions.json`.

**None of those files were ever created.** The actual 17 December zip holds 18 files: five originals, five preview JPGs, six extraction text files, one structured JSON, one protocol, one hash list. The document described a package that was never built. That is why you could not open those files — they do not exist.

A current package now exists at:
`/Users/srujansai/Desktop/Med Dataset/work/MED-RX-05_REVIEW_PACKAGE_2026-12-25/`

It is split deliberately:
- `01_HOSTED_SAFE/` — box coordinates, metrics, hashes. **No images, no text.** Safe to send to any cloud AI. It can critique the method.
- `02_LOCAL_ONLY_IMAGES/` and `03_LOCAL_ONLY_OCR_TEXT/` — **never upload these anywhere.** Only a local model on this Mac may see them.

## The rule you set, and why you are right to hold it

Vinay, 17 December: sharing stays blocked until the identity boxes are approved, visual and clinical verification is done, and a designated human clinician transcribes the gold.

None of the three is done. So it is not shared. That is not a delay — it is the rule, followed.

---

# PART 4 — THE FOUR THINGS TO LEARN

If you can say these four without notes, you pass any "did you use your brain" test.

**1. How a video query becomes a ranked result.**
Route by query type — visual, text or hybrid — each weighting caption, visual and transcript differently. Fuse three signals, visual weighted 1.5. Take the top 20, rerank with a small bi-encoder, return 10. Index pinned by hash, opened read-only.

**2. How a contract field gets its value and its proof.**
Text layer via PyMuPDF, or RapidOCR for scans. Locate the governing clause, record page and box. Pull the value token from inside that region. Store value, quote and box as one record. If not confident, `NEEDS_REVIEW` with a null value — never a guess. No language model anywhere in that path.

**3. The one defect class.**
The engine emits a confident status when the cited quote does not contain the value. Seven of twelve wrong fields. Fix: no value token inside the cited region, no status.

**4. Why there is no accuracy number.**
No human gold set exists, so any percentage would be invented. Provenance is measured — 194 of 195 locator checks had the value inside the cited quote — but provenance is not correctness. The 168-row worksheet is how the number gets made, and it needs one human afternoon.

---

# THE GENERAL RULE

A status word in a document is not evidence. "Done", "PASS", "CLOSED", "5/5" — these are labels someone wrote. The evidence is the file the label points at.

When you do not know, the strong answer is "not measured" or "not verified". Those are not admissions of weakness. They are the reason anyone should believe the other things you say.
