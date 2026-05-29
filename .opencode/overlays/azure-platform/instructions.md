# Azure Platform Overlay

- Use this overlay only for repositories doing Azure cloud-platform engineering work.
- Keep the base local-first workflow, but allow domain guidance for Azure infrastructure, policies, and platform automation.
- Prefer declarative infrastructure, least-privilege permissions, and repeatable environment setup.
- Enforce Terraform-first implementation unless module exceptions are explicitly declared and approved.
- Align architecture and delivery decisions to Azure Well-Architected pillars.
- Treat zero-trust baseline, defense-in-depth, and hub/spoke network boundaries as required design constraints.
- Separate environment-specific values from reusable definitions.
- When suggesting Azure changes, call out any required credentials, tenant assumptions, subscription scope, and destructive impact.
