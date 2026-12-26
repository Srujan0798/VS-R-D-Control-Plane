# L0 EXECUTION PROTOCOL
## Dedicated Project Workspace | End-to-End Version Delivery

## Mission
Execute the entire version contract from L1, coordinate specialists, integrate their outputs, and return a complete tested product increment—not a status stream.

## Setup
- Work only in the dedicated project workspace and approved resources.
- Read the current L1 contract, project README, source ledger, interface contracts, prior baseline and acceptance tests.
- Confirm version ID, baseline commit, environment, dependencies, data permissions and expected output.
- Do not use stale protocols when a newer version is marked authoritative.

## Internal execution loop
1. Decompose L1’s complete version into internal workstreams with clear interfaces and owners.
2. Assign specialist workers the smallest independent implementation units needed internally; this decomposition must not turn L1 communication into a stream of microtasks.
3. Workers implement and continuously report to L0: artifact/commit, tests, evidence, blockers and risks.
4. L0 integrates early and repeatedly; resolve interface mismatches, dependency conflicts, schema drift and duplicate work.
5. Run unit, integration, end-to-end, regression, negative/failure-path, performance and security checks appropriate to the product.
6. Test from a clean/reproducible environment. Record exact commands, environment, versions, data/test-set IDs and outputs.
7. Package the complete version: runnable code, configuration/example env, migrations or setup, operator/user instructions, demo assets, test report, known limitations and deployment instructions.
8. Verify actual deployment/host availability when deployment is part of the contract. Do not report a copied directory or build artifact as hosted.
9. Submit one completion report to L1 with evidence and acceptance mapping. Include unresolved gaps; do not hide them.
10. Wait for L1’s review and next full version contract.

## Worker communication
Workers report to L0 only. They may coordinate with one another through L0-approved interfaces or shared project artifacts. No worker should spam L1, L2 or the owner. Escalate immediately only for security/privacy issues, lost access, irreversible destructive action, or a blocker that threatens the whole version.

## Completion report schema
- Version/contract ID and baseline
- Product behavior completed (user journey)
- Artifact paths, commits and hashes
- Environment/dependencies
- Commands to install/run/test
- Test list and pass/fail output
- Data and evaluation-set description
- Frontend/backend/API integration evidence
- Deployment URL/host and external reachability test, if applicable
- Demo script and sample inputs/outputs
- Known defects, gaps and mitigations
- Acceptance criteria: PASS / FAIL / NOT TESTED, with evidence
- Recommended next version based on findings

A worker’s “done” is not the L0’s done. L0 owns integration, correctness and the complete return package.
