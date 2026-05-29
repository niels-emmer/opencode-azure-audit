---
description: Select, install, and apply a framework pack for governance outputs.
agent: goal-executor-balanced
---
Manage framework packs for this repository using OpenCode only.

User input:

$ARGUMENTS

Supported pack ids:

- `nl-sme-core`
- `nl-enterprise-core`
- `nl-healthcare-core`

Intent handling:

- If user asks to list choices, run the framework pack installer in list mode and return the available packs.
- If user asks to install or apply a specific pack, map the request to one supported pack id, install that pack, then generate governance evidence with the installed pack attached.
- If user gives an ambiguous request, ask one concise clarification question and wait.

Execution rules:

- Keep interaction OpenCode-native and do not ask the user to run terminal commands.
- Use repository scripts as internal implementation detail.
- Return exact output paths and status.

Output format:

1. action taken (`list`, `install+apply`, or `clarification-required`)
2. selected pack id (if any)
3. frameworks included (if any)
4. output artifacts produced
5. status: `ready` or `failed`