#!/usr/bin/env python3
"""Collect Azure Advisor evidence and emit trace-linked evidence records."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit.common import build_payload, parse_subscription_id, read_json_file, run_json_command
from scripts.audit.trace import build_evidence_record, make_lineage


def _collect_raw(scope: str, input_file: Path | None) -> tuple[Any, str, dict[str, Any]]:
    if input_file:
        return read_json_file(input_file), f"file:{input_file}", {"scope": scope, "inputFile": str(input_file)}

    subscription_id = parse_subscription_id(scope)
    command = ["az", "advisor", "recommendation", "list", "-o", "json"]
    if subscription_id:
        command.extend(["--subscription", subscription_id])

    response = run_json_command(command)
    return response, " ".join(command), {"scope": scope, "subscriptionId": subscription_id}


def collect_advisor_evidence(
    run_id: str,
    sequence: int,
    scope: str,
    model_provider: str,
    model_name: str,
    tool_version: str,
    input_file: Path | None = None,
) -> dict[str, Any]:
    raw_records, command_text, parameters = _collect_raw(scope, input_file)
    payload = build_payload(raw_records)
    lineage = make_lineage(
        command=command_text,
        model_provider=model_provider,
        model_name=model_name,
        tool_name="azure-advisor-collector",
        tool_version=tool_version,
        parameters=parameters,
        response_body=raw_records,
        temperature=0.1,
    )

    source = {
        "provider": "azure",
        "service": "advisor",
        "resourceType": "recommendation",
        "scope": scope,
    }
    return build_evidence_record(
        run_id=run_id,
        sequence=sequence,
        source=source,
        lineage=lineage,
        payload=payload,
        tags=["advisor", "recommendation"],
    )


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Collect Azure Advisor evidence.")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--sequence", type=int, default=1)
    parser.add_argument("--scope", required=True)
    parser.add_argument("--model-provider", default="ollama")
    parser.add_argument("--model-name", default="qwen2.5-coder:14b")
    parser.add_argument("--tool-version", default="1.0.0")
    parser.add_argument("--input-file", type=Path)
    return parser


def main() -> int:
    args = _build_parser().parse_args()
    record = collect_advisor_evidence(
        run_id=args.run_id,
        sequence=args.sequence,
        scope=args.scope,
        model_provider=args.model_provider,
        model_name=args.model_name,
        tool_version=args.tool_version,
        input_file=args.input_file,
    )
    print(json.dumps(record, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
