#!/usr/bin/env python3
"""Verify manually created principal setup parity with onboarding baseline."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.onboarding.check_permission_minimums import evaluate_roles


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _verify_manual(payload: dict) -> dict:
    required_keys = ["principalId", "tenantId", "scope", "roles"]
    errors: list[str] = []
    for key in required_keys:
        if key not in payload:
            errors.append(f"missing required field: {key}")

    roles = payload.get("roles", []) if isinstance(payload.get("roles", []), list) else []
    minimums = evaluate_roles([str(role) for role in roles])

    remediation = list(minimums["remediation"])
    if errors:
        remediation.extend([f"Populate required field: {error.split(': ', 1)[1]}" for error in errors])

    status = "pass" if not errors and minimums["status"] == "pass" else "fail"
    return {
        "schemaVersion": "1.0.0",
        "status": status,
        "principalId": payload.get("principalId"),
        "tenantId": payload.get("tenantId"),
        "scope": payload.get("scope"),
        "roles": roles,
        "permissionMinimums": minimums,
        "errors": errors,
        "remediation": remediation,
    }


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Verify manual portal onboarding setup parity")
    parser.add_argument("--input-file", type=Path, required=True)
    parser.add_argument("--output-file", type=Path, default=None)
    return parser


def main() -> int:
    args = _parser().parse_args()
    payload = _load_json(args.input_file)
    result = _verify_manual(payload)

    if args.output_file:
        args.output_file.parent.mkdir(parents=True, exist_ok=True)
        args.output_file.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
