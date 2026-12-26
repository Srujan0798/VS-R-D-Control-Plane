# L0 Theme B — Voice Route Candidate — 2026-12-18

Packet job 5. Single deliverable: `route_voice` candidate + test, nothing else touched.

## New files created

| File | SHA-256 |
|---|---|
| `video_finder/next_stage/method/voice_route_candidate.py` | `144512d33e0d8439cadf5ac5b71b1c4921ce7d1fd98d0959b21a2d466cb88a1f` |
| `video_finder/next_stage/method/test_voice_route_candidate.py` | `e1ecfb8605732c062095a44a7660df8637470399201286577b3fa96d661376a5` |

`route_voice` returns `{"route": ..., "score": None}` on every path. `score` is always `None`, never a float.

## Test result (plain assert, python3)

Command: `python3 test_voice_route_candidate.py` (run in `video_finder/next_stage/method/`)

Output:

```
PASS: all assertions passed
```

Assertions covered:
- `route_voice("audio", False) == {"route": "NO_ROUTE", "score": None}`
- `route_voice("audio", True)["score"] is None`

## Protected module integrity

`query_router.py` and both `fusion_calibrator.py` copies were hashed before and after writing. All identical — no edits, no restore needed.

| Protected module | SHA-256 (before) | Size (before) | SHA-256 (after) | Size (after) | Unchanged |
|---|---|---|---|---|---|
| `method/query_router.py` | `fabd5bc85f2ce4341b08551922a6108678d045cbc4ab45a5e4e5ade9a1c86e77` | 13022 | `fabd5bc85f2ce4341b08551922a6108678d045cbc4ab45a5e4e5ade9a1c86e77` | 13022 | yes |
| `method/fusion_calibrator.py` | `863b6e13fc19e0d3c4d2198221a8633a7cc65ea023014f7f42161eacbf185eda` | 21445 | `863b6e13fc19e0d3c4d2198221a8633a7cc65ea023014f7f42161eacbf185eda` | 21445 | yes |
| `incidents/post_freeze_drift/fusion_calibrator.py` | `863b6e13fc19e0d3c4d2198221a8633a7cc65ea023014f7f42161eacbf185eda` | 21445 | `863b6e13fc19e0d3c4d2198221a8633a7cc65ea023014f7f42161eacbf185eda` | 21445 | yes |

Both `fusion_calibrator.py` copies are byte-identical to each other.

## Boundaries honored

- No edits to any batch json, repair.json, FAIL6_CLASSIFICATION.json, POST_FREEZE_12_ADJUDICATION.md, Nilesh zips, SEND_TO_VINAY, `query_router.py`, or either `fusion_calibrator.py`.
- No FAIL flipped to PASS. No accuracy or float score emitted. `score` is `None` only.
- No OCR, no pdftotext, no SSH, no holdout, no mail/WhatsApp/messages sent.
- No stored_value, clause text, attribute text, emails, phone numbers, or contact names copied into any written file.
- No prescription images, masks, crops, OCR text, wav, or medical json opened. `raw.md` untouched.
- No additional agents created.
