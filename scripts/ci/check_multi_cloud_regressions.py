#!/usr/bin/env python3
import importlib.util
import json
import sys
from pathlib import Path


def load_validator_module(root: Path):
    validator_path = root / "scripts" / "ci" / "validate_repo.py"
    spec = importlib.util.spec_from_file_location("validate_repo", validator_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load validate_repo.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def assert_expected_substrings(actual_errors: list[str], expected: list[str], label: str) -> list[str]:
    failures = []
    for substring in expected:
        if not any(substring in err for err in actual_errors):
            failures.append(f"{label}: expected error containing '{substring}'")
    return failures


def run_manifest_fixture_checks(root: Path, validator) -> list[str]:
    fixture_dir = root / "tests" / "fixtures" / "multi-cloud" / "manifests"
    errors = []

    fixture_expectations = {
        "invalid-activation-profiles.json": [
            "activation.profiles must include azure and multi-cloud",
        ],
        "invalid-target-requirement.json": [
            "activation.defaultTargetRequiredWhenMultiCloud must be true for cloud modules",
        ],
        "invalid-dependency-conflict-overlap.json": [
            "dependencies and conflicts overlap",
        ],
    }

    for filename, expected_substrings in fixture_expectations.items():
        manifest_path = fixture_dir / filename
        manifest_errors = validator.validate_single_manifest(manifest_path)
        errors.extend(assert_expected_substrings(manifest_errors, expected_substrings, filename))

    return errors


def run_overlay_fixture_checks(root: Path, validator) -> list[str]:
    fixture_root = root / "tests" / "fixtures" / "multi-cloud" / "overlay-cases"
    errors = []
    command_registry = {}
    agent_registry = {}
    combined_errors = []

    for manifest_path in sorted(fixture_root.glob("*/module.json")):
        manifest_data = json.loads(manifest_path.read_text(encoding="utf-8"))
        namespace = manifest_data["namespace"]
        combined_errors.extend(
            validator.validate_overlay_assets(
                fixture_root,
                manifest_path,
                namespace,
                command_registry,
                agent_registry,
            )
        )

    expected_overlay_errors = [
        "Command collision: 'shared-plan'",
        "command id 'plan' must start with namespace 'mc3-'",
        "agent 'architect' must start with namespace 'mc3-'",
        "agent id 'architect' must start with namespace 'mc3-'",
    ]
    errors.extend(assert_expected_substrings(combined_errors, expected_overlay_errors, "overlay-cases"))
    return errors


def run_command_arbitration_checks(root: Path) -> list[str]:
    errors = []
    command_files = [
        root / ".opencode" / "commands" / "cloud-plan.md",
        root / ".opencode" / "commands" / "cloud-verify.md",
        root / ".opencode" / "commands" / "cloud-arch-review.md",
    ]

    for command_file in command_files:
        text = command_file.read_text(encoding="utf-8", errors="replace")
        if "missing or ambiguous" not in text or "request explicit target" not in text:
            errors.append(
                f"{command_file.relative_to(root)}: missing explicit target arbitration clause"
            )

    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    validator = load_validator_module(root)

    failures = []
    failures.extend(run_manifest_fixture_checks(root, validator))
    failures.extend(run_overlay_fixture_checks(root, validator))
    failures.extend(run_command_arbitration_checks(root))

    if failures:
        print("Multi-cloud regression checks failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("Multi-cloud regression checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
