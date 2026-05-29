#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import sys
from pathlib import Path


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


def _args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Verify report manifest integrity")
    p.add_argument("--manifest-file", type=Path, required=True)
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
    if not args.manifest_file.exists():
        print(json.dumps({"status": "fail", "error": f"missing manifest: {args.manifest_file}"}, indent=2))
        return 1

    manifest = json.loads(args.manifest_file.read_text(encoding="utf-8"))
    report_path = Path(manifest.get("report", {}).get("path", ""))
    expected_report_hash = manifest.get("report", {}).get("sha256")

    errors: list[str] = []

    if not report_path.exists():
        errors.append(f"report file missing: {report_path}")
    else:
        actual_report_hash = _sha256_file(report_path)
        if actual_report_hash != expected_report_hash:
            errors.append("report sha256 mismatch")

    evidence_path = Path(manifest.get("provenance", {}).get("evidenceBundlePath", ""))
    expected_evidence_hash = manifest.get("provenance", {}).get("evidenceBundleSha256")
    if expected_evidence_hash:
        if not evidence_path.exists():
            errors.append(f"evidence bundle missing: {evidence_path}")
        else:
            actual_evidence_hash = _sha256_file(evidence_path)
            if actual_evidence_hash != expected_evidence_hash:
                errors.append("evidence bundle sha256 mismatch")

    signature = manifest.get("signature", {})
    algorithm = signature.get("algorithm")
    if algorithm == "hmac-sha256":
        signing_key = _read_signing_key(args.signing_key_file, args.signing_key_env)
        if not signing_key:
            errors.append("missing signing key for hmac-sha256 verification")
        else:
            unsigned = dict(manifest)
            unsigned.pop("signature", None)
            expected_sig = _sign(unsigned, signing_key)
            if expected_sig != signature.get("value"):
                errors.append("manifest signature mismatch")

    status = "pass" if not errors else "fail"
    print(json.dumps({"status": status, "errors": errors}, indent=2, sort_keys=True))
    return 0 if status == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
