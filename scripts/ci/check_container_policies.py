#!/usr/bin/env python3
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
IGNORE_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}


def find_files(patterns: tuple[str, ...]) -> list[Path]:
    results: list[Path] = []
    for pattern in patterns:
        for path in ROOT.rglob(pattern):
            if any(part in IGNORE_DIRS for part in path.parts):
                continue
            if path.is_file():
                results.append(path)
    return sorted(set(results))


def check_dockerfile(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    errors: list[str] = []

    from_lines = re.findall(r"(?mi)^FROM\s+([^\s]+)", text)
    if not from_lines:
        errors.append(f"{path.relative_to(ROOT)}: missing FROM instruction")
    for image in from_lines:
        if image.endswith(":latest"):
            errors.append(f"{path.relative_to(ROOT)}: avoid latest tag in base image '{image}'")

    if not re.search(r"(?mi)^USER\s+(?!root\b).+", text):
        errors.append(f"{path.relative_to(ROOT)}: Dockerfile should set non-root USER")

    if "HEALTHCHECK" not in text.upper():
        errors.append(f"{path.relative_to(ROOT)}: Dockerfile missing HEALTHCHECK")

    return errors


def check_compose(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    errors: list[str] = []

    image_lines = re.findall(r"(?m)^\s*image:\s*([^\s]+)", text)
    for image in image_lines:
        if image.endswith(":latest"):
            errors.append(f"{path.relative_to(ROOT)}: avoid latest tag in compose image '{image}'")

    service_count = len(re.findall(r"(?m)^\s{2}[a-zA-Z0-9_-]+:\s*$", text))
    healthcheck_count = len(re.findall(r"(?m)^\s{4}healthcheck:\s*$", text))
    if service_count > 0 and healthcheck_count < service_count:
        errors.append(
            f"{path.relative_to(ROOT)}: every compose service should define a healthcheck"
        )

    if re.search(r"(?mi)^\s*secrets:\s*$", text) is None and re.search(r"(?mi)password\s*:", text):
        errors.append(
            f"{path.relative_to(ROOT)}: plaintext password-like key found; prefer env files or secrets"
        )

    return errors


def main() -> int:
    errors: list[str] = []

    dockerfiles = find_files(("Dockerfile", "*.Dockerfile"))
    compose_files = find_files(("docker-compose.yml", "docker-compose.yaml", "compose.yml", "compose.yaml"))

    for dockerfile in dockerfiles:
        errors.extend(check_dockerfile(dockerfile))

    for compose in compose_files:
        errors.extend(check_compose(compose))

    if errors:
        print("Container policy checks failed:")
        for err in errors:
            print(f"- {err}")
        return 1

    print("Container policy checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
