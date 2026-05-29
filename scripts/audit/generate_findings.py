#!/usr/bin/env python3
"""Generate finding records from run evidence and WAF mapping rules."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit.manifest import write_json_artifact


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _find_rule(rules: list[dict[str, Any]], service: str, resource_type: str) -> dict[str, Any] | None:
    for rule in rules:
        source = rule.get("source", {})
        if source.get("service") == service and source.get("resourceType") == resource_type:
            return rule
    return None


def _build_finding(record: dict[str, Any], run_id: str, rule: dict[str, Any], index: int) -> dict[str, Any]:
    source = record.get("source", {})
    service = source.get("service", "unknown")
    resource_type = source.get("resourceType", "unknown")
    finding_id = f"fd_{_slug(service)}_{_slug(resource_type)}_{index:03d}"

    return {
        "schemaVersion": "1.0.0",
        "findingId": finding_id,
        "runId": run_id,
        "title": f"{service} {resource_type} review required",
        "pillar": rule["pillar"],
        "severity": rule["severity"],
        "evidenceRefs": [record["evidenceId"]],
        "rationale": {
            "summary": f"Evidence {record['evidenceId']} matched mapping rule {rule['ruleId']}.",
            "mappingReason": rule["mappingReason"],
            "confidence": rule["confidence"],
        },
        "recommendedActions": [
            "Review the mapped evidence and prioritize remediation based on severity.",
            "Track remediation and rerun the audit to verify closure."
        ],
    }


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate findings from run evidence.")
    parser.add_argument("--run-root", type=Path, required=True)
    parser.add_argument("--mapping-file", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=None)
    return parser.parse_args()


def main() -> int:
    args = _parse_args()

    manifest_path = args.run_root / "manifest.json"
    evidence_dir = args.run_root / "evidence"
    findings_dir = args.output_dir or (args.run_root / "findings")

    if not manifest_path.exists():
        print(json.dumps({"error": f"Missing manifest file: {manifest_path}"}, indent=2))
        return 1
    if not args.mapping_file.exists():
        print(json.dumps({"error": f"Missing mapping file: {args.mapping_file}"}, indent=2))
        return 1

    manifest = _load_json(manifest_path)
    run_id = manifest.get("runId", "run-unknown")

    mapping = _load_json(args.mapping_file)
    rules = mapping.get("rules", [])

    generated = []
    skipped = []
    index = 1

    for ref in manifest.get("evidence", []):
        evidence_id = ref.get("evidenceId")
        evidence_file = evidence_dir / f"{evidence_id}.json"
        if not evidence_file.exists():
            skipped.append({"evidenceId": evidence_id, "reason": "missing evidence file"})
            continue

        record = _load_json(evidence_file)
        source = record.get("source", {})
        service = source.get("service", "")
        resource_type = source.get("resourceType", "")

        rule = _find_rule(rules, service, resource_type)
        if rule is None:
            skipped.append({"evidenceId": evidence_id, "reason": "no matching mapping rule"})
            continue

        finding = _build_finding(record, run_id, rule, index)
        write_json_artifact(findings_dir / f"{finding['findingId']}.json", finding)
        generated.append(finding["findingId"])
        index += 1

    result = {
        "runId": run_id,
        "generatedFindings": generated,
        "generatedCount": len(generated),
        "skipped": skipped,
        "status": "pass" if generated else "warning",
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if generated else 1


if __name__ == "__main__":
    raise SystemExit(main())
