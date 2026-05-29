---
description: Add repo-portable guidance to AGENTS/docs and publish it.
agent: goal-executor-balanced
---
Add the following guidance as repository-portable policy:

$ARGUMENTS

Execution requirements:

- Update `AGENTS.md` and the most relevant user-facing docs under `docs/`.
- Keep guidance concise, executable, and aligned with existing repository style.
- Prefer the smallest set of documentation edits needed.
- Treat committed files as the source of truth; do not rely only on transient memory.
- Run repository validation after edits: `python scripts/ci/validate_repo.py`.
- If validation passes, commit with a clear message and push to `origin/main`.

Final response must include:

1. Files updated.
2. Validation result.
3. Commit hash and push status.