#!/usr/bin/env python3
"""Shared utilities for deterministic audit evidence collection."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]


def parse_subscription_id(scope: str) -> str | None:
    match = re.search(r"/subscriptions/([0-9a-fA-F-]+)", scope)
    if not match:
        return None
    return match.group(1)


def read_json_file(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def run_json_command(command: list[str]) -> Any:
    result = subprocess.run(
        command,
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        stderr = (result.stderr or "").strip()
        raise RuntimeError(f"Command failed ({' '.join(command)}): {stderr}")
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Command returned non-JSON output: {' '.join(command)}") from exc


def _normalize_scalar(value: Any) -> Any:
    return value


def normalize_for_determinism(value: Any) -> Any:
    """Normalize nested JSON-like content to deterministic ordering."""
    if isinstance(value, dict):
        normalized: dict[str, Any] = {}
        for key in sorted(value.keys()):
            normalized[key] = normalize_for_determinism(value[key])
        return normalized
    if isinstance(value, list):
        normalized_items = [normalize_for_determinism(item) for item in value]
        return sorted(normalized_items, key=lambda item: json.dumps(item, sort_keys=True, separators=(",", ":"), ensure_ascii=True))
    return _normalize_scalar(value)


def build_payload(records: Any) -> dict[str, Any]:
    normalized = normalize_for_determinism(records)
    count = len(normalized) if isinstance(normalized, list) else 1
    return {
        "recordCount": count,
        "records": normalized,
    }
