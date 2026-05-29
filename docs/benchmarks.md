# Benchmarks

This document records local model speed observations relevant to this base configuration.

## Purpose

The base is intentionally optimized for quality and unattended completion, not best-possible latency. Benchmarks help quantify that tradeoff on the target workstation.

## Current Status

- `qwen2.5-coder:7b`: installed locally
- `qwen2.5-coder:14b`: installed locally

## Measured Local Runs

The following timings were measured on this workstation with `ollama run` and `/usr/bin/time -p`, using a small warm text-generation prompt and discarding output.

| Model | Measured wall time |
| --- | --- |
| `qwen2.5-coder:7b` | about `2.99s` |
| `qwen2.5-coder:14b` | about `13.66s` |

These are not full agentic benchmarks. They are small single-generation timings meant to show relative latency on this machine.

## Interpretation Guidance

- `7b` class models are the baseline for snappy local iteration.
- `14b` class models are a better quality balance when you still want interactive feel.
On this machine:

- `qwen2.5-coder:14b` is the best middle-ground option when you want quality and stable unattended orchestration

That makes the current default balanced choice defensible for unattended quality-first work on this hardware.

## Current Recommendation

- Use `qwen2.5-coder:7b` for fast helper work.
- Use `qwen2.5-coder:14b` for balanced orchestration on this hardware.
