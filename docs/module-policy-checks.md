# Module Policy Checks

This document defines cloud policy/compliance checks enforced by repository validation for module manifests.

## Scope

Checks apply to module manifests (`module.json`) for modules with:

- `cloud: "azure"`
- `cloud: "aws"`
- `id: "local-app-platform"`

## Required Checks For Azure Modules

`governance.requiredChecks` must include:

- `terraform-fmt`
- `terraform-validate`
- `security-static-scan`
- `policy-check`
- `pipeline-github-actions`
- `pipeline-azure-devops`
- `well-architected-review`
- `zero-trust-baseline`
- `defense-in-depth`
- `hub-spoke-architecture`

## Required Checks For AWS Modules

`governance.requiredChecks` must include:

- `terraform-fmt`
- `terraform-validate`
- `security-static-scan`
- `policy-check`
- `pipeline-github-actions`
- `pipeline-azure-devops`
- `well-architected-review`
- `zero-trust-baseline`
- `defense-in-depth`

## Required Checks For Local-App Module

`governance.requiredChecks` must include:

- `dockerfile-policy-check`
- `compose-policy-check`
- `container-security-baseline`
- `sample-app-smoke`
- `pipeline-github-actions`
- `pipeline-azure-devops`

## Exception Policy

Terraform-first is required, but alternative IaC exceptions are allowed only if explicitly declared in manifest exceptions with:

- type
- scope
- rationale
- expiry
- approval

## Validation

Run locally:

```bash
python scripts/ci/validate_repo.py
```

CI runs the same gate in `.github/workflows/repo-hygiene.yml`.
