# Run Replay And Diff

This document describes replay validation and drift comparison for run artifacts.

Use this page when you want to inspect the integrity of audit outputs that were already produced through `/audit`.

## Replay Validation

Replay validation checks:

1. manifest integrity (`manifestHash`)
2. existence of all evidence files listed in manifest
3. payload hash consistency between manifest and evidence record payload

Tool:

- [scripts/audit/replay_run.py](../scripts/audit/replay_run.py)

## Run Drift Diff

Run diff compares two run directories and reports:

1. added evidence sources
2. removed evidence sources
3. changed evidence payload hashes
4. unchanged evidence

Tool:

- [scripts/audit/diff_runs.py](../scripts/audit/diff_runs.py)

## CI Integrity Check

CI-focused traceability integrity check:

- [scripts/ci/check_traceability_integrity.py](../scripts/ci/check_traceability_integrity.py)

This check validates all run artifacts under `reports/runs/` and verifies finding-to-evidence references when findings are present.
