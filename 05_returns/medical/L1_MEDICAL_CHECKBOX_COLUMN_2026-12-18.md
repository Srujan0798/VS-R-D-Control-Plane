# Checkbox column count, 18 Dec 2026

Status UNVERIFIED. This is not a diagnosis inventory. diagnosis_names_emitted is 0. clinical_claim is false.

Script `Med Dataset/work/rx_v6_geom_2026-12-18/rx_v6_checkbox_column.py`. Result `checkbox_column.json` is 1991 bytes, SHA-256 `45932f67973c28f8eb27cc8aed1cb718288b51ec60723525b85066480c01a239`.

Constants were declared before the run and were not changed after it: MIN_SIDE 8, MAX_SIDE 42, MIN_ASPECT 0.55, MAX_ASPECT 1.8, MIN_BOXES 4, X_TOL 18, BLUE_TICK_MIN 12.

| page | status | boxes | tick | empty |
| --- | --- | --- | --- | --- |
| WA0002 | COLUMN | 33 | 0 | 33 |
| WA0003 | COLUMN | 28 | 0 | 28 |
| WA0004 | COLUMN | 42 | 0 | 42 |
| WA0005 | COLUMN | 39 | 0 | 39 |
| WA0006 | COLUMN | 37 | 0 | 37 |

A size read of those same columns, same constants, left the JSON untouched. Small near-square components per page: 291, 272, 315, 286, 301. Chosen-column sides are 8 to 14 pixels. Median width is 8 or 9. Median height is 10 or 11. That is letter-fragment scale. Blue pixels inside those boxes are below 12 on every box. Release stays blocked. MED-V6-GEOM was not rerun. No OCR.
