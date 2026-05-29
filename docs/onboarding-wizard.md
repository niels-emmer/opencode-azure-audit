# Onboarding Wizard

This guide covers the automated onboarding path for creating a least-privilege read-only service principal for audits.

For day-to-day operators, the shortest OpenCode flow is:

1. `/prepare`
2. `/authenticate /subscriptions/<subscription-id>`

Use this document when you need to understand or customize the onboarding automation behind that operator flow.

## Overview

The wizard flow has three steps:

1. validate onboarding input contract
2. create read-only service principal and role assignments
3. verify read capability and expected write denial posture

## Inputs

Input schema:

- [schemas/onboarding-input.schema.json](../schemas/onboarding-input.schema.json)

Validator:

- [scripts/onboarding/validate_onboarding_input.py](../scripts/onboarding/validate_onboarding_input.py)

Example input:

- [tests/fixtures/onboarding/onboarding-input.valid.json](../tests/fixtures/onboarding/onboarding-input.valid.json)

## Step 1: Validate Input

Implementation component:

- [scripts/onboarding/validate_onboarding_input.py](../scripts/onboarding/validate_onboarding_input.py)

## Step 2: Provision Read-Only Principal

Implementation component:

- [scripts/onboarding/create_readonly_sp.py](../scripts/onboarding/create_readonly_sp.py)

Provisioning output:

- `reports/onboarding/<run-id>/provisioning-result.json`

## Step 3: Verify Read-Only Posture

Implementation components:

- [scripts/onboarding/verify_readonly_sp.py](../scripts/onboarding/verify_readonly_sp.py)
- [scripts/onboarding/check_permission_minimums.py](../scripts/onboarding/check_permission_minimums.py)

Verification output:

- `reports/onboarding/<run-id>/verification-result.json`

## Security Notes

1. Onboarding outputs do not persist secrets.
2. Report payloads include redaction metadata.
3. Permission minimum checks enforce read-only role baseline.
