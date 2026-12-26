# Portfolio status — 6 Dec 2026, 05:00 IST

Scope: provider recovery, lead health, and independently verified returns. No project implementation was performed by L1 and nothing was sent externally.

## Provider recovery — verified by live probes

- **Native MiniMax is retained and working:** Paseo `minimax-code` passes ACP startup/session diagnostics. Native OAuth `minimax/MiniMax-M3` returned successful direct `mcode exec` probes. This is the working MiniMax route for new agents.
- **MiniMax M4 is not currently available:** native M4 and OpenCode `minimax-coding-plan/MiniMax-M4` / `MiniMax-M3.1-Flash` still return plan-limit **2056**. OpenCode `minimax/*` and `minimax-cn/*` M4 return **invalid API key**. Credentials were not changed.
- **NVIDIA is not blanket-dead:** fresh probes passed for `moonshotai/kimi-k3.1-pro`, `z-ai/glm-5.3-flash`, and `minimaxai/minimax-m3.1-flash`. The earlier blanket-403 projection is corrected. Rate limiting can still occur, so exact routes must be probed before use.
- **Other routes:** `google/gemini-4-neon` returned invalid API key. `pplx-orch-a/perplexity/glm-5.3-flash` passed and is now the Medical route.
- Durable evidence: `02_memory/events/2026-12-06_provider_recovery_001.json`; project memory passed the memory doctor.

## Lead state and verified returns

| Project | Verified state | Next bounded work |
|---|---|---|
| RAG-RL | **RR-L17 complete and L1-verified:** 7/7 new + 5/5 prior fixtures, 9/9 v18 freeze checks before/after, byte-identical scorer reruns. **10/13 benchmark PASS and 6/6 development PASS, zero wrong in all 19 rooms; 81/144 known-key bindings (56.25%).** Baseline comparison found **0 lost and 0 changed bindings**, with exactly 8 additions (TITAN +2, LICI +6). | SBILIFE, COALINDIA and ULTRACEMCO remain honestly diagnosed-blocked. Do not bind damaged or scope-indeterminate pages just to raise coverage |
| Medical Dataset | Running on `pplx-orch-a/perplexity/glm-5.3-flash`. The 03:21 W3.6a status reports l2_v4 leaks **10 vs 22**, l2_v5 **46 vs 52**, dev **16 vs 17**, with l2/l2_v2/l2_v3 at zero; this is progress, **not a completed return**. | Continue `MD-2026-12-06-001`; do not update Vinay's Medical numbers until a new return is independently verified |
| Vault Vision | **VV-L22(a,b) and VV-L28 are complete and L1-verified.** The four-reader proxy was rejected. All four VV-L28 links resolve; the card and slide hashes match. | Corpus use or Parse evaluation needs separate owner authorization. Whole-corpus commercial use is not cleared; VV-L22(c) exam scope also remains open |

South's stale backlog leakage wording was synchronized with the recorded owner disposition while retaining the **2,393 cross-document text matches across 108 test documents** disclosure. The 5,344 crop results remain explicitly descriptive and non-independent, not a Sarvam comparison.

## Returns and Vinay package

- `05_returns/rag_rl/RR-2026-12-05-001_return.md` and `05_returns/rag_rl/RR-2026-12-06-002_return.md` were copied byte-identically and independently checked. RR-L17 verification reran both regression suites, the v18 freeze checks, both frozen scorers, and the per-fact baseline comparison; L1 did not repeat the full 8-minute heavy chain.
- `05_returns/vault_vision/VV-2026-12-06-002_return.md` was independently reproduced, including exact report/CSV hashes and all registered input/script hashes.
- `05_returns/vault_vision/VV-2026-12-06-003_return.md` was checked by rerunning all four redirect chains and the card/slide hashes. The review finds **2.4516T current card tokens versus the 2.8256T article headline**, with a gated CC training agreement and source-specific Specialized terms; it does not clear whole-corpus commercial use.
- Medical has no new completed return in this window; its latest completed independent gate still needs work.
- New draft: `05_returns/rag_rl/WHATSAPP_FOR_VINAY_2026-12-06.txt`. It includes the verified RAG improvement, the rejected Vision proxy, the remaining Medical gate gap, and only the current filing-handover and recording-consent asks.
- `04_dispatch/delivery_log.jsonl` records all three completed return paths and their verification evidence.
- **Nothing was sent to Vinay.** Srujan remains the sender.

## Remaining external blockers

1. MiniMax Token Plan quota must reset or be renewed before M4 or `minimax-coding-plan/*` can be used.
2. OpenCode's direct MiniMax API credentials and the Google key are invalid; no replacement key was invented or written.
3. Provider health is time-dependent; the recurring heartbeat's old preferred-model list must not override fresh probes.

## Srujan actions

- **No provider action is required right now:** native MiniMax-M3 is available, Medical is running on Perplexity, and both completed leads returned normally.
- Renew the MiniMax plan only if M4 is specifically needed. Supply replacement MiniMax/OpenCode or Google keys only if those exact routes are wanted.
- Review `WHATSAPP_FOR_VINAY_2026-12-06.txt` and personally send it if satisfied; agents have sent nothing.
- Decide VV-L22(c)'s independent exam freeze/scope when ready. Separately authorize any NVIDIA corpus use or Parse evaluation only after reviewing the agreement/source terms; neither was started.
