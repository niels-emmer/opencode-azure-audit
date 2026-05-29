# azure-audit

Local-first agentic project for secure Azure subscription audits aligned to Microsoft Well-Architected Framework guidance and Azure best practices.

## What This Project Is

This is a dedicated customer-audit project, not a generic framework bootstrap.

- Local runtime: OpenCode plus local models via Ollama.
- Live evidence: Azure APIs (Policy, Advisor, Resource metadata).
- Output: reproducible local audit artifacts and reports.

## Feasibility Summary

- Feasible: local execution with outbound access to Azure endpoints.
- Not feasible: strict offline or zero-egress audits of live subscriptions.
- Security posture: least-privilege read-only identity, Azure-only outbound traffic, no required external SaaS.

## Prerequisites

- OpenCode installed
- Ollama running locally
- Bun installed
- Azure CLI authenticated (`az login`) or equivalent managed identity context
- Git and Python 3 in shell

See [docs/setup.md](docs/setup.md).

## Start Here

1. Run onboarding checks:

```text
/onboarding-check
```

2. Set objective and scope:

```text
/goal prepare WAF-aligned Azure subscription audit workflow and evidence model
```

3. Validate repo quality:

```bash
python scripts/ci/validate_repo.py
python scripts/ci/check_multi_cloud_regressions.py
python scripts/ci/check_command_smoke.py
python scripts/ci/check_container_policies.py
python scripts/ci/check_sample_apps.py
python scripts/ci/check_secrets_baseline.py
python scripts/ci/generate_quality_scorecard.py
```

## Audit Operating Model

- Keep customer audit logic and artifacts in this repository.
- Use explicit scope per engagement (tenant, management group, subscription).
- Treat automated findings as evidence inputs, not final architectural truth.
- Keep sensitive customer data handling explicit and minimal.

See [docs/azure-audit-scope.md](docs/azure-audit-scope.md).

## Security Baseline

- Use least-privilege read-only role assignments by default.
- Never store secrets in prompts, docs, or committed files.
- Keep evidence outputs timestamped and traceable.
- Prefer deterministic scripts over ad-hoc interactive procedures.

## Seeded Baseline

This project was seeded from the opencode-local framework.

Included baseline assets:

- `opencode.json`, `opencode.max.json`, `opencode.balanced.json`
- `.opencode/` commands, agents, instructions, overlays
- governance and CI scripts under `scripts/`

## Plugin Baseline

- `opencode-shell-strategy`
- `opencode-notifier`
- `opencode-vibeguard`

Plugins load at OpenCode startup.

## Documentation

- [AGENTS.md](AGENTS.md)
- [docs/setup.md](docs/setup.md)
- [docs/workflow.md](docs/workflow.md)
- [docs/azure-audit-scope.md](docs/azure-audit-scope.md)
- [docs/module-azure-mvp.md](docs/module-azure-mvp.md)
- [docs/module-policy-checks.md](docs/module-policy-checks.md)
- [docs/security-secrets-baseline.md](docs/security-secrets-baseline.md)
