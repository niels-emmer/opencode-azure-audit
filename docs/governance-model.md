# Governance Model

This document defines operational governance for audit delivery artifacts and controls.

## Roles And Ownership

1. Platform maintainer:
- maintains scripts, schemas, and CI control checks
- approves methodology and control mapping changes

2. Audit operator:
- runs onboarding and audit workflows
- validates customer scope and consent before execution

3. Customer reviewer:
- reviews report outputs and governance evidence
- validates provenance and integrity artifacts

## Approval Paths

1. Non-trivial behavior changes require:
- plan
- build
- test
- iterate
- verify
- docs update
- commit

2. Identity and privilege model changes require explicit review in onboarding docs and control checks.

## Verification Sources

Primary verification sources:

1. [scripts/ci/validate_repo.py](../scripts/ci/validate_repo.py)
2. [scripts/ci/generate_quality_scorecard.py](../scripts/ci/generate_quality_scorecard.py)
3. [scripts/ci/generate_governance_evidence.py](../scripts/ci/generate_governance_evidence.py)
4. [scripts/ci/check_traceability_integrity.py](../scripts/ci/check_traceability_integrity.py)
5. [scripts/ci/check_onboarding_fixtures.py](../scripts/ci/check_onboarding_fixtures.py)

## Change Governance

1. Methodology and schema versions are captured in report manifests.
2. Evidence and findings are deterministic and hash-linked.
3. Governance bundles include release version and commit metadata.
