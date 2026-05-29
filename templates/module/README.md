# Module Template

Use this template to create a new module under `.opencode/overlays/<module-id>/`.

Required files:

- `module.json`
- `instructions.md`
- `checklist.md`
- `migration.md`
- `agents/`
- `commands/`
- `pipelines/github-actions/`
- `pipelines/azure-devops/`

Run validation after authoring:

```bash
python scripts/ci/validate_repo.py
```
