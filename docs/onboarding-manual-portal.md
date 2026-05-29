# Onboarding Manual Portal Path

This guide provides a no-CLI onboarding path for customers who prefer Azure portal setup.

Inside OpenCode, pair this guide with:

1. `/prepare`
2. `/authenticate /subscriptions/<subscription-id>`

## Goal

Create a service principal with read-only access for audit operations and verify parity with automated onboarding baseline.

## Portal Steps

1. Create app registration in Azure portal.
- Navigate to Microsoft Entra ID > App registrations > New registration.
- Set name to your agreed audit principal display name.

2. Create service principal.
- Use Enterprise applications view to confirm service principal exists for the app registration.

3. Assign read-only roles at target scope.
- Navigate to target scope (subscription or management group) > Access control (IAM).
- Add role assignments:
- Reader
- Resource Policy Reader

4. Capture principal metadata.
- principal/object id
- tenant id
- scope path
- assigned roles

## Verification

Create a parity input json using this structure:

```json
{
  "principalId": "<principal-id>",
  "tenantId": "<tenant-id>",
  "scope": "/subscriptions/<subscription-id>",
  "roles": ["Reader", "Resource Policy Reader"]
}
```

Verification is implemented by [scripts/onboarding/verify_manual_setup.py](../scripts/onboarding/verify_manual_setup.py).

The verifier fails if required read roles are missing or over-privileged roles are present.

## Related Artifacts

- [docs/customer-onboarding-checklist.md](customer-onboarding-checklist.md)
- [scripts/onboarding/verify_manual_setup.py](../scripts/onboarding/verify_manual_setup.py)
- [scripts/onboarding/check_permission_minimums.py](../scripts/onboarding/check_permission_minimums.py)
