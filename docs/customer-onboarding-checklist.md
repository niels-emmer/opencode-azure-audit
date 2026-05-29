# Customer Onboarding Checklist

Use this checklist for either automated wizard onboarding or manual portal onboarding.

## Identity Setup

1. Confirm target tenant and subscription scope.
2. Confirm service principal exists and principal id is recorded.
3. Confirm scope path is explicit (`/subscriptions/<id>` or management group path).

## Role Baseline

1. Reader role assigned at target scope.
2. Resource Policy Reader role assigned at target scope.
3. No over-privileged roles:
- Owner
- Contributor
- User Access Administrator
- Role Based Access Control Administrator

## Verification Artifacts

1. Provisioning artifact is present.
2. Verification artifact is present.
3. Permission minimums check status is pass.
4. Artifact payload does not contain secrets.

## OpenCode Flow

1. Run `/prepare` to confirm the repository and workstation are ready.
2. Run `/authenticate /subscriptions/<subscription-id>` to confirm the target scope can be read safely.
3. Use [docs/onboarding-wizard.md](onboarding-wizard.md) when you are automating principal creation and verification.
4. Use [docs/onboarding-manual-portal.md](onboarding-manual-portal.md) when the customer provisions the identity through the Azure portal.

## Expected Outputs

1. Onboarding artifacts are written under `reports/onboarding/<run-id>/`.
2. Verification artifacts confirm read capability and expected write denial posture.
3. Artifacts should remain free of secrets.
