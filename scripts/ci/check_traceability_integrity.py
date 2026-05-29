#!/usr/bin/env python3
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit.manifest import validate_manifest_integrity
from scripts.audit.trace import sha256_hex


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _run_roots(base: Path) -> list[Path]:
    if not base.exists():
        return []
    roots = []
    for candidate in sorted(base.iterdir()):
        if candidate.is_dir() and (candidate / "manifest.json").exists():
            roots.append(candidate)
    return roots


def _finding_files(run_root: Path) -> list[Path]:
    findings_dir = run_root / "findings"
    if not findings_dir.exists():
        return []
    return sorted(findings_dir.glob("*.json"))


def main() -> int:
    base = ROOT / "reports" / "runs"
    roots = _run_roots(base)
    errors: list[str] = []

    if not roots:
        print("Traceability integrity checks skipped: no run artifacts found under reports/runs")
        return 0

    for run_root in roots:
        manifest_path = run_root / "manifest.json"
        evidence_dir = run_root / "evidence"

        manifest = _load_json(manifest_path)
        run_label = str(run_root.relative_to(ROOT))

        if not validate_manifest_integrity(manifest):
            errors.append(f"{run_label}: manifestHash validation failed")

        manifest_refs = manifest.get("evidence", [])
        referenced_evidence = set()
        for ref in manifest_refs:
            evidence_id = ref.get("evidenceId")
            payload_hash = ref.get("payloadHash")
            referenced_evidence.add(evidence_id)

            if not evidence_id or not payload_hash:
                errors.append(f"{run_label}: malformed evidence reference entry")
                continue

            evidence_file = evidence_dir / f"{evidence_id}.json"
            if not evidence_file.exists():
                errors.append(f"{run_label}: missing evidence file for {evidence_id}")
                continue

            record = _load_json(evidence_file)
            actual_payload_hash = sha256_hex(record.get("payload", {}))
            if actual_payload_hash != payload_hash:
                errors.append(
                    f"{run_label}: payload hash mismatch for {evidence_id} (manifest={payload_hash}, actual={actual_payload_hash})"
                )

            lineage = record.get("lineage", {})
            required_lineage = ["command", "model", "tool", "parametersHash", "responseHash"]
            missing = [key for key in required_lineage if key not in lineage]
            if missing:
                errors.append(f"{run_label}: evidence {evidence_id} missing lineage fields: {', '.join(missing)}")

        finding_paths = _finding_files(run_root)
        if finding_paths:
            used_evidence = set()
            for finding_path in finding_paths:
                finding = _load_json(finding_path)
                refs = finding.get("evidenceRefs", [])
                if not refs:
                    errors.append(f"{run_label}: finding {finding_path.name} missing evidenceRefs")
                for evidence_id in refs:
                    used_evidence.add(evidence_id)
                    if evidence_id not in referenced_evidence:
                        errors.append(
                            f"{run_label}: finding {finding_path.name} references unknown evidence {evidence_id}"
                        )

            unreferenced = sorted(referenced_evidence - used_evidence)
            if unreferenced:
                errors.append(
                    f"{run_label}: manifest evidence not referenced by findings: {', '.join(unreferenced)}"
                )

    if errors:
        print("Traceability integrity checks failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Traceability integrity checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
