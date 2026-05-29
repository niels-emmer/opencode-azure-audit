#!/usr/bin/env python3
"""Traceability helpers for evidence collection runs."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from typing import Any


def utc_now_iso() -> str:
    """Return current UTC time in RFC3339 form."""
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def canonical_json_bytes(value: Any) -> bytes:
    """Serialize value deterministically for hashing and signatures."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def sha256_hex(value: Any) -> str:
    """Hash arbitrary JSON-serializable content with deterministic encoding."""
    return hashlib.sha256(canonical_json_bytes(value)).hexdigest()


def build_evidence_id(run_id: str, sequence: int, payload_hash: str) -> str:
    """Create stable evidence ID from run, sequence, and payload hash prefix."""
    prefix = payload_hash[:8]
    return f"ev_{run_id}_{sequence:04d}_{prefix}"


def make_lineage(
    command: str,
    model_provider: str,
    model_name: str,
    tool_name: str,
    tool_version: str,
    parameters: Any,
    response_body: Any,
    temperature: float | None = None,
) -> dict[str, Any]:
    """Build lineage envelope with deterministic hashes."""
    model: dict[str, Any] = {
        "provider": model_provider,
        "name": model_name,
    }
    if temperature is not None:
        model["temperature"] = temperature

    return {
        "command": command,
        "model": model,
        "tool": {
            "name": tool_name,
            "version": tool_version,
        },
        "parametersHash": sha256_hex(parameters),
        "responseHash": sha256_hex(response_body),
    }


def build_evidence_record(
    run_id: str,
    sequence: int,
    source: dict[str, Any],
    lineage: dict[str, Any],
    payload: dict[str, Any],
    schema_version: str = "1.0.0",
    tags: list[str] | None = None,
    collected_at: str | None = None,
) -> dict[str, Any]:
    """Build an evidence record ready for serialization and storage."""
    payload_hash = sha256_hex(payload)
    evidence_id = build_evidence_id(run_id, sequence, payload_hash)

    record = {
        "schemaVersion": schema_version,
        "evidenceId": evidence_id,
        "runId": run_id,
        "collectedAt": collected_at or utc_now_iso(),
        "source": source,
        "lineage": lineage,
        "payloadHash": payload_hash,
        "payload": payload,
    }
    if tags:
        record["tags"] = sorted(set(tags))

    return record
