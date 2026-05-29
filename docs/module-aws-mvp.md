# AWS Module MVP

This document describes the first AWS module MVP scaffold and what is intentionally deferred.

## Included In MVP

- Module manifest:
  - `.opencode/overlays/aws-platform/module.json`
- Namespaced AWS command templates:
  - `aws-plan`
  - `aws-verify`
  - `aws-arch-review`
  - `aws-review`
- AWS governance instruction overlay updates in:
  - `.opencode/overlays/aws-platform/instructions.md`
- Dual pipeline template placeholders:
  - `.opencode/overlays/aws-platform/pipelines/github-actions/`
  - `.opencode/overlays/aws-platform/pipelines/azure-devops/`
- Policy-as-code baseline:
  - `.opencode/overlays/aws-platform/policy/main.rego`

## Governance Baseline

- Terraform-first by default.
- Explicit CloudFormation exception path in module manifest exceptions.
- Required checks include:
  - Well-Architected review
  - Zero-trust baseline
  - Defense-in-depth
  - Pipeline coverage for both GitHub Actions and Azure DevOps

## Deferred For Next Iteration

- Terraform apply workflows with secure secret and approval handling.
- Environment-level rollout examples (dev/test/prod).
- Concrete AWS service reference architectures by workload type.

## Validation

Repository validator enforces module contract and AWS required check declarations.

Run:

```bash
python scripts/ci/validate_repo.py
```
