# Evidence Traceability

This document defines how audit evidence remains traceable from raw collection to final finding output.

## Traceability Objective

Every finding in a report must reference evidence records that preserve:

1. collection command context
2. model and tool execution context
3. request and response hash lineage
4. immutable run manifest linkage

## Core Artifacts

- Evidence record schema: [schemas/evidence-record.schema.json](../schemas/evidence-record.schema.json)
- Finding record schema: [schemas/finding-record.schema.json](../schemas/finding-record.schema.json)
- Trace utility: [scripts/audit/trace.py](../scripts/audit/trace.py)
- Manifest utility: [scripts/audit/manifest.py](../scripts/audit/manifest.py)

## Evidence Record Requirements

An evidence record must include:

1. stable identity (`evidenceId`, `runId`)
2. source metadata (provider, service, resource type, scope)
3. lineage metadata (command, model, tool, parameters hash, response hash)
4. payload hash and payload body

## Manifest Requirements

A run manifest must include:

1. `runId` and generation timestamp
2. scope metadata used for collection
3. deterministic ordered evidence references (`evidenceId`, `payloadHash`)
4. `manifestHash` for integrity verification

## Operating Model

- Build implementation is executed by the coding agent loop in this repository.
- Humans run onboarding and audit workflows using delivered scripts and documentation.
- Customer-visible findings must only use trace-linked evidence references.

## Baseline Verification

Run:

- `python scripts/ci/check_traceability_schema_fixtures.py`
- `python scripts/ci/validate_repo.py`
