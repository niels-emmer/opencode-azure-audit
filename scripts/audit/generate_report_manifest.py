#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _canonical(obj: dict) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def _sign(manifest_without_sig: dict, key: str) -> str:
    return hmac.new(key.encode("utf-8"), _canonical(manifest_without_sig), hashlib.sha256).hexdigest()


def _read_version() -> str:
    vf = ROOT / "VERSION"
    if not vf.exists():
        return "unknown"
    return vf.read_text(encoding="utf-8").strip() or "unknown"


def _git_commit() -> str:
    import subprocess

    res = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        return "unknown"
    return res.stdout.strip() or "unknown"


def _args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Generate signed report manifest")
    p.add_argument("--report-file", type=Path, required=True)
    p.add_argument("--run-id", required=True)
    p.add_argument("--evidence-bundle", type=Path, default=Path("reports/governance/latest-governance-evidence.json"))
    p.add_argument("--output-file", type=Path, default=None)
    p.add_argument("--signing-key-file", type=Path, default=None)
    p.add_argument("--signing-key-env", default="AZURE_AUDIT_REPORT_SIGNING_KEY")
    return p.parse_args()


def _read_signing_key(key_file: Path | None, key_env: str) -> str | None:
    if key_file is not None and key_file.exists():
        return key_file.read_text(encoding="utf-8").strip()
    key = os.environ.get(key_env)
    if key:
        return key.strip()
    return None


def main() -> int:
    args = _args()
    if not args.report_file.exists():
        print(json.dumps({"status": "fail", "error": f"missing report file: {args.report_file}"}, indent=2))
        return 1

    report_hash = _sha256_file(args.report_file)
    evidence_hash = None
    if args.evidence_bundle.exists():
        evidence_hash = _sha256_file(args.evidence_bundle)

    manifest = {
        "schemaVersion": "1.0.0",
        "generatedAt": _now(),
        "report": {
            "path": str(args.report_file),
            "sha256": report_hash,
        },
        "release": {
            "version": _read_version(),
            "gitCommit": _git_commit(),
        },
        "provenance": {
            "runId": args.run_id,
            "evidenceBundlePath": str(args.evidence_bundle),
            "evidenceBundleSha256": evidence_hash,
        },
        "methodology": {
            "implementationPlan": "docs/azure-audit-implementation-plan.md",
            "phase1Backlog": "docs/phase-1-delivery-backlog.md",
            "phase2Backlog": "docs/phase-2-delivery-backlog.md",
            "phase3Backlog": "docs/phase-3-delivery-backlog.md",
        },
    }

    signing_key = _read_signing_key(args.signing_key_file, args.signing_key_env)
    if signing_key:
        signature = _sign(manifest, signing_key)
        manifest["signature"] = {
            "algorithm": "hmac-sha256",
            "keySource": "file" if args.signing_key_file else f"env:{args.signing_key_env}",
            "value": signature,
        }
    else:
        manifest["signature"] = {
            "algorithm": "none",
            "keySource": "none",
            "value": "",
        }

    output_file = args.output_file or args.report_file.with_suffix(args.report_file.suffix + ".manifest.json")
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(json.dumps({"status": "pass", "manifestFile": str(output_file)}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
