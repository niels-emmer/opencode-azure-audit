# Evidence Collection

This document defines deterministic collection contracts for Azure evidence sources.

Operator commands:

1. `/audit fixture`
2. `/audit /subscriptions/<subscription-id>`

Use the fixture mode first if you want to learn the flow inside OpenCode before running a live customer audit.

## Collector Contract

Each collector must implement the same behavior:

1. input: scope and execution context
2. output: one or more evidence records matching [schemas/evidence-record.schema.json](../schemas/evidence-record.schema.json)
3. traceability: command, model, tool, parameters hash, and response hash are mandatory
4. determinism: payload ordering and serialization are normalized before hashing

## Implemented Collectors

- Policy assignments: [scripts/audit/collect_policy.py](../scripts/audit/collect_policy.py)
- Advisor recommendations: [scripts/audit/collect_advisor.py](../scripts/audit/collect_advisor.py)
- Resource inventory: [scripts/audit/collect_resources.py](../scripts/audit/collect_resources.py)

Orchestrator:

- [scripts/audit/run_collection.py](../scripts/audit/run_collection.py)
- [scripts/audit/preflight_azure.py](../scripts/audit/preflight_azure.py)

Shared deterministic utilities:

- [scripts/audit/common.py](../scripts/audit/common.py)
- [scripts/audit/trace.py](../scripts/audit/trace.py)
- [scripts/audit/manifest.py](../scripts/audit/manifest.py)

## Offline Fixture Mode

For local validation without Azure credentials, use fixture input files:

- [tests/fixtures/audit-inputs/policy.json](../tests/fixtures/audit-inputs/policy.json)
- [tests/fixtures/audit-inputs/advisor.json](../tests/fixtures/audit-inputs/advisor.json)
- [tests/fixtures/audit-inputs/resources.json](../tests/fixtures/audit-inputs/resources.json)

The fixture path is used by `/audit fixture`.

## Run Artifact Layout

Run artifacts are written under `reports/runs/<run-id>/`:

1. `manifest.json`
2. `evidence/<evidence-id>.json`
3. `preflight.json` (live mode, when preflight runs)

Manifest integrity can be verified using replay tooling.

## Live Azure Mode

When `--input-dir` is not provided, live collection mode is used.

Default behavior:

1. Run Azure preflight checks (CLI presence, auth context, subscription read probe).
2. Write preflight report to `reports/runs/<run-id>/preflight.json`.
3. Abort collection if preflight fails.

The live path is used by `/authenticate /subscriptions/<subscription-id>` followed by `/audit /subscriptions/<subscription-id>`.
