---
description: Recover the workspace to a stable state in balanced local mode.
agent: goal-executor-balanced
---
Stabilize the current workspace.

Primary objective:

- restore the tree to the healthiest realistically achievable state from the evidence available

Execution rules:

- inspect the current workspace and identify the highest-signal failures first
- form a short recovery plan
- prefer the smallest safe fixes that reduce breakage
- run focused verification after each meaningful change
- continue iterating until the workspace is stable or a real blocker remains
- if no explicit build or test commands exist, use the strongest available structural verification and say what is still unverified

Final response must include changed files, what was stabilized, what remains broken, what was verified, and any blocker.
