# K8 digest — Vinay's AksharDrishti (Vault Vision) documents

6 files, 198 objects, quotes verified; all project VV (no RR, MD, PF).

## 2026-09-29 — DEEP_LIVE_RESEARCH.md
- Sarvam Vision 2.1 (24 Sep): 87.39 Indic; 6,909-sample block-level bench released, human-reviewed twice (K8-125).
- Laya chosen over Jev (free, multilingual, faster) but confidently wrong on OOD scripts; calibrate on the weak cells (K8-136).
- Adopt QLoRA on an OCR-specialised model; reject from-scratch training, paid APIs, Evon backbone, synthetic-only eval (K8-138).
- Weak cells: Santali 53.91, Kashmiri 54.82, Odia ~1 % opening (K8-151).

## 2026-09-30 — Plan v2 vs the current PPT plan
- Plan v2 keeps Vinay's PPT recipe but reorders it: fix what is broken, get one comparable number, then train where the gap is largest (K8-009).
- Seven decisions asked of Vinay; the first two matter most (K8-023).
- Rules: train and test never share a document, paired-bootstrap significance, non-Claude plus human review before Vinay sees it (K8-014).
- Licence exposure: surya free only below $5M, eight checks open, deadline and metric unconfirmed; Konkani stays, Punjabi dropped (K8-033).

## 2026-10-20 — two external Consensus reports
- A layout-aware, routed, post-corrected pipeline on real scans beats one recogniser; gains are layout parsing and post-correction (K8-173).
- Post-correction CER: Hindi 10.20→6.73 %, Gujarati 6.10→1.39 %, Marathi 8.19→3.29 %; no cross-engine transfer (K8-163).
- Synthetic-only evaluation overstates quality; on real scans nine of ten systems collapse; same-script language ID is weakest (K8-188).
- Restoration before OCR is the biggest lever (PreP-OCR −63.9 % to −70.3 % CER); Ol Chiki and Meitei Mayek have no CER baseline (K8-182).

## 2026-11-04 — AksharDrishti FINAL deck (13 slides)
- Team: Vinay Gahlot CEO, Akshay Gahlot CTO, David Babu AI advisor (K8-037).
- Bodhan IndicOCR 0.8B plus 43 MB per-language adapters; 86.20 on Sarvam's bench against 87.39 (K8-061).
- 20 of 22 languages up (+0.92, 95 % +0.68 to +1.16); Santali's +17.72 dropped, no lead claimed (K8-075).
- 202,790 pages catalogued, none in training — training is synthetic Wikipedia (CC BY-SA, not lawyer-reviewed) (K8-053).
- Five languages hold 1.01 of the 1.20 gap; rendered text is not enough; THE ASK: GPU-days, labelled pages, Bhashini's metric, a licence to serve (K8-095).

## 2026-11-04 — AksharDrishti FULL_DECK (7 slides, undated variant)
- Same M0→M1 story and 86.20 score, but 42 MB adapters and Bengali +0.84/+1.56 where FINAL says 43 MB and +1.19; deck order unknown (K8-101).
- Adds the three-column CER table and the 22-language table (K8-112).
- Bodhan loops on whole Sanskrit pages: 0.02 against Sarvam 1.00 on 9 pages (K8-110).

## Unresolved
- Vinay's seven 30 Sep decisions remain open: benchmark download, fine-tuning scope, backbone, surya licence, rare-script licences, deadline/metric, handwriting scope (K8-023).
- Bodhan's licence is unclear for serving; fallback is PaddleOCR-VL-1.6 Apache-2.0 (K8-095).
- Wikipedia CC BY-SA attribution and share-alike not lawyer-reviewed (K8-053).
- Deadline, official metric and handwritten share of the test set unknown (K8-029).
- Which deck is current (K8-118).

## Vinay's way of working
- He is the deck's CEO and the addressee of every decision request: he frames the recipe, Srujan the sequencing (K8-037).
- His PPT was a modern four-stage recipe; Srujan kept it and cut it to five days on one Mac (K8-005).
- He is asked for numbered, recommended decisions ("Recommended: yes"), not open questions (K8-024).
- Documents for him are measurement-first: own scores, own scorer, stated gaps, no number claimed before a held-out set (K8-086).
- The pitch is self-hosted, on-premise, costed against Sarvam's price; no Vinay-authored message exists in these files, so only his plan and decision role are observable (K8-064).
