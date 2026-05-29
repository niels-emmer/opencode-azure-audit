# Base Layer Rules

- This repository is the reusable base layer for local-first OpenCode usage. Prefer changes to `opencode.json`, `.opencode/`, and compact governance docs over app scaffolding.
- Default to local Ollama-backed operation. Do not introduce cloud providers, cloud-only assumptions, or hosted dependencies unless the user asks for them.
- Optimize for a MacBook M4 Pro with 24 GB unified memory. Favor one high-capability orchestration model and one smaller fast model over many loaded models.
- Keep the base layer generic and reusable. Put domain-specific behavior in additive overlays instead of baking it into the base configuration.
- Treat repo-local config and instruction files as the source of truth. If docs and config diverge, follow config and then fix the docs.
- Do not invent build, lint, test, or package-manager commands when the repo does not define them.
- When creating structure, prefer executable OpenCode artifacts first: `opencode.json`, agents, commands, instructions, skills, permissions.
- Keep outputs compact. Favor precise summaries, focused verification, and explicit blockers over long status narration.
