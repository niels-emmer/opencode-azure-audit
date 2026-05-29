# Data Flow Diagram

```mermaid
flowchart TD
    A[Operator Runs Onboarding] --> B[Onboarding Scripts]
    B --> C[Provisioning Result Artifact]
    B --> D[Verification Result Artifact]

    E[Operator Runs Collection] --> F[Preflight Check]
    F --> G[Azure API Read Calls]
    G --> H[Evidence Records]
    H --> I[Run Manifest]
    I --> J[Findings Generator]
    J --> K[Findings Artifacts]

    L[CI Checks] --> M[Governance Evidence Generator]
    K --> M
    C --> M
    D --> M
    M --> N[Governance Evidence Bundle]

    K --> O[Report Output]
    N --> P[Report Manifest Generator]
    O --> P
    P --> Q[Signed Manifest]
    Q --> R[Manifest Verification]
```

## Notes

1. Evidence and findings are trace-linked through evidence IDs.
2. Governance bundle links controls to reproducible check outputs.
3. Report manifest verification detects content tampering.
