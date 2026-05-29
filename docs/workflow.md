# Workflow

## Default Operating Mode

This repository is configured for high-autonomy, balanced local execution by default.

## Operating Contexts

### Framework maintainer context

Use this repository when changing reusable platform assets:

- `opencode*.json`
- `.opencode/agents/`, `.opencode/commands/`, `.opencode/instructions/`, `.opencode/overlays/`
- `docs/` and `scripts/ci/`

### Workload builder context

Build app/workload code in a separate target repository that consumes this framework.

- Copy base config and `.opencode/` from this repository.
- Activate only required overlays.
- Keep workload manifests/scripts/tests in the target repository.

### Tooling context (OpenCode and VS Code/Copilot)

You can maintain this framework using any editor workflow, including VS Code/Copilot.

- OpenCode commands are the canonical automated workflow documented in this repository.
- If using other tooling, still run the same validation commands before commit.

## Enforced Delivery Loop

For non-trivial changes in this repository, use this exact sequence:

1. plan
2. build
3. test
4. iterate
5. verify
6. update docs
7. commit

Documentation and agent requirements:

- Update [README.md](../README.md) and impacted files under `docs/` after every non-trivial change.
- Update and verify agent and command documentation under `.opencode/agents/` and `.opencode/commands/` when behavior changes.
- Run `python scripts/ci/validate_repo.py` before commit to mirror CI checks.
- Run `python scripts/ci/check_multi_cloud_regressions.py` for coexistence safety.
- Run `python scripts/ci/check_command_smoke.py` for command wiring safety.
- Run `python scripts/ci/check_container_policies.py` for container baseline safety.
- Run `python scripts/ci/check_sample_apps.py` for sample-runner integrity.
- Run `python scripts/ci/check_secrets_baseline.py` for secret leakage baseline checks.
- For module work, ensure changes align with [docs/module-contract.md](module-contract.md), [docs/module-authoring.md](module-authoring.md), [docs/module-activation.md](module-activation.md), and [docs/module-policy-checks.md](module-policy-checks.md).

Default characteristics:

- main model: `qwen2.5-coder:14b`
- small model: `qwen2.5-coder:7b`
- provider allowlist: `ollama` only
- sharing: disabled
- default agent: `goal-executor-balanced`

## Tools And Permissions

Use OpenCode tools guidance and permission rules together:

- Built-in tool behavior reference: `https://opencode.ai/docs/tools/`
- Permission model and matching rules: `https://opencode.ai/docs/permissions/`

Practical mapping in this repo:

- `edit` governs file modifications (`edit`, `write`, `apply_patch`).
- `bash` is broadly allowed, with explicit deny/ask overrides in `opencode.json` and `opencode.max.json`.
- `webfetch` is allowed for fixed URL retrieval; `websearch` is ask-only for discovery.

Repository-specific permission keys:

- Keys like `external_directory` and `doom_loop` are intentional local policy controls.
- Treat `opencode.json` and `opencode.max.json` as source of truth for active permission behavior.

## Main Commands

### `/goal`

Use for end-to-end ownership of an objective.

Expected loop:

1. inspect current state
2. derive acceptance criteria
3. create a short task list
4. implement incrementally
5. verify after meaningful changes
6. update docs after non-trivial changes
7. iterate until complete or blocked

### `/plan`

Use before non-trivial implementation to define acceptance criteria, tasks, risks, and verification strategy.

### `/test`

Use for focused testing and explicit evidence collection. If no explicit test commands exist, it should still return a clear verification matrix and gaps.

### `/docs-sync`

Use after non-trivial changes to synchronize [README.md](../README.md), affected `docs/` files, and relevant `.opencode/` documentation.

### `/precommit`

Use before commit to run final quality gates, including repository validation with `python scripts/ci/validate_repo.py`.

### `/mode-status`

Use to inspect active mode defaults, optional profiles, and command routing.

### `/mode-balanced-objective`

Use to force balanced execution for a specific objective.

### `/mode-quality-objective`

Use to force max-quality execution for a specific objective.

### `/cloud-plan`, `/cloud-verify`, `/cloud-arch-review`

Use shared cloud interface commands with explicit target (`azure` or `aws`) when cloud modules are active.

In multi-cloud contexts, cloud target is mandatory.

### `/agent-audit`

Use to detect drift between config, agent docs, command wiring, and user-facing docs.

### `/repo-bootstrap-check`

Use to verify this repository is ready for engineers cloning, updating, and extending the framework.

### `/onboarding-check`

Use to validate local workstation prerequisites and baseline repository readiness.

### `/platform-scorecard`

Use to generate the consolidated quality report at [reports/platform-quality-scorecard.md](../reports/platform-quality-scorecard.md).

### `/decision-log`

Use to append durable platform decisions to [docs/decision-log.md](decision-log.md).

### `/add-guidance`

Use to convert new policy or instruction text into repository-portable guidance by updating `AGENTS.md` and relevant files under `docs/`, then validating and publishing the change.

### `/verify`

Use for a focused check of the current workspace state or a named scope.

### `/stabilize`

Use when the goal is to get the tree back to the healthiest verifiable state after partial or failing work.

### `/goal-quality`

Use when you want the max-quality 30B goal loop on demand.

### `/stabilize-quality`

Use when you want the max-quality 30B stabilization loop on demand.

### `/handoff`

Use for a concise summary of outcome, evidence, risks, and next steps.

## Subagents

- `repo-explore`: read-only repo structure and source-of-truth inspection
- `verifier`: focused checks and failure diagnosis
- `reviewer`: regression and risk pass

## Autonomy Boundaries

The base config is permissive for normal local work, but it intentionally restricts high-risk actions.

Examples:

- `git push *`: denied
- `git commit *`: asks
- `rm -rf *`: denied
- `sudo *`: denied

This preserves unattended execution for normal development work without allowing silent publication or obviously destructive commands.
