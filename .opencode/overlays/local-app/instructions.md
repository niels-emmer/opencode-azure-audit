# Local App Overlay

- Use this overlay for local frontend/API projects that run in containers.
- Prefer Docker Compose for local orchestration and deterministic startup.
- Require health checks for services in compose files.
- Avoid latest image tags and run containers as non-root by default.
- Keep dev and prod concerns separated with clear compose overrides.
- Keep sample apps small, runnable, and representative.
- Call out secrets handling, environment variables, and local-only defaults in docs.
