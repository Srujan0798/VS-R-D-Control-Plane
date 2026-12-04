# PROJECT MD: Medical Dataset

Merge K9, 4 Dec 2026. Context, constraints, decisions, open asks and the recommended next five actions, citing ids. MD has the fewest objects of the three projects. No patient-level data exists in the extraction and none is added here.

## 1. Context
- Definition used by the protocol: de-identified Bengali medical audio for an offline CPU model. Note (K9): the extraction objects speak only of "medical data", "samples" and a "CPU based model"; the audio and Bengali specifics come from the protocol, not from an object.
- Origin (29 Oct): Vinay said that after finishing the OCR work they will do air-gapped model deployment on CPU for healthcare, in the same exchange where he described Vault Stack's experienced team and its pilots with enterprises for air-gapped deployments. K2-109, K2-107.
- Recall and request (29 Nov): Vinay recalled asking to fine-tune a CPU-based model for medical data, building on an earlier discussion (a name heard as "Seer Gap") and Srujan's medical-field contacts; a request for the data came via professionals working in the medical field. K6-009, K6-033, K6-010.
- Srujan said the medical data is completely different from the new concept he was exploring (his frontier-model dataset work). K6-008, K5-129.
- Vinay framed the work as preparing datasets for frontier companies (a name heard as "Mercall"). K6-021.
- Status (29 Nov): medical fine-tuning has not started; the first step is removing PII from the data. K6-020.
- Status (3 Dec): experiments for all three projects are running under Srujan's control plane, MD included. K10-014, K10-017.

## 2. Constraints
- Remove personally identifiable information (names, patient data) from the samples before anything else, for example by blanking it out. K6-011, K6-020.
- The model is to be air-gapped and CPU-based. K2-109.
- Vault Stack access and data are not for other work; Vinay called that non-compliance. K5-131. Srujan's outside frontier-model dataset work is a separate activity. K5-129, K5-130.
- Vinay planned a separate chat for the Medical Dataset work. K6-022.
- Portfolio rules outside the extraction: patient-level data stays out of this control plane, and medical data-use permissions are not changed by an agent.

## 3. Decisions
- 2026-11-29: MD is one of the three focus areas (RAG-RL intern work, medical-data de-identification, Vault Vision OCR). K6-012.
- 2026-11-29: De-identification comes before fine-tuning. K6-011, K6-020.
- ~~2026-11-28: Vinay said that if Srujan joins a job he will not allow him to work on the medical dataset.~~ K5-144. Superseded: the disagreement was resolved between 28 and 29 Nov and MD was made a focus area on 29 Nov (K6-012, K6-007, K6-022).

## 4. Open asks
- Vinay owes: one or two samples of the medical data. K6-007.
- No request from Vinay about a model, a target metric, a dataset size, a timeline or a delivery format for MD is recorded.
- Not in the sources, so open for Srujan to confirm with Vinay: what the offline CPU model is for; what "samples" contain; which de-identification method is acceptable; who the frontier-company buyer is (K6-021); how MD relates to Srujan's outside dataset work (K5-129, K5-131).
- Vinay's 3 Dec ask for experiment results named no project; MD's share of it is undefined until he sets the priority. K10-013, K10-020, K10-022.

## 5. Recommended next five actions (recommendation of the merge, not a source statement)
1. Receive the one or two samples Vinay promised and confirm in writing what they are; keep patient-level content out of the control plane. K6-007.
2. Run the PII removal step first and report the method and the check used, before any fine-tuning. K6-011, K6-020.
3. Agree the MD scope in the dedicated chat Vinay planned: air-gapped CPU target, dataset preparation, and the three-company framing. K6-022, K2-109, K6-021.
4. Keep MD data and access separate from Srujan's outside frontier-model dataset work, in line with the non-compliance boundary. K5-129 to K5-131.
5. Prepare an MD results summary for Vinay's 3 Dec ask and ask him to confirm MD's priority among the three projects. K10-013, K10-020, K10-021.
