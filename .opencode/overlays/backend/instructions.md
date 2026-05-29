# Backend Overlay

- Use this overlay only for repositories with backend services or APIs.
- Preserve existing service boundaries, request flows, and data ownership rules.
- Prefer focused verification around changed endpoints, handlers, jobs, or integrations.
- Be explicit about side effects, migrations, retries, and failure handling.
- Avoid inventing runtime, deployment, or persistence conventions the repo does not define.
