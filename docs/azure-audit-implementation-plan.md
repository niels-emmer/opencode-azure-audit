# Azure Audit Implementation Plan

This plan turns the project objective into a phased execution roadmap for building a customer-trustworthy Azure audit platform.

## Delivery Ownership Model

- Build execution owner: agentic execution in this repository.
- Human role: run onboarding and audit workflows using delivered scripts and guidance.
- Trust requirement: all customer-visible results are trace-linked to deterministic evidence artifacts.

## Planning Inputs Confirmed

- All audit results must be traceable to the exact call/model/command used to obtain evidence.
- An onboarding wizard must support a customer owner creating a least-privilege read-only service principal, including verification output.
- A manual onboarding alternative must exist for customers who prefer Azure portal setup.
- Security documentation and governance proof artifacts must be sufficient to establish customer trust.

## Assumptions Used (Until Replaced By Decision Log)

- Tenant strategy: single-tenant onboarding first, with multi-tenant-ready data model.
- Trust framework baseline: SOC 2-oriented controls, with explicit references to CIS Azure Benchmark controls where relevant.
- Delivery format: human-readable report package plus machine-readable evidence manifest.
- Identity strategy: service principal first; managed identity path in phase 3.

## Phase 1: Evidence Traceability Foundation

Goal: Every audit assertion is linked to immutable evidence lineage.

Execution backlog:

- [docs/phase-1-delivery-backlog.md](phase-1-delivery-backlog.md)

### Epic 1.1: End-To-End Traceability Ledger

Scope:

1. Define a canonical evidence record schema and finding reference schema.
2. Capture execution lineage metadata per evidence record:
- command identity
- model/provider identity
- prompt hash or command payload hash
- tool and parameter envelope
- raw response hash
- timestamp and run id
3. Persist append-only run artifacts with deterministic evidence IDs.
4. Enforce integrity checks (hash validation and immutable run manifests).

Acceptance criteria:

1. Every finding contains at least one evidence ID.
2. Every evidence ID resolves to full execution lineage.
3. Integrity checks detect any evidence tampering.

Primary deliverables:

- `schemas/evidence-record.schema.json`
- `schemas/finding-record.schema.json`
- `docs/evidence-traceability.md`
- `scripts/audit/` collection wrappers with trace emission

### Epic 1.2: Reproducible Evidence Collection Engine

Scope:

1. Standardize Azure evidence collection wrappers with structured outputs.
2. Add run manifest generation with deterministic ordering and stable keys.
3. Implement replay and run-diff checks for comparison and drift visibility.

Acceptance criteria:

1. Re-running the same scope produces trace-comparable manifests.
2. Differences between runs are explicit and attributable.

Primary deliverables:

- `scripts/audit/collect_*.py` wrappers
- `scripts/audit/replay_run.py`
- `scripts/audit/diff_runs.py`
- `docs/evidence-collection.md`

### Epic 1.3: WAF Mapping And Finding Contract

Scope:

1. Build a mapping contract from raw evidence to WAF pillars.
2. Require machine-readable rationale per finding.
3. Enforce no orphan findings and no unreferenced evidence.

Acceptance criteria:

1. Findings cannot be produced without evidence references.
2. Rationale and severity are traceable and explainable.

Primary deliverables:

- `docs/waf-mapping-contract.md`
- `schemas/waf-mapping.schema.json`
- verification checks in `scripts/ci/`

## Phase 2: Customer Onboarding And Secure Access Automation

Goal: Make secure, least-privilege onboarding easy and verifiable.

Execution backlog:

- [docs/phase-2-delivery-backlog.md](phase-2-delivery-backlog.md)

### Epic 2.1: Automated Onboarding Wizard (Owner Path)

Scope:

1. Build wizard flow to gather tenant/subscription scope and desired naming.
2. Create read-only service principal using least-privilege role assignments.
3. Verify assigned permissions with a post-provision validation step.
4. Emit onboarding confirmation artifact for customer records.

Acceptance criteria:

1. Wizard can provision read-only principal scoped to selected subscription or management group.
2. Verification confirms read access and rejects write operations.
3. Customer receives a clear onboarding result package.

Primary deliverables:

- `docs/onboarding-wizard.md`
- `scripts/onboarding/create_readonly_sp.py`
- `scripts/onboarding/verify_readonly_sp.py`
- `reports/onboarding/` artifacts

