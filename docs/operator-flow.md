# Operator Flow

This repository is intended to be operated from [OpenCode TUI](https://opencode.ai/docs/tui/).

Use this page when you want the shortest path from clone to customer-ready audit outputs.

## 1. Prepare The Workspace

Command:

- `/prepare`

What it does:

- checks workstation and repository readiness
- confirms the repo-local slash command surface is available
- tells you what to run next

What it produces:

- a readiness summary with blockers or a ready state

Details:

- [docs/setup.md](setup.md)
- [docs/customer-onboarding-checklist.md](customer-onboarding-checklist.md)

## 2. Authenticate Azure Access

Command:

- `/authenticate /subscriptions/<subscription-id>`

What it does:

- validates Azure authentication context
- checks that the target scope is readable
- confirms live audit readiness before evidence collection

What it produces:

- an authentication and scope-readiness summary

Details:

- [docs/onboarding-wizard.md](onboarding-wizard.md)
- [docs/onboarding-manual-portal.md](onboarding-manual-portal.md)

## 3. Select A Framework Pack

Commands:

- `/framework-pack list`
- `/framework-pack install dutch sme`
- `/framework-pack install dutch enterprise`
- `/framework-pack install dutch healthcare`

What it does:

- lists supported framework packs
- installs the selected pack into the repository outputs
- makes that pack available to governance generation

What it produces:

- installed framework-pack metadata under `reports/packs/<pack-id>/`

Details:

- [docs/governance-model.md](governance-model.md)
- [docs/governance-evidence.md](governance-evidence.md)

## 4. Run The Audit

Commands:

- `/audit fixture`
- `/audit /subscriptions/<subscription-id>`

What it does:

- collects evidence
- generates findings using the repository mapping rules
- writes governance artifacts for the run

What it produces:

- evidence and manifest outputs under `reports/runs/<run-id>/`
- findings under `reports/runs/<run-id>/findings/`
- governance bundle under `reports/governance/`

Details:

- [docs/evidence-collection.md](evidence-collection.md)
- [docs/evidence-traceability.md](evidence-traceability.md)
- [docs/governance-evidence.md](governance-evidence.md)

## 5. Review Trust Artifacts

Command:

- `/governance-evidence`

What it does:

- regenerates or refreshes governance evidence for review
- uses the selected framework pack when one has been installed

What it produces:

- governance evidence outputs suitable for management and customer review

Details:

- [docs/report-provenance.md](report-provenance.md)
- [docs/security-architecture.md](security-architecture.md)

## Recommended First Session

1. `/prepare`
2. `/audit fixture`
3. `/framework-pack install dutch sme`
4. `/authenticate /subscriptions/<subscription-id>`
5. `/audit /subscriptions/<subscription-id>`