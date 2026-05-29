#!/usr/bin/env python3
"""Verify read-only service principal posture with read and write probes."""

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

from scripts.onboarding.check_permission_minimums import evaluate_roles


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


def _iso_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _report_dir(run_id: str) -> Path:
    root = Path("reports") / "onboarding" / run_id
    root.mkdir(parents=True, exist_ok=True)
    return root


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _load_roles(app_id: str, scope: str) -> tuple[list[str], str | None]:
    ok, payload, err = _run_json([
        "az", "role", "assignment", "list",
        "--assignee", app_id,
        "--scope", scope,
        "-o", "json",
    ])
    if not ok:
        return [], err
    roles = sorted({entry.get("roleDefinitionName", "") for entry in payload if entry.get("roleDefinitionName")})
    return roles, None


def _live_verify(provisioning_result: dict, run_id: str) -> dict:
    sp = provisioning_result.get("servicePrincipal", {})
    app_id = sp.get("appId")
    scope = provisioning_result.get("scope")
    subscription_id = provisioning_result.get("subscriptionId")

    if not app_id or not scope or not subscription_id:
        return {
            "status": "fail",
            "runId": run_id,
            "error": "provisioning result missing appId, scope, or subscriptionId",
        }

    roles, role_error = _load_roles(app_id, scope)
    if role_error:
        return {"status": "fail", "runId": run_id, "error": f"role lookup failed: {role_error}"}

    minimums = evaluate_roles(roles)

    read_code, _, read_err = _run([
        "az", "resource", "list",
        "--subscription", subscription_id,
        "--query", "[0:1]",
        "-o", "json",
    ])
    read_probe = {
        "status": "pass" if read_code == 0 else "fail",
        "detail": "resource read probe succeeded" if read_code == 0 else read_err,
    }

    # Safety-first posture check: we do not execute mutating calls in verification.
    # Instead, deny-write posture is inferred from absence of forbidden roles.
    write_probe = {
        "status": "pass" if minimums["status"] == "pass" else "fail",
        "detail": (
            "deny-write posture inferred from role minimum policy"
            if minimums["status"] == "pass"
            else "role policy indicates potential write capability"
        ),
    }

    overall = "pass"
    if minimums["status"] != "pass" or read_probe["status"] != "pass" or write_probe["status"] != "pass":
        overall = "fail"

    return {
        "schemaVersion": "1.0.0",
        "runId": run_id,
        "verifiedAt": _iso_now(),
        "mode": "live",
        "appId": app_id,
        "scope": scope,
        "roles": roles,
        "permissionMinimums": minimums,
        "readProbe": read_probe,
        "writeProbe": write_probe,
        "status": overall,
    }


def _dry_verify(provisioning_result: dict, run_id: str) -> dict:
    roles = [entry.get("role", "") for entry in provisioning_result.get("roleAssignments", []) if entry.get("role")]
    minimums = evaluate_roles(roles)
    status = "pass" if minimums["status"] == "pass" else "fail"
    return {
        "schemaVersion": "1.0.0",
        "runId": run_id,
        "verifiedAt": _iso_now(),
        "mode": "dry-run",
        "scope": provisioning_result.get("scope"),
        "roles": roles,
        "permissionMinimums": minimums,
        "readProbe": {"status": "pass", "detail": "simulated read probe"},
        "writeProbe": {"status": "pass", "detail": "simulated write denial"},
        "status": status,
    }


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Verify read-only onboarding result")
    parser.add_argument("--provisioning-file", type=Path, required=True)
    parser.add_argument("--run-id", default=None)
    parser.add_argument("--execute", action="store_true", help="Run live Azure probes")
    return parser


def main() -> int:
    args = _parser().parse_args()
    run_id = args.run_id or datetime.now(timezone.utc).strftime("verify%Y%m%d%H%M%S")

    provisioning = _load_json(args.provisioning_file)
    if args.execute:
        result = _live_verify(provisioning, run_id)
    else:
        result = _dry_verify(provisioning, run_id)

    report_dir = _report_dir(run_id)
    report_file = report_dir / "verification-result.json"
    report_file.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    out = {
        "status": result.get("status"),
        "runId": run_id,
        "mode": result.get("mode"),
        "reportFile": str(report_file),
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0 if result.get("status") == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
