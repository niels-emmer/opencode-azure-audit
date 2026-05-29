# Governance Evidence

This document explains generation and usage of governance evidence bundles.

Operator command:

1. `/governance-evidence`
2. `/governance-evidence dutch sme`

Use the pack-specific form when you want governance output aligned to an installed framework pack.

## Generator

- [scripts/ci/generate_governance_evidence.py](../scripts/ci/generate_governance_evidence.py)

Schema:

- [schemas/governance-evidence.schema.json](../schemas/governance-evidence.schema.json)

Outputs:

1. `reports/governance/<run-id>/governance-evidence.json`
2. `reports/governance/latest-governance-evidence.json`

## Bundle Contents

1. Release metadata (version and commit).
2. Check results and evidence hashes.
3. Control-to-evidence index for SOC2-oriented controls.

## Usage

The command writes governance evidence into `reports/governance/` and includes the selected framework pack when one has been installed.

## Scorecard Provenance Linkage

The quality scorecard generator can include governance evidence provenance metadata when a latest bundle is present.
