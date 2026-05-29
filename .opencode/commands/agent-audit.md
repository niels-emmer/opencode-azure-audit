---
description: Audit agent and command documentation drift against current configuration.
agent: reviewer
---
Audit alignment across:

- `opencode.json` and `opencode.balanced.json`
- `.opencode/agents/`
- `.opencode/commands/`
- `README.md`, `AGENTS.md`, and `docs/workflow.md`

Scope (if provided):

$ARGUMENTS

Rules:

- Do not edit files.
- Prioritize concrete drift findings over general commentary.

Output:

1. Findings ordered by severity.
2. Verification gaps.
3. Smallest fix set to remove drift.
4. Overall alignment status.
