# Data Retention And Handling

This document defines retention and handling policy for audit artifacts.

## Data Classes

1. Onboarding artifacts:
- provisioning-result.json
- verification-result.json

2. Evidence artifacts:
- run manifests
- evidence records
- findings records

3. Governance artifacts:
- platform quality scorecard
- governance evidence bundles
- report manifests

## Handling Rules

1. Keep customer-scoped artifacts local by default.
2. Do not persist secrets in artifacts or logs.
3. Use deterministic JSON outputs for auditability.
4. Preserve integrity metadata (hashes, signatures, run IDs).

## Retention Guidance

1. Retain finalized customer deliverables for agreed engagement window.
2. Rotate intermediate run artifacts based on engagement policy.
3. Keep governance evidence bundles for release traceability.

## Deletion Guidance

1. Remove stale run artifacts after engagement closure unless contractually required.
2. Keep only minimum required metadata for audit reproducibility.
3. Verify no residual secrets before archival or deletion.
