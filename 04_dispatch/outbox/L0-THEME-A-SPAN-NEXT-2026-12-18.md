# L0 Theme A — Span Next: FAIL-6 Classification + Scanned-Image Hold — 2026-12-18

**From:** L1, Theme A lane
**Generated (IST):** 2026-12-18 01:45
**Inputs verified at dispatch time:** `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0_THEME_A_PROVENANCE_RECHECK_2026-12-17.md` (sha256 `d7557c38a6c3b4e001519aaaf1c226f5380654f1f002920d71725cc66c8e0618`); all 6 batch files re-hashed and byte-identical to the hashes recorded in that return; `recheck_summary.json` sha256 `caae491ac1d5fa784fbd82c5f2106f0e961caf96b273bf8c4df40e0808f0540d`; counts independently re-derived from the batches as **PASS 95 / FAIL 6 / UNVERIFIED_SCANNED_IMAGE 30 = 131**.

## What this is

The next L0 protocol. It has exactly two lanes. It is **not** a rerun of the 131-row provenance recheck: no re-extraction, no new containment run, no new OCR engine, no re-opened verdicts on the 95 PASS or 30 UNVERIFIED rows.

## Lane 1 — Classify the 6 strict-containment FAILs

Scope: the 6 rows carrying `result: "FAIL"` in the recheck batches (all `source_class: direct`). Locations:

| Batch | slot_id | Page |
|---|---|---|
| batch_001.json | `9932726e3fbae679eae0d8e3e86a03ff677b3b84a3d73de53b7c808ab4a360a7:specific_restrictions:4` | 4 |
| batch_002.json | `5cade5f02364d6df4d390f560b71b1e8e70f9b6f52c3e31dc2f4e4cc8551c92b:yt_channels:6` | 6 |
| batch_002.json | `111bd3dd4adf58acbdb931a954ce7d937ab541afbe3475e5963de918bcffbe1b:license_fees_payment_tranches:3` | 3 |
| batch_002.json | `111bd3dd4adf58acbdb931a954ce7d937ab541afbe3475e5963de918bcffbe1b:exclusivity:1` | 1 |
| batch_003.json | `b04352eec440d66659299e0ed3f4d420b4922724ff7e28ee0d0a36a8e1e17893:specific_restrictions:4` | 4 |
| batch_004.json | `7b9fb97d2a411c29a98d01b1b676d4969eb2bc8f5d4f4c6093105b539c50c901:yt_channels:20` | 20 |

Assign each row exactly one class from this closed set, judged structurally against the recorded page's already-extracted text (from the original run — do not re-extract):

| Class | Structural test |
|---|---|
| `RECOMPOSED_ORDER` | Every word of the stored string appears on the recorded page, but in a different order; containment fails on ordering only. |
| `CONSOLIDATED_LIST` | Stored string joins two or more distinct page items (numbered list entries or separate table cells) into one contiguous string; components present, the join itself is not on the page. |
| `STITCHED_DIVERGENCE` | Stored string begins as verbatim page text, then continues with wording absent from the recorded page. |
| `PARAPHRASE` | Stored string is a rewording or expansion (added/removed punctuation or words); it is not explained by RECOMPOSED_ORDER or CONSOLIDATED_LIST. |
| `WRONG_PAGE` | Stored content is not present on the recorded page in any of the forms above. |
| `UNCLASSIFIED` | Fallback only; none of the above fits cleanly. Requires L2 review. |

**Discipline (hard rules):**

- Classes only. The classification output must not contain `stored_value`, clause text, or any excerpt of PDF page text. Identifiers allowed: `slot_id`, batch name, page number, class, and at most one structural note per row in L0's own words (no quoted text, no paraphrase of clause content).
- Classification is **descriptive of the containment artifact only**. It is **not** a verdict on correctness, **not** a rescore, and it does **not** change any row's `result`. All 6 rows stay `FAIL` as recorded. L2 adjudication of the 6 remains open and is not performed by this lane.
- The per-row `note` fields already inside the batch files are the evidentiary record; this lane reads them, does not rewrite them.

**Output (new file — path verified absent 2026-12-18 01:41 IST):**
`/Users/srujansai/Desktop/ZEE/outputs/theme_a_provenance_recheck_2026-12-17/FAIL6_CLASSIFICATION.json`

Required schema:

```json
{
  "schema": "theme_a_fail6_classification_v1",
  "generated_at": "<ISO-8601 with +05:30>",
  "classification_is_not_a_rescore": true,
  "l2_adjudication": "pending",
  "fail_count": 6,
  "rows": [
    { "slot_id": "<slot_id>", "batch": "batch_00N.json", "page": <int>,
      "strict_containment_result": "FAIL", "class": "<CLASS>",
      "structural_note": "<optional, L0's own words, no clause text>" }
  ],
  "basis": { "batch_sha256": { "<batch file>": "<sha256>" },
             "recheck_summary_sha256": "<sha256>",
             "l0_recheck_return_sha256": "<sha256>" }
}
```

## Lane 2 — Scanned-image hold (30 rows)

All 30 Scanned FOUND rows remain **`UNVERIFIED_SCANNED_IMAGE`**. This round:

- No OCR engine of any kind is run — not a new engine, not a rerun of an old one, local or remote.
- No text is extracted from page images; nothing is promoted to PASS or FAIL on empty extraction.
- No row in Lane 2 is modified in any way.
- The hold ends only when the owner specifies a **local image check that is not a new OCR engine**. Until that specification exists, the 30 rows keep their current status and this protocol takes no action on them.

For later reference only (criteria, **not activated by this dispatch**): any future qualifying check would have to (a) render the recorded page deterministically (e.g., poppler `pdftoppm` at a fixed DPI), (b) crop by the already-recorded bbox, (c) confirm the stored value visually with **no machine text-recognition or transcription step**, and (d) leave a per-row artifact plus sha256. Any method whose core step is machine text recognition from the image does not qualify and leaves the rows in hold.

## Metric separation (do not merge)

- **42/42** scanned semantic grade stays a **separate** metric from a prior round. It is not merged with, recomputed against, or reported as part of **131/168** FOUND coverage.
- **131/168** FOUND coverage is untouched by this protocol: 131 FOUND / 168 total slots from the L0 acceptance inputs.
- Lane 1's classification adds no new accuracy score, semantic or provenance. No 131/131 or 136/168-style claim may be derived from it.

## Frozen invariants (must hold after this run)

- Labels unchanged: **NEW_CORRECT 4, CONFLICT_W2 8, UNRESOLVED 0**.
- Do not edit: `batch_001..006.json`, `recheck_summary.json`, `accuracy_metrics_current.json`, `POST_FREEZE_12_ADJUDICATION.md`, Direct v4, OLD-v2.
- Do not rebuild or append to `handoff_nilesh_2026-12-17/` — the Nilesh zip was already sent by the owner.
- No new agents; no messages to any agent or human; Theme B not started; `NEXT_HYPOTHESIS.txt` not opened.

## Deliverables and return

1. `FAIL6_CLASSIFICATION.json` at the path above (6/6 rows, closed-set classes, no clause text).
2. L0 return: `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0_THEME_A_SPAN_NEXT_2026-12-18.md` — Status PARTIAL (Lane 1 done, Lane 2 on hold by design), per-class counts, paths, sha256 of the classification file and of the two modified-by-nothing-but-referenced inputs.

**Done condition:** 6/6 classified from the closed set, 30 rows untouched in hold, nothing else in the tree changed.
