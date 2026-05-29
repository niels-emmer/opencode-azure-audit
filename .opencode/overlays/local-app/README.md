# Local App Overlay

This overlay packages local application delivery guidance for frontend/API projects that are containerized and run with Docker Compose.

Module manifest:

- `module.json` defines activation, dependencies, conflicts, and local-app quality checks.

Contents in this folder are not auto-loaded by OpenCode from this location. To use them in another repo:

1. Add `instructions.md` to that repo's `instructions` list.
2. Copy any desired files from `agents/` into the target repo's `.opencode/agents/`.
3. Copy any desired files from `commands/` into the target repo's `.opencode/commands/`.

Pipeline templates:

- `pipelines/github-actions/`
- `pipelines/azure-devops/`

Policy baseline:

- `policy/` contains baseline expectations for containerized local app projects.
