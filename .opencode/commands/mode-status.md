---
description: Report active mode, available mode profiles, and command routing.
agent: repo-explore
---
Inspect this repository and report mode configuration status.

Rules:

- Read `opencode.json`, `opencode.max.json`, and key command files under `.opencode/commands/`.
- Do not edit files.
- Distinguish verified facts from assumptions.

Output:

1. Active default mode and model.
2. Available optional mode(s) and launch commands.
3. Which commands route to balanced vs max-quality agents.
4. Any mode/config/documentation drift found.
