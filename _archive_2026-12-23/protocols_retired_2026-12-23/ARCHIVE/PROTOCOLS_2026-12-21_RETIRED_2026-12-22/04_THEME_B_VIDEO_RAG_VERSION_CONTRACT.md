# THEME B — VIDEO RAG / VIDEO FINDER
## Product Version Contract | Runnable Demo + Hosting

**Project:** ZEE Theme B  
**Known concrete latest requirement from Nilesh’s message (20 Dec 2026):** Host the Video RAG on VaultStack PC with the frontend included so Vinay can test it manually. Older call details are historical until verified against a transcript.

## User journey
1. User opens the hosted frontend from a reachable endpoint.
2. User submits a natural-language query against the configured video corpus.
3. Backend performs the documented retrieval path, including text/audio/visual modalities only where implemented and validated.
4. Results show relevant video/clip, timestamp or segment locator, supporting evidence and usable preview/playback.
5. User can open the relevant clip/segment and judge whether it answers the query.
6. Errors, unsupported query, no-result and service-unavailable states are visible and recoverable.

## Version contract
- Preserve the known working baseline; do not silently replace it with an experimental branch.
- Inspect and document current backend, frontend, index/corpus, retrieval route, model/config, APIs and deployment.
- Run an end-to-end query suite with expected relevant clips/timestamps and negative/no-match cases.
- Measure retrieval quality on a stated set; separate improvements from regressions. Prior no-go experiments remain no-go unless fresh evidence changes the decision.
- Ensure frontend and backend are integrated and configured for the target host.
- Deploy to VaultStack PC if reachable with authorized access; verify service health and remote/manual reachability. If unavailable, actively diagnose networking, dependencies, process/service, port, auth and host state; preserve logs and report the exact blocker while continuing work on a configured demonstrable alternative. Never mark VaultStack deployment complete without verification.
- Provide Vinay a manual test route: URL/host, access instructions, sample queries, expected behaviors, corpus scope, known limitations and feedback capture.
- Include restart/recovery instructions, configuration, logs, health checks and reproducible setup.

## Acceptance gates
- [ ] Frontend launches and can submit a query.
- [ ] API/backend is reachable from frontend and returns valid results.
- [ ] Retrieval returns meaningful clips/segments for the test queries.
- [ ] Timestamps/locators open the relevant segment, not just the whole video.
- [ ] Result evidence is inspectable.
- [ ] No-result and backend-failure paths are handled.
- [ ] Tests and benchmark set/results are versioned.
- [ ] Frontend + backend are hosted on VaultStack PC and manually reachable, or exact deployment blocker plus verified alternate demo and recovery plan are recorded.
- [ ] Vinay manual test instructions are complete.
- [ ] No fabricated accuracy, relevance or deployment claims.

## L0 version deliverable
Complete runnable frontend/backend, retrieval pipeline, indexed corpus configuration, end-to-end tests, deployment on target host or verified blocker/recovery, accessible demo, operator instructions, measured status and known limitations.
