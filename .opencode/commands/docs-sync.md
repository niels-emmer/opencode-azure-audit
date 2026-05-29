---
description: Update visitor-facing and agent documentation after non-trivial changes.
agent: goal-executor-balanced
---
Synchronize documentation with current repository behavior.

Scope (if provided):

$ARGUMENTS

Rules:

- Focus on `README.md`, impacted files under `docs/`, and affected agent/command docs under `.opencode/`.
- Keep updates compact, actionable, and consistent with current config and command wiring.
- Prefer smallest edits that remove drift.
- After edits, run repository validation (`python scripts/ci/validate_repo.py`) and report outcome.

Final response must include:

1. Files updated.
2. Drift resolved.
3. Validation run and outcome.
4. Residual documentation gaps.
