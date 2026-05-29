---
description: Run pre-commit quality gates and report commit readiness.
agent: verifier
---
Run the repository pre-commit gate for the current workspace.

Scope (if provided):

$ARGUMENTS

Required checks:

- Run the narrowest meaningful verification or tests for changed scope.
- Run repository validation: `python scripts/ci/validate_repo.py`.
- Run regressions: `python scripts/ci/check_multi_cloud_regressions.py`.
- Run command smoke checks: `python scripts/ci/check_command_smoke.py`.
- Run container policy checks: `python scripts/ci/check_container_policies.py`.
- Run sample app checks: `python scripts/ci/check_sample_apps.py`.
- Run secrets baseline checks: `python scripts/ci/check_secrets_baseline.py`.
- Confirm whether documentation and agent/command docs appear synchronized with behavior.

Output format:

1. Checks run.
2. Passed evidence.
3. Failed evidence.
4. Required fixes before commit.
5. Commit readiness: `ready` or `not-ready`.
