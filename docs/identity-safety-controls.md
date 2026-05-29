# Identity Safety Controls

This document defines identity and secret safety controls for onboarding workflows.

## Control Objectives

1. Prevent over-privileged principal assignments.
2. Prevent secret persistence in repository artifacts.
3. Ensure onboarding reports are safe to store and review.

## Permission Minimums

Checker:

- [scripts/onboarding/check_permission_minimums.py](../scripts/onboarding/check_permission_minimums.py)

Required roles:

1. Reader
2. Resource Policy Reader

Prohibited roles:

1. Owner
2. Contributor
3. User Access Administrator
4. Role Based Access Control Administrator

## Secret Handling

1. Onboarding output reports must not include client secret values.
2. Scripts should emit metadata indicating redaction mode is enabled.
3. CI secret baseline checks enforce pattern detection for leaked secrets.

## Verification Flow

1. Validate input contract.
2. Generate provisioning artifact.
3. Verify role minimums and probes.
4. Run CI secret baseline and repository validation checks.
