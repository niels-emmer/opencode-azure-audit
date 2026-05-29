#!/usr/bin/env python3
"""Validate onboarding wizard input contract."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

SCOPE_PATTERN = re.compile(r"^/subscriptions/[0-9a-fA-F-]+$|^/providers/Microsoft.Management/managementGroups/[A-Za-z0-9_-]+$")
UUIDISH = re.compile(r"^[0-9a-fA-F-]{8,}$")


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_input(data: dict) -> list[str]:
    errors: list[str] = []

    required_keys = [
        "schemaVersion",
        "tenantId",
        "scopeType",
        "scope",
        "principalDisplayName",
        "subscriptionId",
        "requiredReadRoles",
    ]
    for key in required_keys:
        if key not in data:
            errors.append(f"missing required field: {key}")

    if errors:
        return errors

    if not UUIDISH.match(str(data["tenantId"])):
        errors.append("tenantId must be GUID-like")

    if data["scopeType"] not in {"subscription", "management-group"}:
        errors.append("scopeType must be subscription or management-group")

    if not UUIDISH.match(str(data["subscriptionId"])):
        errors.append("subscriptionId must be GUID-like")

    if not SCOPE_PATTERN.match(str(data["scope"])):
        errors.append("scope must be subscription or management-group scope path")

    principal_name = str(data["principalDisplayName"])
    if len(principal_name) < 3 or len(principal_name) > 120:
        errors.append("principalDisplayName length must be between 3 and 120")

    roles = data["requiredReadRoles"]
    if not isinstance(roles, list) or not roles:
        errors.append("requiredReadRoles must be a non-empty array")

    return errors


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Validate onboarding input json")
    parser.add_argument("--input-file", type=Path, required=True)
    return parser


def main() -> int:
    args = _build_parser().parse_args()
    data = _load_json(args.input_file)
    errors = validate_input(data)

    result = {
        "inputFile": str(args.input_file),
        "status": "pass" if not errors else "fail",
        "errors": errors,
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
