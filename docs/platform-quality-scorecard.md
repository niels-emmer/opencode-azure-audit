# Platform Quality Scorecard

The platform quality scorecard summarizes the status of core platform checks in a single report.

OpenCode path:

1. `/platform-scorecard`

## Generate

Generation is implemented by [scripts/ci/generate_quality_scorecard.py](../scripts/ci/generate_quality_scorecard.py).

Output file:

- `reports/platform-quality-scorecard.md` at runtime

## Included Checks

- repository validation
- multi-cloud regressions
- command smoke checks
- container policy checks
- sample app checks
- secrets baseline checks

## CI Integration

The repository hygiene workflow generates and uploads the scorecard as a build artifact.
