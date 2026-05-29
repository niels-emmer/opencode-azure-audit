#!/usr/bin/env python3
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
COMMANDS_DIR = ROOT / ".opencode" / "commands"

REQUIRED_COMMANDS = {
    "prepare.md": ["ready", "authenticate", "audit"],
    "authenticate.md": ["scope", "authenticated", "ready"],
    "audit.md": ["fixture", "live", "evidence"],
    "goal.md": ["$ARGUMENTS", "acceptance criteria"],
    "plan.md": ["acceptance", "risk"],
    "test.md": ["evidence"],
    "precommit.md": ["validate_repo.py"],
    "cloud-plan.md": ["target", "azure", "aws"],
    "cloud-verify.md": ["target", "azure", "aws"],
    "cloud-arch-review.md": ["target", "azure", "aws"],
}


def check_frontmatter(text: str, file_name: str) -> list[str]:
    errors: list[str] = []
    if not text.startswith("---\n"):
        return [f".opencode/commands/{file_name}: missing frontmatter"]

    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        return [f".opencode/commands/{file_name}: invalid frontmatter format"]

    fm = parts[0]
    if re.search(r"(?m)^description:\s*.+", fm) is None:
        errors.append(f".opencode/commands/{file_name}: missing description in frontmatter")
    if re.search(r"(?m)^agent:\s*.+", fm) is None:
        errors.append(f".opencode/commands/{file_name}: missing agent in frontmatter")
    return errors


def main() -> int:
    errors: list[str] = []

    for file_name, required_terms in REQUIRED_COMMANDS.items():
        path = COMMANDS_DIR / file_name
        if not path.exists():
            errors.append(f".opencode/commands/{file_name}: required command file missing")
            continue

        text = path.read_text(encoding="utf-8", errors="replace")
        errors.extend(check_frontmatter(text, file_name))

        lower_text = text.lower()
        for term in required_terms:
            if term.lower() not in lower_text:
                errors.append(f".opencode/commands/{file_name}: missing expected term '{term}'")

    if errors:
        print("Command smoke checks failed:")
        for err in errors:
            print(f"- {err}")
        return 1

    print("Command smoke checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
