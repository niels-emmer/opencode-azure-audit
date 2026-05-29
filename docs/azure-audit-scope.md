# Azure Audit Scope

## Objective

Create a secure, repeatable audit workflow for customer Azure subscriptions using local-first agentic execution and Azure-native evidence sources.

Execution roadmap:

- [docs/azure-audit-implementation-plan.md](azure-audit-implementation-plan.md)

## In Scope

- subscription and management group posture discovery
- evidence collection from Azure Policy assignments and compliance state
- evidence collection from Azure Advisor recommendations
- mapping findings to WAF-aligned categories (reliability, security, cost, operational excellence, performance)
- generation of auditable local artifacts and reports

## Out of Scope

- strict offline posture assessment of live subscriptions
- automatic remediation in customer subscriptions by default
- storing secrets or sensitive customer content in repository history

## Security Model

- use least-privilege read-only identity by default
- prefer scoped access per engagement
- keep outbound calls limited to Azure endpoints required for evidence retrieval
- keep findings and exports local unless explicitly approved for sharing

## Delivery Model

1. Define customer scope (tenant, management group, subscriptions).
2. Collect baseline evidence.
3. Normalize and map findings to WAF themes.
4. Add engineering interpretation and risk ranking.
5. Publish report package and next-step remediation plan.

## Validation Baseline

Use `/prepare` for operator readiness and `/precommit` for maintainer validation before publishing changes.
