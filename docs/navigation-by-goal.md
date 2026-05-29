# Navigation By Goal

Use this page as a fast entry point based on what you want to do.

## I want local app vibe-coding (frontend/API + Docker)

- Start with [docs/local-app-module.md](local-app-module.md)
- See sample projects under `samples/`
- Run `/goal` or use local-app command templates (`app-plan`, `app-verify`, `app-dockerize`)

## I want Azure platform engineering workflows

- Read [docs/module-azure-mvp.md](module-azure-mvp.md)
- Use shared cloud commands with explicit target (`azure`)

## I want AWS platform engineering workflows

- Read [docs/module-aws-mvp.md](module-aws-mvp.md)
- Use shared cloud commands with explicit target (`aws`)

## I want multi-cloud coexistence guidance

- Read [docs/module-conflict-matrix.md](module-conflict-matrix.md)
- Run `python scripts/ci/check_multi_cloud_regressions.py`

## I want to add my own module

- Start with [docs/module-authoring.md](module-authoring.md)
- Use [docs/module-checklist.md](module-checklist.md)
- Review [docs/module-anti-patterns.md](module-anti-patterns.md) and [docs/module-migration-guide.md](module-migration-guide.md)

## I want onboarding and environment validation

- Run `python scripts/platform/bootstrap_check.py`
- Use command `/onboarding-check`

## I want platform quality status

- Run `python scripts/ci/generate_quality_scorecard.py`
- Review [reports/platform-quality-scorecard.md](../reports/platform-quality-scorecard.md)
