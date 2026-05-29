# Setup

This framework is intended to be operated from [OpenCode TUI](https://opencode.ai/docs/tui/).

Once OpenCode is open in the repository root, the supported workflow is slash-command driven.

## Requirements

1. macOS with zsh
2. OpenCode available for the repository
3. Ollama available locally
4. Azure CLI available for live subscription audits
5. Bun and Docker available for repository bootstrap and plugin behavior

Recommended workstation baseline:

1. Apple Silicon class Mac
2. around 24 GB unified memory
3. local Ollama endpoint available

## OpenCode-First Start

After the repository is cloned and opened in OpenCode, start with these commands:

1. `/prepare`
2. `/framework-pack list`
3. `/audit fixture`

This gives the operator a safe dry run before touching a live Azure subscription.

## Live Audit Readiness

Before a live audit, use:

1. `/authenticate /subscriptions/<subscription-id>`
2. `/framework-pack install dutch sme` or another relevant pack
3. `/audit /subscriptions/<subscription-id>`

The authentication step confirms Azure access and scope readability from within OpenCode.

## Restart Requirement

OpenCode loads repo-local configuration, commands, agents, and instructions at startup. If those files change, restart OpenCode before relying on the updated behavior.

## What To Read Next

1. [docs/operator-flow.md](operator-flow.md)
2. [docs/onboarding-wizard.md](onboarding-wizard.md)
3. [docs/evidence-collection.md](evidence-collection.md)
4. [docs/governance-evidence.md](governance-evidence.md)
