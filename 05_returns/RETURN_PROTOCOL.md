# Level 0 return protocol

Each project lead returns a Markdown or JSON report in its own `05_returns/<project>/` directory containing:

- packet IDs addressed
- accepted / rejected / blocked / completed status
- work performed by OpenCode workers
- links or paths to logs, diffs, tests and artefacts
- measured results and baseline comparison
- unresolved issues and risks
- next recommended action
- any cross-project dependency (with explicit target)

The Level 1 orchestrator reads this report, updates portfolio status and reconciles the event. A message saying "done" without evidence is not completion.
