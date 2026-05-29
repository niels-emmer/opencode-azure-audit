#!/usr/bin/env python3
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

PATTERNS = {
    "aws-access-key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "private-key": re.compile(r"-----BEGIN (RSA|EC|OPENSSH|DSA) PRIVATE KEY-----"),
    "github-token": re.compile(r"\bghp_[A-Za-z0-9]{36}\b"),
    "openai-key": re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),
    "client-secret-key": re.compile(r"(?i)\b(client[_-]?secret|app[_-]?secret|sp[_-]?secret)\b\s*[:=]\s*['\"]?[A-Za-z0-9._~+/=-]{12,}"),
    "password-assignment": re.compile(r"(?i)\b(password|passwd)\b\s*[:=]\s*['\"]?[A-Za-z0-9._~+/=-]{8,}"),
}

EXCLUDE_PREFIXES = (
    "docs/",
    "samples/",
)


def tracked_files() -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    files: list[Path] = []
    for line in result.stdout.splitlines():
        if not line.strip():
            continue
        if line.startswith(EXCLUDE_PREFIXES):
            continue
        files.append(ROOT / line)
    return files


def main() -> int:
    findings: list[str] = []

    for path in tracked_files():
        if not path.exists() or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for label, pattern in PATTERNS.items():
            if pattern.search(text):
                findings.append(f"{path.relative_to(ROOT)}: potential {label}")

    if findings:
        print("Secrets baseline checks failed:")
        for finding in findings:
            print(f"- {finding}")
        return 1

    print("Secrets baseline checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
