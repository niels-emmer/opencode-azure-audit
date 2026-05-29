---
description: Generate a consolidated platform quality scorecard from all core checks.
agent: verifier
---
Generate a platform quality scorecard.

Scope (if provided):

$ARGUMENTS

Required checks:

- Run `python scripts/ci/generate_quality_scorecard.py`.
- Produce `reports/platform-quality-scorecard.md`.
- Summarize pass/fail counts and key failures.

Output:

1. checks included
2. scorecard path
3. pass/fail summary
4. required remediation
