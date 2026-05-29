#!/usr/bin/env python3
"""Azure preflight checks for live evidence collection mode."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _run(command: list[str]) -> tuple[int, str, str]:
    result = subprocess.run(
        command,
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode, result.stdout.strip(), result.stderr.strip()


def _run_json(command: list[str]) -> tuple[bool, dict | list | None, str]:
    code, stdout, stderr = _run(command)
    if code != 0:
        return False, None, stderr or stdout
    try:
        return True, json.loads(stdout), ""
    except json.JSONDecodeError:
        return False, None, "non-json output"


def _parse_subscription_id(scope: str) -> str | None:
    parts = [part for part in scope.split("/") if part]
    if len(parts) >= 2 and parts[0] == "subscriptions":
        return parts[1]
    return None


def run_preflight(scope: str) -> dict:
    checks: list[dict] = []

    code, _, _ = _run(["az", "--version"])
    checks.append(
        {
            "name": "azure_cli_available",
            "status": "pass" if code == 0 else "fail",
            "detail": "az command reachable" if code == 0 else "az command not found",
        }
    )
    if code != 0:
        return {"status": "fail", "scope": scope, "checks": checks}

    ok, account_data, account_err = _run_json(["az", "account", "show", "-o", "json"])
    checks.append(
        {
            "name": "azure_auth_context",
            "status": "pass" if ok else "fail",
            "detail": "authenticated account available" if ok else f"az account show failed: {account_err}",
        }
    )
    if not ok:
        return {"status": "fail", "scope": scope, "checks": checks}

    subscription_id = _parse_subscription_id(scope)
    if subscription_id:
        ok, _, read_err = _run_json(
            [
                "az",
                "resource",
                "list",
                "--subscription",
                subscription_id,
                "--query",
                "[0:1]",
                "-o",
                "json",
            ]
        )
        checks.append(
            {
                "name": "subscription_read_probe",
                "status": "pass" if ok else "fail",
                "detail": (
                    f"read probe succeeded for subscription {subscription_id}"
                    if ok
                    else f"read probe failed for subscription {subscription_id}: {read_err}"
                ),
            }
        )

    failures = [check for check in checks if check["status"] == "fail"]
    return {
        "status": "fail" if failures else "pass",
        "scope": scope,
        "subscriptionId": subscription_id,
        "account": {
            "id": account_data.get("id"),
            "tenantId": account_data.get("tenantId"),
            "name": account_data.get("name"),
            "user": (account_data.get("user") or {}).get("name"),
        },
        "checks": checks,
    }


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run Azure preflight checks for live collection mode.")
    parser.add_argument("--scope", required=True)
    return parser


def main() -> int:
    args = _build_parser().parse_args()
    report = run_preflight(args.scope)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
