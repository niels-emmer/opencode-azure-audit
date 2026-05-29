# Local App Module

The local-app module provides a reusable baseline for simple frontend/API projects that run in Docker locally.

## Purpose

- enable local vibe-coding workflows with runnable container scaffolds
- enforce baseline container safety and health checks
- provide CI checks that keep app templates and command wiring healthy

## Module Location

- `.opencode/overlays/local-app/`

## Activation

- module id: `local-app-platform`
- namespace: `app`
- profiles: `base`, `local-app`

## Commands

- `app-plan`
- `app-verify`
- `app-dockerize`

## Included Baselines

- container policy baseline: `.opencode/overlays/local-app/policy/container-baseline.md`
- pipeline templates:
  - `.opencode/overlays/local-app/pipelines/github-actions/local-app-ci.yml`
  - `.opencode/overlays/local-app/pipelines/azure-devops/local-app-ci.yml`

## Validation

Run:

```bash
python scripts/ci/validate_repo.py
python scripts/ci/check_command_smoke.py
python scripts/ci/check_container_policies.py
python scripts/ci/check_sample_apps.py
```
