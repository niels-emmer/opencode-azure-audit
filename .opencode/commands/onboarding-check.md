---
description: Validate local workstation prerequisites and baseline repository readiness.
agent: verifier
---
Run onboarding readiness checks for this repository.

Scope (if provided):

$ARGUMENTS

Required checks:

- Run `python scripts/platform/bootstrap_check.py`.
- Confirm required binaries are available (`git`, `python3`, `bun`, `docker`, `ollama`).
- Confirm plugin baseline is configured across `opencode.json`, `opencode.max.json`, and `opencode.balanced.json`.
- Confirm repository validation passes.

Output:

1. checks run
2. missing prerequisites
3. remediation steps
4. onboarding state: `ready` or `not-ready`
