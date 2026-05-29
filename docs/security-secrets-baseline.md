# Security And Secrets Baseline

This platform is local-first, but still requires explicit secret hygiene.

## Rules

- Never commit API keys, private keys, tokens, or secrets.
- Prefer environment variables or secret stores over inline values.
- Avoid plaintext passwords in compose files.
- Do not store sensitive credentials in repository docs or examples.

## Automated Checks

Run:

```bash
python scripts/ci/check_secrets_baseline.py
```

Current baseline detects common patterns for:

- private keys
- AWS access keys
- GitHub personal access tokens
- OpenAI-style keys

## Human Review

- Review PRs for accidental secret leakage in scripts and config.
- Validate sample assets remain non-sensitive.
