# Overlay Wiring Examples

These examples show how to wire each overlay into a downstream repository.

## Azure Platform

### Instructions

```json
{
  "instructions": [
    "AGENTS.md",
    ".opencode/instructions/base.md",
    ".opencode/instructions/goal-loop.md",
    ".opencode/overlays/azure-platform/instructions.md"
  ]
}
```

### Live files to copy

- `.opencode/overlays/azure-platform/agents/az-platform-architect.md` -> `.opencode/agents/az-platform-architect.md`
- `.opencode/overlays/azure-platform/commands/az-review.md` -> `.opencode/commands/az-review.md`

## AWS Platform

### Instructions

```json
{
  "instructions": [
    "AGENTS.md",
    ".opencode/instructions/base.md",
    ".opencode/instructions/goal-loop.md",
    ".opencode/overlays/aws-platform/instructions.md"
  ]
}
```

### Live files to copy

- `.opencode/overlays/aws-platform/agents/aws-platform-architect.md` -> `.opencode/agents/aws-platform-architect.md`
- `.opencode/overlays/aws-platform/commands/aws-review.md` -> `.opencode/commands/aws-review.md`

## Local App

### Instructions

```json
{
  "instructions": [
    "AGENTS.md",
    ".opencode/instructions/base.md",
    ".opencode/instructions/goal-loop.md",
    ".opencode/overlays/local-app/instructions.md"
  ]
}
```

### Live files to copy

- `.opencode/overlays/local-app/agents/app-local-builder.md` -> `.opencode/agents/app-local-builder.md`
- `.opencode/overlays/local-app/commands/app-plan.md` -> `.opencode/commands/app-plan.md`
- `.opencode/overlays/local-app/commands/app-verify.md` -> `.opencode/commands/app-verify.md`
- `.opencode/overlays/local-app/commands/app-dockerize.md` -> `.opencode/commands/app-dockerize.md`

## Frontend

### Instructions

```json
{
  "instructions": [
    "AGENTS.md",
    ".opencode/instructions/base.md",
    ".opencode/instructions/goal-loop.md",
    ".opencode/overlays/frontend/instructions.md"
  ]
}
```

### Live files to copy

- `.opencode/overlays/frontend/agents/frontend-builder.md` -> `.opencode/agents/frontend-builder.md`
- `.opencode/overlays/frontend/commands/frontend-polish.md` -> `.opencode/commands/frontend-polish.md`

## Backend

### Instructions

```json
{
  "instructions": [
    "AGENTS.md",
    ".opencode/instructions/base.md",
    ".opencode/instructions/goal-loop.md",
    ".opencode/overlays/backend/instructions.md"
  ]
}
```

### Live files to copy

- `.opencode/overlays/backend/agents/backend-builder.md` -> `.opencode/agents/backend-builder.md`
- `.opencode/overlays/backend/commands/backend-harden.md` -> `.opencode/commands/backend-harden.md`

## Notes

- Overlay directories are template packages, not live OpenCode load paths.
- The `instructions.md` files can be referenced directly.
- Agent and command templates must be copied into `.opencode/agents/` and `.opencode/commands/` in the consuming repository.
