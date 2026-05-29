# Composition Example

This example shows how a downstream repository can compose the base layer with a domain overlay.

## Example Target Repo Layout

```text
my-service/
  AGENTS.md
  opencode.json
  .opencode/
    instructions/
      base.md
      goal-loop.md
    overlays/
      backend/
        instructions.md
        agents/
          backend-builder.md
        commands/
          backend-harden.md
    agents/
      goal-executor.md
      verifier.md
      reviewer.md
      backend-builder.md
    commands/
      goal.md
      verify.md
      handoff.md
      stabilize.md
      backend-harden.md
```

## Example `opencode.json`

```json
{
  "$schema": "https://opencode.ai/config.json",
  "model": "ollama/qwen2.5-coder:14b",
  "small_model": "ollama/qwen2.5-coder:7b",
  "default_agent": "goal-executor",
  "instructions": [
    "AGENTS.md",
    ".opencode/instructions/base.md",
    ".opencode/instructions/goal-loop.md",
    ".opencode/overlays/backend/instructions.md"
  ]
}
```

## Notes

- The overlay instruction file is referenced directly.
- The overlay agent and command templates are copied into `.opencode/agents/` and `.opencode/commands/` so OpenCode can load them.
- Downstream repos should replace base assumptions with real manifests, scripts, and verification commands as soon as those exist.
