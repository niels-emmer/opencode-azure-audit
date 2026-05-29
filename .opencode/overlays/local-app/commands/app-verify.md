---
description: Verify local app dockerized quality and runtime expectations.
agent: app-local-builder
---
Run local app verification for the requested scope.

Scope:

$ARGUMENTS

Checks:

- container baseline checks
- compose policy checks
- service health and startup behavior

Output:

1. checks run
2. passed evidence
3. failed evidence
4. required remediation
