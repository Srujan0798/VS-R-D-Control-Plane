// Compatibility wrapper: the owner document is generated with the already-installed
// python-docx 1.2.0 runtime, so no npm download is required.
const { spawnSync } = require('child_process');
const path = require('path');
const script = path.join(__dirname, 'create_eval_rl_plan_2026-12-10.py');
const result = spawnSync('python3', [script], { stdio: 'inherit' });
process.exit(result.status === null ? 1 : result.status);
