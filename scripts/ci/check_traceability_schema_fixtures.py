#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def require_keys(data: dict, keys: list[str], label: str) -> list[str]:
    missing = [key for key in keys if key not in data]
    if missing:
        return [f"{label} missing required keys: {', '.join(missing)}"]
    return []


def check_valid_evidence(path: Path) -> list[str]:
    errors = []
    data = load_json(path)
    errors.extend(
        require_keys(
            data,
            [
                "schemaVersion",
                "evidenceId",
                "runId",
                "collectedAt",
                "source",
                "lineage",
                "payloadHash",
                "payload",
            ],
            str(path),
        )
    )
    if "lineage" in data:
        errors.extend(
            require_keys(
                data["lineage"],
                ["command", "model", "tool", "parametersHash", "responseHash"],
                f"{path}:lineage",
            )
        )
    return errors


def check_invalid_evidence(path: Path) -> list[str]:
    data = load_json(path)
    if "lineage" in data:
        return [f"{path} expected to be invalid but contains lineage"]
    return []


def check_valid_finding(path: Path) -> list[str]:
    errors = []
    data = load_json(path)
    errors.extend(
        require_keys(
            data,
            [
                "schemaVersion",
                "findingId",
                "runId",
                "title",
                "pillar",
                "severity",
                "evidenceRefs",
                "rationale",
            ],
            str(path),
        )
    )
    if "evidenceRefs" in data and not data["evidenceRefs"]:
        errors.append(f"{path} evidenceRefs cannot be empty")
    return errors


def check_invalid_finding(path: Path) -> list[str]:
    data = load_json(path)
    if "evidenceRefs" in data:
        return [f"{path} expected to be invalid but includes evidenceRefs"]
    return []


def main() -> int:
    root = Path(__file__).resolve().parents[2]

    valid_evidence = root / "tests" / "fixtures" / "evidence" / "valid-evidence-record.json"
    invalid_evidence = root / "tests" / "fixtures" / "evidence" / "invalid-missing-lineage.json"
    valid_finding = root / "tests" / "fixtures" / "findings" / "valid-finding-record.json"
    invalid_finding = root / "tests" / "fixtures" / "findings" / "invalid-missing-evidence-refs.json"

    paths = [valid_evidence, invalid_evidence, valid_finding, invalid_finding]
    missing_paths = [str(path.relative_to(root)) for path in paths if not path.exists()]
    if missing_paths:
        print("Traceability schema fixture check failed:")
        for rel in missing_paths:
            print(f"- Missing fixture file: {rel}")
        return 1

    errors = []
    errors.extend(check_valid_evidence(valid_evidence))
    errors.extend(check_invalid_evidence(invalid_evidence))
    errors.extend(check_valid_finding(valid_finding))
    errors.extend(check_invalid_finding(invalid_finding))

    if errors:
        print("Traceability schema fixture check failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Traceability schema fixture check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
