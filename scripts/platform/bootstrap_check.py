#!/usr/bin/env python3
import json
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

REQUIRED_BINARIES = [
    "git",
    "python3",
    "bun",
    "docker",
    "ollama",
]

REQUIRED_PLUGIN_BASELINE = [
    "opencode-shell-strategy",
    "opencode-notifier",
    "opencode-vibeguard",
]

CONFIG_PROFILES = [
    "opencode.json",
    "opencode.max.json",
    "opencode.balanced.json",
]

REQUIRED_FILES = [
    "opencode.json",
    "README.md",
    "scripts/ci/validate_repo.py",
    "scripts/ci/check_multi_cloud_regressions.py",
]


def run_cmd(cmd: list[str]) -> tuple[int, str]:
    result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=False)
    output = (result.stdout or "") + (result.stderr or "")
    return result.returncode, output.strip()


def main() -> int:
    issues: list[str] = []

    for binary in REQUIRED_BINARIES:
        if shutil.which(binary) is None:
            issues.append(f"missing binary: {binary}")

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).exists():
            issues.append(f"missing file: {rel}")

    code, output = run_cmd(["python3", "scripts/ci/validate_repo.py"])
    if code != 0:
        issues.append("repository validation failed")
        if output:
            issues.append(output)

    for rel in CONFIG_PROFILES:
        path = ROOT / rel
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            issues.append(f"{rel} parse failed: {exc}")
            continue

        plugins = data.get("plugin")
        if not isinstance(plugins, list):
            issues.append(f"{rel} missing plugin array")
            continue

        missing = [name for name in REQUIRED_PLUGIN_BASELINE if name not in plugins]
        if missing:
            issues.append(f"{rel} missing required plugins: {', '.join(missing)}")

    if issues:
        print("Bootstrap check: not-ready")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("Bootstrap check: ready")
    return 0


if __name__ == "__main__":
    sys.exit(main())
