# Module Migration Guide For Legacy Overlays

Use this guide to migrate a legacy overlay to the current module contract.

## Step 1: Add Manifest

Create `.opencode/overlays/<module-id>/module.json` from `templates/module/module.json`.

Required first pass:

- set `id`, `displayName`, `namespace`, and `cloud`
- declare activation profile behavior
- declare Terraform-first governance and required checks
- declare explicit exceptions process when needed

## Step 2: Namespace Assets

Rename files to namespace-prefixed IDs:

- commands: `<namespace>-*.md`
- agents: `<namespace>-*.md`

Update command frontmatter `agent:` references accordingly.

## Step 3: Add Pipeline Placeholders

Add both targets:

- `pipelines/github-actions/*.yml`
- `pipelines/azure-devops/*.yml`

## Step 4: Align Shared Cloud Routing

Ensure module command set is compatible with:

- `/cloud-plan <target>`
- `/cloud-verify <target>`
- `/cloud-arch-review <target>`

No implicit target inference in multi-cloud contexts.

## Step 5: Update Docs

Update:

- module `README.md`
- module `instructions.md`
- root docs that reference overlay inventory or wiring
- `docs/decision-log.md`

## Step 6: Validate

Run:

```bash
python scripts/ci/validate_repo.py
```

Fix all collisions and contract errors before commit.
