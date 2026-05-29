#!/usr/bin/env python3
"""Run-manifest helpers for deterministic audit artifacts."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit.trace import canonical_json_bytes, sha256_hex, utc_now_iso


def _evidence_order_key(record: dict[str, Any]) -> tuple[str, str]:
    return (record.get("evidenceId", ""), record.get("payloadHash", ""))


def build_run_manifest(
    run_id: str,
    scope: dict[str, Any],
    evidence_records: list[dict[str, Any]],
    schema_version: str = "1.0.0",
    generated_at: str | None = None,
) -> dict[str, Any]:
    """Build immutable run manifest with deterministic evidence ordering."""
    ordered_records = sorted(evidence_records, key=_evidence_order_key)

    evidence_refs = []
    for record in ordered_records:
        evidence_refs.append(
            {
                "evidenceId": record["evidenceId"],
                "payloadHash": record["payloadHash"],
            }
        )

    manifest = {
        "schemaVersion": schema_version,
        "runId": run_id,
        "generatedAt": generated_at or utc_now_iso(),
        "scope": scope,
        "evidence": evidence_refs,
    }
    manifest["manifestHash"] = sha256_hex(manifest)
    return manifest


def write_json_artifact(path: Path, content: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(canonical_json_bytes(content) + b"\n")


def write_run_artifacts(
    run_root: Path,
    manifest: dict[str, Any],
    evidence_records: list[dict[str, Any]],
) -> None:
    """Write manifest and evidence payloads under a single run root directory."""
    write_json_artifact(run_root / "manifest.json", manifest)
    evidence_dir = run_root / "evidence"
    for record in evidence_records:
        evidence_id = record["evidenceId"]
        write_json_artifact(evidence_dir / f"{evidence_id}.json", record)


def validate_manifest_integrity(manifest: dict[str, Any]) -> bool:
    """Verify manifest hash matches canonical manifest content."""
    if "manifestHash" not in manifest:
        return False
    expected_hash = manifest["manifestHash"]
    content = dict(manifest)
    content.pop("manifestHash", None)
    return sha256_hex(content) == expected_hash