### Epic 2.2: Manual Portal Alternative

Scope:

1. Provide a portal-first onboarding playbook for customers not using automation.
2. Include role assignment templates and validation checklist.
3. Add verifier to validate manually-created service principal parity.

Acceptance criteria:

1. Customer can complete setup entirely in Azure portal.
2. Automated verifier confirms manual setup meets minimum requirements.

Primary deliverables:

- `docs/onboarding-manual-portal.md`
- `docs/customer-onboarding-checklist.md`
- `scripts/onboarding/verify_manual_setup.py`

### Epic 2.3: Credential And Identity Safety Controls

Scope:

1. Enforce no secret persistence in repository files and generated artifacts.
2. Add pre-run checks for incomplete identity scope or over-permissive assignment.
3. Add clear remediation guidance for onboarding failures.

Acceptance criteria:

1. Secrets checks fail fast for onboarding and audit artifacts.
2. Onboarding completion requires passing identity safety checks.

Primary deliverables:

- updates to `scripts/ci/check_secrets_baseline.py`
- `docs/identity-safety-controls.md`

## Phase 3: Trust, Governance Proof, And Enterprise Readiness

Goal: Provide customer-consumable trust materials with objective control evidence.

Execution backlog:

- [docs/phase-3-delivery-backlog.md](phase-3-delivery-backlog.md)

### Epic 3.1: Security And Governance Trust Pack

Scope:

1. Publish security architecture and data-flow documentation.
2. Publish governance model (ownership, approvals, change control).
3. Publish data retention and customer evidence handling policy.

Acceptance criteria:

1. Trust pack explains security controls without source-code dependency.
2. Each governance claim links to a technical check or procedural control.

Primary deliverables:

- `docs/security-architecture.md`
- `docs/governance-model.md`
- `docs/data-retention-and-handling.md`

### Epic 3.2: Control Evidence Automation

Scope:

1. Generate machine-readable control evidence bundles from CI and runtime checks.
2. Publish governance scorecard snapshots with versioned provenance.
3. Link control evidence to release and audit run IDs.

Acceptance criteria:

1. Governance proof bundle is generated per release and per audit run.
2. Control assertions are evidence-backed and reproducible.

Primary deliverables:

- `reports/governance/` bundles
- `scripts/ci/generate_governance_evidence.py`
- `docs/governance-evidence.md`

### Epic 3.3: Report Provenance And Integrity

Scope:

1. Add signed report manifests and provenance sections.
2. Include methodology/version metadata in report packages.
3. Add report verification instructions for customer reviewers.

Acceptance criteria:

1. Customer can verify report authenticity and origin metadata.
2. Report claims resolve to evidence lineage and signed manifests.

Primary deliverables:

- `docs/report-provenance.md`
- signed manifest generation scripts under `scripts/audit/`
- report templates updated with provenance section

## Cross-Phase Engineering Standards

1. Least privilege by default for all Azure identity operations.
2. Traceability by default for all evidence collection and finding generation.
3. Deterministic and versioned schemas for evidence and findings.
4. Explainability requirements for all customer-visible findings.

## Dependencies And Sequence

1. Epic 1.1 is the hard prerequisite for all customer-trust objectives.
2. Epics 1.2 and 1.3 should complete before broad customer onboarding rollout.
3. Epic 2.1 and 2.2 can run in parallel once traceability schema is stable.
4. Epic 3.1 starts early as living documentation, while 3.2 and 3.3 mature as automation lands.

## Verification Matrix By Phase

Phase 1 verification:

- schema validation passes for evidence and finding records
- replay and diff checks are deterministic
- no orphan findings in generated reports
- traceability integrity checks pass for run artifacts and finding references

Phase 2 verification:

- onboarding wizard creates minimum required principal and scope
- manual path verifier reaches parity with automated path
- identity and secrets safety checks pass
- onboarding fixture checks pass in CI and scorecard generation

Phase 3 verification:

- trust pack docs are complete and linked from onboarding/report docs
- governance evidence bundle generation passes in CI
- report provenance and integrity verification succeeds
- report provenance fixture checks pass in CI and scorecard pipeline

## Exit Criteria For 3-Phase Plan

1. Customers can onboard safely with either wizard or manual portal path.
2. Audit findings are evidence-linked and reproducible.
3. Security and governance claims are supported by inspectable proof artifacts.
4. Final report packages include provenance and integrity metadata.
