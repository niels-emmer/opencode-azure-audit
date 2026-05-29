#!/usr/bin/env python3
"""Replay validation for an existing audit run artifact set."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit.manifest import validate_manifest_integrity, write_json_artifact
from scripts.audit.trace import sha256_hex


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Replay and validate a prior run artifact set.")
    parser.add_argument("--run-root", type=Path, required=True)
    parser.add_argument("--write-report", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    run_root = args.run_root
    manifest_path = run_root / "manifest.json"
    evidence_dir = run_root / "evidence"

    if not manifest_path.exists():
        print(json.dumps({"error": f"Missing manifest: {manifest_path}"}, indent=2))
        return 1

    manifest = _load_json(manifest_path)
    manifest_ok = validate_manifest_integrity(manifest)

    missing_evidence = []
    hash_mismatches = []

    for entry in manifest.get("evidence", []):
        evidence_id = entry.get("evidenceId")
        payload_hash = entry.get("payloadHash")
        evidence_file = evidence_dir / f"{evidence_id}.json"
        if not evidence_file.exists():
            missing_evidence.append(evidence_id)
            continue
        record = _load_json(evidence_file)
        actual_hash = sha256_hex(record.get("payload", {}))
        if actual_hash != payload_hash:
            hash_mismatches.append(
                {
                    "evidenceId": evidence_id,
                    "expectedPayloadHash": payload_hash,
                    "actualPayloadHash": actual_hash,
                }
            )

    replay_report = {
        "runId": manifest.get("runId"),
        "runRoot": str(run_root),
        "manifestIntegrity": "pass" if manifest_ok else "fail",
        "evidenceFilesMissing": missing_evidence,
        "payloadHashMismatches": hash_mismatches,
        "status": "pass" if manifest_ok and not missing_evidence and not hash_mismatches else "fail",
    }

    if args.write_report:
        report_path = run_root / "replay-report.json"
        write_json_artifact(report_path, replay_report)

    print(json.dumps(replay_report, indent=2, sort_keys=True))
    return 0 if replay_report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
