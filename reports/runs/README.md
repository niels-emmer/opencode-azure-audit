# Run Reports

Generated audit-run artifacts are written here at runtime.

Typical outputs include:

1. `manifest.json`
2. `evidence/<evidence-id>.json`
3. `findings/`
4. replay or diff reports when requested

These files are regenerated locally through `/audit` and related validation flows and are not committed by default.

See [docs/evidence-collection.md](../../docs/evidence-collection.md) and [docs/evidence-traceability.md](../../docs/evidence-traceability.md).