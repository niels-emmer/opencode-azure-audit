#!/usr/bin/env python3
"""Create a read-only service principal for audit operations."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.onboarding.validate_onboarding_input import validate_input


def _run(command: list[str]) -> tuple[int, str, str]:
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    return result.returncode, result.stdout.strip(), result.stderr.strip()


def _run_json(command: list[str]) -> tuple[bool, dict | list | None, str]:
    code, stdout, stderr = _run(command)
    if code != 0:
        return False, None, stderr or stdout
    try:
        return True, json.loads(stdout), ""
    except json.JSONDecodeError:
        return False, None, "non-json output"


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _report_dir(run_id: str) -> Path:
    root = Path("reports") / "onboarding" / run_id
    root.mkdir(parents=True, exist_ok=True)
    return root


def _write_report(path: Path, payload: dict) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _iso_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _dry_run_result(config: dict, run_id: str) -> dict:
    return {
        "schemaVersion": "1.0.0",
        "runId": run_id,
        "createdAt": _iso_now(),
        "mode": "dry-run",
        "principalDisplayName": config["principalDisplayName"],
        "tenantId": config["tenantId"],
        "scope": config["scope"],
        "subscriptionId": config["subscriptionId"],
        "requiredReadRoles": config["requiredReadRoles"],
        "servicePrincipal": {
            "appId": "00000000-0000-0000-0000-000000000000",
            "objectId": "00000000-0000-0000-0000-000000000000"
        },
        "credentials": {
            "secretCaptured": False,
            "redaction": "enabled"
        },
        "roleAssignments": [
            {
                "role": role,
                "scope": config["scope"],
                "status": "planned"
            }
            for role in config["requiredReadRoles"]
        ],
        "status": "pass"
    }


def _execute(config: dict, run_id: str) -> dict:
    ok, app, err = _run_json(
        [
            "az", "ad", "app", "create",
            "--display-name", config["principalDisplayName"],
            "-o", "json",
        ]
    )
    if not ok:
        return {"status": "fail", "runId": run_id, "error": f"app create failed: {err}"}

    app_id = app.get("appId")
    ok, sp, err = _run_json(["az", "ad", "sp", "create", "--id", app_id, "-o", "json"])
    if not ok:
        return {"status": "fail", "runId": run_id, "error": f"sp create failed: {err}", "appId": app_id}

    object_id = sp.get("id") or sp.get("objectId")

    assignments = []
    for role in config["requiredReadRoles"]:
        ok, assign, err = _run_json(
            [
                "az", "role", "assignment", "create",
                "--assignee", app_id,
                "--role", role,
                "--scope", config["scope"],
                "-o", "json",
            ]
        )
        if not ok:
            return {
                "status": "fail",
                "runId": run_id,
                "error": f"role assignment failed ({role}): {err}",
                "appId": app_id,
                "objectId": object_id,
            }
        assignments.append(
            {
                "role": role,
                "scope": config["scope"],
                "status": "assigned",
                "id": assign.get("id"),
            }
        )

    return {
        "schemaVersion": "1.0.0",
        "runId": run_id,
        "createdAt": _iso_now(),
        "mode": "live",
        "principalDisplayName": config["principalDisplayName"],
        "tenantId": config["tenantId"],
        "scope": config["scope"],
        "subscriptionId": config["subscriptionId"],
        "requiredReadRoles": config["requiredReadRoles"],
        "servicePrincipal": {
            "appId": app_id,
            "objectId": object_id,
        },
        "credentials": {
            "secretCaptured": false,
            "redaction": "enabled",
        },
        "roleAssignments": assignments,
        "status": "pass",
    }


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Create least-privilege read-only service principal")
    parser.add_argument("--input-file", type=Path, required=True)
    parser.add_argument("--run-id", default=None)
    parser.add_argument("--execute", action="store_true", help="Run live Azure commands")
    return parser


def main() -> int:
    args = _parser().parse_args()
    run_id = args.run_id or datetime.now(timezone.utc).strftime("onboard%Y%m%d%H%M%S")

    config = _load_json(args.input_file)
    input_errors = validate_input(config)
    if input_errors:
        result = {
            "status": "fail",
            "runId": run_id,
            "error": "invalid onboarding input",
            "details": input_errors,
        }
    elif args.execute:
        result = _execute(config, run_id)
    else:
        result = _dry_run_result(config, run_id)

    report_dir = _report_dir(run_id)
    report_file = report_dir / "provisioning-result.json"
    _write_report(report_file, result)

    out = {
        "status": result.get("status"),
        "runId": run_id,
        "reportFile": str(report_file),
        "mode": result.get("mode", "n/a"),
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0 if result.get("status") == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
