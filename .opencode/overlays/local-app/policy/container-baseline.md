# Local App Container Baseline

- Dockerfiles should use pinned image tags, not `latest`.
- Runtime containers should not default to root.
- Services in compose should define health checks.
- Compose files should avoid plain-text secrets where practical.
