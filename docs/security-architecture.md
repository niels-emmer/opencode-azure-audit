# Security Architecture

This document describes the security architecture for the Azure audit platform.

## System Boundaries

1. Local execution boundary:
- audit scripts execute on operator workstation
- outputs remain local by default under reports directories

2. Azure control plane boundary:
- read-only evidence collection via Azure APIs and Azure CLI
- no default remediation actions in customer subscriptions

3. Documentation and governance boundary:
- control evidence captured as machine-readable artifacts
- trust pack documents explain controls and verification paths

## Trust Boundaries

1. Operator workstation and local filesystem.
2. Azure tenant and subscription control plane.
3. Report consumers reviewing generated artifacts.

## Identity Model

1. Least-privilege service principal for audit operations.
2. Required baseline roles:
- Reader
- Resource Policy Reader
3. Prohibited high-privilege roles enforced by onboarding checks.

## Data Flow Security

1. Preflight checks validate auth and scope before live collection.
2. Evidence records include lineage metadata and payload hashes.
3. Run manifests include immutable integrity hash.
4. Findings reference evidence IDs to preserve traceability.
5. Governance evidence bundles aggregate control proof from CI/runtime checks.

See [docs/data-flow-diagram.md](data-flow-diagram.md).

## AI Safety Model

1. AI usage boundary:
- AI is used for analysis support, mapping support, and report synthesis support.
- AI is not used to autonomously apply changes in customer Azure environments.

2. Runtime containment:
- Local OpenCode plus local Ollama model path is the default execution model.
- Customer evidence artifacts remain local unless explicitly shared.

3. Decision control:
- Automated outputs are treated as evidence inputs.
- Human operators retain approval authority for interpretation and follow-up actions.

4. Integrity and auditability:
- Evidence, findings, and report manifests are hash-linked and verifiable.
- Governance evidence provides reproducible control checks for customer review.

## Outbound Network Posture

1. Azure endpoints required for evidence collection.
2. No required external SaaS for core audit execution.

## Control Mapping References

SOC 2-oriented control references:

1. CC6.1: secret handling baseline and leak checks.
2. CC6.2: least-privilege identity onboarding controls.
3. CC7.2: change integrity and evidence traceability controls.
4. CC8.1: release and automation correctness checks.

CIS Azure benchmark alignment examples:

1. identity and access management role minimization controls.
2. audit logging and evidence retention controls.
3. secure configuration validation controls.
