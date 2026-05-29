---
description: Execute a goal end-to-end in balanced local mode.
agent: goal-executor-balanced
---
Take ownership of the following objective and keep working until it is complete or a real blocker requires user input.

Goal:

$ARGUMENTS

Execution rules:

- Convert the goal into concrete acceptance criteria.
- Inspect the repository and existing configuration before editing.
- Keep a short task list.
- Implement incrementally.
- After each meaningful change, run the narrowest useful verification.
- If a verification step fails, diagnose it and continue iterating automatically.
- Use helper subagents when helpful for exploration, verification, or final review.
- Stop only when the objective is complete or a true blocker remains.

Final response must include changed files, verification performed, residual risks, and any blocker.
