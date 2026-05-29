#!/usr/bin/env python3
"""Install a predefined framework pack into reports for audit execution context."""

from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
PACK_DIR = ROOT / "packs" / "frameworks"
DEFAULT_OUTPUT_ROOT = ROOT / "reports" / "packs"


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _pack_files() -> list[Path]:
    if not PACK_DIR.exists():
        return []
    return sorted(PACK_DIR.glob("*.json"))


def _validate_pack(pack: dict[str, Any], source: Path) -> list[str]:
    errors: list[str] = []
    required_top_level = {"schemaVersion", "id", "displayName", "description", "frameworks"}
    missing = sorted(required_top_level - set(pack.keys()))
    if missing:
        errors.append(f"{source}: missing keys: {', '.join(missing)}")

    frameworks = pack.get("frameworks")
    if not isinstance(frameworks, list) or not frameworks:
        errors.append(f"{source}: frameworks must be a non-empty list")
        return errors

    for idx, framework in enumerate(frameworks, start=1):
        if not isinstance(framework, dict):
            errors.append(f"{source}: frameworks[{idx}] must be an object")
            continue
        for key in ("id", "displayName", "required", "category"):
            if key not in framework:
                errors.append(f"{source}: frameworks[{idx}] missing key: {key}")

    return errors


def _discover_packs() -> dict[str, tuple[Path, dict[str, Any]]]:
    discovered: dict[str, tuple[Path, dict[str, Any]]] = {}
    for path in _pack_files():
        payload = _load_json(path)
        pack_id = payload.get("id")
        if isinstance(pack_id, str) and pack_id:
            discovered[pack_id] = (path, payload)
    return discovered


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Install framework packs for this repository")
    parser.add_argument("--list", action="store_true", help="List available framework packs")
    parser.add_argument("--pack", default=None, help="Pack id from packs/frameworks or path to a pack json file")
    parser.add_argument(
        "--output-root",
        type=Path,
        default=DEFAULT_OUTPUT_ROOT,
        help="Directory where installed pack artifacts are written",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite existing pack installation directory")
    return parser.parse_args()


def _resolve_pack(pack_ref: str) -> tuple[Path, dict[str, Any]]:
    discovered = _discover_packs()
    if pack_ref in discovered:
        return discovered[pack_ref]

    ref_path = Path(pack_ref)
    if not ref_path.is_absolute():
        ref_path = (ROOT / ref_path).resolve()
    if not ref_path.exists():
        raise FileNotFoundError(f"Pack not found: {pack_ref}")
    return ref_path, _load_json(ref_path)


def _write_readme(path: Path, payload: dict[str, Any], install_file: Path) -> None:
    framework_lines = "\n".join(
        [f"- {item['displayName']} ({item['id']})" for item in payload["frameworks"]]
    )
    readme = (
        f"# Installed Framework Pack: {payload['displayName']}\n\n"
        f"Pack ID: {payload['id']}\n\n"
        f"Description: {payload['description']}\n\n"
        f"Frameworks:\n{framework_lines}\n\n"
        "## Next Steps\n\n"
        "1. Run audit collection as usual.\n"
        "2. Generate findings with your mapping file.\n"
        "3. Generate governance evidence with this pack attached:\n\n"
        f"python3 scripts/ci/generate_governance_evidence.py --framework-pack-file {install_file}\n"
    )
    path.write_text(readme, encoding="utf-8")


def _install(pack_path: Path, payload: dict[str, Any], output_root: Path, force: bool) -> dict[str, Any]:
    pack_id = payload["id"]
    install_dir = output_root / pack_id
    if install_dir.exists() and force:
        shutil.rmtree(install_dir)
    elif install_dir.exists() and not force:
        raise FileExistsError(
            f"Pack install directory already exists: {install_dir}. Use --force to overwrite."
        )

    install_dir.mkdir(parents=True, exist_ok=True)
    install_file = install_dir / "framework-pack.json"
    install_payload = {
        "schemaVersion": payload["schemaVersion"],
        "id": payload["id"],
        "displayName": payload["displayName"],
        "description": payload["description"],
        "frameworks": payload["frameworks"],
        "installedAt": _now_iso(),
        "sourceFile": str(pack_path.relative_to(ROOT) if pack_path.is_relative_to(ROOT) else pack_path),
    }
    _write_json(install_file, install_payload)
    _write_readme(install_dir / "README.md", payload, install_file)

    return {
        "status": "pass",
        "packId": pack_id,
        "installDir": str(install_dir),
        "frameworkPackFile": str(install_file),
        "frameworkCount": len(payload["frameworks"]),
    }


def main() -> int:
    args = _parse_args()

    if args.list:
        packs: list[dict[str, Any]] = []
        for path in _pack_files():
            payload = _load_json(path)
            packs.append(
                {
                    "id": payload.get("id"),
                    "displayName": payload.get("displayName"),
                    "description": payload.get("description"),
                    "frameworkCount": len(payload.get("frameworks", [])),
                    "source": str(path.relative_to(ROOT)),
                }
            )
        print(json.dumps({"status": "pass", "packs": packs}, indent=2, sort_keys=True))
        return 0

    if not args.pack:
        print(json.dumps({"status": "fail", "error": "--pack is required unless --list is used"}, indent=2))
        return 1

    try:
        pack_path, payload = _resolve_pack(args.pack)
    except FileNotFoundError as exc:
        print(json.dumps({"status": "fail", "error": str(exc)}, indent=2))
        return 1

    errors = _validate_pack(payload, pack_path)
    if errors:
        print(json.dumps({"status": "fail", "errors": errors}, indent=2))
        return 1

    try:
        result = _install(pack_path, payload, args.output_root, args.force)
    except FileExistsError as exc:
        print(json.dumps({"status": "fail", "error": str(exc)}, indent=2))
        return 1

    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())