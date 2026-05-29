# Azure Platform Overlay

This overlay packages Azure-specific governance as additive instructions plus reusable agent and command templates.

Module manifest:

- `module.json` defines activation, dependencies, conflicts, policy checks, and exception process.

Contents in this folder are not auto-loaded by OpenCode from this location. To use them in another repo:

1. Add `instructions.md` to that repo's `instructions` list.
2. Copy any desired files from `agents/` into the target repo's `.opencode/agents/`.
3. Copy any desired files from `commands/` into the target repo's `.opencode/commands/`.

Pipeline templates:

- `pipelines/github-actions/`
- `pipelines/azure-devops/`

These templates are placeholders and must be completed per target repository deployment process.
