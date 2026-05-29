# Compatibility Matrix

This matrix tracks validated platform/runtime combinations.

## Platform Baseline

| Surface | Version / Range | Status |
|---|---|---|
| macOS (Apple Silicon) | M4 Pro, 24 GB RAM target | validated |
| OpenCode config | `opencode.json` balanced default | validated |
| Optional max profile | `opencode.max.json` | validated |
| Python | 3.x | validated |
| Docker | recent stable with compose plugin | validated |
| Ollama server | local `http://localhost:11434/v1` | validated |

## Model Baseline

| Role | Model |
|---|---|
| Main default | `qwen2.5-coder:14b` |
| Small | `qwen2.5-coder:7b` |
| Max-quality main | `qwen3-coder:30b` |

## CI Baseline

| Surface | Baseline |
|---|---|
| GitHub Actions | ubuntu-latest |
| Azure DevOps | ubuntu-latest |

## Notes

- Compatibility should be updated whenever core defaults, model mappings, or CI runtime baselines change.
