#!/usr/bin/env python3
"""Compare two run artifact sets and summarize evidence drift."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit.manifest import write_json_artifact


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _build_source_key(record: dict) -> str:
    source = record.get("source", {})
    return "|".join(
        [
            source.get("provider", ""),
            source.get("service", ""),
            source.get("resourceType", ""),
            source.get("scope", ""),
        ]
    )


def _load_run_records(run_root: Path) -> dict[str, dict]:
    evidence_dir = run_root / "evidence"
    records: dict[str, dict] = {}
    for path in sorted(evidence_dir.glob("*.json")):
        record = _load_json(path)
        records[_build_source_key(record)] = {
            "evidenceId": record.get("evidenceId"),
            "payloadHash": record.get("payloadHash"),
            "path": str(path),
        }
    return records


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Diff two run directories.")
    parser.add_argument("--left-run-root", type=Path, required=True)
    parser.add_argument("--right-run-root", type=Path, required=True)
    parser.add_argument("--output-file", type=Path)
    return parser.parse_args()


def main() -> int:
    args = _parse_args()

    left = _load_run_records(args.left_run_root)
    right = _load_run_records(args.right_run_root)

    left_keys = set(left.keys())
    right_keys = set(right.keys())

    added_keys = sorted(right_keys - left_keys)
    removed_keys = sorted(left_keys - right_keys)
    common_keys = sorted(left_keys & right_keys)

    changed = []
    unchanged = []
    for key in common_keys:
        if left[key]["payloadHash"] != right[key]["payloadHash"]:
            changed.append(
                {
                    "sourceKey": key,
                    "left": left[key],
                    "right": right[key],
                }
            )
        else:
            unchanged.append(
                {
                    "sourceKey": key,
                    "left": left[key],
                    "right": right[key],
                }
            )

    report = {
        "leftRunRoot": str(args.left_run_root),
        "rightRunRoot": str(args.right_run_root),
        "added": [{"sourceKey": key, "record": right[key]} for key in added_keys],
        "removed": [{"sourceKey": key, "record": left[key]} for key in removed_keys],
        "changed": changed,
        "unchanged": unchanged,
        "summary": {
            "added": len(added_keys),
            "removed": len(removed_keys),
            "changed": len(changed),
            "unchanged": len(unchanged),
        },
    }

    if args.output_file:
        write_json_artifact(args.output_file, report)

    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
