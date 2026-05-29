# Module Catalog

This catalog is the single quick-reference for module purpose, activation, install/add steps, usage, and current state.

## Base Platform (No Cloud Module)

Purpose:

- Provide local-first OpenCode defaults, reusable workflow commands, and governance enforcement.

Activation:

- Profile: `base`
- Cloud target requirement: none

How to add/use:

1. Use base configuration (`opencode.json`) and base instructions/commands as-is.
2. Run objectives with `/goal <objective>`.
3. Run readiness validation with `python scripts/ci/validate_repo.py`.

Current state:

- Balanced mode is default.
- Max-quality mode remains optional via `opencode.max.json`.

## Azure Cloud Platform Module

Purpose:

- Add Azure-specific governance for architecture, security, policy checks, and delivery flow.

Activation:

- Profiles: `azure`, `multi-cloud`
- In `multi-cloud`, explicit target is required for shared cloud commands.

How to add/install:

1. Copy `.opencode/overlays/azure-platform/` into the target repo.
2. Add `.opencode/overlays/azure-platform/instructions.md` to `instructions` in the target `opencode.json`.
3. Copy selected templates into live paths:
   - agents: `.opencode/agents/`
   - commands: `.opencode/commands/`
4. Keep shared cloud routing commands available (`/cloud-plan`, `/cloud-verify`, `/cloud-arch-review`).

How to use:

- Use namespaced commands for Azure-specific work:
  - `az-plan`
  - `az-verify`
  - `az-arch-review`
  - `az-review`
- In shared workflows, use explicit target:
  - `/cloud-plan azure ...`
  - `/cloud-verify azure ...`
  - `/cloud-arch-review azure ...`

Current state:

- Manifest and governance declarations are present in `.opencode/overlays/azure-platform/module.json`.
- Dual pipeline templates exist for GitHub Actions and Azure DevOps.
- Policy-as-code and Terraform plan stages are implemented in templates and require repository-specific credential wiring.

## AWS Cloud Platform Module

Purpose:

- Add AWS-specific governance for architecture, security, policy checks, and delivery flow.

Activation:

- Profiles: `aws`, `multi-cloud`
- In `multi-cloud`, explicit target is required for shared cloud commands.

How to add/install:

1. Copy `.opencode/overlays/aws-platform/` into the target repo.
2. Add `.opencode/overlays/aws-platform/instructions.md` to `instructions` in the target `opencode.json`.
3. Copy selected templates into live paths:
   - agents: `.opencode/agents/`
   - commands: `.opencode/commands/`
4. Keep shared cloud routing commands available (`/cloud-plan`, `/cloud-verify`, `/cloud-arch-review`).

How to use:

- Use namespaced commands for AWS-specific work:
  - `aws-plan`
  - `aws-verify`
  - `aws-arch-review`
  - `aws-review`
- In shared workflows, use explicit target:
  - `/cloud-plan aws ...`
  - `/cloud-verify aws ...`
  - `/cloud-arch-review aws ...`

Current state:

- Manifest and governance declarations are present in `.opencode/overlays/aws-platform/module.json`.
- Dual pipeline templates exist for GitHub Actions and Azure DevOps.
- Policy-as-code and Terraform plan stages are implemented in templates and require repository-specific credential wiring.

## Local App Platform Module

Purpose:

- Add local frontend/API engineering guidance with Docker and Compose baselines.

Activation:

- Profiles: `base`, `local-app`
- No explicit cloud target required.

How to add/install:

1. Copy `.opencode/overlays/local-app/` into the target repo.
2. Add `.opencode/overlays/local-app/instructions.md` to `instructions` in the target `opencode.json`.
3. Copy selected templates into live paths:
   - agents: `.opencode/agents/`
   - commands: `.opencode/commands/`

How to use:

- Use namespaced commands for local-app work:
  - `app-plan`
  - `app-verify`
  - `app-dockerize`

Current state:

- Manifest and governance declarations are present in `.opencode/overlays/local-app/module.json`.
- Dual pipeline templates exist for GitHub Actions and Azure DevOps.
- Baseline container policy guidance is present in `.opencode/overlays/local-app/policy/container-baseline.md`.
- Runnable sample projects exist under `samples/`.

## Frontend Overlay

Purpose:

- Add frontend-focused guidance and templates for UI work.

Activation:

- Additive instruction overlay; no cloud-profile activation required.

How to add/use:

1. Add `.opencode/overlays/frontend/instructions.md` to `instructions`.
2. Copy needed frontend agent/command templates into live `.opencode/agents/` and `.opencode/commands/`.
3. Invoke copied commands in the target repository workflow.

Current state:

- Overlay exists as reusable templates and is intentionally not auto-loaded.

## Backend Overlay

Purpose:

- Add backend-focused guidance and templates for service and API work.

Activation:

- Additive instruction overlay; no cloud-profile activation required.

How to add/use:

1. Add `.opencode/overlays/backend/instructions.md` to `instructions`.
2. Copy needed backend agent/command templates into live `.opencode/agents/` and `.opencode/commands/`.
3. Invoke copied commands in the target repository workflow.

Current state:

- Overlay exists as reusable templates and is intentionally not auto-loaded.

## Multi-Cloud Usage Summary

- Shared commands always require explicit target in multi-cloud profile.
- Cloud modules are expected to coexist without naming collisions.
- Run readiness and quality checks:
  - `python scripts/ci/validate_repo.py`
  - `python scripts/ci/check_multi_cloud_regressions.py`
  - `python scripts/ci/check_command_smoke.py`
  - `python scripts/ci/check_container_policies.py`
  - `python scripts/ci/check_sample_apps.py`
  - `python scripts/ci/check_secrets_baseline.py`
