---
description: Run an Azure audit workflow and produce evidence-backed outputs.
agent: goal-executor-balanced
---
Run an audit workflow from within OpenCode TUI.

User input:

$ARGUMENTS

Execution rules:

- Support both fixture and live audit intent.
- If the user requests a live audit, require an explicit Azure scope.
- If the user requests a fixture audit, use the repository fixture inputs.
- Run evidence collection first.
- Generate findings using the default repository mapping rules unless the user specifies another approved mapping.
- If an installed framework pack is available and relevant, generate governance evidence with that pack attached.
- Summarize produced artifacts and keep implementation details internal; do not tell the user to run Python or shell commands directly.

Output format:

1. audit mode: `fixture` or `live`
2. target scope
3. evidence output path
4. findings output path
5. governance output path
6. status: `ready` or `failed`
