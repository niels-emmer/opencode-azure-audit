## Purpose

- This repository is a dedicated delivery project for secure Azure subscription audits.
- Primary outcome: produce repeatable, evidence-backed audit outputs aligned to Microsoft Well-Architected Framework and adjacent Azure best-practice controls.

## Current State

- Runtime is OpenCode local-first with Ollama-backed models.
- Live evidence requires outbound access to Azure APIs; strict offline audits are not supported for live subscription posture.
- Repo-local OpenCode configuration lives in `opencode.json` and `.opencode/`.

## Plugin Dependency Baseline

- `opencode-shell-strategy`
- `opencode-notifier`
- `opencode-vibeguard`

These are configured in `opencode.json`, `opencode.max.json`, and `opencode.balanced.json`. Do not remove or replace without updating docs and re-validating workflows.

## Audit Guardrails

- Use least-privilege, read-only identity by default for evidence collection.
- Treat automated results as inputs to engineering judgment, not final architectural truth.
- Never store secrets in prompts, docs, or committed artifacts.
- Keep customer-scoped data handling explicit per engagement.

## Workstation Assumptions

- macOS, zsh, Apple Silicon class hardware.
- Local Ollama endpoint configured.

## Agent Rules

- For non-trivial changes follow: plan -> build -> test -> iterate -> verify -> update docs -> commit.
- Update [README.md](README.md) and affected files in `docs/` after non-trivial changes.
- For agent/command behavior changes, update `.opencode/agents/` and `.opencode/commands/` docs accordingly.
- For human-readable docs ([README.md](README.md) and files under `docs/`), convert in-project document references (`NAME.md`) into clickable Markdown links.
