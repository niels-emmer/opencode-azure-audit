# Module Authoring Guide

Use this guide to add new modules to the platform.

## Directory Convention

Place module assets under `.opencode/overlays/<module-id>/`.

Expected structure:

- `module.json`
- [templates/module/README.md](../templates/module/README.md)
- [templates/module/instructions.md](../templates/module/instructions.md)
- `agents/`
- `commands/`
- `pipelines/github-actions/`
- `pipelines/azure-devops/`

Shared cloud command compatibility:

- Implement cloud-specific command handlers that can be routed from shared commands (`/cloud-plan`, `/cloud-verify`, `/cloud-arch-review`).
- Ensure explicit target handling (`azure` or `aws`) when multi-cloud profiles are active.

## Steps

1. Copy files from `templates/module/`.
2. Fill `module.json` fields and governance declarations.
3. Implement namespaced commands and agents.
4. Add pipeline templates for GitHub Actions and Azure DevOps.
5. Map controls to Well-Architected pillars.
6. Run `python scripts/ci/validate_repo.py`.
7. Update [README.md](../README.md), `docs/`, and [docs/decision-log.md](decision-log.md).

Use these supporting docs while authoring:

- [docs/module-checklist.md](module-checklist.md)
- [docs/module-anti-patterns.md](module-anti-patterns.md)
- [docs/module-migration-guide.md](module-migration-guide.md)

## Definition Of Done

- Manifest passes schema validation.
- No command/agent naming collisions.
- Explicit conflict and dependency declarations included.
- Exception policy declarations are complete when used.
- Docs and decision log updated.
