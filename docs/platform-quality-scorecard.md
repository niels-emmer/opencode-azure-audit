# Platform Quality Scorecard

The platform quality scorecard summarizes the status of core platform checks in a single report.

## Generate

```bash
python scripts/ci/generate_quality_scorecard.py
```

Output file:

- [reports/platform-quality-scorecard.md](../reports/platform-quality-scorecard.md)

## Included Checks

- repository validation
- multi-cloud regressions
- command smoke checks
- container policy checks
- sample app checks
- secrets baseline checks

## CI Integration

The repository hygiene workflow generates and uploads the scorecard as a build artifact.
