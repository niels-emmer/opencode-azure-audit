# Azure Module Pipeline Template (GitHub Actions)

This directory contains Azure cloud-platform CI/CD templates for GitHub Actions.

Minimum expected stages:

1. terraform fmt/validate
2. static security scan
3. policy and architecture checks
4. terraform plan
5. gated apply/deploy

Current template behavior:

- Installs Terraform, tfsec, and Conftest.
- Discovers Terraform directories from tracked `*.tf` files.
- Runs `terraform fmt`, `terraform init -backend=false`, and `terraform validate`.
- Runs tfsec security checks.
- Generates Terraform plan JSON artifacts.
- Runs policy-as-code checks using `.opencode/overlays/azure-platform/policy`.

Note:

- Cloud credentials and environment-specific variables must be provided by the consuming repository.
