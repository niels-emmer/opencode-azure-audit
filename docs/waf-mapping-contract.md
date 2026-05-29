# WAF Mapping Contract

This document defines the machine-readable contract for mapping evidence to Well-Architected Framework pillars.

## Mapping Schema

- [schemas/waf-mapping.schema.json](../schemas/waf-mapping.schema.json)

## Rule Requirements

Each mapping rule must define:

1. `ruleId`
2. source selector (`service`, `resourceType`)
3. target WAF `pillar`
4. `severity`
5. `mappingReason`
6. `confidence` score in range [0, 1]

## Pillar Values

Allowed pillar values:

1. reliability
2. security
3. cost-optimization
4. operational-excellence
5. performance-efficiency

## Severity Values

Allowed severity values:

1. critical
2. high
3. medium
4. low
5. informational

## Contract Intent

- Findings must include evidence references.
- Findings should be generated using explicit mapping rules.
- Mapping rationale must be reviewable and traceable for customer trust.
