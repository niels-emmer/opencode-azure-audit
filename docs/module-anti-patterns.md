# Module Anti-Patterns

Avoid these patterns when adding or modifying modules.

## Naming And Routing

- Non-namespaced command or agent IDs.
- Reusing another module namespace.
- Cloud commands that infer target implicitly in multi-cloud mode.

## Governance

- Declaring Terraform-first but shipping no Terraform checks.
- Missing dual-pipeline targets while claiming multi-platform support.
- Undocumented exceptions with no expiry or approval owner.

## Architecture

- Embedding environment-specific values in reusable templates.
- Coupling module commands to one account/subscription by default.
- Hiding destructive operations behind ambiguous command text.

## Documentation

- Shipping overlays without migration notes for existing users.
- Updating manifests without updating roadmap/decision log.
- Treating overlay templates as auto-loaded runtime assets.
