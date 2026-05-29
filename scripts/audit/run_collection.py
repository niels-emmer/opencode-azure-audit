#!/usr/bin/env python3
"""Run deterministic evidence collection and write trace-linked artifacts."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit.collect_advisor import collect_advisor_evidence
from scripts.audit.collect_policy import collect_policy_evidence
from scripts.audit.collect_resources import collect_resource_evidence
from scripts.audit.manifest import build_run_manifest, write_run_artifacts
from scripts.audit.preflight_azure import run_preflight


CollectorFn = Callable[..., dict]
COLLECTORS: dict[str, CollectorFn] = {
    "policy": collect_policy_evidence,
    "advisor": collect_advisor_evidence,
    "resources": collect_resource_evidence,
}


def generate_run_id() -> str:
    return datetime.now(timezone.utc).strftime("run%Y%m%d%H%M%S")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run Azure audit evidence collection.")
    parser.add_argument("--scope", required=True)
    parser.add_argument("--run-id", default=None)
    parser.add_argument("--collectors", nargs="+", default=["policy", "advisor", "resources"])
    parser.add_argument("--model-provider", default="ollama")
    parser.add_argument("--model-name", default="qwen2.5-coder:14b")
    parser.add_argument("--tool-version", default="1.0.0")
    parser.add_argument("--output-root", type=Path, default=Path("reports/runs"))
    parser.add_argument("--input-dir", type=Path, default=None)
    parser.add_argument("--skip-preflight", action="store_true")
    return parser


def _resolve_input_file(input_dir: Path | None, collector_name: str) -> Path | None:
    if input_dir is None:
        return None
    path = input_dir / f"{collector_name}.json"
    if not path.exists():
        return None
    return path


def main() -> int:
    args = _build_parser().parse_args()
    run_id = args.run_id or generate_run_id()
    run_root = Path(args.output_root) / run_id

    if args.input_dir is None and not args.skip_preflight:
        preflight = run_preflight(args.scope)
        run_root.mkdir(parents=True, exist_ok=True)
        (run_root / "preflight.json").write_text(
            json.dumps(preflight, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        if preflight["status"] != "pass":
            print(
                json.dumps(
                    {
                        "runId": run_id,
                        "runRoot": str(run_root),
                        "status": "fail",
                        "reason": "preflight failed",
                        "preflight": preflight,
                    },
                    indent=2,
                    sort_keys=True,
                )
            )
            return 1

    evidence_records = []
    sequence = 1

    for collector_name in args.collectors:
        if collector_name not in COLLECTORS:
            raise SystemExit(f"Unsupported collector: {collector_name}")

        collector = COLLECTORS[collector_name]
        input_file = _resolve_input_file(args.input_dir, collector_name)
        record = collector(
            run_id=run_id,
            sequence=sequence,
            scope=args.scope,
            model_provider=args.model_provider,
            model_name=args.model_name,
            tool_version=args.tool_version,
            input_file=input_file,
        )
        evidence_records.append(record)
        sequence += 1

    scope = {
        "target": args.scope,
        "collectors": args.collectors,
    }
    manifest = build_run_manifest(run_id=run_id, scope=scope, evidence_records=evidence_records)

    write_run_artifacts(run_root=run_root, manifest=manifest, evidence_records=evidence_records)

    output = {
        "runId": run_id,
        "runRoot": str(run_root),
        "evidenceCount": len(evidence_records),
        "collectors": args.collectors,
    }
    print(json.dumps(output, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
