# Phase 2 Delivery Backlog

This document breaks Phase 2 into implementation-ready work packages.

Source roadmap:

- [docs/azure-audit-implementation-plan.md](azure-audit-implementation-plan.md)

## Phase 2 Objective

Implement secure customer onboarding that provisions or validates least-privilege read-only access for audit execution.

## Implementation Status (Current)

Completed implementation slices:

1. Onboarding input schema and validator with valid/invalid fixtures.
2. Automated onboarding provisioning script with dry-run and live execution modes.
3. Read-only verification script with deny-write posture enforcement via role policy.
4. Manual portal parity verifier and role-minimum checks.
5. Customer onboarding wizard and manual portal documentation set.
6. Identity safety controls documentation and secret baseline pattern expansion.
7. CI onboarding fixture checks and scorecard integration.

Current external dependency:

1. Live onboarding execution requires Azure owner-level access in target scope.

## Delivery Ownership Model

- Build execution owner: agentic build loop in this repository.
- Human role: customer/operator executes onboarding and audit runs with generated guidance and scripts.
- Verification owner: automated CI checks plus scripted runtime validation.

## Sprint Cadence Recommendation

- Sprint length: 2 weeks
- Total phase duration: 4 to 6 weeks
- Agent work lanes:
- lane A: onboarding automation and verification scripts
- lane B: manual portal guidance and parity validator
- lane C: identity safety controls and secrets/governance checks

## Epic 2.1 Work Packages: Automated Onboarding Wizard

### WP-2.1.1: Wizard Input Contract And Scope Validation

Scope:

1. Define onboarding input model (tenant, subscription or management group, principal naming).
2. Validate scope and permissions preconditions before provisioning.
3. Add clear failure modes for missing owner permissions.

Definition of done:

1. Invalid scope/permission inputs fail with actionable error messages.
2. Input contract is documented and test fixtures pass.

Deliverables:

- `schemas/onboarding-input.schema.json`
- `scripts/onboarding/validate_onboarding_input.py`
- `docs/onboarding-wizard.md`

Estimate: 2 to 3 days.

### WP-2.1.2: Read-Only Service Principal Provisioning

Scope:

1. Implement service principal creation flow.
2. Assign minimum required reader roles at chosen scope.
3. Emit onboarding artifact with principal metadata and assigned scope.

Definition of done:

1. Provisioning script completes successfully for subscription scope.
2. Provisioning artifact contains principal id, tenant id, scope, and role ids.

Deliverables:

- `scripts/onboarding/create_readonly_sp.py`
- `reports/onboarding/<run-id>/provisioning-result.json`

Estimate: 3 to 5 days.

### WP-2.1.3: Permission Verification And Deny-Write Probe

Scope:

1. Implement verification script for read capability.
2. Implement controlled write probe expected to fail.
3. Generate customer-facing onboarding confirmation report.

Definition of done:

1. Verification explicitly confirms read success.
2. Verification explicitly confirms write denial.

Deliverables:

- `scripts/onboarding/verify_readonly_sp.py`
- `reports/onboarding/<run-id>/verification-result.json`

Estimate: 2 to 3 days.

## Epic 2.2 Work Packages: Manual Portal Alternative

### WP-2.2.1: Portal Runbook And Customer Checklist

Scope:

1. Provide step-by-step Azure portal path for manual setup.
2. Provide role assignment matrix and required values.
3. Provide checklist for customer handoff and confirmation.

Definition of done:

1. Runbook is executable without CLI.
2. Checklist maps to verifier checks one-to-one.

Deliverables:

- `docs/onboarding-manual-portal.md`
- `docs/customer-onboarding-checklist.md`

Estimate: 2 days.

### WP-2.2.2: Manual Setup Parity Verifier

Scope:

1. Implement verification for manually created principal.
2. Compare permissions against automated onboarding baseline.
3. Output remediation guidance for parity gaps.

Definition of done:

1. Verifier returns pass/fail with gap reasons.
2. Output includes fix instructions for each failed control.

Deliverables:

- `scripts/onboarding/verify_manual_setup.py`

Estimate: 2 to 3 days.

## Epic 2.3 Work Packages: Identity Safety Controls

### WP-2.3.1: Secret Handling Guardrails

Scope:

1. Extend secret baseline checks for onboarding artifacts.
2. Ensure generated artifacts never include secret values.
3. Add redaction policy for logs and reports.

Definition of done:

1. CI fails on secret leakage in onboarding outputs.
2. Runtime logs redact sensitive fields.

Deliverables:

- updates to `scripts/ci/check_secrets_baseline.py`
- `docs/identity-safety-controls.md`

Estimate: 2 days.

### WP-2.3.2: Over-Permission Detection

Scope:

1. Add check for prohibited high-privilege role assignments.
2. Enforce minimal role set policy for audit principal.
3. Provide auto-generated remediation guidance.

Definition of done:

1. Onboarding verification fails on over-permissioned principal.
2. Failure output includes exact downgrade recommendation.

Deliverables:

- `scripts/onboarding/check_permission_minimums.py`
- updates to onboarding verification docs

Estimate: 2 to 3 days.

## Suggested Sprint Breakdown

### Sprint 1

1. WP-2.1.1 input and scope contract.
2. WP-2.1.2 service principal provisioning.
3. Start WP-2.1.3 verification and deny-write probe.

Sprint exit gate:

- automated provisioning path runs for at least one test subscription
- onboarding artifacts generated and validated

### Sprint 2

1. Complete WP-2.1.3 verification outputs.
2. WP-2.2.1 portal runbook and checklist.
3. WP-2.2.2 manual parity verifier.

Sprint exit gate:

- both automated and manual onboarding paths pass parity checks

### Sprint 3

1. WP-2.3.1 secret handling guardrails.
2. WP-2.3.2 over-permission detection.
3. integration hardening and docs sync.

Sprint exit gate:

- onboarding cannot complete with over-permissioned identity
- secrets baseline enforces onboarding artifact safety

## Verification Checklist

1. `python scripts/ci/validate_repo.py`
2. `python scripts/ci/check_secrets_baseline.py`
3. `python scripts/ci/check_onboarding_fixtures.py`
4. `python scripts/onboarding/verify_readonly_sp.py --help`
5. `python scripts/onboarding/verify_manual_setup.py --help`

## Phase 2 Exit Evidence Package

A Phase 2 completion package should include:

1. Automated onboarding transcript and verification report.
2. Manual portal onboarding guide and parity verification report.
3. Permission-minimums check results.
4. Secrets baseline proof for onboarding outputs.
