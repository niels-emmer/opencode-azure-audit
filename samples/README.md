# Samples

This folder contains runnable reference samples used by platform quality checks.

## Included

- `frontend-only`: static frontend in a container
- `frontend-api`: static frontend + Flask API with Docker Compose

## Validation

These samples are validated by:

```bash
python scripts/ci/check_sample_apps.py
```
