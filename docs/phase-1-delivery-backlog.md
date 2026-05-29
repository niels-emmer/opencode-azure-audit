# Phase 1 Delivery Backlog

This document breaks Phase 1 into implementation-ready work packages.

Source roadmap:

- [docs/azure-audit-implementation-plan.md](azure-audit-implementation-plan.md)

## Phase 1 Objective

Build a traceable evidence foundation where every finding is provably linked to the collection command, model/tool call context, and immutable run artifacts.

## Implementation Status (Current)

Completed implementation slices:

1. Evidence and finding schemas with positive/negative fixtures.
2. Deterministic trace and run-manifest utilities.
3. Policy, advisor, and resource collectors with trace emission.
4. Run orchestration with fixture mode and live-mode preflight.
5. Replay and run-diff tooling.
6. Finding generation from WAF mapping rules.
7. CI checks for schema fixtures and traceability integrity.

Current external dependency:

1. Live Azure data collection requires valid Azure CLI authentication and read scope to target subscription.

## Delivery Ownership Model

- Build execution owner: agentic build loop in this repository.
- Human role: run onboarding and audit workflows with produced scripts and documentation.
- Verification owner: automated CI checks and deterministic runtime verifiers.

## Sprint Cadence Recommendation

- Sprint length: 2 weeks
- Total phase duration: 6 to 8 weeks
- Agent work lanes:
- lane A: evidence schemas and trace engine
- lane B: collection wrappers and replay tooling
- lane C: WAF mapping and CI enforcement

## Epic 1.1 Work Packages: Traceability Ledger

### WP-1.1.1: Evidence And Finding Schemas

Scope:

1. Define JSON schema for evidence record.
2. Define JSON schema for finding record with required evidence references.
3. Add schema versioning and compatibility metadata.

Definition of done:

1. Schemas validate positive and negative fixture sets.
2. Required lineage fields are enforced.
3. Version fields are mandatory.

Deliverables:

- `schemas/evidence-record.schema.json`
- `schemas/finding-record.schema.json`
- `tests/fixtures/evidence/`
- `tests/fixtures/findings/`

Estimate: 3 to 4 days.

### WP-1.1.2: Lineage Envelope And Run Manifests

Scope:

1. Implement evidence ID strategy (`ev_<run>_<seq>_<hash-prefix>`).
2. Implement run manifest format with immutable metadata.
3. Add hash computation for command payload and raw response body.

Definition of done:

1. Run manifest includes deterministic evidence list.
2. Integrity validator catches manifest/evidence mismatch.

Deliverables:

- `scripts/audit/trace.py`
- `scripts/audit/manifest.py`
- `docs/evidence-traceability.md`

Estimate: 4 to 5 days.

### WP-1.1.3: Trace Emission Integration

Scope:

1. Wrap existing collection command paths with trace emission hooks.
2. Ensure each collection writes lineage envelope and evidence payload.
3. Add failure-safe behavior to preserve partial trace with error state.

Definition of done:

1. No collection path can produce untracked evidence.
2. Failures remain auditable with error context.

Deliverables:

- updates in `scripts/audit/collect_*.py`
- `reports/runs/<run-id>/` structure

Estimate: 3 to 4 days.

## Epic 1.2 Work Packages: Reproducible Collection

### WP-1.2.1: Deterministic Azure Collector Contracts

Scope:

1. Define collector interface (`collect(scope, context) -> evidence[]`).
2. Normalize field ordering and timestamp policy.
3. Add canonical serialization before hashing.

Definition of done:

1. Same inputs produce stable hash envelope unless source data changes.
2. Contract tests pass for all collectors.

Deliverables:

- `scripts/audit/collect_policy.py`
- `scripts/audit/collect_advisor.py`
- `scripts/audit/collect_resources.py`
- `docs/evidence-collection.md`

Estimate: 4 to 6 days.

### WP-1.2.2: Replay And Run Diff Tooling

Scope:

1. Implement replay command for prior run manifests.
2. Implement semantic diff for evidence and findings.
3. Generate drift summary by WAF category.

Definition of done:

1. Replay output references original run id.
2. Diff output classifies additive, removed, and changed findings.

Deliverables:

- `scripts/audit/replay_run.py`
- `scripts/audit/diff_runs.py`
- `docs/run-replay-and-diff.md`

Estimate: 3 to 4 days.

## Epic 1.3 Work Packages: WAF Mapping Contract

### WP-1.3.1: Mapping Schema And Rules

Scope:

1. Define mapping schema from evidence types to WAF pillars.
2. Add rationale and confidence fields.
3. Add severity normalization policy.

Definition of done:

1. Mapping schema validates sample mapping sets.
2. Unsupported evidence type fails validation.

Deliverables:

- `schemas/waf-mapping.schema.json`
- `docs/waf-mapping-contract.md`

Estimate: 2 to 3 days.

### WP-1.3.2: Finding Generation Guardrails

Scope:

1. Enforce no-orphan-findings rule.
2. Enforce no-unreferenced-evidence rule for final reports.
3. Add CI checks for traceability completeness.

Definition of done:

1. CI fails if findings lack evidence references.
2. CI fails if evidence in report package is never referenced.

Deliverables:

- `scripts/ci/check_traceability_integrity.py`
- updates to `scripts/ci/validate_repo.py`

Estimate: 2 to 3 days.

## Suggested Sprint Breakdown

### Sprint 1

1. WP-1.1.1 Evidence and finding schemas.
2. WP-1.1.2 Lineage envelope and manifests (partial complete).
3. Start WP-1.2.1 collector contract skeleton.

Sprint exit gate:

- schema fixtures pass
- lineage envelope implemented and documented

### Sprint 2

1. Complete WP-1.2.1 deterministic collectors.
2. Complete WP-1.1.3 trace emission integration.
3. Implement WP-1.2.2 replay and diff tooling.

Sprint exit gate:

- two baseline collectors produce deterministic manifests
- replay and diff commands usable for one sample scope

### Sprint 3

1. WP-1.3.1 mapping schema and rationale policy.
2. WP-1.3.2 guardrails and CI enforcement.
3. Final integration hardening and docs sync.

Sprint exit gate:

- no orphan findings in generated sample report
- traceability integrity check integrated in CI

## Risk Register (Phase 1)

1. Azure API payload instability may reduce deterministic hashing.
Mitigation: canonical transformation layer and explicit ignored fields.

2. Collector diversity may fragment trace formats.
Mitigation: strict collector interface contract and shared trace utilities.

3. Increased artifact volume may impact local performance.
Mitigation: archive policy and compressed run bundles.

## Verification Checklist

1. `python scripts/ci/validate_repo.py`
2. `python scripts/ci/check_command_smoke.py`
3. `python scripts/ci/check_secrets_baseline.py`
4. `python scripts/ci/check_traceability_schema_fixtures.py`
5. `python scripts/ci/check_traceability_integrity.py`

## Phase 1 Exit Evidence Package

A Phase 1 completion package should include:

1. At least one full audit run with trace-linked findings.
2. Replay output against a prior run.
3. Drift diff report from two sample runs.
4. CI proof showing traceability integrity enforcement.
