#!/usr/bin/env python3
"""Validate sandbox structure and local Markdown links without dependencies."""

from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


MARKDOWN_LINK = re.compile(r"!?\[[^\]]+\]\(([^)]+)\)")
REQUIRED_PATHS = (
    "README.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "compose.yaml",
    "Makefile",
    "docs/architecture.md",
    "docs/installation.md",
    "docs/usage.md",
    "docs/testing.md",
    "docs/debugging.md",
    "docs/troubleshooting.md",
    "bash/scripts/README.md",
    "bash/tests/README.md",
    "powershell/scripts/README.md",
    "powershell/tests/README.md",
    "powershell/modules/README.md",
    ".github/copilot-instructions.md",
    ".github/workflows/bash-ci.yml",
    ".github/workflows/powershell-ci.yml",
    ".github/workflows/repository-validation.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/environment_request.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/PULL_REQUEST_TEMPLATE/bugfix.md",
    ".github/PULL_REQUEST_TEMPLATE/environment.md",
    ".github/PULL_REQUEST_TEMPLATE/documentation.md",
)
OBSOLETE_PATHS = (
    ".github/ISSUE_TEMPLATE/exercise_request.yml",
    ".github/ISSUE_TEMPLATE/lab_proposal.yml",
    ".github/PULL_REQUEST_TEMPLATE/exercise.md",
    ".github/PULL_REQUEST_TEMPLATE/lab.md",
)


def validate_structure(root: Path) -> list[str]:
    """Return missing required sandbox paths and obsolete educational templates."""
    root = root.resolve()
    errors = [f"missing required path: {path}" for path in REQUIRED_PATHS if not (root / path).exists()]
    errors.extend(f"obsolete path must be removed: {path}" for path in OBSOLETE_PATHS if (root / path).exists())
    return errors


def find_broken_links(root: Path) -> list[str]:
    """Return repository-relative Markdown links that point to missing files."""
    root = root.resolve()
    errors = []

    for markdown_file in sorted(root.rglob("*.md")):
        if ".git" in markdown_file.parts:
            continue

        content = markdown_file.read_text(encoding="utf-8")
        for line_number, line in enumerate(content.splitlines(), start=1):
            for match in MARKDOWN_LINK.finditer(line):
                destination = match.group(1).split(maxsplit=1)[0].strip("<>")
                parsed = urlsplit(destination)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue

                target = (markdown_file.parent / unquote(parsed.path)).resolve()
                if not target.is_relative_to(root) or not target.exists():
                    relative_file = markdown_file.relative_to(root)
                    errors.append(
                        f"{relative_file}:{line_number}: broken local link: {destination}"
                    )

    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = validate_structure(root) + find_broken_links(root)
    if errors:
        print("\n".join(errors))
        return 1

    print("Sandbox structure and Markdown links are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
