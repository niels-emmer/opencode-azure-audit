# Decision Log

This file records durable, non-trivial platform decisions for this repository.

Use this format for new entries:

## YYYY-MM-DD - Short title

- Context:
- Decision:
- Rationale:
- Impact:
- Follow-up:

## 2026-05-29 - Balanced mode as default

- Context: Max-quality default caused frequent slowdowns and model release friction on the target workstation.
- Decision: Set `opencode.json` to balanced defaults and move max-quality profile to `opencode.max.json`.
- Rationale: Keep day-to-day orchestration usable while preserving an explicit quality-on-demand path.
- Impact: Standard `/goal` path runs balanced by default; max-quality remains available through `/goal-quality`, `/stabilize-quality`, and `OPENCODE_CONFIG=./opencode.max.json`.
- Follow-up: Continue tuning balanced limits and command ergonomics based on measured usage.

## 2026-05-29 - Module platform contract and activation model

- Context: The base platform needed a reusable pattern for adding cloud modules (Azure, AWS) without conflicts.
- Decision: Adopt hybrid activation (profiles + command routing), Terraform-first governance with explicit exceptions, and dual pipeline targets (GitHub Actions and Azure DevOps).
- Rationale: Hybrid activation preserves predictable defaults while allowing explicit execution targeting in multi-cloud contexts.
- Impact: EPIC 1 assets were added ([docs/module-roadmap.md](module-roadmap.md), [docs/module-contract.md](module-contract.md), [docs/module-authoring.md](module-authoring.md), `schemas/module-manifest.schema.json`, and `templates/module/`), and CI validation now checks module manifests.
- Follow-up: Implement EPIC 2 routing layer and begin Azure module MVP on top of the contract.

## 2026-05-29 - Azure and AWS module MVP scaffolds

- Context: EPIC 4 and EPIC 5 required practical cloud module examples that adhere to the contract and enforcement checks.
- Decision: Add module manifests and overlay scaffolds for Azure and AWS under `.opencode/overlays/`, including namespaced commands, architecture-review templates, and dual pipeline placeholders.
- Rationale: Concrete module skeletons validate the contract path and provide a repeatable starting point for downstream repositories.
- Impact: Cloud modules now include explicit activation and governance declarations and can be validated in CI with required check profiles.
- Follow-up: Add coexistence conflict matrix and command arbitration tests for EPIC 6.

## 2026-05-29 - Coexistence and collision guardrails for multi-cloud modules

- Context: With both Azure and AWS module scaffolds present, we needed deterministic coexistence behavior and hard collision prevention.
- Decision: Add validator guardrails for namespaced module commands/agents, cross-module command/agent collisions, and cloud activation target requirements.
- Rationale: Enforcement at validation time prevents runtime ambiguity and hidden command/agent conflicts.
- Impact: Module overlays now fail validation if namespacing or arbitration prerequisites are violated.
- Follow-up: Add explicit multi-cloud regression examples and command routing tests in EPIC 6 continuation.

## 2026-05-29 - Module generalization kit for external contributors

- Context: New module contributors needed low-friction, repeatable guidance beyond schema and isolated examples.
- Decision: Add checklist, anti-pattern, and migration docs plus template-level checklist/migration artifacts, and enforce their presence in validator checks.
- Rationale: Contributor success should rely on explicit guardrails and repeatable migration steps rather than tribal knowledge.
- Impact: Module onboarding now has a complete documentation path from scaffold to migration and validation.
- Follow-up: Add worked examples that show a full legacy-to-module migration in a downstream sample repository.

## 2026-05-29 - Multi-cloud regression fixtures and CI arbitration checks

- Context: Coexistence rules were documented and partially enforced, but lacked executable regression fixtures.
- Decision: Add `tests/fixtures/multi-cloud/` and `scripts/ci/check_multi_cloud_regressions.py`, then run the suite in repository CI.
- Rationale: Fixtures provide durable guardrails for collision and arbitration behavior and prevent silent regressions.
- Impact: CI now verifies cloud command arbitration language and expected failures for invalid manifest/overlay patterns.
- Follow-up: Expand fixtures with additional negative cases for future module types.

## 2026-05-29 - Real Terraform and policy-as-code pipeline template stages

- Context: Azure/AWS module pipeline templates still contained TODO placeholders for core enforcement stages.
- Decision: Replace placeholders with executable Terraform fmt/validate/plan, tfsec scanning, and Conftest policy checks for both GitHub Actions and Azure DevOps templates.
- Rationale: Cloud modules require real baseline controls to be credible and reusable in downstream repositories.
- Impact: Template pipelines now perform concrete IaC and policy checks, with policy baselines under each cloud overlay.
- Follow-up: Add apply/deploy stages with secure approvals and environment protection policies in consuming repos.

## 2026-05-29 - Local-app module and dockerized sample references

- Context: The platform needed a first-class local vibe-coding path for frontend/API projects.
- Decision: Add a generic `local-app-platform` module with namespaced commands, local-app pipelines, and runnable dockerized sample projects.
- Rationale: Local app development should be as reusable and governed as cloud module workflows.
- Impact: Repositories can now apply a dedicated local-app module and use sample scaffolds as golden references.
- Follow-up: Add richer language/framework variants for sample apps.

## 2026-05-29 - Expanded quality automation and security baseline checks

- Context: Existing checks covered module contracts but not command drift, container hygiene, sample app integrity, or basic secret leakage.
- Decision: Add command smoke checks, container policy checks, sample app checks, and secrets baseline checks, then wire all into CI.
- Rationale: Fast, automated gates reduce regressions and improve public-repo robustness.
- Impact: Repository hygiene workflow now produces stronger pass/fail evidence and generates a quality scorecard artifact.
- Follow-up: Tune false-positive handling for secrets baseline as the repo grows.

## 2026-05-29 - Release/versioning and compatibility governance baseline

- Context: Framework consumers needed explicit upgrade and compatibility expectations.
- Decision: Introduce semantic version files (`VERSION`, [CHANGELOG.md](../CHANGELOG.md)) plus compatibility and release process docs.
- Rationale: Clear release semantics reduce downstream integration risk.
- Impact: Platform updates are now documented with version intent and environment compatibility references.
- Follow-up: Formalize release tagging conventions when publishing public releases.
