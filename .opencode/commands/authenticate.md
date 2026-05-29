---
description: Authenticate Azure access and verify a target scope for live audit use.
agent: verifier
---
Authenticate Azure access for a live audit from within OpenCode TUI.

Target scope:

$ARGUMENTS

Execution rules:

- If the scope is missing or ambiguous, ask one concise clarification question requesting an explicit Azure scope.
- Ensure Azure authentication is available in the current environment.
- Verify the provided scope is readable and suitable for live evidence collection.
- Keep implementation details internal; do not tell the user to run Python or shell commands directly.

Output format:

1. target scope
2. authenticated account context
3. preflight result
4. blockers or remediation
5. status: `ready` or `failed`
