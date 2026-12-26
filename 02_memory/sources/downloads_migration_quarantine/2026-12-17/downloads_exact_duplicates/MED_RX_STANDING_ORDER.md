# Standing order — next MED-RX package

When a prescription package is attached, do both of the following in the same pass. Do not wait to be asked twice.

1. Ink review, in the form of `MED_RX_05_REVIEW.md`.
   Read the originals. Do not stop at hashes, and do not trust the model's JSON.
   For every page: printed identity, complaint, which boxes are actually ticked, which labs are actually ticked, each blue-ink line as ink vs JSON, with HIGH / MED / LOW.
   LOW is not a drug. A printed checklist line without a tick is not a diagnosis.
   A number that is not on that line is a fail.

2. Method check, against `MED_RX_METHOD_V6.md`.
   If the package still does full-page VLM → JSON, say so and apply v6.
   v6 is: blue-ink mask, template registration, tick pixels, one crop per line, two different local readers, lexicon lock, numbers only from the transcript, abstain on disagreement.
   Do not propose a larger model on the full page as the fix.
   Do not claim 100%. The gate is zero silent wrong-drug, not full recall.
   Pharmacist complete-order on hard handwriting is about 87% (Rosheta, Dec 2026). Stay under that claim.

Do not send the full page or the header to a hosted model unless the owner has cleared that exact step. Line crops with the header removed are the only image a model should see.
