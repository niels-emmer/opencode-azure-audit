# Setup

## Requirements

- macOS with zsh
- Ollama running locally
- OpenCode installed
- Bun installed (required for npm plugin install at OpenCode startup)

This base is tuned for:

- Apple Silicon MacBook M4 Pro
- 24 GB unified memory
- local Ollama at `http://localhost:11434/v1`

## Install Models

Recommended defaults:

```bash
ollama pull qwen3-coder:30b
ollama pull qwen2.5-coder:7b
ollama pull qwen2.5-coder:14b
```

## Start OpenCode

Launch OpenCode from the repository root so it picks up `opencode.json` and `.opencode/`.

```bash
opencode
```

Or use Ollama's launcher if you prefer its integration flow.

To use the max-quality variant on demand:

```bash
OPENCODE_CONFIG=./opencode.max.json opencode
```

If you need compatibility with older instructions, the balanced alias still works:

```bash
OPENCODE_CONFIG=./opencode.balanced.json opencode
```

## Restart Requirement

OpenCode loads config and repo-local agents/commands/instructions at startup. Any changes to these files require an OpenCode restart.

Plugin note:

- Plugins configured in `opencode.json` are loaded at startup.
- npm plugin installation happens during startup through Bun.
- First run may require network access to fetch plugin packages.

## Verifying the Setup

Inside OpenCode:

1. Confirm the default agent is the custom goal executor.
2. Confirm the selected model resolves to `ollama/qwen2.5-coder:14b` for the default config, or `ollama/qwen3-coder:30b` for the max-quality config.
3. Run a small command such as:

```text
/goal describe the current repository structure and tighten any stale repo guidance
```

You should see inspect-first behavior and a concise completion summary.
