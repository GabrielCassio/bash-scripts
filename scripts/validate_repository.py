#!/usr/bin/env python3
"""Validate local Markdown links without third-party dependencies."""

from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


MARKDOWN_LINK = re.compile(r"!?\[[^\]]+\]\(([^)]+)\)")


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
    errors = find_broken_links(root)
    if errors:
        print("\n".join(errors))
        return 1

    print("Repository Markdown links are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
