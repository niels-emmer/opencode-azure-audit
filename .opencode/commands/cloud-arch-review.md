---
description: Shared cloud architecture review interface with explicit target routing.
agent: reviewer
---
Perform architecture and governance review for the specified cloud target.

Target cloud (required in multi-cloud contexts): `$1`
Scope: `$ARGUMENTS`

Routing policy:

- If target is `azure`, evaluate using Azure module architecture controls.
- If target is `aws`, evaluate using AWS module architecture controls.
- If target is missing or ambiguous, request explicit target before proceeding.

Report:

1. Findings by severity.
2. Governance and architecture gaps.
3. Recommended fixes.
4. Residual risks.
