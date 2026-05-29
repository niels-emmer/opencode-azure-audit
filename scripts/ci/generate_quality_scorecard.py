#!/usr/bin/env python3
import subprocess
import sys
from datetime import datetime, timezone
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "reports" / "platform-quality-scorecard.md"

CHECKS = [
    ("Repository validation", ["python3", "scripts/ci/validate_repo.py"]),
    ("Multi-cloud regressions", ["python3", "scripts/ci/check_multi_cloud_regressions.py"]),
    ("Command smoke", ["python3", "scripts/ci/check_command_smoke.py"]),
    ("Container policy", ["python3", "scripts/ci/check_container_policies.py"]),
    ("Sample apps", ["python3", "scripts/ci/check_sample_apps.py"]),
    ("Secrets baseline", ["python3", "scripts/ci/check_secrets_baseline.py"]),
    ("Traceability integrity", ["python3", "scripts/ci/check_traceability_integrity.py"]),
    ("Onboarding fixtures", ["python3", "scripts/ci/check_onboarding_fixtures.py"]),
    ("Governance evidence", ["python3", "scripts/ci/generate_governance_evidence.py", "--run-id", "gov-scorecard"]),
    ("Report provenance fixtures", ["python3", "scripts/ci/check_report_provenance_fixture.py"]),
]

GOVERNANCE_LATEST = ROOT / "reports" / "governance" / "latest-governance-evidence.json"


def run_check(name: str, cmd: list[str]) -> tuple[str, str]:
    result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=False)
    status = "pass" if result.returncode == 0 else "fail"
    detail = ((result.stdout or "") + (result.stderr or "")).strip()
    return status, detail


def main() -> int:
    rows: list[tuple[str, str, str]] = []
    has_fail = False

    for name, cmd in CHECKS:
        status, detail = run_check(name, cmd)
        if status == "fail":
            has_fail = True
        rows.append((name, status, detail))

    governance_meta = None
    governance_consistency = "pass"
    governance_consistency_detail = "governance evidence not available"
    if GOVERNANCE_LATEST.exists():
        try:
            data = json.loads(GOVERNANCE_LATEST.read_text(encoding="utf-8"))
            governance_meta = {
                "bundleId": data.get("bundleId"),
                "generatedAt": data.get("generatedAt"),
                "runId": (data.get("runContext") or {}).get("runId"),
            }
            check_names = {check.get("name") for check in data.get("checks", [])}
            expected = {
                "repository-validation",
                "multi-cloud-regressions",
                "command-smoke",
                "container-policy",
                "sample-apps",
                "secrets-baseline",
                "traceability-fixtures",
                "traceability-integrity",
                "onboarding-fixtures",
            }
            missing = sorted(expected - check_names)
            if missing:
                governance_consistency = "fail"
                governance_consistency_detail = f"missing checks in governance evidence: {', '.join(missing)}"
                has_fail = True
            else:
                governance_consistency_detail = "governance evidence includes expected control checks"
        except Exception as exc:
            governance_consistency = "fail"
            governance_consistency_detail = f"failed to parse governance evidence: {exc}"
            has_fail = True

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")

    lines = [
        "# Platform Quality Scorecard",
        "",
        f"Generated: {now}",
        "",
        "| Check | Status |",
        "|---|---|",
    ]
    for name, status, _ in rows:
        lines.append(f"| {name} | {status} |")

    lines.append("")
    lines.append("## Provenance")
    lines.append("")
    if governance_meta:
        lines.append(f"- Governance bundle id: {governance_meta.get('bundleId')}")
        lines.append(f"- Governance generated at: {governance_meta.get('generatedAt')}")
        lines.append(f"- Governance run id: {governance_meta.get('runId')}")
    else:
        lines.append("- Governance bundle id: (not available)")
    lines.append(f"- Governance consistency: {governance_consistency}")
    lines.append(f"- Governance consistency detail: {governance_consistency_detail}")

    lines.append("")
    lines.append("## Details")
    lines.append("")
    for name, status, detail in rows:
        lines.append(f"### {name} ({status})")
        lines.append("")
        lines.append("```")
        lines.append(detail or "(no output)")
        lines.append("```")
        lines.append("")

    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote scorecard: {REPORT.relative_to(ROOT)}")
    return 1 if has_fail else 0


if __name__ == "__main__":
    sys.exit(main())
