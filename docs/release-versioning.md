# Release And Versioning Model

This repository follows semantic versioning for framework-level changes.

## Version Files

- `VERSION`: canonical current version
- [CHANGELOG.md](../CHANGELOG.md): human-readable release history

## Version Increment Rules

- MAJOR: breaking framework contract changes
- MINOR: backward-compatible feature additions
- PATCH: backward-compatible fixes, docs, and non-breaking policy tuning

## Release Checklist

1. Run all CI-equivalent checks locally.
2. Update `VERSION`.
3. Add a changelog entry.
4. Update docs and decision log as needed.
5. Commit with clear release summary.

## Required Local Checks

```bash
python scripts/ci/validate_repo.py
python scripts/ci/check_multi_cloud_regressions.py
python scripts/ci/check_command_smoke.py
python scripts/ci/check_container_policies.py
python scripts/ci/check_sample_apps.py
python scripts/ci/check_secrets_baseline.py
python scripts/ci/generate_quality_scorecard.py
```
