# Overlays

## Purpose

Overlays are additive governance packages layered on top of the base local-first configuration.

They are stored in `.opencode/overlays/` as reusable instruction files and notes. They are not automatically loaded by OpenCode just because they exist. A downstream repo must explicitly reference the overlay files in `opencode.json` `instructions`, or merge their agent/command/config fragments by hand.

## Included Overlays

- `azure-platform`
- `aws-platform`
- `local-app`
- `frontend`
- `backend`

Each overlay ships as an additive package directory with:

- `instructions.md`
- `agents/` templates
- `commands/` templates
- `README.md`

These files are still not auto-loaded from the overlay directory. This keeps the base modular without pretending a richer package manager exists.

Cloud and local-app module overlays contain:

- a `README.md`
- at least one agent template
- at least one command template
- a `module.json` manifest
- dual pipeline placeholders for GitHub Actions and Azure DevOps

Frontend/backend overlays are additive instruction/template overlays and do not require module manifests.

## How To Apply An Overlay

Example: add the Azure platform overlay to another repo.

1. Copy the overlay instruction file into the target repo, or copy the whole overlay folder.
2. Add the overlay file path to the target repo's `opencode.json` `instructions` array.
3. Add any overlay-specific agents or commands only when they become necessary.
4. Copy selected agent and command templates into the target repo's live `.opencode/agents/` and `.opencode/commands/` directories.

Example `instructions` addition:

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

## Overlay Design Rules

- Keep overlays additive.
- Do not fork the base behavior unless the domain requires it.
- Prefer instruction overlays first.
- Add domain-specific agents and commands only when they have a clear repeated workflow.
- Keep overlay agents and commands as templates until a consuming repo installs them into live OpenCode directories.
