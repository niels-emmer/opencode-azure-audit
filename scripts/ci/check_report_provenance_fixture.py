#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIXTURE_REPORT = ROOT / "tests" / "fixtures" / "reports" / "sample-audit-report.md"
FIXTURE_KEY = ROOT / "tests" / "fixtures" / "reports" / "signing-key.txt"
FIXTURE_MANIFEST = ROOT / "tests" / "fixtures" / "reports" / "sample-audit-report.md.manifest.json"


def _run(args: list[str]) -> tuple[int, str, str]:
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, check=False)
    return result.returncode, result.stdout, result.stderr


def main() -> int:
    if not FIXTURE_REPORT.exists() or not FIXTURE_KEY.exists():
        print("Report provenance fixture checks failed:")
        print("- missing report fixture or signing key fixture")
        return 1

    code, out, err = _run([
        "python3",
        "scripts/audit/generate_report_manifest.py",
        "--report-file",
        str(FIXTURE_REPORT),
        "--run-id",
        "report-fixture-run",
        "--output-file",
        str(FIXTURE_MANIFEST),
        "--signing-key-file",
        str(FIXTURE_KEY),
        "--evidence-bundle",
        "reports/governance/latest-governance-evidence.json",
    ])
    if code != 0:
        print("Report provenance fixture checks failed:")
        print(f"- manifest generation failed: {err or out}")
        return 1

    code, out, err = _run([
        "python3",
        "scripts/audit/verify_report_manifest.py",
        "--manifest-file",
        str(FIXTURE_MANIFEST),
        "--signing-key-file",
        str(FIXTURE_KEY),
    ])
    if code != 0:
        print("Report provenance fixture checks failed:")
        print(f"- manifest verification failed: {err or out}")
        return 1

    print("Report provenance fixture checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
