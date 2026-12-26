# L2 audit of L1-A loop-resumption return — 2026-12-25

Return audited: `05_returns/zee/L1_THEME_A_LOOP_RESUMPTION_2026-12-25.md` (09:56 IST).
Contract audited: `/Users/srujansai/Desktop/ZEE/L0_CONTRACT_TO_L0_A_TA-V1.4.txt` (7109 bytes).

## Accepted measurements

- Gold README 2959 bytes, SHA-256 prefix `e9db02882916bb4a`.
- `review_worksheet.csv` 52946 bytes, prefix `600025ee25bbeb72`. Parsed rows: 168. `correct_value` nonempty: 0. `reviewer_verdict` nonempty: 0.
- `gate_checks.py` 54011 bytes, prefix `ed155702dcac56e4`.
- `test_upload_guards.py` 6054 bytes, prefix `f4ad3ff7333a4cb3`.
- Drafts exist at the real control-plane paths. Byte sizes 1174 and 1041. The return's `/Users/srujand/...` path is a typo. No contact was required, and none is authorized.
- Human gold remains unfilled. G21 was not run. TA-V1.4 was not deployed. Those three stay owner-gated.

## Rejected as the complete-version contract

The contract tells L0-A to read back files L1-A already marked done, and not to re-edit them. Worker counts in the return are desired ≥5, launched 0, alive 0. L0-A `bdf8fe12` was running that read-back (turn started 2026-12-25 04:17:59Z) with no child workers. A read-back is not the version Nilesh asked for on 23 Dec.

`raw.md` size in the return, 7568092, is stale. After O-1154 the file is 7573268 bytes. The Nilesh source used, `NILESH_FEEDBACK_VERBATIM.md`, is a partial extract. The thread is `00_SOURCE_VAULT/chats/2026-12-23_nilesh-1to1/CHAT_HYBRID.md`.

## Next contract, same L0

After the current L0 read-back ends, L1-A issues one contract for the 23 Dec gap: attributes that are still wrong on real contracts, one contract-folder zip prepared and not sent, and one live upload → attributes with page/quote/bbox → click → JSON/CSV, or `NOT MEASURED`. Do not kill the live TA-V1.3 app. Do not cut over. Do not send the drafts. Do not create a second L0.

Probe already on disk: `02_memory/events/l2_corpus_read_2026-12-25/l2_verified_2026-12-25.md`. Theme A `/api/health` was 200 for `TA-V1.3` engine 1.1.0. That probe is not the demo gate.

## 2026-12-25 finish line, audited after the turn ended

L1-A `0bb2c9ae-87e1-403b-aee4-b88c34b49f4e` finished turn `d35e921d-23be-4d65-823d-0e5159dd8518` at 05:11:44Z. The return line was the zip path, L0 id `bdf8fe12`, `desired=5 launched=0 alive=0 productive=0 failed=0`, and "attributes still wrong on real contracts".

Checked on disk:

- `/Users/srujansai/Desktop/ZEE/contract_review_owner_2026-12-25.zip` exists. 38,643,451 bytes. SHA-256 `39da88f6730a7f74f6c54371d9440526d86a502bd1b98c9d26eba4b6f488f851`. 23 members.
- 14 PDF members. Two pairs match on CRC and size: the two Etisalat files (8,024,487 bytes) and the two Dubuzz files (1,293,142 bytes). Unique PDFs: 12.
- Seven Python members sit in the zip (`result.py`, `validate.py`, `typers.py`, `pipeline.py`, `parse.py`, `extract.py`, `schema.py`). None hash-match a same-named file in the ZEE tree. The zip has no JSON, CSV, or attribute sheet.
- L0-A `bdf8fe12-4701-40c7-81c0-895361fe3acf` was idle at 04:54:56Z. The ZEE running/idle list showed no Theme A worker. L0-A's snapshot still said `waitingOn` 1, with no child visible in that list.

This zip is not the demo gate and it is not acceptance. It was not sent. The next contract is the 23 Dec attribute gap on these 12 unique files, a contracts-only zip kept unsent, and one live demo-gate run or `NOT MEASURED`. Same L0. No second L0.
