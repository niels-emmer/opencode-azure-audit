# AWS Platform Overlay

- Use this overlay only for repositories doing AWS cloud-platform engineering work.
- Keep the base local-first workflow, but allow domain guidance for AWS infrastructure, policies, and platform automation.
- Prefer declarative infrastructure, least-privilege permissions, and repeatable environment setup.
- Enforce Terraform-first implementation unless module exceptions are explicitly declared and approved.
- Align architecture and delivery decisions to AWS Well-Architected pillars.
- Treat zero-trust baseline and defense-in-depth controls as required design constraints.
- Separate environment-specific values from reusable definitions.
- When suggesting AWS changes, call out required credentials, account assumptions, region scope, and destructive impact.
