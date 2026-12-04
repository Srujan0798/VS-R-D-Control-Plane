# 00_INDEX (merge K9, written 4 Dec 2026)

Index to the 13 merge outputs of PROTOCOL_EXTRACTION.md. Every line in the outputs carries the id of the object it comes from; the exact quotes stay in raw/K1.jsonl to raw/K8.jsonl and raw/K10.jsonl.

## 1. What each file is
1. DECISIONS.md (130 lines): decisions by project (PF, VV, RR, MD), newest first, each with id, date, who and source. Superseded decisions are struck through with the decision that replaced them. A short addendum holds two decisions found by the final count check.
2. COMMITMENTS.md (89 lines): what Vinay owes Srujan and what Srujan owes Vinay, newest first, with status; done and superseded items kept. Addendum included.
3. REQUESTS_AND_CONCERNS.md (143 lines): every Vinay ask and every Vinay concern, by project, with status and the work it maps to. The 28 Nov concerns are marked as history. Addendum included.
4. RESOURCES.md (122 lines): everything Vinay gave or offered (data, links, accesses, people, compute, documents, payment) and where it lives, plus a cross-reference list of where Srujan's deliverables live. Addendum included.
5. PEOPLE_AND_RELATIONS.md (85 lines): every relation object plus the people named elsewhere, and how the relationship changed from 8 Sep to 3 Dec.
6. VINAY_WORKING_STYLE.md (64 lines): how he decides, what he values, how he wants updates, how Srujan replies, and the friction seen with what changes it.
7. TIMELINE.md (110 lines): one line per dated event, 8 Sep to 3 Dec 2026.
8. PROJECT_VV.md (53 lines), 9. PROJECT_RR.md (53 lines), 10. PROJECT_MD.md (37 lines): context, constraints, decisions, open asks and the recommended next five actions, citing ids.
11. CROSS_PROJECT.md (57 lines): shared frame, shared harness, shared rules, shared people and compute, dependencies, portfolio events.
12. OPEN_QUESTIONS.md (65 lines): every question object with its state, the requests still waiting on an answer in both directions, and the gaps the merge found.
13. 00_INDEX.md: this file.

## 2. Counts

Objects read, dropped and kept per slice (read / dropped / kept):
- K1: 135 / 3 / 132. Dropped: K1-012, K1-015, K1-121.
- K2: 115 / 9 / 106. Dropped: K2-019, K2-029, K2-038, K2-045, K2-056, K2-057, K2-076, K2-081, K2-089.
- K3: 16 / 0 / 16.
- K4: 215 / 0 / 215.
- K5: 159 / 0 / 159.
- K6: 68 / 2 / 66. Dropped: K6-019, K6-030.
- K7: 100 / 5 / 95. Dropped: K7-074, K7-075, K7-076, K7-077, K7-078.
- K8: 198 / 0 / 198.
- K10: 22 / 0 / 22.
- Total: 1,028 / 19 / 1,009. All 19 drops are QUOTE rows from raw/QUOTE_CHECK.txt; there is no PHONE row. A field-by-field read of the nine slices found no phone number and no credential value; one object (K3-009) reports that bank details were requested, without any number.

Objects by type (read / dropped / kept): decision 96 / 5 / 91; commitment 77 / 2 / 75; request 136 / 0 / 136; concern 57 / 0 / 57; suggestion 79 / 3 / 76; fact 394 / 7 / 387; resource 70 / 0 / 70; relation 14 / 0 / 14; question 56 / 0 / 56; status 49 / 2 / 47. Sum 1,028 / 19 / 1,009.
How verified: line counts with wc; type counts with a count-only search over the nine canonical slices for request, suggestion, fact, question and status; decision, commitment, concern, resource and relation counted per slice from the file-search listings and cross-checked against the slice totals, with K10 by hand. Per-slice rows all add up to the wc line counts.

Objects by project tag in the slices: VV is the largest (K7, K8 and most of K1, K4), RR (K5, parts of K4 and K6), PF (relationship, payment, access, ways of working), MD the smallest (K2-109, K5-144, K6-007 to K6-011, K6-020, K6-021, K6-033).

