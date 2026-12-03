# K2 digest — WhatsApp lines 0351-0700 (14 Oct to 2 Nov 2026)

## 14 Oct — GPU box access and first accuracy numbers
- Srujan asked Vinay to run 3 admin actions on the GPU box and Tailscale console so Srujan could connect without admin rights (K2-002, K2-003, K2-004, K2-005); Vinay asked him to confirm the box in tailscale status and ssh in (K2-006), which worked (K2-007).
- Box not trainable: only 4.8 GB free of a 1.2 TB disk, 12 GB of GPU held by harshil's gpt-oss-20b server, no work folder with about 80 GB free (K2-008, K2-009). Vinay checked with nvtop, asked who was on the GPU (K2-014, K2-015), then stopped that process (K2-016, K2-017).
- Open asks: full 24 GB at night or stay within 12 GB (K2-010), where the 2-lakh pages are and profiling 1,000 on the server (K2-011), permission to install PyTorch CUDA 12.8 in their own folder (K2-012).
- Status: 76.10% exact on the official 5,344 Bengali words, Bodhan alone 62.84% (K2-013).

## 15-18 Oct — docs, calls, GPU access lost
- Vinay shared a Google Doc with the methodology (K2-022) and a Drive file with changes to his architecture (K2-023) after Srujan asked for the update docs (K2-021).
- Two short calls arranged on 15 and 17 Oct (K2-018, K2-020, K2-024); Srujan had no update and was on two doc files (K2-025).
- On 18 Oct vaultstackai rejected Srujan's SSH key, so the box stayed unusable under the full-disk boss lock (K2-026).

## 22-26 Oct — health, campus meetup
- Srujan unwell for two days (K2-027); the plan to visit the office (K2-028) was replaced by a next-day update (K2-031, supersedes K2-028); Vinay said get well first (K2-029), planned a campus visit Monday (K2-030), proposed a gmeet that night and the next (K2-033, K2-035), declined for headache (K2-034).
- Met at IIT campus 26 Oct: there by 6:30, ETA 6:45, outside the sports complex front (K2-036, K2-037, K2-038, K2-039, K2-040).

## 27-28 Oct — jury deck, test kit, naming
- Vinay decided to present OCR results to the jury the next day and asked for a PPT, structured results and the methodology behind the storyline they had discussed (K2-041, K2-042, K2-046, K2-049); Srujan sent the raw jury zip (K2-044, K2-045) and promised the final after the runs (K2-048); Vinay would check at 11 pm (K2-050).
- Testers needed Hugging Face access to bodhan-ai/indic-ocr before 8 AM (K2-053). Test kit sent by SSH as a tar.gz, then moved to Google Drive with four folders, steps also in text (K2-071, K2-072, K2-073, K2-075, K2-077).
- Naming settled: all products use vault nomenclature (K2-058); vaultvision 1.0 (K2-059); vaultvision 1 and 2 with alpha and beta (K2-061, K2-076); m1 the evolved VaultVision base, m2 VisionAlpha as the new experimental model (K2-062).
- Vinay asked for a story beating Sarvam accuracy (K2-078); Srujan sent the final jury PDF and PPTX (K2-079, K2-080). Evaluation meet: five teams and names (K2-084), 2 pm with Vinay two minutes late (K2-085), Srujan to start with the intro (K2-086).
- Jury asked only how data and annotations were obtained (K2-090). Vinay to email the answers (K2-093, K2-098); Srujan supplied them (K2-094, K2-095, K2-096, K2-097) and asked for a detailed, provable version (K2-101, K2-102).

## 29 Oct to 2 Nov — YC and next steps
- YC problem statement quoted (K2-104), no update from the government side yet (K2-105, K2-106).
- Vault Stack described as an experienced team doing enterprise air-gapped pilots, categories 10 and 11 relevant (K2-107, K2-108); after OCR, air-gapped CPU deployment for healthcare (K2-109).
- Slides: Vinay asked for one slide for the existing PPT and the priority slide (K2-111, K2-112), then only a prompt (K2-114); Srujan promised tomorrow evening then tonight (K2-113, K2-115).

## Unresolved
- GPU box: work folder with about 80 GB, night use of the full 24 GB, location of the 2-lakh pages, PyTorch install permission (K2-008 to K2-012); SSH key rejection unexplained (K2-026).
- Annotation plan costed at about 491 annotator-hours, with rate card and annotation budget part of the ask (K2-096); jury email not confirmed as sent (K2-098, K2-100).
- Priority slide or prompt delivery not confirmed in this slice (K2-113, K2-115).
- YC and government application: no update (K2-106), category mapping asserted only (K2-108).

## Vinay's way of working
- Short imperatives, expects fast turnaround: text me when free (K2-043), share results in structured format (K2-046), just give a prompt (K2-114).
- Takes the admin actions himself, then asks Srujan to verify (K2-002 to K2-006).
- Accelerates on external moments: jury next day, new PPT, 2 pm call (K2-041, K2-042, K2-085).
- Wants framing and story: structured results with the storyline (K2-049), a story beating Sarvam (K2-078).
- Owns naming and sequencing decisions and states them plainly (K2-058, K2-059, K2-061).
- Shows care in a short phrase but keeps the ask alive: get well first (K2-029), will connect tomorrow night (K2-035).
- Wants one source of truth on drive rather than ssh links (K2-072, K2-073).
- Leaves technical setup choices to Srujan and his team (K2-066, K2-068).
