#!/usr/bin/env python3
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SAMPLES = {
    "samples/frontend-only": [
        "Dockerfile",
        "docker-compose.yml",
        "public/index.html",
    ],
    "samples/frontend-api": [
        "docker-compose.yml",
        "frontend/Dockerfile",
        "frontend/index.html",
        "api/Dockerfile",
        "api/app.py",
        "api/requirements.txt",
    ],
}


def main() -> int:
    errors: list[str] = []

    for sample_path, required_files in SAMPLES.items():
        base = ROOT / sample_path
        if not base.exists():
            errors.append(f"{sample_path}: sample folder missing")
            continue

        for rel_file in required_files:
            if not (base / rel_file).exists():
                errors.append(f"{sample_path}: missing {rel_file}")

    docker = shutil.which("docker")
    if docker:
        compose_files = [
            ROOT / "samples" / "frontend-only" / "docker-compose.yml",
            ROOT / "samples" / "frontend-api" / "docker-compose.yml",
        ]
        for compose_file in compose_files:
            result = subprocess.run(
                [docker, "compose", "-f", str(compose_file), "config"],
                cwd=str(compose_file.parent),
                capture_output=True,
                text=True,
                check=False,
            )
            if result.returncode != 0:
                errors.append(
                    f"{compose_file.relative_to(ROOT)}: docker compose config failed: {result.stderr.strip()}"
                )
    else:
        print("Docker not found; skipped docker compose config validation.")

    if errors:
        print("Sample app checks failed:")
        for err in errors:
            print(f"- {err}")
        return 1

    print("Sample app checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
