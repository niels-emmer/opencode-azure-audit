#!/usr/bin/env python3
"""Validate principal role assignments against minimum read-only policy."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

REQUIRED_ROLES = {"Reader", "Resource Policy Reader"}
FORBIDDEN_ROLES = {
    "Owner",
    "Contributor",
    "User Access Administrator",
    "Role Based Access Control Administrator",
}


def evaluate_roles(roles: list[str]) -> dict:
    role_set = set(roles)
    missing_required = sorted(REQUIRED_ROLES - role_set)
    forbidden_found = sorted(role_set & FORBIDDEN_ROLES)

    remediation: list[str] = []
    for role in missing_required:
        remediation.append(f"Assign required role: {role}")
    for role in forbidden_found:
        remediation.append(f"Remove over-privileged role: {role}")

    status = "pass" if not missing_required and not forbidden_found else "fail"
    return {
        "status": status,
        "requiredRoles": sorted(REQUIRED_ROLES),
        "forbiddenRoles": sorted(FORBIDDEN_ROLES),
        "missingRequiredRoles": missing_required,
        "forbiddenRolesFound": forbidden_found,
        "remediation": remediation,
    }


def _load_roles_from_file(path: Path) -> list[str]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    roles = payload.get("roles", [])
    if not isinstance(roles, list):
        raise ValueError("roles must be an array in input file")
    return [str(role) for role in roles]


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Check permission minimums for onboarding principals")
    parser.add_argument("--roles", nargs="*", default=None)
    parser.add_argument("--input-file", type=Path, default=None)
    return parser


def main() -> int:
    args = _parser().parse_args()
    if args.input_file:
        roles = _load_roles_from_file(args.input_file)
    else:
        roles = args.roles or []

    result = evaluate_roles(roles)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
