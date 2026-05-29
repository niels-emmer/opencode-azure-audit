# Module Platform Roadmap

This roadmap defines the EPIC sequence for extending the base platform with reusable modules.

## Assumptions Confirmed

- Activation model: hybrid (profile + command routing).
- IaC policy: Terraform-first with explicit exceptions process.
- Pipeline targets: GitHub Actions and Azure DevOps from day one.

## Milestones

1. M1: Module contract and validation backbone.
2. M2: Activation and routing model implementation.
3. M3: Policy/compliance enforcement scaffolding.
4. M4: Azure cloud-platform module MVP.
5. M5: AWS cloud-platform module MVP.
6. M6: Cross-module coexistence and conflict controls.
7. M7: Generalization kit for external contributors.
8. M8: Local app module and dockerized sample references.
9. M9: Platform quality automation and security baseline.
10. M10: Release/versioning and compatibility governance.

## EPIC 1 - Module System Contract

Goal: Define a strict module interface so future modules are additive and non-conflicting.

Stories:

1. Define module manifest schema.
- Acceptance: schema validates module id, version, activation, dependencies, conflicts, policy profile, and checks.

2. Define command and agent namespacing rules.
- Acceptance: command and agent IDs are prefixed by module namespace and no collisions are allowed.

3. Define IaC exception policy.
- Acceptance: exceptions require explicit declaration, rationale, scope, and expiry.

4. Add module templates and authoring guide.
- Acceptance: a contributor can scaffold a module from templates and pass validation.

## EPIC 2 - Activation and Routing

Goal: Support predictable hybrid activation.

Stories:

1. Add profile conventions (`base`, `azure`, `aws`, `multi-cloud`).
2. Add shared dispatch command contract (`/cloud-plan`, `/cloud-verify`, `/cloud-arch-review`).
3. Require explicit cloud target when multi-cloud context is active.

Acceptance:

- Mode status command reports active profile and target requirements.
- Routing behavior is deterministic with no implicit cloud switching.

## EPIC 3 - Enforcement Backbone

Goal: Enforce governance by checks instead of prose.

Stories:

1. Extend CI validation for module manifests and policy declarations.
2. Add local precommit checks for module policy and docs drift.
3. Add module readiness checks into `/repo-bootstrap-check`.

Acceptance:

- CI fails when module manifests are invalid.
- CI fails when docs are missing required module policy declarations.

Status:

- Complete: cloud policy requiredChecks enforcement added to repository validator.
- Complete: module policy checks reference added in [docs/module-policy-checks.md](module-policy-checks.md).
- Complete: multi-cloud regression fixtures and arbitration checks added in `tests/fixtures/multi-cloud/` and `scripts/ci/check_multi_cloud_regressions.py`.

## EPIC 4 - Azure Cloud-Platform Module MVP

Goal: Deliver first cloud module with strong platform controls.

Scope:

- Terraform-first IaC policy.
- Well-Architected pillar mapping.
- Security baseline: zero-trust, defense in depth, hub/spoke.
- Pipeline templates for GitHub Actions and Azure DevOps.

Acceptance:

- Module passes schema and governance checks.
- Example repository can run module checks and produce architecture evidence.

Status:

- Complete: Azure module manifest scaffolded under `.opencode/overlays/azure-platform/module.json`.
- Complete: Azure namespaced command templates added (`az-plan`, `az-verify`, `az-arch-review`).
- Complete: overlay pipeline placeholders added for GitHub Actions and Azure DevOps.

## EPIC 5 - AWS Cloud-Platform Module MVP

Goal: Deliver AWS equivalent without collisions.

Scope:

- Same module contract and dispatch interface as Azure.
- Terraform-first with controlled exceptions.
- AWS architecture/security baseline equivalent.
- Pipeline templates for GitHub Actions and Azure DevOps.

Acceptance:

- AWS module coexists with Azure module under explicit target mode.
- No command, agent, or policy naming conflicts.

Status:

- Complete: AWS module manifest scaffolded under `.opencode/overlays/aws-platform/module.json`.
- Complete: AWS namespaced command templates added (`aws-plan`, `aws-verify`, `aws-arch-review`, `aws-review`).
- Complete: overlay pipeline placeholders added for GitHub Actions and Azure DevOps.

## EPIC 6 - Coexistence and Conflict Management

Goal: Enable safe multi-module operation.

Stories:

1. Conflict matrix and precedence rules.
2. Explicit target policy and command arbitration.
3. Multi-cloud regression checks.

Acceptance:

- Multi-module profile behavior is deterministic.
- Validation catches conflicts before runtime.

Status:

- Complete: conflict and arbitration baseline documented in [docs/module-conflict-matrix.md](module-conflict-matrix.md).
- Complete: validator checks added for module command/agent namespace compliance and cross-module collisions.

## EPIC 7 - Generalization Kit

Goal: Help others add modules with low friction.

Stories:

1. Module starter pack and examples.
2. Authoring checklist and anti-patterns.
3. Migration guide for legacy overlays.

Acceptance:

- New contributor can add a module by following docs and templates only.

Status:

- Complete: contributor docs added ([docs/module-checklist.md](module-checklist.md), [docs/module-anti-patterns.md](module-anti-patterns.md), [docs/module-migration-guide.md](module-migration-guide.md)).
- Complete: template assets expanded with `templates/module/checklist.md` and `templates/module/migration.md`.
- Complete: validator enforces expanded template presence.

## Delivery Policy

Every story follows:

1. plan
2. build
3. test
4. iterate
5. verify
6. update docs
7. commit

## EPIC 8 - Local App Module

Goal: Support local frontend/API workflows with dockerized runnable samples.

Status:

- Complete: local-app module scaffold added under `.opencode/overlays/local-app/`.
- Complete: sample repos added under `samples/frontend-only/` and `samples/frontend-api/`.
- Complete: container policy baseline documented and enforced.

## EPIC 9 - Quality Automation And Security Baseline

Goal: Add stronger automated quality gates for command wiring, containers, samples, and secrets.

Status:

- Complete: command smoke checks in `scripts/ci/check_command_smoke.py`.
- Complete: container policy checks in `scripts/ci/check_container_policies.py`.
- Complete: sample app checks in `scripts/ci/check_sample_apps.py`.
- Complete: secrets baseline checks in `scripts/ci/check_secrets_baseline.py`.
- Complete: scorecard generation in `scripts/ci/generate_quality_scorecard.py` and workflow artifact upload.

## EPIC 10 - Release And Compatibility Governance

Goal: Make framework upgrades safer with explicit release/version and compatibility references.

Status:

- Complete: semantic version files added (`VERSION`, [CHANGELOG.md](../CHANGELOG.md)).
- Complete: compatibility matrix documented in [docs/compatibility-matrix.md](compatibility-matrix.md).
- Complete: release model documented in [docs/release-versioning.md](release-versioning.md).
