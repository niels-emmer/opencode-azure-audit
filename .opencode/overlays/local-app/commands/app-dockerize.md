---
description: Create or refine Docker and Compose assets for local apps.
agent: app-local-builder
---
Prepare a dockerized local app structure.

Scope:

$ARGUMENTS

Ensure:

- Dockerfiles avoid latest tags
- runtime container uses non-root user
- compose services include health checks
- local run path and smoke test command are documented
