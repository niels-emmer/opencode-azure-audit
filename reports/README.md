# Reports

This directory is reserved for two things:

1. documentation that explains generated outputs
2. optional curated examples that help a new cloner understand report shape

In normal use, OpenCode commands such as `/audit`, `/governance-evidence`, and `/platform-scorecard` write runtime artifacts here locally, but those generated files are not intended to be committed as part of the framework source.

For a clean clone experience:

1. generated runtime outputs should be regenerated locally
2. only curated examples should be kept on purpose
3. this `README.md` should explain the structure and provenance expectations

Curated examples, if added later, belong under [reports/examples](examples).

Key outputs:

- `reports/platform-quality-scorecard.md`
- `reports/governance/<run-id>/governance-evidence.json`
- `reports/governance/latest-governance-evidence.json`
- `<report>.manifest.json`

Methodology and provenance references:

- [docs/azure-audit-implementation-plan.md](../docs/azure-audit-implementation-plan.md)
- [docs/governance-evidence.md](../docs/governance-evidence.md)
- [docs/report-provenance.md](../docs/report-provenance.md)

Generated files are ignored from source control by default for this repository.
