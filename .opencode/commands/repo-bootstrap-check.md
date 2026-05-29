---
description: Verify reusable framework readiness for clone/update/extension workflows.
agent: verifier
---
Run a bootstrap readiness check for this repository.

Scope (if provided):

$ARGUMENTS

Required checks:

- Run `python scripts/platform/bootstrap_check.py`.
- Run `python scripts/ci/validate_repo.py`.
- Run `python scripts/ci/check_multi_cloud_regressions.py`.
- Run `python scripts/ci/check_command_smoke.py`.
- Run `python scripts/ci/check_container_policies.py`.
- Run `python scripts/ci/check_sample_apps.py`.
- Run `python scripts/ci/check_secrets_baseline.py`.
- Run `python scripts/ci/generate_quality_scorecard.py`.
- Verify balanced default and max-quality optional mode wiring are consistent with docs.
- Verify command surface supports the enforced contribution workflow.

Output:

1. Checks run.
2. Passed evidence.
3. Failed evidence.
4. Required fixes.
5. Bootstrap readiness: `ready` or `not-ready`.
