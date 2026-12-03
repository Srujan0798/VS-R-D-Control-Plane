# VS-RDCP machine-wide coordination (set by L1, 2026-12-03)
The Mac has 24 GB of memory, shared by South, RAG-RL and Medical.
Rule: at most ONE heavy job (one that loads a model locally, or uses more than 2 GB of memory) runs on the machine at a time.
How to hold the slot: run the job under `/usr/bin/lockf -k ~/.vs-rdcp/heavy.lock <command>`. lockf waits while another job holds the slot.
Before starting a heavy job, check `memory_pressure | tail -1` and start it only if free is at least 25%.
Keep cpu_threads at 4 or fewer for local models.
API-only OpenCode workers are not heavy jobs.
