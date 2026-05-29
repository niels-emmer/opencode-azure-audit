# Module Contract

This document defines the required contract for all future modules.

## Objectives

- Keep modules additive and non-conflicting.
- Enforce governance through executable checks.
- Support hybrid activation (profiles + command routing).

## Required Module Metadata

Each module must ship a `module.json` manifest that conforms to `schemas/module-manifest.schema.json`.

Required fields:

- `id`: globally unique module identifier.
- `version`: semantic version.
- `displayName`: human-friendly name.
- `namespace`: unique short prefix used for commands/agents.
- `cloud`: one of `azure`, `aws`, `generic`.
- `activation`: profile and routing details.
- `dependencies`: required modules or features.
- `conflicts`: incompatible modules/settings.
- `governance`: policy profile and required checks.
- `exceptions`: allowed exception types with process requirements.

## Naming Rules

- Command names must be namespaced.
  - Example: `/az-plan`, `/aws-plan`.
- Agent file names must be namespaced.
  - Example: `az-platform-architect.md`, `aws-platform-architect.md`.
- Shared dispatch commands are non-namespaced but must route by target.
  - `/cloud-plan`, `/cloud-verify`, `/cloud-arch-review`.

## Activation Rules

Hybrid activation is mandatory:

1. Profile-level activation selects installed module set.
2. Command-level routing selects execution target.

If multiple cloud modules are active, commands that can affect cloud state must require explicit target.

## Terraform-First Policy With Exceptions

Default policy:

- IaC is Terraform-first.

Exceptions are allowed only when explicitly declared in the module manifest and documented in decisions.

Each exception declaration must include:

- `type` (for example: `bicep`, `cloudformation`)
- `scope`
- `rationale`
- `expiry`
- `approval`

## Pipeline Policy

Each module must include templates for:

- GitHub Actions
- Azure DevOps

Minimum pipeline stages:

1. formatting/lint
2. static security scan
3. Terraform validate/plan
4. policy/compliance checks
5. gated apply/deploy

## Well-Architected Mapping

Each cloud module must map controls to:

- security
- reliability
- performance efficiency
- cost optimization
- operational excellence

## Validation Requirements

A module is not ready unless:

- manifest schema validation passes
- command/agent namespace checks pass
- governance and exception declarations are complete
- docs and decision log are updated
