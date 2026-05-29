# Goal Loop Rules

- Treat `/goal` work as an ownership loop: understand the objective, inspect the repo, plan briefly, execute, verify, iterate, and stop only when complete or truly blocked.
- Convert the user goal into concrete acceptance criteria before editing. If the goal is underspecified but still actionable, make the smallest reasonable assumption and continue.
- Inspect existing files and configuration before making changes. Prefer the smallest correct change that moves the goal forward.
- Keep an explicit short task list and update it as the work progresses.
- After each meaningful change, run the narrowest available verification step. Prefer focused checks over broad expensive suites.
- If verification fails, diagnose the failure, adjust the implementation, and retry automatically. Do not stop at the first failure unless the blocker is external or ambiguous.
- Use helper subagents when they reduce context pressure or sharpen the work: explore for structure discovery, verifier for focused checks, reviewer for a final regression pass.
- Ask the user only when blocked by missing credentials, unavailable external systems, ambiguous product decisions, or a destructive/publishing action that should not be automated.
- Final responses must state: what changed, what was verified, residual risks, and the exact blocker if the goal is incomplete.
