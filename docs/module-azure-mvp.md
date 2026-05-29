# Azure Module MVP

This document describes the first Azure module MVP scaffold and what is intentionally deferred.

## Included In MVP

- Module manifest:
  - `.opencode/overlays/azure-platform/module.json`
- Namespaced Azure command templates:
  - `az-plan`
  - `az-verify`
  - `az-arch-review`
- Azure governance instruction overlay updates in:
  - `.opencode/overlays/azure-platform/instructions.md`
- Dual pipeline template placeholders:
  - `.opencode/overlays/azure-platform/pipelines/github-actions/`
  - `.opencode/overlays/azure-platform/pipelines/azure-devops/`
- Policy-as-code baseline:
  - `.opencode/overlays/azure-platform/policy/main.rego`

## Governance Baseline

- Terraform-first by default.
- Explicit Bicep exception path in module manifest exceptions.
- Required checks include:
  - Well-Architected review
  - Zero-trust baseline
  - Defense-in-depth
  - Hub/spoke architecture
  - Pipeline coverage for both GitHub Actions and Azure DevOps

## Deferred For Next Iteration

- Terraform apply workflows with secure secret and approval handling.
- Environment-level rollout examples (dev/test/prod).
- Concrete Azure service reference architectures by workload type.

## Validation

Repository validator enforces module contract and Azure required check declarations.

Run:

```bash
python scripts/ci/validate_repo.py
```
