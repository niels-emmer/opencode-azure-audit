---
description: Prepare this repository for an audit run from within OpenCode TUI.
agent: verifier
---
Prepare this repository for operator use inside OpenCode TUI.

User input:

$ARGUMENTS

Execution rules:

- Run repository and workstation readiness checks.
- Confirm the repo can be operated through the documented slash-command surface.
- Summarize the next recommended commands for the operator: `/authenticate`, `/framework-pack`, and `/audit`.
- Keep implementation details internal; do not tell the user to run Python or shell commands directly.

Output format:

1. readiness state: `ready` or `not-ready`
2. prerequisites checked
3. blockers or missing prerequisites
4. next recommended slash commands
