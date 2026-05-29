#!/usr/bin/env python3
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _run(args: list[str]) -> tuple[int, str, str]:
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, check=False)
    return result.returncode, result.stdout, result.stderr


def _json_status(stdout: str) -> str | None:
    try:
        payload = json.loads(stdout)
    except json.JSONDecodeError:
        return None
    return payload.get("status")


def main() -> int:
    errors: list[str] = []

    valid_input = "tests/fixtures/onboarding/onboarding-input.valid.json"
    invalid_input = "tests/fixtures/onboarding/onboarding-input.invalid.json"
    manual_valid = "tests/fixtures/onboarding/manual-principal.valid.json"
    manual_over = "tests/fixtures/onboarding/manual-principal.overprivileged.json"

    code, out, err = _run(["python3", "scripts/onboarding/validate_onboarding_input.py", "--input-file", valid_input])
    if code != 0 or _json_status(out) != "pass":
        errors.append(f"validate valid input failed: {err or out}")

    code, out, _ = _run(["python3", "scripts/onboarding/validate_onboarding_input.py", "--input-file", invalid_input])
    if code == 0 or _json_status(out) != "fail":
        errors.append("validate invalid input should fail")

    code, out, err = _run([
        "python3", "scripts/onboarding/create_readonly_sp.py",
        "--input-file", valid_input,
        "--run-id", "onboard-ci-fixture",
    ])
    if code != 0:
        errors.append(f"create_readonly_sp dry-run failed: {err or out}")

    provisioning_path = ROOT / "reports" / "onboarding" / "onboard-ci-fixture" / "provisioning-result.json"
    if not provisioning_path.exists():
        errors.append("missing provisioning-result.json for onboard-ci-fixture")

    code, out, err = _run([
        "python3", "scripts/onboarding/verify_readonly_sp.py",
        "--provisioning-file", str(provisioning_path),
        "--run-id", "verify-ci-fixture",
    ])
    if code != 0:
        errors.append(f"verify_readonly_sp dry-run failed: {err or out}")

    code, out, err = _run([
        "python3", "scripts/onboarding/verify_manual_setup.py",
        "--input-file", manual_valid,
    ])
    if code != 0:
        errors.append(f"manual valid verification failed: {err or out}")

    code, out, _ = _run([
        "python3", "scripts/onboarding/verify_manual_setup.py",
        "--input-file", manual_over,
    ])
    if code == 0:
        errors.append("manual overprivileged verification should fail")

    if errors:
        print("Onboarding fixture checks failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Onboarding fixture checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
