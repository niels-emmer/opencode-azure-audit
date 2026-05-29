#!/usr/bin/env python3
import subprocess
import sys
from datetime import datetime, timezone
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
]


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
