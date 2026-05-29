---
description: Run test and verification checks with explicit evidence and blockers.
agent: verifier
---
Run a focused test and verification pass for the current workspace state.

Scope (if provided):

$ARGUMENTS

Rules:

- Prefer the narrowest meaningful checks first, then widen only if needed.
- If explicit test commands exist, run them and report concrete outputs.
- If explicit test commands do not exist, provide a verification matrix and mark the test gap.
- Distinguish verified facts from assumptions.

Report:

1. Scope verified.
2. Checks run.
3. Passed evidence.
4. Failed evidence.
5. Most likely root cause of each failure.
6. Smallest next repair step.
7. Residual uncertainty.
