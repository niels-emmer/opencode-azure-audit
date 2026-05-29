---
description: Shared cloud planning interface with explicit target routing.
agent: goal-executor-balanced
---
Create a cloud implementation plan.

Target cloud (required in multi-cloud contexts): `$1`
Objective: `$ARGUMENTS`

Routing policy:

- If target is `azure`, produce a plan aligned to Azure module governance.
- If target is `aws`, produce a plan aligned to AWS module governance.
- If target is missing or ambiguous, request explicit target before proceeding.

Output:

1. Target cloud.
2. Acceptance criteria.
3. Ordered tasks.
4. Verification strategy.
5. Risks and assumptions.
