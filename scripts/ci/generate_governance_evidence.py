#!/usr/bin/env python3
import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = ROOT / "schemas" / "governance-evidence.schema.json"
DEFAULT_DIR = ROOT / "reports" / "governance"

CHECKS = [
    ("repository-validation", ["python3", "scripts/ci/validate_repo.py"]),
    ("multi-cloud-regressions", ["python3", "scripts/ci/check_multi_cloud_regressions.py"]),
    ("command-smoke", ["python3", "scripts/ci/check_command_smoke.py"]),
    ("container-policy", ["python3", "scripts/ci/check_container_policies.py"]),
    ("sample-apps", ["python3", "scripts/ci/check_sample_apps.py"]),
    ("secrets-baseline", ["python3", "scripts/ci/check_secrets_baseline.py"]),
    ("traceability-fixtures", ["python3", "scripts/ci/check_traceability_schema_fixtures.py"]),
    ("traceability-integrity", ["python3", "scripts/ci/check_traceability_integrity.py"]),
    ("onboarding-fixtures", ["python3", "scripts/ci/check_onboarding_fixtures.py"]),
]

CONTROL_INDEX = [
    ("SOC2-CC7.2", "repository-validation", "Change management and configuration integrity"),
    ("SOC2-CC7.1", "multi-cloud-regressions", "Operational detection for configuration regressions"),
    ("SOC2-CC8.1", "command-smoke", "Release correctness for automation commands"),
    ("SOC2-CC6.6", "container-policy", "Security configuration baseline for containers"),
    ("SOC2-CC5.2", "sample-apps", "Process control for sample and reference artifacts"),
    ("SOC2-CC6.1", "secrets-baseline", "Secret handling and leakage prevention"),
    ("SOC2-CC7.2", "traceability-fixtures", "Evidence schema integrity controls"),
    ("SOC2-CC7.2", "traceability-integrity", "Evidence lineage and reference integrity"),
    ("SOC2-CC6.2", "onboarding-fixtures", "Identity provisioning and least-privilege guardrails"),
]


def _now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _read_version() -> str:
    version_file = ROOT / "VERSION"
    if not version_file.exists():
        return "unknown"
    return version_file.read_text(encoding="utf-8").strip() or "unknown"


def _git_commit() -> str:
    result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        return "unknown"
    return result.stdout.strip() or "unknown"


def _hash_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _run_check(name: str, cmd: list[str]) -> dict:
    result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=False)
    detail = ((result.stdout or "") + (result.stderr or "")).strip()
    return {
        "name": name,
        "status": "pass" if result.returncode == 0 else "fail",
        "command": cmd,
        "evidenceHash": _hash_text(detail),
        "detail": detail,
    }


def _validate_bundle_shape(bundle: dict) -> list[str]:
    errors: list[str] = []
    required = ["schemaVersion", "bundleId", "generatedAt", "release", "controlEvidenceIndex", "checks"]
    for key in required:
        if key not in bundle:
            errors.append(f"missing key: {key}")

    release = bundle.get("release", {})
    if "version" not in release:
        errors.append("release.version is required")

    checks = bundle.get("checks", [])
    if not checks:
        errors.append("checks must be non-empty")
    else:
        for check in checks:
            for key in ["name", "status", "command", "evidenceHash"]:
                if key not in check:
                    errors.append(f"check missing key: {key}")

    return errors


def _bundle_id(timestamp: str) -> str:
    compact = timestamp.replace(":", "").replace("-", "").replace("T", "").replace("Z", "")
    return f"gov_{compact}"


def _write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate governance evidence bundle")
    parser.add_argument("--run-id", default=None)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_DIR)
    parser.add_argument(
        "--framework-pack-file",
        type=Path,
        default=None,
        help="Optional installed framework pack json file to attach to governance output",
    )
    parser.add_argument("--strict", action="store_true", help="fail when any check fails")
    return parser.parse_args()


def _load_framework_pack(path: Path | None) -> dict | None:
    if path is None:
        return None
    if not path.exists():
        raise FileNotFoundError(f"framework pack file does not exist: {path}")

    payload = json.loads(path.read_text(encoding="utf-8"))
    required = ["id", "displayName", "frameworks"]
    missing = [key for key in required if key not in payload]
    if missing:
        raise ValueError(
            f"framework pack file missing keys: {', '.join(missing)}"
        )

    return {
        "id": payload["id"],
        "displayName": payload["displayName"],
        "frameworks": payload["frameworks"],
    }


def main() -> int:
    args = _args()
    ts = _now()
    run_id = args.run_id or datetime.now(timezone.utc).strftime("gov%Y%m%d%H%M%S")

    try:
        framework_pack = _load_framework_pack(args.framework_pack_file)
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"Governance evidence generation failed: {exc}")
        return 1

    checks = [_run_check(name, cmd) for name, cmd in CHECKS]

    control_index = [
        {
            "controlId": control_id,
            "evidenceRef": evidence_ref,
            "description": description,
        }
        for control_id, evidence_ref, description in CONTROL_INDEX
    ]

    bundle = {
        "schemaVersion": "1.0.0",
        "bundleId": _bundle_id(ts),
        "generatedAt": ts,
        "release": {
            "version": _read_version(),
            "gitCommit": _git_commit(),
        },
        "runContext": {
            "runId": run_id,
            "workspace": str(ROOT),
        },
        "controlEvidenceIndex": control_index,
        "checks": checks,
    }
    if framework_pack is not None:
        bundle["frameworkPack"] = framework_pack

    shape_errors = _validate_bundle_shape(bundle)
    if shape_errors:
        print("Governance evidence generation failed:")
        for err in shape_errors:
            print(f"- {err}")
        return 1

    out_dir = args.output_dir / run_id
    out_file = out_dir / "governance-evidence.json"
    _write_json(out_file, bundle)

    latest_file = args.output_dir / "latest-governance-evidence.json"
    _write_json(latest_file, bundle)

    print(json.dumps({
        "status": "pass",
        "runId": run_id,
        "outputFile": str(out_file),
        "latestFile": str(latest_file),
        "frameworkPack": framework_pack["id"] if framework_pack else None,
        "checks": [{"name": c["name"], "status": c["status"]} for c in checks],
    }, indent=2, sort_keys=True))

    if args.strict and any(c["status"] == "fail" for c in checks):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
