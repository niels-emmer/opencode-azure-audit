# Benchmarks

This document records local model speed observations relevant to this base configuration.

## Purpose

The base is intentionally optimized for quality and unattended completion, not best-possible latency. Benchmarks help quantify that tradeoff on the target workstation.

## Current Status

- `qwen2.5-coder:7b`: installed locally
- `qwen2.5-coder:14b`: installed locally
- `qwen3-coder:30b`: installed locally and measured

## Measured Local Runs

The following timings were measured on this workstation with `ollama run` and `/usr/bin/time -p`, using a small warm text-generation prompt and discarding output.

| Model | Measured wall time |
| --- | --- |
| `qwen2.5-coder:7b` | about `2.99s` |
| `qwen2.5-coder:14b` | about `13.66s` |
| `qwen3-coder:30b` | about `23.92s` |

These are not full agentic benchmarks. They are small single-generation timings meant to show relative latency on this machine.

## Interpretation Guidance

- `7b` class models are the baseline for snappy local iteration.
- `14b` class models are a better quality balance when you still want interactive feel.
- `30b` class models are for slower but stronger unattended orchestration.

On this machine:

- `qwen2.5-coder:14b` is the best middle-ground option when you want quality without the full cost of `30b`
- `qwen3-coder:30b` remains the slowest option and is best reserved for max-quality unattended work

That makes the current default balanced choice defensible for unattended quality-first work, but the 30B option remains expensive for interactive back-and-forth.

## Current Recommendation

- Use `qwen2.5-coder:7b` for fast helper work.
- Use `qwen2.5-coder:14b` for balanced orchestration on this hardware.
- Use `qwen3-coder:30b` for the main unattended goal loop when quality and persistence matter more than response speed.
