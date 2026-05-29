# Reuse

## Recommended Reuse Pattern

Use this repository as a base layer, then add repo-specific manifests, scripts, and domain overlays in the target repository.

Recommended order:

1. Copy `opencode.json` and `.opencode/` into the target repo.
2. Adjust model choices only if the target workstation or latency requirements differ.
3. Add or remove overlay instruction files.
4. Copy overlay agent and command templates into the target repo's live `.opencode/agents/` and `.opencode/commands/` directories when needed.
5. Tighten verification instructions once the target repo has real build and test commands.
6. Update the target repo's [AGENTS.md](../AGENTS.md) with only the non-obvious repo-specific facts.

## When To Change The Base Models

Keep the default base models when:

- you prefer quality and autonomous completion
- the workstation is similar to an Apple Silicon Mac with around 24 GB unified memory
- the repo is small to medium and local-only

Change them when:

- the workstation cannot run `qwen3-coder:30b` comfortably
- the repo needs much faster interactive latency than this base prefers
- the project requires multimodal or cloud-backed workflows that the base intentionally avoids

## Balanced Variant

If you want a lower-latency version of the same overall shape, start from `opencode.json`.

That default keeps the same local-first structure but uses `ollama/qwen2.5-coder:14b` as the main model while keeping `ollama/qwen2.5-coder:7b` as the small model.

If you need the max-quality profile on demand, use `opencode.max.json`.

If you need to launch OpenCode against the max-quality variant without replacing `opencode.json`, use:

```bash
OPENCODE_CONFIG=./opencode.max.json opencode
```

## What Not To Copy Blindly

- permissions that are too permissive for a regulated or publishing-heavy repo
- overlay files for domains you do not use
- instructions that conflict with the target repo's actual manifests or scripts

Always let the target repo's executable reality win.
