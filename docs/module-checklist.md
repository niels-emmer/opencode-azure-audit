# Module Author Checklist

Use this checklist before opening a PR that adds or changes a module.

## Contract And Manifest

- `module.json` exists and validates.
- `id` and `namespace` are unique.
- `activation.profiles` includes cloud profile and `multi-cloud` for cloud modules.
- `activation.defaultTargetRequiredWhenMultiCloud` is `true` for cloud modules.
- `dependencies` and `conflicts` do not overlap.
- Terraform-first and dual pipeline targets are declared.

## Namespace And Collision Safety

- All module command files are namespaced (`<namespace>-*.md`).
- All module agent files are namespaced (`<namespace>-*.md`).
- Command frontmatter `agent:` references a namespaced agent.
- Shared cloud command usage remains target-explicit.

## Pipelines And Governance

- GitHub Actions pipeline template exists (`pipelines/github-actions/*.yml`).
- Azure DevOps pipeline template exists (`pipelines/azure-devops/*.yml`).
- Required check set is declared for module cloud type.
- Exception rules (if any) include type, scope, rationale, expiry, approval.

## Documentation

- Module `README.md` updated.
- Module `instructions.md` updated.
- Relevant docs under `docs/` updated.
- Decision logged in `docs/decision-log.md`.

## Validation

- Run and pass:

```bash
python scripts/ci/validate_repo.py
```
