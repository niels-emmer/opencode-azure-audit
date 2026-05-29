# Module Coexistence And Conflict Matrix

This document defines coexistence rules for cloud modules and command arbitration behavior.

## Supported Coexistence Profiles

- `base`: no cloud module active.
- `azure`: Azure module active only.
- `aws`: AWS module active only.
- `multi-cloud`: Azure and AWS modules active together.

## Arbitration Rules

Shared commands require explicit cloud target:

- `/cloud-plan <target> ...`
- `/cloud-verify <target> ...`
- `/cloud-arch-review <target> ...`

Allowed target values:

- `azure`
- `aws`

In `multi-cloud` profile, missing or ambiguous target is a hard stop.

## Namespace Rules

- Module command IDs must start with module namespace.
  - Example: `az-plan`, `aws-plan`
- Module agent IDs must start with module namespace.
  - Example: `az-platform-architect`, `aws-platform-architect`

## Collision Prevention

Repository validation fails on:

- namespace collisions in module manifests
- module id collisions in module manifests
- command ID collisions across module overlays
- agent ID collisions across module overlays
- command/agent IDs not prefixed by module namespace

## Activation Guardrails

For cloud modules (`azure`, `aws`):

- `activation.profiles` must include cloud profile and `multi-cloud`
- `activation.defaultTargetRequiredWhenMultiCloud` must be `true`

## Verification

Run:

```bash
python scripts/ci/validate_repo.py
python scripts/ci/check_multi_cloud_regressions.py
```

Regression fixtures for these checks live under:

- `tests/fixtures/multi-cloud/`
