# VS-RDCP machine-wide coordination (set by L1, 2026-12-03)
The Mac has 24 GB of memory, shared by South, RAG-RL and Medical.
Rule: at most ONE heavy job (one that loads a model locally, or uses more than 2 GB of memory) runs on the machine at a time.
How to hold the slot: run the job under `/usr/bin/lockf -k ~/.vs-rdcp/heavy.lock <command>`. lockf waits while another job holds the slot.
Before starting a heavy job, check `memory_pressure | tail -1` and start it only if free is at least 25%.
Keep cpu_threads at 4 or fewer for local models.
API-only OpenCode workers are not heavy jobs.

## Added 2026-12-03 14:15 (after a 21 GB MPS probe pushed free memory to 15%)
- GPU (MPS/Metal) memory does not appear in RSS; it shows as "wired" in vm_stat. Watch free %, not RSS.
- Every heavy job runs with PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.5 and OMP/MKL threads at 4 or fewer; call empty_cache and del the model between stages.
- Guard WHILE running, not only at start (reference: ~/Desktop/RAGRL/private/boss/chain/heavy_run.sh): check every 15 s; under 20% free, pause the process group; at 30%, resume; under 12%, stop it (TERM, then KILL).
- Probes and smoke tests count as heavy jobs too.

## Temporary relaxation, 3 Dec 2026 ~19:00 (L1): South and Medical paused; RAG-RL may run up to 2 heavy jobs at once when free memory is >=40%, with the running guard (pause <20%, kill <12%) and the MPS cap still on. Reverts when South or Medical resume.