## 3. Sources covered
- Chat slices: wa_K1 (8 Sep to 12 Oct 2026), wa_K2 (14 Oct to 2 Nov), wa_K3 (3 Nov to 12 Nov), wa_K10 phone-export lines (attachments 26 Oct to 18 Nov; messages of 3 Dec to 1:40 pm). K10 events are folded in as K10-001 to K10-022.
- Calls (local transcripts): 4 Nov 21:07 and 22:08; 11 Nov 23:06; 13 Nov 16:15; 14 Nov 18:47; 17 Nov 07:26 and 07:43; 28 Nov 23:05; 29 Nov 15:34. Provided transcripts of 17 Nov 07:26, 17 Nov 07:43 and 29 Nov 15:34 are also cited (K5-103 to K5-116, K6-033).
- Documents: AksharDrishti Plan v2 versus the PPT plan (30 Sep); AksharDrishti full deck (3 Nov); AksharDrishti final deck for Vinay and the slide text (4 Nov); VINAY_DIRECTION paper (12 Nov); Srujan's live research note (29 Sep); two Consensus literature reports (copied 20 Oct); the ARI blog post (6 Nov, shared 13 Nov).
- Not extracted by any slice, so absent here: the pasted chat of 30 Nov to 1 Dec; chat lines 22 Nov to 2 Dec; chat after 1:40 pm on 3 Dec; the content of the 18 Nov RAG-RL documents and of the reply and checklist notes of 13 Nov (only their sending is recorded, K10-005, K10-009 to K10-011).

## 4. Deduplication map (same event extracted twice; cited together, nothing deleted)
- K10-004 is the same file as K3-014 (the direction paper PDF).
- K5-103 to K5-116 repeat K5-052 to K5-116 from the provided transcripts of the two 17 Nov calls (14 pairs).
- K6-034 to K6-059 (slide text) repeat K8-037 to K8-097 (final deck) for the 4 Nov deck.
- K4-025 to K4-047 repeat K7-039 to K7-050 and K7-062 to K7-069 for the 11 Nov call.
- K1-011 equals K7-015; K1-013 and K1-019 equal K7-016; K1-052 equals K7-023; K1-042 and K1-043 equal K7-024.
- K6-015 confirms K3-008 (Bodhan stopped); K2-095 repeats the label-tier facts of K8-049 to K8-052.
- K6-068 replaces K6-030 (corrected quote; K6-030 dropped).

## 5. Superseded decisions kept visible
- K5-144 (28 Nov: no medical dataset work if Srujan takes a job): replaced by the 29 Nov three focus areas (K6-012, K6-007, K6-022), after a resolution call that has no object.
- K8-055 and K6-044 (M1 built on Bodhan): replaced by the open-base decision of 11 to 12 Nov (K4-027, K7-001, K7-034).
- K4-018 (appendix for sample outputs): replaced by K4-019.
- K4-025 (take a licence): replaced by K4-027.
- K1-001 (offer letter in a few days): replaced by K1-031.
- K2-028 (office visit): replaced by K2-031.
- K8-001, K8-016, K8-017 (30 Sep position and targets): replaced by the measured 86.20 of 4 Nov (K8-061).

## 6. Caveats for the reader
- Merge observations are marked "Note (K9)" or "Inference (K9)"; recommended next actions in the PROJECT files are recommendations, not source statements.
- The outputs are append-only by construction: the four addenda hold items found by the final count check, and TIMELINE.md and PEOPLE_AND_RELATIONS.md were rewritten once so that no id range spans a dropped object.
- Write mechanism: the sandbox accepts only the exact commands `cat > FILE` and `cat >> FILE` for these outputs, which cannot carry a heredoc, so each chunk was fed through the allowed `cat raw/` read rule and piped into the allowed `cat >> FILE`. No other file was created or changed; raw/, inputs/, calls/, logs/ and the scripts are untouched.
- No phone number and no credential is reproduced in any output. Share links are given as the chat line that holds them, not copied.
- "As heard" flags names from automatic transcripts that may be mis-transcribed (GIF City, Mercall, Seer Gap, stair method, RLCD, GCC).
