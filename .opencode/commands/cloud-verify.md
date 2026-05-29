---
description: Shared cloud verification interface with explicit target routing.
agent: verifier
---
Run cloud verification for the specified target.

Target cloud (required in multi-cloud contexts): `$1`
Scope: `$ARGUMENTS`

Routing policy:

- If target is `azure`, verify against Azure module checks.
- If target is `aws`, verify against AWS module checks.
- If target is missing or ambiguous, request explicit target before proceeding.

Report:

1. Target cloud.
2. Checks run.
3. Passed evidence.
4. Failed evidence.
5. Required fixes.
