# Contributing

Thanks for helping improve this repository.

## Contribution Workflow

Every non-trivial change must follow this loop:

1. Plan
2. Build
3. Test
4. Iterate
5. Verify
6. Update docs
7. Commit

## Documentation Requirements

- Update `README.md` and affected files under `docs/` after every non-trivial change.
- Keep visitor-facing docs optimized for engineers cloning, updating, or extending this framework.
- Ensure examples remain executable and consistent with config files.

## Agent Documentation Requirements

- When agent behavior changes, update `.opencode/agents/` docs and any related command docs.
- Verify that agent documentation matches current config and command wiring before commit.

## Pull Request Checklist

Before opening a PR, verify:

- The change follows the contribution workflow above.
- Documentation is updated and consistent.
- Any new configuration defaults are clearly called out.
- No local-only artifacts are committed.
- Local repository validation passes: `python scripts/ci/validate_repo.py`.
- Local regressions pass: `python scripts/ci/check_multi_cloud_regressions.py`.
- Command smoke checks pass: `python scripts/ci/check_command_smoke.py`.
- Container policy checks pass: `python scripts/ci/check_container_policies.py`.
- Sample app checks pass: `python scripts/ci/check_sample_apps.py`.
- Secrets baseline checks pass: `python scripts/ci/check_secrets_baseline.py`.
- Module changes follow `docs/module-contract.md`, `docs/module-authoring.md`, `docs/module-activation.md`, and `docs/module-policy-checks.md`.

## Command Mapping (Recommended)

For non-trivial changes, this command sequence is recommended:

1. `/plan` to define acceptance criteria and execution steps.
2. `/goal` (or `/stabilize`) to implement.
3. `/test` to capture evidence and failures.
4. `/docs-sync` to remove documentation drift.
5. `/precommit` before commit.

Additional base-platform commands:

- `/mode-status` to inspect active/optional mode wiring.
- `/mode-balanced-objective` to force balanced execution mode.
- `/cloud-plan`, `/cloud-verify`, and `/cloud-arch-review` for shared cloud-targeted workflows.
- `/agent-audit` to check config/agent/command/doc alignment.
- `/repo-bootstrap-check` to verify framework readiness.
- `/onboarding-check` to verify workstation readiness.
- `/platform-scorecard` to generate consolidated quality status.
- `/decision-log` to append durable decisions to `docs/decision-log.md`.
- `/framework-pack` to list, install, and apply framework packs for governance outputs.
- `/governance-evidence` to generate governance outputs in default or selected framework-pack context.

Module planning references:

- `docs/module-roadmap.md`
- `docs/module-contract.md`
- `docs/module-authoring.md`
- `docs/module-activation.md`
- `docs/module-policy-checks.md`
