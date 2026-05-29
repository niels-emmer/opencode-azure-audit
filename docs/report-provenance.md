# Report Provenance

This document defines report manifest generation and verification workflow.

For operator and management review, this is the trust layer that ties a human-readable report back to the evidence bundle and release metadata that produced it.

## Tools

1. Manifest generation:
- [scripts/audit/generate_report_manifest.py](../scripts/audit/generate_report_manifest.py)

2. Manifest verification:
- [scripts/audit/verify_report_manifest.py](../scripts/audit/verify_report_manifest.py)

3. CI fixture check:
- [scripts/ci/check_report_provenance_fixture.py](../scripts/ci/check_report_provenance_fixture.py)

## Manifest Contents

1. Report file path and sha256 hash.
2. Evidence bundle path and sha256 hash.
3. Run ID and methodology references.
4. Release metadata (version and commit).
5. Optional HMAC signature metadata.

## Generate Manifest

Manifest generation is implemented by [scripts/audit/generate_report_manifest.py](../scripts/audit/generate_report_manifest.py).

## Verify Manifest

Manifest verification is implemented by [scripts/audit/verify_report_manifest.py](../scripts/audit/verify_report_manifest.py).

## Integrity Expectations

1. If report content changes, verification must fail.
2. If evidence bundle hash changes, verification must fail.
3. If signed manifest content changes, signature verification must fail.
