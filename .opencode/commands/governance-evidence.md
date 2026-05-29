---
description: Generate governance evidence, optionally using an installed framework pack.
agent: verifier
---
Generate governance evidence for this repository.

User input:

$ARGUMENTS

Execution rules:

- If `$ARGUMENTS` names a supported pack (`nl-sme-core`, `nl-enterprise-core`, `nl-healthcare-core`):
  - Ensure the pack is installed.
  - Generate governance evidence using that installed pack.
- If `$ARGUMENTS` does not name a pack:
  - Generate governance evidence with current default behavior.
- If a pack name is ambiguous, ask one concise clarification question.

Output format:

1. selected pack id (or `default`)
2. governance evidence output path
3. latest evidence output path
4. check summary
5. status: `ready` or `failed`