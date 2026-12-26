# Why these stubs were replaced — 2026-12-25

Owner order O-1151 / O-1152 (raw.md lines 91164 and 91180, 22 Dec) and the repeated 24–25 Dec order: the root names `raw_call_transcripts.md` and `raw_call_transcripts_refined.md` are the direct-use transcript files. On 23 Dec 21:00 they were replaced by 12-line MOVED pointers. That hid the 26-call text from the names the owner opens.

Action: the two pointer bytes were copied here unchanged, then the root names were overwritten with the vault bytes.

- `raw_call_transcripts.md` is now byte-identical to `00_SOURCE_VAULT/02_RAW_CALL_TRANSCRIPTS.md` (`4d1ef16c…`, 367,839 B).
- `raw_call_transcripts_refined.md` is now byte-identical to `00_SOURCE_VAULT/03_RAW_REFINED_CALL_TRANSCRIPTS.md` (`bf6c604e…`, 139,181 B). This is the copy whose record 14 path exists. The protocol-pack refined copy (`375388b7…`, 139,137 B) still points record 14 at a missing path and was not used.
- `raw_v1_backup_2026-12-10.md` was copied back to the control-plane root from the archive, bytes unchanged (`4bc93ef6…`, 1,837,562 B). The archive original stays.
- `raw_refined_v1_backup_2026-12-10.md` (recorded 61,407 B, sha256 prefix `9d6a2748`) is not in the control plane, the archive, or Trash under that name. A different file of that name at `/Users/srujansai/Desktop/Med Dataset/` is 218,511 B and is not that backup. It was not copied.

`raw.md` and `raw_refined.md` were not edited.
